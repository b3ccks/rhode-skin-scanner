import re

with open('static/app.js', 'r') as f:
    js = f.read()

# Replace flex-direction: row with flex-direction: column in the card
old_card = 'style="display: flex; flex-direction: row; gap: 20px; align-items: stretch; page-break-inside: avoid;"'
new_card = 'style="display: flex; flex-direction: column; gap: 15px; align-items: center; text-align: center; page-break-inside: avoid;"'
js = js.replace(old_card, new_card)

# Also fix the inner text div to center it
old_inner = '<div style="flex: 1; display: flex; flex-direction: column; justify-content: flex-start;">'
new_inner = '<div style="flex: 1; display: flex; flex-direction: column; justify-content: flex-start; align-items: center;">'
js = js.replace(old_inner, new_inner)

with open('static/app.js', 'w') as f:
    f.write(js)

with open('static/style.css', 'r') as f:
    css = f.read()

# Fix the questionnaire circles
# Hide radio and checkbox ::before pseudo-elements
old_radio_before = '.custom-radio span::before {\n    content: "";'
new_radio_before = '.custom-radio span::before {\n    display: none;\n    content: "";'
css = css.replace(old_radio_before, new_radio_before)

old_check_before = '.custom-checkbox span::before {\n    content: "";'
new_check_before = '.custom-checkbox span::before {\n    display: none;\n    content: "";'
css = css.replace(old_check_before, new_check_before)

# Add custom background colors for selected state
css += "\n\n/* Custom selected state for inputs without circles */\n"
css += ".custom-radio:has(input[type='radio']:checked), .custom-checkbox:has(input[type='checkbox']:checked) {\n"
css += "    background-color: var(--color-text);\n"
css += "    color: var(--color-bg);\n"
css += "    border-color: var(--color-text);\n"
css += "}\n"

# Remove the bold span styling for checked state since the whole pill changes color
css = css.replace('.custom-radio input[type="radio"]:checked + span {\n    font-weight: 500;\n}', '')
css = css.replace('.custom-checkbox input[type="checkbox"]:checked + span {\n    font-weight: 500;\n}', '')

with open('static/style.css', 'w') as f:
    f.write(css)

print("Updated app.js and style.css for UI fixes")
