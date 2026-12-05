# Project Lumière task: atypical Cryptococcus and Histoplasma in tissue

## Platform fields

**Assay type:** Histopathology, fungal special stains (Grocott methenamine silver and haematoxylin–eosin–saffron)
**Subdomain:** Microbiology
**Image origin:** Published figure, brightfield photomicrographs of tissue sections

**Title of source:** Cryptococcus neoformans/gattii and Histoplasma capsulatum var. capsulatum infections on tissue sections: Diagnostic pitfalls and relevance of an integrated histomolecular diagnosis
**Authors:** Trecourt A, Rabodonirina M, Donzel M, Chapey-Picq E, Bentaher A, Dupont D, Miossec C, Persat F, Wallon M, Lemoine JP, Tirard-Collet P, Baltrès A, Alanio A, Devouassoux-Shisheboran M, Menotti J
**Journal / year:** Medical Mycology, 2025, 63(1):myae126. Published online 28 December 2024.
**DOI:** https://doi.org/10.1093/mmy/myae126
**PMCID:** PMC11735191
**Licence:** CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/)
**Image source URL:** https://pmc.ncbi.nlm.nih.gov/articles/PMC11735191/ (Figure 3, file myae126fig3.jpg)
**Licence / modification note:** Figure 3 of Trecourt et al. (2025), Medical Mycology 63(1):myae126, CC BY 4.0. Used unmodified (738 × 916 px); whole figure retained, no cropping, relettering, resizing or enhancement.
**Upload file:** `Image1.jpg` (738 × 916 px, 384 KB)

---

## Prompt

Image 1 shows tissue sections from patients with deep fungal infections. Panels A–D are Grocott methenamine silver stains and panels E–F are haematoxylin–eosin–saffron stains; scale bars are 50 µm, and red arrows mark features of interest.

In which panels is the infecting fungus thermally dimorphic? Answer with the panel letters (for example, B, D).

---

## Ground truth final answer (GTFA)

E, F

## Answer format

Unordered list (panel letters)

---

## Image description

The image is a composite of six rectangular colour photomicrographs arranged in three rows of two, labelled (A) to (F) in black text on a white box at each top-left corner. Each panel has a thin white bar with black outline labelled "50um" near the lower left. Red arrows are present in panels B to F.

Panels A to D have a white and pale blue-green background with black round bodies. In panel A, very many round to oval black bodies of somewhat unequal size, several with a pink-magenta centre or rim, lie in a loose, lace-like network of thin blue-green strands surrounding many empty, round, bubble-like white spaces; no elongated black shapes are obvious. Panel B shows fewer, larger and markedly unequal black bodies scattered over a denser blue-green background; several are indented, cup- or crescent-shaped, and a red arrow points to one crescent-shaped body.

Panels C and D show the same lace-like blue-green network densely filled with round black bodies of unequal size, many with a paler centre; among them are scattered short, slender, elongated black shapes, several of which are marked by red arrows (five in C, three in D).

Panels E and F are pink and purple. Panel E shows a sheet of large pale-pink rounded areas packed with many tiny round purple dots, each surrounded by a thin clear ring, interspersed with large empty round white spaces; four red arrows point to clusters of these dots. Panel F shows several large round and oval structures outlined by a row of purple-staining elements with pale centres, and, in the darker purple areas between them, pale-pink rounded areas crowded with tiny purple dots with clear rings; three red arrows point to these dot-filled areas.

---

## Golden solution

Step 1. Calibrate size from the scale bars.
Each 50 µm bar spans roughly a quarter of a panel's width. In panels A–D the round silver-positive yeasts measure about $4$–$10\ \mu\text{m}$, with marked size variation (in B up to about $15\ \mu\text{m}$). In panels E–F the intracellular bodies are about $2$–$4\ \mu\text{m}$ and uniform.

Step 2. Identify the organism in each panel.
- A and B: round, extracellular yeasts of clearly variable size ($4$–$15\ \mu\text{m}$) in a "soap-bubble" lattice of empty spaces (capsule footprint), with indented, crescent-shaped ("dented") cells in B. These are Cryptococcus. Histoplasma yeasts are $2$–$4\ \mu\text{m}$, uniform and mainly intracellular.
- C and D: the same population of variably sized, encapsulated round yeasts, with a minority of short pseudohyphae (arrows). Pseudohyphae embedded in this population are an atypical form of Cryptococcus. Talaromyces would show small, uniform, intracellular yeasts dividing by a single transverse septum, and Candida would show uniform $3$–$5\ \mu\text{m}$ yeasts with abundant pseudohyphae and true hyphae.
- E and F: tiny ($2$–$4\ \mu\text{m}$), uniform, intracellular yeasts with a clear halo, packed in macrophages. These are Histoplasma capsulatum.

