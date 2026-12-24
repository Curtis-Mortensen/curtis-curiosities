# Why this file exists: the reviewer's red pen. After Haiku wrote the cards, a larger AI model
# read all of them and made the changes below. They are kept here, in the open, so anyone can
# see what was changed by the reviewer and what came from Haiku. finish_cards.py applies them.
EPA = "https://www.epa.gov/sites/default/files/2017-09/documents/emergency_disinfection_of_drinking_water_sept2017.pdf"
TN5 = "https://cdn.who.int/media/docs/default-source/wash-documents/who-tn-05-emergency-treatment-of-drinking-water-at-the-point-of-use.pdf?sfvrsn=99f943f6_4"
RUB = "https://www.who.int/docs/default-source/documents/guidelines/guide-to-local-production.pdf"
ROOTS = "https://www.fao.org/4/t0207e/T0207E04.htm"

# Facts the reviewer found by hand. (card, fact number, address, claim, exact quote, limits)
# Numbers from F901 up are the reviewer's. Code still checks every quote against the document.
FACTS = [
    ("08", "F901", EPA, "Add 2 drops of 6% or 8.25% bleach to 1 quart or litre of water.", "1 quart/liter 2 drops 2 drops", "clear water; plain unscented bleach"),
    ("08", "F902", EPA, "Add five drops of 2% tincture of iodine to each quart or litre of water.", "Add five drops of 2% tincture of iodine to each quart or liter of water", "clear water; double for cloudy or coloured water"),
    ("08", "F903", EPA, "If the water is cloudy or coloured, add 10 drops of iodine, stir and wait at least 30 minutes.", "add 10 drops of iodine. Stir and let the water stand for at least 30 minutes before use", "2% tincture of iodine, per quart or litre"),
    ("08", "F904", TN5, "In areas near the equator, 24 hours is likely sufficient on a sunny day, or 48 hours for a cloudy day.", "In areas near the equator, on a sunny day 24 hours is likely sufficient or 48 hours for a cloudy day", "clear water in one- or two-litre transparent containers; near the equator; time varies with sun, container and water"),
    ("09", "F901", RUB, "For 10 litres of Formulation 2, use 7515 ml isopropyl alcohol 99.8%, 417 ml hydrogen peroxide 3% and 145 ml glycerol 98%.", "7515 ml • Hydrogen peroxide 3%: 417 ml • Hydrogen peroxide 3%: 417 ml • Glycerol 98%: 145 ml • Glycerol 98%: 145 ml", "10-litre batch"),
    ("09", "F902", RUB, "Top up to the 10-litre mark with sterile distilled or cold boiled water.", "topped up to the 10-litre mark with sterile distilled or cold boiled water", "10-litre batch of either formulation"),
    ("09", "F903", RUB, "Keep the filled bottles in quarantine for 72 hours before use, so spores can be destroyed.", "in quarantine for 72 hours before use", "both formulations"),
    ("09", "F904", RUB, "Ethanol 80% and isopropyl alcohol 75% have flash points of 17.5 C and 19 C, so they can catch fire at room temperature.", "The flash points of ethanol 80% (v/v) and isopropyl alcohol 75% (v/v) are 17.5°C and 19°C", "finished hand rub"),
    ("09", "F905", RUB, "Open flames and smoking must be strictly prohibited where hand rub is made and stored.", "Open flames and smoking must be strictly prohibited", "production and storage areas"),
    ("13", "F901", "https://iris.who.int/handle/10665/43017", "For a 0.5% chlorine solution, add 1 litre of household bleach (5% active chlorine) to 9 litres of water.", "Household bleach Add 1 litre of bleach", "household bleach with 5% active chlorine, for excreta, cadavers and body fluids; the next lines read '(5% active chlorine) to 9 litres of water (1:10 solution)'"),
    ("18", "F901", "https://www.gutenberg.org/ebooks/53139", "When the water has fallen too low: draw the fires; if too hot to draw, check them with fresh coal, damp ashes, clinkers or soil; open the furnace doors and close the ash-pit doors; do not lower the pressure by feeding in water or suddenly blowing off steam; do not touch the safety valve; leave a working feed and an open throttle as they are for a short time.",
     "fail to draw the fires _when there is danger_ from the water having fallen too low. 29. =_Don’t_= fail to check the fire—if too hot to draw, do it with fresh coal, damp ashes, clinkers or soil; _and_ 30. =_Don’t_= fail to open the doors of the furnace and close the ash-pit doors at the time the fire is checked—_and_ 31. =_Don’t_= decrease the steam pressure by feeding in water or suddenly blowing off steam, _and_ 32. =_Don’t_= touch the safety-valve, even if it be opened or closed, _and_ 33. =_Don’t_= change the feed apparatus if it is working, or the throttle-valve be open; let them both remain as they are for a short time", "boiler whose water has fallen too low"),
    ("21", "F901", ROOTS, "Potato gives about 54 thousand kcal and 1.5 kg of edible protein per hectare per day over 130 days.", "Potato | 130 | 18 | 54 | 1.5", "average yields in developing countries, 1981-83; columns are days, dry matter, thousand kcal, kg protein"),
    ("21", "F902", ROOTS, "Wheat gives about 40 thousand kcal and 1.6 kg of edible protein per hectare per day over 115 days.", "Wheat | 115 | 14 | 40 | 1.6", "average yields in developing countries, 1981-83; columns are days, dry matter, thousand kcal, kg protein"),
    ("21", "F903", ROOTS, "Lentil gives about 23 thousand kcal and 1.6 kg of edible protein per hectare per day over 105 days.", "Lentil | 105 | 6 | 23 | 1.6", "average yields in developing countries, 1981-83; columns are days, dry matter, thousand kcal, kg protein"),
    ("02", "F901", "https://www.osti.gov/servlets/purl/1724208", "Before welding or cutting barrels or tanks, clean them thoroughly to remove materials that could cause fire, explosion or toxic release when heated.", "such as barrels or tanks, have been thoroughly cleaned to remove materials, that when heated, may cause fire, explosion, or release of toxic materials", "containers that are to be welded or cut"),
    ("02", "F902", "https://www.osti.gov/servlets/purl/1724208", "Construction rules also allow barrels or tanks to be filled with water instead of cleaning them.", "Construction regulations also allow barrels or tanks to be filled with water as an alternative to cleaning", "US construction rules, as noted in a laboratory hot work checklist"),
]

