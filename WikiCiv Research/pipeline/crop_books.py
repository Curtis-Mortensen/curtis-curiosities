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
    "sweet_potato": [(C("854b1f80-3f41-4e86-bbab-36ba25bf9e82"), "Recommended Sweetpotato Farming Practices in Southeast Asia, CIP"), (C("c796e0e9-8110-45d6-bd05-21d7b4de4f2b"), "Training of trainers manual for orange-fleshed sweetpotato: planting to harvest, Africa"), (A("sweetpotatocultu00fitz"), "Sweet Potato Culture (USA, 1886)")],
    "yam": [(C("f6515ff9-ed86-4d79-9100-be97c180b0da"), "Seed yam production from minisetts: a training manual, IITA"), (A("YamsADescriptionOfTheirCultivationOnGuadalcanalInSolomonIslands"), "Yams: their cultivation on Guadalcanal, Solomon Islands (1974)"), (A("cultivationoftru1167youn"), "Cultivation of the true yams in the Gulf region (USA, 1923)")],
    "taro": [(C("6ec09d2c-3c78-47f8-a8ba-05f30c932616"), "Cocoyam farming systems in Nigeria, IITA")],
    "rye": [(A("CAT87205229"), "Growing rye (USA, 1959)"), (A("CAT31295408"), "Growing rye in the western half of the United States (1928)")],
}
