# How do we turn a salvaged motor or alternator into a working generator?

> Written by a small AI model from 8 sources. Every quote was found word for word in its source,
> and a second model checked each line against its quotes. A larger AI model then read it for missing dangers and added the reviewer's notes, but did not check every line.
> No human expert has checked it. The source itself may be wrong or out of date. Have an expert check anything dangerous.

## Reviewer's safety notes

From a larger AI model's general knowledge, not from a quoted source.

- **Never connect a generator to house wiring that is joined to the grid.** It can kill people working on the lines.
- Capacitors stay charged after the machine stops. Discharge them through a resistor before touching. An induction motor used as a generator can make mains voltage or more, which kills.
- Do not try to revive a dead lead-acid battery by heating it. Batteries give off explosive hydrogen and hold strong acid. Charge them in open air, away from sparks, with eye protection.

## Short answer
- A car alternator is rated 12 V DC [F24, F25]. A wiper motor with a bridge rectifier should crank to about 10–20 V unloaded; if it reads radically different, choose another motor [F81, F83].
- Raise speed when output is weak. Alternators are inefficient at low RPM, so drive them faster, for example with a 600 mm bicycle-wheel transmission [F41, F40].
- Set the regulator's max-voltage to 13.8 V for a 12 V battery [F90, F91].
- Keep a battery or load connected at all times. Voltage can reach about 50 V if it is disconnected while running fast [F62, F89].

## Dangers
- If the wind generator is disconnected from the battery while running fast, voltage may rise to as high as about 50 V [F62].
- Never pedal past 30 V, and always keep a load or battery connected [F89].
- Do not run a permanent-magnet generator (PMG) faster than 800 rpm when mounted on a wind turbine [F58].
- Never charge Li-ion batteries without a voltage regulator or charge controller [F94].
- Epoxy and spray paint are rather toxic [F103].

## The fork

| If you see or measure this | Do this | Facts |
|---|---|---|
| Wiper motor should crank to about 10–20 V unloaded when hand-cranked with a bridge rectifier; if far off, pick another motor | Wire a full bridge rectifier into the generator circuit, connect a light load to calibrate, set the max-current screw to maximum, and set the max-voltage screw to 13.8 V | F81, F83, F90 |
| Most AC appliance motors give only about 1 V at pedal speed | Expect only about 1 V; compare with the 10–20 V wiper-motor expectation before choosing it | F82 |
| Alternator output is weak at low RPM | Raise alternator speed with a drive such as a 600 mm bicycle-wheel transmission | F41, F40 |
| Battery voltage is above 14 V | Reduce charging current and set the regulator max-voltage to 13.8 V | F61, F90 |
| Split-phase induction motor is connected to AC power, and you plan to connect its fields to a low DC voltage | Disconnect it from AC power first | F10 |
| Generator is running fast with no battery or load connected | Reconnect a battery or load; do not run it at high speed without one | F62, F89 |

## Which motors can make power and how to test them
1. Check the windings for grounds with a growler or an ohmmeter [F1].
2. Take resistance readings on the field windings and armature coils, and record them [F2].
3. For a split-phase induction motor, measure terminal voltage and current, and compare them with the nameplate [F4, F5].
4. For a series universal motor on AC, first apply 10 VAC; if it needs more voltage, raise the supply to 25 VAC [F6, F7].
- An alternator's rectifier converts its AC to DC internally [F11].
- A permanent-magnet DC motor used as a generator in one build is rated 12 V at 1000 rpm and 24 V at 2000 rpm [F97]. The same build's motor is also listed as 12–120 V and 600 W [F98].
- A 2.2 kW self-excited induction generator in a lab study is rated 415 V, 4.8 A, 50 Hz, 4-pole, delta-connected [F28].