# Changes to the cards. Each is (how the old line begins, new text). The old line is replaced.
# If the new text starts with "+", it is added after the old line instead.
EDITS = {
"08": [
    ("- Free chlorine at a few mg/l", "+- **Bleach dose for clear water:** 2 drops of plain household bleach (6% or 8.25%) per litre. Double it if the water is cloudy, coloured or very cold. Stir and wait 30 minutes; it should smell slightly of chlorine. If not, repeat the dose and wait 15 more minutes [F901, F155, F159]."),
    ("- Boil at a rolling boil", "- Boil at a rolling boil for at least 1 minute, or 3 minutes at high altitude [F150]. The source says \"5,000 feet (1,000 meters)\", which do not match (5,000 ft is about 1,500 m). Reviewer's advice: to be safe, use 3 minutes above 1,000 m."),
    ("## Bleach or chlorine dose", """+
| Water | 6% bleach | 8.25% bleach | Facts |
|---|---|---|---|
| 1 litre or quart | 2 drops | 2 drops | [F901] |
| 1 US gallon (3.8 litres) | 8 drops | 6 drops | [F154] |

No bleach? Use 5 drops of 2% tincture of iodine per litre, or 10 drops if the water is cloudy or coloured, and wait at least 30 minutes [F902, F903].

To make a 1% chlorine stock solution:

| Bleach strength | Amount | Facts |"""),
    ("1. Bring to a rolling boil", "1. Bring to a rolling boil for at least 1 minute, or 3 minutes at high altitude (reviewer's advice: above 1,000 m) [F150]. Boiling is less reliable at high altitudes [F98, F103]."),
    ("5. Clean the bottle", "+6. SODIS time: for clear water in 1-2 litre transparent containers near the equator, 24 hours is likely enough on a sunny day, or 48 hours on a cloudy day. Time varies with sun, container and water [F904]."),
    ("- How much bleach or chlorine to add", None),
    ("- How well chlorine works", None),
    ("- How long to leave SODIS", "- How long SODIS takes far from the equator or in winter."),
],
"09": [
    ("- **Oral rehydration salts (ORS)**", "+- **No ORS packets?** Stir one level teaspoon of salt (3 g) and 18 g of common sugar into 1 litre of safe water. It is effective but not generally recommended because the recipe is often forgotten and too little may be given. Measure carefully [F134]."),
    ("## Dangers", "+\n- Avoid sugar-sweetened drinks during diarrhoea, such as fizzy drinks, commercial fruit juice and sweetened tea. They can make the diarrhoea worse and cause too much sodium in the blood [F136].\n- Hand rub catches fire easily: its flash point is about 17–19 °C, below normal room temperature. Allow no flames or smoking where it is made or stored [F904, F905]."),
    ("## Home sugar-salt drink", """+
**The home drink:** 1 litre of safe water, 3 g table salt (one level teaspoon) and 18 g common sugar. Effective, but not generally recommended because recipes get forgotten or too little is given [F134].

**How much to give after each loose stool:**

| Age | Amount | Facts |
|---|---|---|
| Under 2 years | 50–100 ml | [F138] |
| 2 up to 10 years | 100–200 ml | [F139] |
| Everyone | As much as they want until the diarrhoea stops | [F137] |

Keep feeding, and never stop breastfeeding [F143, F144].

**Rice-based ORS (used in clinical studies, needs the ORS salts):**
"""),
    ("| Formulation I, 1000 ml", None),
    ("| Formulation 1, 10-litre batch", "| Formulation 1, 10 litres | 8333 ml ethanol 96%, 417 ml hydrogen peroxide 3%, 145 ml glycerol 98% | [F82, F145] |"),
    ("| Formulation II, 1000 ml", "| Formulation 2, 10 litres | 7515 ml isopropyl alcohol 99.8%, 417 ml hydrogen peroxide 3%, 145 ml glycerol 98% | [F901] |"),
    ("1. Use pharmacopoeial-quality", "+2. Top up to the 10-litre mark with sterile distilled or cold boiled water [F902].\n3. Bottle it, then keep the bottles for 72 hours before use [F903]."),
    ("- For acute heart attack", None),
    ("- Amounts for a home ORS", None),
    ("- The ethanol quantity", None),
],
"13": [
    ("- Rub soapy hands and forearms for at least", "- Rub soapy hands and forearms for at least 10 seconds [F32]. Disinfect gloved hands, skin, floors and bedding with a 0.05% chlorine solution: 100 ml of household bleach (5% active chlorine) in 9.9 litres of water [F64]."),
    ("## Handwashing when soap is scarce", """+
- No soap: water alone is better than not washing at all, though it does not reach the effectiveness threshold [F69].
- Ash, soil and sand are less effective than soap [F71]. Use them only as a last resort in a health emergency with heightened infection risk, when there is no access to soap and water or alcohol rub [F72]. Stored ash can become contaminated [F70].
- Do not dry hands on your clothes [F77]."""),
    ("Disinfecting:", """
Chlorine solutions from household bleach (5% active chlorine):

| Strength | Use | Mix | Facts |
|---|---|---|---|
| 0.5% | Excreta, bodies of the dead, body fluids | 1 litre bleach + 9 litres water | [F901] |
| 0.05% | Gloved hands, skin, floors, clothing, bedding | 100 ml bleach + 9.9 litres water | [F64] |
| 1% stock | For disinfecting water in measured doses. See the safe water card | 200 ml bleach made up to 1 litre | [F58] |

Disinfecting:"""),
    ("- How to make the 0.5%", None),
    ("- How to clean hands when", None),
],
"14": [
    ("## Cleaning and dressing a wound", """+
**Dirty wound, first treatment:**

1. Scrub the skin around it with soap. Flush the wound with saline. Put antiseptic on the skin, not inside the wound [F66].
2. Cut away dead tissue. It does not bleed when cut, and dead muscle is dark, soft and does not contract when pinched [F67]. Remove only a very thin margin of skin [F68].
3. Repeat the cutting and flushing until the wound is completely clean [F69].
4. Leave it open, pack it lightly with damp saline gauze and cover with a dry dressing. Change daily, or sooner if the outer dressing gets damp [F70].
5. A clean-contaminated wound: irrigate it, pack it open with damp saline gauze, then close it with sutures at 2 days (delayed primary closure) [F65].

**Later care:**
"""),
    ("- Tetanus: always give", """- Tetanus first signs: stiffness and pain in the jaw (lockjaw), neck, shoulders or belly [F78]. Touch, loud noise and bright light set off spasms [F79]. It usually starts 3 to 21 days after the wound, about 7 on average [F76]. Even trivial wounds have caused it [F90].
- Tetanus care: Clean the wound [F81]. If available, give tetanus immunoglobulin 500 units and tetanus vaccine at a separate site [F82, F83], and metronidazole 500 mg every six hours for adults [F84].
- Always give tetanus toxoid for facial wounds [F62]."""),
    ("- Signs of tetanus, and treatment", "- Tetanus spasm drugs and breathing support, which need trained staff."),
    ("| Boiling, no autoclave", "| Boiling, no autoclave or steam sterilizer (to kill viral haemorrhagic fever viruses, such as Ebola) | 20 min for heat-resistant items | [F45] |"),
    ("- Autoclave instruments at", "- Autoclave instruments at 121°C–132°C for 20 minutes, or 30 minutes for wrapped packs, after cleaning them first [F19]. With no autoclave or steam sterilizer, boil heat-resistant items for 20 minutes to kill VHF viruses such as Ebola [F45]. Boiling is not reliable sterilization [F20]."),
],
"18": [
    ("## Short answer", """+- **If the water is too low, do not add water and do not touch the safety valve.** Draw the fire. If it is too hot to draw, smother it with fresh coal, damp ashes, clinkers or soil. Open the furnace doors and close the ash-pit doors. Do not blow off steam suddenly. If the feed is already working, or the throttle is open, leave it as it is for a short time [F901]."""),
    ("## Wall thickness formula", "+\n**Reviewer's note: these are rules from books printed around 1890 to 1920. Modern codes are stricter. Use them to understand a boiler, not to certify one.**\n"),
    ("- Tubular boiler safe working pressure", "+- Reviewer's note, not from a source: that formula does not allow for weak seams: a riveted seam is weaker than the plate, and old, thin or unknown steel is weaker still. Treat its answer as an upper limit."),
    ("- Whether a cold-water test", "- The right water temperature for a pressure test. The books say warm water, never steam."),
],
"21": [
    ("## Short answer", "+- **Best food per hectare among these seven crops:** sweet potato (about 70 thousand kcal per hectare per day), potato (54) and paddy rice (49) beat wheat (40) and cassava (27). Groundnut in shell, wheat, lentil and potato give the most protein among them [F72, F901, F71, F902, F73, F74, F903]."),
    ("## Food energy per hectare", """+
Average yields in developing countries, 1981–83, per hectare per day of growth. Your own yields may rank differently:

| Crop | Growing days | Food energy (thousand kcal) | Protein (kg) | Facts |
|---|---|---|---|---|
| Sweet potato | 180 | 70 | 1.0 | [F72] |
| Potato | 130 | 54 | 1.5 | [F901] |
| Rice (paddy) | 145 | 49 | 0.9 | [F71] |
| Wheat | 115 | 40 | 1.6 | [F902] |
| Groundnut in shell | 115 | 36 | 1.7 | [F74] |
| Cassava | 272 | 27 | 0.1 | [F73] |
| Lentil | 105 | 23 | 1.6 | [F903] |
"""),
    ("3. If the child is conscious", "3. For low blood sugar in a severely malnourished child: if the child is conscious or can be roused and can drink, give 50 ml of 10% glucose or sucrose, or F-75 diet by mouth, whichever is available most quickly [F54]."),
    ("8. Do not use diuretics", "+\nF-75 volumes to reach 100 kcal per kg per day:\n\n| Child's weight | Every 2 hours | Every 3 hours | Every 4 hours | Facts |"),
    ("- Which crops feed the most", None),
    ("- Energy per hectare for", "- Energy per hectare for maize and beans."),
],
"02": [
    ("- **Never put holes in a fuel tank", "- **Never cut or weld a closed drum, barrel or tank as you find it.** Clean it thoroughly first, so nothing is left that could burn, explode or give off poison when heated [F901]. US construction rules also allow filling it with water instead [F902]. Never put holes in a fuel tank to drain it [F50]."),
    ("## Closed containers", "+\n- A barrel or tank that is or was storing flammables or combustibles must be identified as a hazardous location before hot work begins [F57].\n- Before cutting, clean it thoroughly. Under US construction rules, filling it with water is an allowed alternative [F901, F902].\n- Keep a fire watch for 30 minutes after hot work ends [F58]. During the work, have fire extinguishers within 30 feet [F60].\n- Never enter a tank after someone found unconscious in it without breathing equipment and a helper [F76]."),
    ("| Wheel weights | Remove", "+| Zinc, and galvanized (zinc-coated) steel | Do not heat past zinc's melting point: the fumes are very poisonous | [F78] |\n| Brass and bronze | White smoke means zinc is burning off. Take the heat away at once | [F79] |\n| Lead and its compounds | Poisonous when they get into the body | [F82] |"),
    ("5. Lead-acid batteries may keep", "+\n**Old transformers and large capacitors (PCB oil):**\n- Never burn or strongly heat them. PCBs then give off very toxic fumes and can form highly toxic dibenzofurans [F86, F87].\n- Soot from such a fire is also poisonous. Do not touch, swallow or breathe it [F88, F89].\n- Leaking: put the rest in a clean, empty, labelled drum with a tight lid. Sweep up spills with sawdust, sand or earth (moisten first if powder) [F91, F92].\n- Store them locked, ventilated, and away from children, food and animal feed [F93].\n\n**Asbestos:**\n- Old asbestos left in a building can deteriorate over time and create exposure [F100]."),
    ("- Which items besides", "- How to clean each kind of container well enough to cut it safely."),
    ("- Handling rules for cadmium", "- Handling rules for cadmium and beryllium scrap."),
    ("- Handling rules for capacitors", "- How to remove asbestos safely, and the danger of wet or hollow scrap in a furnace."),
],
"11": [
    ("- Dry grain to about 6", "- Dry maize, wheat, sorghum, millet and rice to 13% moisture, paddy to 14%, beans and cowpeas to 15%, and groundnuts to 7% [F60, F61, F62, F63]. For paddy stored over six months, go below 12% [F33]."),
    ("| Grain in general", "| Maize, wheat, sorghum, millet, rice | 13% | [F60, F61, F62, F63] |\n| Beans, cowpeas | 15% | [F60] |\n| Groundnuts | 7% | [F61] |"),
    ("Pickling:", "Fish:\n\n1. Dry small fish whole. Split medium and large fish lengthwise [F70].\n2. Add salt to sea-water until the fish start to float. Leave the cleaned fish in it for 2 to 6 hours, longer for longer storage [F71].\n3. Dry in a sunny, windy place on wire mesh or hung up, for 3 to 5 days [F73].\n4. Store in clean, dry plastic containers or tightly wrapped dry banana leaves [F75].\n\nPickling:"),
    ("- Safe storage moisture levels", None),
    ("- How to preserve meat or fish", "- How to preserve meat by salting."),
],
"05": [
    ("## Telling soil type and drainage by hand", """+
**Ball and ribbon test:**

1. Wet a handful (about 25 g) and knead it until it moulds. Add dry soil if too wet, or water if too dry [F157].
2. Roll a ball about 3 cm across [F158]. Then squeeze it between thumb and finger to try to form a ribbon [F160].

| What happens | Soil | Facts |
|---|---|---|
| Will not form a ball | Sandy | [F159] |
| Forms a ball but no ribbon | Loamy sand | [F160] |
| Ribbon breaks at 2.5 cm or less | Loam | [F161] |
| Ribbon grows longer than 5 cm | Clayey | [F162] |
"""),
    ("Buffer-test results", "+\n| Test | Lime as CaCO3 (tonnes per hectare) | Facts |"),
    ("- **Potassium:**", "- **Potassium:** No hand test was found in these sources. The laboratory way extracts it with neutral 1 M ammonium acetate and reads it on a flame photometer [F38, F97]. In cereals, brown dead edges on older leaves and a wilted plant point to a shortage [F116]."),
    ("- A hand method for potassium", "- A hand method for potassium."),
],
"15": [
    ("- Grind it so at least 90%", "- Grind it so at least 90% passes a sieve with 10,000 openings to the square inch, which is 100 each way [F24]."),
    ("## Phosphorus and potassium from bones", "+\n- Raw bone: about 4% nitrogen and 20–25% phosphoric acid [F99]. Steamed bone: as little as 1% nitrogen, up to 30% phosphoric acid [F101].\n- Clean, dry, unleached hardwood ash: about 4% potash [F96]. With no lab analysis, estimate its lime value on no more than 30–40% carbonate of lime [F97]."),
    ("- How to use bone meal", "- How much bone meal or wood ash to spread per acre."),
],
"03": [("| Urban, if beet and spinach excluded", "+\nHow many people city plots could feed in Palmerston North, New Zealand (about 91,800 people):\n\n| Scenario | Crops and land | People fed | Facts |")],
"04": [
    ("Transfer factors (dimensionless)", "+\n| Crop | Soil | Caesium-134/137 | Strontium-89/90 | Facts |"),
    ("SPADE model, 30", "+\n| Crop | Harvested after (days) | Year 1 | Year 2 | Year 3 | Facts |"),
],
"10": [
    ("## Dangers", """+
**Our own test for New Zealand.** A free crop model (WOFOST) was run with weather records for 19 irrigated wheat trials and compared with the real harvests. The trials averaged 12.5 t/ha. The model missed by about 2.6 t/ha (21%). Simply guessing the average of the other trials missed by only 1.9 t/ha (15%). The model was not tuned for New Zealand, and this covers three seasons of one crop. Until it is tuned, trust local trial records over the model. Numbers: [nz-model-test.csv](../nz-model-test.csv).

"""),
],
}
