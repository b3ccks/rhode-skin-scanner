from bs4 import BeautifulSoup
import re

with open('static/index.html', 'r') as f:
    soup = BeautifulSoup(f, 'html.parser')

# Remove script, style
for tag in soup(["script", "style", "svg", "button", "h1", "h2", "h3", "h4", "p", "label", "span", "div"]):
    pass # we want to see text in these, but let's just find all strings

texts = []
for node in soup.find_all(text=True):
    if node.parent.name in ['script', 'style', 'svg']:
        continue
    text = node.strip()
    if not text:
        continue
    
    # Check if parent or any ancestor has data-i18n
    has_i18n = False
    p = node.parent
    while p:
        if p.has_attr('data-i18n'):
            has_i18n = True
            break
        p = p.parent
        
    if not has_i18n:
        texts.append(text)

print(set(texts))
