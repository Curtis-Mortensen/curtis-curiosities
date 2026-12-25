# When is electricity worth the work for a community, and what should it be used for first?

> Written by a small AI model from 10 sources. Every quote was found word for word in its source,
> and a second model checked each line against its quotes. A larger AI model then read it for missing dangers and added the reviewer's notes, but did not check every line.
> No human expert has checked it. The source itself may be wrong or out of date. Have an expert check anything dangerous.

## Reviewer's safety notes

From a larger AI model's general knowledge, not from a quoted source.

- The voltage, current and cable limits come from the manual of one controller. Use the limits printed on your own equipment.
- Solar panels make power whenever there is light, and direct current makes long arcs. Cover the panels before working on the wires. Lead-acid batteries give off explosive hydrogen, so ventilate them.

## Short answer
- Plan for productive end-uses, not only household access [F83]. Pairing a daytime high-load user, such as a processing plant, with household evening demand improves micro-hydro cost efficiency [F105].
- Estimate daily energy before buying anything: number of units × rated watts × hours per day [F35]. A 1000 W pump run 0.5 h/day needs 500 Wh/day [F33, F35]. A 150 W refrigerator run 24 h/day needs 3,600 Wh/day [F34, F35].
- Cut the load first. Do an energy audit [F65]. Fluorescent lighting and power switches can greatly reduce a plant's load [F66].
- In the Syahgel PVsyst design, battery autonomy is 1 day and battery DoD is 80% [F53].
- Budget micro-hydro at $1,200 to $6,000 per installed kW (typical range cited in the document). According to RetScreen Canada, about 75% of costs are site specific [F98].

## Dangers
- Solar arrays may produce high open-circuit voltage. Disconnect breakers or fuses before wiring [F3].
- Never connect an array above 120 V, the maximum PV voltage for these controllers [F2].
- Connect the battery first, then the load, and the solar panel last [F4].
- LiFePO4 and lithium batteries without a protection board risk fire or explosion [F6].
- Enter custom battery parameters exactly as the battery manual states. Wrong values can damage the battery [F5].
- Use at least 7 AWG (10 mm²) copper cable for the 40 A charging current of the LTM4840, and follow national and local electrical rules [F1].
- The controller is not waterproof. Install it indoors [F11].

## The fork

| If you see or measure this | Do this | Facts |
|---|---|---|
| Properly sized diesels run at low load much of the time | Add batteries; this is likely cost-effective. In the Lonthoir case, projected savings of 1 to 5 cents/kWh were not measured. Cost-effectiveness of adding wind/solar depends on resource and fuel price. | F69, F71 |
| Load peaks exceed a diesel's rating although the average evening load is below it (Lonthoir: 140 kW diesel) | Add a 20 kW converter with a battery bank to cover fluctuations, so a second 100 kW diesel is unnecessary | F67, F68 |
| Diesels are oversized | Right-size generators. Better sizing alone can give significant improvement. | F70 |
| Diesel operating hours are high | Cut run hours. Maintenance cost is a direct function of hours run. | F72 |
| Power is needed above 20 kW | Use three-phase power. Single-phase is satisfactory only up to 20 kW. | F88 |
| Homes are scattered and direct wiring is too costly | Use a small battery supply, returned periodically to the power house for recharging | F89 |

## Energy needed per job
- Pumping: 1000 W × 0.5 h/day = 500 Wh/day, for the example pump [F33, F35].
- Cooling: a 150 W refrigerator running 24 h/day = 3,600 Wh/day [F34, F35].
- Electric heating: an example 30 × 50 ft house in Johnson City, Tennessee, has a December heating load of 3,173 kWh (3.75 kWh per degree-day × 846 degree-days); after subtracting a 186 kWh offset, auxiliary electricity is 2,987 kWh [F22].
- Lighting: in a pooled review of 12 low- and middle-income studies, off-grid electricity did not significantly change household lighting hours per day (SMD 0.16, p = 0.187; I² = 95.54%, substantial heterogeneity; all but two effect sizes rated high risk of bias) [F30].
- Agro-processing: an agro-processing plant is one of the loads served in Camata, Bolivia, whose micro-hydro system supplies 27 kW in total to homes, a police station, a school and the plant [F101].

