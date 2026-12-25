# How do we work on wiring without being shocked, and make a small system safe?

> Written by a small AI model from 4 sources. Every quote was found word for word in its source,
> and a second model checked each line against its quotes. A larger AI model then read it for missing dangers and added the reviewer's notes, but did not check every line.
> No human expert has checked it. The source itself may be wrong or out of date. Have an expert check anything dangerous.

## Reviewer's safety notes

From a larger AI model's general knowledge, not from a quoted source.

- **Prove your tester works before and after.** Try it on something you know is live, then on the circuit, then on the live one again. A dead tester looks just like a dead wire. Test every wire against every other and against earth.
- **Never touch a person who is still in contact with electricity.** Switch off first. If you cannot, and it is house voltage only, push them clear with something dry that does not conduct. Then check breathing and start CPR.
- Stay at least 10 m (35 ft) from a fallen line, because the ground itself can be live. If you are already near, shuffle away with feet together.
- Solar panels, batteries, generators and capacitors stay live when the mains is off. **An earth rod alone will usually not trip a breaker.** Use a GFCI (RCD), and join metal cases back to the supply as your code requires.
- Anyone knocked out, burned or with an odd heartbeat after a shock needs a doctor, even if they feel well.

## Short answer
- Shut the circuit off at the distribution panel, lock and tag it out, then test it to confirm it is de-energized. [F21]
- Each worker uses their own lock, and no one else removes it. [F23]
- Choose a fuse or breaker rated no less than the circuit's design current and no more than the wire's ampacity. For example, where 12 AWG wire has a calculated ampacity of 20 A in a particular application, use a device of 20 A or less. [F9, F53, F54]
- Press the GFCI test button. If the circuit does not turn off, replace the GFCI. [F29]
- Earth: if the first ground rod measures above 25 ohms, drive a second rod at least 6 ft away. [F57]

## Dangers
- A fault during an earth-resistance test can push high current into the ground system, causing unexpected high voltages at the probes and test set terminals. [F37]
- Standing in water while touching a faulted motor frame can expose you to 1,000 V (example: 10-ohm earth, 100 A fault). [F47]
- Low currents can reach the body at voltages as low as 100 V when skin is moist. [F33]
- If a downed high-voltage wire touches a victim, do not touch the victim. Phone 911 and the power company if possible. [F63]

## The fork

| If you see or measure this | Do this | Facts |
|---|---|---|
| Fuse or breaker rated above the wire's ampacity | Replace it with one rated no higher than the ampacity (example: 12 AWG with a calculated ampacity of 20 A in a particular application: 20 A max) | F53, F54, F24 |
| Device rated below the circuit's design current | Use one rated not less than the design current | F9 |
| A fuse or single-pole switch to place | Put it on the phase conductor only, after checking polarity. Never in the neutral of a TN or TT system | F7, F8 |
| GFCI does not turn off when test button is pressed | Replace the GFCI | F29 |
| First earth electrode above 25 ohms | Drive another at least 6 ft away and connect the two with wire the same size as the ground wire | F57, F58 |
| Nonlocking 15 A or 20 A, 125 V or 250 V receptacle in a damp or wet place, without a WR mark | Replace it with one listed as weather resistant | F61 |

## What current does to a body, and first aid
- About 5 mA gives a slight shock that most people can let go of, though strong involuntary movements can still injure (for voltages under about 600 V). [F20]
- Above 10 mA can paralyze or freeze muscles, and some people can be affected at lower currents, so you may be unable to let go. [F17]
- About 30 mA usually causes respiratory paralysis, so breathing can stop. [F16]
- Above 75 mA may cause ventricular fibrillation, which kills within minutes unless a defibrillator is used. [F18]
- 0.1 A through the body for one second can be fatal. [F32]
1. If the shock source is not apparent, open the building's main switch or turn off the main breaker before attending the victim. [F51]
2. If the victim is unconscious or not breathing, phone 911 or your local emergency service. Start CPR while waiting if you know it. This applies to 120/240 V house or farm wiring. [F48]
3. If an appliance caused the shock and has no wall switch, pull the plug by grasping the plug, not the cord. Do not touch the appliance. [F49]
4. Electrical burns need immediate attention. [F19]

