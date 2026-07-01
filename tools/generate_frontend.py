import os

with open("static/index.html", "r") as f:
    html = f.read()

# Insert Language Selector in Header
header_search = '<div class="app-header">'
header_replace = '''<div class="app-header">
        <div class="lang-selector">
            <button class="lang-btn active" data-lang="it">IT</button>
            <button class="lang-btn" data-lang="en">EN</button>
            <button class="lang-btn" data-lang="fr">FR</button>
        </div>'''
html = html.replace(header_search, header_replace)

# We will just rely on app.js to translate text dynamically using a dictionary.
# We will assign IDs to major elements so app.js can change them, or just use document.querySelectorAll to match exact strings!
# To keep it simple, we'll write an app.js that recursively searches text nodes and translates them based on a dictionary,
# OR we can just use data-i18n. Let's insert data-i18n using a script for key elements.

with open("static/index.html", "w") as f:
    f.write(html)

print("Updated index.html header")