## What a small set really gives per day
- Micro-hydro: a 10 m head with 0.3 m³/s flow gives about 14.7 kW at 50% overall efficiency [F86].
- Rough rule for a few-kW system: realistic output ≈ theoretical power × 0.50 [F85]. The 14.7 kW example already includes 50% efficiency [F86].
- Real sites: La Pita del Carmen, Nicaragua, delivers 120,000 kWh/year, about 329 kWh/day on average [F100]. Chel, Guatemala, gives 110 kW for 440 homes [F99].
- Solar: Kurkheta averages 5.85 kWh/m² per day [F37]. Syahgel is designed at 5.54 kWh/m² per day [F51]. The Syahgel PVsyst design assumes 6% system losses from wiring, mismatch and soiling [F52].
- Koopgarh's solar array (168 kW) generates between 80 and 200 kWh from 06:00 to 18:00 [F41, F42]. PV supplies 92.7% of its energy and wind 7.29% [F40].
- Wind: average speeds are 4.90 m/s at Koopgarh [F38] and 4.86 m/s at Kurkheta [F39].
- Engine: one community's base load was about 60 kW, running only 13 hours a day (5 p.m. to 6 a.m.). This is not a general rule [F64].
- Solar home systems: entry-level costs start from USD 95 [F60].

## Work, parts and skills to keep it running
- The community should do its own maintenance. Hiring an outside vendor is not financially feasible [F46].
- Train educated youth from the community to look after the system [F47].
- Micro-hydro upkeep is usually done by trained local craftspeople [F91]. Routine maintenance can generally be done by one part-time operator [F94].
- Choose a technician for system knowledge, not family ties [F31].
- Keep spare parts in offices no more than a few kilometers from the project area [F26].
- Check terminal connections regularly and remove dust from the heat sink [F8].
- At the controller, disconnect panel and battery if it will be unused for a long time [F7].
- Angle the debris filter so it is mostly self-cleaning. It still needs regular cleaning [F95].
- Replacement plan (Syahgel model): inverters about every 10 years, batteries every 1 to 5 years, panels assumed to last 25 years [F57].
- In the Syahgel study, annual microgrid maintenance is around $4,000 [F58]. A separate wind-turbine study assumed O&M of 0.82 USD/year per kW installed [F44].

## Jobs better done by hand, animals or direct water and wind power
- Heat: a single-glazed solar air heater delivered about 20,000 Btu/day averaged over six December days at 96.1 cfm [F13].
- Its fan cost less than $0.05 per week at 1981 rates [F14]. In the CAC-DOE test procedure, the thermostat was set to 75°F and the fan was verified on when panel air was warmer than building air [F15].
- Caulking the glazing can raise performance at little cost [F16].
- At 1981 rates ($0.04/kWh) and an estimated collector cost of $86 after the 40% tax credit, one collector pays back in about 2.5 to 3 heating seasons in the TVA region. This excludes maintenance [F24].

## Community size and why small grids fail
- Community sizes: Kurkheta has 200 households and about 1,200 people [F36]. La Pita has about 400 people [F108]. The Syahgel community has 30 households [F63].
- Renewable systems cannot run at the high plant load factor of conventional plants, so efficiency matters more [F50].
- Load fluctuations can exceed a 140 kW diesel's rating even when the average evening load stays below it [F68].
- Check whether the transmission line can carry a larger load before reconnecting. Upgrades may be required [F106].
- Subsidies and interest-free loans can improve household affordability by up to 75% in the Syahgel case [F61].
- Prepayment metering in a Kenyan microgrid led to 97% of bills being paid on time [F27].
- Give donor funds to operators as short-term loans rather than direct subsidies [F32].
- Limit each domestic connection's current so the supply cuts out when exceeded. This keeps grid costs low for low-income households [F90].

## Test it yourself

**Test 1: Daily load.** Tools: appliance nameplates, a watch, a notebook, a pencil.
1. Write each appliance and its rated power in watts [F35].
2. Write the hours it will run per day [F35].
3. For each line, multiply units × watts × hours [F35].
4. Add the lines. The total is the daily energy to be served [F35].
- Read: compare the total with daily output. For example, La Pita averages about 329 kWh/day [F100].

