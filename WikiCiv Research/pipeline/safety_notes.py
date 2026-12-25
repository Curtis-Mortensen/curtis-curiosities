# Why this file exists: Haiku may only write what its sources say. When every source forgets a danger,
# the card forgets it too. Here a larger AI model, after reading the test cards with danger in mind,
# adds the warnings it found missing. They come from its general knowledge, NOT from a quoted source,
# so each card shows them in their own box with that label.
# Run it after probe_card.py. Running it twice is fine: the old box is replaced.
import re
from paths import INDEX

NOTES = {
"22": ["Never heat, weld or melt galvanized (zinc-coated) or cadmium-plated metal in a closed place. The white zinc smoke causes fever, and cadmium fumes can kill.",
       "Sealed parts such as shock absorbers, gas struts and closed tubes can burst when heated or cut.",
       "Lead dust and lead smoke poison slowly. Keep that work away from food and children, and wash afterwards.",
       "Do not grind aluminium or magnesium on the wheel you use for steel: the dust can clog the wheel or catch fire. Always wear eye protection at a grinder."],
"23": ["Formaldehyde is a strong poison and irritant. Work outdoors, protect eyes and skin, and never eat or feed treated seed.",
       "Ergot (hard purple-black grains, most often in rye) is poisonous to people and animals. Do not eat or mill grain that contains it.",
       "This card had poor sources. Card 47 answers the same question better."],
# Card 45 repeats card 24, so it gets the same notes (set below the list).
"24": ["The sources disagree about altitude. When two rules differ, use the longer time or the higher pressure.",
       "Discard any jar that bulges, leaks, spurts or smells wrong. Boiling is an extra safeguard for jars that look right. It does not rescue spoiled food.",
       "Some old bulletins gave boiling-water times for beans, corn and meat. Those times can leave botulism spores alive."],
"25": ["In earthquake country, height divided by thickness of 18 is far too slender for plain earth walls. Common guidance for such areas is about 8 or less, one storey, a light roof, small openings and reinforcement.",
       "Freshly built or soaked earth walls can fall without warning. Prop them and keep people from the foot."],
"26": ["Raw or undercooked kidney beans are poisonous. Soak them, throw the water away, and boil hard for at least 10 minutes (30 is safer). A slow cooker alone is not hot enough.",
       "Phostoxin gives off phosphine gas, which kills people. It is only for trained users, never in or beside a home. Benomyl has been withdrawn in many countries.",
       "Never eat seed that has been treated with chemicals."],
"27": ["No simple water test proves that water is safe. If in doubt, treat it, whatever the test says. No test here detects chemicals such as arsenic."],
"28": ["Boiling oil over an open fire can ignite or boil over, above all when damp wood goes in. Work outdoors, heat gently, have a lid ready, and never use water on an oil fire. Used engine oil is also harmful to skin and lungs.",
       "This card had the wrong sources and mostly covers bearings. Card 46 answers the wheel question much better."],
"30": ["Many of these sources are about 100 years old. The rule against cold water for a hot horse is one example: modern practice is to offer water in small, frequent amounts and to cool an overheated horse with plenty of water on its skin.",
       "Strapping up or throwing down a horse that refuses work can injure horse and handler. Look for pain or a badly fitting harness first."],
"31": ["The voltage, current and cable limits come from the manual of one controller. Use the limits printed on your own equipment.",
       "Solar panels make power whenever there is light, and direct current makes long arcs. Cover the panels before working on the wires. Lead-acid batteries give off explosive hydrogen, so ventilate them."],
"32": ["Smell gas? Leave, touch no switches, and shut the gas off from outside if you can. Aftershocks can bring down a building that looked safe an hour ago.",
       "Disturbing old insulation, ceiling texture or cement sheet can release asbestos. Keep it wet and unbroken, and leave it alone if possible.",
       "These checks tell you when to stay out. Passing them does not prove a building is safe."],
"33": ["Birds can pass bird flu and Salmonella to people. Wash hands after handling them, never eat birds that were sick or found dead, and keep children away from sick flocks.",
       "Carbolic acid burns skin and is poisonous. Soap, sunlight, drying and lime or bleach are safer ways to clean a coop."],
"36": ["Where a weak dose could kill (insulin, epinephrine, heart, seizure or clotting medicines), an old medicine is a last resort only. Watch the effect closely, and switch to a good one as soon as possible.",
       "Throw away insulin that has frozen, clumped or changed colour, and any injection that is cloudy when it should be clear."],
"37": ["**Never climb down to rescue someone who collapsed in a well.** This is how second and third people die. Pull them up on the rope they are already wearing.",
       "Everyone who goes down wears a harness and rope with people at the top. Blow fresh air to the bottom before and during work. Dust masks do nothing against bad air.",
       "Do not rely on a lighter. It can set off methane, and it stays lit in deadly amounts of carbon monoxide and hydrogen sulfide. Use a gas meter where there is one. Never run an engine in or near the well.",
       "Do not work below about 1.2 m (4 ft) without a lining or props unless someone competent has judged the soil. Walls that look firm can fall at once."],
"38": ["The card found no figure for what a person needs. A common planning figure is about 2,100 kcal per person per day, and 3,000 or more for heavy farm work.",
       "Yields here are averages from particular places. Plan the first year on much less."],
"39": ["**Never connect a generator to house wiring that is joined to the grid.** It can kill people working on the lines.",
       "Capacitors stay charged after the machine stops. Discharge them through a resistor before touching. An induction motor used as a generator can make mains voltage or more, which kills.",
       "Do not try to revive a dead lead-acid battery by heating it. Batteries give off explosive hydrogen and hold strong acid. Charge them in open air, away from sparks, with eye protection."],
"40": ["Boiling oil over an open fire can ignite or boil over, above all when damp wood goes in. Work outdoors, heat gently, have a lid ready, and never use water on an oil fire.",
       "Keep petrol outdoors in closed fuel cans, away from any flame. Its vapour flows along the ground and can ignite from a distance.",
       "A loaded trailer can push a bicycle downhill. It needs its own brake or a walking pace."],
"41": ["Mouldy paper can make people ill. Work in moving air with a good mask, and keep people with asthma or weak immunity away."],
"42": ["**Water and molten metal explode.** Every tool, mould, scrap piece and the ground itself must be bone dry. Sealed tubes and closed cans must never go in the melt. Wear a face shield, leather and boots, and pour over dry sand, never concrete.",
       "Old files are brittle. A file ground into a chisel, or struck with a hammer, can shatter unless it has been softened and tempered.",
       "Melt outdoors. Charcoal fires make carbon monoxide."],
"43": ["**A charcoal furnace pours out carbon monoxide,** which has no smell and kills. Smelt outdoors or under an open-sided roof, and never lean over the throat unless the gas there is burning.",
       "Do not throw hot slag into water. It can explode into steam and splinters. Let it cool on dry ground first.",
       "Looking into a white-hot furnace harms the eyes. Use dark welding glass. Dry the furnace fully, or trapped water can burst the wall."],
"44": ["Wool-sorting and raw hides can carry animal diseases, including anthrax. Do not use fleece from animals that died suddenly. Fibre dust harms lungs, so work in moving air."],
"46": ["A red-hot tyre burns skin and lights the wheel. Clear the area, have tongs and several people ready, and have water at hand to cool the rim at once.",
       "The tyre sizes come from books for shops around 1900. Try a scrap wheel first: too much shrink crushes the wheel."],
"47": ["Even a little ergot is dangerous. The salt-water method is for cleaning seed. If you cannot remove every black grain, do not eat the crop.",
       "Hot-water seed treatment kills the seed if it runs a few degrees too hot. Use a good thermometer and test a handful first."],
"50": ["**The sources disagree about tourniquets, and the older advice can kill.** This card repeats an old village handbook that says never to use one. Current practice: if blood is spurting or pouring from an arm or leg, or the limb is partly cut off, put a wide tourniquet on at once, above the wound and not on a joint. Tighten it until the bleeding stops, write down the time, and get help. Never use thin cord or wire.",
       "**The 20 ml lidocaine limit is for a big adult at most, and may already be too much.** 20 ml of 2 percent holds 400 mg. A common limit for plain lidocaine is about 4.5 mg per kg of body weight, and never over 300 mg. That is 15 ml for a big adult and only about 2 ml for a 10 kg child. Draw back before injecting, so it does not go into a vein.",
       "After a bite from a dog, bat or other mammal, wash the wound with soap and running water for 15 minutes and get rabies vaccine that day if there is any. Rabies is almost always fatal once signs appear.",
       "Clean running water that is safe to drink is good enough to wash out a wound, and plenty of it matters more than what it is. Never take more than 4 g of acetaminophen (paracetamol) in a day, counting every product that contains it. Children need a dose by weight.",
       "The advice on closing face wounds, deep cutting and drugs was written for surgeons."],
"58": ["**Never climb down to rescue someone who collapsed in a well.** This is how second and third people die. Pull them up on the rope they are already wearing.",
       "**A flame is not a safe air test.** It stays lit in deadly amounts of carbon monoxide and hydrogen sulfide, and it can set off methane. A lit flame never means the air is safe. Use a gas meter where there is one. Blow fresh air to the bottom before and during work, and never run an engine in or near the well.",
       "Masks that filter air do nothing where oxygen is missing. Only blown-in fresh air or a separate air supply helps.",
       "**Do not take the 1 to 5 metre figures as safe depths.** Damp sand and other loose soil can bury a person in a hole little deeper than their waist. Below about 1.2 m (4 ft), line it, prop it or slope it unless someone competent has judged the soil.",
       "Two feet from the edge is the least distance for the dug-out soil. Further is better, and heavy vehicles must stay well back."],
}
NOTES["45"] = NOTES["24"]

if __name__ == "__main__":
    for number, notes in NOTES.items():
        path = next((INDEX / "cards").glob(number + "-*"))
        text = re.sub(r"\n## Reviewer's safety notes\n.*?(?=\n## )", "", path.read_text(), flags=re.S)
        text = text.replace("No larger model has reviewed the whole card yet.", "A larger AI model then read it for missing dangers and added the reviewer's notes, but did not check every line.")
        box = "\n## Reviewer's safety notes\n\nFrom a larger AI model's general knowledge, not from a quoted source.\n\n" + "\n".join("- " + n for n in notes) + "\n"
        path.write_text(text.replace("\n## Short answer", box + "\n## Short answer", 1))
        print(path.stem, len(notes), "notes")
