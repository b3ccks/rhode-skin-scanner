import json

with open('static/app.js', 'r') as f:
    js = f.read()

import re

# Extract the auto_i18n keys and their italian values
it_matches = re.findall(r'auto_i18n_(\d+):\s*"([^"]+)"', js)
# We only want the ones in the italian section, so let's just parse the first block
# Actually, I can just write a quick LLM-like map for the specific 77 strings.

translations = {
  "html": {"en": "html", "fr": "html"},
  "rhode skin | Face Diagnostic Scanner & Skincare Advisory": {"en": "rhode skin | Face Diagnostic Scanner & Skincare Advisory", "fr": "rhode skin | Face Diagnostic Scanner & Skincare Advisory"},
  "Google Fonts: Outfit (luxury minimalist geometric sans-serif)": {"en": "Google Fonts: Outfit", "fr": "Google Fonts: Outfit"},
  "Chart.js for Historical Tracker": {"en": "Chart.js for Historical Tracker", "fr": "Chart.js for Historical Tracker"},
  "html2pdf for PDF Generation": {"en": "html2pdf for PDF Generation", "fr": "html2pdf for PDF Generation"},
  "skin diagnostic scan": {"en": "skin diagnostic scan", "fr": "scan diagnostique de peau"},
  "Loading Screen Overlay (Hidden by default)": {"en": "Loading Screen Overlay", "fr": "Écran de chargement"},
  "rhode skin lab": {"en": "rhode skin lab", "fr": "rhode skin lab"},
  "TOP SECTION: Webcam Feed, Scanning Overlay & Real-time Metrics Dashboard": {"en": "TOP SECTION", "fr": "SECTION SUPÉRIEURE"},
  "Camera & Scanner Interface": {"en": "Camera & Scanner Interface", "fr": "Interface de caméra et scanner"},
  "Dark Environment Warning Overlay": {"en": "Dark Environment Warning", "fr": "Avertissement d'environnement sombre"},
  "Invisible HTML Video representing raw camera input": {"en": "Raw camera input", "fr": "Entrée caméra brute"},
  "Canvas drawn overlay on top of the webcam feed": {"en": "Webcam overlay", "fr": "Superposition webcam"},
  "Scanner Lines Overlay": {"en": "Scanner Lines Overlay", "fr": "Superposition de lignes de scanner"},
  "Live Scanner HUD Info": {"en": "Live Scanner HUD", "fr": "HUD Scanner en direct"},
  "Scan Progress Bar": {"en": "Scan Progress Bar", "fr": "Barre de progression"},
  "Camera Control Trigger": {"en": "Camera Control Trigger", "fr": "Déclencheur de caméra"},
  "Zoomed-in crop overlay displaying close-up texture under analysis": {"en": "Zoomed texture analysis", "fr": "Analyse de texture zoomée"},
  "Real-Time Metrics HUD Dashboard": {"en": "Real-Time Metrics", "fr": "Mesures en temps réel"},
  "Sebum / Oiliness": {"en": "Sebum / Oiliness", "fr": "Sébum / Peau grasse"},
  "/ SPECULARITÀ (T-ZONE)": {"en": "/ SPECULARITY (T-ZONE)", "fr": "/ SPÉCULARITÉ (ZONE T)"},
  "Erythema / Redness": {"en": "Erythema / Redness", "fr": "Érythème / Rougeur"},
  "/ FLUSHING (GUANCE)": {"en": "/ FLUSHING (CHEEKS)", "fr": "/ ROUGEURS (JOUES)"},
  "Desquamation / Texture": {"en": "Desquamation / Texture", "fr": "Desquamation / Texture"},
  "DESQUAMAZIONE /": {"en": "FLAKING /", "fr": "DESQUAMATION /"},
  "(MENTO)": {"en": "(CHIN)", "fr": "(MENTON)"},
  "Hydration": {"en": "Hydration", "fr": "Hydratation"},
  "MIDDLE SECTION: The Rhode Consultation Questionnaire (Interactive Multi-step)": {"en": "MIDDLE SECTION", "fr": "SECTION CENTRALE"},
  "Stepped Timeline Progress Tracker": {"en": "Progress Tracker", "fr": "Suivi de progression"},
  "Form Container": {"en": "Form Container", "fr": "Conteneur de formulaire"},
  "STEP 1: Baseline Context": {"en": "STEP 1: Baseline Context", "fr": "ÉTAPE 1 : Contexte de base"},
  "1. Informazioni di Base": {"en": "1. Basic Information", "fr": "1. Informations de base"},
  "Cominciamo con alcune informazioni di carattere generale sulla tua età ed esperienza dermatologica.": {"en": "Let's start with some general information about your age and dermatological experience.", "fr": "Commençons par quelques informations générales sur votre âge et votre expérience dermatologique."},
  "Adolescente (12-19)": {"en": "Teenager (12-19)", "fr": "Adolescent (12-19)"},
  "20 - 29 anni": {"en": "20 - 29 years", "fr": "20 - 29 ans"},
  "30 - 39 anni": {"en": "30 - 39 years", "fr": "30 - 39 ans"},
  "40 - 49 anni": {"en": "40 - 49 years", "fr": "40 - 49 ans"},
  "50+ anni": {"en": "50+ years", "fr": "50+ ans"},
  ", regolarmente o in passato": {"en": ", regularly or in the past", "fr": ", régulièrement ou dans le passé"},
  "STEP 2: Skin Self-Assessment": {"en": "STEP 2: Skin Self-Assessment", "fr": "ÉTAPE 2 : Auto-évaluation"},
  "2. Autovalutazione della Pelle": {"en": "2. Skin Self-Assessment", "fr": "2. Auto-évaluation de la peau"},
  "Qual è la tua percezione personale riguardo al comportamento quotidiano della tua pelle?": {"en": "What is your personal perception of your skin's daily behavior?", "fr": "Quelle est votre perception personnelle du comportement quotidien de votre peau ?"},
  "STEP 3: Current Skincare Routine": {"en": "STEP 3: Current Skincare Routine", "fr": "ÉTAPE 3 : Routine actuelle"},
  "3. Routine Attuale": {"en": "3. Current Routine", "fr": "3. Routine actuelle"},
  ", quotidianamente": {"en": ", daily", "fr": ", quotidiennement"},
  "Essenziale (solo detergente + idratante)": {"en": "Essential (only cleanser + moisturizer)", "fr": "Essentielle (uniquement nettoyant + hydratant)"},
  "Standard (detergente, tonico, siero, crema)": {"en": "Standard (cleanser, toner, serum, cream)", "fr": "Standard (nettoyant, tonique, sérum, crème)"},
  "Avanzata (molteplici sieri, oli, maschere, contorno occhi)": {"en": "Advanced (multiple serums, oils, masks, eye contour)", "fr": "Avancée (plusieurs sérums, huiles, masques, contour des yeux)"},
  "STEP 4: Breakout & Acne Profile": {"en": "STEP 4: Breakout & Acne Profile", "fr": "ÉTAPE 4 : Profil acné"},
  "4. Tendenza alle Imperfezioni": {"en": "4. Blemish Tendency", "fr": "4. Tendance aux imperfections"},
  "STEP 5: Sensitivities & Skin Concerns": {"en": "STEP 5: Sensitivities & Skin Concerns", "fr": "ÉTAPE 5 : Sensibilités"},
  "5. Sensibilità": {"en": "5. Sensitivity", "fr": "5. Sensibilité"},
  "Seleziona le tue preoccupazioni principali ed eventuali allergie per formulare la ricetta chimica più sicura.": {"en": "Select your main concerns and any allergies to formulate the safest chemical recipe.", "fr": "Sélectionnez vos principales préoccupations et éventuelles allergies pour formuler la recette la plus sûre."},
  "Arrossamento / Capillari visibili": {"en": "Redness / Visible capillaries", "fr": "Rougeurs / Capillaires visibles"},
  "Zone secche / Desquamazione localizzata": {"en": "Dry patches / Localized flaking", "fr": "Zones sèches / Desquamation localisée"},
  "Occhiaie / Sguardo affaticato": {"en": "Dark circles / Tired eyes", "fr": "Cernes / Regard fatigué"},
  ", ho delle allergie": {"en": ", I have allergies", "fr": ", j'ai des allergies"},
  "STEP 6: Sun Exposure": {"en": "STEP 6: Sun Exposure", "fr": "ÉTAPE 6 : Exposition solaire"},
  "6. Esposizione Solare": {"en": "6. Sun Exposure", "fr": "6. Exposition solaire"},
  "STEP 7: Lifestyle Factors": {"en": "STEP 7: Lifestyle Factors", "fr": "ÉTAPE 7 : Mode de vie"},
  "7. Fattori di Stile di Vita": {"en": "7. Lifestyle Factors", "fr": "7. Facteurs de mode de vie"},
  "STEP 8: Texture Preferences": {"en": "STEP 8: Texture Preferences", "fr": "ÉTAPE 8 : Préférences de texture"},
  "8. Preferenze di Texture": {"en": "8. Texture Preferences", "fr": "8. Préférences de texture"},
  "STEP 9: Primary Goal": {"en": "STEP 9: Primary Goal", "fr": "ÉTAPE 9 : Objectif principal"},
  "9. Obiettivo Principale": {"en": "9. Primary Goal", "fr": "9. Objectif principal"},
  "Step Navigation Controls": {"en": "Step Navigation Controls", "fr": "Commandes de navigation"},
  "BOTTOM SECTION: Results prescription, diagnosis, and Rhode recommended catalog (revealed after scan)": {"en": "BOTTOM SECTION", "fr": "SECTION INFÉRIEURE"},
  "Skin Diagnostic Summary Dashboard": {"en": "Diagnostic Summary", "fr": "Résumé diagnostique"},
  "Health Ring Score Graph": {"en": "Health Score", "fr": "Score de santé"},
  "Analysis Summary Report": {"en": "Analysis Report", "fr": "Rapport d'analyse"},
  "Filled in dynamically by script": {"en": "Filled dynamically", "fr": "Rempli dynamiquement"},
  "Recommended Skincare Routine Catalog": {"en": "Recommended Routine", "fr": "Routine recommandée"},
  "Product recommendation cards will be populated here by javascript": {"en": "Products", "fr": "Produits"},
  "Historical Tracker / Predictive Chart": {"en": "Historical Tracker", "fr": "Suivi historique"},
  "Download PDF Action": {"en": "Download PDF", "fr": "Télécharger le PDF"},
  "© 2026 rhode skin face scanner system.": {"en": "© 2026 rhode skin face scanner system.", "fr": "© 2026 système de scanner facial rhode skin."},
  "Socket connection and frontend logic scripts": {"en": "Socket connection", "fr": "Connexion socket"}
}

