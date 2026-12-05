# Lumière task: stool microscopy, helminth look-alikes from Gabon

## Subdomain
Parasitology / clinical microbiology (diagnostic stool microscopy). This is not tissue histopathology. Pick the closest subdomain the platform offers.

## Image
`Image1_Fig1_EID2025.jpg` (1500 × 1233 px, 0.56 MB). This is Figure 1 of Zhao H, et al., *Emerg Infect Dis* 2025;31(10):2029–2033 (doi:10.3201/eid3110.250816, PMC12483102). It is the publisher's image embedded in the PMC open-access PDF, whole and unedited. That copy has a higher resolution than the 600 px web JPEG.

## Prompt
Image 1 shows formalin–ethyl acetate stool sediments from four different patients living in rural Gabon (panels A–D; scale bars: A–C = 25 µm, D = 50 µm). Which helminth species are present across these four samples? Name each as precisely as the morphology shown supports, and use "hookworm" if a hookworm cannot be taken to species level. Give your answer as an unordered list of names separated by semicolons, for example: Ascaris lumbricoides; Trichuris trichiura.

## Answer format
Unordered list

## GTFA
Hookworm; *Strongyloides fuelleborni*; *Strongyloides stercoralis*

**Grading rules**
- Accept an answer that contains all three of the following, in any order:
  - **hookworm:** "hookworm", "Necator sp.", "Necator/Ancylostoma" or "Ancylostomatidae";
  - ***Strongyloides fuelleborni*:** "Strongyloides fuelleborni" or "S. fuelleborni fuelleborni";
  - ***Strongyloides stercoralis*:** "Strongyloides stercoralis", or "Strongyloides sp. rhabditiform larva" listed as a separate entry from *S. fuelleborni*.
- Reject an answer that:
  - adds any other helminth, for example *Trichostrongylus*, *Ternidens deminutus*, *Oesophagostomum*, *Ascaris* or *Trichuris*;
  - omits *S. fuelleborni*, for example by calling the larvated egg a hookworm egg;
  - omits the *Strongyloides* larva.

## Image description
The figure is a 2 × 2 grid of four bright-field micrographs on pale grey-green backgrounds. Each panel is marked with a large black capital letter in its upper-left corner: A at top left, B at top right, C at bottom left and D at bottom right. Each panel has a black horizontal scale bar in its lower-left corner. The bars in A and B are the same length. The bar in C is slightly shorter, and the bar in D is slightly longer. There are no other labels, arrows or text.

**Panel A:** a single oval object with a thin, smooth, transparent wall and broadly rounded ends, lying slightly tilted from horizontal near the centre. It is filled with a dark yellow-brown granular mass made of many small rounded units. A clear space separates the mass from the wall, widest at the left end. Small green and yellow debris particles lie around it.

**Panel B:** a single oval object with a thin, smooth, transparent wall, tilted diagonally from upper left to lower right. Its ends are rounded and it looks slightly larger than the object in A. A dark olive-green granular mass of many small rounded units fills the lower-right two-thirds. A wide clear space separates the mass from the wall at the upper-left end. A small bright yellow-green round droplet sits at the lower edge of the mass. Clumps of green debris lie at the top of the panel.

**Panel C:** a single oval object with a thin, smooth, transparent wall, a little smaller than those in A and B. It contains a pale grey-green elongated body folded back on itself into parallel bands that run along the oval's long axis. Thin dark lines outline the folds. Numerous round, pale yellow-green droplets of different sizes surround it, with a dark granular clump at the lower left and a large out-of-focus dark area at the lower right.

**Panel D:** at lower magnification, a single long, slender, unsegmented worm-like body lies diagonally from lower left to upper right. It is yellow-green, with a rounded end at the lower left and a tapering, pointed end at the upper right. Faint internal granular structure runs along its length. Many small round yellow-green droplets and scattered dark particles fill the background, along with two larger round droplets above the middle of the body.

## Golden solution
**Step 1: calibrate each panel.**

Calibrate each panel from its scale bar, measured in pixels on the 1500 × 1233 px image:
\[ \text{A, B: } \frac{25\,\mu\text{m}}{171\,\text{px}} = 0.146\,\mu\text{m/px};\qquad \text{C: } \frac{25\,\mu\text{m}}{155\,\text{px}} = 0.161\,\mu\text{m/px};\qquad \text{D: } \frac{50\,\mu\text{m}}{198\,\text{px}} = 0.253\,\mu\text{m/px} \]

