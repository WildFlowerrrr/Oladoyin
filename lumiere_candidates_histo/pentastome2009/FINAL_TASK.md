# Lumière task: Histopathology, encapsulated parasites in human tissue (v3 — after Pass@4 return and Block 2 pass)

## Subdomain
Histopathology

## Image
`Image1_Fig3_PLoSNTD2009.jpg` (1502 × 1624 px, 0.8 MB). This is Figure 3 of Tappe & Büttner, *PLoS Negl Trop Dis* 2009;3(2):e320 (doi:10.1371/journal.pntd.0000320, PMC2643528, CC BY 4.0), whole and unedited.

## Prompt
Image 1 shows histological sections of encapsulated parasites in human tissue, in six panels labelled A–F. Scale bars: A and C, $500\ \mu\mathrm{m}$; D and E, $40\ \mu\mathrm{m}$; F, $20\ \mu\mathrm{m}$ (panel B has no scale bar). Abbreviations printed on the image: ag, acidophilic glands; ex, exuvia (shed cuticle); gt, primordial genital tract; in, intestine; mu, muscles; sg, subcuticular glands. In which vertebrates do the parasites shown in panels A and E reach sexual maturity? Answer by naming the host animals at the level of family or order (for example, felids).

Revision v3 (after platform Block 2 passed v2): question narrowed to panels A and E; the line "labels and arrows were added by the original authors" removed (it signalled a published figure, and Block 2 named the source paper). Platform v2 errors: Block 1 read all panels as Linguatula (canids only); Block 2 read E as Armillifer. Both errors give a wrong answer to v3.

## Answer format
Unordered list

## GTFA
Snakes (Serpentes; for example, pythons and vipers) and canids (Canidae; for example, dogs and wolves). Both host groups must be named.

**Grading rules**
- Accept an answer that names both of these groups, in any order:
  - the snake group: snakes, Serpentes, ophidians, pythons/Pythonidae, vipers/Viperidae, boas/Boidae;
  - the canid group: canids, Canidae, dogs, wolves, foxes, jackals.
- Extra detail is fine, for example the respiratory tract or nasopharynx as the site, or the genus names *Armillifer* and *Linguatula*. Naming other carnivores as additional, less common hosts of *Linguatula* is also fine, as long as canids are named.
- Reject:
  - only one of the two groups, with or without hedging such as "if it were *Linguatula*…";
  - "reptiles", "Squamata" or "carnivores" alone, in place of snakes or canids;
  - crocodilians, felids, humans or primates in place of either group.

## Image description
The figure has six panels, A–F, each marked with a white or black capital letter in its upper-left corner. The top row holds two large panels side by side (A left, B right). The bottom row holds one large panel on the left (C) and, to its right, a wide horizontal panel (D) above two smaller panels side by side (E left, F right). Black horizontal scale bars appear in the lower left of A, D, E and F and in the lower right of C; B has no scale bar. The labels printed on the image are ag, sg, ex, in, mu and gt, plus black arrows and arrowheads.

Panel A (purple-pink stain): a single worm-like body coiled into a tight C-shaped spiral inside a thin, wavy outer membrane, on a pale background. Its wall is divided into regular, broad transverse rings, seen most clearly along the inner curve (black arrowhead). A black arrow points to a small dark curved structure near the rounded upper end. A band of rounded, closely packed cells runs along the outer curve and is labelled "ag". The loose outer membrane is labelled "ex". No projections are visible on the ring surfaces at this magnification.

Panel B (pink, blue and dark-red stain): a round cross-section of a body inside a thin, layered outer wall, surrounded by streaky red-purple and blue fibrous tissue. Near the centre is a large oval cavity filled with pink granular material, labelled "in". Two dark red, lobulated cell clusters lie on either side and are labelled "ag". A row of blue-grey cells beneath the body wall on the left is labelled "sg". A pale fibrous layer next to them is labelled "mu". A small branched structure below the centre is labelled "gt". A thin separate membrane at the upper left is labelled "ex".

Panel C (purple-pink stain): the broad, rounded end of a flattened body, separated by a clear white space from surrounding tissue made of densely packed small dark-purple dots. Near its upper margin are two pairs of pale, curved, hook-shaped structures, marked by two black arrows. A folded central structure near the bottom is labelled "in". Pink cell clusters at the lower right are labelled "ag". The scale bar spans most of the lower edge of the panel.

Panel D (red and purple stain): a horizontal strip of body wall with a saw-toothed outline made of regular rectangular segments. A bright red outer layer covers each segment, and each segment ends in a short, pointed red projection at its posterior edge (black arrow, upper right). Red-purple debris lies above the strip.

Panel E (purple stain): a close-up showing a row of pale, evenly spaced, finger-like projections along the top edge (black arrow), above a layer of dark oval nuclei. A pink region at the lower right is labelled "sg".

Panel F (red and purple stain): a close-up of a single large, curved, bright red projection rising from a red base. A black arrowhead marks a paler inner core at its base.

