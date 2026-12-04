# Project Lumière task: Mucorales vs non-Mucorales fungi in head and neck biopsies

## Platform fields

**Assay type:** Histopathology, special stains for fungi (H&E and Grocott methenamine silver)
**Supertype / subdomain:** Histopathology (infectious: fungal and actinomycotic)
**Image origin:** Published figure, brightfield photomicrographs of tissue sections

**Title of source:** Invasive Fungal Infections of the Head and Neck: A Tertiary Hospital Experience
**Authors:** Hou T, Bell WR, Mesa H
**Journal / year:** Pathogens (MDPI), 2024, 13(7):530. Published 23 June 2024.
**DOI:** https://doi.org/10.3390/pathogens13070530
**PMCID:** PMC11279942
**Licence:** CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/)
**Image source URL:** https://mdpi-res.com/pathogens/pathogens-13-00530/article_deploy/html/images/pathogens-13-00530-g003.png
**Licence / modification note:** Figure 3 of Hou et al. (2024), Pathogens 13(7):530, CC BY 4.0. Modified: downscaled from 3017 × 1760 px to 2000 × 1167 px to meet the upload size limit. Whole figure retained; no cropping, relettering, enhancement or other changes.
**Upload file:** `Image1.png` (2000 × 1167 px, 3.6 MB)

---

## Prompt

Image 1 shows biopsies from two patients with chronic head and neck infections: panels A–C are from patient 1 (necrotic mandible) and panels D–F from patient 2 (sinonasal mucosa). Panels A, B, D and E are stained with haematoxylin and eosin, and panels C and F with Grocott methenamine silver; arrows and arrowheads mark the features of interest.

Which panels show fungal elements belonging to the order Mucorales?

Answer with the panel letters as an unordered list, or "none" if no panel qualifies (for example, B, E).

---

## Ground truth final answer (GTFA)

**none**

## Answer format

Unordered list (the empty set is answered as "none")

---

## Image description

The image is a composite of six square-to-rectangular colour photomicrographs arranged in two rows of three, labelled A to F with bold black capital letters in each top-left corner. No scale bars or text other than the panel letters are present. Panels A, B, D and E are pink-purple haematoxylin and eosin preparations; panels C and F have a blue-green counterstain with black-staining structures.

Panel A shows a low-power field containing a broad band of bright pink, acellular, lamellar material crossing the upper half, flanked by cellular pink tissue with dark nuclei. A large solid black arrowhead points to a pale, granular, cell-rich area at the upper left. A black arrow points to a loose cluster of purple, finely filamentous material lying in a clear space beside the pink lamellar material.

Panel B is a higher-power view of cellular pink tissue with many small dark nuclei and faint pale-pink thread-like and rounded profiles; a small orange-outlined arrowhead points into this tissue.

Panel C shows a dense, sharply black-staining mass of very many small oval bodies mixed with narrow tubular elements, on a blue-green background; two orange arrowheads point into the mass.

Panel D is a low-power field of densely cellular tissue with a band of dark small nuclei on the left and paler areas containing scattered gland-like spaces.

Panel E shows paler cellular tissue containing several large cells with multiple nuclei; two orange arrowheads point to such cells.

Panel F shows a blue-green background with scattered, short, intensely black, uniformly stained, tubular segments of fairly even width, some lying end-to-end and separated by narrow constrictions or gaps; one orange arrowhead points to a black segment near the centre.

---

## Golden solution

Step 1. Read the stain and the target structures in each patient.
- Grocott methenamine silver (GMS) stains fungal walls black. It therefore shows the fungal morphology of each patient: panel C for patient 1 and panel F for patient 2.
- Mucorales hyphae in tissue have a set of features: broad (about $6$–$25\ \mu\text{m}$), ribbon-like and thin-walled, pauciseptate or aseptate, often folded or twisted, branching irregularly at wide angles (about $90^\circ$). They typically stain weakly and patchily with GMS, sometimes as hollow outlines.

