# Diagnosing faults on circuit boards

> Every passage below was copied by a script from the source named under it. An AI chose the passages and wrote only the headings.
> No human expert has checked the choice. Scanned books can contain misread letters and numbers.

## Meter fuses and wrong settings

> Most multimeters include a fuse, or two fuses, which will sometimes prevent damage to the multimeter from a current overload on the highest current range. (For added safety, test leads with fuses built in are available.) A common error when operating a multimeter is to set the meter to measure resistance or current, and then connect it directly to a low-impedance voltage source. Unfused meters are often quickly destroyed by such errors; fused meters often survive. Fuses used in meters must carry the maximum measuring current of the instrument, but are intended to disconnect if operator error exposes the meter to a low-impedance fault. Meters with inadequate or unsafe fusing were not uncommon; this situation has led to the creation of the IEC61010 categories to rate the safety and robustness of meters.
>
> *[Wikipedia: Multimeter](https://en.wikipedia.org/wiki/Multimeter), 2026.*

## Order of checks

> The first basic principle in troubleshooting is to be able to reproduce the problem, at wish. Second basic principle in troubleshooting is to reduce the "system" to its simplest form that still show the problem. Third basic principle in troubleshooting is to "know what you are looking for. In other words, to fully understand the way the system is supposed to work, so you can "spot" the error when it happens.
>
> *[Wikipedia: Troubleshooting](https://en.wikipedia.org/wiki/Troubleshooting), 2026.*

> Efficient methodical troubleshooting starts on with a clear understanding of the expected behavior of the system and the symptoms being observed. From there the troubleshooter forms hypotheses on potential causes, and devises (or perhaps references a standardized checklist of) tests to eliminate these prospective causes. This approach is often called "divide and conquer".
>
> Two common strategies used by troubleshooters are to check for frequently encountered or easily tested conditions first (for example, checking to ensure that a printer's light is on and that its cable is firmly seated at both ends). This is often referred to as "milking the front panel."
>
> Then, "bisect" the system (for example in a network printing system, checking to see if the job reached the server to determine whether a problem exists in the subsystems "towards" the user's end or "towards" the device).
>
> This latter technique can be particularly efficient in systems with long chains of serialized dependencies or interactions among its components. It is simply the application of a binary search across the range of dependencies and is often referred to as "half-splitting". It is similar to the game of "twenty questions": Anyone can isolate one option out of a million by dividing the set of alternatives in half 20 times (because 2^10 = 1024 and 2^20 = 1,048,576).
>
> *[Wikipedia: Troubleshooting](https://en.wikipedia.org/wiki/Troubleshooting), 2026.*

## Reading the board

> A basic PCB consists of a flat sheet of insulating material and a layer of copper foil, laminated to the substrate. Chemical etching divides the copper into separate conducting lines called tracks or circuit traces, pads for connections, vias to pass connections between layers of copper, and features such as solid conductive areas for electromagnetic shielding or other purposes. The tracks function as wires fixed in place, and are insulated from each other by air and the board substrate material. The surface of a PCB may have a coating that protects the copper from corrosion and reduces the chances of solder shorts between traces or undesired electrical contact with stray bare wires. For its function in helping to prevent solder shorts, the coating is called solder resist or solder mask.
>
> *[Wikipedia: Printed circuit board](https://en.wikipedia.org/wiki/Printed_circuit_board), 2026.*

> "Through hole" components are mounted by their wire leads passing through the board and soldered to traces on the other side. "Surface mount" components are attached by their leads to copper traces on the same side of the board. A board may use both methods for mounting components. PCBs with only through-hole mounted components are now uncommon. Surface mounting is used for transistors, diodes, IC chips, resistors, and capacitors. Through-hole mounting may be used for some large components such as electrolytic capacitors and connectors.
>
> *[Wikipedia: Printed circuit board](https://en.wikipedia.org/wiki/Printed_circuit_board), 2026.*

> PCBs can be single-sided (one copper layer), double-sided (two copper layers on both sides of one substrate layer), or multi-layer (stacked layers of substrate with copper plating sandwiched between each and on the outside layers). Multi-layer PCBs provide much higher component density, because circuit traces on the inner layers would otherwise take up surface space between components. The rise in popularity of multilayer PCBs with more than two, and especially with more than four, copper planes was concurrent with the adoption of surface-mount technology. However, multilayer PCBs make repair, analysis, and field modification of circuits much more difficult and usually impractical.
>
> *[Wikipedia: Printed circuit board](https://en.wikipedia.org/wiki/Printed_circuit_board), 2026.*

## Continuity, diode and component tests

> Digital multimeters may also include circuits for:
>
> * Continuity tester; a buzzer sounds when a circuit's resistance is low enough (just how low is enough varies from meter to meter), so the test must be treated as inexact. * Diodes (measuring forward drop of diode junctions). * Transistors (measuring current gain and other parameters in some kinds of transistors) * Battery checking for simple 1.5 V and 9 V batteries. This is a current-loaded measurement, which simulates in-use battery loads; normal voltage ranges draw very little current from the battery.
>
> *[Wikipedia: Multimeter](https://en.wikipedia.org/wiki/Multimeter), 2026.*

> Analog meters can measure voltage and current by using power from the test circuit, but require a supplementary internal voltage source for resistance testing, while electronic meters always require an internal power supply to run their internal circuitry. Hand-held meters use batteries, while bench meters usually use mains power; either arrangement allows the meter to test devices. Testing often requires that the component under test be isolated from the circuit in which they are mounted, as otherwise stray or leakage current paths may distort measurements. In some cases, the voltage from the multimeter may turn active devices on, distorting a measurement, or in extreme cases even damage an element in the circuit being investigated.
>
> *[Wikipedia: Multimeter](https://en.wikipedia.org/wiki/Multimeter), 2026.*

## Intermittent faults

> In troubleshooting, reproducible problems can be isolated and resolved. Reproducibility involves identifying procedures that induce the reported symptoms.
>
> Some of the most difficult troubleshooting issues relate to symptoms which occur intermittently. In electronics this often is the result of components that are thermally sensitive (since resistance of a circuit varies with the temperature of the conductors in it). Compressed air can be used to cool specific spots on a circuit board and a heat gun can be used to raise the temperatures; thus troubleshooting of electronics systems frequently entails applying these tools in order to reproduce a problem.
>
> *[Wikipedia: Troubleshooting](https://en.wikipedia.org/wiki/Troubleshooting), 2026.*

## Multiple faults, contacts and heat damage

> Even in simple systems, the troubleshooter must always consider the possibility that there is more than one fault. (Replacing each component, using serial substitution, and then swapping each new component back out for the old one when the symptom is found to persist, can fail to resolve such cases. More importantly, the replacement of any component with a defective one can actually increase the number of problems rather than eliminating them).
>
> Note that, while we talk about "replacing components" the resolution of many problems involves adjustments or tuning rather than "replacement." For example, intermittent breaks in conductors --- or "dirty or loose contacts" might simply need to be cleaned and/or tightened. All discussion of "replacement" should be taken to mean "replacement or adjustment or other modification."
>
> *[Wikipedia: Troubleshooting](https://en.wikipedia.org/wiki/Troubleshooting), 2026.*

> At the glass transition temperature the resin in the composite softens and significantly increases thermal expansion; exceeding Tg then exerts mechanical overload on the board components - e.g. the joints and the vias. Below Tg the thermal expansion of the resin roughly matches copper and glass, above it gets significantly higher. As the reinforcement and copper confine the board along the plane, virtually all volume expansion projects to the thickness and stresses the plated-through holes. Repeated soldering or other exposition to higher temperatures can cause failure of the plating, especially with thicker boards; thick boards therefore require a matrix with a high Tg.
>
> *[Wikipedia: Printed circuit board](https://en.wikipedia.org/wiki/Printed_circuit_board), 2026.*

## Where this came from

| Source | Year | Why it may be copied |
|---|---|---|
| [Wikipedia: Troubleshooting](https://en.wikipedia.org/wiki/Troubleshooting) | 2026 | Creative Commons BY-SA 4.0 |
| [Wikipedia: Multimeter](https://en.wikipedia.org/wiki/Multimeter) | 2026 | Creative Commons BY-SA 4.0 |
| [Wikipedia: Printed circuit board](https://en.wikipedia.org/wiki/Printed_circuit_board) | 2026 | Creative Commons BY-SA 4.0 |

## Read next

Useful works that are not clearly free to copy.

- [Practical Electronics Handbook, 6th edition, Ian R. Sinclair and John Dunton (Elsevier/Newnes)](https://archive.org/details/fe_Practical_Electronics_Handbook_6_Edition), 
- [Amstrad PPC 512S/512D and PPC 640S/640D Personal Portable Computer Service Manual (no author shown)](https://archive.org/details/amstrad-ppc-512-s512d-ppc-54064-0D-ppc-service-manual), 
- [IBM Mobile Systems S82G-1501-01 Hardware Maintenance Manual Vol 1 (1995)](https://archive.org/details/ibm-service-manual-doo), 
- [IBM Mobile Systems HMM Vol 1 (1995); same text as Book 2, file labeled Compaq](https://archive.org/details/compaq-service-manual-cl57-1405x-45sl-n51xx-series.pdf), 
- [Amiga Computer Model 1000 Assembly Level Repair, Commodore-Amiga (1985)](https://archive.org/details/Amiga_Computer_Model_1000_Assembly_Level_Repair_1985_Commodore), 1985
- [Atari 600XL Computer Field Service Manual, Rev 1 (1983)](https://archive.org/details/Atari600XLComputerFieldServiceManualRev1), 1983
- [AN/GRR-17 R-1490 Shortwave receiver Operation and Maintenance Manual (1968)](https://archive.org/details/tm-05866-a-15-sep-1968), 1968
- [Technical Service Manual for Micromoog/Multimoog synthesizers (Manual No. 993 040188 002), Moog](https://archive.org/details/synthmanual-moog-micromoog-and-multimoog-service-notes), 
