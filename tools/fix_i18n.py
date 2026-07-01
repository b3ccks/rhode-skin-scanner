import re

with open('static/index.html', 'r') as f:
    html = f.read()

reps = {
    "Sei mai stata/o da un dermatologo per problemi di pelle?": '<span data-i18n="step2_q">Sei mai stata/o da un dermatologo per problemi di pelle?</span>',
    "Che tipo di pelle ritieni di avere?": '<span data-i18n="step3_q">Che tipo di pelle ritieni di avere?</span>',
    "Utilizzi già prodotti per la skincare con regolarità?": '<span data-i18n="step4_q1">Utilizzi già prodotti per la skincare con regolarità?</span>',
    "Quanti prodotti applichi solitamente nella tua routine quotidiana?": '<span data-i18n="step4_q2">Quanti prodotti applichi solitamente nella tua routine quotidiana?</span>',
    "Con quale frequenza ti capita di notare la comparsa di brufoli o punti neri?": '<span data-i18n="step5_q">Con quale frequenza ti capita di notare la comparsa di brufoli o punti neri?</span>',
    "Quali sono le tue preoccupazioni principali? (Seleziona tutto ciò che si applica)": '<span data-i18n="step6_q">Quali sono le tue preoccupazioni principali? (Seleziona tutto ciò che si applica)</span>',
    "Hai allergie note a frutta a guscio o ingredienti botanici?": '<span data-i18n="step6_q2">Hai allergie note a frutta a guscio o ingredienti botanici?</span>',
    "Con quale frequenza applichi la protezione solare (SPF)?": '<span data-i18n="step7_q">Con quale frequenza applichi la protezione solare (SPF)?</span>',
    "Come descriveresti il tuo livello di stress e riposo attuale?": '<span data-i18n="step8_q">Come descriveresti il tuo livello di stress e riposo attuale?</span>',
    "<span>Equilibrato (dormo regolarmente, bevo abbastanza acqua)</span>": '<span data-i18n="lifestyle_balanced">Equilibrato (dormo regolarmente, bevo abbastanza acqua)</span>',
    "<span>Stressato (poche ore di sonno, alta tensione)</span>": '<span data-i18n="lifestyle_stress">Stressato (poche ore di sonno, alta tensione)</span>',
    "<span>Disidratato (dimentico spesso di bere acqua durante il giorno)</span>": '<span data-i18n="lifestyle_dehydrated">Disidratato (dimentico spesso di bere acqua durante il giorno)</span>',
    "Quale finish e texture preferisci sul viso?": '<span data-i18n="step9_q1">Quale finish e texture preferisci sul viso?</span>',
    "<span>Leggero e fluido (assorbimento rapido, finish opaco/naturale)</span>": '<span data-i18n="texture_lightweight">Leggero e fluido (assorbimento rapido, finish opaco/naturale)</span>',
    "<span>Glazed e luminoso (effetto glow bagnato, sieri gel)</span>": '<span data-i18n="texture_dewy">Glazed e luminoso (effetto glow bagnato, sieri gel)</span>',
    "<span>Ricco e avvolgente (creme dense, burri protettivi)</span>": '<span data-i18n="texture_rich">Ricco e avvolgente (creme dense, burri protettivi)</span>',
    "Seleziona il tuo obiettivo primario:": '<span data-i18n="step9_q2">Seleziona il tuo obiettivo primario:</span>',
    "<span>Riparazione Barriera (lenire, proteggere, curare irritazioni)</span>": '<span data-i18n="goal_barrier">Riparazione Barriera (lenire, proteggere, curare irritazioni)</span>',
    '<span>Dewy Glow (massima idratazione, luminosità, pelle "glass skin")</span>': '<span data-i18n="goal_glow">Dewy Glow (massima idratazione, luminosità, pelle "glass skin")</span>',
    "<span>Anti-Aging Preventivo (rassodare, levigare linee sottili)</span>": '<span data-i18n="goal_anti">Anti-Aging Preventivo (rassodare, levigare linee sottili)</span>',
    "<span>Controllo Imperfezioni (texture liscia, pori purificati)</span>": '<span data-i18n="goal_acne">Controllo Imperfezioni (texture liscia, pori purificati)</span>',
    "<span>Sì</span>": '<span data-i18n="yes">Sì</span>',
    "<span>No</span>": '<span data-i18n="no">No</span>',
    "<span>Meno di 3</span>": '<span data-i18n="less_3">Meno di 3</span>',
    "<span>Tra 3 e 5</span>": '<span data-i18n="between_3_5">Tra 3 e 5</span>',
    "<span>Più di 5</span>": '<span data-i18n="more_5">Più di 5</span>',
    ">INDIETRO<": '> <span data-i18n="btn_back">INDIETRO</span> <'
}

for k, v in reps.items():
    html = html.replace(k, v)

with open('static/index.html', 'w') as f:
    f.write(html)

print("index.html fully translated")
