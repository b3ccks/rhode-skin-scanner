import re

with open('static/index.html', 'r') as f:
    html = f.read()

mapping = {
    "skin diagnostic scan": ("hdr_sub", "skin diagnostic scan"),
    "rhode skin lab": ("hdr_lab", "rhode skin lab"),
    "1. Informazioni di Base": ("step1_t", "1. Basic Information"),
    "Adolescente (12-19)": ("step1_a1", "Teenager (12-19)"),
    "20 - 29 anni": ("step1_a2", "20 - 29 years"),
    "30 - 39 anni": ("step1_a3", "30 - 39 years"),
    "40 - 49 anni": ("step1_a4", "40 - 49 years"),
    "50\\+ anni": ("step1_a5", "50+ years"),
    "Sei mai stata/o da un dermatologo per problemi di pelle\\?": ("step1_q2", "Have you ever seen a dermatologist for skin issues?"),
    "Sì, regolarmente o in passato": ("step1_a6", "Yes, regularly or in the past"),
    "2. Autovalutazione della Pelle": ("step2_t", "2. Skin Self-Assessment"),
    "Che tipo di pelle ritieni di avere\\?": ("step2_q", "What skin type do you think you have?"),
    "3. Routine Attuale": ("step3_t", "3. Current Routine"),
    "Utilizzi già prodotti per la skincare con regolarità\\?": ("step3_q1", "Do you already use skincare products regularly?"),
    "Sì, quotidianamente": ("step3_a1", "Yes, daily"),
    "Quanti prodotti applichi solitamente nella tua routine quotidiana\\?": ("step3_q2", "How many products do you usually apply in your daily routine?"),
    "Essenziale \\(solo detergente \\+ idratante\\)": ("step3_a2", "Essential (cleanser + moisturizer only)"),
    "Standard \\(detergente, tonico, siero, crema\\)": ("step3_a3", "Standard (cleanser, toner, serum, cream)"),
    "Avanzata \\(molteplici sieri, oli, maschere, contorno occhi\\)": ("step3_a4", "Advanced (multiple serums, oils, masks, eye contour)"),
    "4. Tendenza alle Imperfezioni": ("step4_t", "4. Blemish Tendency"),
    "Con quale frequenza ti capita di notare la comparsa di brufoli o punti neri\\?": ("step4_q", "How often do you notice breakouts or blackheads?"),
    "5. Sensibilità": ("step5_t", "5. Sensitivity"),
    "Quali sono le tue preoccupazioni principali\\? \\(Seleziona tutto ciò che si applica\\)": ("step5_q1", "What are your main concerns? (Select all that apply)"),
    "Arrossamento / Capillari visibili": ("step5_a1", "Redness / Visible capillaries"),
    "Zone secche / Desquamazione localizzata": ("step5_a2", "Dry patches / Localized flaking"),
    "Occhiaie / Sguardo affaticato": ("step5_a3", "Dark circles / Tired eyes"),
    "Hai allergie note a frutta a guscio o ingredienti botanici\\?": ("step5_q2", "Do you have known allergies to nuts or botanical ingredients?"),
    "Sì, ho delle allergie": ("step5_a4", "Yes, I have allergies"),
    "6. Esposizione Solare": ("step6_t", "6. Sun Exposure"),
    "Con quale frequenza applichi la protezione solare \\(SPF\\)\\?": ("step6_q", "How often do you apply sunscreen (SPF)?"),
    "7. Fattori di Stile di Vita": ("step7_t", "7. Lifestyle Factors"),
    "Come descriveresti il tuo livello di stress e riposo attuale\\?": ("step7_q", "How would you describe your current stress and rest levels?"),
    "8. Preferenze di Texture": ("step8_t", "8. Texture Preferences"),
    "Quale finish e texture preferisci sul viso\\?": ("step8_q", "What finish and texture do you prefer on your face?"),
    "9. Obiettivo Principale": ("step9_t", "9. Primary Goal"),
    "Seleziona il tuo obiettivo primario:": ("step9_q", "Select your primary goal:"),
    "INDIETRO": ("btn_back", "BACK"),
    "© 2026 rhode skin face scanner system.": ("footer_sys", "© 2026 rhode skin face scanner system.")
}

for it_text, (key, en_text) in mapping.items():
    # Only replace if not already wrapped in span data-i18n
    # Need to be careful with exact replacement.
    # The string might be part of an innerHTML so let's replace `>Text<` with `><span data-i18n="key">Text</span><`
    # Or just replace the string itself if it's isolated.
    # Actually, we can just replace the string with <span data-i18n="key">String</span> 
    # but we only replace it if it is NOT preceded by `data-i18n="key">`
    clean_it = it_text.replace('\\', '')
    pattern = r'(?<!data-i18n="' + key + r'">)' + it_text
    html = re.sub(pattern, f'<span data-i18n="{key}">{clean_it}</span>', html)

with open('static/index.html', 'w') as f:
    f.write(html)

print("Mapped index.html")
