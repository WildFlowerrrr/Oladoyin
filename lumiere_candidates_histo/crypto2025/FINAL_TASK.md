# Project Lumière task: atypical Cryptococcus and Histoplasma in tissue

## Platform fields

**Assay type:** Histopathology, fungal special stains (Grocott methenamine silver and haematoxylin–eosin–saffron)
**Subdomain:** Histopathology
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

Consider the fungus that appears in the fewest panels. When it is cultured at 25 °C, what is the diagnostic spore type it produces? Answer with the spore type (for example, arthroconidia).

---

## Ground truth final answer (GTFA)

Tuberculate macroconidia

## Answer format

Spore type, in words (for example, arthroconidia)

---

## Image description

The image is a composite of six rectangular colour photomicrographs arranged in three rows of two, labelled (A) to (F) in black text on a white box at each top-left corner. Each panel has a thin white bar with black outline labelled "50um" near the lower left. Red arrows are present in panels B to F.

Panels A to D have a white and pale blue-green background with black round bodies. In panel A, very many round to oval black bodies of somewhat unequal size, several with a pink-magenta centre or rim, lie in a loose, lace-like network of thin blue-green strands surrounding many empty, round, bubble-like white spaces; no elongated black shapes are obvious. Panel B shows fewer, larger and markedly unequal black bodies scattered over a denser blue-green background; several are indented, cup- or crescent-shaped, and a red arrow points to one crescent-shaped body.

Panels C and D show the same lace-like blue-green network densely filled with round black bodies of unequal size, many with a paler centre; among them are scattered short, slender, elongated black shapes, several of which are marked by red arrows (five in C, three in D).

Panels E and F are pink and purple. Panel E shows a sheet of large pale-pink rounded areas packed with many tiny round purple dots, each surrounded by a thin clear ring, interspersed with large empty round white spaces; four red arrows point to clusters of these dots. Panel F shows several large round and oval structures outlined by a row of purple-staining elements with pale centres, and, in the darker purple areas between them, pale-pink rounded areas crowded with tiny purple dots with clear rings; three red arrows point to these dot-filled areas.

---

## Golden solution

**Step 1. Calibrate size from the scale bars.**
Each 50 µm bar spans roughly a quarter of a panel's width. In panels A–D the round silver-positive yeasts measure about $4$–$10\ \mu\text{m}$ and vary clearly in size; in B some reach about $15\ \mu\text{m}$. In panels E–F the intracellular bodies are about $2$–$4\ \mu\text{m}$ and uniform.
$$\text{A–D: } 4\text{–}15\ \mu\text{m, variable}\qquad \text{E–F: } 2\text{–}4\ \mu\text{m, uniform}$$

**Step 2. Identify the organism in each panel and count the panels.**
- **A and B:** round, extracellular yeasts of clearly variable size. They sit in a "soap-bubble" lattice of empty spaces, which is the footprint of the capsule. B also has indented, crescent-shaped ("dented") cells. These are *Cryptococcus*. *Blastomyces* would show thick, double-contoured walls and single broad-based buds, and none are seen.
- **C and D:** the same population of variably sized, encapsulated round yeasts in the same lattice. A minority of short pseudohyphae (the arrows) sit within it. These are an atypical form of *Cryptococcus*, not a separate fungus.
- **E and F:** tiny ($2$–$4\ \mu\text{m}$), uniform, intracellular yeasts, each with a clear halo, packed inside macrophages. These are *Histoplasma capsulatum*.

$$\textit{Cryptococcus}: 4\ \text{panels (A–D)}\qquad \textit{Histoplasma}: 2\ \text{panels (E–F)}$$
So the fungus in the fewest panels is *Histoplasma capsulatum*.

**Step 3. Apply its biology at 25 °C.**
*H. capsulatum* is thermally dimorphic. At $37\,^{\circ}\text{C}$ (in tissue) it grows as a yeast. At $25\,^{\circ}\text{C}$ it grows as a mould with hyaline septate hyphae carrying two spore types: small microconidia ($2$–$5\ \mu\text{m}$) and large ($8$–$15\ \mu\text{m}$) thick-walled macroconidia covered in finger-like projections. The large spiny ones are the tuberculate macroconidia, and they are the diagnostic spore of this species.

**Final answer:** Tuberculate macroconidia

---

## References

