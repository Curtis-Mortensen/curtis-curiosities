# Why this file exists: it is the research plan for round 2, written by hand after reading the
# first ten cards. Round 1 asked one broad question at a time and got vague answers. Here each
# question is split into parts, with key words that help the script find the right pages, and
# names of real handbooks to hunt for. better_run.py reads this file.
# The order matters: the most life-saving questions come first, in case the budget runs out.
# Shape of each entry: id: (question, [(part, key words), ...], [documents to look for])
BRIEFS = {
"08-safe-water": ("How is safe drinking water made and checked?", [
    ("How much bleach or chlorine to add per litre, for clear and cloudy water", ["bleach", "drops", "dose", "mg/l", "litre", "sodium hypochlorite", "cloudy"]),
    ("How long to boil, and how to use sunlight (SODIS)", ["boil", "minute", "altitude", "solar", "bottle", "SODIS"]),
    ("How to build and run a slow sand or biosand filter", ["sand", "filter", "flow rate", "depth", "schmutzdecke", "biosand"]),
    ("What chlorine does not kill, and what does", ["cryptosporidium", "giardia", "protozoa", "cysts"]),
    ("Simple checks: chlorine residual, turbidity, hydrogen sulfide test", ["residual", "turbidity", "H2S", "test tube", "DPD"])],
    ["WHO/WEDC Technical Notes on Drinking-water, Sanitation and Hygiene in Emergencies", "WHO Slow Sand Filtration (Huisman and Wood)", "EPA Emergency Disinfection of Drinking Water", "WHO evaluation of the H2S method"]),
"13-toilets-and-cholera": ("How do we dispose of human waste and stop cholera or dysentery spreading?", [
    ("How to site, size and build a simple pit latrine", ["pit", "latrine", "depth", "distance", "groundwater", "slab"]),
    ("Handwashing when soap is scarce", ["handwashing", "soap", "ash", "diarrhoea"]),
    ("What to do in a cholera outbreak: water, isolation, disinfecting, rehydration", ["cholera", "chlorine solution", "rehydration", "outbreak", "0.5%", "0.05%"]),
    ("How to handle the bodies of people who died in an outbreak", ["bodies", "burial", "funeral", "disinfect"]),
    ("When human waste is safe to use on fields", ["compost", "excreta", "storage", "helminth", "months"])],
    ["WHO A Guide to the Development of On-site Sanitation (Franceys)", "WHO cholera outbreak response manual", "WHO guidelines safe use of wastewater, excreta and greywater", "CDC cholera chlorine solutions"]),
"14-wounds-and-childbirth": ("How are wounds and births kept free of infection with basic supplies?", [
    ("Cleaning and dressing a wound, and when not to close it", ["wound", "irrigat", "clean", "suture", "closure", "dressing"]),
    ("Clean delivery and cord care", ["delivery", "cord", "clean", "newborn", "chlorhexidine"]),
    ("Stopping bleeding after birth without a hospital", ["postpartum", "haemorrhage", "uterine massage", "oxytocin", "placenta"]),
    ("Sterilizing instruments and cloth by boiling, steam or dry heat", ["autoclave", "steriliz", "boil", "minutes", "pressure cooker", "dry heat"]),
    ("Warning signs of sepsis and tetanus", ["tetanus", "sepsis", "fever", "signs", "gas gangrene"])],
    ["WHO Managing complications in pregnancy and childbirth", "WHO Surgical Care at the District Hospital", "WHO prevention and management of wound infection", "WHO/CDC Infection control for viral haemorrhagic fevers", "WHO Essential newborn care"]),
"11-storing-food": ("How is grain and other food stored safely through the year?", [
    ("Safe moisture content for storing each grain", ["moisture content", "safe storage", "maize", "wheat", "per cent", "%"]),
    ("Judging grain dryness without a meter, and drying it", ["salt", "jar", "bite", "drying", "sun", "crib"]),
    ("Keeping out insects and rodents without modern pesticides", ["weevil", "insect", "airtight", "hermetic", "ash", "rodent"]),
    ("Mould poisons such as aflatoxin and ergot: spotting and avoiding them", ["aflatoxin", "mould", "ergot", "sorting", "fumonisin"]),
    ("Storing potatoes and roots, and preserving by salting, drying and fermenting", ["potato", "clamp", "temperature", "salt", "ferment", "botulism"])],
    ["FAO Grain storage techniques: evolution and trends in developing countries", "FAO Manual of the prevention of post-harvest grain losses", "FAO Storage and processing of roots and tubers in the tropics", "FAO Fermented fruits and vegetables", "USDA or CDC botulism home canning guidance"]),
"21-feeding-people": ("What do people need to eat, and which crops feed the most people?", [
    ("Energy, protein and salt needs per person per day", ["energy requirement", "kcal", "protein", "per day", "ration", "emergency"]),
    ("Food energy per hectare of potatoes, maize, wheat, rice, beans", ["hectare", "energy", "yield", "potato", "calories"]),
    ("Preventing scurvy, goitre, pellagra, beriberi and vitamin A blindness", ["scurvy", "vitamin C", "iodine", "goitre", "niacin", "pellagra", "beriberi", "vitamin A"]),
    ("Feeding babies without formula, and starving people safely", ["breastfeeding", "infant", "refeeding", "severe malnutrition", "F-75"])],
    ["WHO Management of nutrition in major emergencies", "WHO scurvy and its prevention and control in major emergencies", "WHO pellagra and its prevention", "FAO Roots, tubers, plantains and bananas in human nutrition", "WHO Management of severe malnutrition"]),
"02-never-cut-or-melt": ("Which salvaged items must never be cut or melted?", [
    ("Radioactive sources: which devices hold them, what they look like, what to do if found", ["source", "shield", "trefoil", "teletherapy", "gauge", "density gauge", "lead container", "distance"]),
    ("Closed containers: cylinders, drums, tanks, tyres, shock absorbers", ["cylinder", "drum", "closed container", "explosion", "purge", "welding"]),
    ("Metals and coatings that give poisonous fumes: cadmium, zinc, lead, beryllium, mercury", ["fume", "cadmium", "galvanized", "lead", "beryllium", "metal fume fever", "mercury"]),
    ("Batteries, capacitors with PCB oil, asbestos, wet or hollow scrap in a furnace", ["battery", "PCB", "capacitor", "asbestos", "moisture", "molten metal", "explosion"])],
    ["IAEA Identification of Radioactive Sources and Devices (Nuclear Security Series 5)", "IAEA The Radiological Accident in Goiania", "NIOSH cutting and welding on containers hazards", "NIOSH Criteria for welding, brazing and thermal cutting", "NIOSH cadmium fume deaths", "EPA scrap metal recycling mercury PCB"]),
"01-scrap-alloy": ("What metal is this scrap?", [
    ("Telling metals apart by magnet, colour, weight and file", ["magnetic", "color", "file", "weight", "appearance", "identification of metals"]),
    ("Spark test: what each steel, cast iron and alloy looks like on a grinder", ["spark", "carrier lines", "forks", "carbon steel", "cast iron", "grinding"]),
    ("Density of common metals and alloys, to compare with weighing in water", ["density", "specific gravity", "g/cm", "aluminum", "copper", "lead", "zinc"]),
    ("Chemical spot tests with common acids or lye", ["nitric acid", "spot test", "drop", "caustic", "sodium hydroxide", "copper sulfate"]),
    ("Sorting aluminum from magnesium and zinc castings, and wrought from cast", ["magnesium", "zinc", "die cast", "wrought", "aluminum", "sort"])],
    ["Army TM 9-237 Welding Theory and Application identification of metals", "Army TC 9-237 Operator's Circular Welding", "Bureau of Standards spark testing of steel", "NBS Circular on physical properties of metals", "Bureau of Mines identification of scrap metals"]),
"15-soil-fertility": ("How do we keep soil fertile without factory fertilizer?", [
    ("How much nitrogen each legume adds", ["nitrogen fixation", "kg N", "legume", "clover", "bean", "alfalfa"]),
    ("Nutrient content and safe use of manure, compost and urine", ["manure", "urine", "compost", "N content", "kg per tonne", "C:N"]),
    ("Crop rotations that work, with yields", ["rotation", "yield", "fallow", "long-term", "green manure"]),
    ("Phosphorus and potassium from bones, ash and rock", ["bone meal", "wood ash", "rock phosphate", "potassium", "phosphorus"])],
    ["FAO Technical handbook on symbiotic nitrogen fixation", "FAO soil management compost production and use", "USDA NRCS nitrogen legume cover crops", "WHO guidelines urine use agriculture", "USDA Farmers' Bulletin crop rotation"]),
"12-saving-seed": ("How do we save seed that stays true and alive?", [
    ("How dry and cool seed must be, and how long each kind lasts", ["moisture", "longevity", "years", "storage", "temperature", "silica"]),
    ("Which crops cross, and how far apart to grow them", ["isolation distance", "cross-pollinat", "self-pollinat", "metres"]),
    ("How many plants to save from, and how to choose them", ["plants", "selection", "population", "rogu", "off-type"]),
    ("Germination test by hand", ["germination test", "seeds", "paper", "days", "percent"]),
    ("Keeping potato seed healthy", ["seed potato", "virus", "tuber", "sprout", "selection"])],
    ["FAO Seeds toolkit module seed storage", "FAO Quality declared seed system", "FAO genebank seed handling manual", "FAO Quality declared planting material potato", "USDA Agriculture Handbook seed storage"]),
"03-cold-dim-summer": ("Which crops still yield in a cold, dim summer?", [
    ("Lowest temperature at which each crop grows and sets seed", ["base temperature", "minimum temperature", "germination", "barley", "oats", "rye", "potato", "cabbage", "degree days"]),
    ("Frost temperatures that kill or damage each crop, by growth stage", ["frost", "critical temperature", "damage", "stage", "wheat", "barley", "pea"]),
    ("Yield loss of cereals and potatoes when light is reduced", ["shading", "solar radiation", "reduced", "yield", "potato", "wheat", "grain"]),
    ("What fed people in real cold years and cold countries", ["volcanic", "1816", "cold year", "Iceland", "Finland", "Alaska", "short season"]),
    ("Crop choices worked out for nuclear or volcanic winter", ["nuclear winter", "Tg", "crop", "relocation", "sugar beet", "canola"])],
    ["FAO Irrigation and Drainage Paper 66 Crop yield response to water crop parameters", "FAO Ecocrop temperature requirements", "FAO Frost protection fundamentals critical temperatures table", "Resilient foods nuclear winter crop relocation study", "Alaska barley short season production"]),
"09-local-medicines": ("Which essential medicines can be made or preserved locally?", [
    ("Home sugar-salt drink for diarrhoea: safe recipe and dangers", ["sugar", "salt", "teaspoon", "litre", "home", "dehydration"]),
    ("Alcohol hand rub and antiseptics made locally", ["ethanol", "handrub", "glycerol", "hydrogen peroxide", "formulation", "antiseptic"]),
    ("Making chlorine disinfectant from salt and electricity", ["electrolysis", "hypochlorite", "salt", "on-site generation", "%"]),
    ("Sterile water and saline: what it takes", ["sterile", "saline", "distilled", "pyrogen", "autoclave", "0.9%"]),
    ("Which stored drugs last past expiry and which turn dangerous", ["expiry", "stability", "tetracycline", "potency", "shelf life extension", "degrad"])],
    ["WHO Guide to Local Production WHO-recommended Handrub Formulations", "WHO The treatment of diarrhoea home fluids sugar-salt solution", "FDA DoD Shelf Life Extension Program stability", "WHO local small scale preparation of eye drops", "WHO on-site electrochlorination hypochlorite"]),
"05-hand-soil-tests": ("How do I test soil pH, salt and potassium by hand?", [
    ("Simple chemical test for potassium", ["potassium", "cobaltinitrite", "turbidity", "tetraphenyl", "extract", "quick test"]),
    ("Leaf signs that show a crop lacks potassium, nitrogen or phosphorus", ["deficiency", "symptoms", "older leaves", "margin", "yellow", "scorch"]),
    ("How much lime to add for a given pH and soil type", ["lime requirement", "tonnes", "ton", "acre", "sandy", "clay", "pH"]),
    ("Telling soil type and drainage by hand", ["texture", "ribbon", "feel", "ball", "percolation", "infiltration"])],
    ["FAO Guide to laboratory establishment for plant nutrient analysis", "USDA quick chemical soil tests bulletin Morgan", "USDA NRCS Soil Quality Test Kit Guide", "FAO plant nutrition field guide deficiency symptoms", "USDA Agriculture Handbook 60 saline and alkali soils"]),
"16-charcoal-and-heat": ("How do we make charcoal and judge furnace heat?", [
    ("Building and firing an earth mound, pit or drum kiln", ["kiln", "earth", "pit", "mound", "drum", "carbonization", "smoke"]),
    ("How much charcoal a load of wood gives", ["yield", "percent", "tonne", "dry wood", "moisture"]),
    ("Dangers: carbon monoxide, fire in stored charcoal", ["carbon monoxide", "spontaneous", "fire", "poison"]),
    ("Judging heat by colour, and melting points to compare with", ["color", "red heat", "temperature", "melting point", "cherry", "°C"]),
    ("Simple furnace, crucible and bellows", ["furnace", "crucible", "blast", "bellows", "clay", "refractory"])],
    ["FAO Simple technologies for charcoal making (Forestry Paper 41)", "FAO Industrial charcoal making", "Forest Products Laboratory charcoal production", "NBS pyrometry color temperature", "Gutenberg blacksmithing or forge practice book heat colors"]),
"17-steel-tools": ("How do we turn salvaged steel into good tools and test it?", [
    ("Hardening: which steels harden, how hot, water or oil", ["harden", "quench", "carbon", "critical temperature", "oil", "water"]),
    ("Tempering colours and what each suits", ["temper", "straw", "blue", "color", "chisel", "spring"]),
    ("Annealing and normalizing", ["anneal", "normaliz", "slow cool", "ashes", "lime"]),
    ("Which salvaged parts have which carbon content", ["leaf spring", "axle", "file", "rail", "carbon content", "SAE"]),
    ("Simple tests of hardness and strength", ["file test", "hardness", "bend test", "fracture", "tensile"])],
    ["NBS Circular heat treatment and properties of iron and steel", "Gutenberg The Working of Steel (Colvin and Juthe)", "Gutenberg forge blacksmith steel hardening", "Peace Corps or FAO blacksmithing manual", "NBS Monograph heat treatment steels"]),
"18-small-boilers": ("How do we keep a low-pressure boiler from killing someone?", [
    ("Wall thickness formula, safety factor and seam strength", ["thickness", "pressure", "factor of safety", "tensile strength", "seam", "joint efficiency"]),
    ("Safety valve, water gauge and fusible plug", ["safety valve", "gauge glass", "low water", "fusible plug", "try cocks"]),
    ("Pressure testing with cold water before use", ["hydrostatic", "test pressure", "one and one-half", "leak", "inspection"]),
    ("Feed water, scale and corrosion", ["scale", "feed water", "blow down", "corrosion", "hardness"]),
    ("What causes explosions", ["explosion", "low water", "overpressure", "corroded", "cause"])],
    ["Gutenberg steam boiler engineering book", "Gutenberg Babcock Steam its generation and use", "Bureau of Mines or Navy boiler operation manual", "DTIC Army boiler plant operation technical manual", "ASME rules for construction of stationary boilers 1914"]),
"20-lime-and-cement": ("How are lime and simple cement made, used and tested?", [
    ("Burning limestone: heat, time, fuel and kiln", ["kiln", "limestone", "calcin", "900", "fuel", "hours"]),
    ("Slaking lime safely", ["slak", "quicklime", "water", "burn", "putty", "hydrated"]),
    ("Pozzolan: lime with ash, burnt clay or volcanic soil", ["pozzolan", "fly ash", "rice husk", "burnt clay", "lime", "strength"]),
    ("Mix proportions and simple strength and setting tests", ["mix", "proportion", "sand", "compressive strength", "setting", "days"])],
    ["NBS Circular lime its properties and uses", "Bureau of Mines or USGS lime burning", "FAO lime kiln construction small scale", "NBS natural cement and pozzolan", "Gutenberg lime mortar cement book"]),
"19-water-power": ("How do we size a small water wheel or turbine?", [
    ("Measuring the fall and flow of a stream", ["head", "flow", "weir", "bucket", "float", "velocity"]),
    ("Power formula and real efficiencies", ["power", "efficiency", "kW", "horsepower", "head", "flow"]),
    ("Choosing overshot, undershot, crossflow, Pelton or a pump as turbine", ["overshot", "undershot", "Pelton", "crossflow", "pump as turbine", "breast"]),
    ("Building an overshot wheel: size, speed and buckets", ["diameter", "bucket", "rpm", "speed", "width", "shaft"])],
    ["DOE or NREL micro-hydropower systems handbook", "Idaho National Engineering Laboratory microhydropower handbook", "USGS weir discharge measurement", "Gutenberg water wheel power for the farm", "USDA Farmers' Bulletin power for the farm from small streams"]),
}
