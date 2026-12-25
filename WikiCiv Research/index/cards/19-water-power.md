# How do we size a small water wheel or turbine?

> Written by a small AI model from 4 sources. Every quote was found word for word in its source,
> and a second model checked each line against its quotes. A larger AI model then read the whole card and corrected it.
> No human expert has checked it. The source itself may be wrong or out of date. Have an expert check anything dangerous.

## Short answer

- Size from two numbers: usable flow in cubic feet per minute (cfm) and net head in feet. Theoretical kW = cfm × head ÷ 709. Example: 5 cfm at 100 ft gives about 0.7 kW [F36, F37].
- Rule of thumb: one cubic foot per second falling 10 feet is about one theoretical horsepower [F1].
- Choose by head: overshot for 10 to 30 ft [F42], crossflow for low heads [F44], Pelton for high head and low flow [F45]. Do not use a reaction turbine above 100 ft under ordinary circumstances, as its speed becomes excessive [F24].
- Confirm flow in the driest season. Large New York streams give 0.05 to 0.25 cfs per square mile in dry periods, and small streams can dry up [F5, F6].

## Dangers

- Electricity, water pressure and construction hazards: protect people, and follow local codes and a responsible engineer's guidance [F61].

## Measuring the fall and flow of a stream

1. Measure width and average depth. Area = width × depth, for example 8 ft × 1.2 ft = 9.6 sq ft [F29].
2. On a straight, unobstructed stretch, mark two points at least 30 ft apart. On a windless day, time a float between them and average several runs [F30].
3. Convert surface speed to mean velocity. For chip timing on a straight channel 100 or 200 ft long with near-constant depth and width, multiply by 0.80 [F19]. For float timing, multiply the float velocity by a factor from 0.6 (rocky hill stream) to 0.85 (very smooth bed and sides) [F31].
4. Usable flow = area × mean velocity × usable fraction [F32].
5. For a weir, measure depth a short distance back of the opening, where water is nearly level and slow, not at the opening [F16].

| Weir case | Flow | Source |
|---|---|---|
| 1 in wide at 6¼ in depth | 6.298 cfm | [F17] |
| 30 in wide at 6.25 in depth, per inch × width | about 189 cfm | [F18] |
| 30 in wide at 6.25 in depth, 6.28 cfm per inch | 188.4 cfm | [F33] |
| Rough, for the document's small rectangular weir only: 1 sq in of opening | about 1 cfm | [F15] |

7. Keep a weir watertight on its sides and bottom if it stays in use [F34].
8. If head is under 25 ft, measurements must be very precise. Consider hiring a surveyor [F35].
9. Compare flow with the driest-season minimum for your required power [F6]. Small 1 to 2 sq mi streams may dry out entirely [F5].

## Power formula and real efficiencies

- Theoretical kW = usable cfm × net head (ft) ÷ 709 [F36].
- Horsepower = cfm × head × 62.5 lb/cu ft ÷ 33,000 ft-lb per minute per hp [F20, F21]. The source's own shortcut is cubic feet per second × feet ÷ 529.
- A 12.5 kW generator is about 17 hp [F3].

| Type | Efficiency | Source |
|---|---|---|
| Undershot | 25 to 45% | [F38] |
| Breast | 35 to 65% | [F38] |
| Poncelet | 40 to 60% | [F38] |
| Overshot | 60 to 75% | [F38] |
| Reaction turbine | about 80% | [F38] |
| Impulse | 80 to 85% | [F38] |
| Pelton | about 80% common | [F45] |

- A Oriskany creek estimate gave about 80% for a waterwheel, which is above the overshot range above [F2, F38].
- Modern impulse wheels reach 80% or more, while old undershot, overshot and breast wheels were less efficient [F23].
- Drivetrain losses: belt drive 95 to 97% per belt, gearbox 95% or higher, generator 80%. Lower these a little for second-hand equipment [F39].
- Typical overall electrical systems run 50 to 70%, but water wheel systems are usually well under 50% [F40].
- Useful power = theoretical power × efficiency of each machine in the chain [F41].
- Subtract about 25% friction from theoretical horsepower for small water wheels [F22].

