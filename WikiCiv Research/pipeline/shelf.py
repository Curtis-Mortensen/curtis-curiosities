# Why this file exists: a hand-picked shelf of handbooks for round 2. A person-style choice beats
# a search engine here: these are known, practical books, and finding them this way is free.
# gather.py downloads them. Three kinds of entry:
#   "who:10665/42564"  a document in the World Health Organization library, by its number
#   "book:20282"       an old, copyright-free book at Project Gutenberg, by its number
#   "https://... | Title"  a direct address and its title, mostly U.S. Bureau of Standards guides
NBS = "https://nvlpubs.nist.gov/nistpubs/Legacy/"
SHELF = {
    "08-safe-water": ["https://cdn.who.int/media/docs/default-source/wash-documents/hwt-after-emergencies.pdf?sfvrsn=f28f139a_4 | WHO: Household water treatment after emergencies", "who:10665/38974", "who:10665/205188", "who:10665/42796"],
    "13-toilets-and-cholera": ["who:10665/39313", "who:10665/43017", "who:10665/78265", "who:10665/65012"],
    "14-wounds-and-childbirth": ["who:10665/255760", "who:10665/42564", "who:10665/107481", "who:10665/65012", "who:10665/38534"],
    "11-storing-food": ["book:59977", "book:66136"],
    "21-feeding-people": ["who:10665/42085", "who:10665/66962", "who:10665/66704", "who:10665/66139", "who:10665/41999"],
    "01-scrap-alloy": [NBS + "circ/nbscircular101.pdf | Physical Properties of Materials (Bureau of Standards Circular 101)", NBS + "circ/nbscircular76.pdf | Aluminum and Its Light Alloys (Bureau of Standards Circular 76)", "book:75326", NBS + "MONO/nbsmonograph88.pdf | Heat Treatment and Properties of Iron and Steel (NBS Monograph 88)"],
    "15-soil-fertility": ["book:23682", "book:4525"],
    "09-local-medicines": ["who:10665/332005", "who:10665/60981", "who:10665/41999", "who:10665/67840"],
    "16-charcoal-and-heat": ["book:69488", "book:20282"],
    "17-steel-tools": [NBS + "MONO/nbsmonograph88.pdf | Heat Treatment and Properties of Iron and Steel (NBS Monograph 88)", "book:20282", "book:75326", "book:69488", "book:39791"],
    "18-small-boilers": ["book:22657", "book:53139", "book:47762", "book:24441"],
    "20-lime-and-cement": [NBS + "circ/nbscircular30.pdf | Lime: Its Properties and Uses (Bureau of Standards Circular 30)", NBS + "circ/nbscircular337.pdf | Manufacture of Lime (Bureau of Standards Circular 337)"],
    "19-water-power": ["book:62117", "book:27257"],
}
