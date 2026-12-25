# How few animals can we start a herd with, and how do we avoid inbreeding?

> Written by a small AI model from 8 sources. Every quote was found word for word in its source,
> and a second model checked each line against its quotes. No larger model has reviewed the whole card yet.
> No human expert has checked it. The source itself may be wrong or out of date. Have an expert check anything dangerous.

## Short answer

- The facts give no minimum herd size for safe start-up. A full N'Dama nucleus held about 400 breeding females and 5 or 6 bulls, a scale reference, not a minimum [F1].
- A normal male-female ratio is about 4–10% bulls in Malawi Zebu herds. When most cows in the herd are on heat at the same time, bulls become inefficient even at that ratio [F45].
- For domestic livestock populations that do not mate randomly and have many more breeding females than males, estimate effective size with Ne = 4MF/(M+F), where M is males and F is females. Example: 2 bulls and 20 females give 4×2×20/22 ≈ 7.3 [F44].
- In a simulated Smith (1977)-style closed scheme with a semen bank, where only generation-zero sires were used for later dams, steady-state average coancestry was .192, .116 and .058 for 6, 10 and 20 animals born per generation [F65, F66].
- With pedigree known, mate the least related animals to keep offspring inbreeding low [F69].

## Dangers

- Too few bulls: cows lose heat without being served, which is reproductive waste [F51].
- Most cows in heat at the same time: bulls become inefficient [F52].
- Recycling breeding stock within a small community with small herds can increase inbreeding [F58].
- Sharing a bull between farms without strict health measures risks breeding diseases [F57].
- Lower body size, vigor or reproductive fitness can be signs of inbreeding depression [F88].

## The fork

| If you see or measure this | Do this | Facts |
|---|---|---|
| Cows coming into heat unserved, or no/insufficient bulls | Add bulls; 4–10% bulls is described as normal in Malawi Zebu, but bulls become inefficient when most cows are on heat at the same time | F45, F51 |
| A cow returns to heat | In the N'Dama program, within 21 days of first joining, send her back to the same bull so the sire is known. After 21 days, assign a bull at random | F6 |
| A bull has no recorded pedigree | Do not use him as a semen donor | F36 |
| Pedigrees are shallower than three generations or incomplete | Do not treat pedigree-based estimates as complete. Record pedigrees of stillborn and early-death animals | F13, F38, F92 |
| The same sires keep siring | In the N'Dama program, to increase effective population size, replace each sire with its best-performing son. Do not let any dam have more than one son used as a sire | F5 |
| Offspring show smaller size, weaker vigor or poorer fertility | Treat as possible inbreeding depression. Functional traits fell 3% to 5% per 10% rise in inbreeding coefficient across cited studies | F47, F88 |
| A new bull is coming from outside (NGEC or semen station) | Quarantine for at least 60 days, preferably 5 km from resident bulls; during quarantine, test at an accredited laboratory for TB, campylobacteriosis, leptospirosis, brucellosis, trichomoniasis, IBDV and BVDV; all recruited bulls need a normal karyotype certificate; exotic and crossbred bulls also need the listed genetic-disease tests | F24, F25, F41, F42 |

## Smallest useful numbers of males and females

- Bulls are typically used for about three years, depending on genetic merit, then sold to multiplier herds [F8].
- In the N'Dama breeding program, females are mated at around 4.5 years (54 months) and first calve at around 5.25 years (63 months) [F2].
- Malawi Zebu heifers under traditional management tend to calve first at about three years [F49].
- For Malawi Zebu in central Malawi, breed cows between July and December. Fertility peaks September to November [F50].
- For a proposed Malawi Zebu nucleus scheme, select at least 20 heifers per year [F53].

## What inbreeding costs and how to see it

- Under random mating with equal sexes and discrete generations, inbreeding rises by 1/(2N+1) per generation, where N is the number of animals. For N = 20 that is 1/41, about 0.024 per generation. This does not directly apply to herds that mate non-randomly [F46].
- A pedigree-based benchmark of 6.25% was used in pedigree beef cattle breeding. In Kumamoto Japanese Brown cattle, the average of 7.1% was above it [F86].
- A falling effective population size is a sign of rising inbreeding risk. Kumamoto fell to 25.5 [F87].
- Monitor the inbreeding coefficient over time where pedigree records exist [F3].