## Capacitors and wiring for an induction motor
- A smoothing capacitor is optional but useful: rate it at least 30 V, and choose the highest farad value you can get [F84].
- Without a battery, supercapacitors keep voltage steadier under higher loads [F85].
- A lab set-up stepped 415 V down to 230 V with a 3 kVA, 50 Hz transformer [F30].
- The lab protected load, control and pump circuits with 16 A, 10 A and 6 A miniature circuit breakers [F39].

## Speed needed and gearing
1. Place a sticker on the pulley so a non-contact tachometer can read it [F15].
2. Hold the tachometer 50 mm to 250 mm from the pulley; it measures 50 to 9999 RPM [F16].
3. Belt the alternator pulley to a fixed motor so you can measure its voltage and current while it turns [F14].
- The 2.2 kW self-excited generator is rated 1440 RPM at 50 Hz [F31].
- A permanent-magnet generator at 420 rpm produces about 180 W, or 15 A at 12 V [F53].
- Its star-connected stator begins producing power at about 170 rpm [F52].
- The pump motor is listed at 2850 RPM [F33], but the appendix gives 2780 RPM for a self-priming pump, so the entries conflict [F33].
- For the author's pedal generator (wiper motor and bicycle gearing), the ideal pedal speed was 0.6–1 Hz [F86]. Set the derailleur to the highest ratio or the middle gear to reach it [F87].

## Keeping voltage and load steady
- Target 13.8 V for a 12 V lead-acid battery [F91, F90].
- Observed charging voltage in one test was 13.5 to 14.2 V, on a 12 V 100 Ah battery under steady wind [F45].
- Set the regulator's max-current screw to maximum [F90].
- If the battery falls below 11.5 V, reduce electricity use [F60].
- During pedaling, use a voltmeter to keep regulator input at about 16–20 V [F88]. Don't pedal past 30 V, and always connect a load or battery [F88].
- A charge controller prevents overcharging and stabilizes voltage [F47].
- Calibrate the motor and regulator with a light load connected [F93].
- Under steady wind, expect 5–15 A charging current and 3–6 hours to charge from 50% depth of discharge [F46].
- Match the generator's output to a 12 V or 24 V battery [F19].
- When the consumer load drops, route surplus power to a dump load such as a pump [F36].

## Shock and fire dangers
1. Disconnect from AC power before connecting motor fields to low DC voltage [F10].
2. Put a fuse or breaker on every wire attached to the battery positive terminal: one for the generator, one for the loads [F63].
3. For a 12 V cable run of 20 metres, use at least 6 mm² (10 AWG); longer runs need proportionally heavier cable [F64].
- After long runs at high load, check whether the regulator and rectifier need better cooling [F95].
- When cooking a dead unsealed lead-acid battery, work outdoors or under a fume hood, and catch the acid in a container [F96].

## Test it yourself
Tools: a voltmeter or multimeter, a full bridge rectifier (an IC package or four large diodes), the motor or alternator, and a way to turn it by hand or with a drive.

1. Connect the motor's two leads to the AC inputs of the bridge rectifier, and connect a light load while measuring and calibrating [F83, F81].
2. Touch the red probe to the positive output and the black probe to the negative output, on the metal fixtures at the cable ends [F17].
3. Hand-crank the motor at a steady speed. If you have a non-contact tachometer, aim it at a sticker on the pulley from 50–250 mm away [F15, F16].
4. Read the voltage. About 10–20 V without load matches the wiper-motor result [F81]. About 1 V at pedal speed matches an AC appliance motor [F82].

Second test, with no meter:
1. Short the rectifier's positive and negative wires together [F57].
2. Turn the generator. It should feel stiff but smooth. Any trembling means a fault [F57].

## Write down
- Date and place:
- Motor or alternator type and nameplate voltage/current:
- Rectifier used (IC or four diodes):
- Hand-crank speed (rpm or turns per second):
- Unloaded DC reading (V):
- Shorted-rectifier feel (smooth or trembling):