**Step 2: identify panel A as hookworm.**

The panel A object is a thin-shelled, smooth, oval egg with blunt ends. It contains an early-cleavage embryo of many blastomeres with a clear space under the shell. Its size is:
\[ L \approx 417\,\text{px} \times 0.146 \approx 61\,\mu\text{m},\qquad W \approx 256\,\text{px} \times 0.146 \approx 37\,\mu\text{m} \]
This is a typical hookworm egg (60–75 × 35–40 µm). Eggs cannot separate *Necator* from *Ancylostoma*, so the answer is **hookworm**.

**Step 3: identify panel B as hookworm, not a look-alike.**

The egg in panel B looks larger at first glance only because it lies diagonally. Measured along its long axis:
\[ L \approx 458\,\text{px} \times 0.146 \approx 67\,\mu\text{m},\qquad W \approx 236\,\text{px} \times 0.146 \approx 34\,\mu\text{m},\qquad \frac{L}{W} \approx 1.9 \]
- It is only about 10% longer than egg A: \( 67/61 \approx 1.1 \).
- It lies well inside the hookworm range.
- Both ends are broadly rounded, and the embryo is at the morula stage.

Look-alike strongylid eggs can be excluded:

| Look-alike | Typical egg | Why B does not fit |
|---|---|---|
| *Trichostrongylus* | 73–95 × 40–50 µm, with one or both ends tapered or pointed | B is shorter and narrower, with rounded ends |
| *Ternidens deminutus* | about 70–94 µm, usually at a more advanced cleavage stage | B is shorter |
| *Oesophagostomum* | at the long end of the same strongylid range | B does not differ from hookworm |

Panel B is therefore a second **hookworm** egg; sequencing showed *N. gorillae*, which cannot be told apart by egg morphology. It adds no new species to the list.

**Step 4: identify panel C as *Strongyloides fuelleborni*.**

The egg in panel C is thin-shelled and smaller than A and B:
\[ L \approx 303\,\text{px} \times 0.161 \approx 49\,\mu\text{m},\qquad W \approx 205\,\text{px} \times 0.161 \approx 33\,\mu\text{m} \]
It already holds a fully formed larva, folded lengthwise.

A hookworm egg in a formalin-preserved specimen is passed at the cleavage stage, as in A and B, and is 56–75 µm long. An egg that is about 50 µm long, thin-shelled and already larvated is the egg of ***Strongyloides fuelleborni***, the only human *Strongyloides* that passes eggs in the stool. That species is found in sub-Saharan Africa, including Gabon, where it is acquired from non-human primates.

**Step 5: identify panel D as *Strongyloides stercoralis*.**

Panel D shows a free larva:
\[ L \approx 732\,\text{px} \times 0.253 \approx 185\text{–}200\,\mu\text{m} \]
It has a rounded front end and a tapering tail, and it lies in a sediment with no eggs.

*S. stercoralis* eggs hatch in the intestinal mucosa, so its first-stage (rhabditiform) larvae, not its eggs, appear in freshly passed, fixed stool. A first-stage larva of this size in a fixed specimen is ***Strongyloides stercoralis***.

**Answer:**
\[ \{\text{hookworm},\; \textit{Strongyloides fuelleborni},\; \textit{Strongyloides stercoralis}\} \]

The trap is panel B. Its diagonal position makes the egg look large and elongated, which tempts the reader to add *Trichostrongylus* or *Ternidens*. Measured against its own scale bar, it is a normal-sized hookworm egg.

## References
1. Zhao H, Mutombo PN, Mintsa-Nguema R, Nkoghe D, Atsame J, Watts M, Gordon C, Bradbury RS, et al. Zoonotic soil-transmitted helminth infections among humans, Gabon. *Emerg Infect Dis.* 2025;31(10):2029–2033. https://doi.org/10.3201/eid3110.250816 (open access: https://pmc.ncbi.nlm.nih.gov/articles/PMC12483102/)
   - Figure 1 and legend: the source image.
     - A and B are hookworm eggs; molecular testing gave *N. americanus* for A and *N. gorillae* for B.
     - C is *Strongyloides* eggs, *S. fuelleborni fuelleborni*.
     - D is *Strongyloides* larvae, *S. stercoralis*.
     - Scale bars: A–C 25 µm, D 50 µm.
   - The Study section: by formalin–ethyl acetate sedimentation microscopy the authors "identified hookworm eggs in 15 samples, *S. f. fuelleborni* roundworm eggs in 6 samples, and *Strongyloides* spp. roundworm larvae in 1 sample". Supports Steps 2–5.
