import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'uniworld.settings')
django.setup()

from product.models import Category, Industry, Product, ProductImage, Contact

print("Clearing old records...")
ProductImage.objects.all().delete()
Product.objects.all().delete()
Category.objects.all().delete()
Industry.objects.all().delete()
Contact.objects.all().delete()

# 1. Create Categories
cat_footwear = Category.objects.create(
    name="Footwear",
    slug="footwear",
    meta_title="Footwear Adhesives & Primers for Shoe Making | Uniworld",
    meta_description="Shoe-making adhesives for EVA, PU, PVC and leather: graft CR, neoprene synthetic rubber and PU adhesives, plus primers and sole cleaner. Delivery across all 64 districts.",
    h1_title="Footwear Adhesives, Primers & Cleaners",
    content="<p>Uniworld manufactures complete sole-to-upper bonding systems engineered for Bangladesh's export and domestic footwear factories. From EVA and PU/PVC surface primers to heat-activated Polyurethane (PU) and Grafted Chloroprene (Graft CR) adhesives, every grade is tested for flex-crack resistance and tropical heat stability.</p>",
    buying_guide="<p><strong>How to choose:</strong> Use <strong>PU Adhesive</strong> (Regular or Premium) for PVC, PU, and synthetic leather uppers. For molded EVA or Phylon soles, treat with <strong>EVA Primer</strong> first and bond using <strong>Graft CR Adhesive</strong> or <strong>Neoprene L</strong>.</p>",
    faqs=[
        {"question": "Which adhesive works best for EVA shoe soles?", "answer": "Clean the sole with Synthetic Cleaner, apply one thin coat of Uniworld EVA Primer, let dry for 3–5 minutes, and bond with Graft CR Adhesive or Premium PU Adhesive."},
        {"question": "What is the difference between Neoprene L and Neoprene H?", "answer": "Neoprene L (Low Viscosity, 3,000–3,200 cPs) is formulated specifically for footwear and shoe assembly, while Neoprene H (High Viscosity, 3,600–3,800 cPs) is engineered for furniture, woodworking, and hardware lamination."}
    ]
)

cat_furniture = Category.objects.create(
    name="Furniture",
    slug="furniture",
    meta_title="Furniture & Foam Adhesives: SBS Spray & Neoprene H | Uniworld",
    meta_description="SBS sprayable and high-viscosity Neoprene H contact adhesives for furniture, foam and woodworking. Fast tack and a strong, flexible hold across Bangladesh.",
    h1_title="Furniture & Woodworking Adhesives",
    content="<p>Engineered for mattress manufacturers, sofa upholstery lines, and commercial woodworking workshops across Bangladesh. Uniworld's low-viscosity SBS sprayable grades atomize cleanly through standard spray guns without cobwebbing, while our high-viscosity Synthetic Rubber Neoprene H adhesive provides strong open tack for HPL laminates, plywood, and hardware.</p>",
    buying_guide="<p><strong>How to choose:</strong> Use <strong>SBS Sprayable Yellow SB601</strong> or <strong>SB602 White Spray</strong> for PU foam-to-foam and fabric upholstery bonding. Use <strong>Synthetic Rubber Neoprene Adhesive H</strong> for brush/spreader lamination of Formica, plywood, wood, and hardware.</p>",
    faqs=[
        {"question": "What is the difference between SB601 Yellow and SB602 White?", "answer": "SB601 is our versatile yellow spray grade in 3L and 15L packs, while SB602 is pigmented white (15L) for high visibility on light-colored foam and upholstery fabrics without bleed-through."},
        {"question": "Does SBS spray adhesive stay soft on foam joints?", "answer": "Yes, it cures to a flexible, non-hardening bond line that preserves the natural softness of PU foam mattresses and cushions."}
    ]
)

cat_hardware = Category.objects.create(
    name="Hardware",
    slug="hardware",
    meta_title="Silicone Sealants, PVC Cement, Glue & Pest Traps | Uniworld",
    meta_description="Acetic and neutral silicone sealants, no nail sealant, PVC solvent cement, super glue, spray paint, and rat, cockroach & insect traps across all 64 districts.",
    h1_title="Hardware Sealants, Glues, Paints & Pest Traps",
    content="<p>Complete trade, glazing, plumbing, construction, and retail hardware range manufactured in Bangladesh. Includes Acetic and Neutral Cure silicone sealants (cartridge &amp; sausage pack), heavy-duty No Nail sealant, upcoming PVC Solvent Cement, instant super glue, aerosol spray paint, and non-toxic Rat, Cockroach, and Insect glue traps.</p>",
    buying_guide="<p><strong>How to choose:</strong> Use <strong>Acetic Silicone</strong> for glass and bathroom tiles, and <strong>Neutral Silicone</strong> (400g tube or 720g sausage pack) for mirrors, coated aluminium, and stone. Use <strong>No Nail Sealant</strong> for mounting skirting and panels without drilling.</p>",
    faqs=[
        {"question": "Can I use Acetic Silicone Sealant on mirrors?", "answer": "No. Acetic silicone releases acetic acid during curing which can corrode mirror silvering. Always use Uniworld Neutral Cure Silicone Sealant for mirrors and metals."},
        {"question": "Are Uniworld Rat, Cockroach, and Insect Traps safe to use indoors?", "answer": "Yes, they use a non-toxic, poison-free polybutene adhesive formula suitable for homes, warehouses, commercial kitchens, and retail stores."}
    ]
)

# 2. Create Industries
ind_footwear = Industry.objects.create(name="Footwear & Leather Goods", slug="footwear-leather")
ind_furniture = Industry.objects.create(name="Woodworking & Furniture", slug="woodworking-furniture")
ind_hardware = Industry.objects.create(name="DIY, Trade & Hardware", slug="hardware-construction")
ind_auto = Industry.objects.create(name="Automotive & Foam", slug="automotive-foam")

