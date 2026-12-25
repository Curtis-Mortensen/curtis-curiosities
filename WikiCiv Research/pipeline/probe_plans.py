# Why this file exists: it is the list of deep probes, written by the supervising model.
# Each probe names the assumption it tests. "arms" are the kinds of source that compete:
#   handbooks, old books, papers, reports, wikis, or a language code for papers in that language.
# "each" is how many documents every arm may read. "topics" link the probe to the topic tree.
# The key words after each part help the script find the right pages in long books.
from life_plans import BOOKS, LIFE

P = lambda id, question, assumption, topics, searches, parts, arms, each=5, **more: {"id": id, "question": question, "assumption": assumption, "topics": topics.split(), "searches": searches, "parts": parts, "arms": dict.fromkeys(arms) if not isinstance(arms, dict) else arms, "each": each, **more}
FAIR = ["handbooks", "old books", "papers"]

PROBES = [
P("22-metal-composition", "What is a piece of salvaged metal made of, and what is it good for?", "Handbooks beat papers for what metals are made of", "T240 T241 T242 T243 T244 T247 T253 T256 T260", ["scrap steel identification", "spark test steel", "aluminium scrap alloy sorting", "alloy composition density conductivity"], [
    ("Telling metals apart with simple tests: look, weight, magnet, spark, file, acid drop", ["spark", "magnet", "file", "density", "specific gravity", "nitric", "colour"]),
    ("What common salvaged parts are usually made of: springs, axles, rails, rebar, pistons, wire", ["spring", "axle", "rail", "piston", "carbon", "per cent", "composition"]),
    ("Carbon content and what each steel can be used for", ["carbon", "tool steel", "mild steel", "harden", "0."]),
    ("Metals and coatings that are dangerous to heat or cut", ["zinc", "fume", "lead", "cadmium", "beryllium", "magnesium"]),
    ("How often simple sorting tests are wrong", ["accuracy", "misidentif", "error", "correct", "reliab"])], FAIR + ["reports"]),
P("23-growing-wheat", "How do we grow wheat, barley, rye and oats by hand, and how much will we get?", "Handbooks beat papers for growing crops", "T633 T158 T157 T638", ["wheat low input yield", "wheat sowing date seed rate", "wheat variety trial landrace", "barley smallholder yield"], [
    ("When to sow, how deep and how much seed", ["sowing", "seed rate", "depth", "bushel", "kg/ha", "drill", "broadcast"]),
    ("Choosing a variety and checking it on a small trial plot", ["variety", "trial", "plot", "replicat", "landrace"]),
    ("Feeding the soil without factory fertilizer", ["manure", "legume", "rotation", "nitrogen", "clover"]),
    ("Yields to expect with poor and good care, and the labour needed", ["yield", "t/ha", "bushels per acre", "labour", "hours"]),
    ("Spotting and limiting smut, rust, ergot and weeds", ["smut", "rust", "ergot", "weed", "hot water"])], FAIR),
P("24-canning", "How do we can and bottle food at home without poisoning anyone?", "Old books are safe to use", "T212 T213 T317 T294", ["home canning safety", "botulism home canned", "pressure canning time", "water bath canning acid"], [
    ("Which foods need pressure and which are safe in boiling water", ["acid", "pH", "4.6", "pressure", "boiling", "botul"]),
    ("Times, temperatures and pressures by food and jar size", ["minutes", "quart", "pint", "pounds", "240"]),
    ("Changes for high places", ["altitude", "feet", "elevation"]),
    ("Checking seals, spotting spoiled jars, and making doubtful food safe", ["seal", "spoil", "bulg", "boil", "10 minutes"]),
    ("Old methods that are now known to be dangerous", ["open kettle", "oven", "powder", "salicylic", "boric"])], FAIR),
P("25-earth-walls", "How do we build earth walls that survive rain and earthquakes?", "English is enough for building with earth", "T011 T012 T013 T014 T015 T043 T042 T020", ["adobe earthquake reinforcement", "rammed earth strength", "earth construction field test", "adobe wall retrofit"], [
    ("Field tests for choosing soil", ["jar", "sediment", "ribbon", "clay", "sand", "drop test", "roll"]),
    ("Wall thickness, height, openings and spacing of cross walls", ["thickness", "height", "opening", "slenderness", "buttress", "length"]),
    ("Reinforcement and ring beams for earthquakes", ["ring beam", "bond beam", "cane", "bamboo", "mesh", "seismic", "reinforc"]),
    ("Protecting earth walls from water", ["plaster", "lime", "eaves", "foundation", "erosion", "plinth"]),
    ("Testing blocks and walls by hand", ["compressive", "bending", "stand on", "test", "MPa"])], FAIR + ["es"], translated={"es": "adobe sismorresistente refuerzo"}),
P("26-beans-in-seven-languages", "How do we grow, dry and store beans, and how much do they give?", "English is enough for farming", "T167 T168 T169 T170", ["common bean yield smallholder", "bean seed storage weevil"], [
    ("Sowing time, spacing and depth", ["spacing", "cm", "sowing", "espaçamento", "siembra", "semis", "посев", "播种", "Aussaat"]),
    ("Feeding the crop and helping it take nitrogen from the air", ["nitrogen", "rhizob", "inocul", "nitrogênio", "nitrógeno", "azote", "азот", "氮"]),
    ("Yields to expect", ["yield", "kg", "ha", "produtividade", "rendimiento", "rendement", "урожайность", "产量", "Ertrag"]),
    ("Drying and storing against weevils", ["storage", "weevil", "moisture", "armazenamento", "almacen", "gorgojo", "хранен", "贮藏", "Lager"]),
    ("Diseases and simple control", ["disease", "doença", "enfermedad", "maladie", "болезн", "病", "Krankheit"])],
    ["papers", "pt", "es", "fr", "ru", "zh", "de"], 3, translated={"pt": "feijão produtividade cultivo", "es": "frijol rendimiento siembra", "fr": "haricot rendement culture", "ru": "фасоль урожайность", "zh": "菜豆 产量 栽培", "de": "Ackerbohne Ertrag Anbau"}),
P("27-how-wrong-are-field-tests", "How often are cheap field tests wrong, for seed dryness, soil, and drinking water?", "We can find out how often a cheap test is wrong", "T149 T148 T159 T157 T486 T189 T484 T156", ["soil texture feel accuracy", "salt jar grain moisture", "hydrogen sulfide water test sensitivity", "field kit soil pH accuracy", "germination paper towel test"], [
    ("Is this seed or grain dry enough: salt jar, bite, humidity card", ["moisture", "salt", "bottle", "accuracy", "bite", "hygrometer", "error"]),
    ("Soil texture by feel or jar, compared with a laboratory", ["texture", "feel", "laboratory", "agreement", "correct", "%"]),
    ("Soil acidity with strips, cabbage or kits, compared with a meter", ["pH", "strip", "kit", "colour", "meter", "correlation"]),
    ("Is this water safe: hydrogen sulfide and other simple tests", ["H2S", "sensitivity", "specificity", "false", "coliform"]),
    ("Germination tests: how many seeds and how sure is the answer", ["germination", "seeds", "100", "tolerance", "replicat"])], ["handbooks", "papers"], 7),
P("28-wagon-wheel", "How do we build and tyre a wooden wagon wheel?", "Text without drawings is enough", "T056 T057 T058 T059 T604", ["wheelwright wooden wheel", "wagon wheel spoke felloe", "cart wheel design"], [
    ("Choosing and seasoning wood for hub, spokes and rim", ["oak", "elm", "ash", "hickory", "season", "hub", "nave", "spoke"]),
    ("Sizes: diameter, spoke count, dish", ["dish", "diameter", "inches", "spokes", "felloe", "felly"]),
    ("Cutting joints and assembling the wheel", ["mortise", "tenon", "drive", "bore", "jig", "tongue"]),
    ("Shrinking on the iron tyre", ["tire", "tyre", "shrink", "heat", "circumference", "weld", "traveler"]),
    ("Checking, repairing and using the wheel", ["loose", "repair", "rim", "soak", "load", "grease"])], ["handbooks", "old books", "papers", "wikis"]),
P("29-group-size", "What changes in how a community should be run as it grows from 50 to 10,000 people?", "Research on people gives usable rules, not only opinions", "T666 T400 T401 T405 T406 T407 T402 T414 T417", ["group size cooperation village", "commons governance design principles", "band village leadership scale", "span of control", "community fission size"], [
    ("Group sizes where cooperation, meetings or leadership change", ["group size", "population", "people", "scalar", "household", "Dunbar"]),
    ("How work, sharing and free riding are handled", ["free rid", "monitor", "sanction", "contribution", "sharing"]),
    ("Choosing, limiting and replacing leaders", ["leader", "election", "succession", "term", "council"]),
    ("Why groups split or fail", ["fission", "conflict", "collapse", "split", "fail"]),
    ("Signs a community can measure", ["measure", "indicator", "attendance", "threshold", "%"])], FAIR),
P("30-working-horses", "How do we feed, harness and work a horse without hurting it?", "Livestock knowledge is mostly in old books", "T091 T092 T093 T094 T095 T061 T064 T060 T651 T098", ["draft horse feeding work", "working equid harness wounds", "horse load limits", "working donkey welfare"], [
    ("Daily feed and water for rest, light and hard work", ["pounds", "kg", "oats", "hay", "water", "ration", "per day"]),
    ("Fitting a collar and harness, and preventing sores", ["collar", "harness", "sore", "gall", "breast", "padding"]),
    ("How much a horse can pull and carry, how far and how long", ["draft", "load", "miles", "hours", "per cent", "body weight"]),
    ("Hoof care and shoeing or going barefoot", ["hoof", "shoe", "trim", "weeks", "farrier"]),
    ("Signs of colic, lameness and exhaustion, and first aid", ["colic", "lame", "pulse", "respiration", "walk", "exhaust"])], FAIR),

# ---- Second round, chosen after the first map: thin branches, and questions from Curtis's scope document. ----
P("31-is-electricity-worth-it", "When is electricity worth the work for a community, and what should it be used for first?", "Electricity is not worth it below about 1,000 people", "T395 T396 T397 T398 T389 T349", ["rural electrification small community benefits", "micro hydro village cost labour", "battery lighting household energy use", "manual labour versus motor milling"], [
    ("How much energy each job needs: light, radio, pumping, milling, cooling, workshop", ["kWh", "watt", "per day", "lighting", "pump", "mill", "refrigerat"]),
    ("What a small water, wind, solar or engine set really gives per day", ["capacity factor", "output", "kW", "per day", "village", "household"]),
    ("Work, parts and skills to keep it running", ["maintenance", "failure", "spare", "operator", "battery life", "years"]),
    ("Jobs better done by hand, animals or direct water and wind power", ["mechanical", "direct drive", "animal", "manual", "labour", "efficiency"]),
    ("Community size and why small grids fail", ["households", "population", "fail", "abandon", "tariff", "management"])], ["handbooks", "papers", "reports", "wikis"], 4),
P("32-is-this-building-safe", "Is this old or damaged building safe to live in, and should we repair it or build new?", "Inspection can be taught to a beginner with a checklist", "T036 T037 T038 T039 T040 T041 T042 T647 T649 T576", ["rapid visual screening building damage", "post earthquake building safety inspection", "timber decay inspection probe", "masonry crack assessment"], [
    ("Signs that mean stay out", ["collapse", "lean", "crack", "unsafe", "evacuat", "bulg", "tag"]),
    ("Checking walls, cracks, foundations and roof", ["crack", "width", "mm", "settlement", "foundation", "plumb"]),
    ("Checking timber for rot and insects, and concrete for rust", ["rot", "decay", "probe", "termite", "moisture", "rebar", "spall"]),
    ("Hidden dangers: asbestos, lead, gas, wiring, mould", ["asbestos", "lead", "mould", "mold", "gas", "wiring"]),
    ("Repair or start again", ["repair", "shore", "prop", "cost", "retrofit", "demol"])], ["handbooks", "papers"]),
P("33-starting-poultry", "How do we start a small flock of chickens and keep it alive without bought feed or medicine?", "Animals can be kept without factory feed at a useful yield", "T101 T102 T103 T104 T105 T593", ["village chicken scavenging production", "backyard poultry feed local", "newcastle disease village chickens control", "natural incubation broody hen"], [
    ("Choosing birds and how many to start with", ["breed", "local", "cock", "hens", "flock size", "ratio"]),
    ("Hatching and raising chicks", ["incubat", "broody", "temperature", "days", "candl", "brood"]),
    ("Feeding from land, scraps and insects, and eggs to expect", ["scaveng", "grams", "protein", "maize", "eggs per year", "termite"]),
    ("Housing and predators", ["house", "perch", "square", "ventilat", "predator", "litter"]),
    ("Disease signs, quarantine and mortality", ["Newcastle", "mortality", "quarantine", "coccidi", "parasite", "vaccin"])], FAIR, 4),
P("34-herd-size-and-inbreeding", "How few animals can we start a herd with, and how do we avoid inbreeding?", "Papers hold the numbers that handbooks leave out", "T137 T138 T139 T140 T141 T645", ["effective population size livestock conservation", "inbreeding depression cattle sheep", "small population breeding males rotation", "rotational mating scheme"], [
    ("Smallest useful numbers of males and females", ["effective population", "Ne", "males", "females", "50", "minimum"]),
    ("What inbreeding costs and how to see it", ["inbreeding", "depression", "per cent", "fertility", "survival", "coefficient"]),
    ("Mating plans that keep a small herd healthy", ["rotation", "circular", "sire", "mating", "family", "exchange"]),
    ("Records to keep", ["pedigree", "record", "identification", "herd book", "ear"]),
    ("Bringing in new animals safely", ["quarantine", "introduc", "exchange", "disease", "import"])], ["handbooks", "papers"]),
P("35-when-imports-stopped", "What did real communities do when fuel, food or imports suddenly stopped, and what worked?", "History gives patterns that can be used, not only stories", "T667 T668 T669 T672 T670", ["Cuba special period agriculture", "siege Leningrad food survival", "Russia 1990s household plots", "Dutch hunger winter food", "societal collapse resilience recovery"], [
    ("What ran out first and what people died of", ["died", "mortality", "deficiency", "ration", "calories", "shortage"]),
    ("Where food came from in the first two years", ["garden", "plots", "urban agriculture", "yield", "oxen", "share"]),
    ("How work, rations and markets were organised", ["ration", "cooperative", "market", "price", "committee", "labour"]),
    ("Choices that made things worse", ["failed", "worse", "hoard", "corrupt", "collapse", "black market"]),
    ("What recovered quickly and what took decades", ["recover", "years", "decade", "restored", "rebuilt"])], FAIR, 4),
P("36-old-and-missing-medicines", "Which stored medicines still work after their date, and what can we do when antibiotics run out?", "Old medicine can be judged by simple signs", "T554 T555 T556 T676 T512 T513", ["expired drug stability potency", "shelf life extension program drugs", "antibiotic alternatives wound care low resource", "antibiotic degradation storage"], [
    ("Medicines that keep their strength past the date, with numbers", ["expired", "potency", "%", "years", "shelf life", "stab"]),
    ("Medicines that become weak or dangerous", ["tetracycline", "degrad", "insulin", "toxic", "nitroglycerin", "suspension", "adrenaline"]),
    ("Storing them: heat, light, damp", ["temperature", "humidity", "light", "°C", "cool", "container"]),
    ("Preventing infections so antibiotics are not needed", ["clean", "wash", "irrigat", "steril", "vaccin", "hygiene"]),
    ("When antibiotics matter most, and shorter courses that work", ["days", "pneumonia", "sepsis", "course", "duration", "mortality"])], ["handbooks", "papers"]),
P("37-digging-a-well", "How do we dig a safe well by hand and lift the water?", "Aid manuals are the best source for water supply", "T188 T190 T481 T482 T189", ["hand dug well construction", "hand pump maintenance village", "well lining safety", "manual drilling water"], [
    ("Where to dig", ["distance", "latrine", "metres", "slope", "vegetation", "water table"]),
    ("Digging and lining without anyone being buried or gassed", ["lining", "caisson", "ring", "collapse", "gas", "candle", "ventilat"]),
    ("Sealing the top and disinfecting", ["apron", "seal", "chlorin", "cover", "headwall", "drain"]),
    ("Lifting water: rope, bucket, rope pump, hand pump", ["rope", "pump", "litres per minute", "depth", "washer", "piston"]),
    ("Testing how much the well gives", ["yield", "drawdown", "recover", "litres", "test"])], FAIR + ["wikis"], 4),
P("38-land-and-labour-to-feed-us", "How much land, labour and seed does it take to feed one person for a year by hand?", "Enough data exists to plan food by calories", "T638 T637 T633 T634 T174 T639", ["labour hours per hectare hand cultivation", "subsistence farm household food self-sufficiency hectare", "calories per hectare crops yield", "manual farming energy output labour"], [
    ("Calories one person needs, and by how hard they work", ["kcal", "calories", "per day", "adult", "heavy work"]),
    ("Calories per hectare for potatoes, maize, wheat, rice, beans", ["kcal", "per hectare", "yield", "t/ha", "energy"]),
    ("Hours of work per hectare with hand tools, and with animals", ["hours", "man-days", "per hectare", "hoe", "oxen", "acre"]),
    ("Seed, losses and reserve to add on top", ["seed", "loss", "storage", "per cent", "reserve"]),
    ("Farm plans that fed a family", ["acre", "family", "rotation", "garden", "self-suffic"])], FAIR),
P("39-motors-into-generators", "How do we turn a salvaged motor or alternator into a working generator?", "Do-it-yourself and trade sources beat papers for electrical salvage", "T382 T383 T384 T354 T349 T664", ["induction motor as generator capacitor", "car alternator wind turbine", "self excited induction generator small hydro", "permanent magnet generator homemade"], [
    ("Which motors can make power and how to test them", ["induction", "permanent magnet", "winding", "resistance", "insulation", "test"]),
    ("Capacitors and wiring for an induction motor", ["capacitor", "microfarad", "excitation", "C-2C", "delta", "kVA"]),
    ("Speed needed and gearing", ["rpm", "speed", "slip", "pulley", "gear", "frequency"]),
    ("Keeping voltage and load steady", ["voltage", "load controller", "overload", "ballast", "regulat"]),
    ("Shock and fire dangers", ["shock", "earth", "ground", "fuse", "fire", "isolate"])], ["handbooks", "papers", "wikis"]),
P("40-roads-carts-and-fuel", "What is the best way to move goods when fuel runs short: on foot, bicycle, cart, animal, boat or truck?", "Simple comparisons exist for choosing transport", "T071 T073 T066 T069 T652 T653 T081 T083", ["intermediate means of transport rural", "bicycle trailer load capacity", "animal cart load speed cost", "gasoline storage degradation"], [
    ("Load, speed and range of each way", ["kg", "km/h", "load", "range", "per day", "trip"]),
    ("Food, fuel or upkeep each needs", ["fodder", "litres", "maintenance", "spare", "cost"]),
    ("What road or water each needs", ["gradient", "width", "surface", "gravel", "rolling resistance", "draught"]),
    ("How long stored petrol and diesel last and how to keep them", ["storage", "months", "stabil", "gum", "octane", "diesel", "microb"]),
    ("Building and repairing simple carts and trailers", ["axle", "wheel", "bearing", "weld", "trailer", "frame"])], ["handbooks", "papers", "wikis"], 4),
P("41-keeping-records-a-hundred-years", "How do we keep paper and digital records readable for a hundred years?", "Digital libraries can outlast the machines that hold them", "T435 T437 T439 T469 T470 T675 T307 T466", ["paper permanence storage humidity", "digital media longevity optical disc hard drive", "iron gall ink corrosion", "archive preservation low cost tropical"], [
    ("Paper and ink that last", ["acid", "pH", "rag", "iron gall", "carbon ink", "permanen"]),
    ("Storage: heat, damp, insects, mould", ["humidity", "temperature", "%", "insect", "mould", "mold", "silverfish"]),
    ("How long disks, drives, cards and discs last", ["years", "life expectancy", "CD-R", "hard disk", "flash", "failure", "error rate"]),
    ("Copying and checking on a schedule", ["copy", "migrat", "checksum", "refresh", "backup", "every"]),
    ("Saving wet or damaged records", ["wet", "freeze", "dry", "interleav", "48 hours"])], ["handbooks", "papers"]),
P("42-tools-that-make-tools", "In what order do we build a workshop, from hand tools to a lathe, using scrap?", "The order of rebuilding tools is written down somewhere", "T655 T270 T271 T272 T273 T258 T282 T245 T673", ["build metal lathe scrap", "hand scraping surface plate", "small foundry aluminium lathe", "machine tools history bootstrapping"], [
    ("Hand tools to make or save first", ["hammer", "file", "chisel", "vise", "anvil", "first"]),
    ("Making things flat, square and straight without machines", ["surface plate", "scrap", "three plates", "flat", "square", "straightedge"]),
    ("A small furnace and castings", ["crucible", "sand", "charcoal", "aluminum", "aluminium", "pour", "mould"]),
    ("Building or fitting up a lathe, and what it must be able to do", ["lathe", "bed", "spindle", "bearing", "lead screw", "tailstock"]),
    ("What each new tool makes possible", ["drill", "shaper", "milling", "thread", "gear", "bore"])], ["handbooks", "old books", "wikis"]),
P("43-iron-from-ore", "Can a village make its own iron from ore, and is it worth it compared with scrap?", "Lost crafts can be rebuilt from books", "T250 T251 T252 T253 T254 T335", ["bloomery iron smelting experiment", "bloomery furnace charcoal ratio yield", "bog iron ore prospecting", "traditional iron smelting Africa"], [
    ("Finding and testing ore", ["ore", "bog", "hematite", "magnet", "roast", "per cent iron"]),
    ("Building the furnace", ["shaft", "clay", "height", "diameter", "tuyere", "cm"]),
    ("Running it: charcoal, ore, air, hours", ["charcoal", "ratio", "kg", "hours", "air", "litres", "temperature"]),
    ("What comes out and how to work it", ["bloom", "slag", "yield", "weld", "forge", "carbon"]),
    ("Work and wood needed compared with using scrap", ["labour", "man", "wood", "days", "scrap", "loss"])], FAIR + ["wikis"], 4),
P("44-wool-and-cloth", "How do we make warm clothes from wool or plant fibre by hand, and how long does it take?", "Household crafts are well covered in books", "T115 T116 T296 T297 T299 T300", ["hand spinning wool", "handloom weaving manual", "flax retting hand processing", "spinning weaving labour time cloth"], [
    ("Preparing wool or flax", ["scour", "card", "comb", "ret", "scutch", "hackle", "grease"]),
    ("Spinning, and yarn made per hour", ["spindle", "wheel", "twist", "yards", "hour", "grams"]),
    ("Weaving, knitting or felting", ["loom", "warp", "weft", "felt", "knit", "heddle"]),
    ("Work and fibre needed for one set of clothes", ["hours", "days", "pounds", "kg", "yards", "garment"]),
    ("Keeping cloth warm, clean and mended", ["wash", "moth", "mend", "full", "warm", "layer"])], FAIR + ["wikis"], 4),
P("45-canning-again", "How do we can and bottle food at home without poisoning anyone?", "Doing the same research twice gives the same answer", "T212 T213 T317 T294", ["home canning safety", "botulism home canned", "pressure canning time", "water bath canning acid"], [
    ("Which foods need pressure and which are safe in boiling water", ["acid", "pH", "4.6", "pressure", "boiling", "botul"]),
    ("Times, temperatures and pressures by food and jar size", ["minutes", "quart", "pint", "pounds", "240"]),
    ("Changes for high places", ["altitude", "feet", "elevation"]),
    ("Checking seals, spotting spoiled jars, and making doubtful food safe", ["seal", "spoil", "bulg", "boil", "10 minutes"]),
    ("Old methods that are now known to be dangerous", ["open kettle", "oven", "powder", "salicylic", "boric"])], FAIR),
]

