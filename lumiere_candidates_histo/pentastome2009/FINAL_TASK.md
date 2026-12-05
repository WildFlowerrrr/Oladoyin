# Lumière task: Histopathology, encapsulated parasites in human tissue

**Subdomain:** Histopathology
**Image:** `Image1_Fig3_PLoSNTD2009.jpg` (1502 × 1624 px, 0.8 MB). This is Figure 3 of the source, whole and unedited. It comes from the publisher's original TIFF and was converted to JPEG with no cropping, resizing or enhancement.

**Source:** Tappe D, Büttner DW. Diagnosis of human visceral pentastomiasis. *PLoS Negl Trop Dis* 2009;3(2):e320. doi:10.1371/journal.pntd.0000320. PMCID PMC2643528. Licence: CC BY 4.0 (Creative Commons Attribution). Peer-reviewed.

---

## Prompt

Image 1 shows histological sections of encapsulated parasites removed from the tissues of different human patients (haematoxylin–eosin in A and C; trichrome in B, D, E and F). Scale bars: A–C = 500 µm; D and E = 40 µm; F = 20 µm. Labels and arrows were added by the original authors. Abbreviations: ag, acidophilic glands; ex, exuvia (shed cuticle); gt, primordial genital tract; in, intestine; mu, muscles; sg, subcuticular glands. In which vertebrates do the parasites shown in Image 1 reach sexual maturity? Answer by naming the host animals at the level of family or order (for example, felids).

## Ground-truth final answer (GTFA)

**Snakes (Serpentes; for example, pythons and vipers) and canids (Canidae; for example, dogs and wolves).** Both host groups must be named.

**Grading rules**

- **Accept** an answer that names both of these groups, in any order:
  - the snake group: snakes, Serpentes, ophidians, pythons/Pythonidae, vipers/Viperidae, boas/Boidae;
  - the canid group: canids, Canidae, dogs, wolves, foxes, jackals.
- Extra detail is fine, for example the respiratory tract or nasopharynx as the site, or the genus names *Armillifer* and *Linguatula*. Naming other carnivores as additional, less common hosts of *Linguatula* is also fine, as long as canids are named.
- **Reject:**
  - only one of the two groups, with or without hedging such as "if it were *Linguatula*…";
  - "reptiles", "Squamata" or "carnivores" alone, in place of snakes or canids;
  - crocodilians, felids, humans or primates in place of either group.

## Answer format

The host animals at the level of family or order. Example: "felids". An answer naming only one of the two groups is incorrect.

---

## Image description (observational)

The figure has six panels, A–F, arranged as two large panels on top and four smaller panels below. Each has a white panel letter in the upper left and a black scale bar in the lower left or lower centre.

The authors' labels are:

| Label | Meaning |
|---|---|
| ag | acidophilic glands |
| sg | subcuticular glands |
| ex | exuvium (shed cuticle) |
| in | intestine |
| mu | muscles |
| gt | primordial genital tract |

Arrows and arrowheads point to the structures described below.

- **Panel A (haematoxylin–eosin, scale bar 500 µm)** shows a single cylindrical, worm-like organism inside a thin capsule. It is coiled into a tight C-shaped spiral about 3–4 mm across.
  - Its body wall is divided into broad, prominent transverse rings, seen most clearly along the inner curve (black arrowhead).
  - A dark, curved sclerotized structure near the rounded anterior end is marked by a black arrow.
  - A band of large, rounded gland cells runs along the body ("ag"), and a thin, loose outer membrane lies separate from the body ("ex").
  - No projections are visible on the surface of the rings at this magnification.
- **Panel B (trichrome)** shows a round cross-section of a similar organism inside a fibrous capsule within lung-like tissue. It contains:
  - a central intestine ("in");
  - two dark red clusters of gland cells ("ag");
  - blue-grey gland cells under the body wall ("sg");
  - a muscle layer ("mu");
  - a genital primordium ("gt");
  - a separate outer membrane ("ex").
- **Panel C (haematoxylin–eosin, scale bar 500 µm)** shows the anterior end of a flatter, broader organism lying in a lymph node full of small lymphocytes.
  - Two pairs of curved, refractile hooks near the anterior margin are marked by black arrows.
  - An intestine ("in") and pink gland cells ("ag") are labelled.
- **Panel D (trichrome, scale bar 40 µm)** shows a strip of body wall with regular, saw-toothed transverse rings. Each ring carries a short, pointed, bright red cuticular projection at its posterior edge (arrow).
- **Panel E (40 µm)** shows a close-up of a row of fine cuticular projections (arrow) above a layer of nucleated subcuticular cells and gland cells ("sg").
- **Panel F (20 µm)** shows one large, curved, red cuticular projection. Its inner core and base are marked by a black arrowhead.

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

First, convert each panel's scale bar from pixels to µm, measured on the 1502 × 1624 px image:

\[
\text{A: } \frac{500\,\mu\text{m}}{91\,\text{px}} \approx 5.5\,\mu\text{m/px};\qquad
\text{D: } \frac{40\,\mu\text{m}}{101\,\text{px}} \approx 0.40\,\mu\text{m/px};\qquad
\text{F: } \frac{20\,\mu\text{m}}{159\,\text{px}} \approx 0.13\,\mu\text{m/px}
\]

*Panel A: Armillifer.* The identification rests on shape and size that are clearly visible.
- The nymph is cylindrical, not flattened, and is coiled tightly into a C.
- Its body is \(\approx 165\,\text{px} \times 5.5\,\mu\text{m/px} \approx 0.9\,\text{mm}\) thick.
- The coil measures \(\approx 570 \times 680\,\text{px} \approx 3.1 \times 3.7\,\text{mm}\).
- It has few, broad rings. About 11 rings span 330 px along the inner curve, so they are \(\approx 30\,\text{px} \times 5.5\,\mu\text{m/px} \approx 165\,\mu\text{m}\) apart.
- A cylindrical, coiled nymph with broad spiral rings matches *Armillifer*, whose nymph is 13–23 mm long when uncoiled.
- The lack of visible ring spines at this magnification supports the identification but is not needed for it.

*Panels C–F: Linguatula.*
- Panel C shows a flattened, broad nymph in a lymph node.
- Panel D shows many narrow annuli, \(\approx 90\text{–}110\,\text{px} \times 0.40\,\mu\text{m/px} \approx 36\text{–}44\,\mu\text{m}\) apart. Each carries a spine at its posterior edge.
- In F the spine is \(\approx 1.4 \times 20\,\mu\text{m} \approx 28\,\mu\text{m}\) long. Because it is cut obliquely, this is a lower bound. It fits the 16–32 µm spines of *Linguatula serrata*.
- Among the pentastomes that infect humans, only *L. serrata* has prominent cuticular spines (Tappe & Büttner 2009).
- Spaced about 40 µm apart, the annuli in D cannot be the same rings as the 165 µm rings in A. The panels therefore show a second, spined morphotype.

So the figure contains two genera, not one.

*Panel B* is a cross-section. It shows the internal anatomy that all pentastome nymphs share (acidophilic and subcuticular glands, gut, genital primordium) and supports step 1. On its own it cannot be assigned to a genus, and the answer does not depend on it: the two host groups follow from A and from C–F.

**Step 3: name the definitive host of each genus.**
- \(\textit{Armillifer}\) (A): adults live in the respiratory tract of large snakes, mainly pythons and vipers. So the host is **snakes (Serpentes)**.
- \(\textit{Linguatula serrata}\) (C–F): adults live in the nasopharynx of dogs, wolves and other canids. So the host is **canids (Canidae)**.

\[
\text{A}\to\textit{Armillifer}\to\text{snakes};\qquad \{\text{C–F}\}\to\textit{Linguatula}\to\text{canids}
\]

**Final answer:** snakes (Serpentes) and canids (Canidae).

---

## References

1. Tappe D, Büttner DW. Diagnosis of human visceral pentastomiasis. *PLoS Negl Trop Dis.* 2009;3(2):e320. doi:10.1371/journal.pntd.0000320.
   - *Sections used:*
     - Figure 3 and its legend, which identifies A–B as *Armillifer* sp. and C–F as *L. serrata*.
     - The introduction: "final hosts: dogs and other carnivores for *Linguatula*, several species of large snakes for *Armillifer* and *Porocephalus*".
     - The table "Characteristics of Pentastomes Infecting Humans": definitive hosts, and nymph morphology (*L. serrata* flat with a row of spines on each annulus; *Armillifer* cylindrical with spiral rings, 13–23 mm).
     - The diagnosis section: "only *L. serrata* has prominent spines … 32 µm to 16 µm".
2. Lazo RF, Hidalgo E, Lazo JE, Bermeo A, Llaguno M. Ocular linguatuliasis in Ecuador: case report and morphometric study of the larva of *Linguatula serrata*. *Am J Trop Med Hyg.* 1999;60(3):405–409. doi:10.4269/ajtmh.1999.60.405.
   - *Sections used:* morphometric description of the *L. serrata* nymph (spined annuli, nymph size).
3. Tappe D, Sulyok M, Riu T, et al. Co-infections in visceral pentastomiasis, Democratic Republic of the Congo. *Emerg Infect Dis.* 2016;22(8):1333–1339. doi:10.3201/eid2208.151895.
   - *Sections used:* adult *Armillifer* in the respiratory tract of snakes (Figure 3) and annulated *Armillifer* nymphs in human tissue.

---

## Distractors (plausible wrong answers)