## Golden solution
**Step 1: decide what kind of organism this is.**
Every panel shows features of a pentastome (tongue-worm) nymph, the larval stage found in an intermediate host:
- a ringed (annulated) cuticle;
- a shed cuticle (exuvia, "ex") from an earlier moult, kept inside the host capsule;
- large acidophilic glands ("ag") and subcuticular glands ("sg");
- an intestine ("in");
- two pairs of curved oral hooks beside the mouth (C, arrows).

So humans are accidental intermediate hosts here. The adults, which mature sexually, live in a vertebrate definitive host.

**Step 2: separate the two morphotypes using the scale bars.**
First, convert each panel's scale bar from pixels to µm, measured on the 1502 × 1624 px image:
\[ \text{A: } \frac{500\,\mu\text{m}}{91\,\text{px}} \approx 5.5\,\mu\text{m/px};\quad \text{D: } \frac{40\,\mu\text{m}}{101\,\text{px}} \approx 0.40\,\mu\text{m/px};\quad \text{F: } \frac{20\,\mu\text{m}}{159\,\text{px}} \approx 0.13\,\mu\text{m/px} \]

*Panel A: Armillifer.* The identification rests on shape and size that are clearly visible.
- The nymph is cylindrical, not flattened, and is coiled tightly into a C.
- Its body is \( \approx 165\,\text{px} \times 5.5\,\mu\text{m/px} \approx 0.9\,\text{mm} \) thick.
- The coil measures \( \approx 570 \times 680\,\text{px} \approx 3.1 \times 3.7\,\text{mm} \).
- It has few, broad rings. About 11 rings span 330 px along the inner curve, so they are \( \approx 30\,\text{px} \times 5.5\,\mu\text{m/px} \approx 165\,\mu\text{m} \) apart.
- A cylindrical, coiled nymph with broad spiral rings matches *Armillifer*, whose nymph is 13–23 mm long when uncoiled.
- The lack of visible ring spines at this magnification supports the identification but is not needed for it.

*Panels C–F: Linguatula.*
- Panel C shows a flattened, broad nymph.
- Panel D shows many narrow annuli, \( \approx 90\text{–}110\,\text{px} \times 0.40\,\mu\text{m/px} \approx 36\text{–}44\,\mu\text{m} \) apart. Each carries a spine at its posterior edge.
- In F the spine is \( \approx 1.4 \times 20\,\mu\text{m} \approx 28\,\mu\text{m} \) long. Because it is cut obliquely, this is a lower bound. It fits the 16–32 µm spines of *Linguatula serrata*.
- Among the pentastomes that infect humans, only *L. serrata* has prominent cuticular spines (Tappe & Büttner 2009).
- Spaced about 40 µm apart, the annuli in D cannot be the same rings as the 165 µm rings in A. The panels therefore show a second, spined morphotype.

So the figure contains two genera, not one.

*Panel B* is a cross-section. It shows the internal anatomy that all pentastome nymphs share (acidophilic and subcuticular glands, gut, genital primordium) and supports step 1. On its own it cannot be assigned to a genus, and the answer does not depend on it: the two host groups follow from A and from C–F.

**Step 3: name the definitive host of each genus.**
- \( \textit{Armillifer} \) (A): adults live in the respiratory tract of large snakes, mainly pythons and vipers. So the host is snakes (Serpentes).
- \( \textit{Linguatula serrata} \) (C–F): adults live in the nasopharynx of dogs, wolves and other canids. So the host is canids (Canidae).

\[ \text{A}\to\textit{Armillifer}\to\text{snakes};\qquad \{\text{C–F}\}\to\textit{Linguatula}\to\text{canids} \]

**Final answer:** snakes (Serpentes) and canids (Canidae).

## References
1. Tappe D, Büttner DW. Diagnosis of human visceral pentastomiasis. *PLoS Negl Trop Dis.* 2009;3(2):e320. https://doi.org/10.1371/journal.pntd.0000320 (open access, CC BY 4.0: https://pmc.ncbi.nlm.nih.gov/articles/PMC2643528/)
   - Figure 3 and its legend: the source image. The legend identifies A–B as *Armillifer* sp. (omentum, lung) and C–F as *Linguatula serrata* (lymph node; annuli with a spine on each, D–F), and gives the scale bars (A–C 500 µm; D, E 40 µm; F 20 µm). It also defines the abbreviations ag, sg, ex, in, mu and gt.
   - Introduction: "final hosts (dogs and other carnivores for *Linguatula*, several species of large snakes for *Armillifer* and *Porocephalus*)". Supports Step 3.
   - Table 1, "Characteristics of Pentastomes Infecting Humans":
     - definitive hosts: *L. serrata* in dogs and wolves (nasopharynx); *Armillifer* in pythons (respiratory tract);
     - nymph morphology: *L. serrata* flat and annulated with a row of spines on each annulus, 4–6 mm; *A. armillatus* cylindrical with spiral rings, 13–23 mm.

     Supports Steps 2 and 3.
   - Histological diagnosis section: only *L. serrata* has prominent cuticular spines, measuring 32 µm in the anterior part and 16 µm in the posterior parts. Supports the panel F measurement in Step 2.
