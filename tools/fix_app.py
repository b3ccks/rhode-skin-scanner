import re

with open('static/app.js', 'r') as f:
    js = f.read()

# Extract the dictionary block we appended earlier to move it to the top!
dict_match = re.search(r'(// --- i18n Translation Logic ---.*)', js, re.DOTALL)
if dict_match:
    dict_code = dict_match.group(1)
    js = js.replace(dict_code, '')
    js = dict_code + '\n\n' + js

# Add lang to API fetch
js = js.replace(
    'scan_results: finalMetrics',
    'scan_results: finalMetrics,\n                    lang: currentLang'
)

# Store report globally to allow re-render on lang switch
js = js.replace(
    'function renderSkincareReport(report) {',
    'function renderSkincareReport(report) {\n        window.lastReport = report;\n        const dict = translations[currentLang];'
)

# Update chart labels
js = js.replace(
    "labels: ['Oggi', 'Giorno 7', 'Giorno 14', 'Giorno 21', 'Giorno 30']",
    "labels: [dict.chart_label_today, dict.chart_label_day + ' 7', dict.chart_label_day + ' 14', dict.chart_label_day + ' 21', dict.chart_label_day + ' 30']"
)
js = js.replace(
    "label: 'Punteggio Salute della Barriera'",
    "label: dict.chart_label_title"
)

# Fix loading strings in btnNext
js = js.replace('statusText.innerText = "Incrociando i dati biometrici...";', 'statusText.innerText = translations[currentLang].loading_1;')
js = js.replace('statusText.innerText = "Sintetizzando il profilo lipidico...";', 'statusText.innerText = translations[currentLang].loading_2;')
js = js.replace('statusText.innerText = "Formulando la ricetta chimica su misura...";', 'statusText.innerText = translations[currentLang].loading_3;')
js = js.replace('btnNext.innerText = "GENERA RAPPORTO FISIOLOGICO";', 'btnNext.innerText = translations[currentLang].btn_next;')

with open('static/app.js', 'w') as f:
    f.write(js)

print("Fixed app.js logic")
