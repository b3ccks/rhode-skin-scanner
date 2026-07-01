from bs4 import BeautifulSoup
import re
import json

with open('static/index.html', 'r') as f:
    html = f.read()

soup = BeautifulSoup(html, 'html.parser')

missing = {}
counter = 1

# Tags to ignore
ignore_tags = ['script', 'style', 'svg', 'option']

for element in soup.find_all(text=True):
    if element.parent.name in ignore_tags:
        continue
    
    text = element.string
    if not text:
        continue
        
    text_stripped = text.strip()
    if not text_stripped or not re.search('[a-zA-Z]', text_stripped):
        continue
        
    # Check if this node or any parent already has data-i18n
    has_i18n = False
    p = element.parent
    # If the parent has data-i18n, this text is covered (unless it's a mix, but we'll assume it's covered)
    if p.has_attr('data-i18n'):
        has_i18n = True
        
    if not has_i18n:
        # Wrap it in a span with auto key
        key = f"auto_i18n_{counter}"
        counter += 1
        missing[key] = text_stripped
        
        # Replace in BeautifulSoup tree
        new_span = soup.new_tag("span", **{'data-i18n': key})
        new_span.string = text_stripped
        element.replace_with(new_span)

with open('static/index_new.html', 'w') as f:
    f.write(str(soup))

print(json.dumps(missing, indent=2))
