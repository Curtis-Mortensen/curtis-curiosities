# Why this file exists: 133 topics in the atlas had no book, page or card at all, most of them plain
# trades and ways of organising people. These 14 cards fill the gaps that matter most and for which good free
# books turned up. The supervising model chose every book by hand, as in life_plans.py.
# probe_plans.py adds these to its list, and probe.py, probe_card.py and danger_check.py do the rest.
from life_plans import A, BOOKS, E, G, WIKI

MORE = {
    "rope": A("treatiseonropema00chap", "A Treatise on Ropemaking, as Practised in Public and Private Ropeyards (Chapman, 1869)"),
    "knots": G(13510, "Knots, Splices and Rope Work (Verrill, 1917)"),
    "mexico rope": A("jstor-658634", "Primitive Rope-Making in Mexico (1897)"),
    "pack 1917": A("manualofpacktran00unit", "Manual of Pack Transportation (US Army, 1917)"),
    "pack 1944": A("Fm25-7", "Pack Transportation, FM 25-7 (US Army, 1944)"),
    "harness": A("harnessrepairing00roehrich", "Harness Repairing (1921)"),
    "harness 1904": A("harnessmaking00hasl", "Harness Making (Hasluck, 1904)"),
    "boats": A("Handbook_of_Artisanal_Boat_Building-Spanish_and_English", "Handbook of Artisanal Boat Building"),
    "navy": A("manual-seamanship-1951-v1", "Manual of Seamanship, Volume 1 (British Admiralty, 1951)"),
    "small boats": A("practicalmotorbo00chap", "Practical Motor Boat Handling, Seamanship and Piloting (Chapman, 1917)"),
    "ink": A("inkstheircomposi00mitcrich", "Inks: Their Composition and Manufacture (Mitchell and Hepworth, 1904)"),
    "printing": A("TheAmericanHandbookOfPrinting", "The American Handbook of Printing (1909)"),
    "blue ox oven": WIKI("Blue_ox_earthen_oven", "Blue Ox Earthen Oven (Appropedia)"),
    "bayside oven": WIKI("Bayside_Park_Farm_earthen_oven", "Bayside Park Farm Earthen Oven (Appropedia)"),
    "cob oven": WIKI("HBCSL_cobb_oven", "HBCSL Cob Oven (Appropedia)"),
    "brick oven": A("How_to_Build_a_Backyard_Brick_Oven_from_Scratch_Laura_Blodgett", "How to Build a Backyard Brick Oven from Scratch"),
    "wood tar": A("compositionutili00jame", "The Composition and Utilization of Wood Tar (1911)"),
    "naval stores": A("navalstoresindus229scho", "The Naval Stores Industry (US Department of Agriculture, 1915)"),
    "first aid mind": A("psychological-first-aid-field-operations-guide", "Psychological First Aid: Field Operations Guide (2006)"),
    "children war": A("ChildrenInWar", "Children in War: Child-to-Child Activities in the Care of Displaced Unaccompanied Children (1995)"),
    "rationing": A("in.ernet.dli.2015.72311", "A Manual on the Organisation of Food Control and Rationing (India, 1944)"),
    "baqubah": A("baqubahrefugeecamp", "The Baqubah Refugee Camp (1920)"),
    "point rationing": A("foodrationingwar00davi", "Food Rationing and the War (1943)"),
    "planning": E("ED210588", "Family Planning Services: A Guide for Client Education (1980)"),
    "tb 1908": A("tuberculosisasdi00knopiala", "Tuberculosis as a Disease of the Masses and How to Combat It (Knopf, 1908)"),
    "disabled": A("DisabledVillageChildren-CommunityHealthGuide", "Disabled Village Children (Werner, Hesperian)"),
    "fire brigade": A("dli.ministry.02107", "The Fire Brigade Handbook (1911)"),
    "fire 1876": A("fireprotectiona00shawgoog", "Fire Protection: A Complete Manual (Shaw, 1876)"),
    "grease": A("practicaltreatis00dietuoft", "A Practical Treatise on Friction, Lubrication, Fats and Oils (Dieterichs, 1916)"),
    "oils": A("cu31924031231610", "A Treatise on the Manufacture of Soap and Candles, Lubricants and Glycerin (Carpenter, 1885)"),
    "literacy": E("ED376745", "Teaching ESL Literacy to Adults: A Guide for Adult Literacy Teachers (1993)"),
}
BOOKS = {**BOOKS, **MORE}
THIN = [
("73-making-rope", "How do we make strong rope and string from plant fibre, and join it safely?", "T086", [
    ("Which plants and how to get the fibre out", ["hemp", "fibre", "fiber", "maguey", "leaves", "hatchel", "dressing", "manila"]),
    ("Spinning yarn, making strands and laying rope", ["yarn", "strand", "twist", "lay", "spinning", "laid", "hook"]),
    ("How strong rope is, by size", ["strength", "break", "tons", "pounds", "circumference", "diameter", "weight"]),
    ("Knots, splices and whipping", ["splice", "whipping", "bowline", "knot", "bend", "hitch"]),
    ("Tarring, storing and checking old rope", ["tar", "rot", "damp", "store", "worn", "decay"])], ["rope", "knots", "mexico rope"]),
("74-pack-animals-and-harness", "How do we load pack animals and fit and mend harness without causing sores?", "T062 T063 T064", [
    ("Choosing animals and how much each can carry", ["load", "pounds", "carry", "select", "conformation", "age"]),
    ("Fitting the saddle and pad", ["saddle", "aparejo", "pad", "blanket", "cinch", "fit"]),
    ("Balancing and tying the load", ["balance", "hitch", "sling", "side pack", "lash", "diamond"]),
    ("Sores: causes, prevention and care", ["sore", "gall", "pressure", "swelling", "wash", "injur"]),
    ("Marches, water, feed and rest", ["miles", "water", "feed", "halt", "rest", "grain"]),
    ("Mending harness with simple tools", ["stitch", "awl", "thread", "wax", "rivet", "splice", "strap"])], ["pack 1917", "pack 1944", "harness", "harness 1904"]),
("75-small-wooden-boats", "How do we build, seal, load and handle a small wooden boat?", "T079 T080 T653", [
    ("Wood and building steps", ["timber", "plank", "keel", "frame", "rib", "stem", "fasten"]),
    ("Caulking and sealing seams", ["caulk", "calafate", "oakum", "cotton", "seam", "pitch", "putty"]),
    ("Stability and how much to load", ["stability", "load", "freeboard", "ballast", "capsize", "persons"]),
    ("Rowing and sailing", ["oar", "row", "sail", "tack", "reef", "wind", "helm"]),
    ("Rough water, landing, anchoring and rescue", ["surf", "beach", "anchor", "broach", "lifebelt", "overboard", "breakers"])], ["boats", "navy", "small boats"]),
("76-ink-and-printing", "How do we make lasting ink and print pages by hand?", "T307 T309", [
    ("Carbon ink and iron gall ink recipes", ["galls", "gall", "iron", "sulphate", "gum", "lamp-black", "carbon", "water"]),
    ("Will the ink last, and how to test it", ["fade", "test", "permanent", "acid", "light", "bleach"]),
    ("Printing ink", ["varnish", "linseed", "boil", "printing ink", "grind"]),
    ("Setting type and printing on a hand press", ["type", "press", "impression", "roller", "tympan", "form", "lock"]),
    ("Cleaning, paper and care", ["paper", "damp", "lye", "wash", "clean", "dry"])], ["ink", "printing"]),
("77-bread-oven", "How do we build and fire an oven for bread from clay or brick?", "T216", [
    ("Clay mix and base", ["clay", "sand", "straw", "base", "foundation", "mix"]),
    ("Size and shape", ["cm", "inch", "door", "height", "diameter", "dome", "arch"]),
    ("Drying the oven and mending cracks", ["dry", "crack", "days", "small fire", "cure"]),
    ("Firing and telling the heat", ["fire", "hour", "temperature", "hot", "coals", "ash", "flour"]),
    ("Baking and fuel", ["bake", "bread", "loaves", "wood", "minutes"])], ["blue ox oven", "bayside oven", "cob oven", "brick oven"]),
("78-tar-and-pitch", "How do we make tar, pitch and turpentine from trees, and use them safely?", "T328", [
    ("Which trees and which wood", ["pine", "resin", "lightwood", "birch", "species", "longleaf"]),
    ("Tapping resin without killing the tree", ["cup", "gutter", "face", "chip", "streak", "diameter"]),
    ("Burning a tar kiln", ["kiln", "tar", "cords", "days", "barrel", "burn", "clay"]),
    ("Making pitch, rosin and turpentine", ["pitch", "rosin", "still", "turpentine", "boil", "temperature"]),
    ("Uses, yields and fire danger", ["yield", "gallons", "use", "preserv", "creosote", "fire"])], ["wood tar", "naval stores"]),
("79-shock-and-grief", "How do we help adults and children through shock, loss and grief?", "T623 T540 T428", [
    ("The first talk: what to say and what not to say", ["say", "do not", "calm", "listen", "contact", "introduce"]),
    ("Signs that someone needs more help", ["suicid", "danger", "signs", "refer", "disorient", "harm"]),
    ("Helping children by age", ["children", "age", "adolescent", "school-age", "play", "parents"]),
    ("Children who lost their parents", ["unaccompanied", "separated", "foster", "family", "tracing", "siblings"]),
    ("Death, burial and mourning", ["death", "grief", "funeral", "body", "ritual", "died"])], ["first aid mind", "children war"]),
("80-fair-rationing", "How do we ration food fairly for a whole town?", "T620 T618", [
    ("Counting people and issuing cards", ["census", "card", "register", "household", "enumerat", "ghost"]),
    ("Counting stocks and planning supply", ["stock", "inventory", "weeks", "supply", "reserve", "tons"]),
    ("Ration size, and extra for children, mothers and heavy workers", ["ounces", "oz", "calor", "worker", "children", "per head", "scale"]),
    ("Shops, weighing and checks", ["shop", "weigh", "inspector", "accounts", "dealer", "check"]),
    ("Cheating, complaints and trust", ["fraud", "false", "black market", "complaint", "penalt", "public"]),
    ("Kitchens and camp life", ["kitchen", "camp", "tent", "cook", "latrine", "queue"])], ["rationing", "baqubah", "point rationing"]),
("81-spacing-births", "How can couples space births when there are no clinics or factory supplies?", "T627 T679", [
    ("Why spacing matters", ["years", "spacing", "risk", "health", "mother", "age"]),
    ("Breastfeeding as protection: the exact conditions", ["breastfeed", "breast", "6 months", "monthly bleeding", "period"]),
    ("Fertile days: counting and mucus", ["mucus", "fertile", "days", "cycle", "rhythm", "temperature"]),
    ("Withdrawal and barriers, and how often they fail", ["withdrawal", "condom", "diaphragm", "sponge", "100", "percent", "effective"]),
    ("Dangerous methods and false beliefs", ["dangerous", "douche", "abortion", "myth", "never", "infection"])], ["women", "doctor", "midwives", "planning"]),
("82-tuberculosis-at-home", "How do we recognise tuberculosis and keep it from spreading when drugs run short?", "T631", [
    ("Signs in adults and children", ["cough", "weeks", "blood", "weight", "sweat", "sputum", "fever"]),
    ("Stopping spread: air, sunlight, coughing", ["ventilat", "window", "sunlight", "mask", "cover", "droplet", "separate"]),
    ("Sputum and cleaning", ["sputum", "spit", "burn", "boil", "cuspidor", "handkerchief"]),
    ("Drugs: complete courses and danger of stopping", ["isoniazid", "rifampi", "months", "stop", "resist", "ethambutol"]),
    ("Care without drugs: rest, food, air", ["rest", "food", "milk", "open air", "weight", "sleep"])], ["doctor", "tb", "tb 1908", "health worker", "women"]),
("83-crutches-and-wheelchairs", "How do we make crutches, walkers and wheelchairs that fit?", "T607 T545", [
    ("Crutches and canes: length and fit", ["crutch", "armpit", "elbow", "hand", "length", "measure"]),
    ("Walkers and parallel bars", ["walker", "parallel", "bars", "balance", "wheels"]),
    ("Wheelchairs and seats: sizes", ["wheelchair", "seat", "axle", "footrest", "width", "bicycle", "wood"]),
    ("Pressure sores", ["pressure sore", "cushion", "lift", "skin", "hours"]),
    ("Exercises that keep arms and legs usable", ["contracture", "stretch", "exercise", "straight", "splint"])], ["disabled"]),
("84-town-fire-watch", "How do we organise a fire watch and fight fires with buckets and hand pumps?", "T471", [
    ("Organising people, drills and alarms", ["drill", "alarm", "volunteer", "men", "watch", "station"]),
    ("Water: tanks, buckets and pumps", ["bucket", "gallons", "pump", "manual", "hose", "tank", "cistern"]),
    ("Going into smoke and rescue", ["smoke", "crawl", "floor", "ladder", "rescue", "stairs"]),
    ("Stopping spread between buildings", ["spread", "wind", "adjoining", "wall", "roof", "pull"]),
    ("Preventing fires", ["chimney", "lamp", "straw", "cause", "ashes", "stove"])], ["fire brigade", "fire 1876"]),
("85-grease-and-oil", "How do we make and test grease and oil for wheels and machines from fats and seeds?", "T330 T331 T334", [
    ("Rendering tallow and lard", ["tallow", "render", "lard", "melt", "water", "acid"]),
    ("Oils from seeds and animals", ["castor", "rape", "olive", "lard oil", "neatsfoot", "press"]),
    ("Grease and axle grease recipes", ["grease", "lime", "axle", "graphite", "soap", "rosin"]),
    ("Which oil for which machine", ["bearing", "speed", "cylinder", "steam", "heavy", "viscosity"]),
    ("Tests: thickness, acid, gumming, flash", ["test", "acid", "gum", "flash", "copper", "viscosity"])], ["grease", "oils"]),
("86-teaching-adults-to-read", "How do we teach adults to read and write with almost no materials?", "T442", [
    ("Finding out what a learner can already do", ["assess", "interview", "level", "placement", "literate"]),
    ("First lessons: from speech and stories to print", ["story", "experience", "dictat", "oral", "picture"]),
    ("Letters and sounds", ["phonic", "letter", "sound", "alphabet", "word"]),
    ("Writing", ["write", "copy", "journal", "form", "sign"]),
    ("Class size, timing and checking progress", ["class", "group", "hours", "weeks", "progress", "tutor"])], ["literacy"]),
]
