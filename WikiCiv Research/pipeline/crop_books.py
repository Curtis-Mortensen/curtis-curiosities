# Why this file exists: a field trial tells you which spacing won, but it takes the ordinary steps for
# granted. So every crop also gets one or two growing manuals, chosen by hand by the supervising model.
# crop_cards.py reads them next to the trials.
A = lambda name: f"https://archive.org/download/{name}/{name}_djvu.txt"
C = lambda item: f"https://cgspace.cgiar.org/server/api/core/items/{item}/bundles?embed=bitstreams"

FIELD_CROPS = (A("ERIC_ED241773"), "Traditional Field Crops, Peace Corps manual for small farms in the tropics (1981)")
BOOKS = {
    "rice": [(A("micro_IA41153448_0070"), "Rice Production: Training Manual and Field Guide to Small-Farm Irrigated Rice, Peace Corps (1982)")],
    "wheat": [(A("wheatgrowinginau00austrich"), "Wheat growing in Australia (1915)"), (A("americanwheatcul00toddrich"), "The American Wheat Culturist (1868)")],
    "maize": [FIELD_CROPS, (A("corncorngrowing00wall"), "Corn and Corn-Growing (USA, 1923)")],
    "sorghum": [FIELD_CROPS, (A("CAT88909013"), "Grain Sorghums: How to Grow Them (USA, 1920)")],
    "millet": [FIELD_CROPS],
    "barley": [(A("CAT87204960"), "Barley: Culture, Uses, and Varieties (USA, 1925)")],
    "potato": [(C("aa0edf0b-4305-49b5-ad8b-0304043b9b39"), "Model learning farm for potato producers: guide for farmer training, CIP (2018)"), (A("growingpotatoesi00piep"), "Growing Potatoes in Illinois (1930)")],
    "cassava": [(C("0e58b6b2-2012-406c-835f-5f7a97bc6563"), "Cassava system cropping guide, Africa")],
    "banana": [(A("bananaitscultiva00fawcuoft"), "The Banana: Its Cultivation, Distribution and Commercial Uses (1921)")],
    "bean": [FIELD_CROPS],
    "cowpea": [FIELD_CROPS, (C("c21dd8c6-8753-47dc-9db8-f8aed64819b7"), "Guide to cowpea production in West Africa, IITA")],
    "soybean": [(A("CAT10310637"), "Soybeans: Culture and Varieties (USA, 1927)"), (C("f6f198ba-12b2-4904-876e-124db69e2415"), "Soya and other leguminous crops, Agrodok")],
    "groundnut": [FIELD_CROPS, (A("CAT87204010"), "Peanut Growing (USA, 1931)")],
}