## Mating plans that keep a small herd healthy

- Select unrelated base animals when creating the starting group [F4].
- With pedigree known, use minimum coancestry mating so offspring inbreeding stays as low as possible [F69].
- Calculate matings for each animal by multiplying its contribution by the number of candidates, then round to integers. The default rounding point is 0.5, adjusted if totals do not match [F67, F68].
- Exchange working bulls between herds to limit inbreeding and raise heterozygosity [F54].
- Controlled mating, ram rotation and optimum-contribution approaches may help in long-term programs. They were not tested in the simulations [F77].
- Monitor relatedness alongside performance records [F85].
- Detect cows on heat with a vasectomised teaser bull kept with the herd [F7].

## Records to keep

1. Keep four record books: mating, calving, exit and treatment. Enter each record as soon as the information is available [F10].
2. Record the service sire and the served animal at each service [F40].
3. Give each animal a unique ID, given at birth, never reused and kept for life. One format is five digits, such as 99501 for the first animal born in 1999 into the Keneba herd [F39, F12].
4. Tag each animal in both ears. Replace a lost ear-tag immediately [F11].
5. Record the pedigree of stillborn animals and animals that die shortly after birth [F13].
6. A Kenyan smallholder survey of 50 households asked the breed of sire mated to the first cow and her heifers [F61].

## Bringing in new animals safely

- Quarantine new bulls for at least 60 days at a national genetic evaluation centre or semen station, preferably 5 km from resident bulls, with separate staff and equipment [F24, F25].
- During quarantine, have an accredited laboratory test for tuberculosis, leptospirosis, brucellosis, trichomoniasis, IBDV, BVDV and other listed diseases [F41].
- For exotic and crossbred bulls under genetic examination, require a normal karyotype certificate [F42].
- Choose sires free of negative recessive traits [F23].
- For contract or selected sires recruited to a genetic production centre, prefer genetic evaluations (genomic or progeny tested) with reliability of 70% or more [F15].
- Before admitting immigrant females, assess genetic merit, relatedness and replacement capacity together [F80]. Additional female migration can reduce the mean if immigrants have lower merit [F79].

## Test it yourself

**Test 1: Effective size check**

Tools: paper, pencil, and your herd records.

1. Count the males (M) in the population [F44].
2. Count the breeding females (F) in the same group [F44].
3. Calculate Ne = 4 × M × F ÷ (M + F), for populations that do not mate randomly and have many more breeding females than males. Example: 2 males and 20 females give 4×2×20 ÷ 22 ≈ 7.3 [F44].
4. Compare the result with schemes of 6, 10 and 20 animals born per generation. Those schemes reached steady-state average coancestry of .192, .116 and .058 in simulation, for a Smith (1977)-style semen-bank scheme where generation-zero sires were used on all later dams [F65, F66]. These are coancestry values, not Ne; the source does not convert between them.
- How often wrong: no error rate is given. The formula is stated for populations that do not mate randomly and have many more females than males, and the random-mating rate does not directly apply to non-random herds [F44, F46].

**Test 2: Pedigree depth check**

1. For each adult animal, write its sire and dam, then their sires and dams, going back three generations [F38].
2. Count the generations you could fill in for each animal [F38].
3. Mark any animal with fewer than three generations as incomplete. Do not treat estimates for it as complete [F38, F92].

## Write down

- Date and place:
- Breeding males (M):
- Breeding females (F):
- Ne (4MF/(M+F)):
- Generations recorded per animal (incomplete ones):
- Bull share (% of herd):

## Still unknown

- The minimum herd size to start safely [F1].
- An acceptable inbreeding threshold for your herd. The 6.25% individual-level benchmark is commonly used in pedigree beef cattle breeding [F86], but it applies to individuals, not herds. For Guilan sheep, the highest-response simulated scenarios did not consistently have the lowest homozygosity [F83]; the excerpt gives no homozygosity threshold.
- How accurate the Ne estimate is in your herd. No accuracy figure is given [F44].
- Whether controlled mating or optimum-contribution approaches work in small herds. They were not tested [F77].

