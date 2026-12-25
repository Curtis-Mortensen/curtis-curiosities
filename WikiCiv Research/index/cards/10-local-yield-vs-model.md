# How do I check New Zealand-style local yields against a model?

> Written by a small AI model from 8 sources. Every quote was found word for word in its source,
> and a second model checked each line against its quotes. A larger AI model then read the whole card and corrected it.
> No human expert has checked it. The source itself may be wrong or out of date. Have an expert check anything dangerous.

## Short answer

- Check in calculation order, starting with input data. If yield still differs, the reference harvest index (HIo) is the last check. [F2, F1, F3]
- Compare simulated daily ETo with New_LocClim mean monthly ETo. Compute reference ET from full climate records with FAO-56 Penman–Monteith. [F10, F42]
- Report RMSE with d or R². A high d or R² alone does not show how far predictions deviate. RMSE near 0 indicates good agreement. [F46, F20]
- Validate on data not used for calibration. Local land races are likely to have a lower HIo than default crop-file values. [F44, F4]

## Dangers

**Our own test for New Zealand.** A free crop model (WOFOST) was run with weather records for 19 irrigated wheat trials and compared with the real harvests. The trials averaged 12.5 t/ha. The model missed by about 2.6 t/ha (21%). Simply guessing the average of the other trials missed by only 1.9 t/ha (15%). The model was not tuned for New Zealand, and this covers three seasons of one crop. Until it is tuned, trust local trial records over the model. Numbers: [nz-model-test.csv](../nz-model-test.csv).


- A 4 km grid may miss fine-scale soil and management variability, which limits field-scale checks. [F18, F73]
- Regional empirical or statistical models are scale-dependent and cannot reliably predict sub-regional responses. [F43]
- Models did not simulate days to maturity well for late planting grown under high temperatures. [F63]
- On one farm, combine yield errors were large for spring linseed (52.2%), spring oats (74.4%) and spring wheat (56.4%), crops outside the main rotation, possibly due to less rigorous yield-monitor calibration. [F69]

## What to do

1. Confirm the mismatch against observed yield. Then check inputs first, working through the calculation order. [F1, F2]
2. Run the canopy, transpiration and biomass checks before the final HIo check. [F3]
4. Calculate Brel = Bstress ÷ Bref, the fertility-stressed maximum biomass divided by the stress-free reference biomass. Both values should come from well-watered fields free of other stresses such as weeds, pests, diseases and salinity. [F6, F5]
5. Sample biomass in areas of at least 1 m² that represent field conditions. [F8]
6. Oven-dry samples for 48 hours at 65°C. [F7]
7. Add biomass lost to wind or removed by animals when determining B. [F9]
8. Compute reference ET with FAO-56 Penman–Monteith from full climate records. [F42]
- 9. If only sunshine hours were observed, calculate solar radiation from them before entering it into APSIM; the formula used was checked against local station observations and considered applicable in northern China, so verify it locally before relying on it elsewhere. [F41]
10. Compare simulated daily ETo with New_LocClim mean monthly values for the location. [F10]
11. Avoid 10-daily or monthly rainfall, because rainfall is highly variable over time. [F12]
12. Ensure minimum weather inputs: daily minimum and maximum temperature, solar radiation, rainfall, and station longitude and latitude. [F60]
13. Calibrate by adjusting parameters until simulated yield matches the local measured yield. [F25, F56]
14. Where local cultivar genetic coefficients are unavailable, estimate them by iterating and comparing simulated and observed data. [F59]
15. Use many years of input data for calibration and validation. [F50]
16. Validate for local conditions and crops before relying on results. [F30]
17. Calculate RMSE, NRMSE and d using Yi sim (predicted), Yi obs (observed), Y mean (mean observed), and n (count). [F22, F46, F54]

## The data

