import json

code = '''import math

# Multi-language Products Database
PRODUCTS = {
    "cleanser": {
        "slug": "pineapple-refresh",
        "url": "https://www.rhodeskin.com/products/pineapple-refresh",
        "image": "pineapple_refresh.png",
        "active_ingredients": ["Pineapple Enzyme (Bromelain)", "Polyglutamic Acid", "Green Tea Extract"],
        "locales": {
            "en": {
                "name": "Pineapple Refresh Cleanser",
                "description": "A refreshing, balm-to-lather daily cleanser that cleanses skin without drying it out.",
                "chemistry_action": "Bromelain (Pineapple Enzyme) gently hydrolyzes keratin proteins promoting cellular turnover without the irritation of physical scrubs. Polyglutamic Acid acts as a powerful humectant, locking in moisture during the washing process to prevent trans-epidermal water loss (TEWL)."
            },
            "it": {
                "name": "Pineapple Refresh Cleanser",
                "description": "Un detergente quotidiano rinfrescante che si trasforma da balsamo a schiuma, detergendo la pelle senza seccarla.",
                "chemistry_action": "La Bromelina (Enzima dell'Ananas) idrolizza delicatamente le proteine cheratiniche promuovendo il turnover cellulare senza l'irritazione degli scrub fisici. L'Acido Poliglutammico agisce come potente umettante, bloccando l'umidità durante il lavaggio per prevenire la perdita d'acqua trans-epidermica (TEWL)."
            },
            "fr": {
                "name": "Pineapple Refresh Cleanser",
                "description": "Un nettoyant quotidien rafraîchissant baume-en-mousse qui nettoie la peau sans la dessécher.",
                "chemistry_action": "La Bromélaïne (Enzyme d'Ananas) hydrolyse en douceur les protéines de kératine favorisant le renouvellement cellulaire sans l'irritation des gommages physiques. L'Acide Polyglutamique agit comme un puissant humectant, scellant l'hydratation pendant le lavage pour prévenir la perte en eau trans-épidermique (TEWL)."
            }
        }
    },
    "essence_milk": {
        "slug": "glazing-milk",
        "url": "https://www.rhodeskin.com/products/glazing-milk",
        "image": "glazing_milk.png",
        "active_ingredients": ["Ceramide Trio (NP, AP, EOP)", "Beta-Glucan", "Magnesium & Zinc Gluconate"],
        "locales": {
            "en": {
                "name": "Glazing Milk",
                "description": "A nutrient-rich, lightweight facial essence that boosts barrier function and provides milky hydration.",
                "chemistry_action": "Ceramides NP, AP, and EOP mimic the skin's natural lipid bilayer, reinforcing the intercellular matrix of the stratum corneum to seal in hydration. Beta-Glucan triggers macrophage activity to accelerate tissue repair and reduce erythema (redness)."
            },
            "it": {
                "name": "Glazing Milk",
                "description": "Un'essenza viso leggera e ricca di nutrienti che potenzia la funzione barriera e fornisce un'idratazione lattiginosa.",
                "chemistry_action": "Le Ceramidi NP, AP ed EOP mimano il doppio strato lipidico naturale della pelle, rinforzando la matrice intercellulare dello strato corneo per sigillare l'idratazione. Il Beta-Glucano innesca l'attività dei macrofagi per accelerare la riparazione dei tessuti e ridurre l'eritema (rossore)."
            },
            "fr": {
                "name": "Glazing Milk",
                "description": "Une essence visage légère et riche en nutriments qui renforce la barrière cutanée et offre une hydratation lactée.",
                "chemistry_action": "Les Céramides NP, AP et EOP imitent la bicouche lipidique naturelle de la peau, renforçant la matrice intercellulaire de la couche cornée pour sceller l'hydratation. Le Bêta-Glucane déclenche l'activité des macrophages pour accélérer la réparation tissulaire et réduire l'érythème (rougeur)."
            }
        }
    },
    "essence_mist": {
        "slug": "glazing-mist",
        "url": "https://www.rhodeskin.com/products/glazing-mist",
        "image": "glazing_mist.png",
        "active_ingredients": ["Ectoin", "Skin-Identical Lipids", "Hyaluronic Acid"],
        "locales": {
            "en": {
                "name": "Glazing Mist",
                "description": "A fine, hydrating mist that protects the skin from environmental stressors and locks in moisture.",
                "chemistry_action": "Ectoin is an extremolyte that binds water molecules to form a protective hydration shell around cellular membranes, stabilizing the lipid bilayer against pollution, UV damage, and extreme temperature. Skin-Identical Lipids restore surface flexibility."
            },
            "it": {
                "name": "Glazing Mist",
                "description": "Una bruma idratante e sottile che protegge la pelle dagli stress ambientali e trattiene l'umidità.",
                "chemistry_action": "L'Ectoina è un estremolita che lega le molecole d'acqua per formare un guscio protettivo di idratazione attorno alle membrane cellulari, stabilizzando il doppio strato lipidico contro l'inquinamento, i danni UV e le temperature estreme. I Lipidi Skin-Identical ripristinano la flessibilità superficiale."
            },
            "fr": {
                "name": "Glazing Mist",
                "description": "Une brume hydratante fine qui protège la peau des agressions environnementales et retient l'hydratation.",
                "chemistry_action": "L'Ectoïne est un extrêmolyte qui lie les molécules d'eau pour former une coque d'hydratation protectrice autour des membranes cellulaires, stabilisant la bicouche lipidique contre la pollution, les dommages UV et les températures extrêmes. Les Lipides Identiques à la peau restaurent la flexibilité."
            }
        }
    },
    "serum": {
        "slug": "peptide-glazing-fluid",
        "url": "https://www.rhodeskin.com/products/peptide-glazing-fluid",
        "image": "peptide_glazing_fluid.png",
        "active_ingredients": ["Niacinamide", "Peptide Blend (Tripeptide-1, Tetrapeptide-7)", "Marula Oil", "Hyaluronic Acid"],
        "locales": {
            "en": {
                "name": "Peptide Glazing Fluid",
                "description": "Hailey's signature dewy gel-serum that plumps, hydrates, and supports a healthy skin barrier.",
                "chemistry_action": "Niacinamide (Vitamin B3) inhibits transfer of melanosomes to keratinocytes (brightening skin) and regulates sebaceous gland activity. The Peptide Blend acts as cell-signaling messengers that stimulate fibroblasts to synthesize collagen and elastin."
            },
            "it": {
                "name": "Peptide Glazing Fluid",
                "description": "Il gel-siero luminoso iconico di Hailey che rimpolpa, idrata e supporta una barriera cutanea sana.",
                "chemistry_action": "La Niacinamide (Vitamina B3) inibisce il trasferimento dei melanosomi ai cheratinociti (illuminando la pelle) e regola l'attività delle ghiandole sebacee. Il mix di Peptidi agisce da messaggero cellulare stimolando i fibroblasti a sintetizzare collagene ed elastina."
            },
            "fr": {
                "name": "Peptide Glazing Fluid",
                "description": "Le sérum-gel lumineux emblématique de Hailey qui repulpe, hydrate et soutient une barrière cutanée saine.",
                "chemistry_action": "La Niacinamide (Vitamine B3) inhibe le transfert des mélanosomes vers les kératinocytes (illuminant la peau) et régule l'activité des glandes sébacées. Le mélange de Peptides agit comme des messagers cellulaires qui stimulent les fibroblastes pour synthétiser le collagène et l'élastine."
            }
        }
    },
    "cream_light": {
        "slug": "barrier-restore-cream",
        "url": "https://www.rhodeskin.com/products/barrier-restore-cream",
        "image": "barrier_restore_cream.png",
        "active_ingredients": ["Shea Butter", "Squalane", "Peptides", "Acai Fruit Extract"],
        "locales": {
            "en": {
                "name": "Barrier Restore Cream",
                "description": "A rich, lightweight daily moisturizer that hydrates, comforts, and restores the skin barrier.",
                "chemistry_action": "Squalane is a hydrogenated, stable form of squalene (a natural component of skin sebum) that provides emollient lubrication without comedogenicity. Shea Butter supplies essential fatty acids to reinforce the lipid barrier."
            },
            "it": {
                "name": "Barrier Restore Cream",
                "description": "Una crema idratante quotidiana ricca ma leggera che idrata, lenisce e ripristina la barriera cutanea.",
                "chemistry_action": "Lo Squalano è una forma idrogenata e stabile dello squalene (componente naturale del sebo) che fornisce lubrificazione emolliente senza essere comedogeno. Il Burro di Karitè fornisce acidi grassi essenziali per rinforzare la barriera lipidica."
            },
            "fr": {
                "name": "Barrier Restore Cream",
                "description": "Un hydratant quotidien riche mais léger qui hydrate, apaise et restaure la barrière cutanée.",
                "chemistry_action": "Le Squalane est une forme hydrogénée et stable de squalène (composant naturel du sébum) qui fournit une lubrification émolliente sans comédogénicité. Le Beurre de Karité apporte les acides gras essentiels pour renforcer la barrière lipidique."
            }
        }
    },
    "cream_rich": {
        "slug": "barrier-butter",
        "url": "https://www.rhodeskin.com/products/barrier-butter",
        "image": "barrier_butter.png",
        "active_ingredients": ["Murumuru Butter", "Ceramides", "Hyaluronic Acid", "Polyglutamic Acid"],
        "locales": {
            "en": {
                "name": "Barrier Butter",
                "description": "An intensive, decadent overnight balm designed to deliver deep, protective moisture.",
                "chemistry_action": "Murumuru Butter is rich in lauric, myristic, and oleic fatty acids, acting as an occlusive agent that creates a protective film to restrict trans-epidermal water loss (TEWL) during the overnight repair cycle."
            },
            "it": {
                "name": "Barrier Butter",
                "description": "Un balsamo notte intensivo e avvolgente studiato per fornire un'idratazione profonda e protettiva.",
                "chemistry_action": "Il Burro di Murumuru è ricco di acidi grassi laurico, miristico e oleico e agisce come agente occlusivo creando un film protettivo per limitare la perdita d'acqua trans-epidermica (TEWL) durante il ciclo di riparazione notturno."
            },
            "fr": {
                "name": "Barrier Butter",
                "description": "Un baume de nuit intensif et onctueux conçu pour offrir une hydratation profonde et protectrice.",
                "chemistry_action": "Le Beurre de Murumuru est riche en acides gras laurique, myristique et oléique, agissant comme un agent occlusif qui crée un film protecteur pour limiter la perte en eau trans-épidermique (TEWL) pendant le cycle de réparation nocturne."
            }
        }
    },
    "eye_prep": {
        "slug": "peptide-eye-prep",
        "url": "https://www.rhodeskin.com/products/peptide-eye-prep",
        "image": "peptide_eye_prep.png",
        "active_ingredients": ["Peptides", "Caffeine", "Centella Asiatica (Cica)", "Hyaluronic Acid"],
        "locales": {
            "en": {
                "name": "Peptide Eye Prep",
                "description": "A cooling, hydrating eye gel that depuffs, brightens, and smooths the under-eye area.",
                "chemistry_action": "Caffeine is a methylxanthine that stimulates microcirculation and constricts local blood vessels, effectively draining excess fluid and reducing under-eye bags and dark circles."
            },
            "it": {
                "name": "Peptide Eye Prep",
                "description": "Un gel contorno occhi rinfrescante e idratante che sgonfia, illumina e leviga la zona.",
                "chemistry_action": "La Caffeina è una metilxantina che stimola il microcircolo e costringe i vasi sanguigni locali, drenando efficacemente i liquidi in eccesso e riducendo borse e occhiaie."
            },
            "fr": {
                "name": "Peptide Eye Prep",
                "description": "Un gel contour des yeux rafraîchissant et hydratant qui dégonfle, illumine et lisse le dessous de l'œil.",
                "chemistry_action": "La Caféine est une méthylxanthine qui stimule la microcirculation et contracte les vaisseaux sanguins locaux, drainant efficacement l'excès de liquide et réduisant les poches et les cernes."
            }
        }
    },
    "lip_prep": {
        "slug": "peptide-lip-treatment",
        "url": "https://www.rhodeskin.com/products/peptide-lip-treatment",
        "image": "peptide_lip_treatment.png",
        "active_ingredients": ["Shea Butter", "Peptides", "Cupuacu Butter", "Babassu Oil"],
        "locales": {
            "en": {
                "name": "Peptide Lip Treatment",
                "description": "A restorative, fragrance-free treatment for pillowy-soft lips, day or night.",
                "chemistry_action": "Lips lack sebaceous glands and a stratum corneum. Cupuacu and Babassu butters provide phytosterols and lipid layers that mimic skin oils to restore elasticity. Peptides physically plump the lip structure."
            },
            "it": {
                "name": "Peptide Lip Treatment",
                "description": "Un trattamento riparatore, senza profumo, per labbra morbide come cuscini, giorno e notte.",
                "chemistry_action": "Le labbra non hanno ghiandole sebacee e strato corneo. I burri di Cupuacu e Babassu forniscono fitosteroli e strati lipidici che mimano gli oli della pelle per ripristinarne l'elasticità. I peptidi rimpolpano fisicamente la struttura."
            },
            "fr": {
                "name": "Peptide Lip Treatment",
                "description": "Un traitement réparateur sans parfum pour des lèvres douces comme des oreillers, de jour comme de nuit.",
                "chemistry_action": "Les lèvres n'ont pas de glandes sébacées ni de couche cornée. Les beurres de Cupuaçu et Babassu apportent des phytostérols et des couches lipidiques qui imitent les huiles de la peau pour restaurer l'élasticité. Les peptides repulpent physiquement."
            }
        }
    }
}

def analyze_skin_data(answers, scan_results, lang="en"):
    # 1. Parse questionnaire
    age = answers.get("age", "20s")
    derm = answers.get("dermatologist", "no")
    self_skin = answers.get("self_skin_type", "normal")
    routine = answers.get("skincare_routine", "yes")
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

    # 4. Routine Construction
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

    # 1. Cleanse
    add_product(
        {"en": "Step 1: Cleanse", "it": "Step 1: Detersione", "fr": "Étape 1 : Nettoyer"}[lang], 
        "cleanser", 
        "Bromelain provides gentle enzymatic exfoliation to smooth surface texture.",
        "La bromelina fornisce una delicata esfoliazione enzimatica per levigare la texture superficiale.",
        "La bromélaïne offre une exfoliation enzymatique douce pour lisser la texture de la surface."
    )

    # 2. Prep
    if dry_score > 0.6 or red_score > 0.6 or primary_goal == "barrier":
        add_product(
            {"en": "Step 2: Prep", "it": "Step 2: Preparazione", "fr": "Étape 2 : Préparer"}[lang], 
            "essence_milk",
            "Ceramides repair lipid gaps while Beta-Glucan soothes your specific sensitivity.",
            "Le ceramidi riparano i vuoti lipidici mentre il Beta-Glucano lenisce la tua sensibilità specifica.",
            "Les céramides réparent les lacunes lipidiques tandis que le bêta-glucane apaise votre sensibilité spécifique."
        )
    else:
        add_product(
            {"en": "Step 2: Prep", "it": "Step 2: Preparazione", "fr": "Étape 2 : Préparer"}[lang], 
            "essence_mist",
            "Ectoin forms a protective shield against environmental stressors without clogging pores.",
            "L'Ectoina forma uno scudo protettivo contro gli stress ambientali senza ostruire i pori.",
            "L'Ectoïne forme un bouclier protecteur contre les agresseurs environnementaux sans obstruer les pores."
        )

    # 3. Treat
    add_product(
        {"en": "Step 3: Treat", "it": "Step 3: Trattamento", "fr": "Étape 3 : Traiter"}[lang], 
        "serum",
        "Niacinamide regulates sebum and minimizes pores, while Peptides stimulate collagen production for your goals.",
        "La niacinamide regola il sebo e minimizza i pori, mentre i peptidi stimolano la produzione di collagene per i tuoi obiettivi.",
        "La niacinamide régule le sébum et minimise les pores, tandis que les peptides stimulent la production de collagène pour vos objectifs."
    )

    # 4. Moisturize
    # Heavy shift based on texture and primary goals
    if (dry_score > 0.65 and primary_goal != "acne_control" and texture != "lightweight") or texture == "rich":
        add_product(
            {"en": "Step 4: Moisturize", "it": "Step 4: Idratazione", "fr": "Étape 4 : Hydrater"}[lang], 
            "cream_rich",
            "Murumuru butter provides the intense occlusive barrier your skin needs to prevent severe overnight moisture loss.",
            "Il burro di Murumuru fornisce l'intensa barriera occlusiva di cui la tua pelle ha bisogno per prevenire la grave perdita di umidità notturna.",
            "Le beurre de Murumuru fournit la barrière occlusive intense dont votre peau a besoin pour prévenir la perte sévère d'hydratation nocturne."
        )
    else:
        add_product(
            {"en": "Step 4: Moisturize", "it": "Step 4: Idratazione", "fr": "Étape 4 : Hydrater"}[lang], 
            "cream_light",
            "Squalane mimics natural sebum, providing essential lightweight hydration without triggering breakouts or feeling heavy.",
            "Lo squalano imita il sebo naturale, fornendo idratazione essenziale leggera senza causare imperfezioni o sensazione di pesantezza.",
            "Le squalane imite le sébum naturel, procurant une hydratation essentielle légère sans déclencher d'éruptions cutanées ni sensation de lourdeur."
        )

    # 5. Target Eyes
    if age in ["30s", "40s", "50s+"] or "dark_circles" in sensitivities or "eye_puffiness" in sensitivities:
        add_product(
            {"en": "Step 5: Target", "it": "Step 5: Target Occhi", "fr": "Étape 5 : Cibler"}[lang], 
            "eye_prep",
            "Caffeine restricts micro-vessels to drain puffiness, addressing your specific eye-area concerns.",
            "La caffeina restringe i microvasi per drenare il gonfiore, affrontando i tuoi specifici problemi nella zona degli occhi.",
            "La caféine resserre les microvaisseaux pour drainer les poches, répondant à vos problèmes spécifiques du contour des yeux."
        )

    # 6. Lips
    add_product(
        {"en": "Step 6: Lips", "it": "Step 6: Labbra", "fr": "Étape 6 : Lèvres"}[lang], 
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
'''

with open("recommender.py", "w") as f:
    f.write(code)

print("recommender.py overwritten with new multi-language structure and algorithm.")
