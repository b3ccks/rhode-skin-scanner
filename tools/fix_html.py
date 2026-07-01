import re

with open('static/index.html', 'r') as f:
    html = f.read()

# 1. Fix doctype
html = re.sub(r'<span data-i18n="auto_i18n_\d+">html</span>', '<!DOCTYPE html>', html)

# 2. Fix title
html = re.sub(r'<title><span data-i18n="auto_i18n_\d+">(.*?)</span></title>', r'<title>\1</title>', html)

# Known comments list
comments = [
    "Google Fonts: Outfit (luxury minimalist geometric sans-serif)",
    "Chart.js for Historical Tracker",
    "html2pdf for PDF Generation",
    "Loading Screen Overlay (Hidden by default)",
    "TOP SECTION: Webcam Feed, Scanning Overlay & Real-time Metrics Dashboard",
    "Camera & Scanner Interface",
    "Dark Environment Warning Overlay",
    "Invisible HTML Video representing raw camera input",
    "Canvas drawn overlay on top of the webcam feed",
    "Scanner Lines Overlay",
    "Live Scanner HUD Info",
    "Scan Progress Bar",
    "Camera Control Trigger",
    "Zoomed-in crop overlay displaying close-up texture under analysis",
    "Real-Time Metrics HUD Dashboard",
    "MIDDLE SECTION: The Rhode Consultation Questionnaire (Interactive Multi-step)",
    "Stepped Timeline Progress Tracker",
    "Form Container",
    "STEP 1: Baseline Context",
    "STEP 2: Skin Self-Assessment",
    "STEP 3: Current Skincare Routine",
    "STEP 4: Breakout & Acne Profile",
    "STEP 5: Sensitivities & Skin Concerns",
    "STEP 6: Sun Exposure",
    "STEP 7: Lifestyle Factors",
    "STEP 8: Texture Preferences",
    "STEP 9: Primary Goal",
    "Step Navigation Controls",
    "BOTTOM SECTION: Results prescription, diagnosis, and Rhode recommended catalog (revealed after scan)",
    "Skin Diagnostic Summary Dashboard",
    "Health Ring Score Graph",
    "Analysis Summary Report",
    "Filled in dynamically by script",
    "Recommended Skincare Routine Catalog",
    "Product recommendation cards will be populated here by javascript",
    "Historical Tracker / Predictive Chart",
    "Download PDF Action",
    "Socket connection and frontend logic scripts"
]

# 3. Restore comments
for c in comments:
    # Need to match the span wrapping this exact text. Note that bs4 might have escaped & to &amp;
    # so we should use regex that matches the text flexibly.
    # Actually, simpler: find `<span data-i18n="auto_i18n_xxx">c</span>`
    safe_c = re.escape(c).replace('&', '&amp;')
    html = re.sub(r'<span data-i18n="auto_i18n_\d+">\s*' + safe_c + r'\s*</span>', f'<!-- {c} -->', html)

# 4. Check for any leftover auto_i18n that shouldn't be there, like inside <option>
# I ignored option tags in the script, so they should be fine.

with open('static/index.html', 'w') as f:
    f.write(html)

print("Restored doctype, title, and comments.")
