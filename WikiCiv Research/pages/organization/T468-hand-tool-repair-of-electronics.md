# Hand-tool repair of electronics

> Every passage below was copied by a script from the source named under it. An AI chose the passages and wrote only the headings.
> No human expert has checked the choice. Scanned books can contain misread letters and numbers.

## Capacitor polarity and explosion danger

> Electrolytic capacitors are polarized components because of their asymmetrical construction and must be operated with a higher potential (i.e., more positive) on the anode than on the cathode at all times. For this reason the polarity is marked on the device housing. Applying a reverse polarity voltage of more than 1 - 1.5 volts, or a voltage exceeding the maximum rated working voltage, can damage the dielectric causing catastrophic failure of the capacitor itself.
>
> Failure of electrolytic capacitors can result in an explosion or fire, potentially causing damage to other components as well as injuries. Bipolar electrolytic capacitors which may be operated with either polarity are also made, using special constructions with two anodes connected in series. A bipolar electrolytic capacitor can be made by connecting two normal electrolytic capacitors in series, anode to anode or cathode to cathode, along with diodes.
>
> *[Wikipedia: Electrolytic capacitor](https://en.wikipedia.org/wiki/Electrolytic_capacitor), 2026.*

## Spotting and testing failed capacitors

> When examining a failed electronic device, the failed capacitors can easily be recognized by clearly visible symptoms that include the following:
>
> *Bulging of the vent on top of the capacitor. (The "vent" is stamped into the top of the casing of a can-shaped capacitor, forming a seam that is meant to split to relieve pressure build-up inside, preventing an explosion.) This bulging is colloquially known as a pregnant capacitor. *Ruptured or cracked vent, often accompanied by visible crusty rust-like brown or red dried electrolyte deposits.
>
> *Capacitor casing sitting crooked on the circuit board, caused by the bottom rubber plug being pushed out, sometimes with electrolyte having leaked onto the motherboard from the base of the capacitor, visible as dark-brown or black surface deposits on the PCB. The leaked electrolyte can be confused with thick elastic glue sometimes used to secure the capacitors against shock. A dark brown or black crust up the side of a capacitor is invariably glue, not electrolyte. The glue itself is harmless.
>
> *[Wikipedia: Capacitor plague](https://en.wikipedia.org/wiki/Capacitor_plague), 2026.*

> The electrical characteristics of a failed electrolytic capacitor with an open vent are the following: *capacitance value decreases to below the rated value *ESR increases to very high values.
>
> Electrolytic capacitors with an open vent are in the process of drying out, regardless of whether they have good or bad electrolyte. They always show low capacitance values and very high ohmic ESR values. Dry e-caps are therefore electrically useless.
>
> E-caps can fail without any visible symptoms. Since the electrical characteristics of electrolytic capacitors are the reason for their use, these parameters must be tested with instruments to definitively decide if the devices have failed. But even if the electrical parameters are out of their specifications, the assignment of failure to the electrolyte problem is not a certainty.
>
> *[Wikipedia: Capacitor plague](https://en.wikipedia.org/wiki/Capacitor_plague), 2026.*

> All electrolytic capacitors with non-solid electrolyte age over time, due to evaporation of the electrolyte. The capacitance usually decreases and the ESR usually increases. The normal lifespan of a non-solid electrolytic capacitor of consumer quality, typically rated at 2000 h/85 °C and operating at 40 °C, is roughly 6 years. It can be more than 10 years for a 1000 h/105 °C capacitor operating at 40 °C. Electrolytic capacitors that operate at a lower temperature can have a considerably longer lifespan.
>
> The capacitance should normally degrade to as low as 70% of the rated value, and the ESR increase to twice the rated value, over the normal life span of the component, before it should be considered as a "degradation failure". The life of an electrolytic capacitor with defective electrolyte can be as little as two years. The capacitor may fail prematurely after reaching approximately 30% to 50% of its expected lifetime.
>
> *[Wikipedia: Capacitor plague](https://en.wikipedia.org/wiki/Capacitor_plague), 2026.*

## Capacitors after long storage

> All electrolytic capacitors are "aged" during manufacturing by applying the rated voltage at high temperature for a sufficient time to repair all cracks and weaknesses that may have occurred during production. However, a particular problem with non-solid aluminium models may occur after storage or unpowered periods. Chemical processes (corrosion) can weaken the oxide layer, which may lead to a higher leakage current.
>
> Most modern electrolytic systems are chemically inert and do not exhibit corrosion problems, even after storage times of two years or longer. Non-solid electrolytic capacitors using organic solvents like GBL as electrolyte do not have problems with high leakage current after prolonged storage. They can be stored for up to 10 years without problems
>
> *[Wikipedia: Electrolytic capacitor](https://en.wikipedia.org/wiki/Electrolytic_capacitor), 2026.*

## Soldering irons and heat damage

> The electric soldering iron is widely used for hand-soldering, consisting of a heating element in contact with the "iron" (a larger mass of metal, usually copper) which is in contact with the working tip made of copper. Usually, soldering irons can be fitted with a variety of tips, ranging from blunt, to very fine, to chisel heads for hot-cutting plastics rather than soldering. Plain copper tips are subject to erosion/dissolution in hot solder, and may be plated with pure iron to prevent that. The simplest irons do not have temperature regulation.
>
> Small irons rapidly cool when used to solder to, say, a metal chassis, while large irons have tips too cumbersome for working on printed circuit boards (PCBs) and similar fine work. A 25-watt iron will not provide enough heat for large electrical connectors, joining copper roof flashing, or large stained-glass lead came. On the other hand, a 100-watt iron may provide too much heat for PCBs. Temperature-controlled irons have a reserve of power and can maintain temperature over a wide range of work.
>
> *[Wikipedia: Soldering](https://en.wikipedia.org/wiki/Soldering), 2026.*

> Using a tool with too high a temperature can damage sensitive components, but protracted heating by a tool that is too cool or under powered can also cause heat damage. Excessive heating of a PCB may result in delamination — the copper traces may actually lift off the substrate, particularly on single sided PCBs without through hole plating.
>
> While hand-soldering, a heat sink, such as a crocodile clip, may be used on the leads of heat-sensitive components to reduce heat transfer to the components and avoid damaging them. This is especially applicable to germanium parts.
>
> The heat sink limits the temperature of the component body by absorbing and dissipating heat, by reducing the thermal resistance between the component and the air. Meanwhile, the thermal resistance of the leads maintains the temperature difference between the part of the leads being soldered and the component body. Thus, the leads become hot enough to melt the solder while the component body remains cooler. The heat sink will mean the use of more heat to complete the joint, since heat taken up by the heat sink will not heat the work pieces.
>
> *[Wikipedia: Soldering](https://en.wikipedia.org/wiki/Soldering), 2026.*

## Making a sound solder joint

> For attachment of electronic components to a PCB, proper selection and use of flux helps prevent oxidation during soldering; it is essential for good wetting and heat transfer. The soldering iron tip must be clean and pre-tinned with solder to ensure rapid heat transfer.
>
> Electronic joints are usually made between surfaces that have been tinned and rarely require mechanical cleaning, though tarnished component leads and copper traces with a dark layer of oxide passivation (due to aging), as on a new prototyping board that has been on the shelf for about a year or more, may need to be mechanically cleaned.
>
> To simplify soldering, beginners are usually advised to apply the soldering iron and the solder separately to the joint, rather than the solder being applied directly to the iron. When sufficient solder is applied, the solder wire is removed. When the surfaces are adequately heated, the solder will flow around the workpieces. The iron is then removed from the joint.
>
> Unless all metal surfaces have been properly cleaned, fluxed, and brought above the melting temperature of the solder used, the result may be an unreliable ("cold solder") joint, even though its appearance may suggest otherwise. An unreliable joint may function for its intended purpose temporarily but will have a likelihood of failure.
>
> Excess solder, unconsumed flux and residue is sometimes wiped from the soldering iron tip between joints. The tip of the bit (commonly iron plated to reduce erosion) is kept wetted with solder ("tinned") when hot to assist soldering, and to minimize oxidation and corrosion of the tip itself.
>
> After inserting a through-hole mounted component, the excess lead is cut off, leaving a length of about the radius of the pad.
>
> *[Wikipedia: Soldering](https://en.wikipedia.org/wiki/Soldering), 2026.*

> The most common defect when hand-soldering results from the parts being joined not exceeding the solder's liquidus temperature, resulting in a "cold solder" joint. This is usually the result of the soldering iron being used to heat the solder directly, rather than the parts themselves. Properly done,
>
> the iron heats the parts to be connected, which in turn melt the solder, guaranteeing adequate heat in the joined parts for thorough wetting. If using solder wire with an embedded flux core, heating the solder first may cause the flux to evaporate before it cleans the surfaces being soldered.
>
> A cold-soldered joint may not conduct at all, or may conduct only intermittently. Cold-soldered joints also happen in mass production, and are a common cause of equipment which passes testing, but malfunctions after sometimes years of operation.
>
> A "dry joint" occurs when the cooling solder is moved. Since non-eutectic solder alloys have a small plastic range, the joint must not be moved until the solder has cooled down through both the liquidus and solidus temperatures. Dry joints often occur because the joint moves when the soldering iron is removed from the joint. They are weak mechanically and poor conductors electrically.
>
> *[Wikipedia: Soldering](https://en.wikipedia.org/wiki/Soldering), 2026.*

## Checking and reworking joints

> The lower melting point of solder means it can be melted away from the base metal, leaving it mostly intact, though the outer layer will be "tinned" with solder. Flux will remain which can easily be removed by abrasive or chemical processes. This tinned layer will allow solder to flow onto a new joint, resulting in a new joint, as well as making the new solder flow very quickly and easily.
>
> *[Wikipedia: Soldering](https://en.wikipedia.org/wiki/Soldering), 2026.*

## Where this came from

| Source | Year | Why it may be copied |
|---|---|---|
| [Wikipedia: Electrolytic capacitor](https://en.wikipedia.org/wiki/Electrolytic_capacitor) | 2026 | Creative Commons BY-SA 4.0 |
| [Wikipedia: Capacitor plague](https://en.wikipedia.org/wiki/Capacitor_plague) | 2026 | Creative Commons BY-SA 4.0 |
| [Wikipedia: Soldering](https://en.wikipedia.org/wiki/Soldering) | 2026 | Creative Commons BY-SA 4.0 |

## Read next

Useful works that are not clearly free to copy.

- [升级和维修指南 (Upgrade and Service Guide), Hewlett-Packard computer, 2006-2008 edition; author not printed](https://archive.org/details/manuallib-id-89211), 
- [升级和维修指南 (Upgrade and Service Guide), Hewlett-Packard, second volume; author not printed](https://archive.org/details/manuallib-id-89215), 
- [Practical Electronics Handbook, 6th edition, Ian R. Sinclair and John Dunton (Elsevier/Newnes)](https://archive.org/details/fe_Practical_Electronics_Handbook_6_Edition), 
- [Epson QX-10 Technical Manual: Troubleshooting (1983)](https://archive.org/details/bitsavers_epsonQX10QroubleshootingMay83_2689958), 1983
- [AN/GRR-17 R-1490 Shortwave receiver Operation and Maintenance Manual (1968)](https://archive.org/details/tm-05866-a-15-sep-1968), 1968
- [Technical Service Manual for Micromoog/Multimoog synthesizers (Manual No. 993 040188 002), Moog](https://archive.org/details/synthmanual-moog-micromoog-and-multimoog-service-notes), 
- [How to Repair and Maintain Your Apple Computer, All II Series Models incl. IIc (Gene B. Williams, Chilton, 1985)](https://archive.org/details/How_to_Repair_and_Maintain_Your_Apple_Computer_Gene_Williams), 1985
- [Power Supply Principles (UEEEC0075), TAFE NSW, v2, Barry Duncan](https://archive.org/details/tafe-nsw-power-supply-principles-ueeec0075-2022-v2), 2022