# ---- Reruns. The automatic search gave probes 23 and 28 the wrong books, so the supervisor chose a shelf by hand. ----
PROBES += [
P("46-wagon-wheel-chosen-shelf", "How do we build and tyre a wooden wagon wheel?", "A hand-picked shelf beats automatic searching", "T056 T057 T058 T059 T604", [], next(p["parts"] for p in PROBES if p["id"].startswith("28")), {"chosen shelf": [("https://archive.org/download/modernblacksmith00holm/modernblacksmith00holm_djvu.txt", "Modern Blacksmithing, Rational Horse Shoeing and Wagon Making (Holmstrom, 1904)"), ("https://archive.org/download/gri_33125000005005/gri_33125000005005_djvu.txt", "The Coach-Makers' Illustrated Hand-Book (1875)"), ("https://archive.org/download/practicalblacks03richgoog/practicalblacks03richgoog_djvu.txt", "Practical Blacksmithing, a volume with wheel and tire work (Richardson, 1889 to 1891)"), ("https://archive.org/download/practicalblacksm00richrich/practicalblacksm00richrich_djvu.txt", "Practical Blacksmithing (Richardson, 1888)"), ("https://archive.org/download/practicalblacks02richgoog/practicalblacks02richgoog_djvu.txt", "Practical Blacksmithing, another volume (Richardson, 1889 to 1891)")]}, 5),
P("47-growing-wheat-chosen-shelf", "How do we grow wheat, barley, rye and oats by hand, and how much will we get?", "A hand-picked shelf beats automatic searching", "T633", [], next(p["parts"] for p in PROBES if p["id"].startswith("23")), {"chosen shelf": [("https://archive.org/download/cerealsinamerica00hunt/cerealsinamerica00hunt_djvu.txt", "The Cereals in America (Hunt, 1904)"), ("https://archive.org/download/cu31924000349252/cu31924000349252_djvu.txt", "Wheat, Oats, Barley, Rye and Buckwheat, Corn, Hay and Pasture Crops (1911)"), ("https://archive.org/download/wheatcultureinte00kill/wheatcultureinte00kill_djvu.txt", "Wheat Culture in Tennessee (Killebrew, 1877)"), ("https://archive.org/download/dryfarmingsystem00widt/dryfarmingsystem00widt_djvu.txt", "Dry-Farming (Widtsoe, 1919)"), ("https://archive.org/download/small-scale-grain-raising/small-scale-grain-raising_djvu.txt", "Small-Scale Grain Raising (Logsdon, 1977)"), ("https://archive.org/download/smutdiseasesofwh00niel/smutdiseasesofwh00niel_djvu.txt", "Smut Diseases of Wheat, Barley, Oats and Rye (1989)")]}, 6),
]

# ---- The 25 life questions, each with a shelf chosen by the supervising model. See life_plans.py. ----
PROBES += [P(id, question, "Chosen shelves give safer, fuller cards", topics, [], parts, {"chosen shelf": [BOOKS[b] for b in books]}, len(books)) for id, question, topics, parts, books in LIFE]

# ---- 14 cards for topics that had nothing, with shelves chosen by hand. See thin_plans.py. ----
from thin_plans import BOOKS as MORE_BOOKS, THIN
PROBES += [P(id, question, "Topics with nothing at all can be filled from hand-picked books", topics, [], parts, {"chosen shelf": [MORE_BOOKS[b] for b in books]}, len(books)) for id, question, topics, parts, books in THIN]
