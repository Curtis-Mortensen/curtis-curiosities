# Why this file exists: after reading every card, a reviewer noticed answers that were missing
# even though a good book had them. Each line below is one such gap: which card, which part of it,
# which document, the words that sit near the answer, and what to look for there.
# fill_gaps.py does the work. Documents are written the same way as in shelf.py.
FAO = "https://www.fao.org/"
GAPS = [
    ("08", 1, "https://www.epa.gov/sites/default/files/2017-09/documents/emergency_disinfection_of_drinking_water_sept2017.pdf | EPA: Emergency Disinfection of Drinking Water (Sept 2017)", r"drops", "How many drops of household bleach, iodine or how much calcium hypochlorite go in a given amount of water?"),
    ("08", 2, "https://cdn.who.int/media/docs/default-source/wash-documents/who-tn-05-emergency-treatment-of-drinking-water-at-the-point-of-use.pdf?sfvrsn=99f943f6_4 | WHO/WEDC Technical Note 5: Emergency treatment of drinking water at the point of use", r"solar disinfection|sunny day|exposed? .{0,30}sun", "How long must bottles of water lie in the sun to be safe, on sunny and on cloudy days?"),
    ("09", 1, "who:10665/43209", r"level teaspoon|commercial carbonated|should be avoided during", "What is the home-made salt and sugar drink for diarrhoea, how good is it, and which drinks are harmful?"),
    ("09", 2, "https://www.who.int/docs/default-source/documents/guidelines/guide-to-local-production.pdf | WHO: Guide to Local Production: WHO-recommended Handrub Formulations", r"8333|72 hours|flammab|flash point", "What are the full 10-litre recipes for the two hand rubs, the waiting time before use, and the fire dangers?"),
    ("13", 3, "who:10665/43017", r"stock solution|calcium hypochlorite|chlorinated lime", "How are the 1% stock solution and the 0.5% (strong) chlorine solution made from each chlorine product, and what is each used for?"),
    ("13", 2, "who:10665/383649", r"sand, soil or|water alone|less effective and do not", "What should people use to wash hands when there is no soap, and what are the risks of ash, soil or sand?"),
    ("14", 1, "who:10665/42564", r"wound toilet|irrigate wounds|irrigate clean|older than 6 hours", "How is a dirty or older wound washed, cleaned of dead tissue, packed, and closed later?"),
    ("14", 5, "who:10665/70219", r"trismus|metronidazole|incubation|quiet", "What are the signs of tetanus, how soon do they come, and how is it treated?"),
    ("18", 5, "book:53139", r"draw the fires _when|foaming it is imperative", "What must a boiler attendant do, and never do, when the water has fallen too low?"),
    ("21", 2, "https://www.fao.org/4/t0207e/T0207E04.htm | FAO: Roots, tubers, plantains and bananas in human nutrition, chapter 4", r"TABLE 4\.1", "How much food energy and protein does each crop give per hectare per day, and how long does it grow?"),
    ("02", 2, "https://www.osti.gov/servlets/purl/1724208 | Sandia National Laboratories: Hot Work Permit Process", r"drums|containers|barrels", "What must be done before cutting or welding on drums, tanks, barrels, pipes or other closed containers?"),
    ("02", 2, "https://www.epa.gov/sites/default/files/2016-03/documents/epa-vessel-safety-manual-2012.pdf | EPA Vessel Safety Manual (2012)", r"hot work|welding", "What must be done before cutting or welding on tanks and closed containers?"),
    ("02", 3, "book:7969", r"poisonous fumes|poisonous", "Which metals give off poisonous fumes when heated or melted?"),
    ("02", 4, "who:10665/39892", r"soot|capacitor|gloves|disposal", "What happens when old electrical capacitors or transformers holding PCB oil burn or leak, and how should they be handled?"),
    ("02", 4, "who:10665/42104", r"asbestos.{0,60}(cutting|removal|wet|demolition)|protective equipment", "What makes asbestos dangerous in salvage and demolition, and how is exposure avoided?"),
    ("11", 1, FAO + "4/x5065e/x5065e04.htm | FAO: Manual of the prevention of post-harvest grain losses, the fundamentals of storage", r"safe moisture", "What is the safe storage moisture for maize, wheat, sorghum, beans and other crops?"),
    ("11", 5, "https://openknowledge.fao.org/server/api/core/bitstreams/ab807772-086a-448c-bde4-efdd671aaa12/content/x5425e0h.htm | FAO: Fish leaflet, preserving by salting and drying", r"salt", "How is fish salted and dried: how much salt, how long, how dry, how stored?"),
    ("05", 5, FAO + "fileadmin/user_upload/GSP/GSDP/Field_exercises/New_format_EN/P01b-Texture-Ribbon-EN.pdf | FAO Global Soil Doctors: Texture by ribbon", r"ribbon", "How is soil type judged by squeezing it into a ball and a ribbon, and which ribbon length means which soil?"),
    ("15", 4, "book:23682", r"hard-wood ashes|bone.meal|ground bone", "How are wood ashes and bones used on fields, how much, and what do they contain?"),
]
