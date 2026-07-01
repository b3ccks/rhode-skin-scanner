import re

with open('static/index.html', 'r') as f:
    html = f.read()

mapping = {
    "Equilibrato (dormo regolarmente, bevo abbastanza acqua)": ("step7_a1", "Balanced (regular sleep, enough water)"),
    "Stressato (poche ore di sonno, alta tensione)": ("step7_a2", "Stressed (few hours of sleep, high tension)"),
    "Disidratato (dimentico spesso di bere acqua durante il giorno)": ("step7_a3", "Dehydrated (often forget to drink water)"),
    "Leggero e fluido (assorbimento rapido, finish opaco/naturale)": ("step8_a1", "Lightweight and fluid (fast absorption, natural finish)"),
    "Glazed e luminoso (effetto glow bagnato, sieri gel)": ("step8_a2", "Glazed and luminous (dewy glow effect, gel serums)"),
    "Ricco e avvolgente (creme dense, burri protettivi)": ("step8_a3", "Rich and comforting (thick creams, protective butters)"),
    "Riparazione Barriera (lenire, proteggere, curare irritazioni)": ("step9_a1", "Barrier Repair (soothe, protect, heal irritations)"),
    "Dewy Glow (massima idratazione, luminosità, pelle \"glass skin\")": ("step9_a2", "Dewy Glow (maximum hydration, radiance, \"glass skin\")"),
    "Anti-Aging Preventivo (rassodare, levigare linee sottili)": ("step9_a3", "Preventive Anti-Aging (firm, smooth fine lines)"),
    "Controllo Imperfezioni (texture liscia, pori purificati)": ("step9_a4", "Blemish Control (smooth texture, purified pores)")
}

for it_text, (key, en_text) in mapping.items():
    clean_it = it_text.replace('(', r'\(').replace(')', r'\)').replace('"', r'"')
    pattern = r'(?<!data-i18n="' + key + r'">)\s*' + clean_it + r'\s*'
    # The text is floating in the html, maybe with leading/trailing newlines/spaces.
    # We will use re.sub but be careful.
    
    # Custom replace string to keep formatting
    def replacer(match):
        return f'\n<span data-i18n="{key}">{it_text}</span>\n'
        
    html = re.sub(pattern, replacer, html)

with open('static/index.html', 'w') as f:
    f.write(html)

# Also update app.js
with open('static/app.js', 'r') as f:
    js = f.read()

it_str = ""
en_str = ""
for it_text, (key, en_text) in mapping.items():
    safe_it = it_text.replace('"', '\\"')
    safe_en = en_text.replace('"', '\\"')
    it_str += f'        {key}: "{safe_it}",\n'
    en_str += f'        {key}: "{safe_en}",\n'

js = js.replace('btn_start: "Avvia Scansione",', 'btn_start: "Avvia Scansione",\n' + it_str)
js = js.replace('btn_start: "Start Scan",', 'btn_start: "Start Scan",\n' + en_str)
js = js.replace('btn_start: "Démarrer l\'Analyse",', 'btn_start: "Démarrer l\'Analyse",\n' + it_str)

with open('static/app.js', 'w') as f:
    f.write(js)

print("Mapped index.html and app.js pt2")
