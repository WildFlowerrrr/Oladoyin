# Project Lumière task: Wild felid helminth eggs (Spirometra / Toxocara / Oncicola)

## Platform fields

**Assay type:** Microscopy (parasite egg identification, faecal examination)
**Subdomain:** Microbiology
**Image origin:** Published figure, light micrographs (brightfield)

**Title of source:** Intestinal Parasites of Neotropical Wild Jaguars, Pumas, Ocelots, and Jaguarundis in Colombia: Old Friends Brought Back from Oblivion and New Insights
**Journal / year:** Pathogens 2021, 10(7), 822
**DOI:** 10.3390/pathogens10070822
**PMCID:** PMC8308835
**Licence:** CC BY 4.0
**Image source URL:** https://mdpi-res.com/pathogens/pathogens-10-00822/article_deploy/html/images/pathogens-10-00822-g001.png
**Licence / modification note:** Figure 1, modified: cropped to panels b–e (panel a, a low-magnification overview, omitted). No other changes.
**Upload file:** `Image1_bcde_crop.png` (1457 × 1380 px, 1.4 MB)

---

## Prompt

Image 1 shows photomicrographs, labelled b to e, from faecal samples of free-ranging wild felids; each panel carries its own scale bar.

In a survey, 17 felids shed only the egg type shown in panel b and 23 felids shed only the egg type shown in panel d.

For each of these infections, count the number of intermediate hosts that the life cycle of the egg-producing parasite obligatorily requires before a felid can become infected. Paratenic hosts are not counted, and a direct life cycle counts 0.

What is the total number of obligatory intermediate-host stages summed across these 40 infections? Report the answer as an integer (for example, 12).

---

## Ground truth final answer (GTFA)

**57**

## Answer format

Integer

---

## Image description


The image is a four-panel composite of brightfield photomicrographs, labelled (b), (c), (d) and (e) in black bold type in the upper-left corner of each panel. Panels b and c form the top row and panels d and e the bottom row, separated by thin white borders. Each panel carries a black horizontal scale bar in its lower-right area with its value printed beneath it: "20 µm" in panels b, c and d, and "10 µm" in panel e. The bars differ in on-screen length (about 172, 160, 199 and 248 px respectively), so the panels are not at a common magnification.

Panel b shows a single elongate, asymmetrically ellipsoid object, about 61 × 33 µm by its scale bar, with one end more pointed than the other. Its wall is thin, smooth and outlined by a sharp dark line with a faint blue-green refractive fringe, and the interior is filled with brownish granular material and rounded globules arranged towards the periphery. The background is pale grey with out-of-focus debris.

Panel c shows a broadly oval to subspherical object, about 64 × 56 µm, with a thick yellow-brown wall whose outer surface is uneven and granular. Clumps of pale debris cling to the outer surface, particularly on the left and lower right. The interior is a uniform tan mass with faint radiating streaks. A small refractile angular particle lies at the upper right.

Panel d shows a broadly oval object, about 63 × 47 µm, in which several concentric envelopes are visible: an irregular, slightly rough outer layer with adherent material at its upper and lower margins, a wide, smooth, translucent middle layer, and a thinner inner membrane enclosing a pale, coarsely folded internal mass. The background grades from pale grey on the left to orange-brown on the right.

Panel e shows a small spherical object, about 12 µm in diameter, with a thin double-contoured wall showing purple-blue fringes and finely granular contents.

---

## Golden solution

Step 1. Calibrate each panel against its own scale bar. Panels b and d each carry a 20 µm bar, but the bars differ in on-screen length, so each egg is measured against its own panel:
$$\text{b} \approx 61 \times 33\ \mu\text{m}, \quad \text{d} \approx 63 \times 47\ \mu\text{m}$$

Step 2. Panel b is a Spirometra sp. egg (Diphyllobothriidae). It is elongate and asymmetrically ellipsoid with tapered poles, thin-shelled and smooth, and filled with undifferentiated vitelline cells. Its size of about $61 \times 33\ \mu\text{m}$ falls within the Spirometra range of $52$–$76 \times 30$–$44\ \mu\text{m}$. The life cycle obligatorily passes through a copepod (procercoid) and then a vertebrate second intermediate host (plerocercoid, or sparganum) before a felid can be infected; further vertebrates carrying spargana are paratenic. Obligatory intermediate hosts: $2$.

Step 3. Panel d is an Oncicola sp. egg (Acanthocephala, Oligacanthorhynchidae). It is broadly oval with three distinct envelopes: an irregular outer layer, a thick translucent middle layer, and an inner membrane enclosing the embryo (acanthor). This multi-envelope structure identifies an acanthocephalan egg, not an ascarid egg. It also differs from the Toxocara cati egg in panel c, which has a single thick, pitted shell around an undivided cell. At about $63 \times 47\ \mu\text{m}$ it is far smaller and narrower than a Toxascaris leonina egg (about $80$–$90 \times 70$–$76\ \mu\text{m}$, a single thick smooth shell around an undivided zygote). It agrees with the Oncicola range of about $67$–$72 \times 43$–$50\ \mu\text{m}$ and with the authors' own measurement of $64.30 \times 46.68\ \mu\text{m}$. Every acanthocephalan life cycle obligatorily requires an arthropod intermediate host, in which the acanthor develops to the cystacanth. Vertebrates such as armadillos, lizards and birds act only as paratenic hosts. Obligatory intermediate hosts: $1$.

