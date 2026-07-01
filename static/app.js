// --- i18n Translation Logic ---
const translations = {
    it: {
        btn_calibrate: "Calibra Telecamera",
        btn_start: "Avvia Scansione",
        step1_desc: "Cominciamo con alcune informazioni di carattere generale sulla tua età ed esperienza dermatologica.",
        step2_desc: "Qual è la tua percezione personale riguardo al comportamento quotidiano della tua pelle?",
        step5_desc: "Seleziona le tue preoccupazioni principali ed eventuali allergie per formulare la ricetta chimica più sicura.",

        step7_a1: "Equilibrato (dormo regolarmente, bevo abbastanza acqua)",
        step7_a2: "Stressato (poche ore di sonno, alta tensione)",
        step7_a3: "Disidratato (dimentico spesso di bere acqua durante il giorno)",
        step8_a1: "Leggero e fluido (assorbimento rapido, finish opaco/naturale)",
        step8_a2: "Glazed e luminoso (effetto glow bagnato, sieri gel)",
        step8_a3: "Ricco e avvolgente (creme dense, burri protettivi)",
        step9_a1: "Riparazione Barriera (lenire, proteggere, curare irritazioni)",
        step9_a2: "Dewy Glow (massima idratazione, luminosità, pelle \"glass skin\")",
        step9_a3: "Anti-Aging Preventivo (rassodare, levigare linee sottili)",
        step9_a4: "Controllo Imperfezioni (texture liscia, pori purificati)",

        hdr_sub: "skin diagnostic scan",
        hdr_lab: "rhode skin lab",
        step1_t: "1. Informazioni di Base",
        step1_a1: "Adolescente (12-19)",
        step1_a2: "20 - 29 anni",
        step1_a3: "30 - 39 anni",
        step1_a4: "40 - 49 anni",
        step1_a5: "50+ anni",
        step1_q2: "Sei mai stata/o da un dermatologo per problemi di pelle?",
        step1_a6: "Sì, regolarmente o in passato",
        step2_t: "2. Autovalutazione della Pelle",
        step2_q: "Che tipo di pelle ritieni di avere?",
        step3_t: "3. Routine Attuale",
        step3_q1: "Utilizzi già prodotti per la skincare con regolarità?",
        step3_a1: "Sì, quotidianamente",
        step3_q2: "Quanti prodotti applichi solitamente nella tua routine quotidiana?",
        step3_a2: "Essenziale (solo detergente + idratante)",
        step3_a3: "Standard (detergente, tonico, siero, crema)",
        step3_a4: "Avanzata (molteplici sieri, oli, maschere, contorno occhi)",
        step4_t: "4. Tendenza alle Imperfezioni",
        step4_q: "Con quale frequenza ti capita di notare la comparsa di brufoli o punti neri?",
        step5_t: "5. Sensibilità",
        step5_q1: "Quali sono le tue preoccupazioni principali? (Seleziona tutto ciò che si applica)",
        step5_a1: "Arrossamento / Capillari visibili",
        step5_a2: "Zone secche / Desquamazione localizzata",
        step5_a3: "Occhiaie / Sguardo affaticato",
        step5_q2: "Hai allergie note a frutta a guscio o ingredienti botanici?",
        step5_a4: "Sì, ho delle allergie",
        step6_t: "6. Esposizione Solare",
        step6_q: "Con quale frequenza applichi la protezione solare (SPF)?",
        step7_t: "7. Fattori di Stile di Vita",
        step7_q: "Come descriveresti il tuo livello di stress e riposo attuale?",
        step8_t: "8. Preferenze di Texture",
        step8_q: "Quale finish e texture preferisci sul viso?",
        step9_t: "9. Obiettivo Principale",
        step9_q: "Seleziona il tuo obiettivo primario:",
        btn_back: "INDIETRO",
        footer_sys: "© 2026 rhode skin face scanner system.",


        hud_light: "Illuminazione insufficiente. Avvicinati a una fonte di luce.",
        hud_start: "AVVIA LA VIDEOCAMERA",
        hud_wait: "IN ATTESA",
        hud_zoom: "MICRO-ZOOM ATTIVO",
        rt_title: "ANALISI FISIOLOGICA IN TEMPO REALE",
        rt_desc: "La videocamera rileva i parametri epidermici in parallelo alla compilazione del questionario. Mantieni il viso centrato.",
        metric_hyd: "IDRATAZIONE EPIDERMICA",
        metric_oil: "SEBO",
        metric_red: "ERITEMA",
        metric_tex: "TEXTURE",
        conn_state: "Stato Connessione:",
        conn_disc: "DISCONNESSO",
        conn_conn: "CONNESSO",
        ans_no_never: "No, mai",
        ans_dry_desc: "Secca (tira, si squama facilmente)",
        ans_oily_desc: "Grassa (lucida su tutto il viso, pori dilatati)",
        ans_combo_desc: "Mista (lucida sulla zona T, secca/normale sulle guance)",
        ans_sens_desc: "Sensibile (arrossamenti frequenti, bruciore con prodotti)",
        ans_norm_desc: "Normale (equilibrata, senza particolari problemi)",
        desc_routine: "Raccontaci le tue abitudini attuali riguardo all'utilizzo di cosmetici nella vita di tutti i giorni.",
        ans_no_occ: "No, solo occasionalmente o mai",
        desc_acne: "Misuriamo la frequenza e la natura degli sfoghi cutanei o delle ostruzioni dei pori.",
        ans_acne_rare: "Raramente (meno di uno al mese)",
        ans_acne_occ: "Occasionalmente (legati a stress, ciclo ormonale o alimentazione)",
        ans_acne_freq: "Frequentemente (sfoghi costanti, imperfezioni attive continue)",
        ans_puff: "Borse sotto gli occhi / Gonfiore",
        ans_no_allergy: "No, nessuna allergia",
        desc_uv: "I danni UV sono una delle cause principali del degrado della barriera cutanea.",
        ans_uv_daily: "Tutti i giorni, religiosamente",
        ans_uv_often: "Spesso, specialmente in estate o se esco",
        ans_uv_rare: "Raramente, solo al mare o in vacanza",
        desc_lifestyle: "La pelle riflette l'ambiente interno. Valutiamo i fattori di stress ossidativo.",
        desc_texture: "Per una routine piacevole, è fondamentale scegliere formule con cui ti senti a tuo agio.",
        desc_goal: "Qual è il traguardo numero uno che vuoi raggiungere con questa routine rhode?",
        res_title: "la tua ricetta rhode",
        res_desc: "Sulla base delle scansioni del viso e delle risposte biologiche, abbiamo calcolato la combinazione ideale di attivi chimici per ristabilire la salute della tua barriera cutanea.",
        res_health: "SALUTE BARRIERA",
        res_type: "TIPO DI PELLE RILEVATO:",
        res_calc: "Calcolando...",
        res_phys: "Valutazione Fisiologica",
        cat_title: "IL TUO PROGRAMMA QUOTIDIANO Personalizzato",
        cat_desc: "Layering consigliato dei prodotti in base alla stabilità chimica delle formule.",
        footer_rights: "Tutti i diritti riservati.",

        title_analysis: "Analisi Fisiologica della Pelle",
        subtitle_analysis: "Scannerizza il tuo viso per ottenere una prescrizione dermatologica su misura.",
        step1_title: "Passo 1 di 9: Età Biologica",
        step1_q: "Qual è la tua fascia d'età?",
        step2_title: "Passo 2 di 9: Supporto Clinico",
        step3_title: "Passo 3 di 9: Autovalutazione",
        dry: "Secca",
        oily: "Grassa",
        combo: "Mista",
        sensitive: "Sensibile",
        normal: "Normale",
        step4_title: "Passo 4 di 9: Routine Attuale",
        step4_q: "Segui già una skincare routine quotidiana?",
        step5_title: "Passo 5 di 9: Tendenza Acneica",
        rarely: "Raramente",
        occasionally: "Occasionalmente",
        frequently: "Frequentemente",
        step6_title: "Passo 6 di 9: Sensibilità Specifiche",
        redness: "Rossori",
        dry_patches: "Macchie secche",
        dark_circles: "Occhiaie scure",
        puffiness: "Borse sotto gli occhi",
        step7_title: "Passo 7 di 9: Protezione Solare",
        daily: "Tutti i giorni",
        often: "Spesso (in estate)",
        never: "Raramente / Mai",
        step8_title: "Passo 8 di 9: Stile di Vita & Idratazione",
        balanced: "Equilibrato e dormo a sufficienza",
        stress: "Alto stress e/o mancanza di sonno",
        dehydrated: "Bevo poca acqua / Fumo",
        step9_title: "Passo 9 di 9: Obiettivi e Texture",
        lightweight: "Leggera (Gel/Lozione)",
        dewy: "Luminosa (Effetto Glazed)",
        rich: "Ricca (Crema corposa/Balsamo)",
        btn_next: "AVANTI",
        generating: "Generazione in corso...",
        loading_1: "Incrociando i dati biometrici...",
        loading_2: "Sintetizzando il profilo lipidico...",
        loading_3: "Formulando la ricetta chimica su misura...",
        routine_title: "LA TUA ROUTINE RHODE",
        routine_subtitle: "Prescrizione formulata sui dati della tua barriera cutanea.",
        profile_detected: "PROFILO CUTANEO RILEVATO:",
        health_score: "PUNTEGGIO SALUTE BARRIERA:",
        findings_title: "Rilevamenti Fisiologici:",
        btn_pdf: "SCARICA LA TUA ROUTINE IN PDF",
        chart_title: "Proiezione Riparazione Barriera",
        chart_subtitle: "Miglioramento stimato nei prossimi 30 giorni seguendo la routine prescritta",
        disclaimer: "Tutti i prodotti rhode sono testati dermatologicamente, vegani, cruelty-free, senza glutine e sviluppati in collaborazione con chimici e scienziati cosmetici. Si consiglia sempre un patch-test preventivo prima dell'inserimento stabile in routine.",
        chart_label_today: 'Oggi',
        chart_label_day: 'Giorno',
        chart_label_title: 'Punteggio Salute della Barriera'
    },
    en: {
        btn_calibrate: "Calibrate Camera",
        btn_start: "Start Scan",
        step1_desc: "Let's start with some general information about your age and dermatological experience.",
        step2_desc: "What is your personal perception of your skin's daily behavior?",
        step5_desc: "Select your main concerns and any allergies to formulate the safest chemical recipe.",

        step7_a1: "Balanced (regular sleep, enough water)",
        step7_a2: "Stressed (few hours of sleep, high tension)",
        step7_a3: "Dehydrated (often forget to drink water)",
        step8_a1: "Lightweight and fluid (fast absorption, natural finish)",
        step8_a2: "Glazed and luminous (dewy glow effect, gel serums)",
        step8_a3: "Rich and comforting (thick creams, protective butters)",
        step9_a1: "Barrier Repair (soothe, protect, heal irritations)",
        step9_a2: "Dewy Glow (maximum hydration, radiance, \"glass skin\")",
        step9_a3: "Preventive Anti-Aging (firm, smooth fine lines)",
        step9_a4: "Blemish Control (smooth texture, purified pores)",

        hdr_sub: "skin diagnostic scan",
        hdr_lab: "rhode skin lab",
        step1_t: "1. Basic Information",
        step1_a1: "Teenager (12-19)",
        step1_a2: "20 - 29 years",
        step1_a3: "30 - 39 years",
        step1_a4: "40 - 49 years",
        step1_a5: "50+ years",
        step1_q2: "Have you ever seen a dermatologist for skin issues?",
        step1_a6: "Yes, regularly or in the past",
        step2_t: "2. Skin Self-Assessment",
        step2_q: "What skin type do you think you have?",
        step3_t: "3. Current Routine",
        step3_q1: "Do you already use skincare products regularly?",
        step3_a1: "Yes, daily",
        step3_q2: "How many products do you usually apply in your daily routine?",
        step3_a2: "Essential (cleanser + moisturizer only)",
        step3_a3: "Standard (cleanser, toner, serum, cream)",
        step3_a4: "Advanced (multiple serums, oils, masks, eye contour)",
        step4_t: "4. Blemish Tendency",
        step4_q: "How often do you notice breakouts or blackheads?",
        step5_t: "5. Sensitivity",
        step5_q1: "What are your main concerns? (Select all that apply)",
        step5_a1: "Redness / Visible capillaries",
        step5_a2: "Dry patches / Localized flaking",
        step5_a3: "Dark circles / Tired eyes",
        step5_q2: "Do you have known allergies to nuts or botanical ingredients?",
        step5_a4: "Yes, I have allergies",
        step6_t: "6. Sun Exposure",
        step6_q: "How often do you apply sunscreen (SPF)?",
        step7_t: "7. Lifestyle Factors",
        step7_q: "How would you describe your current stress and rest levels?",
        step8_t: "8. Texture Preferences",
        step8_q: "What finish and texture do you prefer on your face?",
        step9_t: "9. Primary Goal",
        step9_q: "Select your primary goal:",
        btn_back: "BACK",
        footer_sys: "© 2026 rhode skin face scanner system.",


        hud_light: "Insufficient lighting. Move closer to a light source.",
        hud_start: "START CAMERA",
        hud_wait: "WAITING",
        hud_zoom: "MICRO-ZOOM ACTIVE",
        rt_title: "REAL-TIME PHYSIOLOGICAL ANALYSIS",
        rt_desc: "The camera detects epidermal parameters in parallel with the questionnaire. Keep your face centered.",
        metric_hyd: "EPIDERMAL HYDRATION",
        metric_oil: "SEBUM",
        metric_red: "ERYTHEMA",
        metric_tex: "TEXTURE",
        conn_state: "Connection State:",
        conn_disc: "DISCONNECTED",
        conn_conn: "CONNECTED",
        ans_no_never: "No, never",
        ans_dry_desc: "Dry (feels tight, flakes easily)",
        ans_oily_desc: "Oily (shiny all over, enlarged pores)",
        ans_combo_desc: "Combination (shiny T-zone, dry/normal cheeks)",
        ans_sens_desc: "Sensitive (frequent redness, stinging with products)",
        ans_norm_desc: "Normal (balanced, no particular issues)",
        desc_routine: "Tell us about your current habits regarding the use of cosmetics in everyday life.",
        ans_no_occ: "No, only occasionally or never",
        desc_acne: "We measure the frequency and nature of breakouts or pore blockages.",
        ans_acne_rare: "Rarely (less than once a month)",
        ans_acne_occ: "Occasionally (linked to stress, hormones, or diet)",
        ans_acne_freq: "Frequently (constant breakouts, active blemishes)",
        ans_puff: "Under-eye bags / Puffiness",
        ans_no_allergy: "No, no allergies",
        desc_uv: "UV damage is one of the main causes of skin barrier degradation.",
        ans_uv_daily: "Every day, religiously",
        ans_uv_often: "Often, especially in summer or if I go out",
        ans_uv_rare: "Rarely, only at the beach or on vacation",
        desc_lifestyle: "The skin reflects the internal environment. Let's evaluate oxidative stress factors.",
        desc_texture: "For a pleasant routine, it is essential to choose formulas you feel comfortable with.",
        desc_goal: "What is the number one goal you want to achieve with this rhode routine?",
        res_title: "your rhode recipe",
        res_desc: "Based on face scans and biological responses, we have calculated the ideal combination of chemical actives to restore your skin barrier health.",
        res_health: "BARRIER HEALTH",
        res_type: "DETECTED SKIN TYPE:",
        res_calc: "Calculating...",
        res_phys: "Physiological Assessment",
        cat_title: "YOUR Personalized DAILY PROGRAM",
        cat_desc: "Recommended product layering based on the chemical stability of the formulas.",
        footer_rights: "All rights reserved.",

        title_analysis: "Physiological Skin Analysis",
        subtitle_analysis: "Scan your face for a bespoke dermatological prescription.",
        step1_title: "Step 1 of 9: Biological Age",
        step1_q: "What is your age range?",
        step2_title: "Step 2 of 9: Clinical Support",
        step3_title: "Step 3 of 9: Self-Assessment",
        dry: "Dry",
        oily: "Oily",
        combo: "Combination",
        sensitive: "Sensitive",
        normal: "Normal",
        step4_title: "Step 4 of 9: Current Routine",
        step4_q: "Do you follow a daily skincare routine?",
        step5_title: "Step 5 of 9: Acne Tendency",
        rarely: "Rarely",
        occasionally: "Occasionally",
        frequently: "Frequently",
        step6_title: "Step 6 of 9: Specific Sensitivities",
        redness: "Redness",
        dry_patches: "Dry patches",
        dark_circles: "Dark circles",
        puffiness: "Under-eye puffiness",
        step7_title: "Step 7 of 9: Sun Protection",
        daily: "Every day",
        often: "Often (in summer)",
        never: "Rarely / Never",
        step8_title: "Step 8 of 9: Lifestyle & Hydration",
        balanced: "Balanced and enough sleep",
        stress: "High stress / lack of sleep",
        dehydrated: "Drink little water / Smoking",
        step9_title: "Step 9 of 9: Goals & Textures",
        lightweight: "Lightweight (Gel/Lotion)",
        dewy: "Dewy (Glazed effect)",
        rich: "Rich (Thick cream/Balm)",
        btn_next: "NEXT",
        generating: "Generating...",
        loading_1: "Cross-referencing biometric data...",
        loading_2: "Synthesizing lipid profile...",
        loading_3: "Formulating bespoke chemistry prescription...",
        routine_title: "YOUR RHODE ROUTINE",
        routine_subtitle: "Prescription formulated based on your skin barrier data.",
        profile_detected: "DETECTED SKIN PROFILE:",
        health_score: "BARRIER HEALTH SCORE:",
        findings_title: "Physiological Findings:",
        btn_pdf: "DOWNLOAD YOUR ROUTINE PDF",
        chart_title: "Barrier Repair Projection",
        chart_subtitle: "Estimated improvement over 30 days following the prescribed routine",
        disclaimer: "All rhode products are dermatologist-tested, vegan, cruelty-free, gluten-free, and developed with cosmetic chemists. We always recommend a patch-test prior to stable routine integration.",
        chart_label_today: 'Today',
        chart_label_day: 'Day',
        chart_label_title: 'Barrier Health Score'
    },
    fr: {
        btn_calibrate: "Calibrer la Caméra",
        btn_start: "Démarrer l'Analyse",
        hud_light: "Éclairage insuffisant. Rapprochez-vous d'une source lumineuse.",
        hud_start: "DÉMARRER LA CAMÉRA",
        hud_wait: "EN ATTENTE",
        hud_zoom: "MICRO-ZOOM ACTIF",
        rt_title: "ANALYSE PHYSIOLOGIQUE EN TEMPS RÉEL",
        rt_desc: "La caméra détecte les paramètres épidermiques en parallèle avec le questionnaire. Gardez votre visage centré.",
        metric_hyd: "HYDRATATION ÉPIDERMIQUE",
        metric_oil: "SÉBUM",
        metric_red: "ÉRYTHÈME",
        metric_tex: "TEXTURE",
        conn_state: "État de connexion :",
        conn_disc: "DÉCONNECTÉ",
        conn_conn: "CONNECTÉ",
        ans_no_never: "Non, jamais",
        ans_dry_desc: "Sèche (tiraille, pèle facilement)",
        ans_oily_desc: "Grasse (brillante partout, pores dilatés)",
        ans_combo_desc: "Mixte (zone T brillante, joues sèches/normales)",
        ans_sens_desc: "Sensible (rougeurs fréquentes, picotements avec les produits)",
        ans_norm_desc: "Normale (équilibrée, sans problèmes particuliers)",
        desc_routine: "Parlez-nous de vos habitudes actuelles concernant l'utilisation de cosmétiques au quotidien.",
        ans_no_occ: "Non, seulement occasionnellement ou jamais",
        desc_acne: "Nous mesurons la fréquence et la nature des éruptions cutanées ou de l'obstruction des pores.",
        ans_acne_rare: "Rarement (moins d'une fois par mois)",
        ans_acne_occ: "Occasionnellement (lié au stress, aux hormones ou à l'alimentation)",
        ans_acne_freq: "Fréquemment (éruptions constantes, imperfections actives)",
        ans_puff: "Poches sous les yeux / Gonflement",
        ans_no_allergy: "Non, aucune allergie",
        desc_uv: "Les dommages causés par les UV sont l'une des principales causes de dégradation de la barrière cutanée.",
        ans_uv_daily: "Tous les jours, religieusement",
        ans_uv_often: "Souvent, surtout en été ou si je sors",
        ans_uv_rare: "Rarement, uniquement à la plage ou en vacances",
        desc_lifestyle: "La peau reflète l'environnement interne. Évaluons les facteurs de stress oxydatif.",
        desc_texture: "Pour une routine agréable, il est essentiel de choisir des formules avec lesquelles vous vous sentez à l'aise.",
        desc_goal: "Quel est l'objectif numéro un que vous souhaitez atteindre avec cette routine rhode ?",
        res_title: "votre recette rhode",
        res_desc: "Sur la base des scanners du visage et des réponses biologiques, nous avons calculé la combinaison idéale d'actifs chimiques pour restaurer la santé de votre barrière cutanée.",
        res_health: "SANTÉ BARRIÈRE",
        res_type: "TYPE DE PEAU DÉTECTÉ :",
        res_calc: "Calcul en cours...",
        res_phys: "Évaluation physiologique",
        cat_title: "VOTRE PROGRAMME QUOTIDIEN Personnalisé",
        cat_desc: "Superposition de produits recommandée en fonction de la stabilité chimique des formules.",
        footer_rights: "Tous droits réservés.",
        hdr_sub: "scan diagnostique de peau",
        hdr_lab: "rhode skin lab",
        step1_t: "1. Informations de base",
        step1_a1: "Adolescent (12-19)",
        step1_a2: "20 - 29 ans",
        step1_a3: "30 - 39 ans",
        step1_a4: "40 - 49 ans",
        step1_a5: "50+ ans",
        step1_q2: "Avez-vous déjà consulté un dermatologue pour des problèmes de peau ?",
        step1_a6: "Oui, régulièrement ou par le passé",
        step2_t: "2. Auto-évaluation de la peau",
        step2_q: "Quel type de peau pensez-vous avoir ?",
        step3_t: "3. Routine actuelle",
        step3_q1: "Utilisez-vous déjà des produits de soin régulièrement ?",
        step3_a1: "Oui, quotidiennement",
        step3_q2: "Combien de produits appliquez-vous habituellement dans votre routine quotidienne ?",
        step3_a2: "Essentielle (uniquement nettoyant + hydratant)",
        step3_a3: "Standard (nettoyant, tonique, sérum, crème)",
        step3_a4: "Avancée (plusieurs sérums, huiles, masques, contour des yeux)",
        step4_t: "4. Tendance aux imperfections",
        step4_q: "À quelle fréquence remarquez-vous l'apparition de boutons ou de points noirs ?",
        step5_t: "5. Sensibilité",
        step5_q1: "Quelles sont vos principales préoccupations ? (Sélectionnez tout ce qui s'applique)",
        step5_a1: "Rougeurs / Capillaires visibles",
        step5_a2: "Zones sèches / Desquamation localisée",
        step5_a3: "Cernes / Regard fatigué",
        step5_q2: "Avez-vous des allergies connues aux fruits à coque ou aux ingrédients botaniques ?",
        step5_a4: "Oui, j'ai des allergies",
        step6_t: "6. Exposition solaire",
        step6_q: "À quelle fréquence appliquez-vous une protection solaire (SPF) ?",
        step7_t: "7. Facteurs de mode de vie",
        step7_q: "Comment décririez-vous votre niveau actuel de stress et de repos ?",
        step8_t: "8. Préférences de texture",
        step8_q: "Quelle finition et quelle texture préférez-vous sur votre visage ?",
        step9_t: "9. Objectif principal",
        step9_q: "Sélectionnez votre objectif principal :",
        btn_back: "RETOUR",
        footer_sys: "© 2026 système de scanner facial rhode skin.",
        step1_desc: "Commençons par quelques informations générales sur votre âge et votre expérience dermatologique.",
        step2_desc: "Quelle est votre perception personnelle du comportement quotidien de votre peau ?",
        step5_desc: "Sélectionnez vos principales préoccupations et éventuelles allergies pour formuler la recette chimique la plus sûre.",
        step7_a1: "Équilibré (sommeil régulier, assez d'eau)",
        step7_a2: "Stressé (peu d'heures de sommeil, tension élevée)",
        step7_a3: "Déshydraté (j'oublie souvent de boire de l'eau)",
        step8_a1: "Léger et fluide (absorption rapide, fini naturel)",
        step8_a2: "Glazed et lumineux (effet glow, sérums en gel)",
        step8_a3: "Riche et réconfortant (crèmes épaisses, beurres)",
        step9_a1: "Réparation de la barrière (apaiser, protéger, soigner)",
        step9_a2: "Dewy Glow (hydratation maximale, éclat, \"glass skin\")",
        step9_a3: "Anti-âge préventif (raffermir, lisser les ridules)",
        step9_a4: "Contrôle des imperfections (texture lisse, pores purifiés)",
    }
};