## Switching off, locking and proving it is dead
1. Shut off the circuit at the distribution panel, lock out and tag out the circuit there, then test it to make sure it is de-energized. [F21]
2. Each key fits only one lock, and each worker gets only one key. [F22, F23]
3. Before ANY work on a circuit, shut off the circuit, lock out and tag out the circuit at the distribution panel, then test the circuit to make sure it is de-energized. [F21]
4. Before testing an existing installation, get a permit to work from the engineer-in-charge and confirm safety provisions are in place. [F1]
5. Disconnect or isolate electronic devices before an insulation test, so the test voltage does not damage them. [F6]
6. Measured with all fuse links in place and all switches closed (except for TN-G systems, all poles or phases connected together), insulation resistance to earth must be at least 1 megohm. Between conductors of different poles or phases, it must be at least 1 megohm, with lamps removed and equipment disconnected where practicable. Measure before the installation is permanently connected to the supply. [F2, F3]

## Fuse, breaker and wire sizes
- Fuses and single-pole switches go on the phase conductor only, with polarity checked first. [F7]
- Single-pole switchgear must not go in the neutral of TN or TT systems. [F8]
- A fuse or circuit breaker must be selected for a voltage no lower than the maximum voltage difference (rms value for ac) that normally develops under fault conditions. [F10]
- An ordinary (not time-delay) fuse carries 80% of its rated amperage indefinitely and blows very quickly at twice its rated amperage. [F55]

## Earthing: rods, depth and testing
- If other qualified electrodes are unavailable, a galvanized steel pipe may be used as a substitute electrode; it must be at least trade size 3/4 and driven 8 feet deep. The NEC accepts it, but your local inspector may not. [F56]
- A buried metal plate must be at least 30 inches deep and expose at least 2 sq ft to soil. [F59]
- With a ground rod alone, the ground wire never needs to be larger than 6 AWG. [F60]
- Doubling rod length cuts resistance by about 40%. Doubling diameter at the same depth cuts it only about 10%. [F40, F41]
- Limits differ. Metal sheathing plus earthing lead resistance, measured from the earth electrode connection to any point in the completed installation, must not exceed 1 ohm [F12]. Earth electrode limits also differ: some specifications set 5 ohms, others 3 ohms [F45]. Check the specification for your system.
- Measure each electrode's resistance first, then connect all electrodes to the grid and measure the whole system. [F13]
- For testing a single earth electrode, a rule of thumb is to place current probe C about 50 ft away and potential probe P about 31 ft away. If the result is not within required accuracy, move C farther away and repeat. [F42]
- Equipment within 8 ft vertically and 5 ft horizontally of a floor or walking surface must be grounded. [F25]

## Damp places, cords and overhead lines
- Assume dampness in any work location, even if you see no water, because sweat can create it. [F31]
- Dry skin may have 100,000 ohms or more of resistance. Wet skin may have only 1,000 ohms. [F27]
- GFCIs trip at 4 to 6 mA in as little as 1/40 second. A GFCI does not replace grounding. [F50]
- In dwellings, 15 A and 20 A receptacles need GFCI protection in bathrooms, at all kitchen counters, within 6 ft of sinks, outdoors, in garages, in unfinished basements and crawl spaces, in boathouses, and in grade-level nonhabitable rooms of detached accessory buildings [F62]. Other listed locations also apply.
- Equipment on a cord and plug must be grounded unless it is double-insulated. [F26]
- Stay at least 10 ft from high-voltage transmission lines. [F30]

## Test it yourself
Test: the GFCI test button. Press it to check whether the GFCI turns off the circuit. [F29]
1. Test GFCIs regularly by pressing the 'test' button. [F29]
2. Press the GFCI's test button. If the circuit does not turn off, the GFCI is faulty and must be replaced. [F29]

