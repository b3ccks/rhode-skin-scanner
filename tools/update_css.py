with open('static/style.css', 'r') as f:
    css = f.read()

# Replace the old lang selector css
old_css = """/* Language Selector */
.lang-selector {
    display: flex;
    gap: 8px;
    margin-top: 10px;
    justify-content: center;
}
.lang-btn {
    background: transparent;
    border: 1px solid var(--color-border);
    color: var(--color-text-light);
    border-radius: 20px;
    padding: 4px 10px;
    font-size: 11px;
    font-weight: 600;
    cursor: pointer;
    transition: var(--transition-smooth);
}
.lang-btn.active {
    background: var(--color-text);
    color: var(--color-bg);
    border-color: var(--color-text);
}"""

new_css = """/* Language Dropdown Selector */
.lang-dropdown-container {
    position: absolute;
    top: 20px;
    right: 20px;
    display: flex;
    align-items: center;
    border: 1px solid var(--color-border);
    border-radius: 20px;
    padding: 4px 8px 4px 12px;
    background: transparent;
    cursor: pointer;
    transition: var(--transition-smooth);
}

.lang-dropdown-container:hover {
    border-color: var(--color-text);
}

.lang-dropdown {
    appearance: none;
    -webkit-appearance: none;
    background: transparent;
    border: none;
    color: var(--color-text);
    font-family: 'Outfit', sans-serif;
    font-size: 11px;
    font-weight: 500;
    letter-spacing: 0.1em;
    cursor: pointer;
    padding-right: 4px;
    outline: none;
}

.lang-chevron {
    color: var(--color-text);
    pointer-events: none;
}"""

if old_css in css:
    css = css.replace(old_css, new_css)
else:
    css += "\n\n" + new_css

with open('static/style.css', 'w') as f:
    f.write(css)

print("Updated style.css for dropdown")
