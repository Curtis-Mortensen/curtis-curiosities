# How well do global data and models predict local reality? (checked 2026-12-24)
"Opened" = read through WebFetch, which returns a model-written extract; verify figures before publishing.

## 1. Global crop and suitability models
- GGCMI: time-series r **up to** 0.888 maize, 0.673 wheat, 0.643 soybean; rice mostly poor. Maxima, global scale; no NZ result seen. https://gmd.copernicus.org/articles/10/1403/2017/ (opened)
- GAEZ, Uganda: predictions often correlate **negatively** with survey yields (per 1 SD: beans -0.23, coffee -0.50; groundnuts +0.16). One country, smallholders, potential vs actual yield. https://repec.maynoothuniversity.ie/mayecw-files/N320-24.pdf (opened)
- EcoCrop: no validation figure obtained.

## 2. Soil maps
- SoilGrids 2.0 cross-validation: MEC (variance explained against the 1:1 line) 0.31 (coarse fragments) to 0.74 (bulk density); worse with depth. Per-property table is an image, unread. Partial page read. https://soil.copernicus.org/articles/7/217/2021/ (opened)
- NZ: S-map vs the older national FSL layer: 39% of shared area differs by >50 mm in profile-available water, 16% by >100 mm; drainage class differs on 40%; maize suitable/unsuitable split agrees 96.1% (Hawke's Bay). This is map-to-map disagreement, **not** accuracy against ground truth. https://massey.ac.nz/%7Eflrc/workshops/20/Manuscripts/Paper_Lilburne_2020.pdf (opened)
- No SoilGrids-vs-S-map comparison was opened; one may exist.

## 3. NZ crop model validation
- APSIM, Lincoln rotation (potato, pea, wheat), 2004-07: soil water R² 0.46, RMSE 9%; mineral N R² 0.55, RMSE 43%; nitrate leaching R² 0.88, RMSE 33%. Weak spots: mineral N, leaching under first potato crop. One site; soil/N outputs, **not yield**; paper's text and figures disagree on two R². https://massey.ac.nz/~flrc/workshops/15/Manuscripts/Paper_Khaembah_2015.pdf (opened)
- No clear NZ yield-model failure case obtained.

## 4. Nuclear/volcanic winter
- NZ food-crop optimisation takes 8% and 61% yield reductions from Xia et al.; authors note major uncertainties, UV omitted, some non-NZ data. https://pmc.ncbi.nlm.nih.gov/articles/PMC10202904 (opened, partial)
- Penn State (Cycles model, maize only): about -7% (~5.5 Tg soot) to -80% (165 Tg) global maize; UV-B about 7 points more. News release, single model. https://www.psu.edu/news/research/story/simulating-unthinkable-models-show-nuclear-winter-food-production-plunge (opened)
- No multi-model error estimate or volcanic-winter validation obtained.

## 5. Radionuclide transfer factors
- IAEA data plotted span roughly 0.0001 to 10 (about five orders, across crop groups, read from an axis). Radiocaesium model overestimated by up to two orders (one with rhizosphere K depletion). Soil-solution K changed uptake 42-fold and 100-fold in experiments. https://nora.nerc.ac.uk/id/eprint/522284/1/N522284PP.pdf (opened)
- FAO table ranges: Cs about 10-fold, Sr 40-fold, Pu 50-fold. https://www.fao.org/4/t0228e/T0228E06.htm (opened)

## 6. Recycled mixed-scrap alloys
- **No CALPHAD or handbook accuracy figure obtained.**
- Proxy only, a machine-learning model: yield strength errors -56, -6, -1 MPa on three AA6111 cases (cross-validated MAE 32 MPa); toughness underpredicted about 32-60%. Three points, one alloy family; not mixed scrap in general. https://bura.brunel.ac.uk/bitstream/2438/34349/2/FullText.pdf (opened)

## Judgment (mine, not a source's)
No source supports a single "modelling is X% accurate". Collect local data roughly in this order:
1. **Soil-specific radionuclide transfer and soil K** (if contamination is in scope): largest spread.
2. **Measured local crop yields by variety and region**: global models show uneven skill, and suitability layers can fail badly (Uganda; transfer to NZ is an inference).
3. **Soil water-holding, drainage, mineral N at the sites to be farmed**.
4. **Test coupons from actual scrap streams**: evidence is thin, so testing is the safe default.

Lowest: broad climate-zone suitability screening and re-surveying properties where S-map already has measured profiles (the latter not verified here). More local yield data will not remove nuclear-winter scenario uncertainty (soot load); cold-tolerance data for candidate crops matters more.

Before lowering priority on NZ crop data, find NZ yield validations (APSIM, pasture, maize); this pass did not.
