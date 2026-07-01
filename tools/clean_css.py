import re

with open('static/style.css', 'r') as f:
    css = f.read()

# Remove the span::before blocks
css = re.sub(r'\.custom-radio span::before\s*{[^}]*}', '', css)
css = re.sub(r'\.custom-checkbox span::before\s*{[^}]*}', '', css)

# Remove the checked state for span::before
css = re.sub(r'\.custom-radio input\[type="radio"\]:checked \+ span::before\s*{[^}]*}', '', css)
css = re.sub(r'\.custom-checkbox input\[type="checkbox"\]:checked \+ span::before\s*{[^}]*}', '', css)

with open('static/style.css', 'w') as f:
    f.write(css)

print("Cleaned style.css")