The facts do not say how often this test misses a faulty GFCI.

## Write down
- Date and place:
- GFCI location and circuit used for work:
- Lamp or load used:
- Circuit turned off when test button pressed (yes/no):
- Action (none / replace GFCI):
- Next test date:

## Still unknown
- Which voltage tester proves a circuit is dead. None is named.
- How often to test GFCIs and ground electrodes. The facts say only "regularly" and "periodically."
- Which earth-resistance limit applies to your system: 1, 3, or 5 ohms.
- Safe distance from lower-voltage overhead lines. Only high-voltage lines are covered.

## Sources

| # | Source | Licence as found (check before reuse) |
|---|---|---|
| S1 | [Code of Practice for Electrical Wiring, IS 732 (India, 1989)](https://archive.org/details/gov.in.is.732.1989) | Copyright 1989 Bureau of Indian Standards; document marked "PROTECTED BY COPYRIGHT" (© Copyright 1989 BUREAU OF INDIAN S |
| S2 | [Electrical Safety: Student Manual (NIOSH, 2002)](https://archive.org/details/ERIC_ED472754) | not stated |
| S3 | [Getting Down to Earth: Earth-Resistance Testing (Biddle, 1981)](https://archive.org/details/GettingDownToEarthBiddleInstrumentsApril1981) | Copyright 1982 Biddle Instruments, as printed on the document's cover page. No reuse licence is stated. |
| S4 | [Wiring Simplified (2017)](https://archive.org/details/WiringSimplified45Edition2017) | © 1962, 1965, 1968, 1971, 1974, 1977, 1981, 1983, 1986, 1989, 1992, 1996, 1999, 2002, 2005, 2008, 2011, 2014, 2017 by Pa |

## Quotes behind each fact

- **F1** (S1): "Any testing of the electrical installation in an already existing installation shall commence after obtaining permit to work from the cngineer-in-charge and after ensuring the safety provisions."
- **F2** (S1): "the insulation resistance to earth shall be not less than 1 megohm."
- **F3** (S1): "the insulation resistance shall be not less than 1 megohm."
- **F6** (S1): "Particular attention shall be given to the presence of electronic devices connected in the installation and such devices shall be isolated so that they are not damaged by the test voltage."
- **F7** (S1): "The polarity having been checked and all fuses and single pole switches are connected on the phase conductor only"
- **F8** (S1): "Single-pole switchgear shall not be connected in the neutral conductor of TN or TT systems."
- **F9** (S1): "Its nominal current or current setting ( I a ) is not less than the design current ( 7 B ) of the circuit."
- **F10** (S1): "Every fuse and circuit breaker shall be selected for a voltage not less than the maximum voltage difference ( rms value, for ac ) which normally develops under fault conditions."
- **F12** (S1): "The electrical resistance of the metal sheathing together with the resistance of the earthing lead, measured from the connection with the earth electrode to any other position in the completed installation shall not exceed one ohm."
- **F13** (S1): "All electrodes shall be connected to the grid and the earth resistance of the entire earthing system shall be measured."
- **F16** (S2): "Usually, it takes about 30 mA of current to cause respiratory paralysis."
- **F17** (S2): "Currents above 10 mA can paralyze or “freeze” muscles."
- **F18** (S2): "Currents greater than 75 mA may cause ventricular fibrillation (very rapid, ineffective heartbeat)."
- **F19** (S2): "They need to be given immediate attention."
- **F20** (S2): "5 milliamps Slight shock felt. Disturbing, but not painful. Most people can “let go.”"
- **F21** (S2): "Before ANY work is done on a circuit, shut off the circuit, lock out and tag out the circuit at the distribution panel, then test the circuit to make sure it is de-energized."
- **F22** (S2): "No two locks should be alike. Each key should fit only one lock, and only one key should be issued to each worker."
- **F23** (S2): "each worker should lock out the switch with his or her own lock and never permit anyone else to remove it."
- **F24** (S2): "If the breakers or fuses are too big for the wires they are supposed to protect, an overload in the circuit will not be detected"
- **F25** (S2): "The equipment is within 8 feet vertically and 5 feet horizontally of the floor or walking surface."
- **F26** (S2): "The equipment is connected to a power supply by cord and plug and is not double-insulated."
- **F27** (S2): "Dry skin may have a resistance of 100,000 ohms or more. Wet skin may have a resistance of only 1,000 ohms."
- **F29** (S2): "Test GFCI’s regularly by pressing the “test” button. If the circuit does not turn off, the GFCI is faulty and must be replaced."
- **F30** (S2): "You should be at least 10 feet away from high-voltage transmission lines."
- **F31** (S2): "To be on the safe side, assume there is dampness in any work location, even if you do not see water."
- **F32** (S3): "only a small amount of electric current — as little as 0.1 ampere for one second — can be fatal!"
- **F33** (S3): "These low currents can occur in your body at voltages as low as 100 volts, if your skin is moist."
- **F37** (S3): "The possibility exists that a fault in the power system will cause a high current to flow into the ground system while the test is in progress."
- **F40** (S3): "In general, doubling the rod length reduces resistance by about 40%."
- **F41** (S3): "For the same depth, doubling the rod’s diameter reduces the resistance only about 10%."
- **F42** (S3): "For testing a single earth electrode, C can usually be placed 50 feet from the electrode under test, with P placed about 31 feet away."
- **F45** (S3): "Some call for 5 ohms maximum; others accept no more than 3 ohms."
- **F47** (S3): "If you happen to touch the motor frame and are grounded solidly to earth, (say, by standing in a puddle) you could be subjected to 1,000 volts (10 ohms times 100 amperes)."
- **F48** (S4): "If the victim is unconscious or appears not to be breathing, phone 911 or the emergency service in your area for assistance."
- **F49** (S4): "pull the plug out of its receptacle; do not touch the cord because it may be defective, but rather grasp the plug and pull it out."
- **F50** (S4): "which is between 4 and 6 milliamperes, the GFCI will disconnect the circuit in as little as one-fortieth of a second"
- **F51** (S4): "In cases where the source of the shock is not apparent, hurry and open the main switch of the building, or throw the main circuit breaker to off if your building is equipped with breakers."
- **F53** (S4): "Any overcurrent device you use must have a rating in amperes not greater than the ampacity of the wire that it protects."
- **F54** (S4): "if 12 AWG wire has a calculated ampacity, in a particular application, 20 amps, the circuit breaker or fuse that you use to protect the wire must have a rating not greater than 20 amps."
- **F55** (S4): "An ordinary fuse carries 80 percent of its rated amperage indefinitely, but blows very quickly if twice that amperage flows through it."
- **F56** (S4): "Pipe must be at least trade size 3/4, and driven 8 feet into the ground."
- **F57** (S4): "If the first electrode fails to achieve an earth resistance at least as low as 25 ohms (usually the case), an additional one must be driven at least 6 ft away."
- **F58** (S4): "Connect the two rods together using wire the same size as the ground wire."
- **F59** (S4): "A metal plate buried at least 30 inches below the surface that exposes at least 2 square feet of surface to the soil."
- **F60** (S4): "If a ground rod alone is used, the ground wire never needs to be larger than 6 AWG regardless of the size of the wires in your service equipment."
- **F61** (S4): "all nonlocking receptacles rated 15A or 20A, 125 V or 250V, if located in damp or wet locations, to be listed as weather resistant."
- **F62** (S4): "require GFCI protection for 15-amp and 20-amp receptacles in these locations in dwellings: in bathrooms, at all kitchen counters, within 6 feet of sinks in all other locations, outdoors"
- **F63** (S4): "If the high voltage wire is touching the victim, do not touch him or her;"