## Sources

| # | Source | Licence as found (check before reuse) |
|---|---|---|
| S1 | [Sustainable management of globally significant endemic ruminant livestock in West Africa: Guidelines for the replication and improvement of the N’Dama cattle breeding program of The Gambia](https://cgspace.cgiar.org/handle/10568/34826) | Document states it is licensed under Creative Commons Attribution-Noncommercial-Share Alike 3.0 Unported (ILRI, 2013). |
| S2 | [Guidelines procedures and protocols for genetic evaluation and certification of breeding bulls and dams in Uganda](https://cgspace.cgiar.org/handle/10568/172498) | not stated |
| S3 | [Certification standards for bulls and bull dams](https://cgspace.cgiar.org/handle/10568/163716) | CC BY 4.0 (©2024 ILRI, Creative Commons Attribution 4.0 International License) |
| S4 | [Conserving and managing the biodiversity of Malawian farm animal genetic resources: A case of Malawi zebu cattle](https://cgspace.cgiar.org/handle/10568/4046) | not stated |
| S5 | [Breed preferences and breeding practices in smallholder dairy systems of the central highlands of Kenya](https://cgspace.cgiar.org/handle/10568/1576) | not stated |
| S6 | [Managing inbreeding in selection and genetic conservation schemes of livestock](https://doi.org/10.18174/192198) | not stated |
| S7 | [Optimization of open and closed nucleus breeding schemes for genetic improvement of Guilan sheep: A stochastic simulation study.](https://europepmc.org/article/PMC/PMC13886529) | This is an open access article under the CC BY license (http://creativecommons.org/licenses/by/4.0/). |
| S8 | [Analysis of Inbreeding, Population Structure, and Genetic Diversity in the Kumamoto Sub-Breed of Japanese Brown Cattle.](https://europepmc.org/article/PMC/PMC13508848) | This article is an open access article distributed under the terms and conditions of the Creative Commons Attribution (C |

## Quotes behind each fact

- **F1** (S1): "An active breeding stock of 400 females and 5 or 6 bulls, with a total number of animals at any one time of"
- **F2** (S1): "Females are mated at around 4.5 years (54 months) of age, first calf at 5.25 years (63 months) of age, and have"
- **F3** (S1): "That inbreeding coefficient of animals are calculated, for example at the same time as the genetic evaluation, so rates of inbreeding can be monitored."
- **F4** (S1): "The selection of unrelated animals is also recommended as this is important in the control of inbreeding rates."
- **F5** (S1): "in order to increase the effective population size, sires are replaced by their best performing son, and no dam has more than one son used as a sire"
- **F6** (S1): "If the cow returns to heat with 21 days of the first joining it is returned to the same bull"
- **F7** (S1): "Cows on heat are detected using a vasectomized teaser bull which is"
- **F8** (S1): "Breeding bulls are typically used for three years (depending on the genetic merit of the bull), and then sold to multiplier herds."
- **F10** (S1): "Four books (a mating record book, a calving book, an exit book, and a treatment book) are maintained, with records entered directly into these books immediately"
- **F11** (S1): "That double-identification of animals , for example an ear-tag in both ear, is practised"
- **F12** (S1): "Thus ‘99501’ would be used for the first animal born in 1999 into the Keneba herd"
- **F13** (S1): "important to record the pedigree of animals that were still-born, or who died shortly after birth."
- **F15** (S2): "Genetically evaluated (genomic or progeny tested) with reliability of 70% and above"
- **F23** (S2): "Free of any negative recessive traits."
- **F24** (S2): "A quarantine period of minimum 60 days is compulsory before bringing new bulls into the NGEC and semen station."
- **F25** (S2): "In the quarantine station, new animals shall be housed for a minimum of 60 days in a place which is effectively separated and away from (preferably at a distance of 5 km) the facilities occupied by resident bulls."
- **F36** (S3): "If the bull does not have a recorded pedigree, the bull should not be used as a semen donor."
- **F38** (S3): "it is recommended that evaluations include a minimum of three generations of pedigree"
- **F39** (S3): "Each animal’s ID should be unique to that animal, given to the animal at birth, never be used again for any other animal and be used throughout the life of the animal."
- **F40** (S3): "The parentage of an animal shall be recorded by identifying and recording the service sire and the served animal at the time of service."
- **F41** (S3): "During quarantine, bulls should be tested by an accredited laboratory for tuberculosis, campylobacteriosis, leptospirosis, brucellosis, trichomoniasis, infectious bursal disease virus (IBDV), bovine viral diarrhoea virus (BVDV) etc."
- **F42** (S3): "No chromosomal defects (normal karyotype certificate)."
- **F44** (S4): "the “effective population size” Ne is usually much lower than the number of animals in the population: Ne = 4MF/(M+F), where M and F are the numbers of males and females, respectively"
- **F45** (S4): "Even when the male-female ratio in the herd could be what is referred to as normal (4 to 10% of the herd being bulls), in such events the bulls become inefficient."
- **F46** (S4): "In a random mating population of N individuals, with equal number of males and females and discrete generations, the increase in inbreeding per generation is a simple function of the population size: 1/(2N+1)."
- **F47** (S4): "Many studies have shown that functional traits deteriorate by 3% to 5% for every 10% increase in the inbreeding coefficient."
- **F49** (S4): "Under traditional management, the Malawi Zebu heifer tends to calve for the first time at approximately three years of age"
- **F50** (S4): "These results show that there is a distinct breeding season between July and December with the highest fertility falling between September and November."
- **F51** (S4): "In the event that there are no or insufficient bulls in the population, cows lose their heat without being served."
- **F52** (S4): "The other time when there is high reproductive wastage is the period when most of the cows in the herd are on heat at the same time."
- **F53** (S4): "At least 20 heifers would be selected per year into the nucleus scheme."
- **F54** (S4): "In order to avoid inbreeding and increase heterozygosity, a functioning bull exchange programme will have to be instituted."
- **F57** (S5): "Sharing of bulls requires stringent health preventive measures to control possible incidences of breeding diseases."
- **F58** (S5): "breeding stocks are recycled within the community (Bebe et al., 2000) with small population (small herd size), there are possibilities of increasing inbreeding rates in the population"
- **F61** (S5): "Respondents were asked about the breed of sire mated to the first owned dairy cow and the subsequent sire breeds mated to heifer progenies related to the first owned dairy cow."
- **F65** (S6): "schemes with 6, 10 or 20 male plus female animals born per generation"
- **F66** (S6): "steady state average coancestry of .192, .116 and .058, for schemes with 6, 10 and 20 animals per generation"
- **F67** (S6): "by multiplying the contributions of the sire (dam) by the number of selection candidates and rounding to integers"
- **F68** (S6): "Normally, the truncation point for rounding up versus down is .5,but if the total number of progeny does not sum to the intended number, the truncation point is adjusted"
- **F69** (S6): "Mate animals that are least related"
- **F77** (S7): "Selection can concentrate parental contributions, so long-term programs may benefit from controlled mating, ram rotation and optimum-contribution approaches"
- **F79** (S7): "If immigrants have lower mean genetic merit than the candidates they replace, additional female migration can reduce the nucleus mean"
- **F80** (S7): "Any operational recommendation would require joint assessment of immigrant genetic merit, relatedness, and replacement capacity."
- **F83** (S7): "The highest-response scenarios did not consistently exhibit the lowest homozygosity."
- **F85** (S7): "It would also need explicit monitoring of relatedness and genetic diversity, alongside farmer participation and implementation costs"
- **F86** (S8): "The corresponding average inbreeding coefficients reached 7.1% and 8.8%, values that were numerically higher than the 6.25% individual-level benchmark commonly used in pedigree beef cattle breeding [ 11 ]."
- **F87** (S8): "As reported by Honda et al. [ 10 ], the effective population size of Japanese Brown cattle had continuously declined to 25.5 in the Kumamoto sub-breed"
- **F88** (S8): "These changes can decrease body size, vigor, and reproductive fitness, a phenomenon known as inbreeding depression"
- **F92** (S8): "the utility of pedigree-based estimates is often limited by shallow pedigree depth, incomplete records, and uncontrolled mating"

