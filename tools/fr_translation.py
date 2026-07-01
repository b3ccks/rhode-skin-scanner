import re

with open('static/app.js', 'r') as f:
    js = f.read()

# We need to build the complete 'fr' block.
fr_dict = {
        "btn_calibrate": "Calibrer la Caméra",
        "btn_start": "Démarrer l'Analyse",
        "hud_light": "Éclairage insuffisant. Rapprochez-vous d'une source lumineuse.",
        "hud_start": "DÉMARRER LA CAMÉRA",
        "hud_wait": "EN ATTENTE",
        "hud_zoom": "MICRO-ZOOM ACTIF",
        "rt_title": "ANALYSE PHYSIOLOGIQUE EN TEMPS RÉEL",
        "rt_desc": "La caméra détecte les paramètres épidermiques en parallèle avec le questionnaire. Gardez votre visage centré.",
        "metric_hyd": "HYDRATATION ÉPIDERMIQUE",
        "metric_oil": "SÉBUM",
        "metric_red": "ÉRYTHÈME",
        "metric_tex": "TEXTURE",
        "conn_state": "État de connexion :",
        "conn_disc": "DÉCONNECTÉ",
        "conn_conn": "CONNECTÉ",
        "ans_no_never": "Non, jamais",
        "ans_dry_desc": "Sèche (tiraille, pèle facilement)",
        "ans_oily_desc": "Grasse (brillante partout, pores dilatés)",
        "ans_combo_desc": "Mixte (zone T brillante, joues sèches/normales)",
        "ans_sens_desc": "Sensible (rougeurs fréquentes, picotements avec les produits)",
        "ans_norm_desc": "Normale (équilibrée, sans problèmes particuliers)",
        "desc_routine": "Parlez-nous de vos habitudes actuelles concernant l'utilisation de cosmétiques au quotidien.",
        "ans_no_occ": "Non, seulement occasionnellement ou jamais",
        "desc_acne": "Nous mesurons la fréquence et la nature des éruptions cutanées ou de l'obstruction des pores.",
        "ans_acne_rare": "Rarement (moins d'une fois par mois)",
        "ans_acne_occ": "Occasionnellement (lié au stress, aux hormones ou à l'alimentation)",
        "ans_acne_freq": "Fréquemment (éruptions constantes, imperfections actives)",
        "ans_puff": "Poches sous les yeux / Gonflement",
        "ans_no_allergy": "Non, aucune allergie",
        "desc_uv": "Les dommages causés par les UV sont l'une des principales causes de dégradation de la barrière cutanée.",
        "ans_uv_daily": "Tous les jours, religieusement",
        "ans_uv_often": "Souvent, surtout en été ou si je sors",
        "ans_uv_rare": "Rarement, uniquement à la plage ou en vacances",
        "desc_lifestyle": "La peau reflète l'environnement interne. Évaluons les facteurs de stress oxydatif.",
        "desc_texture": "Pour une routine agréable, il est essentiel de choisir des formules avec lesquelles vous vous sentez à l'aise.",
        "desc_goal": "Quel est l'objectif numéro un que vous souhaitez atteindre avec cette routine rhode ?",
        "res_title": "votre recette rhode",
        "res_desc": "Sur la base des scanners du visage et des réponses biologiques, nous avons calculé la combinaison idéale d'actifs chimiques pour restaurer la santé de votre barrière cutanée.",
        "res_health": "SANTÉ BARRIÈRE",
        "res_type": "TYPE DE PEAU DÉTECTÉ :",
        "res_calc": "Calcul en cours...",
        "res_phys": "Évaluation physiologique",
        "cat_title": "VOTRE PROGRAMME QUOTIDIEN Personnalisé",
        "cat_desc": "Superposition de produits recommandée en fonction de la stabilité chimique des formules.",
        "footer_rights": "Tous droits réservés.",
        
        "hdr_sub": "scan diagnostique de peau",
        "hdr_lab": "rhode skin lab",
        "step1_t": "1. Informations de base",
        "step1_a1": "Adolescent (12-19)",
        "step1_a2": "20 - 29 ans",
        "step1_a3": "30 - 39 ans",
        "step1_a4": "40 - 49 ans",
        "step1_a5": "50+ ans",
        "step1_q2": "Avez-vous déjà consulté un dermatologue pour des problèmes de peau ?",
        "step1_a6": "Oui, régulièrement ou par le passé",
        "step2_t": "2. Auto-évaluation de la peau",
        "step2_q": "Quel type de peau pensez-vous avoir ?",
        "step3_t": "3. Routine actuelle",
        "step3_q1": "Utilisez-vous déjà des produits de soin régulièrement ?",
        "step3_a1": "Oui, quotidiennement",
        "step3_q2": "Combien de produits appliquez-vous habituellement dans votre routine quotidienne ?",
        "step3_a2": "Essentielle (uniquement nettoyant + hydratant)",
        "step3_a3": "Standard (nettoyant, tonique, sérum, crème)",
        "step3_a4": "Avancée (plusieurs sérums, huiles, masques, contour des yeux)",
        "step4_t": "4. Tendance aux imperfections",
        "step4_q": "À quelle fréquence remarquez-vous l'apparition de boutons ou de points noirs ?",
        "step5_t": "5. Sensibilité",
        "step5_q1": "Quelles sont vos principales préoccupations ? (Sélectionnez tout ce qui s'applique)",
        "step5_a1": "Rougeurs / Capillaires visibles",
        "step5_a2": "Zones sèches / Desquamation localisée",
        "step5_a3": "Cernes / Regard fatigué",
        "step5_q2": "Avez-vous des allergies connues aux fruits à coque ou aux ingrédients botaniques ?",
        "step5_a4": "Oui, j'ai des allergies",
        "step6_t": "6. Exposition solaire",
        "step6_q": "À quelle fréquence appliquez-vous une protection solaire (SPF) ?",
        "step7_t": "7. Facteurs de mode de vie",
        "step7_q": "Comment décririez-vous votre niveau actuel de stress et de repos ?",
        "step8_t": "8. Préférences de texture",
        "step8_q": "Quelle finition et quelle texture préférez-vous sur votre visage ?",
        "step9_t": "9. Objectif principal",
        "step9_q": "Sélectionnez votre objectif principal :",
        "btn_back": "RETOUR",
        "footer_sys": "© 2026 système de scanner facial rhode skin.",
        
        "step1_desc": "Commençons par quelques informations générales sur votre âge et votre expérience dermatologique.",
        "step2_desc": "Quelle est votre perception personnelle du comportement quotidien de votre peau ?",
        "step5_desc": "Sélectionnez vos principales préoccupations et éventuelles allergies pour formuler la recette chimique la plus sûre.",
        
        "step7_a1": "Équilibré (sommeil régulier, assez d'eau)",
        "step7_a2": "Stressé (peu d'heures de sommeil, tension élevée)",
        "step7_a3": "Déshydraté (j'oublie souvent de boire de l'eau)",
        "step8_a1": "Léger et fluide (absorption rapide, fini naturel)",
        "step8_a2": "Glazed et lumineux (effet glow, sérums en gel)",
        "step8_a3": "Riche et réconfortant (crèmes épaisses, beurres)",
        "step9_a1": "Réparation de la barrière (apaiser, protéger, soigner)",
        "step9_a2": "Dewy Glow (hydratation maximale, éclat, \"glass skin\")",
        "step9_a3": "Anti-âge préventif (raffermir, lisser les ridules)",
        "step9_a4": "Contrôle des imperfections (texture lisse, pores purifiés)"
}

# We replace the entire `fr: { ... }` block in app.js
# First let's find the start and end of the fr block.
start_idx = js.find('fr: {')
if start_idx != -1:
    end_idx = js.find('    }', start_idx)
    if end_idx != -1:
        # Build the new block
        new_block = "fr: {\n"
        for k, v in fr_dict.items():
            safe_v = v.replace('"', '\\"')
            new_block += f'        {k}: "{safe_v}",\n'
        new_block += "    }"
        
        js = js[:start_idx] + new_block + js[end_idx+5:]

with open('static/app.js', 'w') as f:
    f.write(js)

print("Updated app.js with full French dictionary")