## Choosing overshot, undershot, crossflow, Pelton or a pump as turbine

- Turbines suit low heads and large volumes. Impulse wheels suit high head and small volume [F12, F13].
- Overshot: any head above 10 ft, generally the most efficient water wheel, practical upper limit about 30 ft [F42].
- Undershot: optimum head 6 to 15 ft, minimum wheel diameter about 15 ft [F43].
- Crossflow: installed successfully at 39 inches (1 m) of head [F44].
- Low head impulse with plenty of water: use up to five nozzles at heads down to 10 ft [F25].
- Small low-head penstock: make it at least six times the nozzle capacity [F26].
- Reaction turbine: best adapted to low heads with a large water supply; can work down to 2 ft of fall, but not advisable above 100 ft under ordinary circumstances [F24].

| Type | Head | Flow | Source |
|---|---|---|---|
| Pelton (PLT) | 3 to 130 m | 0.1 to 10 l/s | [F56] |
| Turgo (TRG) | 2 to 30 m | 8 to 16 l/s | [F57] |
| Low-head (LH) | 1 to 5 m | 25 to 56 l/s | [F58] |

- Example: 20 m head and 10 l/s gives about 1000 W with one TRG or two PLT [F59].
- Do not expect a TRG below about 8 l/s. Consider a PLT at lower flow [F60].
- If the chart reading for your site is below 100 W, hydro is often not viable [F55].
- Pump-and-tank teaching unit: leak-test the whole system first [F46]. Place the turbine slightly above the lower tank so it drains back [F47]. Set the lower tank's outlet as low as possible [F48].
- A 1.5 hp pump at 72 gpm lifting 45 ft fills a 6000-gallon upper tank in about 1.4 hours [F49].
- Plan 2 hours at 50 gpm from the upper tank [F50]. The source estimates about 115 W at 84 VDC out of the generator at 50 gpm for its own design [F51].
- Pipe: 1.5 in Schedule 40 for the pump main, 2 in Schedule 40 down to the turbine [F52].
- Output per rpm: no more than 0.7 W/rpm for standard PowerSpout turbines, 1.0 W/rpm for high-power MPPT versions [F53]. Generator efficiency is above 70%, up to 80% only in ideal conditions [F54].

## Building an overshot wheel: size, speed and buckets

- Feed water in at the top, just off center. The wheel runs mainly on the weight of water in its buckets [F11].
- In practice it is usual to deliver water by trough or pipe with a suitable spout and gate, at a point 2 ft above the crown of the wheel. The source gives this for overshoot wheels made of thin metal, not specifically steel [F27].
- Cover the wheel-box opening with a coarse screen to keep out leaves and debris while water still flows [F7].
- Speed-up example: 20 in pulley on the wheel shaft and 4 in on the machine shaft gives five times wheel speed [F8].
- Installation example: 76 in wheel pulley and 8 in generator pulley gives about nine turns of the generator per wheel turn [F10].
- If the speed-up needed is more than about six times, add a countershaft with another pulley set rather than very large or very small pulleys [F9].
- Larger impulse and turbine wheels usually turn 150 to 400 rpm, which is slow for a small dynamo [F28].

## Still unknown

- Overshot wheel diameter and bucket dimensions for your head and flow.
- The generator speed your system needs, and the pulley ratio that gives it.
- Your site's actual driest-season flow, which you must measure.
- Penstock sizing for heads and flows outside the nozzle-capacity rule.

## Sources