**Test 2: Head for micro-hydro.** Tools: carpenter's level, five-foot calibrated pole (or a walking stride), notebook.
1. Mark the river and the planned powerhouse site [F96].
2. Pole method: set the level on top of the five-foot pole. Starting at the powerhouse site, walk toward the river, counting each stop made after the walker has risen five feet [F96].
3. Stride method: count strides from powerhouse to river, then multiply by stride length [F97].
4. Record river flow over at least one full year where possible [F87].
- Read: head is the vertical distance from the upstream water surface to the turbine [F103]. The stride method is a rough field estimate [F97].
- Read: a site with a small annual range of river flows is more feasible [F104].
- Read: for output, the rough 0.50 efficiency rule is given for small systems of a few kW rating [F85]. The 14.7 kW figure is a worked example at 10 m head and 0.3 m³/s flow [F86].

## Write down
- Date and place:
- Appliance, rated watts, hours per day (one line each):
- Daily energy total (Wh or kWh):
- Pole rises counted, or strides counted:
- Head (m or ft) and flow notes:
- Stride length:

## Still unknown
- Watts for lights and radios. The facts give no figures for them.
- Whether hand, animal or direct water and wind work beats electricity for milling or pumping.
- How accurate your head and load estimates will be. No fact gives error rates for them.
- What causes small grids to fail, and what size threshold to avoid. The facts do not say.

## Sources

