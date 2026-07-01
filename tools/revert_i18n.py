import re

with open('static/index.html', 'r') as f:
    html = f.read()

# 1. Unwrap auto_i18n spans
html = re.sub(r'<span data-i18n="auto_i18n_\d+">(.*?)</span>', r'\1', html)

# 2. Unwrap specific manual spans I added
keys_to_remove = [
    'step2_q', 'step3_q', 'step4_q1', 'step4_q2', 'step5_q', 'step6_q', 'step6_q2', 
    'step7_q', 'step8_q', 'lifestyle_balanced', 'lifestyle_stress', 'lifestyle_dehydrated', 
    'step9_q1', 'texture_lightweight', 'texture_dewy', 'texture_rich', 'step9_q2', 
    'goal_barrier', 'goal_glow', 'goal_anti', 'goal_acne', 'yes', 'no', 'less_3', 
    'between_3_5', 'more_5', 'btn_back'
]

for key in keys_to_remove:
    html = re.sub(r'<span data-i18n="' + key + r'">(.*?)</span>', r'\1', html)

with open('static/index.html', 'w') as f:
    f.write(html)


with open('static/app.js', 'r') as f:
    js = f.read()

# Remove lines from app.js that contain auto_i18n or the manual keys
new_lines = []
for line in js.splitlines():
    # If the line defines a translation key we added, skip it
    skip = False
    if 'auto_i18n_' in line:
        skip = True
    else:
        for key in keys_to_remove:
            # Look for exact key definition like `step2_q:` or `"step2_q":`
            if re.search(r'\b' + key + r':\s*"', line):
                skip = True
                break
    if not skip:
        new_lines.append(line)

with open('static/app.js', 'w') as f:
    f.write('\n'.join(new_lines))

print("Reverted translations to state before the massive sweep.")