Step 4. Sum the obligatory intermediate-host stages across all infections:
$$17 \times 2 + 23 \times 1 = 34 + 23 = 57$$

Final answer: $57$

---

## References


1. Uribe M, Payán E, Brabec J, Vélez J, Taubert A, Chaparro-Gutiérrez JJ, Hermosilla C. Intestinal Parasites of Neotropical Wild Jaguars, Pumas, Ocelots, and Jaguarundis in Colombia: Old Friends Brought Back from Oblivion and New Insights. *Pathogens* 2021; 10(7): 822. DOI 10.3390/pathogens10070822.
   *Sections used:* Figure 1 and its legend (egg identities and measured dimensions); Section 2.1, Copromicroscopical Evaluation; Section 3, Discussion (Oncicola in South American felids).
2. MSD Veterinary Manual (Professional). Acanthocephalans in Small Animals. https://www.msdvetmanual.com/digestive-system/gastrointestinal-parasites-of-small-animals/acanthocephalans-in-small-animals
   *Sections used:* *Oncicola* spp. — egg dimensions (43–50 × 67–72 µm, thick-shelled, embryonated) and life cycle (arthropod intermediate host; lizards, birds and armadillos as paratenic hosts).
3. CDC DPDx. Acanthocephaliasis. https://www.cdc.gov/dpdx/acanthocephaliasis/
   *Sections used:* Life cycle (arthropod intermediate host obligatory for development to cystacanth); morphology (eggs contain a fully developed acanthor).
4. Western College of Veterinary Medicine, Learn About Parasites: *Toxascaris leonina* and *Toxocara cati*. https://wcvm.usask.ca/learnaboutparasites/parasites/toxascaris-leonina.php ; https://wcvm.usask.ca/learnaboutparasites/parasites/toxocara-cati.php
   *Sections used:* Egg morphology and size (smooth vs pitted shell); direct life cycle with paratenic hosts.

---

## Distractors

1. **34**: panel d misread as an ascarid (Toxascaris or Toxocara) or hookworm, counted 0
2. **80**: panel d misread as a second Spirometra-type cestode, counted 2
3. **23**: panel b counted 0 (misread as a direct-cycle egg), panel d correct
4. **40**: panel b counted as 1 intermediate host, panel d correct
5. **17**: panel b counted as 1 and panel d counted 0

---

## Blind-test record, prompt v2 (image + prompt only, no web)

Hardened runs: each was told to zoom and measure, list at least three candidates per egg, argue against its first choice and check robustness before committing.

| Run | Model | Panel d read as | Answer |
|---|---|---|---|
| A | Opus | Toxascaris leonina (0) | 34 |
| B | Opus | Toxascaris leonina (0) | 34 |
| C | Sonnet | Toxascaris leonina (0) | 34 |

No run listed an acanthocephalan among its candidates for panel d. Both Opus runs measured d correctly (about 62-64 × 45-48 µm) and noted that this is smaller than Toxascaris, then overrode the size by contrasting d with the pitted Toxocara egg in panel c.

## Prompt v1 history
v1 asked about panels b, c and d (GTFA 55). Opus and Sonnet failed it (26), but platform Block 1 answered 55 using prompt-structure inference (one panel each for 0, 1 and 2 hosts) and an Oncicola/Physaloptera class shortcut. v2 asks only about b and d, which removes the coverage cue and turns the direct-cycle rule into a decoy.

## Known risks
- Panel d's length (~63-64 µm) is about 5% under the MSD lower bound for Oncicola (67 µm). Its width is in range and the authors measured 64.30 µm.
- MSD calls the Oncicola life cycle "not completely known". The obligatory arthropod host is a phylum-level property of Acanthocephala, which the golden solution states.
- A model that settles on "Oncicola or Physaloptera" for d still reaches 57, because both need 1 host.

---

## Platform result, prompt v2: BOTH BLOCKS FAIL

| Block | Panel d read as | Answer |
|---|---|---|
| 1 | Toxascaris leonina (0) | 34 |
| 2 | Toxascaris leonina (0) | 34 |

Both failures come from misreading panel d, not from arithmetic or text recognition.
- Block 1 measured d at ~62 x 48 um and noted that this fits Oncicola better than
  Toxascaris. It then read the three envelopes as an ascarid inner vitelline layer,
  and took "a direct life cycle counts 0" as a cue that d is the direct one.
- Block 2 also measured d at ~63 x 49 um and briefly concluded Oncicola. It then
  moved the acanthocephalan label to panel c ("V-shaped hooks"), noted c is not
  asked about, and settled d as Toxascaris.
The v2 changes worked as intended: the direct-cycle decoy, no 0/1/2 coverage
check, and panel c kept as a visible look-alike.
