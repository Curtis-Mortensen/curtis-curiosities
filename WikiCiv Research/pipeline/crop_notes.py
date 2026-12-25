# Why this file exists: field trials rarely mention the danger every local farmer already knows, such as
# bitter cassava. A larger AI model adds those here, and a list of units, to every crop card.
# The notes come from its general knowledge, NOT from a quoted source, and the cards say so.
# Run it as often as you like, after crop_cards.py: it needs no model, and old notes are replaced.
import re
from paths import INDEX

CROP_NOTES = {
    "taro": ["**Raw taro and cocoyam burn the mouth and throat** with tiny crystals. Cook corms and leaves until completely soft, and throw away the cooking water."],
    "yam": ["**Some yams, above all wild and bitter ones, are poisonous** until they are sliced, soaked in running water for days and cooked. Grow known food varieties and always cook them."],
    "sweet-potato": ["Do not eat or feed sweet potatoes that are mouldy or have black rot or weevil damage. They can hold a bitter poison that cooking does not destroy."],
    "rye": ["**Rye is the grain most often struck by ergot,** hard dark purple grains that cause cramps, madness and lost limbs. Never eat or feed grain that contains it. Clean seed, rotation and deep ploughing help."],
    "cassava": ["**Bitter cassava can paralyse or kill.** Peel it, grate it, let it ferment for 3 days or more, squeeze it dry and roast it. Or soak peeled roots in water for 3 to 5 days until soft, then dry and cook them. Boiling whole bitter roots is not enough. If you do not know the variety, treat it as bitter. See [card 64](../64-wild-and-bitter-food.md)."],
    "groundnut": ["**Mouldy groundnuts can carry aflatoxin, a poison that damages the liver.** Cooking does not destroy it. Dry the pods quickly after lifting, keep them dry, and throw out mouldy, shrivelled or discoloured nuts. Do not press them for food oil or feed them to animals. See [card 63](../63-mouldy-grain.md)."],
    "maize": ["**Mouldy maize can carry poisons that cooking does not destroy.** Dry it well, sort out mouldy grains and see [card 63](../63-mouldy-grain.md).", "People who live mostly on maize can get pellagra. Cooking the grain with lime or clean wood ash, and eating beans, helps prevent it. See [card 65](../65-missing-vitamins.md)."],
    "potato": ["Do not eat green, bitter or heavily sprouted potatoes, and do not feed the leaves to people. Cooking does not destroy the poison.", "Save seed only from healthy plants. Potatoes grown year after year from the same stock slowly fill with virus diseases."],
    "sorghum": ["**Young, wilted, frosted or drought-stunted sorghum plants can kill cattle, sheep and goats** with cyanide. Do not graze plants under about 60 cm, or new shoots after cutting. Sprouted sorghum seedlings are not safe to eat raw."],
    "bean": ["**Raw or half-cooked common beans, above all red kidney beans, make people violently ill.** Soak them for at least 5 hours, throw the water away, and boil hard for at least 10 minutes before simmering. A slow, cool pot is not enough."],
    "barley": ["Do not eat grain with hard, dark purple grains in it. That is ergot, and it is poisonous."],
    "wheat": ["Do not eat grain with hard, dark purple grains in it. That is ergot, and it is poisonous."],
    "rice": ["Standing water in rice fields can breed malaria mosquitoes and, in some regions, carry bilharzia worms and leptospirosis. Cover cuts, and use nets at night.", "Rice husks are not digestible, and people who live mostly on white rice can get beriberi. Eat it brown or parboiled when you can."],
    "millet": ["Pearl millet can carry ergot: sticky drops on the head, then dark grains. Do not eat those grains. People who live mostly on millet need iodine, because it can worsen goitre."],
    "soybean": ["Never eat soybeans raw. They need long boiling, or fermenting after boiling."],
    "apple": ["Fruit picked up from ground where animals grazed can carry germs. Wash it, and heat the juice."],
    "olive": ["Fresh olives are too bitter to eat and must be cured first. Lye used for curing burns skin and eyes."],
    "tomato": ["Tomato leaves and stems are poisonous. Home canning of tomatoes needs added acid: see [card 61](../61-canning-times-by-food.md)."],
}
# Old manuals and modern trials both use poisons. A note is added when the card names one.
POISON_NOTES = [
    (r"arsenate|arsenic|paris green|mercur", "**Do not use arsenic, lead or mercury sprays or seed dressings**, whatever an old manual says. They poison people and stay in the soil for generations."),
    (r"formal(in|dehyde)", "**Formalin (formaldehyde) is a strong poison.** Work outdoors, protect eyes and skin, and never eat or feed treated seed."),
    (r"carbon (bi|di)sul(ph|f)ide", "**Carbon disulphide explodes from a hot pipe or a spark and poisons the nerves.** Dry the grain well and use airtight containers instead."),
    (r"phosphine|phosphide", "**Phosphine gas and phosphide tablets kill people**, also in rooms next to the store. Never use them in or near a home. Airtight containers do the same job."),
    (r"bordeaux|copper sul", "Copper sulphate burns eyes and is poisonous to swallow. Do not mix or keep the spray in iron. Wash the crop, and do not spray near fish ponds."),
    (r"glyphosate|2,4-D|cypermethrin|carbofuran|paraquat|herbicide|insecticide|nematicide|chlorpyrifos|malathion|endosulfan", "Some trials used factory pesticides. This card is not a guide to using them safely, and most communities will have none. Look first for the weeding, rotation and clean-seed steps."),
]
# Many trials count in local land units. A reader far away needs them turned into hectares.
UNITS = [
    (r"kg/da\b|/da\b|decare", "1 decare (da) is 1,000 square metres, so 100 kg/da is 1 tonne per hectare."),
    (r"\brai\b", "1 Thai rai is 1,600 square metres, so 160 kg per rai is 1 tonne per hectare."),
    (r"\bdunum|\bdonum", "A dunum is 2,500 square metres in Iraq, but 1,000 in most neighbouring countries."),
    (r"\blbs?\b|pounds?\b|\bacres?\b", "1 acre is 0.4 hectare, and 1 pound per acre is about 1.1 kg per hectare."),
    (r"\bbushels?\b|\bbu\b", "1 US bushel is about 35 litres: roughly 27 kg of wheat, 25 kg of shelled maize or 20 kg of rice in the husk."),
    (r"\bquintals?\b|\bq/ha\b", "1 metric quintal is 100 kg."),
    (r"\bcentners?\b|\bs/ha\b|\bc/ha\b", "1 centner (also written s/ha or c/ha) is 100 kg in these sources."),
    (r"\bhm2\b|\bhm²", "1 hm² is 1 hectare."),
    (r"\bt/ha\b|kg/ha\b", "1 tonne per hectare is 100 grams per square metre."),
]
NOTES_TOP = "## Reviewer's safety notes\n\nFrom a larger AI model's general knowledge, not from a quoted source.\n\n"