## Still unknown
- How often the hand-crank or shorted-rectifier test gives a wrong result. No fact gives an error rate.
- The capacitor value an induction motor needs to self-excite.
- Your motor's rated speed, voltage and current. You need its nameplate.
- The cable and fuse sizes for a load other than the 20 m, 12 V case.

## Sources

| # | Source | Licence as found (check before reuse) |
|---|---|---|
| S1 | [Mountain Plains Learning Experience Guide: Electric Motor Repair.](https://eric.ed.gov/?id=ED197160) | not stated |
| S3 | [Design and Development of a Mini Wind Turbine Intergrated with an Alternator for Charging a Car](https://doi.org/10.62225/2583049x.2025.5.2.3887) | not stated |
| S4 | [DESAIN DAN UJI UNJUK KERJA KINCIR ANGIN](https://doi.org/10.5281/zenodo.4544242) | not stated |
| S5 | [PSO-optimized electronic load controller with intelligent energy recovery for self-excited induction generator based micro-hydro systems.](https://europepmc.org/article/PMC/PMC13039360) | Creative Commons Attribution 4.0 International License (http://creativecommons.org/licenses/by/4.0/), stated in the arti |
| S7 | [Design and Fabrication of a Stand Mounted Vertical Axis Wind Turbine](https://doi.org/10.64388/irev9i11-1717340) | Copyright notice only ("© MAY 2026 / IRE Journals / Volume 9 Issue 11"); no licence stated. |
| S8 | [Practical Action/Permanent magnet alternator construction](https://www.appropedia.org/Practical_Action/Permanent_magnet_alternator_construction) | CC-BY-SA-3.0 |
| S11 | [SHTF Pedal Generator](https://www.appropedia.org/SHTF_Pedal_Generator) | CC-BY-SA-4.0 (from the Page data table: "License / CC-BY-SA-4.0") |
| S12 | [Devan's vertical axis wind turbine](https://www.appropedia.org/Devan's_vertical_axis_wind_turbine) | CC-BY-SA-3.0 |

## Quotes behind each fact

- **F1** (S1): "Test for grounds, using growler or ohmmeter."
- **F2** (S1): "Take a resistance reading on the motor field windings."
- **F4** (S1): "Take a voltage reading on the motor terminals."
- **F5** (S1): "Using an ammeter take a current reading on the motor."
- **F6** (S1): "Connect 10 VAC to the series connected motor."
- **F7** (S1): "Increase the voltage to 25 VAC."
- **F10** (S1): "Disconnect from AC power. 11. Connect fields to a low D.C. voltage."
- **F11** (S3): "A rotor (which spins to generate a magnetic field), a stator (a stationary coil of wire where electricity is generated), and a rectifier (which converts AC into DC)"
- **F14** (S3): "insert a belt around the pulley of the alternator connecting with a fixed motor"
- **F15** (S3): "we put the sticker at the pulley, so the tachometer can read the speed of the pulley"
- **F16** (S3): "Measuring Distance: 50 mm to 250 mm"
- **F17** (S3): "The voltmeter has two sensors one is for positive with red colour and the second is negative with black colour. We put these sensors to the head of the cables which have metallic fixtures."
- **F19** (S3): "to match the specifications of automotive batteries (e.g., 12V or 24V)"
- **F24** (S4): "turbines as power using car alternator DC 12 Volt,"
- **F25** (S4): "menggerakkan pulley pada alternator yang dapat menghasilkan energi listrik searah (DC)"
- **F28** (S5): "A 415 V, 4.8 A, 50 Hz, 4-pole, delta-connected three-phase squirrel-cage induction machine is used as the SEIG."
- **F30** (S5): "Transformer | 3 kVA, 415/230 V, Step-down, 50 Hz"
- **F31** (S5): "SEIG | 2.2 kW, 415 V, 50 Hz, 1440 RPM, Crompton Greaves"
- **F33** (S5): "Pump Motor | 1.5 kW, 230 V, 1- IM, 2850 RPM"
- **F36** (S5): "During periods of reduced load demand, the generated power is autonomously redirected to the pump storage system functioning as the dynamic dump load"
- **F39** (S5): "Protection | MCBs: 16 A (load), 10 A (control), 6 A (pump)"
- **F40** (S7): "It help transfer rotational motion from the turbine shaft to the alternator while"
- **F41** (S7): "Alternator inefficiency at low RPM Limited battery"
- **F45** (S7): "Observed charging voltage: 13.5–14.2 V"
- **F46** (S7): "Charging current: 5–15 A Estimated charging time from 50% depth of discharge: 3–6 hours under steady wind."
- **F47** (S7): "It prevents battery over changing, stabilizes voltage, and"
- **F52** (S8): "Star begins to work at low speed (170 rpm)."
- **F53** (S8): "At 420 rpm it generates 180 watts, which is 15 amps at 12 volts (15A x 12V = 180W)."
- **F57** (S8): "Simply connect the positive and negative wires from the rectifiers together (all four) in a 'short circuit'. Now try to turn the PMG. It should be stiff but smooth to turn. If it trembles as you turn it then there is a fault."
- **F58** (S8): "Do not run the PMG at speeds faster than 800 rpm on a wind turbine."
- **F60** (S8): "If the battery voltage is below 11.5 volts, then it is being discharged too much."
- **F61** (S8): "If the voltage is high (over 14 volts) then the battery charging current is too high."
- **F62** (S8): "But if the wind generator is disconnected from the battery, and running fast, then the voltage will be higher than 12 volts, maybe as high as 50 volts."
- **F63** (S8): "Therefore it is necessary to use a fuse or a circuit breaker on every wire which attaches to the battery positive terminal."
- **F64** (S8): "For a distance of 20 metres, the recommended size is 6 mm2 (10AWG)."
- **F81** (S11): "You should be able to crank it with some effort to 10V-20V or so (without load)."
- **F82** (S11): "Almost all motors from AC appliances will barely produce 1V at the same speed, and reversed DC motors may produce barely somewhat more (up to 6V)."
- **F83** (S11): "full bridge rectifier (IC package or just 4 large diodes)"
- **F84** (S11): "The capacitor is not ultimately required, but since it smoothes out the ups and downs in the voltage while pedaling, the more Farad you can get the better. Make it at least 30V though."
- **F85** (S11): "It works without a battery as well. But then you really want some super capacitors so you can keep a stable voltage with higher loads."
- **F86** (S11): "I found the ideal pedal speed is somewhere in between 0.6-1Hz."
- **F87** (S11): "I set the derailleur either at the highest transmission ratio or in the middle for that."
- **F88** (S11): "The volt meter aids you to keep the input voltage at a constant 16-20V or so, which is ideal."
- **F89** (S11): "Don't paddle past 30V and always connect some load or a battery, so you don't end up frying the regulator and capacitor."
- **F90** (S11): "Make sure to set the resistor screw for the max current to maximum, and don't confuse it with the max voltage screw (which needs to be at 13.8V to charge a 12V battery)."
- **F91** (S11): "12V lead-acid batteries should be charged at exactly 13.8V, which is what the voltage regulator is for."
- **F93** (S11): "Be aware that you need to connect a light load while measuring and calibrating your motor and voltage regulator."
- **F94** (S11): "This is why Li-Ion batteries should never ever be charged without a voltage regulator or charge controller."
- **F95** (S11): "if you run high loads for a very long time, just to make sure check if the regulator and rectifier might need better cooling."
- **F96** (S11): "Beware of fumes and splashing with some really intense cooking. Do it outdoors or with fume hood, and put the battery in a container to capture the lead-contaminated acid."
- **F97** (S12): "The generator I used is a permanent magnet dc motor rated at 12 V at 1000 rpm and 24v at 2000 rpm."
- **F98** (S12): "It is rated at 12-120v and 600w."
- **F103** (S12): "The epoxy and spray paint used are also rather toxic."