| # | Source | Licence as found (check before reuse) |
|---|---|---|
| S1 | [LTM Series MPPT Solar Charge Controller User Manual (2026), no author](https://archive.org/details/manuals-plus-ltm-series-mppt-solar-charge-controller-user-manual-837598f9) | not stated |
| S2 | [CAC-DOE Solar Air Heater Test Report, TVA/OP/ECR-82/30 (Tennessee Valley Authority, 1981)](https://www.osti.gov/biblio/7098717) | not stated (the document says "DISTRIBUTION OF THIS DOCUMENT IS UNLIMITED" and includes a U.S. Government disclaimer, bu |
| S3 | [Improving Energy Access, Climate and Socio-Economic Outcomes Through Off-Grid Electrification Technologies: A Systematic Review.](https://europepmc.org/article/PMC/PMC12355195) | The document states: "This is an open access article under the terms of the http://creativecommons.org/licenses/by/4.0/  |
| S4 | [Optimising hybrid renewable energy systems for remote tribal villages: A techno-economic case study from central and Eastern India.](https://europepmc.org/article/PMC/PMC13043760) | Creative Commons Attribution 4.0 International License (CC BY 4.0), stated as "This article is licensed under a Creative |
| S5 | [The Role of Decentralized Renewable Energy for Rural Electrification. Maharashtra case study, India](https://openalex.org/W1954148077) | Copyright © Anand Deshmukh, IIIEE, Lund University. All rights reserved. The document may be used for informational purp |
| S6 | [Economic Analysis and Policy Reform Strategies for Decentralized Solar PV in Rural Electrification](https://doi.org/10.3390/su18073275) | not stated |
| S7 | [Induction generator-induction motor wind-powered pumping system](https://www.osti.gov/biblio/570107) | not stated. The header contains a truncated distribution notice ("DISTRIBUTION OF THIS DOCUMENT IS UNLIMITE"), which is  |
| S11 | [Decentralized Renewable Hybrid Mini-Grids for Rural Communities: Culmination of the IREP Framework and Scale up to Urban Communities](https://www.appropedia.org/Decentralized_Renewable_Hybrid_Mini-Grids_for_Rural_Communities:_Culmination_of_the_IREP_Framework_and_Scale_up_to_Urban_Communities) | CC-BY-SA-4.0 |
| S13 | [Practical Action/Microhydro power](https://www.appropedia.org/Practical_Action/Microhydro_power) | CC-BY-SA-3.0 (as stated in the document's Page data: "License / CC-BY-SA-3.0") |
| S14 | [Practivistas Chiapas/Projects/Micro hydro feasibility study](https://www.appropedia.org/Practivistas_Chiapas/Projects/Micro_hydro_feasibility_study) | not stated |

## Quotes behind each fact

- **F1** (S1): "For 40A current, minimum 7AWG/10mm² cable should be used."
- **F2** (S1): "Max PV Voltage: 120V Max Charging Current: 30A/40A Max Load Current: 30A"
- **F3** (S1): "Solar arrays may produce high open-circuit voltages. Disconnect circuit breakers or fuses before wiring."
- **F4** (S1): "Connect battery first, then load, and finally solar panel."
- **F5** (S1): "please fill in the values strictly according to the battery manual."
- **F6** (S1): "LiFePO4 and Lithium batteries must have protection boards, otherwise there is risk of fire or explosion."
- **F7** (S1): "If the controller is not used for a long time, disconnect the solar panel and battery connections to prevent battery over-discharge damage."
- **F8** (S1): "Regularly check if there is dust accumulation on the controller heat sink, keep the heat sink clean to ensure good heat dissipation."
- **F11** (S1): "The controller is not waterproof. Install and use the controller indoors."
- **F13** (S2): "Tested in its as-shipped configuration at 96.1 cfm (3 cfm/ft^), the useful energy delivered averaged 20,000 Btu/day for six days in December."
- **F14** (S2): "The operating cost of the fan was insignificant, being less than $0.05/week."
- **F15** (S2): "Adjust thermostat for 75° F. .Verify fan on when panel air is warmer than air in the building."
- **F16** (S2): "Simple improvements in construction, such as caulking of the glazing, could increase collector performance at little cost."
- **F22** (S2): "Qioad= 3.75 kWh/DD x 846 DD. = 3,173 kWh"
- **F24** (S2): "Based on 1981 electrical rates of $0.04/kWh, 2-1/2 to 3 heating seasons are required to pay back the initial cost of one collector in the TVA region."
- **F26** (S3): "The POs therefore tend to hold spare parts in offices within no more than a few kilometers from the project area"
- **F27** (S3): "In response, the project changed to a pre‐payment metering system, which resolved the non/late‐payment problem, with 97% of bills being paid on time"
- **F30** (S3): "The overall average weighted effect was small and positive but not statistically significant ( SMD ^ = 0.16; 95% CI: −0.08 to 0.40; p = 0.187)."
- **F31** (S3): "a village chief appointed a family member to the paid role of system technician"
- **F32** (S3): "the strategic use of donor funds to provide short‐term loans to programme operators, rather than direct subsidies, aimed to create a sustainable SHS market"
- **F33** (S4): "Water Pump | 1 | 1000 | 0.5 | 1 | 1000 | 0.5"
- **F34** (S4): "Refrigerator | 1 | 150 | 24 | 1 | 150 | 24"
- **F35** (S4): "the product of the appliance quantity, rated power, and average daily operating hours"
- **F36** (S4): "the village comprises 200 households with a total population of approximately 1,200"
- **F37** (S4): "receives an average yearly Global Horizontal Irradiance (GHI) of 5.85 kWh/m²/day"
- **F38** (S4): "the site has an average yearly wind speed of 4.90 m/s"
- **F39** (S4): "the site’s average wind speed is 4.86 m/s per year"
- **F40** (S4): "The wind turbine contributed 7.29% of the total energy requirement, whereas the PV system generated 92.7%."
- **F41** (S4): "a 168-kW flat-plate PV, system converter, and 18-kW wind turbine"
- **F42** (S4): "the solar panel generates between 80 and 200 kWh between 06:00 and 18:00 IST"
- **F44** (S4): "the cost for operation and maintenance was assumed to be 0.82 USD/year per kW installation"
- **F46** (S5): "It would not be financially feasible to hire external vendor to take care of the system."
- **F47** (S5): "Educated youth from the community can be trained so that they get employment and system will also be taken care off efficiently."
- **F50** (S5): "Since RE can not operate at high plant load factor (PLF) as conventional plant could be."
- **F51** (S6): "Average annual GHI 5.54 kWh/m2 /day"
- **F52** (S6): "System losses 6% (wiring, mismatch, soiling)"
- **F53** (S6): "Battery autonomy 1 day Battery DoD 80%"
- **F57** (S6): "Component lifetimes Panels: 25 yrs; Inverters: 10 yrs; Batteries: 1–5 years"
- **F58** (S6): "the annual maintenance cost is around $4000 for a community microgrid"
- **F60** (S6): "with entry-level costs starting from USD 95"
- **F61** (S6): "Financing mechanisms, including subsidies and interest-free loans, can improve affordability by up to 75%"
- **F63** (S6): "Expected savings are $51.5 per house and a total of $1545 at the community level each year."
- **F64** (S7): "The town has power for 13 hours a day, from 5 p.m. to 6 a.m., and a base load of approximately 60 kW"
- **F65** (S7): "An energy audit of a community should be conducted prior too, or as part of, any retrofitting plan to identify energy saving opportunities."
- **F66** (S7): "In many cases, the load on a plant can be greatly reduced by incorporating energy savings measures like florescent lighting and power switches."
- **F67** (S7): "A 20-kW converter and battery bank combination covers these fluctuations and makes the second 100 kW diesel unnecessary"
- **F68** (S7): "During the evening, the average load never goes above the rating of the 140-kW diesel, but fluctuations in the load do."
- **F69** (S7): "The projected savings ranged from 1 to 5 cents for each kilowatt-hour produced."
- **F70** (S7): "In many systems the diesels are oversized and significant improvements are possible merely through improved genset sizing."
- **F71** (S7): "When even properly sized diesels operate at low loading much of the time, the addition of batteries is likely to be cost effective."
- **F72** (S7): "the maintenance costs are a direct function of operating hours, this will reduce the required maintenance expense of the system."
- **F83** (S11): "Transcending mere electricity access, electricity is provided for productive uses (considering disaggregated end-uses)"
- **F85** (S13): "A rough guide used for small systems of a few kW rating is to take the overall efficiency as approximately 50%. Thus, the theoretical power must be multiplied by 0.50 for a more realistic figure."
- **F86** (S13): "Example: A turbine generator set operating at a head of 10 meters with a flow of 0.3 cubic meters per second will deliver approximately, (9.81 x 0.50 x 0.3 x 10 =) 14.7 kilowatts of electrical power."
- **F87** (S13): "Flow data should be gathered over a period of at least one full year where possible, so as to ascertain the fluctuation in river flow over the various seasons."
- **F88** (S13): "Single-phase power is satisfactory on small installations up to 20kW, but beyond this, 3-phase power is used to reduce transmission losses and to be suitable for larger electric motors."
- **F89** (S13): "can be supplied by means of batteries which are returned periodically to the power house for recharging - this system is common where the cost of direct electrification is prohibitive due to scattered housing"
- **F90** (S13): "Load limited supply. Load limiters work by limiting the current supplied to the consumer to a prescribed value. If the current exceeds that value then the device automatically disconnects the power supply."
- **F91** (S13): "Operation and maintenance is usually carried out by trained local craftspeople."
- **F94** (S14): "These tasks can generally be completed by one part time operator."
- **F95** (S14): "By installing the filter at an angle the filter will be mostly self-cleaning."
- **F96** (S14): "The way we measured head was to use a carpenter's level and a calibrated pole five feet long."
- **F97** (S14): "By multiplying the amount strides taken by the length of the walker's stride, we were able to determine the amount of available head from the river to the powerhouse."
- **F98** (S14): "The typical range in cost is $1,200 to $6,000 per installed kW."
- **F99** (S14): "The micro-hydro power system was built in 2000 and provides 110 kilowatts of power for 440 homes."
- **F100** (S14): "The micro-hydro system on the La Pita River began operating in 2000 and provides the people with 120,000 kWh per year."
- **F101** (S14): "The hydro installation provides 27 kilowatts of power that provides electricity to homes, a police station and a school"
- **F103** (S14): "head is a measurement of water pressure that comes from the the vertical distance between the upstream water surface and the turbine connected downstream."
- **F104** (S14): "A more feasible location for siting a micro-hydro system has a small annual range of flows (as opposed to an area with a wide range of slows between seasons)."
- **F105** (S14): "where there are high load requirements (ideally, industry during the day and domestic needs at night)"
- **F106** (S14): "Upgrades to the transmission line system may be required as the new load may be more than when the system was originally in place."
- **F108** (S14): "The community of La Pita del Carmen is located in northern Nicaragua and has a population of about 400."