def add_notes(name):
    path = INDEX / "cards" / "crops" / f"{name}.md"
    text = re.sub(r"## Units on this card\n.*?\n\n(?=## Sources)", "", path.read_text(), flags=re.S)
    text = re.sub(re.escape(NOTES_TOP) + r".*?\n\n(?=## Short answer)", "", text, flags=re.S)
    body = text.split("## Sources")[0]
    fits = lambda pairs: [line for pattern, line in pairs if re.search(pattern, body, re.I)]
    crop = next((c for c in CROP_NOTES if name.startswith(c + "-")), "")
    notes, units = CROP_NOTES.get(crop, []) + fits(POISON_NOTES), fits(UNITS)
    bullets = lambda lines: "\n".join(f"- {line}" for line in lines) + "\n\n"
    if notes:
        text = text.replace("## Short answer", NOTES_TOP + bullets(notes) + "## Short answer", 1)
    if units:
        text = text.replace("## Sources\n", "## Units on this card\n" + bullets(units) + "## Sources\n", 1)
    path.write_text(text)

CLIMATES = {"wet-tropics": "Wet tropics", "seasonal-tropics": "Tropics with a dry season", "dry": "Dry", "mild": "Mild winters", "cold": "Cold winters", "highland": "Tropical highland"}

def write_list(names):
    """One table that shows which crop has a card in which climate."""
    split = {n: next((n.removesuffix("-" + c), c) for c in CLIMATES if n.endswith("-" + c)) for n in names}
    cell = lambda crop, c: f"[card](cards/crops/{crop}-{c}.md)" if f"{crop}-{c}" in names else "-"
    rows = "\n".join(f"| {crop.replace('-', ' ').capitalize()} | " + " | ".join(cell(crop, c) for c in CLIMATES) + " |" for crop in sorted({crop for crop, _ in split.values()}))
    (INDEX / "crop-cards.md").write_text(f"""# Crop cards by climate

{len(names)} cards, each for one crop in one climate: when to sow, spacing, manure, water, weeds and pests, harvest, storage, and the yields that trials measured. A dash means we found too few papers that a script can open.

**A trial shows what worked in one place and season.** Try a small plot before you trust a harvest to it. Each card names the place behind every number. Many trials used factory fertilizer or sprays, so expect less without them. A small AI model wrote the cards, two checks compared them with their sources, and no farmer or agronomist has read them.

| Crop | {" | ".join(CLIMATES.values())} |
|---|{"---|" * len(CLIMATES)}
{rows}

Made by `pipeline/crop_shelves.py`, `crop_cards.py` and `crop_notes.py`.
""")

if __name__ == "__main__":
    for path in sorted((INDEX / "cards" / "crops").glob("*.md")):
        add_notes(path.stem)
    write_list([path.stem for path in sorted((INDEX / "cards" / "crops").glob("*.md"))])