| Case | Measure | Value | Facts |
|---|---|---|---|
| Wheat, Rhamna, Morocco (rainfed), calibration 2013–2019 | RMSE; NSE; d | 0.13; 0.95; 0.98 (units not stated) | F19 |
| Wheat, Rhamna, Morocco | Grain yield, measured vs simulated | 1.66 vs 1.44 t/ha (2013–14); 0.26 vs 0.27 t/ha (2014–15) | F24 |
| Spring wheat, Inner Mongolia, 10 sites | Yield NRMSE; D index | 0.92–6.4%; 0.85–0.95 | F38 |
| Spring wheat, Inner Mongolia, 10 sites | Yield RMSE | 28.95–208.35 kg/ha | F39 |
| Spring wheat, Inner Mongolia, 10 sites | Yield MAE | 41.1–410.85 (units not given) | F40 |
| Spring wheat, Inner Mongolia, 10 sites | Emergence NRMSE; maturity NRMSE | 1.06–5.09%; 0.65–1.45% | F37 |
| Sorghum, Ethiopia (APSIM, field data from Ref. 21) | Yield deviation | 130 kg/ha (about 0.14 t/ha) | F48 |
| Wheat, Faisalabad, Pakistan, 2013–14 | Grain yield NRMSE | CROPSIM-Wheat 49.3%; APSIM-Wheat 65.5% | F62 |
| Wheat, cv. Lasani-2008, Faisalabad, calibration | Grain yield percentage difference | CROPSIM-Wheat −1.10%; CERES-Wheat 3.58% | F61 |
| Corn, continental US, 2014–2023 ensemble, corn–soybean rotation | Mean vs observed; RMSE; NRMSE | 7.7 vs 8.5 Mg/ha; 3.0 Mg/ha; 39% | F13, F14 |
| Soybean, continental US, 2014–2023 ensemble | RMSE; NRMSE | 1.0 Mg/ha; 41% | F15 |

## Still unknown

- Climate, ET₀ and yield benchmarks for New Zealand locations.
- Whether New_LocClim covers New Zealand locations.
- Reference harvest index values for New Zealand land races.
- Local yield observation sources, since the listed observation sources are US-only.

## Sources