let currentLang = 'it';

function applyTranslations(lang) {
    currentLang = lang;
    const dict = translations[lang];
    document.querySelectorAll('[data-i18n]').forEach(el => {
        const key = el.getAttribute('data-i18n');
        if (dict[key]) {
            el.innerHTML = dict[key];
        }
    });

    // Sync dropdown state if changed programmatically
    const dropdown = document.getElementById('lang-dropdown');
    if (dropdown && dropdown.value !== lang) {
        dropdown.value = lang;
    }

    // Re-render chart if it exists to update labels
    if (window.projectionChart && window.lastReport) {
        // Sync API to get newly translated backend strings
        if (window.answers && window.finalMetrics) {
            document.getElementById('catalog-products-container').innerHTML = '<div style="text-align: center; width: 100%;"><div class="spinner-ring" style="width: 30px; height: 30px; border-width: 3px; display: inline-block;"></div></div>';
            fetch("/api/recommend", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ answers: window.answers, scan_results: window.finalMetrics, lang: lang })
            })
            .then(res => res.json())
            .then(newReport => {
                renderSkincareReport(newReport);
            }).catch(e => console.error("Error re-translating:", e));
        } else {
            renderSkincareReport(window.lastReport);
        }
    }
}

// Add event listener to language dropdown
const langDropdown = document.getElementById('lang-dropdown');
if (langDropdown) {
    langDropdown.addEventListener('change', (e) => {
        applyTranslations(e.target.value);
    });
}


