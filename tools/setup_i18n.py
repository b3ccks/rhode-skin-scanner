import re

with open('static/index.html', 'r') as f:
    html = f.read()

# Dictionary of replacements to add data-i18n tags and English/French text
replacements = {
    ">Calibra Telecamera<": " data-i18n=\"btn_calibrate\">Calibra Telecamera<",
    ">Avvia Scansione<": " data-i18n=\"btn_start\">Avvia Scansione<",
    "Analisi Fisiologica della Pelle": "<span data-i18n=\"title_analysis\">Analisi Fisiologica della Pelle</span>",
    "Scannerizza il tuo viso per ottenere una prescrizione dermatologica su misura.": "<span data-i18n=\"subtitle_analysis\">Scannerizza il tuo viso per ottenere una prescrizione dermatologica su misura.</span>",
    "Passo 1 di 9: Età Biologica": "<span data-i18n=\"step1_title\">Passo 1 di 9: Età Biologica</span>",
    "Qual è la tua fascia d'età?": "<span data-i18n=\"step1_q\">Qual è la tua fascia d'età?</span>",
    "Passo 2 di 9: Supporto Clinico": "<span data-i18n=\"step2_title\">Passo 2 di 9: Supporto Clinico</span>",
    "Sei attualmente in cura da un dermatologo?": "<span data-i18n=\"step2_q\">Sei attualmente in cura da un dermatologo?</span>",
    "Sì": "<span data-i18n=\"yes\">Sì</span>",
    "No": "<span data-i18n=\"no\">No</span>",
    "Passo 3 di 9: Autovalutazione": "<span data-i18n=\"step3_title\">Passo 3 di 9: Autovalutazione</span>",
    "Come descriveresti la tua pelle?": "<span data-i18n=\"step3_q\">Come descriveresti la tua pelle?</span>",
    "Secca": "<span data-i18n=\"dry\">Secca</span>",
    "Grassa": "<span data-i18n=\"oily\">Grassa</span>",
    "Mista": "<span data-i18n=\"combo\">Mista</span>",
    "Sensibile": "<span data-i18n=\"sensitive\">Sensibile</span>",
    "Normale": "<span data-i18n=\"normal\">Normale</span>",
    "Passo 4 di 9: Routine Attuale": "<span data-i18n=\"step4_title\">Passo 4 di 9: Routine Attuale</span>",
    "Segui già una skincare routine quotidiana?": "<span data-i18n=\"step4_q\">Segui già una skincare routine quotidiana?</span>",
    "Quanti prodotti usi in media?": "<span data-i18n=\"step4_q2\">Quanti prodotti usi in media?</span>",
    "Passo 5 di 9: Tendenza Acneica": "<span data-i18n=\"step5_title\">Passo 5 di 9: Tendenza Acneica</span>",
    "Con quale frequenza hai imperfezioni o brufoli?": "<span data-i18n=\"step5_q\">Con quale frequenza hai imperfezioni o brufoli?</span>",
    "Raramente": "<span data-i18n=\"rarely\">Raramente</span>",
    "Occasionalmente": "<span data-i18n=\"occasionally\">Occasionalmente</span>",
    "Frequentemente": "<span data-i18n=\"frequently\">Frequentemente</span>",
    "Passo 6 di 9: Sensibilità Specifiche": "<span data-i18n=\"step6_title\">Passo 6 di 9: Sensibilità Specifiche</span>",
    "Seleziona le problematiche che riscontri (opzionale):": "<span data-i18n=\"step6_q\">Seleziona le problematiche che riscontri (opzionale):</span>",
    "Rossori": "<span data-i18n=\"redness\">Rossori</span>",
    "Macchie secche": "<span data-i18n=\"dry_patches\">Macchie secche</span>",
    "Occhiaie scure": "<span data-i18n=\"dark_circles\">Occhiaie scure</span>",
    "Borse sotto gli occhi": "<span data-i18n=\"puffiness\">Borse sotto gli occhi</span>",
    "Passo 7 di 9: Protezione Solare": "<span data-i18n=\"step7_title\">Passo 7 di 9: Protezione Solare</span>",
    "Usi la protezione solare (SPF)?": "<span data-i18n=\"step7_q\">Usi la protezione solare (SPF)?</span>",
    "Tutti i giorni": "<span data-i18n=\"daily\">Tutti i giorni</span>",
    "Spesso (in estate)": "<span data-i18n=\"often\">Spesso (in estate)</span>",
    "Raramente / Mai": "<span data-i18n=\"never\">Raramente / Mai</span>",
    "Passo 8 di 9: Stile di Vita & Idratazione": "<span data-i18n=\"step8_title\">Passo 8 di 9: Stile di Vita & Idratazione</span>",
    "Quale affermazione descrive meglio il tuo stile di vita recente?": "<span data-i18n=\"step8_q\">Quale affermazione descrive meglio il tuo stile di vita recente?</span>",
    "Equilibrato e dormo a sufficienza": "<span data-i18n=\"balanced\">Equilibrato e dormo a sufficienza</span>",
    "Alto stress e/o mancanza di sonno": "<span data-i18n=\"stress\">Alto stress e/o mancanza di sonno</span>",
    "Bevo poca acqua / Fumo": "<span data-i18n=\"dehydrated\">Bevo poca acqua / Fumo</span>",
    "Passo 9 di 9: Obiettivi e Texture": "<span data-i18n=\"step9_title\">Passo 9 di 9: Obiettivi e Texture</span>",
    "Qual è la texture che preferisci in una crema?": "<span data-i18n=\"step9_q1\">Qual è la texture che preferisci in una crema?</span>",
    "Leggera (Gel/Lozione)": "<span data-i18n=\"lightweight\">Leggera (Gel/Lozione)</span>",
    "Luminosa (Effetto Glazed)": "<span data-i18n=\"dewy\">Luminosa (Effetto Glazed)</span>",
    "Ricca (Crema corposa/Balsamo)": "<span data-i18n=\"rich\">Ricca (Crema corposa/Balsamo)</span>",
    "Qual è il tuo obiettivo principale?": "<span data-i18n=\"step9_q2\">Qual è il tuo obiettivo principale?</span>",
    "Riparare la barriera / Idratazione": "<span data-i18n=\"goal_barrier\">Riparare la barriera / Idratazione</span>",
    "Pelle luminosa e rimpolpata (Glow)": "<span data-i18n=\"goal_glow\">Pelle luminosa e rimpolpata (Glow)</span>",
    "Prevenzione rughe (Anti-aging)": "<span data-i18n=\"goal_anti\">Prevenzione rughe (Anti-aging)</span>",
    "Controllo imperfezioni e pori": "<span data-i18n=\"goal_acne\">Controllo imperfezioni e pori</span>",
    ">AVANTI<": " data-i18n=\"btn_next\">AVANTI<",
    "Generazione in corso...": "<span data-i18n=\"generating\">Generazione in corso...</span>",
    "Incrociando i dati biometrici...": "<span data-i18n=\"loading_1\">Incrociando i dati biometrici...</span>",
    "Sintetizzando il profilo lipidico...": "<span data-i18n=\"loading_2\">Sintetizzando il profilo lipidico...</span>",
    "Formulando la ricetta chimica su misura...": "<span data-i18n=\"loading_3\">Formulando la ricetta chimica su misura...</span>",
    "LA TUA ROUTINE RHODE": "<span data-i18n=\"routine_title\">LA TUA ROUTINE RHODE</span>",
    "Prescrizione formulata sui dati della tua barriera cutanea.": "<span data-i18n=\"routine_subtitle\">Prescrizione formulata sui dati della tua barriera cutanea.</span>",
    "PROFILO CUTANEO RILEVATO:": "<span data-i18n=\"profile_detected\">PROFILO CUTANEO RILEVATO:</span>",
    "PUNTEGGIO SALUTE BARRIERA:": "<span data-i18n=\"health_score\">PUNTEGGIO SALUTE BARRIERA:</span>",
    "Rilevamenti Fisiologici:": "<span data-i18n=\"findings_title\">Rilevamenti Fisiologici:</span>",
    "SCARICA LA TUA ROUTINE IN PDF": "<span data-i18n=\"btn_pdf\">SCARICA LA TUA ROUTINE IN PDF</span>",
    "Proiezione Riparazione Barriera": "<span data-i18n=\"chart_title\">Proiezione Riparazione Barriera</span>",
    "Miglioramento stimato nei prossimi 30 giorni seguendo la routine prescritta": "<span data-i18n=\"chart_subtitle\">Miglioramento stimato nei prossimi 30 giorni seguendo la routine prescritta</span>",
    "Tutti i prodotti rhode sono testati dermatologicamente": "<span data-i18n=\"disclaimer\">Tutti i prodotti rhode sono testati dermatologicamente, vegani, cruelty-free, senza glutine e sviluppati in collaborazione con chimici e scienziati cosmetici. Si consiglia sempre un patch-test preventivo prima dell'inserimento stabile in routine.</span>"
}

for k, v in replacements.items():
    html = html.replace(k, v)

with open('static/index.html', 'w') as f:
    f.write(html)

print("Added data-i18n attributes to index.html")