Step 3. Apply thermal dimorphism.
A thermally dimorphic fungus grows as a mould at environmental temperature ($25$–$30\,^{\circ}\text{C}$) and as a yeast in tissue at $37\,^{\circ}\text{C}$. Histoplasma capsulatum is thermally dimorphic. Cryptococcus is a basidiomycete yeast at both $25\,^{\circ}\text{C}$ and $37\,^{\circ}\text{C}$, so it is not thermally dimorphic.

$$\text{A–D} = \textit{Cryptococcus}\ (\text{not dimorphic}),\qquad \text{E–F} = \textit{Histoplasma}\ (\text{dimorphic})$$

Final answer: E, F

---

## References

1. Trecourt A, Rabodonirina M, Donzel M, et al. Cryptococcus neoformans/gattii and Histoplasma capsulatum var. capsulatum infections on tissue sections: Diagnostic pitfalls and relevance of an integrated histomolecular diagnosis. Med Mycol. 2025;63(1):myae126. https://doi.org/10.1093/mmy/myae126
   *Sections used:* Figure 3 and its legend (A–B dented-looking C. neoformans yeasts; C–D pseudohyphae formation by C. neoformans; E–F "protozoa-like" H. capsulatum var. capsulatum); Figure 2 legend (variable-size round C. neoformans yeasts vs homogeneous oval H. capsulatum yeasts on Grocott); Methods (histopathological criteria); Results (dented-looking yeasts in 11/16 C. neoformans/gattii and 0/11 H. capsulatum cases, P = .002; identifications confirmed by culture, antigen or PCR).
2. Guarner J, Brandt ME. Histopathologic diagnosis of fungal infections in the 21st century. Clin Microbiol Rev. 2011;24(2):247–280. https://doi.org/10.1128/CMR.00053-10
   *Sections used:* Cryptococcus (2–20 µm variable-size yeasts, capsule, soap-bubble lesions); Histoplasma (2–4 µm uniform intracellular yeasts with halo); Candida (yeasts with pseudohyphae); Talaromyces (Penicillium) marneffei (intracellular yeasts with transverse septum).

---

## Distractors

1. A, C, D, E, F (A read as Histoplasma, C–D as Talaromyces)
2. A, C, E, F (A as Histoplasma, C as Talaromyces, D as Candida)
3. A, B, C, D, E, F (B read as Blastomyces, everything dimorphic)
4. C, D, E, F (C–D pseudohyphae read as Talaromyces fission forms)
5. A, E, F (A read as Histoplasma, C–D as Candida)

---

## Blind-test record, prompt v2 (thermal dimorphism; image only, neutral filename, no web)

| Run | Model | Answer | Result |
|---|---|---|---|
| 1 | Opus | A, C, D, E, F | fail |
| 2 | Opus | A, C, E, F | fail |
| 3 | Opus | A, C, D, E, F | fail |
| 4 | Sonnet | A, C, D, E, F | fail |

4/4 fail. Typical errors: panel A yeasts judged "uniform 2–4 µm" (Histoplasma) despite the 50 µm bar showing larger, variable yeasts; the pseudohyphae in C–D read as Talaromyces fission forms instead of being bound to the surrounding Cryptococcus population.

v1 (one genus per panel) was returned by the reviewer: identification alone is a single reasoning step, and six per-panel answers are stacked questions. v2 asks one question with one criterion; identification is step 1, the biology of thermal dimorphism is step 2, and selecting the panels is step 3.

---

## Model failure selection

**Error type:** Data extraction error

**Justification:** The response reads the panel A silver-stained yeasts as small, uniform 2–4 µm cells and calls them Histoplasma, but against the 50 µm scale bar they are about 4–10 µm, clearly variable in size and set in a capsular soap-bubble lattice, as in Cryptococcus. It reads the arrowed elongated forms in panels C and D as Talaromyces fission cells without registering that they sit among the same variably sized, encapsulated round yeasts. Because Histoplasma and Talaromyces are thermally dimorphic and Cryptococcus is not, these misreadings of size and morphology add panels A, C and D to the answer. The dimorphism facts the response applies are correct; the error comes from misreading the image, not from arithmetic or text recognition.

## Known risks
- Image is the PMC-deposited file (738 × 916 px); the OUP site was not reachable to check for a larger original.
- Pseudohyphae in Cryptococcus (C–D) and the "protozoa-like" Histoplasma pattern (E–F) are atypical by design; the answer rests on the accompanying yeast population and size (scale bar), backed by the paper's culture/PCR-confirmed diagnoses.