// Rhode Skin Face Scanner Client Application

document.addEventListener("DOMContentLoaded", () => {
    // DOM Elements
    const webcam = document.getElementById("webcam");
    const overlayCanvas = document.getElementById("overlay-canvas");
    const overlayCtx = overlayCanvas.getContext("2d");
    const laserLine = document.getElementById("laser-line");
    const btnToggleCamera = document.getElementById("btn-toggle-camera");
    const statusText = document.getElementById("scanner-status-text");
    const activeZoneBadge = document.getElementById("active-zone-badge");
    const zoomInset = document.getElementById("zoom-inset-container");
    const zoomCanvas = document.getElementById("zoom-canvas");
    const zoomCtx = zoomCanvas.getContext("2d");

    // Metrics DOM
    const valSebum = document.getElementById("val-sebum");
    const valRedness = document.getElementById("val-redness");
    const valRoughness = document.getElementById("val-roughness");
    const valHydration = document.getElementById("val-hydration");
    const fillSebum = document.getElementById("fill-sebum");
    const fillRedness = document.getElementById("fill-redness");
    const fillRoughness = document.getElementById("fill-roughness");
    const fillHydration = document.getElementById("fill-hydration");
    const wsStatusEl = document.getElementById("ws-status");

    // Form Navigation DOM
    const form = document.getElementById("rhode-form");
    const btnBack = document.getElementById("btn-back");
    const btnNext = document.getElementById("btn-next");
    const progressTimeline = document.getElementById("questionnaire-progress");
    const steps = document.querySelectorAll(".form-step");
    
    // Results DOM
    const resultsSection = document.getElementById("results-section");
    const skinScoreNum = document.getElementById("skin-score-num");
    const scoreRingFill = document.getElementById("score-ring-fill");
    const detectedSkinBadge = document.getElementById("detected-skin-badge");
    const findingsContainer = document.getElementById("findings-list-container");
    const catalogContainer = document.getElementById("catalog-products-container");

    // Application State Variables
    let stream = null;
    let ws = null;
    let wsConnected = false;
    let currentStep = 1;
    let isScanning = false;
    let frameSendInterval = null;

    // 60-Second Scan Sequence State
    const scanDuration = 60; // total scan duration in seconds
    let scanProgress = 0; // scan progress percentage (0 to 100)
    let scanTimer = null;
    let scanActive = false;
    let currentScanZone = "forehead";
    let faceDetectedThisFrame = false;

    // Offscreen canvas for downscaling frames before WebSocket transmission
    const offscreenCanvas = document.createElement("canvas");
    const offscreenCtx = offscreenCanvas.getContext("2d");
    offscreenCanvas.width = 320; // Lower resolution for ultra-fast frame transfers
    offscreenCanvas.height = 240;

    // Questionnaire steps to camera active zone mappings
    const stepZones = {
        1: "forehead",      // Step 1: Base Context -> Forehead
        2: "left_cheek",    // Step 2: Self Skin Type -> Cheeks
        3: "chin",          // Step 3: Skincare Routine -> Chin
        4: "nose",          // Step 4: Breakout Frequency -> Nose (T-Zone)
        5: "eyes"           // Step 5: Sensitivities -> Eyes / Lips
    };

    // Active color system mapping
    const zoneColors = {
        "forehead": "#CCA36D",   // Ochre yellow
        "left_cheek": "#93A294", // Sage green
        "right_cheek": "#93A294",// Sage green
        "chin": "#6F727A",       // Gray-dark
        "nose": "#CCA36D",       // Ochre yellow
        "eyes": "#C29E9F",       // Rose gold
        "lips": "#C29E9F"        // Rose gold
    };

    // Metrics Accumulator (to average measurements over the duration of the scan)
    const accumulatedMetrics = {
        oiliness: [],
        redness: [],
        roughness: [],
        hydration: []
    };

    // Smooth indicator variables for sliding bars in UI
    const currentDisplayMetrics = {
        oiliness: 30,
        redness: 20,
        roughness: 20,
        hydration: 60
    };

    // 1. Webcam Stream Control
    async function startCamera() {
        if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) {
            statusText.innerText = "ERRORE: USA http://localhost:8000";
            alert("Errore di Sicurezza del Browser:\n\nLa videocamera può essere avviata solo sotto connessione protetta o locale.\n\nAssicurati di accedere al sito usando esattamente l'indirizzo:\nhttp://localhost:8000\n(evita l'uso di indirizzi IP di rete come http://192.168.x.x:8000 o nomi host locali).");
            return;
        }
        try {
            statusText.innerText = "ACCESSO ALLA VIDEOCAMERA...";
            // Highly resilient constraints to guarantee compatibility with all cameras (built-in, USB, or virtual)
            stream = await navigator.mediaDevices.getUserMedia({
                video: { 
                    width: { ideal: 640 }, 
                    height: { ideal: 480 }
                },
                audio: false
            });
            webcam.srcObject = stream;
            
            // Wait for metadata to load to calibrate canvases
            webcam.onloadedmetadata = () => {
                overlayCanvas.width = webcam.videoWidth;
                overlayCanvas.height = webcam.videoHeight;
                isScanning = true;
                laserLine.style.display = "block";
                laserLine.style.animation = "laserSweep 4s infinite linear";
                zoomInset.style.display = "block";
                btnToggleCamera.innerText = "FERMA SCANSIONE";
                btnToggleCamera.classList.remove("btn-primary");
                btnToggleCamera.classList.add("btn-secondary");
                statusText.innerText = "ALLINEAMENTO IN CORSO...";
                
                // Initialize WebSocket frame stream
                connectWebSocket();
                startStreamingFrames();
                
                // Start 60-second scanning sequence
                startScanningSequence();
            };
        } catch (err) {
            console.error("Camera access error:", err);
            statusText.innerText = "ERRORE FOTOCAMERA";
            alert("Impossibile accedere alla videocamera. Assicurati di aver concesso i permessi.");
        }
    }

    function stopCamera() {
        isScanning = false;
        laserLine.style.display = "none";
        laserLine.style.animation = "";
        zoomInset.style.display = "none";
        
        if (frameSendInterval) {
            clearInterval(frameSendInterval);
            frameSendInterval = null;
        }

        if (scanTimer) {
            clearInterval(scanTimer);
            scanTimer = null;
        }
        scanActive = false;
        document.getElementById("scan-progress-container").style.display = "none";

        if (stream) {
            stream.getTracks().forEach(track => track.stop());
            webcam.srcObject = null;
            stream = null;
        }

        if (ws) {
            ws.close();
        }

        // Clear canvases
        overlayCtx.clearRect(0, 0, overlayCanvas.width, overlayCanvas.height);
        zoomCtx.clearRect(0, 0, zoomCanvas.width, zoomCanvas.height);

        btnToggleCamera.innerText = "AVVIA SCANSIONE FACCIALE";
        btnToggleCamera.classList.remove("btn-secondary");
        btnToggleCamera.classList.add("btn-primary");
        btnToggleCamera.disabled = false;
        statusText.innerText = "AVVIA LA VIDEOCAMERA";
        activeZoneBadge.innerText = "IN ATTESA";
        activeZoneBadge.style.backgroundColor = "var(--color-accent)";
    }

    // 60-Second Scan Timeline Sequence
    function startScanningSequence() {
        scanProgress = 0;
        scanActive = true;
        currentScanZone = "forehead";
        faceDetectedThisFrame = false;
        
        // Reset metrics accumulator
        accumulatedMetrics.oiliness = [];
        accumulatedMetrics.redness = [];
        accumulatedMetrics.roughness = [];
        accumulatedMetrics.hydration = [];
        
        // Reset displayed metrics
        currentDisplayMetrics.oiliness = 30;
        currentDisplayMetrics.redness = 20;
        currentDisplayMetrics.roughness = 20;
        currentDisplayMetrics.hydration = 60;
        
        // Show progress bar
        document.getElementById("scan-progress-container").style.display = "flex";
        document.getElementById("scan-progress-bar").style.width = "0%";
        document.getElementById("scan-progress-text").innerText = "0%";
        
        if (scanTimer) clearInterval(scanTimer);
        
        scanTimer = setInterval(() => {
            // Only progress the scan if the face is actively detected by MediaPipe
            if (!isScanning || !faceDetectedThisFrame) {
                statusText.innerText = "ALLINEA IL VISO AL CENTRO...";
                return;
            }
            
            // Advance progress: 100% / 60 seconds = ~1.67% per second
            scanProgress += 1.67;
            if (scanProgress >= 100) {
                scanProgress = 100;
                completeScanningSequence();
            }
            
            // Update progress bar UI
            document.getElementById("scan-progress-bar").style.width = `${scanProgress}%`;
            document.getElementById("scan-progress-text").innerText = `${Math.round(scanProgress)}%`;
            
            // Calculate active zone based on elapsed time (6 stages of 10s each)
            const progressSec = (scanProgress / 100) * scanDuration;
            if (progressSec < 10) {
                currentScanZone = "forehead";
                statusText.innerText = "SCANSIONE FRONTE...";
            } else if (progressSec < 20) {
                currentScanZone = "nose";
                statusText.innerText = "MISURA SEBO (ZONA T)...";
            } else if (progressSec < 30) {
                currentScanZone = "left_cheek";
                statusText.innerText = "MISURA ERITEMA (GUANCIA SX)...";
            } else if (progressSec < 40) {
                currentScanZone = "right_cheek";
                statusText.innerText = "MISURA ERITEMA (GUANCIA DX)...";
            } else if (progressSec < 50) {
                currentScanZone = "chin";
                statusText.innerText = "ANALISI RUGOSITÀ (MENTO)...";
            } else {
                currentScanZone = "eyes"; // analyzing periorbital/eye area
                statusText.innerText = "ANALISI OCCHI & LABBRA...";
            }
        }, 1000);
    }

    function completeScanningSequence() {
        if (scanTimer) {
            clearInterval(scanTimer);
            scanTimer = null;
        }
        scanActive = false;
        
        statusText.innerText = "SCANSIONE COMPLETATA";
        activeZoneBadge.innerText = "ANALISI COMPLETATA";
        activeZoneBadge.style.backgroundColor = "var(--color-sage)";
        laserLine.style.display = "none";
        
        btnToggleCamera.innerText = "SCANSIONE COMPLETATA";
        btnToggleCamera.disabled = true;
        btnToggleCamera.className = "btn btn-secondary btn-camera";
    }

    btnToggleCamera.addEventListener("click", () => {
        if (isScanning) {
            stopCamera();
        } else {
            startCamera();
        }
    });

    // Developer Cheat Code: Double click the rhode logo to instantly finish the scan
    document.getElementById("header-logo").addEventListener("dblclick", () => {
        if (scanActive) {
            scanProgress = 100;
            document.getElementById("scan-progress-bar").style.width = "100%";
            document.getElementById("scan-progress-text").innerText = "100%";
            completeScanningSequence();
            // Inject fake metrics so the report can still generate
            accumulatedMetrics.oiliness = [0.4, 0.5, 0.45];
            accumulatedMetrics.redness = [0.6, 0.65, 0.6];
            accumulatedMetrics.roughness = [0.2, 0.25, 0.22];
            accumulatedMetrics.hydration = [0.8, 0.85, 0.82];
        }
    });

    // 2. WebSocket Connection & Stream
    function connectWebSocket() {
        const protocol = window.location.protocol === "https:" ? "wss:" : "ws:";
        const wsUrl = `${protocol}//${window.location.host}/ws`;
        
        wsStatusEl.innerText = "CONNESSIONE IN CORSO...";
        wsStatusEl.className = "status-disconnected";
        
        ws = new WebSocket(wsUrl);

        ws.onopen = () => {
            wsConnected = true;
            wsStatusEl.innerText = "CONNESSO";
            wsStatusEl.className = "status-connected";
        };

        ws.onmessage = (event) => {
            const data = JSON.parse(event.data);
            processScannerResults(data);
        };

        ws.onclose = () => {
            wsConnected = false;
            wsStatusEl.innerText = "DISCONNESSO";
            wsStatusEl.className = "status-disconnected";
        };

        ws.onerror = (err) => {
            console.error("WebSocket error:", err);
            wsConnected = false;
            wsStatusEl.innerText = "ERRORE";
            wsStatusEl.className = "status-disconnected";
        };
    }

    function startStreamingFrames() {
        if (frameSendInterval) clearInterval(frameSendInterval);
        
        // Stream frames at 15 FPS to ensure fluid, high-performance scanning
        frameSendInterval = setInterval(() => {
            if (!isScanning || !wsConnected || webcam.readyState < 2) return;
            
            // Draw current video frame to downscaled offscreen canvas
            offscreenCtx.save();
            // Mirror frame horizontally to align coordinates
            offscreenCtx.translate(offscreenCanvas.width, 0);
            offscreenCtx.scale(-1, 1);
            offscreenCtx.drawImage(webcam, 0, 0, offscreenCanvas.width, offscreenCanvas.height);
            offscreenCtx.restore();

            // Encode to JPEG base64 string
            const jpegData = offscreenCanvas.toDataURL("image/jpeg", 0.55);
            
            // Send to python backend with the active scanning timeline zone
            ws.send(JSON.stringify({
                image: jpegData,
                zone: currentScanZone
            }));
        }, 66); // 66ms = 15 FPS
    }

    // 3. Process and Draw Face Scanning Overlay
    function processScannerResults(data) {
        overlayCtx.clearRect(0, 0, overlayCanvas.width, overlayCanvas.height);

        if (!data.face_detected) {
            faceDetectedThisFrame = false;
            statusText.innerText = "RICERCA VISO IN CORSO...";
            activeZoneBadge.innerText = "RILEVAMENTO FALLITO";
            activeZoneBadge.style.backgroundColor = "var(--color-coral)";
            return;
        }

        const darkWarningOverlay = document.getElementById("dark-warning");
        if (data.is_dark) {
            faceDetectedThisFrame = false;
            statusText.innerText = "LUCE INSUFFICIENTE";
            activeZoneBadge.innerText = "ATTESA LUCE...";
            activeZoneBadge.style.backgroundColor = "var(--color-coral)";
            darkWarningOverlay.style.display = "flex";
            return;
        } else {
            darkWarningOverlay.style.display = "none";
        }

        faceDetectedThisFrame = true;

        statusText.innerText = "SCANSIONE ATTIVA";
        const zone = data.active_zone;
        const color = zoneColors[zone] || "#706D67";
        
        // Update badge text and color based on current zone
        activeZoneBadge.innerText = `ZONA IN ANALISI: ${zone.replace("_", " ").toUpperCase()}`;
        activeZoneBadge.style.backgroundColor = color;

        // Draw Face Mesh
        const landmarks = data.landmarks;
        
        // Set styling for non-active mesh points
        overlayCtx.fillStyle = "rgba(255, 255, 255, 0.4)";
        
        // Map landmarks indices for current active zone to color them differently
        const activeIndices = getZoneIndices(zone);

        // Draw all mesh landmarks
        for (let i = 0; i < landmarks.length; i += 2) { // draw every second landmark to look clean
            const lm = landmarks[i];
            const px = lm.x * overlayCanvas.width;
            const py = lm.y * overlayCanvas.height;

            if (activeIndices.includes(i)) {
                // Highlight active zone points
                overlayCtx.fillStyle = color;
                overlayCtx.beginPath();
                overlayCtx.arc(px, py, 1.8, 0, 2 * Math.PI);
                overlayCtx.fill();
            } else {
                // Standard mesh points
                overlayCtx.fillStyle = "rgba(235, 233, 227, 0.25)";
                overlayCtx.beginPath();
                overlayCtx.arc(px, py, 0.8, 0, 2 * Math.PI);
                overlayCtx.fill();
            }
        }

        // Draw HUD outline of the active zone bounding box in the webcam feed
        if (data.crop_box && data.crop_box.w > 0) {
            overlayCtx.strokeStyle = color;
            overlayCtx.lineWidth = 1;
            overlayCtx.setLineDash([4, 4]);
            
            const bx = data.crop_box.x * overlayCanvas.width;
            const by = data.crop_box.y * overlayCanvas.height;
            const bw = data.crop_box.w * overlayCanvas.width;
            const bh = data.crop_box.h * overlayCanvas.height;
            
            overlayCtx.strokeRect(bx, by, bw, bh);
            overlayCtx.setLineDash([]); // reset

            // Update Zoom Circular Inset Canvas
            drawZoomCrop(data.crop_box);
        }

        // Update real-time metrics and HUD bars
        if (data.metrics) {
            updateHUDMetrics(data.metrics);
        }
    }

    function drawZoomCrop(cropBox) {
        zoomCtx.clearRect(0, 0, zoomCanvas.width, zoomCanvas.height);
        
        // Bounding crop values
        const sx = cropBox.x * webcam.videoWidth;
        const sy = cropBox.y * webcam.videoHeight;
        const sw = cropBox.w * webcam.videoWidth;
        const sh = cropBox.h * webcam.videoHeight;
        
        // Draw image slice onto the circular zoom canvas
        // (CSS provides the border radius crop to make it circular!)
        zoomCtx.save();
        // Since webcam is mirrored, we also mirror the zoom inset representation
        zoomCtx.translate(zoomCanvas.width, 0);
        zoomCtx.scale(-1, 1);
        zoomCtx.drawImage(webcam, sx, sy, sw, sh, 0, 0, zoomCanvas.width, zoomCanvas.height);
        zoomCtx.restore();
    }

    function updateHUDMetrics(metrics) {
        // Only accumulate metrics when scan is actively running and face is centered
        if (!scanActive || !faceDetectedThisFrame) return;

        // Accumulate measurements to construct final averages
        accumulatedMetrics.oiliness.push(metrics.oiliness);
        accumulatedMetrics.redness.push(metrics.redness);
        accumulatedMetrics.roughness.push(metrics.roughness);
        accumulatedMetrics.hydration.push(metrics.hydration);

        // Keep lists bounded to prevent memory leaks
        if (accumulatedMetrics.oiliness.length > 300) {
            accumulatedMetrics.oiliness.shift();
            accumulatedMetrics.redness.shift();
            accumulatedMetrics.roughness.shift();
            accumulatedMetrics.hydration.shift();
        }

        // Apply a strong low-pass filter (rolling ease of 0.04) to make HUD bars glide slowly and stably
        const ease = 0.04;
        currentDisplayMetrics.oiliness += (metrics.oiliness * 100 - currentDisplayMetrics.oiliness) * ease;
        currentDisplayMetrics.redness += (metrics.redness * 100 - currentDisplayMetrics.redness) * ease;
        currentDisplayMetrics.roughness += (metrics.roughness * 100 - currentDisplayMetrics.roughness) * ease;
        currentDisplayMetrics.hydration += (metrics.hydration * 100 - currentDisplayMetrics.hydration) * ease;

        // Render values in HUD bars
        valSebum.innerText = `${Math.round(currentDisplayMetrics.oiliness)}%`;
        fillSebum.style.width = `${currentDisplayMetrics.oiliness}%`;

        valRedness.innerText = `${Math.round(currentDisplayMetrics.redness)}%`;
        fillRedness.style.width = `${currentDisplayMetrics.redness}%`;

        valRoughness.innerText = `${Math.round(currentDisplayMetrics.roughness)}%`;
        fillRoughness.style.width = `${currentDisplayMetrics.roughness}%`;

        valHydration.innerText = `${Math.round(currentDisplayMetrics.hydration)}%`;
        fillHydration.style.width = `${currentDisplayMetrics.hydration}%`;
    }

    // Indices list corresponding to zones in Python backend
    function getZoneIndices(zone) {
        const indices = {
            "forehead": [10, 67, 109, 103, 21, 54, 127, 332, 284, 251, 389, 338],
            "nose": [1, 2, 98, 327, 4, 6, 195, 197, 168, 8, 9],
            "left_cheek": [117, 118, 119, 123, 227, 50, 101, 205, 187],
            "right_cheek": [346, 347, 348, 352, 447, 280, 330, 425, 411],
            "chin": [152, 148, 176, 199, 200, 201, 377, 400, 396],
            "eyes": [33, 161, 160, 159, 158, 157, 173, 133, 155, 154, 153, 145, 144, 163, 7,
                     263, 388, 387, 386, 385, 384, 398, 362, 382, 381, 380, 374, 373, 390, 249],
            "lips": [61, 146, 91, 181, 84, 17, 314, 405, 321, 375, 291]
        };
        return indices[zone] || [];
    }

    // 4. Multi-Step Form Navigation & Logic
    function updateTimeline() {
        const stepsDots = progressTimeline.querySelectorAll(".timeline-step");
        stepsDots.forEach(dot => {
            const stepNum = parseInt(dot.getAttribute("data-step"));
            dot.className = "timeline-step";
            if (stepNum === currentStep) {
                dot.classList.add("active");
            } else if (stepNum < currentStep) {
                dot.classList.add("completed");
            }
        });
    }

    function validateCurrentStep() {
        const activeStepEl = document.getElementById(`step-${currentStep}`);
        const requiredRadios = activeStepEl.querySelectorAll("input[type='radio'][required]");
        
        let valid = true;
        requiredRadios.forEach(radio => {
            const groupName = radio.name;
            const checked = activeStepEl.querySelector(`input[name='${groupName}']:checked`);
            if (!checked) {
                valid = false;
            }
        });

        return valid;
    }

    btnNext.addEventListener("click", () => {
        // Run validation check
        if (!validateCurrentStep()) {
            alert("Per favore, rispondi alle domande richieste per proseguire.");
            return;
        }

        if (currentStep < 9) {
            // Transition steps
            steps[currentStep - 1].classList.remove("active");
            currentStep++;
            steps[currentStep - 1].classList.add("active");
            
            btnBack.disabled = false;
            updateTimeline();

            // Adjust button labels for last step
            if (currentStep === 9) {
                btnNext.innerText = translations[currentLang].btn_next;
            }
        } else {
            // Block report generation if scanning is not yet finished (progress < 100%)
            if (scanActive && scanProgress < 100) {
                const remainingSec = Math.round(scanDuration * (1 - scanProgress / 100));
                alert(`Scansione in corso:\n\nAttendi il completamento della scansione facciale prima di richiedere il report.\n\nTempo residuo stimato: ${remainingSec} secondi.`);
                return;
            }
            
            if (scanProgress === 0 && !scanActive) {
                alert("Per favore, avvia prima la scansione facciale cliccando sul pulsante 'AVVIA SCANSIONE FACCIALE'.");
                return;
            }

            // Form Submission Trigger
            submitDiagnosticForm();
        }
    });

    btnBack.addEventListener("click", () => {
        if (currentStep > 1) {
            steps[currentStep - 1].classList.remove("active");
            currentStep--;
            steps[currentStep - 1].classList.add("active");
            
            btnNext.innerText = "AVANTI";
            updateTimeline();

            if (currentStep === 1) {
                btnBack.disabled = true;
            }
        }
    });

    // 5. Submit Form & Fetch recommendations from backend
    async function submitDiagnosticForm() {
        // Visual loading state
        btnNext.disabled = true;
        btnNext.innerText = "ELABORAZIONE DATI...";
        
        // Grab questionnaire answer values
        const formData = new FormData(form);
        const answers = {
            age: formData.get("age"),
            dermatologist: formData.get("dermatologist"),
            self_skin_type: formData.get("self_skin_type"),
            skincare_routine: formData.get("skincare_routine"),
            products_count: formData.get("products_count"),
            breakouts: formData.get("breakouts"),
            allergies: formData.get("allergies"),
            sensitivities: Array.from(formData.getAll("sensitivities")),
            spf_usage: formData.get("spf_usage"),
            lifestyle: formData.get("lifestyle"),
            texture: formData.get("texture"),
            primary_goal: formData.get("primary_goal")
        };

        // Construct averaged skin statistics from accumulated metrics
        const average = arr => arr.length ? arr.reduce((a, b) => a + b, 0) / arr.length : 0.3;
        
        const scan_results = {
            oiliness: average(accumulatedMetrics.oiliness),
            redness: average(accumulatedMetrics.redness),
            roughness: average(accumulatedMetrics.roughness),
            hydration: average(accumulatedMetrics.hydration)
        };

        // Stop camera feed after final scan completion
        stopCamera();

        // Reveal the loading overlay
        const loader = document.getElementById("diagnostic-loader");
        const statusText = document.getElementById("loader-status-text");
        loader.style.display = "flex";

        // Loading sequence animation
        setTimeout(() => { statusText.innerText = translations[currentLang].loading_2; }, 1200);
        setTimeout(() => { statusText.innerText = translations[currentLang].loading_3; }, 2500);

        // Delay the actual fetch slightly to guarantee the UX moment
        setTimeout(async () => {
            try {
                // Post diagnostic payload to Python FastAPI/Tornado API
                const response = await fetch("/api/recommend", {
                    method: "POST",
                    headers: { "Content-Type": "application/json" },
                    body: JSON.stringify({
                        answers: answers,
                        scan_results: scan_results
                    })
                });

                if (!response.ok) {
                    throw new Error("HTTP response was not ok");
                }

                const report = await response.json();
                
                // Hide loader
                loader.style.display = "none";
                
                renderSkincareReport(report);
                
            } catch (err) {
                console.error("Error generating report:", err);
                loader.style.display = "none";
                alert("Si è verificato un errore durante l'elaborazione del report. Riprova.");
                btnNext.disabled = false;
                btnNext.innerText = translations[currentLang].btn_next;
            }
        }, 3800); // 3.8 seconds dramatic loading time
    }

    // Ingredient Glossary Dictionary
    const ingredientGlossary = {
        "Pineapple Enzyme (Bromelain)": "Esfoliante enzimatico che rimuove le cellule morte delicatamente.",
        "Polyglutamic Acid": "Peptide ultra-idratante, trattiene l'acqua sigillando l'umidità.",
        "Green Tea Extract": "Potente antiossidante che lenisce e difende dai radicali liberi.",
        "Ceramide Trio (NP, AP, EOP)": "Lipidi identici a quelli della pelle, essenziali per riparare la barriera.",
        "Beta-Glucan": "Zucchero lenitivo e riparatore, riduce rossore e irritazione.",
        "Magnesium & Zinc Gluconate": "Minerali calmanti che purificano e leniscono la pelle stressata.",
        "Ectoin": "Molecola protettiva contro stress ambientale e inquinamento.",
        "Skin-Identical Lipids": "Grassi essenziali che mimano la barriera naturale dell'epidermide.",
        "Hyaluronic Acid": "Potente umettante che attrae e trattiene l'acqua nella pelle.",
        "Niacinamide": "Vitamina B3 che minimizza i pori, schiarisce macchie e controlla il sebo.",
        "Peptide Blend (Tripeptide-1, Tetrapeptide-7)": "Complesso di amminoacidi per rassodare e rimpolpare visibilmente.",
        "Marula Oil": "Olio ricco di antiossidanti e omega per una luminosità immediata.",
        "Shea Butter": "Burro vegetale denso, nutre in profondità senza ostruire i pori.",
        "Squalane": "Olio biomimetico leggero che idrata e previene la perdita d'acqua.",
        "Peptides": "Catene di amminoacidi che stimolano collagene ed elastina.",
        "Acai Fruit Extract": "Superfood ricco di vitamine per difendere dai danni ambientali.",
        "Murumuru Butter": "Burro emolliente eccellente per riparare la barriera compromessa.",
        "Ceramides": "I mattoni fondamentali della barriera cutanea protettiva.",
        "Caffeine": "Stimolante che restringe i vasi sanguigni riducendo i gonfiori.",
        "Centella Asiatica (Cica)": "Erba curativa formidabile per spegnere l'infiammazione e riparare ferite.",
        "Cupuacu Butter": "Alternativa vegetale alla lanolina, super idratante.",
        "Babassu Oil": "Olio leggero che si scioglie sulla pelle nutrendo senza pesantezza."
    };

    // 6. Render Skincare Recommendations Catalog
    function renderSkincareReport(report) {
        window.lastReport = report;
        const dict = translations[currentLang];
        // Reveal results container
        resultsSection.style.display = "block";
        
        // Smooth scroll view down to recommendations
        resultsSection.scrollIntoView({ behavior: "smooth" });

        // Update overall score ring
        skinScoreNum.innerText = report.health_score;
        
        // Circumference is 2 * PI * r = 2 * 3.14 * 50 = 314
        const circumference = 314;
        const offset = circumference - (report.health_score / 100) * circumference;
        scoreRingFill.style.strokeDashoffset = offset;

        // Set skin type badge text
        detectedSkinBadge.innerText = report.analyzed_skin_type;
        
        // Remove badge theme class, add active one
        detectedSkinBadge.className = "badge";
        if (report.analyzed_skin_type === "Sensitive") {
            detectedSkinBadge.style.backgroundColor = "var(--color-coral)";
            detectedSkinBadge.style.color = "#FFFFFF";
        } else if (report.analyzed_skin_type === "Oily") {
            detectedSkinBadge.style.backgroundColor = "var(--color-ochre)";
            detectedSkinBadge.style.color = "#FFFFFF";
        } else if (report.analyzed_skin_type === "Dry") {
            detectedSkinBadge.style.backgroundColor = "var(--color-gray-dark)";
            detectedSkinBadge.style.color = "#FFFFFF";
        } else {
            detectedSkinBadge.style.backgroundColor = "var(--color-sage)";
            detectedSkinBadge.style.color = "#FFFFFF";
        }

        // Populating list of physiological findings
        findingsContainer.innerHTML = "";
        report.findings.forEach(finding => {
            const li = document.createElement("li");
            li.innerText = finding;
            findingsContainer.appendChild(li);
        });

        // Populating routine catalog list cards
        catalogContainer.innerHTML = "";
        
        report.routine.forEach(item => {
            const p = item.product;
            
            // Map product images to specific generated asset paths
            // Glazing Milk -> collection.png, Lip Treatment -> lips.png, else general collection
            let displayImage = "/static/images/collection.jpg";
            if (p.image) {
                displayImage = "/static/images/" + p.image;
            }

            const cardHtml = `
                <div class="catalog-card" id="card-${p.slug}" style="display: flex; flex-direction: column; gap: 15px; align-items: center; text-align: center; page-break-inside: avoid;">
                    <div class="card-image-wrapper" style="width: 120px; min-width: 120px; height: 160px; min-height: 160px; background: #EBE9E3; border-radius: 8px; overflow: hidden; display: flex; align-items: center; justify-content: center;">
                        <img src="${displayImage}" alt="${p.name}" style="width: 100%; height: 100%; min-width: 120px; min-height: 160px; object-fit: cover; mix-blend-mode: multiply;">
                    </div>
                    <div style="flex: 1; display: flex; flex-direction: column; justify-content: flex-start; align-items: center;">
                        <div class="card-step-badge">${item.step}</div>
                        <h4 class="card-product-title">${p.name}</h4>
                        
                        <div class="card-ingredients-pills">
                            ${p.active_ingredients.map(ing => {
                                const definition = ingredientGlossary[ing] || "Principio attivo selezionato scientificamente.";
                                return `<span class="ingredient-pill tooltip-container">${ing}<span class="tooltip-text">${definition}</span></span>`;
                            }).join("")}
                        </div>
                        
                        <p class="card-product-descr">${p.description}</p>
                        <p class="card-biological-action">${p.chemistry_action}</p>
                    </div>
                    
                    <div class="card-buy-section">
                        <div class="card-justification" style="font-size: 12px; color: var(--color-text-light); max-width: 60%; margin-right: 10px;">
                            <strong>Azione Biologica:</strong> ${p.justification}
                        </div>
                        <a href="${p.url}" target="_blank" class="btn btn-primary btn-buy">SHOP SU RHODE</a>
                    </div>
                </div>
            `;
            catalogContainer.insertAdjacentHTML("beforeend", cardHtml);
        });

        // Initialize Projection Chart
        const ctx = document.getElementById('projection-chart').getContext('2d');
        
        // Destroy previous chart if it exists
        if (window.projectionChart) {
            window.projectionChart.destroy();
        }

        const startScore = report.health_score;
        const targetScore = Math.min(startScore + 25, 98); // Projected realistic improvement
        
        window.projectionChart = new Chart(ctx, {
            type: 'line',
            data: {
                labels: [dict.chart_label_today, dict.chart_label_day + ' 7', dict.chart_label_day + ' 14', dict.chart_label_day + ' 21', dict.chart_label_day + ' 30'],
                datasets: [{
                    label: dict.chart_label_title,
                    data: [
                        startScore,
                        startScore + (targetScore - startScore) * 0.3,
                        startScore + (targetScore - startScore) * 0.6,
                        startScore + (targetScore - startScore) * 0.85,
                        targetScore
                    ],
                    borderColor: '#1C1B17',
                    backgroundColor: 'rgba(28, 27, 23, 0.05)',
                    borderWidth: 2,
                    tension: 0.4, // Smooth curve
                    fill: true,
                    pointBackgroundColor: '#C58B7C',
                    pointBorderColor: '#FFFFFF',
                    pointBorderWidth: 2,
                    pointRadius: 4,
                    pointHoverRadius: 6
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: { display: false },
                    tooltip: {
                        backgroundColor: '#1C1B17',
                        titleFont: { family: 'Outfit', size: 13 },
                        bodyFont: { family: 'Outfit', size: 14, weight: 'bold' },
                        padding: 10,
                        displayColors: false,
                        callbacks: {
                            label: function(context) { return context.parsed.y.toFixed(0) + '%'; }
                        }
                    }
                },
                scales: {
                    y: {
                        min: Math.max(0, startScore - 10),
                        max: 100,
                        grid: { color: 'rgba(0,0,0,0.05)', drawBorder: false },
                        ticks: { font: { family: 'Outfit' }, stepSize: 10, callback: (val) => val + '%' }
                    },
                    x: {
                        grid: { display: false, drawBorder: false },
                        ticks: { font: { family: 'Outfit' } }
                    }
                }
            }
        });

        // Setup PDF Download Event Listener
        document.getElementById('btn-download-pdf').onclick = function() {
            const element = document.getElementById('results-section');
            
            // html2canvas sometimes renders blank if the user scrolled down.
            // scrollY: 0 and specific window heights fix this.
            // Temporarily lock width to force a desktop layout for the PDF screenshot
            const originalWidth = element.style.width;
            const originalMaxWidth = element.style.maxWidth;
            const originalMargin = element.style.margin;
            element.style.width = '800px';
            element.style.maxWidth = '800px';
            element.style.margin = '0 auto';
            element.style.padding = '20px';

            const opt = {
                margin:       [15, 15, 15, 15],
                filename:     'rhode_skin_diagnostic.pdf',
                image:        { type: 'jpeg', quality: 1.0 },
                html2canvas:  { 
                    scale: 2, 
                    useCORS: true, 
                    scrollY: 0,
                    windowWidth: 800
                },
                jsPDF:        { unit: 'mm', format: 'a4', orientation: 'portrait' },
                pagebreak:    { mode: ['avoid-all', 'css', 'legacy'] }
            };
            
            // Scroll to top just to be absolutely safe
            const originalScroll = window.scrollY;
            window.scrollTo(0, 0);
            
            // Temporarily hide the button itself so it doesn't appear in the PDF
            this.style.display = 'none';
            
            html2pdf().set(opt).from(element).save().then(() => {
                // Restore the button, styles and scroll position
                element.style.width = originalWidth;
                element.style.maxWidth = originalMaxWidth;
                element.style.margin = originalMargin;
                element.style.padding = '';
                this.style.display = 'inline-block';
                window.scrollTo(0, originalScroll);
            });
        };

        // Reset submit button state
        btnNext.disabled = false;
        btnNext.innerText = translations[currentLang].btn_next;
    }
});