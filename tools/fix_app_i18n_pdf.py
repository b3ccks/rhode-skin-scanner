import re

with open('static/app.js', 'r') as f:
    js = f.read()

# 1. Update translations dictionary
# (Since the dictionary is huge, we'll just inject the new keys into it via regex)
new_it = """
        step2_q: "Sei mai stata/o da un dermatologo per problemi di pelle?",
        step3_q: "Che tipo di pelle ritieni di avere?",
        step4_q1: "Utilizzi già prodotti per la skincare con regolarità?",
        step4_q2: "Quanti prodotti applichi solitamente nella tua routine quotidiana?",
        step5_q: "Con quale frequenza ti capita di notare la comparsa di brufoli o punti neri?",
        step6_q: "Quali sono le tue preoccupazioni principali? (Seleziona tutto ciò che si applica)",
        step6_q2: "Hai allergie note a frutta a guscio o ingredienti botanici?",
        step7_q: "Con quale frequenza applichi la protezione solare (SPF)?",
        step8_q: "Come descriveresti il tuo livello di stress e riposo attuale?",
        lifestyle_balanced: "Equilibrato (dormo regolarmente, bevo abbastanza acqua)",
        lifestyle_stress: "Stressato (poche ore di sonno, alta tensione)",
        lifestyle_dehydrated: "Disidratato (dimentico spesso di bere acqua durante il giorno)",
        step9_q1: "Quale finish e texture preferisci sul viso?",
        texture_lightweight: "Leggero e fluido (assorbimento rapido, finish opaco/naturale)",
        texture_dewy: "Glazed e luminoso (effetto glow bagnato, sieri gel)",
        texture_rich: "Ricco e avvolgente (creme dense, burri protettivi)",
        step9_q2: "Seleziona il tuo obiettivo primario:",
        goal_barrier: "Riparazione Barriera (lenire, proteggere, curare irritazioni)",
        goal_glow: "Dewy Glow (massima idratazione, luminosità, pelle \\"glass skin\\")",
        goal_anti: "Anti-Aging Preventivo (rassodare, levigare linee sottili)",
        goal_acne: "Controllo Imperfezioni (texture liscia, pori purificati)",
        less_3: "Meno di 3",
        between_3_5: "Tra 3 e 5",
        more_5: "Più di 5",
        btn_back: "INDIETRO","""

new_en = """
        step2_q: "Have you ever seen a dermatologist for skin issues?",
        step3_q: "What is your skin type?",
        step4_q1: "Do you already follow a regular skincare routine?",
        step4_q2: "How many products do you use in your daily routine?",
        step5_q: "How often do you experience breakouts or blackheads?",
        step6_q: "What are your main concerns? (Select all that apply)",
        step6_q2: "Do you have any known allergies to nuts or botanical ingredients?",
        step7_q: "How often do you apply SPF?",
        step8_q: "How would you describe your current stress and rest levels?",
        lifestyle_balanced: "Balanced (sleep regularly, drink enough water)",
        lifestyle_stress: "Stressed (lack of sleep, high tension)",
        lifestyle_dehydrated: "Dehydrated (often forget to drink water during the day)",
        step9_q1: "What finish and texture do you prefer on your face?",
        texture_lightweight: "Lightweight (fast absorption, matte/natural finish)",
        texture_dewy: "Dewy & Glazed (wet glow effect, gel serums)",
        texture_rich: "Rich & comforting (thick creams, protective butters)",
        step9_q2: "Select your primary goal:",
        goal_barrier: "Barrier Repair (soothe, protect, heal irritations)",
        goal_glow: "Dewy Glow (maximum hydration, glass skin)",
        goal_anti: "Preventive Anti-Aging (firming, smoothing fine lines)",
        goal_acne: "Blemish Control (smooth texture, clear pores)",
        less_3: "Less than 3",
        between_3_5: "Between 3 and 5",
        more_5: "More than 5",
        btn_back: "BACK","""

new_fr = """
        step2_q: "Avez-vous déjà consulté un dermatologue pour des problèmes de peau ?",
        step3_q: "Quel est votre type de peau ?",
        step4_q1: "Suivez-vous déjà une routine de soin régulière ?",
        step4_q2: "Combien de produits utilisez-vous dans votre routine quotidienne ?",
        step5_q: "À quelle fréquence avez-vous des éruptions cutanées ou des points noirs ?",
        step6_q: "Quelles sont vos principales préoccupations ? (Sélectionnez tout ce qui s'applique)",
        step6_q2: "Avez-vous des allergies connues aux noix ou aux ingrédients botaniques ?",
        step7_q: "À quelle fréquence appliquez-vous un SPF ?",
        step8_q: "Comment décririez-vous votre niveau de stress et de repos actuel ?",
        lifestyle_balanced: "Équilibré (sommeil régulier, bois assez d'eau)",
        lifestyle_stress: "Stressé (manque de sommeil, tension élevée)",
        lifestyle_dehydrated: "Déshydraté (j'oublie souvent de boire de l'eau)",
        step9_q1: "Quelle texture et finition préférez-vous sur votre visage ?",
        texture_lightweight: "Légère et fluide (absorption rapide, fini mat/naturel)",
        texture_dewy: "Glazed et lumineux (effet glow humide, sérums gels)",
        texture_rich: "Riche et réconfortante (crèmes épaisses, beurres protecteurs)",
        step9_q2: "Sélectionnez votre objectif principal :",
        goal_barrier: "Réparation de la barrière (apaiser, protéger, soigner les irritations)",
        goal_glow: "Dewy Glow (hydratation maximale, peau de verre)",
        goal_anti: "Anti-Âge Préventif (raffermir, lisser les ridules)",
        goal_acne: "Contrôle des imperfections (texture lisse, pores purifiés)",
        less_3: "Moins de 3",
        between_3_5: "Entre 3 et 5",
        more_5: "Plus de 5",
        btn_back: "RETOUR","""

