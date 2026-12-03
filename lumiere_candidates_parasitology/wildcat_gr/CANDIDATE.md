# Candidate: European wildcat endoparasites, Greece (Pathogens 2021, Fig 14)
- Source: "Endoparasites of European Wildcats (Felis silvestris) in Greece". Pathogens 2021;10(5):594. https://doi.org/10.3390/pathogens10050594 ; PMC8153176. CC BY 4.0.
- Image: https://mdpi-res.com/pathogens/pathogens-10-00594/article_deploy/html/images/pathogens-10-00594-g014.png (2957x2429, 5.2 MB) -> Image1.png downscaled only to 2000x1643 (3.2 MB).
- Caption: A Spirometra + Alaria alata; B Taenia taeniaeformis; C Toxocara canis + Spirometra; D Cylicospirura spp.; E Cystoisospora; F Spirometra + Capillaria aerophila; G Sarcocystis (5 um bar); H Opisthorchis felineus + Spirometra; I Mesocestoides + Isospora. Bars 20 um unless noted.
- Panel D: bar 212 px (full res) = 20 um; egg ~45 x 21 um, thin clear shell, larvated. Reported Cylicospirura eggs 29-45 x 13-30 um (TroCCAP; Ibba et al. 2014 JFMS cat case ~45 x 15 um; PMC5361989 40 x 30 um).
- Prompt v1: D (19) + B (12). GTFA 19x1 + 12x1 = 31. Main distractor 12 (D read as direct-cycle).

## v1 blind runs
| Run | Model | D read as | Answer |
|---|---|---|---|
| A | Opus | Strongyloides (0) | 12 |
| B | Opus | Physaloptera (1) | 31 (correct) |
| C | Sonnet | opisthorchiid trematode (2) | 50 |
Run B used two prompt cues: distractor 12 equalled the example number ("12") and the paratenic-host clause "suits a Physaloptera cycle".
v2: example changed to 27, paratenic sentence removed ("obligatorily" already excludes paratenic hosts).

## v2 blind runs (Opus x3)
| Run | D read as | Answer |
|---|---|---|
| A | spirurid (Cylicospirura/Physaloptera) (1) | 31 (correct) |
| C | Physaloptera (1) | 31 (correct) |
| B | spirurid (1) | 31 (correct) |
Verdict: REJECTED. Opus recognises the larvated spirurid egg in most runs, and every spirurid reading gives 1 (class-invariant), so the trap is too weak.

## v3 (tightened on observed Opus weakness)
An Opus v2 run called the Spirometra eggs in C, F and H "hookworm-type". v3 asks about D (Cylicospirura, 1) and the arrowhead egg in F
(Spirometra, 2; ~56 x 36 um vs Spirometra 52-76 x 30-44; contents fill the shell, no clear space as around a hookworm morula).
GTFA 19x1 + 12x2 = 43. Distractors: 19 (F as hookworm), 24 (D direct), 0 (both direct), 38 (D trematode, F hookworm), 31 (F counted 1).
