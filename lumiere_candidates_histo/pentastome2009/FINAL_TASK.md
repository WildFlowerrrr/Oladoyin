# Lumière task: Histopathology, encapsulated parasites in human tissue

**Subdomain:** Histopathology
**Image:** `Image1_Fig3_PLoSNTD2009.jpg` (1502 × 1624 px, 0.8 MB). This is Figure 3 of the source, whole and unedited. It comes from the publisher's original TIFF and was converted to JPEG with no cropping, resizing or enhancement.

**Source:** Tappe D, Büttner DW. Diagnosis of human visceral pentastomiasis. *PLoS Negl Trop Dis* 2009;3(2):e320. doi:10.1371/journal.pntd.0000320. PMCID PMC2643528. Licence: CC BY 4.0 (Creative Commons Attribution). Peer-reviewed.

---

## Prompt

Image 1 shows histological sections of encapsulated parasites removed from human tissues (haematoxylin–eosin in A and C; trichrome in B, D, E and F). Scale bars: A–C = 500 µm; D and E = 40 µm; F = 20 µm. Labels and arrows were added by the original authors. In which vertebrates do the parasites shown in Image 1 reach sexual maturity? Answer by naming the host animals at the level of family or order (for example, felids).

## Ground-truth final answer (GTFA)

**Snakes (Serpentes; for example, pythons and vipers) and canids (Canidae; for example, dogs and wolves).** Both host groups must be named.

## Answer format

The host animals at the level of family or order. Example: "felids". An answer naming only one of the two groups is incorrect.

---

## Image description (observational)

The figure has six panels, A–F, arranged as two large panels on top and four smaller panels below. Each has a white panel letter in the upper left and a black scale bar in the lower left or lower centre.

- **Panel A (haematoxylin–eosin, scale bar 500 µm)** shows a single worm-like organism coiled into a tight C-shaped spiral about 3 mm across, inside a thin capsule. Its outer body wall is divided into regular, prominent transverse rings, seen most clearly along the inner curve (black arrowhead). A dark, curved sclerotized structure near the rounded anterior end is marked by a black arrow. A band of large, rounded gland cells runs along the body and is labelled "ag". A thin, loose outer membrane separate from the body is labelled "ex". No projections are visible on the surface of the rings.
- **Panel B (trichrome)** shows a round cross-section of a similar organism inside a fibrous capsule within lung-like tissue. A central intestine is labelled "in". Two dark red clusters of acidophilic gland cells are labelled "ag", and blue-grey subcuticular gland cells under the body wall are labelled "sg". A muscle layer is labelled "mu", a genital primordium "gt", and a separate outer membrane "ex".
- **Panel C (haematoxylin–eosin, scale bar 500 µm)** shows the anterior end of a flatter, broader organism lying in a lymph node full of small lymphocytes. Two pairs of curved, refractile hooks near the anterior margin are marked by black arrows. An intestine is labelled "in" and pink gland cells "ag".
- **Panel D (trichrome, scale bar 40 µm)** shows a strip of body wall with regular, saw-toothed transverse rings. Each ring carries a short, pointed, bright red cuticular projection at its posterior edge (arrow).
- **Panel E (40 µm)** shows a close-up of a row of fine, hair-like cuticular projections (arrow) above a layer of nucleated subcuticular cells and gland cells ("sg").
- **Panel F (20 µm)** shows one large, curved, red cuticular projection about 20–30 µm long. Its inner core and base are marked by a black arrowhead.

---

## Golden solution

**Step 1: decide what kind of organism this is.**
Every panel shows features of a pentastome (tongue-worm) nymph, the larval stage found in an intermediate host:
- a ringed (annulated) cuticle;
- a shed cuticle (exuvium, "ex") from an earlier moult, kept inside the host capsule;
- large acidophilic glands ("ag") and subcuticular glands ("sg");
- an intestine ("in");
- two pairs of curved oral hooks beside the mouth (C, arrows).

So humans are accidental intermediate hosts here. The adults, which mature sexually, live in a vertebrate definitive host.

**Step 2: separate the two morphotypes using the scale bars.**

*Panels A–B: Armillifer.*
- The nymph in A is cylindrical and tightly coiled.
- Its few, broad rings carry no cuticular spines.
- Its body is roughly \(\approx 1.3 \times 500\,\mu\text{m} \approx 0.65\,\text{mm}\) thick, and the coil is \(\approx 6.5 \times 500\,\mu\text{m} \approx 3.2\,\text{mm}\) across.
- These features match *Armillifer*: a cylindrical nymph with spiral rings, 13–23 mm long when uncoiled.

*Panels C–F: Linguatula.*
- Panel C shows a flattened nymph in a lymph node.
- Panels D–F show a row of cuticular spines on the posterior edge of every ring.
- In F the spine measures \(\approx 1.0\text{–}1.5 \times 20\,\mu\text{m} \approx 20\text{–}30\,\mu\text{m}\). This fits the 16–32 µm spines of *Linguatula serrata*.
- Among the pentastomes that infect humans, only *L. serrata* has prominent cuticular spines (Tappe & Büttner 2009).