# 3. Create All 19 Real Products with 100% Matched Images
products_data = [
    {
        "name": "SBS Sprayable Yellow SB601",
        "slug": "sbs-sprayable-adhesive",
        "meta_title": "SBS Sprayable Adhesive Yellow SB601 | Uniworld",
        "meta_description": "SBS spray adhesive SB601 with fast tack and world-class flexible bond strength for furniture, foam and industrial work. Available in 3L and 15L packs.",
        "h1_title": "SBS Sprayable Adhesive (Yellow SB601)",
        "category": cat_furniture,
        "industry": ind_furniture,
        "is_featured": True,
        "img": "product/images/product/1.webp",
        "gallery": [],
        "sizes": "3 L Tin\n15 L Pail",
        "description": "Uniworld SBS Sprayable Yellow SB601 is a fast-tack styrene-butadiene-styrene (SBS) solvent-based spray adhesive engineered for PU foam lamination, sofa upholstery, mattress assembly, and general woodworking.",
        "applications": "PU foam to foam, foam to wood/plywood, fabric and non-woven upholstery, acoustic panels, and automotive headliners.",
        "features": "Fast initial grab within 60–90 seconds\nHigh-strength, world-class flexible bond for foam & upholstery\nSmooth, clog-free spray atomization with low overspray\nCompatible with manual and semi-automatic spray guns",
        "how_to_apply": "Ensure foam and substrate surfaces are clean, dry, and dust-free.\nAdjust spray gun nozzle pressure to 3–4 bar and apply an even coat to both bonding surfaces.\nAllow 2–5 minutes open flash-off time until tacky to the touch.\nAlign and press surfaces firmly together with uniform hand or roller pressure.",
        "tech_specs": {
            "Grade Code": "SB601 (Yellow)",
            "Chemistry Base": "Styrene-Butadiene-Styrene (SBS)",
            "Viscosity (25°C)": "80 – 120 cPs",
            "Bonding Performance": "High strength, world-class flexible quality",
            "Open Tack Time": "2 – 5 minutes",
            "Full Cure Time": "12 – 24 hours",
            "Pack Sizes": "3 L, 15 L",
            "Shelf Life": "12 Months (sealed below 30°C)"
        },
        "faqs": [
            {"question": "What is the difference between SB601 Yellow and SB602 White?", "answer": "SB601 is our standard yellow/amber spray adhesive available in 3L and 15L packs, whereas SB602 is white-pigmented (15L) for high visibility on light-colored foam and white upholstery fabrics."},
            {"question": "What spray nozzle size works best?", "answer": "A 1.5 mm to 2.0 mm gravity or pressure-feed spray nozzle at 3–4 bar air pressure delivers optimal atomization."}
        ]
    },
    {
        "name": "SBS Sprayable White SB602",
        "slug": "sbs-sprayable-adhesive-white-sb602",
        "meta_title": "SB602 White SBS Spray Adhesive (15L) | Uniworld",
        "meta_description": "SB602 is Uniworld's white SBS sprayable adhesive for fast, high-strength world-class bonding across foam and upholstery materials. Available in 15L.",
        "h1_title": "SBS Sprayable White SB602",
        "category": cat_furniture,
        "industry": ind_furniture,
        "is_featured": True,
        "img": "product/images/product/4.webp",
        "gallery": [],
        "sizes": "15 L Pail",
        "description": "SB602 is Uniworld's white-pigmented styrene-butadiene-styrene (SBS) sprayable adhesive formulated for high-visibility coverage on light-colored PU foam, mattress ticking, and upholstery fabrics.",
        "applications": "Mattress manufacturing, light-colored sofa upholstery, EPE/PU foam lamination, fabric-to-wood panels, and packaging foam.",
        "features": "White pigment makes spray pattern clearly visible to prevent missed spots\nZero yellow staining or bleed-through on white fabrics\nHigh-strength, world-class immediate tack for rapid assembly lines\nSoft, flexible bond line",
        "how_to_apply": "Stir well before transferring into the spray tank.\nSpray evenly across both foam and fabric/wood substrates from 20–25 cm distance.\nWait 2–6 minutes for solvent evaporation.\nPress substrates firmly together; full bond develops over 24 hours.",
        "tech_specs": {
            "Grade Code": "SB602 (White)",
            "Chemistry Base": "Pigmented Styrene-Butadiene-Styrene (SBS)",
            "Viscosity (25°C)": "90 – 140 cPs",
            "Bonding Performance": "High strength, world-class flexible quality",
            "Open Tack Time": "2 – 6 minutes",
            "Full Cure Time": "12 – 24 hours",
            "Pack Sizes": "15 L",
            "Shelf Life": "12 Months"
        },
        "faqs": [
            {"question": "Why choose SB602 White over SB601 Yellow spray adhesive?", "answer": "SB602 provides visual spray control on white foam and pale upholstery textiles while preventing dark shadow lines under thin fabrics."}
        ]
    },
    {
        "name": "PU Adhesive (Regular)",
        "slug": "polyurethane-adhesive",
        "meta_title": "PU Adhesive Regular (White & Brown Striped Pack) | Uniworld",
        "meta_description": "Regular Polyurethane (PU) adhesive in white & brown striped packaging. ±2,220 cPs viscosity with reliable heat-activated bond strength. Available in 3L and 15L.",
        "h1_title": "Polyurethane (PU) Adhesive — Regular",
        "category": cat_footwear,
        "industry": ind_footwear,
        "is_featured": True,
        "img": "product/images/product/3.webp",
        "gallery": [],
        "sizes": "3 L Tin\n15 L Pail",
        "description": "Uniworld Regular Polyurethane (PU) Adhesive (White & Brown striped packaging) is a heat-activated solvent-based polyurethane formulation sharing the same ±2,220 cPs viscosity profile as our Premium grade, tailored for standard daily footwear and synthetic leather bonding.",
        "applications": "Domestic shoe sole-to-upper bonding (PVC, PU, TR, leather, Rexine), bag and belt manufacturing, and PVC lamination.",
        "features": "Same smooth ±2,220 cPs viscosity for easy brush or machine application\nCrystal-clear bond line that never yellows light uppers\n10–15% lower bonding numbers than Premium PU for cost-effective daily production\nReactivates cleanly at 60°C–70°C",
        "how_to_apply": "Clean PU/PVC soles with Uniworld Synthetic Cleaner and apply PU/PVC Primer.\nApply one uniform brush coat of PU Adhesive to both sole and upper.\nDry for 10–15 minutes until completely tack-free.\nHeat-activate at 60°C–70°C for 10–15 seconds and press firmly.",
        "tech_specs": {
            "Packaging": "White & Brown Striped Pack",
            "Chemistry Base": "Polyurethane (PU)",
            "Current Viscosity": "±2,220 cPs",
            "Cold Weather Viscosity": "2,000 cPs",
            "Bonding Strength (1 hr)": "7.5 – 8.5 kgf (10–15% below Premium)",
            "Bonding Strength (12–14 hrs)": "17 – 19 kgf (10–15% below Premium)",
            "Heat Activation Temp": "60°C – 70°C",
            "Pack Sizes": "3 L, 15 L",
            "Shelf Life": "12 Months"
        },
        "faqs": [
            {"question": "How does Regular PU compare to PU Adhesive Premium (Purple Pack)?", "answer": "Both share the same ±2,220 cPs viscosity (2,000 cPs cold weather adjustment), while Regular PU delivers 10–15% lower bonding numbers suited for standard domestic footwear."}
        ]
    },
    {
        "name": "PU Adhesive Premium (Purple Pack)",
        "slug": "polyurethane-adhesive-premium",
        "meta_title": "PU Adhesive Premium (Purple Pack) | Uniworld & Unisoft OEM",
        "meta_description": "Uniworld PU Adhesive Premium (Purple Pack): ±2,220 cPs viscosity, 9–10 kgf after 1 hour and 20–22 kgf after 12–14 hours. Available in 3L and 15L.",
        "h1_title": "PU Adhesive Premium (Purple Pack)",
        "category": cat_footwear,
        "industry": ind_footwear,
        "is_featured": True,
        "img": "product/images/product/6.webp",
        "gallery": [
            "product/images/product/PU-Render.webp",
            "product/images/product/PU-RENDER-2.webp"
        ],
        "sizes": "3 L Tin\n15 L Pail",
        "description": "Uniworld PU Adhesive Premium (Purple Pack) is our flagship high-performance polyurethane formulation delivering 9–10 kgf bonding strength within 1 hour and 20–22 kgf after 12–14 hours. Available in Uniworld branded packs as well as Unisoft OEM supply.",
        "applications": "Export leather and synthetic footwear, sports shoes, Phylon/EVA/PU outsoles, and high-humidity vinyl bonding.",
        "features": "9–10 kgf bonding strength after 1 hour; 20–22 kgf after 12–14 hours\nCalibrated ±2,220 cPs viscosity (2,000 cPs colder weather adjustment)\nAvailable in Uniworld retail/factory packs and Unisoft OEM\nNon-yellowing transparent bond line with superior heat resistance",
        "how_to_apply": "Degrease soles with Synthetic Cleaner and prime with EVA Primer or PU/PVC Primer.\nBrush an even layer onto both surfaces and allow 12–18 minutes drying.\nReactivate in a heat tunnel at 65°C–75°C and press immediately under 3–4 bar pressure.",
        "tech_specs": {
            "Packaging & Supply": "Purple Pack (Uniworld Branded & Unisoft OEM)",
            "Chemistry Base": "High-Performance Polyurethane (PU)",
            "Current Viscosity": "±2,220 cPs",
            "Colder Weather Viscosity": "2,000 cPs",
            "Bonding Strength (After 1 Hour)": "9 – 10 kgf",
            "Bonding Strength (After 12–14 Hours)": "20 – 22 kgf",
            "Heat Activation Temp": "65°C – 75°C",
            "Pack Sizes": "3 L, 15 L",
            "Shelf Life": "12 Months"
        },
        "faqs": [
            {"question": "What are the verified bonding strength numbers for PU Adhesive Premium?", "answer": "PU Adhesive Premium achieves 9–10 kgf bonding strength after 1 hour and reaches 20–22 kgf after 12–14 hours, with a current viscosity of ±2,220 cPs (2,000 cPs for colder weather)."}
        ]
    },
    {
        "name": "Graft CR Adhesive (Grafted Chloroprene)",
        "slug": "graft-adhesive",
        "meta_title": "Graft CR (Chloroprene) Adhesive 3700± cPs | Uniworld",
        "meta_description": "Grafted chloroprene (CR) adhesive at 3,700± cPs viscosity and 23% solids for high-strength world-class bonding on EVA, TPR, rubber and leather. 3L and 15L.",
        "h1_title": "Graft CR Adhesive (Grafted Chloroprene)",
        "category": cat_footwear,
        "industry": ind_footwear,
        "is_featured": True,
        "img": "product/images/product/7.webp",
        "gallery": [
            "product/images/product/Graft-3-Liter-og.webp"
        ],
        "sizes": "3 L Tin\n15 L Pail",
        "description": "Uniworld Graft CR Adhesive is a methyl-methacrylate grafted polychloroprene adhesive formulated at 3,700± cPs viscosity and 23% solids to deliver high-strength, world-class bonding on EVA, TPR, vulcanized rubber, and leather.",
        "applications": "EVA and Phylon midsoles, TPR outsoles, natural and synthetic rubber, canvas, leather uppers, and PVC trim.",
        "features": "Calibrated 3,700± cPs viscosity with 23% solid content\nHigh-strength, world-class quality bond on low-surface-energy EVA & TPR\nExcellent resistance to flexing, vibration, and temperature swings\nWorks via cold contact or mild heat activation",
        "how_to_apply": "Prime EVA soles with Uniworld EVA Primer and allow 3–5 minutes to dry.\nApply a uniform coat of Graft CR Adhesive to both surfaces.\nAllow 10–20 minutes open drying time, warm briefly at 55°C–60°C if needed, and press firmly.",
        "tech_specs": {
            "Chemistry Base": "Grafted Polychloroprene (Graft CR)",
            "Viscosity (25°C)": "3,700± cPs",
            "Solid Content": "23% solids",
            "Bonding Performance": "High strength, world-class quality",
            "Open Tack Time": "10 – 20 minutes",
            "Pack Sizes": "3 L, 15 L",
            "Shelf Life": "12 Months"
        },
        "faqs": [
            {"question": "Do I still need EVA Primer when using Graft CR Adhesive?", "answer": "For molded EVA and Phylon soles, applying Uniworld EVA Primer first ensures maximum cross-linked adhesion and eliminates edge lifting."}
        ]
    },
    {
        "name": "Synthetic Rubber Neoprene Adhesive L",
        "slug": "synthetic-rubber-adhesive",
        "meta_title": "Synthetic Rubber Neoprene Adhesive L (Footwear Grade) | Uniworld",
        "meta_description": "Low-viscosity (3,000–3,200 cPs) Neoprene L contact adhesive targeted for shoes and footwear manufacturing. Available in 100ml, 200ml, 3L, and 15L.",
        "h1_title": "Synthetic Rubber Neoprene Adhesive L (Footwear Grade)",
        "category": cat_footwear,
        "industry": ind_footwear,
        "is_featured": True,
        "img": "product/images/product/2.webp",
        "gallery": [],
        "sizes": "100 ml Tin\n200 ml Tin\n3 L Tin\n15 L Pail",
        "description": "Uniworld Synthetic Rubber Neoprene Adhesive L (Low Viscosity, 3,000–3,200 cPs) is specifically formulated for shoes, footwear upper lasting, insole bonding, and leather goods—delivering high-strength, world-class flexible adhesion.",
        "applications": "Shoe upper lasting, insole and sock-liner bonding, leather footwear, belts, bags, and flexible rubber components.",
        "features": "Low viscosity (3,000–3,200 cPs) tailored for smooth footwear brushing\nHigh-strength, world-class flexible bond that resists shoe flexing\nAvailable in retail & factory packs: 100ml, 200ml, 3L, and 15L\nFast drying with dependable open tack window",
        "how_to_apply": "Clean leather, rubber, or synthetic surfaces of dust and oil.\nApply a thin, even coat of Neoprene L to both substrates using a brush.\nWait 10–20 minutes until solvents evaporate and the film feels dry-tacky.\nPress or hammer firmly together for an immediate, durable bond.",
        "tech_specs": {
            "Grade Variant": "Low Viscosity (L) — Targeted for Shoes / Footwear",
            "Chemistry Base": "Polychloroprene (Neoprene Synthetic Rubber)",
            "Viscosity (25°C)": "3,000 – 3,200 cPs",
            "Bonding Performance": "High strength, world-class quality",
            "Open Tack Time": "10 – 20 minutes",
            "Pack Sizes": "100 ml, 200 ml, 3 L, 15 L",
            "Shelf Life": "12 Months"
        },
        "faqs": [
            {"question": "When should I choose Neoprene L vs. Neoprene H?", "answer": "Choose Neoprene L (3,000–3,200 cPs) for shoes, leather goods, and footwear assembly. Choose Neoprene H (3,600–3,800 cPs) for furniture, HPL laminates, wood, and hardware."}
        ]
    },
    {
        "name": "Synthetic Rubber Neoprene Adhesive H",
        "slug": "synthetic-rubber-neoprene-adhesive-h",
        "meta_title": "Synthetic Rubber Neoprene Adhesive H (Furniture & Hardware) | Uniworld",
        "meta_description": "High-viscosity (3,600–3,800 cPs) Neoprene H contact adhesive targeted for furniture, HPL laminates, wood and hardware. Uniworld & Unisoft OEM.",
        "h1_title": "Synthetic Rubber Neoprene Adhesive H (Furniture & Hardware)",
        "category": cat_furniture,
        "industry": ind_furniture,
        "is_featured": True,
        "img": "product/images/product/Uniworld-Neoprene-red-H.webp",
        "gallery": [],
        "sizes": "100 ml Tin\n200 ml Tin\n3 L Tin\n15 L Pail",
        "description": "Uniworld Synthetic Rubber Neoprene Adhesive H (High Viscosity, 3,600–3,800 cPs) is engineered for furniture, HPL/Formica lamination, woodworking, and hardware applications. Supplied in Uniworld branded packs as well as Unisoft OEM.",
        "applications": "HPL/Formica lamination on plywood and MDF, wooden furniture assembly, metal sheets, rubber matting, and hardware fixing.",
        "features": "High viscosity (3,600–3,800 cPs) prevents soaking into porous wood & MDF\nHigh-strength, world-class contact bond for furniture & hardware\nAvailable in Uniworld branded packs and Unisoft OEM supply\nMultiple pack sizes: 100ml, 200ml, 3L, and 15L",
        "how_to_apply": "Ensure plywood, laminate, or hardware surfaces are clean, dry, and dust-free.\nSpread an even coat of Neoprene H on both surfaces with a brush or notched spreader.\nAllow 15–25 minutes open tack time until dry to the touch.\nAlign carefully and press with a J-roller for maximum contact.",
        "tech_specs": {
            "Grade Variant": "High Viscosity (H) — Targeted for Furniture / Hardware",
            "Supply": "Uniworld Branded & Unisoft OEM",
            "Chemistry Base": "Polychloroprene (Neoprene Synthetic Rubber)",
            "Viscosity (25°C)": "3,600 – 3,800 cPs",
            "Bonding Performance": "High strength, world-class quality",
            "Pack Sizes": "100 ml, 200 ml, 3 L, 15 L",
            "Shelf Life": "12 Months"
        },
        "faqs": [
            {"question": "Why is Neoprene H better suited for furniture and Formica than Neoprene L?", "answer": "Neoprene H has a higher viscosity (3,600–3,800 cPs) that sits cleanly on porous plywood and MDF without over-absorbing, ensuring a bubble-free, world-class bond."}
        ]
    },
    {
        "name": "PU/PVC Primer",
        "slug": "pupvc-primer",
        "meta_title": "PU/PVC Primer (1L & 3L) for Synthetic Leather & Soles | Uniworld",
        "meta_description": "Surface primer that strengthens adhesive bonds on PU, PVC, Rexine and synthetic leather, reducing delamination. Available in 1L and 3L packs.",
        "h1_title": "PU/PVC Primer for Synthetic Leather & Soles",
        "category": cat_footwear,
        "industry": ind_footwear,
        "is_featured": False,
        "img": "product/images/product/5.webp",
        "gallery": [
            "product/images/product/Primer-Tin-Render.webp"
        ],
        "sizes": "1 L Bottle\n3 L Tin",
        "description": "Uniworld PU/PVC Primer is a specialized surface-activation primer formulated to prepare smooth polyurethane, PVC, and Rexine surfaces for maximum adhesion with Uniworld PU adhesives.",
        "applications": "Molded PVC outsoles, PU soles, synthetic leather uppers, Rexine, and coated footwear components.",
        "features": "Etches and chemically activates smooth synthetic surfaces\nPrevents plasticizer migration and sole delamination\nFast 3–5 minute flash-off drying time\nCrystal-clear non-staining formula",
        "how_to_apply": "Wipe the PU/PVC sole first with Uniworld Synthetic Cleaner.\nApply a thin, uniform coat of PU/PVC Primer using a clean brush.\nAllow 3–5 minutes to dry completely before applying Polyurethane (PU) Adhesive.",
        "tech_specs": {
            "Chemistry Base": "Solvent-Based Adhesion Promoter",
            "Colour": "Crystal Clear",
            "Drying Time": "3 – 5 minutes",
            "Compatible Adhesives": "PU Adhesive Regular, PU Adhesive Premium",
            "Pack Sizes": "1 L, 3 L",
            "Shelf Life": "12 Months"
        },
        "faqs": [
            {"question": "Which adhesive should I apply after PU/PVC Primer?", "answer": "Apply Uniworld PU Adhesive Regular or PU Adhesive Premium once the primer has dried for 3–5 minutes."}
        ]
    },
    {
        "name": "EVA Primer",
        "slug": "eva-primer",
        "meta_title": "EVA Primer (1L & 3L) for Footwear & Foam Bonding | Uniworld",
        "meta_description": "Adhesion promoter that activates EVA surfaces for stronger bonds with Graft CR and PU adhesives in footwear and foam applications. 1L and 3L packs.",
        "h1_title": "EVA Primer for Footwear & Foam",
        "category": cat_footwear,
        "industry": ind_footwear,
        "is_featured": False,
        "img": "product/images/product/EVA-Primer.webp",
        "gallery": [],
        "sizes": "1 L Bottle\n3 L Tin",
        "description": "Uniworld EVA Primer is a fast-acting surface primer that modifies non-porous EVA and Phylon foam surfaces so Graft CR and PU adhesives achieve deep, world-class bonding.",
        "applications": "Injection-molded EVA soles, Phylon midsoles, EVA sandals/slippers, and closed-cell EVA foam sheets.",
        "features": "Transforms low-surface-energy EVA for high-strength bonding\nEliminates heavy buffing steps on many EVA grades\nCompatible with both Graft CR and PU adhesive systems\nDries in 3–5 minutes",
        "how_to_apply": "Clean EVA soles with Synthetic Cleaner to remove mould-release wax.\nBrush a single thin coat of EVA Primer across the bonding area.\nAllow 3–5 minutes drying time, then apply Graft CR or PU Adhesive Premium.",
        "tech_specs": {
            "Chemistry Base": "Polymeric Adhesion Promoter",
            "Colour": "Clear",
            "Drying Time": "3 – 5 minutes",
            "Compatible Adhesives": "Graft CR Adhesive, PU Adhesive Premium",
            "Pack Sizes": "1 L, 3 L",
            "Shelf Life": "9 Months (store in cool dark place)"
        },
        "faqs": [
            {"question": "Can EVA Primer be used with Graft CR Adhesive?", "answer": "Yes, Uniworld EVA Primer is formulated to work seamlessly with both Graft CR Adhesive and PU Adhesive Premium."}
        ]
    },
    {
        "name": "Synthetic Cleaner",
        "slug": "synthetic-cleaner",
        "meta_title": "Synthetic Cleaner (3L) for PU & PVC Soles | Uniworld",
        "meta_description": "Fast-evaporating solvent cleaner that lifts dust, grease and mould-release residue from PU and PVC soles and uppers before bonding. Available in 3L.",
        "h1_title": "Synthetic Cleaner for PU & PVC Soles",
        "category": cat_footwear,
        "industry": ind_footwear,
        "is_featured": False,
        "img": "product/images/product/Synthetic-Cleaner-Tin.webp",
        "gallery": [],
        "sizes": "3 L Tin",
        "description": "Uniworld Synthetic Cleaner is a fast-evaporating industrial solvent cleaner designed to remove silicone mould-release agents, oil, wax, and dust from PU, PVC, and rubber shoe soles prior to priming.",
        "applications": "Pre-bond cleaning of PU soles, PVC soles, TPR, synthetic leather uppers, and rubber components.",
        "features": "Dissolves silicone mould-release residue completely\nEvaporates in 1–2 minutes leaving zero oily film\nPrevents premature bond failure caused by surface contamination\nSafe on most footwear synthetics",
        "how_to_apply": "Moisten a clean lint-free cotton cloth with Synthetic Cleaner.\nWipe the sole or upper bonding surface thoroughly in one direction.\nAllow 1–2 minutes flash-off evaporation before applying EVA Primer or PU/PVC Primer.",
        "tech_specs": {
            "Chemistry Base": "Precision Solvent Blend",
            "Colour": "Water-Clear",
            "Flash-Off Time": "1 – 2 minutes",
            "Residue": "Zero (100% volatile)",
            "Pack Sizes": "3 L",
            "Shelf Life": "18 Months"
        },
        "faqs": [
            {"question": "Why is cleaning soles before priming important?", "answer": "Injection-molded PU and PVC soles carry invisible silicone release agents that block primer and adhesive penetration unless wiped with Synthetic Cleaner first."}
        ]
    },
    {
        "name": "Acetic Silicone Sealant",
        "slug": "silicone-sealant",
        "meta_title": "Acetic Silicone Sealant 300ml | Uniworld",
        "meta_description": "Fast-curing acetic silicone sealant for glass, aluminium, tiles and bathrooms. Weatherproof and UV-resistant in 300ml cartridges.",
        "h1_title": "Acetic Silicone Sealant (300 ml)",
        "category": cat_hardware,
        "industry": ind_hardware,
        "is_featured": True,
        "img": "product/images/product/acetic-silicone-img.webp",
        "gallery": [],
        "sizes": "300 ml Cartridge",
        "description": "Uniworld Acetic Silicone Sealant is a fast-curing, one-component acetoxy silicone sealant engineered for glass window glazing, ceramic bathroom tiles, shower enclosures, and non-porous aluminium joints.",
        "applications": "Glass-to-glass and glass-to-aluminium glazing, sanitary ware, bathtubs, kitchen sinks, ceramic tiles, and aquariums.",
        "features": "Fast 10-minute tack-free skin formation\n100% weatherproof and UV-resistant for indoor/outdoor joints\nWhite grade contains anti-fungal mould-resistant additives\nPermanently elastic joint movement capability",
        "how_to_apply": "Clean and dry joint edges; mask adjacent surfaces with painter's tape.\nCut cartridge nozzle at a 45° angle to match joint width (3–12 mm).\nExtrude smoothly with a caulking gun and tool within 5 minutes before skinning.\nRemove masking tape immediately; full cure in 24 hours.",
        "tech_specs": {
            "Chemistry Base": "Acetoxy Cure Silicone",
            "Available Colours": "Clear, White, Black",
            "Tack-Free Time": "8 – 12 minutes",
            "Full Cure Rate": "2–3 mm per 24 hours",
            "Service Temperature": "-40°C to +150°C",
            "Pack Size": "300 ml",
            "Shelf Life": "12 Months"
        },
        "faqs": [
            {"question": "Where should I use Acetic vs. Neutral Silicone Sealant?", "answer": "Use Acetic Silicone for glass, glazed tiles, and bathrooms. For mirrors, galvanized steel, coated aluminium, concrete, and marble, use Uniworld Neutral Cure Silicone Sealant."}
        ]
    },
    {
        "name": "Neutral Cure Silicone Sealant",
        "slug": "silicone-sealant-neutral",
        "meta_title": "Neutral Silicone Sealant (400g Tube & 720g Sausage Pack) | Uniworld",
        "meta_description": "One-component neutral cure silicone sealant for mirrors, uPVC, aluminium and facade joints. Available in 400g tube and 720g sausage tube pack.",
        "h1_title": "Neutral Cure Silicone Sealant",
        "category": cat_hardware,
        "industry": ind_hardware,
        "is_featured": False,
        "img": "product/images/product/Neutral-Silicone.webp",
        "gallery": [],
        "sizes": "400 g Tube\n720 g Sausage Tube Pack",
        "description": "Uniworld Neutral Cure Silicone Sealant is a non-corrosive, low-odor oxime silicone sealant safe for mirrors, coated metals, uPVC window frames, ACP cladding, concrete, and natural stone.",
        "applications": "Mirror installation, uPVC and powder-coated aluminium doors/windows, ACP cladding joints, marble/granite, and galvanized steel.",
        "features": "Non-corrosive neutral cure—will not damage mirror silvering or metals\nAvailable in 400g tube and 720g sausage tube pack for commercial glazing\nStrong primerless adhesion to masonry, uPVC, glass, and metal\nUV, ozone, and rain resistant",
        "how_to_apply": "Ensure substrates are clean, dry, and free of loose dust.\nApply continuously into the joint using a cartridge or barrel sausage gun.\nTool smooth within 10 minutes; cures fully in 24–48 hours.",
        "tech_specs": {
            "Chemistry Base": "Neutral Oxime Silicone",
            "Available Colours": "Clear, White, Grey, Black",
            "Tack-Free Time": "12 – 18 minutes",
            "Full Cure Rate": "2 mm per 24 hours",
            "Service Temperature": "-40°C to +150°C",
            "Pack Sizes": "400 gram tube / 720 gram sausage tube pack",
            "Shelf Life": "12 Months"
        },
        "faqs": [
            {"question": "What pack sizes are available for Neutral Silicone Sealant?", "answer": "Neutral Cure Silicone Sealant is available in a 400 gram tube and a 720 gram sausage tube pack for high-volume construction and glazing."}
        ]
    },
    {
        "name": "No Nail Sealant",
        "slug": "nail-free-sealant",
        "meta_title": "No Nail Sealant (300ml) Construction Adhesive | Uniworld",
        "meta_description": "High-strength construction adhesive that replaces nails, screws and drilling in most fixing applications. Available in 300ml cartridge.",
        "h1_title": "No Nail Sealant (300 ml)",
        "category": cat_hardware,
        "industry": ind_hardware,
        "is_featured": False,
        "img": "product/images/product/Nail-free-glue.webp",
        "gallery": [],
        "sizes": "300 ml Cartridge",
        "description": "Uniworld No Nail Sealant is a heavy-duty synthetic polymer construction adhesive designed to replace nails, screws, and wall plugs when mounting panels, mouldings, skirting, and fixtures.",
        "applications": "Wooden skirting boards, PVC wall panels, gypsum cornices, WPC louvers, window sills, metal signs, and ceramic tiles.",
        "features": "High-strength world-class initial grab holds vertical panels without slipping\nEliminates drilling noise, dust, and cracked walls\nBridges minor gaps on uneven plaster or brick surfaces\nPaintable once cured",
        "how_to_apply": "Apply zig-zag beads (4–6 mm wide) onto the back of the panel or trim.\nPress firmly onto the wall, pull away for 30 seconds to flash off solvent, then press back firmly.\nSupport heavy vertical items for 12–24 hours until full structural strength is reached.",
        "tech_specs": {
            "Chemistry Base": "High-Grab Synthetic Polymer",
            "Colour": "Beige / Off-White",
            "Bonding Performance": "High strength, world-class quality",
            "Full Cure Time": "24 – 48 hours",
            "Pack Size": "300 ml",
            "Shelf Life": "12 Months"
        },
        "faqs": [
            {"question": "Does No Nail Sealant work on painted walls and concrete?", "answer": "Yes, provided the paint layer is sound and free from loose chalking or dust."}
        ]
    },
    {
        "name": "PVC Solvent Cement (PVC Power)",
        "slug": "pvc-solvent-cement",
        "meta_title": "PVC Solvent Cement (PVC Power 200ml & 500ml) — Upcoming | Uniworld",
        "meta_description": "Upcoming Product: Uniworld PVC Power Solvent Cement in 200ml and 500ml tins for high-strength pressure-tight uPVC and PVC pipe jointing.",
        "h1_title": "PVC Solvent Cement (PVC Power) — Upcoming Product",
        "category": cat_hardware,
        "industry": ind_hardware,
        "is_featured": True,
        "img": "product/images/product/PVC-Power-500ml-render.webp",
        "gallery": [],
        "sizes": "200 ml Tin (Upcoming)\n500 ml Tin (Upcoming)",
        "description": "UPCOMING PRODUCT — Uniworld PVC Power Solvent Cement is a heavy-duty fast-setting PVC welding cement engineered for pressure-tight, leak-proof bonding of uPVC and PVC water supply, drainage, and electrical conduit pipes.",
        "applications": "uPVC water supply pipes, sanitary and drainage fittings, agricultural irrigation piping, and electrical PVC conduits.",
        "features": "Upcoming Product — Launching in 200ml and 500ml brush-top tins\nFuses PVC pipe and fitting walls into a single leak-proof joint\nHigh-strength, world-class quality for high-pressure plumbing lines\nFast handling strength in tropical temperatures",
        "how_to_apply": "Cut pipe ends square, deburr edges, and wipe clean and dry.\nApply an even coat of PVC Power Solvent Cement inside the fitting socket and onto the pipe end.\nImmediately push pipe into fitting with a quarter-turn twist and hold for 15–30 seconds.",
        "tech_specs": {
            "Availability Status": "Upcoming Product",
            "Product Line": "PVC Power Solvent Cement",
            "Chemistry Base": "Solvent-Based PVC Resin",
            "Bonding Performance": "High strength, world-class quality",
            "Pack Sizes": "200 ml, 500 ml",
            "Shelf Life": "18 Months"
        },
        "faqs": [
            {"question": "When will Uniworld PVC Solvent Cement be available and in what sizes?", "answer": "PVC Solvent Cement (PVC Power) is an upcoming Uniworld product launching in 200 ml and 500 ml packs. Contact our sales desk to register for early samples and distributor booking."}
        ]
    },
    {
        "name": "Cyanoacrylate Super Glue",
        "slug": "cyanoacrylate-super-glue",
        "meta_title": "Cyanoacrylate Super Glue, Instant Bond | Uniworld",
        "meta_description": "Uniworld super glue cures in seconds for a high-strength, world-class instant bond on plastics, rubber, metal and ceramics.",
        "h1_title": "Cyanoacrylate Super Glue",
        "category": cat_hardware,
        "industry": ind_hardware,
        "is_featured": False,
        "img": "product/images/product/cyanoacrylate-super-glue-img.webp",
        "gallery": [],
        "sizes": "3 g Tube\n20 g Bottle\n50 g Bottle",
        "description": "Uniworld Cyanoacrylate Super Glue is a fast-acting ethyl cyanoacrylate instant adhesive that bonds non-porous surfaces within 5 to 15 seconds with world-class holding power.",
        "applications": "Hard plastics (ABS, PVC, acrylic), rubber O-rings, metal hardware, ceramic repairs, wood crafts, and leather accessories.",
        "features": "Cures in 5–15 seconds at room temperature\nPrecision anti-clog applicator nozzle for pinpoint drops\nCrystal-clear invisible joint\nHigh-strength, world-class instant bonding quality",
        "how_to_apply": "Ensure mating parts fit tightly and are clean and dry.\nApply a single small drop to one surface only.\nPress parts together firmly for 10–15 seconds. Avoid skin contact.",
        "tech_specs": {
            "Chemistry Base": "Ethyl Cyanoacrylate",
            "Colour": "Water-Clear",
            "Fixture Time": "5 – 15 seconds",
            "Bonding Performance": "High strength, world-class quality",
            "Pack Sizes": "3 g, 20 g, 50 g",
            "Shelf Life": "12 Months (store cool & dry)"
        },
        "faqs": [
            {"question": "Which plastics will Cyanoacrylate Super Glue not bond?", "answer": "Standard cyanoacrylate does not bond oily low-energy plastics such as polyethylene (PE), polypropylene (PP), or PTFE without a polyolefin primer."}
        ]
    },
    {
        "name": "Aerosol Spray Paint",
        "slug": "aerosol-spray-paint",
        "meta_title": "Aerosol Spray Paint 400 ml, Fast Drying | Uniworld",
        "meta_description": "Fast-drying aerosol spray paint with even colour and strong coverage on metal, wood and plastic. 400 ml can for DIY, repairs and hardware work.",
        "h1_title": "Aerosol Spray Paint (400 ml)",
        "category": cat_hardware,
        "industry": ind_hardware,
        "is_featured": False,
        "img": "product/images/product/aerosol-spray-paint.webp",
        "gallery": [],
        "sizes": "400 ml Aerosol Can",
        "description": "Uniworld Aerosol Spray Paint is a fast-drying acrylic-modified alkyd spray coating engineered for smooth, high-gloss or matte finishes on metal, wood, machinery, and plastics.",
        "applications": "Metal gates and grilles, automotive touch-ups, wooden furniture, PVC pipes, industrial machinery, and DIY crafts.",
        "features": "Touch-dry in 10 minutes; recoatable after 15 minutes\nSmooth fan-spray valve prevents drips and runs\nHigh pigment opacity covers ~1.5–2.0 m² per 400 ml can\nAvailable in Gloss Black, Gloss White, Clear Lacquer, Red, Silver, Gold & industrial colours",
        "how_to_apply": "Sand and clean surface of rust, oil, and loose paint.\nShake the 400 ml can vigorously for 60 seconds until the mixing ball rattles freely.\nSpray in thin sweeping passes from 20–25 cm away; apply 2–3 light coats 15 minutes apart.",
        "tech_specs": {
            "Chemistry Base": "Acrylic-Modified Alkyd",
            "Can Volume": "400 ml",
            "Coverage": "1.5 – 2.0 m² per can (2 coats)",
            "Touch Dry Time": "10 minutes (25°C)",
            "Recoat Window": "15 – 20 minutes",
            "Shelf Life": "24 Months"
        },
        "faqs": [
            {"question": "How many square meters does one 400 ml can cover?", "answer": "One 400 ml can covers approximately 1.5 to 2.0 square meters with two even coats."}
        ]
    },
    {
        "name": "Rat Trap (Rat Adhesive Trap)",
        "slug": "rat-glue",
        "meta_title": "Rat Adhesive Trap — Non-Toxic High-Tack Glue Board | Uniworld",
        "meta_description": "Ready-to-use, non-toxic Rat Adhesive Trap with world-class high-tack holding power for homes, warehouses, food plants and retail stores.",
        "h1_title": "Rat Trap (Rat Adhesive Trap)",
        "category": cat_hardware,
        "industry": ind_hardware,
        "is_featured": False,
        "img": "product/images/product/rat-adhesive-trap.webp",
        "gallery": [],
        "sizes": "Ready-to-Use Glue Trap Board",
        "description": "Uniworld Rat Adhesive Trap is a ready-to-use, non-toxic, ultra-high-tack rodent glue trap board engineered to capture rats and mice cleanly without poisons or snap springs.",
        "applications": "Warehouses, food storage facilities, grain mills, commercial kitchens, retail shops, and residential pest control.",
        "features": "Ready-to-use foldable glue trap board—no messy spreading needed\nNon-drying, non-toxic, poison-free formula\nWorld-class high-tack adhesive holds rodents securely\nEffective across both hot summer and cool winter temperatures",
        "how_to_apply": "Open the Rat Adhesive Trap board carefully and place a small piece of bait in the center.\nPosition flat along walls, behind appliances, or near rodent runways.\nDispose of safely after capture; use vegetable oil to clean any accidental contact.",
        "tech_specs": {
            "Product Format": "Ready-to-Use Adhesive Trap Board",
            "Chemistry Base": "High-Tack Polybutene Polymer",
            "Toxicity": "Non-Toxic / Poison-Free",
            "Operating Temp": "5°C to 50°C",
            "Shelf Life": "24 Months"
        },
        "faqs": [
            {"question": "How do I clean Rat Trap adhesive if it accidentally touches skin or floor?", "answer": "Apply ordinary vegetable cooking oil or baby oil to dissolve the adhesive, wipe clean with a cloth, and wash with soap and warm water."}
        ]
    },
    {
        "name": "Cockroach Trap (Cockroach Glue Trap)",
        "slug": "cockroach-trap",
        "meta_title": "Cockroach Glue Trap — Poison-Free Indoor Pest Trap | Uniworld",
        "meta_description": "Non-toxic, odorless Cockroach Glue Trap with high-tack adhesive for kitchens, restaurants, hospitals, food factories and homes.",
        "h1_title": "Cockroach Trap (Cockroach Glue Trap)",
        "category": cat_hardware,
        "industry": ind_hardware,
        "is_featured": False,
        "img": "product/images/product/cockroach-glue-trap.webp",
        "gallery": [],
        "sizes": "Ready-to-Use Glue Trap Box",
        "description": "Uniworld Cockroach Glue Trap is an odorless, poison-free adhesive trap designed to attract and capture cockroaches and crawling pests in kitchens, food processing areas, offices, and homes.",
        "applications": "Home kitchens, under sinks and refrigerators, restaurants, bakeries, hospitals, pharmacies, and warehouses.",
        "features": "100% poison-free, fume-free, and safe around food preparation areas\nHigh-tack non-drying glue prevents cockroaches from escaping\nDiscreet tunnel-box design keeps trapped insects out of sight\nLong-lasting adhesive performance in humid environments",
        "how_to_apply": "Peel off the protective release liner from the adhesive pad.\nFold the box along pre-scored lines into a tunnel and place near corners, under cabinets, or behind appliances.\nReplace once full or after 4–6 weeks of continuous use.",
        "tech_specs": {
            "Product Format": "Foldable Adhesive Trap Tunnel",
            "Chemistry Base": "Odorless High-Tack Polymer",
            "Toxicity": "100% Non-Toxic / Chemical-Free",
            "Target Pests": "Cockroaches & Crawling Insects",
            "Shelf Life": "24 Months"
        },
        "faqs": [
            {"question": "Is the Cockroach Glue Trap safe to use in kitchens and restaurants?", "answer": "Yes. It contains zero chemical insecticides or toxic fumes, making it completely safe for kitchens, food storage rooms, and homes with children or pets."}
        ]
    },
    {
        "name": "Insect Trap (Insect Glue Trap)",
        "slug": "insect-trap",
        "meta_title": "Insect Glue Trap — Non-Toxic Crawling & Flying Pest Trap | Uniworld",
        "meta_description": "Ready-to-use, non-toxic Insect Glue Trap for indoor pest monitoring and control in homes, stores, commercial kitchens and warehouses.",
        "h1_title": "Insect Trap (Insect Glue Trap)",
        "category": cat_hardware,
        "industry": ind_hardware,
        "is_featured": False,
        "img": "product/images/product/insect-glue-trap.webp",
        "gallery": [],
        "sizes": "Ready-to-Use Glue Trap Box",
        "description": "Uniworld Insect Glue Trap is a clean, poison-free adhesive pest trap formulated to capture ants, silverfish, spiders, beetles, and crawling insects without sprays or chemical odors.",
        "applications": "Residential rooms, pantries, retail stores, garment & packaging warehouses, offices, and healthcare facilities.",
        "features": "Zero insecticide spray, odor, or residue\nHigh-tack adhesive locks crawling insects immediately on contact\nCompact, easy-to-place trap box for corners and baseboards\nWorld-class quality adhesive remains tacky for weeks",
        "how_to_apply": "Remove the protective paper strip to expose the adhesive surface.\nAssemble the trap box and place along baseboards, windowsills, or storage shelves.\nDispose of cleanly when full.",
        "tech_specs": {
            "Product Format": "Ready-to-Use Glue Trap Box",
            "Chemistry Base": "Non-Drying High-Tack Adhesive",
            "Toxicity": "Non-Toxic / Odorless",
            "Target Pests": "Ants, Spiders, Silverfish & Crawling Insects",
            "Shelf Life": "24 Months"
        },
        "faqs": [
            {"question": "How long does an Insect Glue Trap remain effective after opening?", "answer": "Once placed indoors away from heavy dust, the non-drying adhesive remains effective for 4 to 6 weeks."}
        ]
    }
]

for item in products_data:
    img_path = item.pop("img")
    gallery_paths = item.pop("gallery", [])
    p = Product.objects.create(**item)
    ProductImage.objects.create(product=p, image=img_path, is_primary=True, order=0)
    for idx, g_path in enumerate(gallery_paths, start=1):
        ProductImage.objects.create(product=p, image=g_path, is_primary=False, order=idx)

Contact.objects.create(
    company_name="Uniworld Adhesives",
    factory_address="Dhaka-Sylhet Highway,\nMahona, Rupganj,\nNarayanganj",
    head_office_address="Family World Tower,\n2/6 Sir Syed Road,\nAsad Gate, Dhaka 1207",
    phone="+880 1898-802400",
    phone_2="+880 1711-563790",
    phone_3="+880 1757-692826",
    email="info@uniworldsolutions.com",
    working_hours="Saturday – Thursday, 9:00 AM – 6:00 PM",
    facebook_url="https://www.facebook.com/uniworldadhesive",
    is_active=True
)

print(f"Successfully seeded {Category.objects.count()} categories and {Product.objects.count()} real products!")