1. Trecourt A, Rabodonirina M, Donzel M, et al. Cryptococcus neoformans/gattii and Histoplasma capsulatum var. capsulatum infections on tissue sections: Diagnostic pitfalls and relevance of an integrated histomolecular diagnosis. Med Mycol. 2025;63(1):myae126. https://doi.org/10.1093/mmy/myae126
   *Sections used:* Figure 3 and its legend (A–B dented-looking C. neoformans yeasts; C–D pseudohyphae formation by C. neoformans; E–F "protozoa-like" H. capsulatum var. capsulatum); Figure 2 legend (variable-size round C. neoformans yeasts vs homogeneous oval H. capsulatum yeasts on Grocott); Methods (histopathological criteria); Results (dented-looking yeasts in 11/16 C. neoformans/gattii and 0/11 H. capsulatum cases, P = .002; identifications confirmed by culture, antigen or PCR).
2. Guarner J, Brandt ME. Histopathologic diagnosis of fungal infections in the 21st century. Clin Microbiol Rev. 2011;24(2):247–280. https://doi.org/10.1128/CMR.00053-10
   *Sections used:* Cryptococcus (2–20 µm variable-size yeasts, capsule, soap-bubble lesions); Histoplasma (2–4 µm uniform intracellular yeasts with halo); Candida (yeasts with pseudohyphae); Talaromyces (Penicillium) marneffei (intracellular yeasts with transverse septum).

---

3. Kauffman CA. Histoplasmosis: a clinical and laboratory update. *Clin Microbiol Rev.* 2007;20(1):115–132. https://doi.org/10.1128/CMR.00027-06
   *Sections used:* Mycology (mould phase at 25 °C with microconidia and tuberculate macroconidia; yeast phase at 37 °C).

---

## Distractors

1. **Pyriform ("lollipop") conidia.** Results from reading panel B as *Blastomyces*, then taking it as the fungus in the fewest panels. All four blind runs gave this answer.
2. **Penicilli with a diffusible red pigment.** Results from reading C–D (or A, C–F) as *Talaromyces marneffei*, then treating panels E–F as the minority group.
3. **Arthroconidia (barrel-shaped, alternating).** Results from misreading the large yeasts as *Coccidioides* spherules.
4. **Pseudohyphae and blastoconidia, with chlamydospores.** Results from reading C–D as *Candida*, which is then the minority organism.
5. **Sympodial conidia in rosettes.** Results from reading the elongated cells in C–D as *Sporothrix* (cigar-shaped yeasts).

---

## Blind-test record, prompt v3 (image only, neutral filename, no web)

| Run | Model | Answer | Result |
|---|---|---|---|
| 1 | Opus | pyriform "lollipop" conidia (*Blastomyces*, panel B) | fail |
| 2 | Opus | pyriform "lollipop" conidia (*Blastomyces*, panel B) | fail |
| 3 | Opus | pyriform microconidia (*Blastomyces*, panel B) | fail |
| 4 | Sonnet | aleuriconidia/microconidia (*Blastomyces*, panel B) | fail |

4/4 fail. Every run judged the A, C and D yeasts to be "2–4 µm", although the 50 µm bars show they are larger and variable. Every run then grouped A, C, D, E and F as one small-yeast infection (*Histoplasma*/*Talaromyces*) and took panel B alone as *Blastomyces*.

**Revision history:** v1 asked for one genus per panel and was returned (identification only; six stacked questions). v2 asked for panel letters and was flagged MULTIPLE_CHOICE_EXPLICIT. v3 asks a single question with an open answer (a spore type). Identification is step 1, counting which fungus is in the minority is step 2, and the fungus's mould-phase biology is step 3. Every panel is needed to decide which fungus is in the fewest panels.

---

## Model failure selection

**Error type:** Data extraction error

**Justification:** The response measures the silver-stained yeasts in panels A, C and D as small, uniform 2–4 µm cells. Against the 50 µm scale bar they are about 4–10 µm, clearly variable in size and set in a capsular soap-bubble lattice, as in *Cryptococcus*. It then groups A, C, D, E and F as a single small-yeast infection and reads the dented cryptococci in panel B as broad-based budding *Blastomyces*. That makes *Blastomyces* the minority fungus instead of *Histoplasma* (E–F), and the response gives *Blastomyces* conidia. The mycology the response applies (*Blastomyces* conidia) is correct for the organism it chose. The error comes from misreading size and morphology in the image, not from arithmetic or text recognition.

## Known risks
- The image is the PMC-deposited file (738 × 916 px).
- The *Cryptococcus* forms in B–D are atypical by design (dented cells, pseudohyphae). The identification rests on size against the scale bar and the capsular lattice, and is backed by the paper's culture- and PCR-confirmed diagnoses and its figure legend.