2. Lazo RF, Hidalgo E, Lazo JE, Bermeo A, Llaguno M. Ocular linguatuliasis in Ecuador: case report and morphometric study of the larva of *Linguatula serrata*. *Am J Trop Med Hyg.* 1999;60(3):405–409. https://doi.org/10.4269/ajtmh.1999.60.405
   - Morphometric description of the *L. serrata* nymph (spined annuli, nymph size). Supports the *Linguatula* morphotype in Step 2.
3. Tappe D, Sulyok M, Riu T, et al. Co-infections in visceral pentastomiasis, Democratic Republic of the Congo. *Emerg Infect Dis.* 2016;22(8):1333–1339. https://doi.org/10.3201/eid2208.151895
   - Figure 3: adult *Armillifer* in the respiratory tract of snakes. Also histology of annulated *Armillifer* nymphs in human tissue. Supports the *Armillifer* identification (Step 2) and the snake definitive host (Step 3).

## Distractors
(Each distractor names only one host group, or the wrong group. The correct answer requires both snakes and canids, so every one of these is verifiably incomplete or wrong. The first — snakes alone — is the error all four blind models made with the harder prompt; the second — canids alone — was the error the models made with the earlier wording.)
- Snakes (Serpentes)
- Canids (Canidae)
- Crocodilians (Crocodylia)
- Ruminants (Bovidae)
- Humans or primates (Primates)

## Model failure selection
Block 1 - Response 1 (snakes only; representative of 4 of 4 blind runs). The platform re-generates its own Block 1 / Block 2 on resubmission; if a block instead gives canids only, the mirror-image justification in the earlier version of this file applies.

## Error type
Data extraction error (misreading the image)

## Failure justification
The block failed: it answered with snakes only — "Pythonidae (pythons)" and "Viperidae (vipers)" — and omitted canids. The correct answer is snakes (Serpentes) **and** canids (Canidae).

The model correctly identified the organisms as pentastome (tongue-worm) nymphs and correctly read the coiled, broadly ringed body in panel A as *Armillifer* (definitive host: snakes). It then applied that single identification to all six panels and never assigned panels C–F to a second genus. This is an image-reading error, not a knowledge error: its host biology for the genus it chose was correct.

It did not give panels C–F independent weight. Panel A is the first and largest panel and shows the unmistakable *Armillifer* morphotype — cylindrical, tightly coiled, with broad rings ≈ 165 µm apart (30 px × 500 µm / 91 px, measured on A's own 500 µm scale bar) and no spines. Anchoring on it, the model treated the whole figure as one worm. But panels D, E and F show a different cuticle: fine annuli ≈ 40 µm apart (≈ 100 px × 40 µm / 101 px, on D's 40 µm scale bar), each carrying a pointed spine, with a single large spine in F (≈ 28 µm). Annuli four times finer than those in A, and bearing spines that A lacks, cannot belong to the same worm as A. Among the pentastomes that infect humans, only *Linguatula serrata* has prominent cuticular spines; its definitive hosts are canids.

Panel C reinforces the second morphotype: a flattened (not cylindrical) nymph with two pairs of oral hooks, lying in lymphoid tissue — the *Linguatula* presentation, not *Armillifer*.

Because the model did not recognise that the figure contains two nymph morphotypes (*Armillifer* in A–B, *Linguatula* in C–F), it named only the snake hosts of *Armillifer* and omitted canids, the definitive hosts of *Linguatula*. The failure comes entirely from reading six panels as one organism.

## Test record
- **Blind tests with the harder (resubmission) prompt — image only, no web:** 4 runs, **0 correct (4/4 failed)**.
  - Opus: 0 of 3 correct — all answered snakes only (Pythonidae + Viperidae), omitting canids.
  - Sonnet: 0 of 1 correct — snakes only (Pythonidae, Viperidae, Boidae), omitting canids.
  - Failure mechanism in every run: the whole figure read as a single *Armillifer*-type (snake-hosted) nymph; the spined *Linguatula* morphotype in C–F was not separated out.
- **Earlier wording ("different human patients", stain grouping) — returned for failing Pass@4:** platform passed within 4 tries; blind runs 2 of 8 correct (Opus 1/5, Sonnet 1/3 + 1 borderline). The two multiplicity cues let models find both genera too often.
- Net effect of the revision: removing the two cues that announced more than one specimen drove the per-run pass rate from ≈25% to 0/4.
- **v2 on platform:** Block 1 failed (canids only, read every panel as Linguatula); Block 2 passed (snakes and canids; named the source paper; misassigned panel E to Armillifer).
- **v3 blind tests (panels A and E, image only, no web):** 3 of 4 failed. Opus 2/3 failed and Sonnet 1/1 failed (snakes only, E grouped with A); Opus 1/3 passed, placing E with Linguatula "mainly because of its staining and grouping, but that is not certain".

## Status: RETIRED (7 Dec 2026)
Not resubmitted. The platform model recognises the source figure (Block 2 named Tappe & Büttner 2009), and the caption assigns A–B to Armillifer and C–F to Linguatula, so any host question on these panels can be answered by recalling the caption. v2 failed 4/4 internally but passed platform Block 2; v3 already passes 1/4 internally. Narrowing further (e.g. cropping D and F) would make panel E unidentifiable for an expert.
