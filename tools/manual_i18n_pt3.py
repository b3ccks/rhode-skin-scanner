import re

with open('static/index.html', 'r') as f:
    html = f.read()

mapping = {
    "Cominciamo con alcune informazioni di carattere generale sulla tua età ed esperienza dermatologica.": ("step1_desc", "Let's start with some general information about your age and dermatological experience."),
    "Qual è la tua percezione personale riguardo al comportamento quotidiano della tua pelle?": ("step2_desc", "What is your personal perception of your skin's daily behavior?"),
    "Seleziona le tue preoccupazioni principali ed eventuali allergie per formulare la ricetta chimica più sicura.": ("step5_desc", "Select your main concerns and any allergies to formulate the safest chemical recipe.")
}

for it_text, (key, en_text) in mapping.items():
    clean_it = it_text.replace('(', r'\(').replace(')', r'\)').replace('"', r'"').replace('?', r'\?')
    pattern = r'(?<!data-i18n="' + key + r'">)\s*' + clean_it + r'\s*'
    
    def replacer(match):
        return f'\n<span data-i18n="{key}">{it_text}</span>\n'
        
    html = re.sub(pattern, replacer, html)

with open('static/index.html', 'w') as f:
    f.write(html)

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

print("Mapped index.html and app.js pt3")