So the figure contains two genera, not one. Panel B adds the internal anatomy shared by pentastomes (acidophilic and subcuticular glands, gut, genital primordium). It does not change which host groups make up the answer.

**Step 3: name the definitive host of each genus.**
- \(\textit{Armillifer}\) (A–B): adults live in the respiratory tract of large snakes, mainly pythons and vipers. So the host is **snakes (Serpentes)**.
- \(\textit{Linguatula serrata}\) (C–F): adults live in the nasopharynx of dogs, wolves and other canids. So the host is **canids (Canidae)**.

\[
\{\text{A, B}\}\to\textit{Armillifer}\to\text{snakes};\qquad \{\text{C–F}\}\to\textit{Linguatula}\to\text{canids}
\]

**Final answer:** snakes (Serpentes) and canids (Canidae).

---

## References

1. Tappe D, Büttner DW. Diagnosis of human visceral pentastomiasis. *PLoS Negl Trop Dis.* 2009;3(2):e320. doi:10.1371/journal.pntd.0000320.
   - *Sections used:* Figure 3 and its legend, which identifies A–B as *Armillifer* sp. and C–F as *L. serrata*. Also the introduction ("final hosts: dogs and other carnivores for *Linguatula*, several species of large snakes for *Armillifer* and *Porocephalus*") and the table "Characteristics of Pentastomes Infecting Humans" (definitive hosts; nymph morphology: *L. serrata* flat with a row of spines on each annulus, *Armillifer* cylindrical with spiral rings). Finally, the diagnosis section ("only *L. serrata* has prominent spines … 32 µm to 16 µm").
2. Lazo RF, Hidalgo E, Lazo JE, Bermeo A, Llaguno M. Ocular linguatuliasis in Ecuador: case report and morphometric study of the larva of *Linguatula serrata*. *Am J Trop Med Hyg.* 1999;60(3):405–409. doi:10.4269/ajtmh.1999.60.405.
   - *Sections used:* morphometric description of the *L. serrata* nymph (spined annuli, nymph size).
3. Tappe D, Sulyok M, Riu T, et al. Co-infections in visceral pentastomiasis, Democratic Republic of the Congo. *Emerg Infect Dis.* 2016;22(8):1333–1339. doi:10.3201/eid2208.151895.
   - *Sections used:* adult *Armillifer* in the respiratory tract of snakes (Figure 3) and annulated *Armillifer* nymphs in human tissue.

---

## Distractors (plausible wrong answers)

1. **Snakes only.** This treats all six panels as *Armillifer*, missing the spined annuli in D–F. It was the most common model answer.
2. **Canids only.** This treats all six panels as *Linguatula*, from the spines in D–F, missing the unspined, cylindrical coiled nymph in A.
3. **Crocodilians.** This misreads the nymphs as *Sebekia* or another crocodilian pentastome.
4. **Felids.** This confuses the nymphs with cestode or nematode larval stages that mature in cats.
5. **Humans or primates.** This misreads the encapsulated nymphs as adults maturing in the host they came from.

## Why the models fail (data extraction error)

All four blind runs saw the image only. Each identified the organisms as pentastome nymphs but treated the six panels as **one** genus.

| Run | Answer | What happened |
|---|---|---|
| Opus run 1 | snakes only | called all six panels *Armillifer* |
| Opus run 2 | snakes only | called all six panels *Armillifer* |
| Sonnet | snakes only | called all six panels *Armillifer* |
| Opus run 3 | canids only | called all six panels *Linguatula*, from the spines in D and F |

- In the three *Armillifer* runs, the models dismissed or reread the rows of cuticular spines on every ring in D–F as "sclerotized openings". They also ignored the flattened nymph in a lymph node in C.
- In the *Linguatula* run, the model ignored that A shows a cylindrical, coarsely ringed, unspined coiled nymph.

Every failure comes from misreading the image: not recognising that two different nymph morphotypes are present. It does not come from arithmetic, text recognition or missing host knowledge. Each run named the correct host for the genus it had chosen.

**Blind-test record (image only):**

| Model | Runs | Correct |
|---|---|---|
| Opus | 3 | 0 |
| Sonnet | 1 | 0 |
| **Total** | **4** | **0** |

## Risks and notes

- **Identification is caption-confirmed.** The genus assignments come from the figure legend written by the authors, both pentastomiasis specialists. Spines on every annulus (D–F) are the textbook feature that separates *Linguatula* from *Armillifer* in human tissue.
- **Panel B is a cross-section and cannot be assigned to a genus on its own.** The answer does not depend on it, because the two host groups follow from A (*Armillifer*) and D–F (*Linguatula*). Panel B still adds the shared internal anatomy used in step 1.
- **The prompt does not say whether one or several organisms are present.** It does not say which panels share an organism. An earlier wording ("group or groups") let both models solve the task, so the neutral wording is deliberate.
- **Overlap with earlier tasks:** none. The organisms (pentastomes) and the question structure (definitive hosts for a mixed-genus figure) differ from the earlier Jaguar task, which was a count of intermediate hosts for *Oncicola*/*Spirometra*.
