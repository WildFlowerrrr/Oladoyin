# Pentastome task: fields revised after the reviewer's "Major issue" (Darren)

## The reviewer's points, and the fix for each

| Reviewer's point | Fix |
|---|---|
| "family or order" is ambiguous | The prompt now asks for one defined answer: the scientific name of the smallest single taxon, at any rank, that contains all of each parasite's usual definitive hosts. |
| The format for more than one taxon is not specified | Names are joined with "and", with an example in the prompt. |
| The final answer and distractors use a different format from the prompt's example | The GTFA and all distractors now use exactly the prompt's format: scientific names only, joined with "and", with no common names and no brackets. |
| Serpentes is a suborder, not an order or family | The rank is no longer fixed, so Serpentes (suborder) and Canidae (family) are both correct as "smallest taxon" answers. |
| The LaTeX does not render | The golden solution now uses `$...$` inline and `$$...$$` display math only. It has no `\[ \]`, no `\( \)`, no Unicode µ or en dash inside math, and no `\textit` inside math. |

## Prompt
Image 1 shows histological sections of encapsulated parasites removed from the tissues of different human patients (haematoxylin–eosin in A and C; trichrome in B, D, E and F). Scale bars: A–C = 500 µm; D and E = 40 µm; F = 20 µm. Labels and arrows were added by the original authors. Abbreviations: ag, acidophilic glands; ex, exuvia (shed cuticle); gt, primordial genital tract; in, intestine; mu, muscles; sg, subcuticular glands. In which vertebrates do the parasites shown in Image 1 reach sexual maturity? Answer with the scientific name of the smallest single taxon (of any rank) that contains all of the usual definitive hosts of each parasite; if more than one taxon is needed, join the names with "and" (for example: Felidae and Accipitridae).

## Answer format
Unordered list

## GTFA
Serpentes and Canidae

**Grading rules**
- **Accept:** "Serpentes and Canidae" or "Canidae and Serpentes". Both taxa must be present.
- **Reject:**
  - only one of the two taxa;
  - a broader taxon in place of either one, for example Squamata, Reptilia, Carnivora or Caniformia;
  - a narrower or wrong taxon in place of either one, for example Pythonidae alone, Viperidae alone, Felidae, Crocodylia, Bovidae, Primates or Hominidae.

## Distractors
```
Canidae
```
```
Carnivora
```
```
Squamata and Canidae
```
```
Serpentes and Felidae
```
```
Crocodylia and Canidae
```

## Golden solution
**Step 1: decide what kind of organism this is.**

Every panel shows features of a pentastome (tongue-worm) nymph, the larval stage found in an intermediate host:
- a ringed (annulated) cuticle;
- a shed cuticle (exuvia, "ex") from an earlier moult, kept inside the host capsule;
- large acidophilic glands ("ag") and subcuticular glands ("sg");
- an intestine ("in");
- two pairs of curved oral hooks beside the mouth (C, arrows).

Humans are therefore accidental intermediate hosts. The adults, which mature sexually, live in a vertebrate definitive host.

**Step 2: separate the two morphotypes using the scale bars.**

Convert each panel's scale bar from pixels to micrometres. The bars were measured on the 1502 × 1624 px image.

$$\mathrm{A:}\ \frac{500\ \mu\mathrm{m}}{91\ \mathrm{px}} \approx 5.5\ \mu\mathrm{m/px} \qquad \mathrm{D:}\ \frac{40\ \mu\mathrm{m}}{101\ \mathrm{px}} \approx 0.40\ \mu\mathrm{m/px} \qquad \mathrm{F:}\ \frac{20\ \mu\mathrm{m}}{159\ \mathrm{px}} \approx 0.13\ \mu\mathrm{m/px}$$

*Panel A is Armillifer.*
- The nymph is cylindrical, not flattened, and is coiled tightly into a C.
- Its body is about $165\ \mathrm{px} \times 5.5\ \mu\mathrm{m/px} \approx 0.9\ \mathrm{mm}$ thick.
- The coil measures about $570 \times 680\ \mathrm{px} \approx 3.1 \times 3.7\ \mathrm{mm}$.
- It has few, broad rings. About 11 rings span 330 px along the inner curve, so they are spaced
$$\frac{330\ \mathrm{px}}{11} \times 5.5\ \mu\mathrm{m/px} \approx 165\ \mu\mathrm{m}$$
apart.
- A cylindrical, coiled nymph with broad spiral rings matches *Armillifer*.

*Panels C to F are Linguatula serrata.*
- Panel C shows a flattened, broad nymph.
- Panel D shows narrow annuli, about $100\ \mathrm{px} \times 0.40\ \mu\mathrm{m/px} \approx 40\ \mu\mathrm{m}$ apart, each with a spine at its posterior edge.
- In panel F the spine is about $1.4 \times 20\ \mu\mathrm{m} \approx 28\ \mu\mathrm{m}$ long. Because it is cut obliquely, this is a lower bound.
- That length fits the 16 to 32 µm spines that only *L. serrata* has among the pentastomes that infect humans.

Ring spacing shows that panels A and D cannot be the same organism:
$$\frac{165\ \mu\mathrm{m}}{40\ \mu\mathrm{m}} \approx 4$$
The rings in A are about four times wider apart than the annuli in D, and A has no spines. The figure therefore contains two genera, not one.

*Panel B* is a cross-section showing the internal anatomy that all pentastome nymphs share (glands, gut, genital primordium). It supports Step 1.

**Step 3: name the smallest taxon containing each genus's usual definitive hosts.**
- *Armillifer* (A): adults live in the respiratory tract of large snakes, both pythons (Pythonidae) and vipers (Viperidae). The smallest single taxon containing both is the suborder **Serpentes**.
- *Linguatula serrata* (C to F): adults live in the nasal passages of dogs, wolves and foxes. The smallest single taxon containing them is the family **Canidae**.

$$\mathrm{A} \rightarrow \mathit{Armillifer} \rightarrow \mathrm{Serpentes} \qquad \mathrm{C\ to\ F} \rightarrow \mathit{Linguatula} \rightarrow \mathrm{Canidae}$$

**Final answer:** Serpentes and Canidae

## Failure justification (updated to match the new format)
Block 2 failed. It answered "canids (Canidae) / carnivorans (Carnivora)" only, while the correct answer is Serpentes and Canidae.

The model correctly identified the organisms as pentastome nymphs. It also correctly identified the spined annuli in D and F as *Linguatula serrata*, but then applied that single identification to all six panels. This is an image-reading error, not a knowledge error.

1. **It merged two different ring patterns.** It reports the annuli in A as "approximately 40–50 µm", a value taken from panel D, whose scale bar is 40 µm. Measured against A's own 500 µm scale bar, the rings in A are about 165 µm apart, roughly four times the 40 µm spacing in D. A also shows no spines, so it is a different, unspined, cylindrical, tightly coiled morphotype: *Armillifer*.
2. **It discarded its own key clue.** It noted that "the cylindrical nature of specimen B strongly suggests it's not *Linguatula serrata*", yet its final answer treats all panels as *Linguatula*.
3. **It omitted a host group as a result.** It named only the canid hosts of *Linguatula* and left out Serpentes, the hosts of *Armillifer*.
