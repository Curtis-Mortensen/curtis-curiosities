# Why this file exists: it is the list of deep probes, written by the supervising model.
# Each probe names the assumption it tests. "arms" are the kinds of source that compete:
#   handbooks, old books, papers, reports, wikis, or a language code for papers in that language.
# "each" is how many documents every arm may read. "topics" link the probe to the topic tree.
# The key words after each part help the script find the right pages in long books.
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
]