| # | Source | Licence as found (check before reuse) |
|---|---|---|
| S1 | [AquaCrop training handbook Book I: Understanding AquaCrop (FAO)](https://www.fao.org/docs/aquacroplibraries/default-document-library/traininghandbooknoi_understandingaquacrop.pdf) | © FAO, 2026. FAO encourages use, reproduction and dissemination of the material. It may be copied, downloaded and printe |
| S2 | [SOIL 12, 821-833 (2026): RMSE and %RMSE definitions for model evaluation](https://www.osti.gov/pages/servlets/purl/3547196) | This work is distributed under the Creative Commons Attribution 4.0 License. |
| S3 | [Wheat adaptability evaluation in semi-arid Central Morocco using APSIM (PMC)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8632900/) | Creative Commons Attribution 4.0 International License (CC BY 4.0), as stated in the article's open access statement: "T |
| S4 | [Assessing combined climatic effects on spring wheat phenophase and grain yield in Inner Mongolia (PMC)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5669425/) | Creative Commons Attribution License (per the document's open-access statement: "This is an open access article distribu |
| S5 | [Implementation and application of APSIM for crop modelling in Ethiopia: a review (PMC)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11145479/) | This is an open access article under the CC BY-NC license (http://creativecommons.org/licenses/by-nc/4.0/). |
| S6 | [Performance of four crop models for simulations of wheat phenology, leaf growth, biomass and yield across planting dates (PMC)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6002079/) | Creative Commons Attribution License (the document states it is distributed under the terms of the Creative Commons Attr |
| S8 | [Whole-farm yield map datasets, validated against weighed yields (NORA)](https://nora.nerc.ac.uk/id/eprint/537528/1/1-s2.0-S0308521X24001227-main.pdf) | CC BY 4.0, per the document's copyright line: "pen access article under the CC BY license (http://creativecommons.org/li |
| S9 | [Ensemble agroecosystem modeling enhances predictions of crop yields and soil carbon across the United States](https://www.osti.gov/biblio/3547196) | This work is distributed under the Creative Commons Attribution 4.0 License. |

## Quotes behind each fact

- **F1** (S1): "When the simulated crop yield differs from the observed yield, some of the input data (Fig. 1.4) might be wrong."
- **F2** (S1): "it is essential to do the checks along a sequence, which follows the order of the calculation scheme (sections 4.3 to 4.6)"
- **F3** (S1): "If after all previous checks, the observed final yield is still different from the simulated yield, the inaccuracy might be due to the selected value for the reference harvest index (HIo)."
- **F4** (S1): "On the other hand, local land races are likely to have a smaller HIo than the default specified in the crop files."
- **F5** (S1): "Bstress can be easily obtained from farmers, experimental fields or agricultural statistics on local crop production (it is B in a good rainy year with small or none existing water stress during the growing cycle)."
- **F6** (S1): "The relative biomass production (Brel = Bstress/Bref) refers to the maximum dry aboveground biomass (Bstress) that can be expected at the end of the growing season in a field with soil fertility stress with reference to stress-free conditions (Bref)."
- **F7** (S1): "To obtain dry above-ground biomass, the samples should stay in a well-ventilated oven for 48 hours at 65°C."
- **F8** (S1): "The sampling areas should be large enough (at least 1 m2) and representative for the conditions in the field."
- **F9** (S1): "Any biomass lost at the field by wind or removed by animals should be estimated, and accounted for when determining B;"
- **F10** (S1): "To check if ETo is well calculated, the (daily) ETo values used for simulations can be compared with the mean monthly values specified in the New_LocClim software for the particular location (Tab. 6.2)."
- **F12** (S1): "the use of 10-daily or monthly rainfall should be avoided since rainfall is extremely heterogeneous distributed over time"
- **F13** (S2): "corn: 7.7 vs. 8.5 Mg ha−1 , RMSE = 3.0 Mg ha−1"
- **F14** (S2): "RMSE = 3.0 Mg ha−1 , NRMSE = 39 %"
- **F15** (S2): "RMSE = 1.0 Mg ha−1 , NRMSE = 41 %"
- **F18** (S2): "4 km spatial resolution, while appropriate for regional-scale assessments, may not capture fine-scale variability in soils"
- **F19** (S3): "The study showed that the performance of the model was fairly accurate as judged by having RMSE = 0.13, NSE = 0.95, and d = 0.98."
- **F20** (S3): "For good model performance, values of RMSE [Eq. 4 ] should be close to 0, that indicate the better agreement between the two variables 80 ."
- **F22** (S3): "where Yi sim is the predicted value, Yi obs is the observed value, Y mean is the mean of the observed values and n is the number of observations."
- **F24** (S3): "2013–2014 | 1.66 | 1.44 | 2014–2015 | 0.26 | 0.27 |"
- **F25** (S3): "a calibration of the APSIM model was realized until obtaining a simulated wheat yield that fully matches with the measured wheat yield of Rhamna region"
- **F30** (S3): "it can be used everywhere in the world, including in small-scale farming systems of Africa, as long as it is validated for local conditions and crops."
- **F37** (S4): "The NRMSEs were 1.06%-5.09% and 0.65%-1.45%, which were controlled within 10%."
- **F38** (S4): "The NRMSE of the yield was 0.92%-6.4%, which was controlled within 10%."
- **F39** (S4): "The RMSE of the yield fluctuated from 28.95 kg·ha -1 to 208.35 kg·ha -1 ."
- **F40** (S4): "The D index was 0.85–0.95. The range of the MAE value was 41.1–410.85."
- **F41** (S4): "However, the meteorological data acquired from the meteorological observation station were only sunshine hours. Therefore, it was necessary to calculate the solar radiation according to sunshine hour."
- **F42** (S4): "The Penman–Monteith (FAO-56 PM) equation is recommended as the standard method for estimating ET 0 from full climate records by the Food and Agriculture Organization of the United Nations (FAO)"
- **F43** (S4): "It is well known that all regional empirical/statistical models are scale-dependent and cannot reliably predict responses at sub-regional scales."
- **F44** (S5): "Validation is the process of assessing the performance and reliability of the APSIM model using independent datasets not used in the model calibration process."
- **F46** (S5): "since they do not show how much the predicted value deviates from the measured or observed value"
- **F48** (S5): "for the sorghum yield prediction, the APSIM sorghum model deviates 130 kg (about 0.14ton)/ha"
- **F50** (S5): "taking many years of data for APSIM model calibration and validation is advisable for better prediction accuracy"
- **F54** (S6): "index of agreement (d), is a dimensionless and bounded measure originally provided by Willmott"
- **F56** (S6): "Calibration is the process of adjusting each model’s parameters to reflect local conditions."
- **F59** (S6): "So, crop specific parameters were estimated through iteration approach [ 36 ] and comparison of simulated and observed data."
- **F60** (S6): "The minimum weather data requirements are daily temperature (minimum and maximum), solar radiation, rainfall, and station information (longitude and latitude)."
- **F61** (S6): "Grain Yield (kg ha -1 ) | -1.10 | 3.58 | -0.13 | -4.73 | -0.60 |"
- **F62** (S6): "Grain yield (kg ha -1 ) | 49.3 | 28.8 | 62.6 | 35.3 | 44.8 | 29.8 | 65.5 | 49.1 | 45.6 |"
- **F63** (S6): "Overall, models did not simulate DTM well for late planting dates, which were under high temperatures."
- **F69** (S8): "The accuracy of spring linseed, spring oats and spring wheat was very poor, with differences between RY and CY of 52.2%, 74.4% and 56.4% respectively."
- **F73** (S9): "4 km spatial resolution, while appropriate for regional-scale assessments, may not capture fine-scale variability in soils"

## Worth reading next

Scored useful from the title or summary, but the full text was not available here.

- [Simulating soybean–wheat cropping system: APSIM model parameterization and validation](https://doi.org/10.1016/j.agee.2012.02.013) (OpenAlex, 2012)
- [An evaluation of irrigation-yield repsonse models for use with wheat & barley in Canterbury, New Zealand](https://openalex.org/W1495207870) (OpenAlex, 1986)
- [Implementing nitrogen and its varieties to predict spring wheat productivity using DSSAT crop simulation modeling](https://discover-journal.ru/jour/index.php/sjlsa/article/view/1424) (DOAJ, 2026)
- [Development of Algorithm for Determining N Fertiliser Requirements of Winter Wheat Based on N Status Using APSIM Modelling](https://www.mdpi.com/2673-7655/4/2/10) (DOAJ, 2024)
- [Performance of the AquaCrop model for the wheat crop in the subtropical zone in Southern Brazil](https://doi.org/10.6084/m9.figshare.11452788.v1) (DataCite, 2019)
- [Predicting maize yield distributions in a sheltered field in Hokkaido using crop model](https://www.jstage.jst.go.jp/article/jfsc/126/0/126_476/_article) (J-STAGE, 2015)
- [Data from the winter wheat potential yield experiment in New Zealand and response to variable sowing dates and densities: field experiments and AgMIP-Wheat multi-model simulations](https://doi.org/10.7910/dvn/xa4va2) (OpenAlex, 2022)
- [A test of the computer simulation model ARCWHEAT1 on wheat crops grown in New Zealand](https://doi.org/10.1016/0378-4290(91)90040-3) (OpenAlex, 1991)
- [A simulation model of the wheat crop in response to water and nitrogen supply: II. Model validation](https://doi.org/10.1016/0308-521x(96)00002-9) (OpenAlex, 1996)
- [Applicability of medium range weather forecasts for yield prediction of wheat (Triticum aestivum) using CERES-wheat model in south-western Punjab](https://epubs.icar.org.in/index.php/IJAgS/article/view/148258) (DOAJ, 2025)
- [Calibration & validation of Aquacrop model for wheat crop in Tarai region of Uttarakhand](https://openalex.org/W2884088324) (OpenAlex, 2017)
- [应用DSSAT模型对吉林省黑土玉米最佳栽培技术的模拟和校验研究 I．模型品种参数校验和产量的敏感性分析](https://openalex.org/W2346608782) (OpenAlex, 2011)
- [Wheat Yield Modelling using Infocrop and DSSAT Crop Simulation Models](https://doi.org/10.18805/ijare.a-5981) (OpenAlex, 2022)
- [Modeling for simulating the regional rice yield of rain-fed lowland rice based on farm survey in Northeast Thailand](https://www.jstage.jst.go.jp/article/jssoilphysics/122/0/122_45/_article) (J-STAGE, 2012)
- [Analyzing crop yield gaps and their causes using cropping systems modelling–A case study of the Punjab rice-wheat system, Pakistan](https://doi.org/10.1016/j.fcr.2018.12.010) (OpenAlex, 2019)
