# DEAD: this figure was already submitted and rejected on the platform (see ../LESSONS.md). Do not reuse.

# Project Lumière task: Wild felid helminth eggs (Cylicospirura / Spirometra)

## Platform fields

**Assay type:** Microscopy (parasite egg identification, faecal examination)
**Subdomain:** Microbiology
**Image origin:** Published figure, light micrographs (brightfield)

**Title of source:** Endoparasites of European Wildcats (Felis silvestris) in Greece
**Journal / year:** Pathogens (MDPI), 2021, Volume 10, Issue 5, Article 594. Published 13 May 2021.
**DOI:** https://doi.org/10.3390/pathogens10050594
**PMCID:** PMC8153176
**Licence:** CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/)
**Image source URL:** https://mdpi-res.com/pathogens/pathogens-10-00594/article_deploy/html/images/pathogens-10-00594-g014.png
**Licence / modification note:** Figure 14 of Diakou et al. (2021), Pathogens 10(5):594, CC BY 4.0. Modified: downscaled from 2957 × 2429 px to 2000 × 1643 px to meet the upload size limit. Whole figure retained; no cropping, enhancement or other changes.
**Upload file:** `Image1.png` (2000 × 1643 px, 3.2 MB)

---

## Prompt

Image 1 shows photomicrographs, labelled A to I, of parasite stages recovered from faeces of free-ranging European wildcats; scale bars represent 20 µm unless otherwise marked.

In a survey, 19 wildcats shed only the egg type shown in panel D and 12 wildcats shed only the egg type marked by the arrowhead in panel F.

For each of these infections, count the number of intermediate hosts that the life cycle of the egg-producing parasite obligatorily requires before a wildcat can become infected; a direct life cycle counts 0.

What is the total number of obligatory intermediate-host stages summed across these 31 infections? Report the answer as an integer (for example, 27).

---

## Ground truth final answer (GTFA)

**43**

## Answer format

Integer

---

## Image description

The image is a composite of nine brightfield photomicrographs of different sizes, each outlined by a thick black border and arranged in an irregular mosaic. Each panel is identified by a bold black capital letter, A to I. Every panel contains a short black horizontal scale bar; only the bar in panel G carries a printed label, "5 µm". Graduated eyepiece-micrometer rulers with printed numerals are visible in panels A, C, F, H and I. Black arrows and/or black arrowheads point to objects in panels A, C, E, F, H and I.

Panel A shows two small, yellow-brown oval objects side by side, one marked by an arrowhead, and a much larger golden-brown oval object with granular contents marked by an arrow.

Panel B shows one round object with a thick, dark, radially striated wall enclosing a granular centre, on a pale blue-grey background.

Panel C shows a large, broadly oval, brown object with a thick wall and uniform contents, marked by an arrowhead, and two smaller oval objects with granular contents, one marked by an arrow.

Panel D shows a single colourless, elongate-oval object with a smooth, double-outlined wall containing a folded, worm-like structure, among granular debris.

Panel E shows one larger oval object containing two rounded bodies, marked by an arrowhead, and two smaller rounded objects, each marked by an arrow.

Panel F shows an oval, thin-walled object whose interior is filled with many rounded cells, marked by an arrowhead, and a brown, barrel-shaped object with a knob-like plug at each end, marked by an arrow.

Panel G shows a small oval object containing curved granular bodies.

Panel H shows a small, elongate, brown object marked by an arrow and a larger oval object with coarse rounded contents marked by an arrowhead.

Panel I shows a small rounded object with radiating internal lines, marked by an arrowhead, and a larger round, double-walled object with granular contents, marked by an arrow.

---

## Golden solution

Step 1. Calibrate each panel against its own 20 µm scale bar (the bars differ in on-screen length between panels):
$$\text{D} \approx 45 \times 21\text{–}25\ \mu\text{m}, \qquad \text{F (arrowhead)} \approx 56 \times 36\ \mu\text{m}$$

Step 2. Panel D is a larvated spirurid egg (Cylicospirura sp., family Spirocercidae). It is a smooth, colourless, double-contoured ellipsoid that already contains a folded, fully formed larva when passed in faeces. It has no polar plugs and no operculum. Its size of about $45 \times 21$–$25\ \mu\text{m}$ is within the range reported for Cylicospirura eggs (about $29$–$45 \times 13$–$30\ \mu\text{m}$; 45 × 15 µm in a feline case). Strongyloides and hookworm eggs are excluded: felids pass Strongyloides mainly as larvae, and hookworm eggs are passed at the morula stage, not larvated. Every spirurid life cycle obligatorily passes through an arthropod intermediate host (beetles and other insects); vertebrates that carry larvae are paratenic. The count holds whether the egg is Cylicospirura or Physaloptera. Obligatory intermediate hosts: $1$.

Step 3. The arrowhead egg in panel F is a Spirometra sp. egg (Diphyllobothriidae). It is a thin-shelled, oval egg completely filled with numerous rounded vitelline cells, with no clear space between the contents and the shell. A hookworm (Ancylostoma tubaeforme) egg of similar size instead holds a morula of a few blastomeres separated from the shell by a clear space. The panel F egg matches the other Spirometra eggs in the same figure (panels A, C and H). Its size of about $56 \times 36\ \mu\text{m}$ is within the Spirometra range of $52$–$76 \times 30$–$44\ \mu\text{m}$. The life cycle obligatorily passes through a copepod (procercoid) and then a vertebrate second intermediate host (plerocercoid, or sparganum), usually rodent prey for wildcats, before a felid can be infected. Obligatory intermediate hosts: $2$.