1. **Snakes only.** This treats all six panels as *Armillifer* and misses the spined annuli in D–F. It was the most common model answer.
2. **Canids only.** This treats all six panels as *Linguatula*, from the spines in D–F, and misses the cylindrical, broadly ringed coiled nymph in A.
3. **Crocodilians.** This misreads the nymphs as *Sebekia* or another crocodilian pentastome.
4. **Felids.** This confuses the nymphs with cestode or nematode larval stages that mature in cats.
5. **Humans or primates.** This misreads the encapsulated nymphs as adults maturing in the host they came from.

## Why the models fail (data extraction error)

Every blind run saw the image only. Each identified the organisms as pentastome nymphs but treated the six panels as **one** genus.

| Run | Prompt | Answer | What happened |
|---|---|---|---|
| Opus run 1 | original wording | snakes only | called all six panels *Armillifer* |
| Opus run 2 | original wording | snakes only | called all six panels *Armillifer* |
| Sonnet run 1 | original wording | snakes only | called all six panels *Armillifer* |
| Opus run 3 | original wording | canids only | called all six panels *Linguatula*, from the spines in D and F |
| Opus run 4 | final wording | snakes only | called all panels *Armillifer*; mentioned the spines in D but kept one genus |
| Opus run 5 | final wording | snakes only | read the structures in D and F as "sclerotized openings"; ruled out *Linguatula* |
| Opus run 6 | final wording | snakes only | identified the genus from body shape alone |
| Sonnet run 2 | final wording | snakes only | "could not rule out *Linguatula*" but answered snakes only |

The final wording adds "from the tissues of different human patients" to the original wording.

**Re-test after the prompt checker asked for the abbreviations to be defined (current prompt, 8 runs):**

| Model | Runs | Correct | Answers |
|---|---|---|---|
| Opus | 5 | 1 | 4 × snakes only; 1 × snakes and canids |
| Sonnet | 3 | 1 (+1 borderline) | 1 × snakes only; 1 × snakes and canids; 1 × "snakes … plus canids if *Linguatula* is among them" (hedged, could not separate the genera) |

With the abbreviations defined the task is still failed most of the time, but no longer every time (about 2–3 of 8 correct).

- In the *Armillifer* runs, the models dismissed the rows of cuticular spines on every ring in D–F, or reread them as "sclerotized openings". They also ignored the flattened nymph in a lymph node in C.
- In the *Linguatula* run, the model ignored that A shows a cylindrical, broadly ringed, coiled nymph without spines.

Every failure comes from misreading the image: the models did not recognise that two different nymph morphotypes are present. It does not come from arithmetic, text recognition or missing host knowledge. Each run named the correct host for the genus it had chosen.

**Blind-test record (image only):**

| Model | Prompt | Runs | Correct |
|---|---|---|---|
| Opus | original wording | 3 | 0 |
| Sonnet | original wording | 1 | 0 |
| Opus | final wording | 3 | 0 |
| Sonnet | final wording | 1 | 0 |
| Opus | current wording (with abbreviations) | 5 | 1 |
| Sonnet | current wording (with abbreviations) | 3 | 1 (+1 borderline) |
| **Total** | | **16** | **2 (+1 borderline)** |

## Risks and notes

- **Identification is caption-confirmed.** The genus assignments come from the figure legend written by the authors, both pentastomiasis specialists. In the golden solution they rest on features visible in the image, with measured sizes:
  - cylindrical shape, coiling and broad rings about 165 µm apart in A;
  - a flattened nymph in C;
  - narrow annuli about 40 µm apart, each with a spine of about 28 µm, in D–F.
- **Panel B cannot be assigned to a genus on its own.** The answer does not depend on it. It is kept because the figure must stay whole, and it supports step 1.
- **"Different human patients" is factual and neutral.** It comes from the legend, where the panels are separate cases from the omentum, lung and lymph node. It does not say how many organisms or genera are present, or which panels share one. A wording that hinted at plurality ("group or groups") let both models solve the task, so the neutral wording is deliberate. The added phrase did not help: 0 of 4 runs were correct.
- **Defining the abbreviations raised the solve rate.** The prompt checker flagged the undefined labels as a major error, so the abbreviations are now in the prompt, copied from the figure legend. Arrows are deliberately left undefined, because the legend defines them as spines and that would give the answer away. After this change, 2 of 8 runs answered correctly and 1 more hedged. Each platform block is a single run, so there is a real chance (roughly 1 in 4 per block) that one of them solves it.
- **Measurements are approximate.** They were made in pixels on the published image and are rounded. None of the steps depends on a precise value, and the about fourfold difference between the ring spacings in A and D is far larger than the measurement error.
- **Overlap with earlier tasks:** none. The organisms (pentastomes) and the question structure (definitive hosts for a mixed-genus figure) differ from the earlier Jaguar task, which was a count of intermediate hosts for *Oncicola* and *Spirometra*.
