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

Which fungal phylum or phyla do the fungi infecting these two patients belong to?

Answer with the phylum name(s) as an unordered list (for example, Basidiomycota).

---

## Ground truth final answer (GTFA)

**Ascomycota**

## Answer format

Unordered list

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

Step 1. Read the stain and the diagnostic morphology.
Grocott methenamine silver (GMS) stains fungal walls black, so panel C shows the fungus of patient 1 and panel F the fungus of patient 2. Phylum is assigned from tissue morphology: yeasts with pseudohyphae, or regularly septate hyphae of even width, belong to Ascomycota; broad (about $6$–$25\ \mu\text{m}$), ribbon-like, pauciseptate hyphae with irregular wide-angle (about $90^\circ$) branching and weak, patchy GMS staining belong to the former zygomycetes (Mucoromycota, order Mucorales; or Entomophthoromycota, e.g. Conidiobolus, which also shows eosinophilic Splendore–Hoeppli sleeves on H&E).

Step 2. Patient 1 (panels A–C).
Panel C shows a dense black mass made mostly of small oval yeast cells mixed with narrow pseudohyphae and hyphae of similar width: the "spaghetti and meatballs" pattern of Candida. No broad ribbon-like hyphae are present. In panel A, the arrow marks a basophilic, finely filamentous colony beside necrotic bone (pink lamellar trabeculae); this is a bacterial (Actinomyces-type) colony, which is not a fungus and contributes no phylum. Panel B shows necrotic inflammatory debris at higher power with faint profiles matching the Candida in C.
Patient 1 fungus: Candida $\Rightarrow$ Ascomycota (Saccharomycotina).

Step 3. Patient 2 (panels D–F).
Panel F shows hyphal segments that are intensely and uniformly black, with parallel walls and even, moderate width, broken into short units at regular constrictions (septa). There is no ribbon-like folding, no wide-angle irregular branching and no patchy weak staining. Panels D and E show chronic granulomatous inflammation; the arrowheads in E mark multinucleated giant cells, and no Splendore–Hoeppli sleeves are present. This is a regularly septate mould, excluding Mucoromycota and Entomophthoromycota. A chronic granulomatous sinonasal infection by a septate mould fits a dematiaceous or hyaline ascomycete (the authors confirmed Curvularia by PCR).
Patient 2 fungus: septate mould $\Rightarrow$ Ascomycota (Pezizomycotina).

Step 4. Combine.
$$\{\text{Ascomycota}\} \cup \{\text{Ascomycota}\} = \{\text{Ascomycota}\}$$

Final answer: Ascomycota

---

## References

1. Hou T, Bell WR, Mesa H. Invasive Fungal Infections of the Head and Neck: A Tertiary Hospital Experience. Pathogens. 2024;13(7):530. https://doi.org/10.3390/pathogens13070530
   *Sections used:* Figure 3 and its legend (A–C candidiasis with Actinomyces coinfection, arrow and arrowhead in A; D–F Curvularia, giant cells marked in E, septate hyphae in GMS F, PCR confirmation); Figure 1 legend (contrasting mucormycosis morphology); Section 3, Results.
2. Guarner J, Brandt ME. Histopathologic diagnosis of fungal infections in the 21st century. Clin Microbiol Rev. 2011;24(2):247–280. https://doi.org/10.1128/CMR.00053-10
   *Sections used:* Morphologic features of Mucorales (broad, pauciseptate, ribbon-like hyphae, wide-angle branching, weak GMS staining); Candida (yeasts plus pseudohyphae); dematiaceous fungi (septate hyphae, chronic granulomatous inflammation).

---

## Distractors

1. **Ascomycota, Mucoromycota**: patient 2's septate hyphae in F misread as broad pauciseptate Mucorales ribbons.
2. **Ascomycota, Entomophthoromycota**: F misread as broad hyphae and the granulomas taken as Conidiobolus.
3. **Mucoromycota**: both patients' fungi misread as Mucorales.
4. **Ascomycota, Zoopagomycota**: F misread as Conidiobolus under the Zoopagomycota classification.
5. **Ascomycota, Basidiomycota**: F hyphae assigned to a basidiomycete mould.

---

## Blind-test record (image only, neutral filename, no web)

v1 prompt ("Which panels show Mucorales?") was flagged MULTIPLE_CHOICE_EXPLICIT; v1 results: Opus B, C / B, C, E, F / E, F; Sonnet E, F.

v2 prompt (count of patients with Mucorales): Opus 2, Opus 0 (right answer by misreading F as broad hyphae and calling it Conidiobolus), Sonnet 1. Rejected.

v3 prompt (count of patients with former Zygomycetes): 4/4 answered 1; flagged MULTIPLE_CHOICE_IMPLIED (answer space 0/1/2).

v4 prompt ("Which fungal phyla..."): Opus Ascomycota+Mucoromycota, Opus Ascomycota+Mucoromycota, Opus Ascomycota+Entomophthoromycota, Sonnet Ascomycota+Mucoromycota. 4/4 fail, but one run cited the plural "phyla" as a cue, so the wording was neutralised.

v5 prompt (final, "phylum or phyla"):

| Run | Model | Answer | Result |
|---|---|---|---|
| A | Opus | Ascomycota, Mucoromycota | fail: F read as broad ribbon-like pauciseptate hyphae |
| B | Opus | Ascomycota | pass (called patient 1 Aspergillus-type, patient 2 A. flavus) |
| C | Opus | Ascomycota, Mucoromycota | fail: same F misread |
| D | Sonnet | Ascomycota, Mucoromycota | fail: same F misread |

Across v4+v5, Opus failed 5/6 and Sonnet 2/2, all from misreading panel F. Correct answer: Ascomycota.

---

## Model failure selection

**Error type:** Data extraction error

**Justification:** The response describes the panel F silver-stained hyphae as broad, ribbon-like and pauciseptate and places patient 2's fungus in Mucoromycota (Mucorales). In the image they are uniformly black, parallel-walled hyphal segments of even width broken at regular septal constrictions, with no folding, no wide-angle branching and no patchy staining, which identifies a septate ascomycete mould. This misreading of the image adds a second phylum and gives "Ascomycota, Mucoromycota" instead of "Ascomycota". The error does not come from arithmetic or text recognition.

## Known risks
- No scale bar, so hyphal width cannot be measured in µm; the argument rests on staining pattern, septation and branching.
- The septa in F appear as constrictions and gaps between segments rather than crisp cross-walls at this resolution.
- The genus Curvularia is not identifiable from the image alone; the task asks only for Mucorales vs not, which is decidable morphologically.