| # | Source | Licence as found (check before reuse) |
|---|---|---|
| S1 | [Water Power for the Farm and Country Home](https://www.gutenberg.org/ebooks/62117) | The text says: "You may copy it, give it away or re-use it under the terms of the Project Gutenberg License included wit |
| S2 | [Electricity for the farm](https://www.gutenberg.org/ebooks/27257) | Project Gutenberg eBook #27257: the header says it may be copied, given away or re-used under the Project Gutenberg Lice |
| S3 | [DOE micro-hydro head and flow guidance (OSTI 6051651): rough head cutoff and reading power from a chart](https://www.osti.gov/servlets/purl/6051651) | not stated |
| S7 | [PowerSpout selection chart (LA-UR-20-29942, OSTI 1734688): operating head ranges by turbine type](https://www.osti.gov/servlets/purl/1734688) | Document header states "Approved for public release; distribution is unlimited." (LA-UR-20-29942). PowerSpout pages carr |

## Quotes behind each fact

- **F1** (S1): "It requires about one cubic foot of water per second, falling through a height of ten feet, to make available one theoretical horsepower."
- **F2** (S1): "The waterwheel probably has an efficiency of about eighty per cent, that is, it will probably develop about eighty per cent of the theoretical energy of the falling water."
- **F3** (S1): "was placed an electric generator, or dynamo, rated at 12½ kilowatts, which is equivalent to about 17 horsepower."
- **F5** (S1): "large streams may be depended upon to produce from one-twentieth to one-quarter of a cubic foot of water per second per square mile of tributary drainage area, during the driest period."
- **F6** (S1): "First—Will the minimum flow of the stream—that is, the flow which occurs in the driest season of a dry year—be sufficient to furnish the amount of power required?"
- **F7** (S1): "This opening is covered with a coarse screen to prevent leaves or other debris from entering the wheel, but the water flows through it readily."
- **F8** (S1): "a pulley of comparatively small size, say four inches in diameter, is placed on the shaft to be driven, and a pulley of five times the diameter, or twenty inches, is placed on the shaft of the waterwheel."
- **F9** (S1): "If the speed of the waterwheel is to be magnified more than about six times, it usually requires the installation of a countershaft and another series of pulleys"
- **F10** (S1): "Since the driving pulley on the generator shaft is so much smaller than the pulley on the wheel shaft, there are about nine revolutions of the generator shaft for every revolution of the wheel shaft."
- **F11** (S1): "The water is fed into the wheel at the top, just off the center."
- **F12** (S1): "In general, the turbine type of wheel is best adapted to low heads, or falls, and the use of comparatively large volumes of water"
- **F13** (S1): "the impulse wheel is best adapted to the use of a comparatively high head, or fall, and a comparatively small amount of water."
- **F15** (S2): "With this weir, every square inch of water flowing through the opening indicates roughly one cubic foot of water a minute."
- **F16** (S2): "The depth should be measured not at the opening itself, but a short distance back of the opening, where the water is setting at a dead level and is moving very slowly."
- **F17** (S2): "6 5.925 6.298 6.681 7.071"
- **F18** (S2): "Since the weir is 30 inches wide, multiply 6.298 x 30 = 188.94--or, say, 189 cubic feet per minute."
- **F19** (S2): "Multiply the average of several such tests by 0.80, which will give very nearly the mean velocity."
- **F20** (S2): "Since 33,000 foot-pounds exerted in one minute is one horsepower"
- **F21** (S2): "One hundred and eighty-nine cubic feet of water weighs 189 x 62.5 pounds = 11,812.5 pounds."
- **F22** (S2): "it is customary, with small water wheels, to figure 25 per cent loss through friction, etc."
- **F23** (S2): "A modern impulse wheel, on the other hand, operates at an efficiency of 80 per cent and over."
- **F24** (S2): "The reaction turbine is best adapted to low heads, with a large supply of water. It is not advisable, under ordinary circumstances, to use it under heads exceeding 100 feet, as its speed is then excessive."
- **F25** (S2): "in order to use this wheel under low heads--down to 10 feet--a number of nozzles are used, sometimes five, where the water supply is plentiful."
- **F26** (S2): "In small installations of low head, such as above a penstock at least six times the nozzle capacity should be used, to avoid losing effective head from friction."
- **F27** (S2): "In practice it is usual to deliver water to the buckets by means of a trough or pipe, through a suitable spout and gate, at a point two feet above the crown of the wheel."
- **F28** (S2): "the speed of the water wheel will vary from 150 revolutions per minute, to 400, which is slow speed for a small dynamo."
- **F29** (S3): "the width at the point of making the depth measurements was 8 feet, then the cross-sectional area (A) is A = w X d A = 8 feP.t X 1.2 fP.et A = 9.6 square feet"
- **F30** (S3): "choosing a strai·ght stretch of \1/uter< at least 30 feet long with the sides approximately parallel and the bed unobstructed by rocks, branches or other obstacles."
- **F31** (S3): "This correction factor can vary from 0.6 for a rocky hill stream, to 0.85 for a stream with very smooth bed and sides."
- **F32** (S3): "The flow rate of the stream can now be calculated by multiplying the cross-sectional area of the stream (A) by the stream velocity (V)."
- **F33** (S3): "On the Weir Table, read opposite 6.25 inches to the flow rate of 6.28 cfm per inch of notch width. The flm.,r rate of the total stream is then 6.28 cfm X 30 in. or 188.4 cfm"
- **F34** (S3): "If you are going to use the Heir for any extended period of time, it is important to frequently ensure the watertightness of the sides and bottom."
- **F35** (S3): "If _your 1head is less . than 25 feet, you .need -.very precise .measurements, so a surveyor may be adv.isable."
- **F36** (S3): "Pth = 62.4 Q X h X 0.745 33,000 = QXh 709"
- **F37** (S3): "Using a flow rate (Q) of 5 cfm and a net head (h) of 100 feet, the theoretical power, in Kilowatts, is"
- **F38** (S3): "Typi ca 1 Efficiency Ranges for Sma 11 ~~ater Wheels and Turbines Prime ~lover Efficiency Range Water Wheels·- Undershot 25 - 45%"
- **F39** (S3): "Belt drives are 95 to 97% efficient for each belt; gear boxe$ 95% and higher; alternators and generators 80%."
- **F40** (S3): "Typical overall efficiencies for electrical generation systems can vary from 50 to 70%, with the higher overall effici"
- **F41** (S3): "Calculate the useful power available by multiplying Pth by the efficiency, of each piece of machinery linked into the system between arid including the water wheel or turbine and the unit giving out the useful po'.'Jer."
- **F42** (S3): "They can operate on any.head above 10 feet. Today, the upper limit on the head is around 30 feet because of the cost of constructing a wheel of that diameter."
- **F43** (S3): "The optimum head range is 6 to 15 feet, with minimum wheel diameter being about 15 feet."
- **F44** (S3): "Ossberger has, in fact, installed them successfully in situations with only 39 inches (1 meter) of head."
- **F45** (S3): "Because the power developed by a Pelton Wheel is largely dependent on the velocity of the water, it is well suited for high head/low flow installations. Operating effici- encies in the 80% range are common"
- **F46** (S7): "A leak test to verify water tightness of the system should be conducted prior to any operations."
- **F47** (S7): "The turbine assembly must be located slightly above the lower tank to allow for drainage of water."
- **F48** (S7): "The exit fitting for the lower tank should be located as low as possible to allow maximum use of the tank volume."
- **F49** (S7): "The 1.5 hp, 115 ACV pump is sized to pump 72 gpm for 45 feet elevation head to the upper tank, with a fill duration of approximately 1.4 hours."
- **F50** (S7): "The turbine will be operated for 2 hours at 50 gpm flow"
- **F51** (S7): "and is estimated to produce 115 W at 84 DCV out of the generator"
- **F52** (S7): "Main runs out of the pump are 1.5" Schedule 40, and down to the turbine are 2" schedule 40."
- **F53** (S7): "Watt/rpm Up to 0.7 W/rpm standard, up to1.0 W/rpm high power versions with MPPT"
- **F54** (S7): "Generator efficiency > 70% and up to 80% in ideal conditions"
- **F55** (S7): "Below 100W hydro generation is often not viable."
- **F56** (S7): "PowerSpout PLT (Pelton) 3 – 130 0.1 – 10"
- **F57** (S7): "PowerSpout TRG (Turgo) 2 – 30 8 – 16"
- **F58** (S7): "PowerSpout LH (Low Head) 1–5 25 – 56"
- **F59** (S7): "For example a site with a 20m head and flow of 10l/s can generate about 1000 W with 1 TRG or 2 PLT turbines."
- **F60** (S7): "Minimum flow/turbine 8 l/s (127 gpm) - less possible, PLT turbine may be better suited"
- **F61** (S7): "Appropriate measures must be followed to protect people from hazards such as electricity, water pressure, and general construction."

