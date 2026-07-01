import re

with open('static/index.html', 'r') as f:
    html = f.read()

reps = {
    "Illuminazione insufficiente. Avvicinati a una fonte di luce.": '<span data-i18n="hud_light">Illuminazione insufficiente. Avvicinati a una fonte di luce.</span>',
    "AVVIA LA VIDEOCAMERA": '<span data-i18n="hud_start">AVVIA LA VIDEOCAMERA</span>',
    "IN ATTESA": '<span data-i18n="hud_wait">IN ATTESA</span>',
    "MICRO-ZOOM ATTIVO": '<span data-i18n="hud_zoom">MICRO-ZOOM ATTIVO</span>',
    "ANALISI FISIOLOGICA IN TEMPO REALE": '<span data-i18n="rt_title">ANALISI FISIOLOGICA IN TEMPO REALE</span>',
    "La videocamera rileva i parametri epidermici in parallelo alla compilazione del questionario. Mantieni il viso centrato.": '<span data-i18n="rt_desc">La videocamera rileva i parametri epidermici in parallelo alla compilazione del questionario. Mantieni il viso centrato.</span>',
    "IDRATAZIONE EPIDERMICA": '<span data-i18n="metric_hyd">IDRATAZIONE EPIDERMICA</span>',
    "SEBO": '<span data-i18n="metric_oil">SEBO</span>',
    "ERITEMA": '<span data-i18n="metric_red">ERITEMA</span>',
    "TEXTURE": '<span data-i18n="metric_tex">TEXTURE</span>',
    "Stato Connessione:": '<span data-i18n="conn_state">Stato Connessione:</span>',
    "DISCONNESSO": '<span data-i18n="conn_disc">DISCONNESSO</span>',
    "CONNESSO": '<span data-i18n="conn_conn">CONNESSO</span>',
    '<span><span data-i18n="no">No</span>, mai</span>': '<span data-i18n="ans_no_never">No, mai</span>',
    '<span><span data-i18n="dry">Secca</span> (tira, si squama facilmente)</span>': '<span data-i18n="ans_dry_desc">Secca (tira, si squama facilmente)</span>',
    '<span><span data-i18n="oily">Grassa</span> (lucida su tutto il viso, pori dilatati)</span>': '<span data-i18n="ans_oily_desc">Grassa (lucida su tutto il viso, pori dilatati)</span>',
    '<span><span data-i18n="combo">Mista</span> (lucida sulla zona T, secca/normale sulle guance)</span>': '<span data-i18n="ans_combo_desc">Mista (lucida sulla zona T, secca/normale sulle guance)</span>',
    '<span><span data-i18n="sensitive">Sensibile</span> (arrossamenti frequenti, bruciore con prodotti)</span>': '<span data-i18n="ans_sens_desc">Sensibile (arrossamenti frequenti, bruciore con prodotti)</span>',
    '<span><span data-i18n="no">No</span>rmale (equilibrata, senza particolari problemi)</span>': '<span data-i18n="ans_norm_desc">Normale (equilibrata, senza particolari problemi)</span>',
    "Raccontaci le tue abitudini attuali riguardo all'utilizzo di cosmetici nella vita di tutti i giorni.": '<span data-i18n="desc_routine">Raccontaci le tue abitudini attuali riguardo all\'utilizzo di cosmetici nella vita di tutti i giorni.</span>',
    '<span><span data-i18n="no">No</span>, solo occasionalmente o mai</span>': '<span data-i18n="ans_no_occ">No, solo occasionalmente o mai</span>',
    "Misuriamo la frequenza e la natura degli sfoghi cutanei o delle ostruzioni dei pori.": '<span data-i18n="desc_acne">Misuriamo la frequenza e la natura degli sfoghi cutanei o delle ostruzioni dei pori.</span>',
    '<span><span data-i18n="rarely">Raramente</span> (meno di uno al mese)</span>': '<span data-i18n="ans_acne_rare">Raramente (meno di uno al mese)</span>',
    '<span><span data-i18n="occasionally">Occasionalmente</span> (legati a stress, ciclo ormonale o alimentazione)</span>': '<span data-i18n="ans_acne_occ">Occasionalmente (legati a stress, ciclo ormonale o alimentazione)</span>',
    '<span><span data-i18n="frequently">Frequentemente</span> (sfoghi costanti, imperfezioni attive continue)</span>': '<span data-i18n="ans_acne_freq">Frequentemente (sfoghi costanti, imperfezioni attive continue)</span>',
    '<span><span data-i18n="puffiness">Borse sotto gli occhi</span> / Gonfiore</span>': '<span data-i18n="ans_puff">Borse sotto gli occhi / Gonfiore</span>',
    '<span><span data-i18n="no">No</span>, nessuna allergia</span>': '<span data-i18n="ans_no_allergy">No, nessuna allergia</span>',
    "I danni UV sono una delle cause principali del degrado della barriera cutanea.": '<span data-i18n="desc_uv">I danni UV sono una delle cause principali del degrado della barriera cutanea.</span>',
    '<span><span data-i18n="daily">Tutti i giorni</span>, religiosamente</span>': '<span data-i18n="ans_uv_daily">Tutti i giorni, religiosamente</span>',
    "<span>Spesso, specialmente in estate o se esco</span>": '<span data-i18n="ans_uv_often">Spesso, specialmente in estate o se esco</span>',
    '<span><span data-i18n="rarely">Raramente</span>, solo al mare o in vacanza</span>': '<span data-i18n="ans_uv_rare">Raramente, solo al mare o in vacanza</span>',
    "La pelle riflette l'ambiente interno. Valutiamo i fattori di stress ossidativo.": '<span data-i18n="desc_lifestyle">La pelle riflette l\'ambiente interno. Valutiamo i fattori di stress ossidativo.</span>',
    "Per una routine piacevole, è fondamentale scegliere formule con cui ti senti a tuo agio.": '<span data-i18n="desc_texture">Per una routine piacevole, è fondamentale scegliere formule con cui ti senti a tuo agio.</span>',
    "Qual è il traguardo numero uno che vuoi raggiungere con questa routine rhode?": '<span data-i18n="desc_goal">Qual è il traguardo numero uno che vuoi raggiungere con questa routine rhode?</span>',
    "la tua ricetta rhode": '<span data-i18n="res_title">la tua ricetta rhode</span>',
    "Sulla base delle scansioni del viso e delle risposte biologiche, abbiamo calcolato la combinazione ideale di attivi chimici per ristabilire la salute della tua barriera cutanea.": '<span data-i18n="res_desc">Sulla base delle scansioni del viso e delle risposte biologiche, abbiamo calcolato la combinazione ideale di attivi chimici per ristabilire la salute della tua barriera cutanea.</span>',
    "SALUTE BARRIERA": '<span data-i18n="res_health">SALUTE BARRIERA</span>',
    "TIPO DI PELLE RILEVATO:": '<span data-i18n="res_type">TIPO DI PELLE RILEVATO:</span>',
    "Calcolando...": '<span data-i18n="res_calc">Calcolando...</span>',
    "Valutazione Fisiologica": '<span data-i18n="res_phys">Valutazione Fisiologica</span>',
    "IL TUO PROGRAMMA QUOTIDIANO Personalizzato": '<span data-i18n="cat_title">IL TUO PROGRAMMA QUOTIDIANO Personalizzato</span>',
    "Layering consigliato dei prodotti in base alla stabilità chimica delle formule.": '<span data-i18n="cat_desc">Layering consigliato dei prodotti in base alla stabilità chimica delle formule.</span>',
    "Tutti i diritti riservati.": '<span data-i18n="footer_rights">Tutti i diritti riservati.</span>'
}

for k, v in reps.items():
    html = html.replace(k, v)

broken_disclaimer = """<p class="disclaimer"><span data-i18n="disclaimer">Tutti i prodotti rhode sono testati dermatologicamente, vegani, cruelty-free, senza glutine e sviluppati in collaborazione con chimici e scienziati cosmetici. Si consiglia sempre un patch-test preventivo prima dell'inserimento stabile in routine.</span>, vegani, cruelty-free, senza glutine e sviluppati in collaborazione con chimici e scienziati cosmetici. Si consiglia sempre un patch-test preventivo prima dell'inserimento stabile in routine.</p>"""
fixed_disclaimer = """<p class="disclaimer" data-i18n="disclaimer">Tutti i prodotti rhode sono testati dermatologicamente, vegani, cruelty-free, senza glutine e sviluppati in collaborazione con chimici e scienziati cosmetici. Si consiglia sempre un patch-test preventivo prima dell'inserimento stabile in routine.</p>"""
html = html.replace(broken_disclaimer, fixed_disclaimer)

with open('static/index.html', 'w') as f:
    f.write(html)