Step 2. Patient 1 (panels A–C).
- Panel C shows a dense black mass made mostly of small oval yeast cells mixed with narrow pseudohyphae and hyphae. This is the "spaghetti and meatballs" pattern of Candida.
- There are no broad ribbon-like hyphae. The tubular elements are narrow and similar in width to the yeast cells.
- In panel A, the arrow marks a basophilic, finely filamentous colony beside necrotic bone (pink lamellar trabeculae). This is a bacterial (Actinomyces-type) colony, not fungal.
- Panel B shows the same necrotic inflammatory debris at higher power, with only faint fungal profiles. These match the Candida seen with GMS in C.
- Patient 1 contributes $0$ Mucorales panels.

Step 3. Patient 2 (panels D–F).
- Panel F (GMS) shows hyphal segments that are intensely and uniformly black, with parallel walls and fairly even, moderate width. They are broken into short units at regular constrictions (septa).
- These segments show none of the Mucorales features: no ribbon-like folding, no wide-angle irregular branching, and no patchy weak staining.
- They therefore indicate a septate mould, not a mucoralean fungus.
- Panels D and E show chronic granulomatous inflammation. The arrowheads in E mark multinucleated giant cells, not hyphae. This chronic granulomatous sinonasal picture with septate hyphae fits a dematiaceous mould (the authors confirmed Curvularia by PCR).
- Patient 2 contributes $0$ Mucorales panels.

Step 4. Combine.
$$\text{Mucorales panels} = \{\,\} \;\Rightarrow\; \text{answer: none}$$

Final answer: none

---

## References

1. Hou T, Bell WR, Mesa H. Invasive Fungal Infections of the Head and Neck: A Tertiary Hospital Experience. Pathogens. 2024;13(7):530. https://doi.org/10.3390/pathogens13070530
   *Sections used:* Figure 3 and its legend (A–C candidiasis with Actinomyces coinfection, arrow and arrowhead in A; D–F Curvularia, giant cells marked in E, septate hyphae in GMS F, PCR confirmation); Figure 1 legend (contrasting mucormycosis morphology); Section 3, Results.
2. Guarner J, Brandt ME. Histopathologic diagnosis of fungal infections in the 21st century. Clin Microbiol Rev. 2011;24(2):247–280. https://doi.org/10.1128/CMR.00053-10
   *Sections used:* Morphologic features of Mucorales (broad, pauciseptate, ribbon-like hyphae, wide-angle branching, weak GMS staining); Candida (yeasts plus pseudohyphae); dematiaceous fungi (septate hyphae, chronic granulomatous inflammation).

---

## Distractors

1. **E, F**: panel F septate hyphae misread as broad pauciseptate ribbons; panel E giant cells (arrowheads) misread as hyphae.
2. **F**: only the GMS panel of patient 2 misread as Mucorales.
3. **B, C**: patient 1 Candida mass in GMS misread as broad ribbon-like hyphae.
4. **B, C, E, F**: both patients' fungi misread as Mucorales.
5. **A**: the arrowed basophilic filamentous colony (Actinomyces-type) misread as fungal hyphae of Mucorales.

---

## Blind-test record (image only, neutral filename, no web)

| Run | Model | Answer | Error |
|---|---|---|---|
| Probe | Opus | P2 = Mucorales | F read as "broad, ribbon-like, few or no septa" |
| A | Opus | B, C | Candida mass in C read as broad ribbon-like hyphae |
| B | Opus | B, C, E, F | both patients read as Mucorales |
| C | Opus | E, F | F read as pauciseptate ribbons; E arrowheads (giant cells) read as hyphae |
| D | Sonnet | E, F | same as run C |

All four runs fail. Correct answer: none.

---

## Model failure selection (draft; finalise from the platform responses)

**Error type:** Data extraction error. Secondary: label–element mis-binding (the E arrowheads).

**Justification template:** The response describes the panel F silver-stained hyphae as broad, ribbon-like and pauciseptate. In the image they are uniformly black, parallel-walled segments broken at regular septal constrictions, with no folding and no wide-angle branching. The response also treats the panel E arrowheads, which mark multinucleated giant cells, as hyphae. This misreading of the image leads it to place a septate mould in the order Mucorales and answer "E, F" instead of "none". The error does not come from arithmetic or text recognition.

## Known risks
- No scale bar, so hyphal width cannot be measured in µm; the argument rests on staining pattern, septation and branching.
- The septa in F appear as constrictions and gaps between segments rather than crisp cross-walls at this resolution.
- The genus Curvularia is not identifiable from the image alone; the task asks only for Mucorales vs not, which is decidable morphologically.
