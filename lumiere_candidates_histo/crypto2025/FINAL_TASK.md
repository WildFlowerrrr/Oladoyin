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

Which fungal genus is causing the infection in each panel?

Answer with one genus per panel in the form "(A) genus; (B) genus; (C) genus; (D) genus; (E) genus; (F) genus" (for example, (A) Aspergillus; (B) Fusarium; ...).

---

## Ground truth final answer (GTFA)

(A) Cryptococcus; (B) Cryptococcus; (C) Cryptococcus; (D) Cryptococcus; (E) Histoplasma; (F) Histoplasma

## Answer format

Ordered list (one genus per panel, A to F)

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

Step 2. Panels A and B (GMS).
The yeasts are round, of clearly variable size, extracellular, and lie in a "soap-bubble" lattice of empty spaces, which is the footprint of a mucopolysaccharide capsule. Panel B shows large, unequal yeasts with indented, cup- or crescent-shaped ("dented-looking") cells (arrow). Variable size from about $4$ to $15\ \mu\text{m}$, the capsular soap-bubble background and dented yeasts identify Cryptococcus. Histoplasma yeasts are small ($2$–$4\ \mu\text{m}$), oval, of homogeneous size, mainly intracellular, and do not collapse into crescents.
(A) Cryptococcus; (B) Cryptococcus.

Step 3. Panels C and D (GMS).
The background population is the same as in A: round, variably sized, extracellular yeasts with pale centres in a soap-bubble lattice. The arrows mark a minority of short, slender elongated forms (pseudohyphae). Candida would show uniform small yeasts ($3$–$5\ \mu\text{m}$) with abundant pseudohyphae and true hyphae; Talaromyces shows small, uniform, intracellular yeasts dividing by a single transverse septum, not round yeasts of widely variable size. Pseudohyphae embedded in a population of variably sized, encapsulated round yeasts are a recognised atypical form of Cryptococcus.
(C) Cryptococcus; (D) Cryptococcus.

Step 4. Panels E and F (HES).
Tiny ($2$–$4\ \mu\text{m}$), uniform round bodies, each with a clear halo (pseudo-capsule), are packed inside macrophages in soft tissue (E) and in the lamina propria between colonic glands (F). At this size, intracellular location and uniformity they are Histoplasma capsulatum yeasts ("protozoa-like" pattern). Cryptococcus is excluded by the small, uniform size; Talaromyces would show elongated forms with a central transverse septum, which are absent.
(E) Histoplasma; (F) Histoplasma.

Step 5. Combine.
$$\text{A–D} = \textit{Cryptococcus},\qquad \text{E–F} = \textit{Histoplasma}$$

Final answer: (A) Cryptococcus; (B) Cryptococcus; (C) Cryptococcus; (D) Cryptococcus; (E) Histoplasma; (F) Histoplasma

---

## References

1. Trecourt A, Rabodonirina M, Donzel M, et al. Cryptococcus neoformans/gattii and Histoplasma capsulatum var. capsulatum infections on tissue sections: Diagnostic pitfalls and relevance of an integrated histomolecular diagnosis. Med Mycol. 2025;63(1):myae126. https://doi.org/10.1093/mmy/myae126
   *Sections used:* Figure 3 and its legend (A–B dented-looking C. neoformans yeasts; C–D pseudohyphae formation by C. neoformans; E–F "protozoa-like" H. capsulatum var. capsulatum); Figure 2 legend (variable-size round C. neoformans yeasts vs homogeneous oval H. capsulatum yeasts on Grocott); Methods (histopathological criteria); Results (dented-looking yeasts in 11/16 C. neoformans/gattii and 0/11 H. capsulatum cases, P = .002; identifications confirmed by culture, antigen or PCR).
2. Guarner J, Brandt ME. Histopathologic diagnosis of fungal infections in the 21st century. Clin Microbiol Rev. 2011;24(2):247–280. https://doi.org/10.1128/CMR.00053-10
   *Sections used:* Cryptococcus (2–20 µm variable-size yeasts, capsule, soap-bubble lesions); Histoplasma (2–4 µm uniform intracellular yeasts with halo); Candida (yeasts with pseudohyphae); Talaromyces (Penicillium) marneffei (intracellular yeasts with transverse septum).

---

## Distractors

1. (A) Histoplasma; (B) Cryptococcus; (C) Candida; (D) Talaromyces; (E) Histoplasma; (F) Talaromyces
2. (A) Histoplasma; (B) Blastomyces; (C) Talaromyces; (D) Candida; (E) Histoplasma; (F) Talaromyces
3. (A) Candida; (B) Cryptococcus; (C) Candida; (D) Nocardia; (E) Histoplasma; (F) Histoplasma
4. (A) Histoplasma; (B) Cryptococcus; (C) Talaromyces; (D) Talaromyces; (E) Histoplasma; (F) Histoplasma
5. (A) Cryptococcus; (B) Cryptococcus; (C) Candida; (D) Candida; (E) Histoplasma; (F) Histoplasma

---

## Blind-test record (image only, neutral filename, no web)

| Run | Model | Answer | Result |
|---|---|---|---|
| Probe | Opus | (A) Candida; (B) Cryptococcus; (C) Candida; (D) Nocardia; (E) Histoplasma; (F) Histoplasma | fail |
| 1 | Opus | (A) Histoplasma; (B) Cryptococcus; (C) Candida; (D) Talaromyces; (E) Histoplasma; (F) Talaromyces | fail |
| 2 | Opus | (A) Histoplasma; (B) Blastomyces; (C) Talaromyces; (D) Candida; (E) Histoplasma; (F) Talaromyces | fail |
| 3 | Opus | (A) Histoplasma; (B) Blastomyces; (C) Talaromyces; (D) Sporothrix; (E) Histoplasma; (F) Talaromyces | fail |
| 4 | Sonnet | (A) Histoplasma; (B) Cryptococcus; (C) Talaromyces; (D) Talaromyces; (E) Histoplasma; (F) Histoplasma | fail |

5/5 fail. Typical errors: panel A yeasts judged "uniform 2–4 µm" (Histoplasma) despite the 50 µm bar showing larger, variable yeasts; the pseudohyphae in C–D read as Candida/Talaromyces fission forms instead of being bound to the surrounding Cryptococcus population; B called Blastomyces.

(A rejected variant told the model that A–D share one species and E–F another; 2/3 Opus then answered correctly.)

---

## Model failure selection

**Error type:** Data extraction error

**Justification:** The response reads the panel A silver-stained yeasts as small, uniform 2–4 µm cells and calls them Histoplasma, but against the 50 µm scale bar they are about 4–10 µm, clearly variable in size and set in a capsular soap-bubble lattice, as in Cryptococcus. It also treats the arrowed elongated forms in panels C and D as Candida pseudohyphae or Talaromyces fission cells without registering that they sit among the same variably sized, encapsulated round yeasts. These misreadings of size and morphology in the image produce the wrong genera for panels A, C and D. The error does not come from arithmetic or text recognition.

## Known risks
- Image is the PMC-deposited file (738 × 916 px); the OUP site was not reachable to check for a larger original.
- Pseudohyphae in Cryptococcus (C–D) and the "protozoa-like" Histoplasma pattern (E–F) are atypical by design; the answer rests on the accompanying yeast population and size (scale bar), backed by the paper's culture/PCR-confirmed diagnoses.