Step 4. Sum across all infections:
$$19 \times 1 + 12 \times 2 = 19 + 24 = 43$$

Final answer: $43$

---

## References

1. Diakou A, Migli D, Dimzas D, Morelli S, Di Cesare A, Youlatos D, Lymberakis P, Traversa D. Endoparasites of European Wildcats (Felis silvestris) in Greece. Pathogens (MDPI). 2021;10(5):594. Published 13 May 2021. https://doi.org/10.3390/pathogens10050594
   *Sections used:* Figure 14 and its legend (identities: D Cylicospirura spp.; F arrowhead Spirometra spp., arrow Capillaria aerophila); Section 2.3, Faecal Examination; Section 4.3, Cestodes (rodent prey as the second intermediate host of Spirometra); Section 4.4, Gastrointestinal Nematodes (spirurid larvated eggs).
2. CDC DPDx. Diphyllobothriasis / Sparganosis. https://www.cdc.gov/dpdx/diphyllobothriasis/ ; https://www.cdc.gov/dpdx/sparganosis/
   *Sections used:* Life cycle (copepod first intermediate host, vertebrate second intermediate host); egg morphology (operculate, unembryonated, filled with vitelline cells).
3. TroCCAP. Feline guidelines, Stomach worms. https://www.troccap.com/feline-guidelines/gastrointestinal-parasites/stomach-worms-feline/
   *Sections used:* Cylicospirura and Physaloptera egg sizes (larvated, thick-shelled; C. felineus 29–38 × 13–22 µm); intermediate hosts (insects) and paratenic hosts.
4. Ibba F, Lepri E, Veronesi F, Di Cesare A, Paltrinieri S. Gastric cylicospirurosis in a domestic cat from Italy. J Feline Med Surg. 2014. https://doi.org/10.1177/1098612X13505577
   *Sections used:* Faecal larvated eggs about 45 × 15 µm.
5. Western College of Veterinary Medicine, Learn About Parasites: Ancylostoma tubaeforme. https://wcvm.usask.ca/learnaboutparasites/parasites/ancylostoma-tubaeforme.php
   *Sections used:* Egg morphology (thin-shelled, morula stage, 55–75 × 34–45 µm); direct life cycle.

---

## Distractors

1. **19**: panel F arrowhead egg misread as a hookworm (direct, 0); panel D correct
2. **24**: panel D misread as Strongyloides or a larvated hookworm (0); panel F correct
3. **31**: panel F counted as 1 intermediate host (e.g., only the copepod counted)
4. **38**: panel D misread as a trematode (2) and panel F as a hookworm (0)
5. **0**: both eggs misread as direct-cycle nematodes

---

## Blind-test record (image + prompt only, no web; hardened instructions)

| Version | Run | Model | Panel D | Panel F arrowhead | Answer |
|---|---|---|---|---|---|
| v1 (D + B) | A | Opus | Strongyloides (0) | (B taeniid 1) | 12 |
| v1 | B | Opus | Physaloptera (1) | (B taeniid 1) | 31 ✓ |
| v1 | C | Sonnet | trematode (2) | (B taeniid 1) | 50 |
| v2 (D + B) | A–C | Opus ×3 | spirurid (1) | (B taeniid 1) | 31 ✓ ×3 |
| **v3 (D + F)** | A | Opus | Physaloptera (1) | hookworm (0) | **19** |
| **v3** | B | Opus | Physaloptera (1) | hookworm (0) | **19** |
| **v3** | C | Opus | Physaloptera (1) | hookworm (0) | **19** |
| **v3** | D | Sonnet | Spirometra-type (2) | hookworm (0) | **38** |

v3 targets the weakness observed in v2: Opus reads Diphyllobothriid eggs filled with vitelline cells as morulated hookworm eggs. Run B of v3 listed Spirometra as a candidate and rejected it because it saw no operculum.

## Known risks
- The operculum of the panel F egg is not clearly visible at this resolution. Its identity rests on its fully packed vitelline contents, its match with the labelled Spirometra eggs elsewhere in the figure, and the authors' legend.
- Spirometra and hookworm egg size ranges overlap, so size alone does not separate them.
- The authors note that spirurid larvated eggs in felid faeces may come from prey (pseudoparasitism). Any spirurid still has 1 obligatory intermediate host, so the count does not change.

---

## Model failure selection (draft, to finalise from the platform responses)
Error type: Label–element mis-binding / Unextracted given (prior override), depending on the response.
Template justification: The response measured the panel F arrowhead egg correctly (about 55 × 36 µm) but called it a morulated hookworm egg (0). It did not compare it with the identical vitelline-cell-filled eggs elsewhere in the figure. Because of that, it missed the Spirometra identity and its two obligatory intermediate hosts (copepod, then vertebrate). The error comes from misreading the image, not from arithmetic: 19 × 1 + 12 × 0 = 19 instead of 19 × 1 + 12 × 2 = 43.