js = js.replace('btn_start: "Avvia Scansione",', 'btn_start: "Avvia Scansione",' + new_it)
js = js.replace('btn_start: "Start Scan",', 'btn_start: "Start Scan",' + new_en)
js = js.replace("btn_start: \"Démarrer l'Analyse\",", "btn_start: \"Démarrer l'Analyse\"," + new_fr)

# 2. Add API re-fetch on language change
sync_logic = """    // Re-render chart if it exists to update labels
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
    }"""

js = js.replace('    // Re-render chart if it exists to update labels\n    if (window.projectionChart && window.lastReport) {\n        renderSkincareReport(window.lastReport);\n    }', sync_logic)

# Save global state in form submit so we can re-use it
js = js.replace('const answers = {};', 'window.answers = {}; const answers = window.answers;')
js = js.replace('const finalMetrics = {', 'window.finalMetrics = {')
js = js.replace('scan_results: finalMetrics', 'scan_results: window.finalMetrics')

# 3. Rewrite PDF generator
old_pdf_btn = """        btnPdf.onclick = () => {
            const element = document.getElementById('results-section');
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
        };"""

new_pdf_btn = """        btnPdf.onclick = () => {
            // Build a completely virtual, text-only, styling-free DOM for perfect PDF generation
            const pdfContainer = document.createElement('div');
            pdfContainer.style.width = '100%';
            pdfContainer.style.fontFamily = 'Helvetica, Arial, sans-serif';
            pdfContainer.style.color = '#000';
            pdfContainer.style.backgroundColor = '#fff';
            pdfContainer.style.padding = '20px';
            
            let htmlString = `
                <div style="text-align: center; margin-bottom: 30px;">
                    <h1 style="font-weight: 300; letter-spacing: 2px; text-transform: uppercase;">rhode skin lab</h1>
                    <h2 style="font-weight: normal; color: #555;">${translations[currentLang].routine_title}</h2>
                    <p>${translations[currentLang].profile_detected} <strong>${report.analyzed_skin_type}</strong></p>
                    <p>${translations[currentLang].health_score} <strong>${report.health_score}/100</strong></p>
                </div>
                
                <h3 style="border-bottom: 1px solid #ccc; padding-bottom: 5px;">${translations[currentLang].findings_title}</h3>
                <ul style="line-height: 1.6; margin-bottom: 30px;">
            `;
            
            report.findings.forEach(f => {
                htmlString += `<li>${f}</li>`;
            });
            
            htmlString += `</ul>
                <h3 style="border-bottom: 1px solid #ccc; padding-bottom: 5px;">Prescription</h3>
                <div style="margin-top: 20px;">
            `;
            
            report.routine.forEach(p => {
                htmlString += `
                    <div style="margin-bottom: 25px; page-break-inside: avoid;">
                        <h4 style="margin: 0 0 5px 0;">${p.step} - ${p.product.name}</h4>
                        <p style="margin: 0 0 5px 0; font-size: 14px; color: #444;"><em>${p.product.description}</em></p>
                        <p style="margin: 0 0 5px 0; font-size: 14px;"><strong>Active Ingredients:</strong> ${p.product.active_ingredients.join(', ')}</p>
                        <p style="margin: 0; font-size: 14px; background: #f9f9f9; padding: 10px; border-left: 3px solid #000;">${p.product.justification}</p>
                    </div>
                `;
            });
            
            htmlString += `</div><p style="margin-top: 40px; font-size: 10px; color: #888; text-align: center;">${translations[currentLang].disclaimer}</p>`;
            
            pdfContainer.innerHTML = htmlString;
            
            const opt = {
                margin:       [20, 20, 20, 20],
                filename:     'rhode_prescription.pdf',
                image:        { type: 'jpeg', quality: 1.0 },
                html2canvas:  { scale: 2, useCORS: true },
                jsPDF:        { unit: 'mm', format: 'a4', orientation: 'portrait' }
            };
            
            html2pdf().set(opt).from(pdfContainer).save();
        };"""

js = js.replace(old_pdf_btn, new_pdf_btn)

with open('static/app.js', 'w') as f:
    f.write(js)

print("Updated app.js for full i18n and text-only PDF")
