import re

with open('recommender.py', 'r') as f:
    content = f.read()

# We want to replace the `def analyze_skin_data` and everything below it
idx = content.find("def analyze_skin_data")
if idx == -1:
    print("Could not find analyze_skin_data")
    exit(1)

base_code = content[:idx]

new_func = """def analyze_skin_data(answers, scan_results, lang="en"):
    # 1. Parse questionnaire
    age = answers.get("age", "20s")
    derm = answers.get("dermatologist", "no")
    self_skin = answers.get("self_skin_type", "normal")
    routine_len = answers.get("products", "standard") # essential, standard, advanced
    breakouts = answers.get("breakouts", "rare")
    sensitivities = answers.get("sensitivities", [])
    spf = answers.get("spf_usage", "daily")
    lifestyle = answers.get("lifestyle", "balanced")
    texture = answers.get("texture", "lightweight")
    primary_goal = answers.get("primary_goal", "barrier")

    # 2. Extract scan results
    oiliness = float(scan_results.get("oiliness", 0.3))
    redness = float(scan_results.get("redness", 0.2))
    roughness = float(scan_results.get("roughness", 0.2))
    hydration = float(scan_results.get("hydration", 0.6))

    # 3. Algorithm: Heavier weights on questionnaire to create varied profiles
    oily_score = oiliness * 0.5
    dry_score = (1.0 - hydration) * 0.4 + roughness * 0.3
    red_score = redness * 0.6
    
    if self_skin == "oily": oily_score += 0.4
    if self_skin == "dry": dry_score += 0.4
    if self_skin == "combination": 
        oily_score += 0.25
        dry_score += 0.25
    if self_skin == "sensitive": red_score += 0.4
    
    if breakouts in ["occasional", "frequent"]: oily_score += 0.2; red_score += 0.1
    if "redness" in sensitivities: red_score += 0.3
    if "dry_patches" in sensitivities: dry_score += 0.3
    
    # Lifestyle impacts
    if lifestyle == "stress": 
        red_score += 0.2
        dry_score += 0.1
    elif lifestyle == "dehydrated":
        dry_score += 0.3

    findings = []
    
    if red_score > 0.65:
        analyzed_skin_type = {"en": "Sensitive", "it": "Sensibile", "fr": "Sensible"}[lang]
        msg = {"en": "High epidermal sensitivity and erythema detected.", "it": "Rilevata elevata sensibilità epidermica ed eritema.", "fr": "Haute sensibilité épidermique et érythème détectés."}
        findings.append(msg[lang])
    elif oily_score > 0.6 and dry_score > 0.6:
        analyzed_skin_type = {"en": "Combination", "it": "Mista", "fr": "Mixte"}[lang]
        msg = {"en": "Combination profile: elevated T-Zone sebum with cheek dehydration.", "it": "Profilo misto: sebo elevato nella Zona-T con disidratazione sulle guance.", "fr": "Profil mixte : sébum élevé sur la zone T avec déshydratation des joues."}
        findings.append(msg[lang])
    elif oily_score > 0.6:
        analyzed_skin_type = {"en": "Oily", "it": "Grassa", "fr": "Grasse"}[lang]
        msg = {"en": "Elevated sebaceous gland activity.", "it": "Elevata attività delle ghiandole sebacee rilevata.", "fr": "Activité élevée des glandes sébacées détectée."}
        findings.append(msg[lang])
    elif dry_score > 0.6:
        analyzed_skin_type = {"en": "Dry", "it": "Secca", "fr": "Sèche"}[lang]
        msg = {"en": "Compromised lipid barrier indicating epidermal dehydration.", "it": "Barriera lipidica compromessa indicante disidratazione epidermica.", "fr": "Barrière lipidique compromise indiquant une déshydratation épidermique."}
        findings.append(msg[lang])
    else:
        analyzed_skin_type = {"en": "Normal", "it": "Normale", "fr": "Normale"}[lang]
        msg = {"en": "Balanced lipid-moisture ratio.", "it": "Equilibrio bilanciato tra lipidi e idratazione.", "fr": "Rapport équilibré entre les lipides et l'hydratation."}
        findings.append(msg[lang])

    # Dynamic goal findings
    if primary_goal == "acne_control":
        msg = {"en": "Focus applied on non-comedogenic barrier repair to target breakouts.", "it": "Focus applicato sulla riparazione non comedogena per contrastare le imperfezioni.", "fr": "Focus appliqué sur la réparation non comédogène pour cibler les éruptions cutanées."}
        findings.append(msg[lang])
    elif primary_goal == "anti_aging":
        msg = {"en": "Routine optimized for collagen synthesis and cellular turnover.", "it": "Routine ottimizzata per la sintesi del collagene e il turnover cellulare.", "fr": "Routine optimisée pour la synthèse du collagène et le renouvellement cellulaire."}
        findings.append(msg[lang])

    # 4. Dynamic Routine Construction
    routine_products = []
    
    def add_product(step, prod_key, justification_en, justification_it, justification_fr):
        p = PRODUCTS[prod_key]
        item = {
            "step": step,
            "product": {
                "name": p["locales"][lang]["name"],
                "slug": p["slug"],
                "url": p["url"],
                "image": p["image"],
                "active_ingredients": p["active_ingredients"],
                "description": p["locales"][lang]["description"],
                "chemistry_action": p["locales"][lang]["chemistry_action"],
                "justification": {"en": justification_en, "it": justification_it, "fr": justification_fr}[lang]
            }
        }
        routine_products.append(item)

    step_counter = 1
    def get_step_title(base_en, base_it, base_fr):
        nonlocal step_counter
        t = {"en": f"Step {step_counter}: {base_en}", "it": f"Step {step_counter}: {base_it}", "fr": f"Étape {step_counter} : {base_fr}"}[lang]
        step_counter += 1
        return t

    # Cleanse (Always present, fundamental)
    add_product(
        get_step_title("Cleanse", "Detersione", "Nettoyer"), 
        "cleanser", 
        "Bromelain provides gentle enzymatic exfoliation without irritating.",
        "La bromelina fornisce una delicata esfoliazione enzimatica senza irritare.",
        "La bromélaïne offre une exfoliation enzymatique douce sans irriter."
    )

    # If routine is essential, skip essence/mist unless very dry
    is_essential = (routine_len == "essential")

    # Prep (Essence)
    if not is_essential or dry_score > 0.7:
        if dry_score > 0.6 or red_score > 0.6 or primary_goal == "barrier":
            add_product(
                get_step_title("Prep", "Preparazione", "Préparer"), 
                "essence_milk",
                "Ceramides repair lipid gaps while Beta-Glucan soothes sensitivity.",
                "Le ceramidi riparano i vuoti lipidici mentre il Beta-Glucano lenisce la sensibilità.",
                "Les céramides réparent les lacunes lipidiques tandis que le bêta-glucane apaise la sensibilité."
            )
        else:
            add_product(
                get_step_title("Prep", "Preparazione", "Préparer"), 
                "essence_mist",
                "Ectoin forms a protective shield against environmental stressors.",
                "L'Ectoina forma uno scudo protettivo contro gli stress ambientali.",
                "L'Ectoïne forme un bouclier protecteur contre les agresseurs environnementaux."
            )

    # Treat (Serum) - Skip for essential routine if they don't have anti-aging or acne goals
    if routine_len in ["standard", "advanced"] or primary_goal in ["anti_aging", "glow"]:
        add_product(
            get_step_title("Treat", "Trattamento", "Traiter"), 
            "serum",
            "Niacinamide regulates sebum, while Peptides stimulate collagen.",
            "La niacinamide regola il sebo, mentre i peptidi stimolano il collagene.",
            "La niacinamide régule le sébum, tandis que les peptides stimulent le collagène."
        )

    # Moisturize (Always present)
    if (dry_score > 0.65 and primary_goal != "acne_control" and texture != "lightweight") or texture == "rich" or age in ["40s", "50s+"]:
        add_product(
            get_step_title("Moisturize", "Idratazione", "Hydrater"), 
            "cream_rich",
            "Murumuru butter provides an intense occlusive barrier to prevent overnight moisture loss.",
            "Il burro di Murumuru fornisce un'intensa barriera occlusiva per prevenire la perdita di umidità notturna.",
            "Le beurre de Murumuru fournit une barrière occlusive intense pour prévenir la perte d'hydratation nocturne."
        )
    else:
        add_product(
            get_step_title("Moisturize", "Idratazione", "Hydrater"), 
            "cream_light",
            "Squalane provides essential lightweight hydration without triggering breakouts.",
            "Lo squalano fornisce idratazione essenziale leggera senza causare imperfezioni.",
            "Le squalane procure une hydratation essentielle légère sans déclencher d'éruptions cutanées."
        )

    # Target Eyes - Only for advanced routine, or older age, or specific concern
    if routine_len == "advanced" or age in ["30s", "40s", "50s+"] or "dark_circles" in sensitivities or "eye_puffiness" in sensitivities:
        add_product(
            get_step_title("Target Eyes", "Target Occhi", "Cibler les Yeux"), 
            "eye_prep",
            "Caffeine restricts micro-vessels to drain puffiness and brighten the under-eye area.",
            "La caffeina restringe i microvasi per drenare il gonfiore e illuminare la zona degli occhi.",
            "La caféine resserre les microvaisseaux pour drainer les poches et illuminer le contour des yeux."
        )

    # Lips - Optional finishing step, always present unless essential
    if not is_essential:
        add_product(
            get_step_title("Lips", "Labbra", "Lèvres"), 
            "lip_prep",
            "Peptides and Cupuacu butter restore lip volume and heal dryness.",
            "I peptidi e il burro di Cupuacu ripristinano il volume delle labbra e curano la secchezza.",
            "Les peptides et le beurre de Cupuaçu restaurent le volume des lèvres et soignent la sécheresse."
        )

    # Calculate overall health score heavily penalized by bad habits
    base_health = 100 - (oiliness * 15 + redness * 25 + roughness * 20 + (1 - hydration) * 20)
    
    # Penalties
    if spf in ["rarely", "never"]: base_health -= 15
    elif spf == "often": base_health -= 5
    if lifestyle == "stress": base_health -= 8
    if lifestyle == "dehydrated": base_health -= 10
    if breakouts == "frequent": base_health -= 10

    health_score = int(max(30, min(98, base_health)))

    return {
        "analyzed_skin_type": analyzed_skin_type,
        "health_score": health_score,
        "findings": findings,
        "routine": routine_products,
        "metrics": {
            "oiliness": round(oiliness * 100),
            "redness": round(redness * 100),
            "roughness": round(roughness * 100),
            "hydration": round(hydration * 100)
        }
    }
"""

with open('recommender.py', 'w') as f:
    f.write(base_code + new_func)

print("Updated recommender.py")