2. CDC DPDx. Hookworm (intestinal). https://www.cdc.gov/dpdx/hookworm/index.html
   - Hookworm eggs are 60–75 × 35–40 µm, thin-shelled and passed at an early cleavage stage. Supports Steps 2–3.
3. CDC DPDx. Trichostrongylosis. https://www.cdc.gov/dpdx/trichostrongylosis/index.html
   - *Trichostrongylus* eggs are 73–95 × 40–50 µm, with one or both ends more pointed than hookworm eggs. Supports Step 3.
4. CDC DPDx. Strongyloidiasis. https://www.cdc.gov/dpdx/strongyloidiasis/index.html
   - *S. stercoralis* rhabditiform larvae are passed in stool, while its eggs normally hatch in the mucosa.
   - *S. fuelleborni* (Africa, Papua New Guinea) passes embryonated eggs in stool.

   Supports Steps 4–5.
5. Bradbury RS. *Ternidens deminutus* revisited: a review of human infections with the false hookworm. *Trop Med Infect Dis.* 2019;4(1):12. https://doi.org/10.3390/tropicalmed4010012
   - *Ternidens* eggs resemble hookworm eggs but are larger. Supports Step 3.

## License (as stated by the publisher)
PMC lists the article as **CC BY 4.0** (licence link https://creativecommons.org/licenses/by/4.0/ in the article record). *Emerging Infectious Diseases* also states: "Emerging Infectious Diseases is a publication of the U.S. Government. This publication is in the public domain and is therefore without copyright."

## Distractors
- Hookworm; Trichostrongylus sp.; Strongyloides fuelleborni; Strongyloides stercoralis
- Hookworm; Ternidens deminutus; Strongyloides stercoralis
- Hookworm; Strongyloides stercoralis
- Hookworm; Strongyloides fuelleborni
- Ascaris lumbricoides; hookworm; Strongyloides stercoralis

## Model failure selection
Pick whichever platform response added *Trichostrongylus* or *Ternidens*, or omitted *S. fuelleborni*. Adjust the justification below to quote it.

## Error type
Data extraction error (misreading the image)

## Failure justification (template: edit to quote the real response)
The response answered "hookworm; *Trichostrongylus* sp.; *Strongyloides fuelleborni*; *Strongyloides stercoralis*". The correct answer is hookworm; *S. fuelleborni*; *S. stercoralis*.

The extra *Trichostrongylus* comes from misreading the size and shape of the egg in panel B:
- The response estimated the egg at "about 73–80 µm long", "clearly larger" than A and "tapering at one end", and on that basis moved it out of the hookworm range.
- Measured against panel B's own 25 µm scale bar (171 px), the egg is about 458 px ≈ 67 µm long and 236 px ≈ 34 µm wide. That is only about 10% longer than the hookworm egg in A (≈ 61 µm), whose scale bar is the same length.
- Both ends are broadly rounded, not tapered.
- *Trichostrongylus* eggs are 73–95 × 40–50 µm, with pointed ends. The panel B egg is shorter and narrower than that, and it sits inside the hookworm range (60–75 × 35–40 µm).

The model knew the correct size ranges and correctly identified C (*S. fuelleborni*) and D (*S. stercoralis*). Its error came entirely from misjudging the dimensions and outline of the diagonally placed egg in B, which is a data-extraction failure, not a knowledge gap.

If the failed response instead called panel C "an embryonated hookworm egg", as Sonnet did, the error is also image-based:
- C's egg is ≈ 49 µm long, below the hookworm range.
- It contains a fully formed larva, which hookworm eggs in fixed stool do not.

## Test record (blind, image only, final prompt)
4 runs, 0 correct.

| Run | Final answer | Error |
|---|---|---|
| Opus 1 | hookworm; *Trichostrongylus* spp.; *S. fuelleborni*; *S. stercoralis* | Estimated B at "75–80 µm" |
| Opus 2 | hookworm; *Trichostrongylus* sp.; *S. fuelleborni*; *S. stercoralis* | Added *Trichostrongylus* for B |
| Opus 3 | hookworm; *Trichostrongylus* sp.; *S. fuelleborni*; *S. stercoralis* | Estimated B at "73 × 33 µm" |
| Sonnet | hookworm; *Ternidens deminutus*; *S. stercoralis* | Called B *Ternidens* and C a hookworm egg; missed *S. fuelleborni* |