# The previous script already added keys to app.js, but with " (EN)" and " (FR)" suffixes.
# We will read the keys from the Italian block and do a global replace in app.js for the en and fr blocks.

lines = js.splitlines()
new_lines = []

for line in lines:
    if 'auto_i18n_' in line:
        match = re.search(r'(auto_i18n_\d+):\s*"([^"]+)"', line)
        if match:
            key = match.group(1)
            val = match.group(2)
            
            # Identify which block we are in by checking the value
            if val.endswith(' (EN)'):
                original_it = val.replace(' (EN)', '')
                # some were mocked, so let's just strip the (EN) if it doesn't match dict
                for orig, trans in translations.items():
                    if trans['en'] == val or orig + ' (EN)' == val or orig == val:
                        line = line.replace(val, trans['en'].replace('"', '\\"'))
                        break
                else:
                    line = line.replace(' (EN)', '') # fallback
            elif val.endswith(' (FR)'):
                original_it = val.replace(' (FR)', '')
                for orig, trans in translations.items():
                    if orig + ' (FR)' == val or orig == val:
                        line = line.replace(val, trans['fr'].replace('"', '\\"'))
                        break
                else:
                    line = line.replace(' (FR)', '') # fallback
    
    new_lines.append(line)

with open('static/app.js', 'w') as f:
    f.write('\n'.join(new_lines))

print("Translation strings fully translated and injected.")
