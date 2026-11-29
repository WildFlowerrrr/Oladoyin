# Candidate: APE1 + 5-nitroindole-2-carboxylic acid (not yet built into a task)

## Source
- Characterizing inhibitors of human AP endonuclease 1 (APE1).
- PLOS ONE 2023, 18(1), e0280526. DOI 10.1371/journal.pone.0280526. PMC9847973.
- Licence: CC BY 4.0 (PLOS).
- Image: **Figure 3**. `source_fig3_publisher_fullres.png` is the publisher file
  (3954 x 3544). `Image1.png` is that file resampled to 2000 x 1792 (Lanczos, no
  sharpening, nothing cropped), 2.0 MB, per the section 5.1 target.
- Readability at 2000 px checked: residue labels, dashed bonds and every printed
  distance remain legible.

## Provenance
- Experimental X-ray structures, deposited as **7tc2** (ligand-bound, HET code GID)
  and 7tc3.
- **Zero** mentions of docking, molecular dynamics, simulation, AlphaFold or
  homology modelling anywhere in the paper.

## Panel (a) ligand-protein bonds, verified against 7tc2 chain A
| Drawn | Partner | Distance | Type |
|---|---|---|---|
| 2.9 | GLN137 N | 2.89 | backbone only |
| 2.7 | SER135 OG | 2.70 | side chain |
| 3.1 | ARG136 NH2 | 3.03 | side chain |
| 3.1 | ARG136 NE | 3.15 | side chain |
| 3.0 | SER164 N | 2.97 | backbone |
| 2.8 | SER164 OG | 2.88 | side chain |
| 2.7 | SER164 OG | 2.70 | side chain |
| 2.9 | water (HOH534) | 2.93 | not a residue |

Ligand atom names: nitro O11/O12, carboxylate O14/O15, indole N01.

## Why this figure
Three traps stacked in one place:
1. Gln137 contributes only its backbone amide N, yet its label sits beside the bond.
2. Ser164 is labelled twice, once at its backbone N (3.0) and once at its
   side-chain OG (2.8 and 2.7) - one residue, two labels, two atom types.
3. The indole NH's only hydrogen bond goes to a water, not to a residue.

## Proposed question (not yet tested)
Give, in ascending order, the residue numbers of the residues that contribute a
**side-chain** atom to a labelled hydrogen bond with the ligand in panel (a).

GTFA: `135, 136, 164`  (answer format: ordered list)

Deliberately not another proportion question. Wide answer space, no whole-figure
dash count needed, and the difficulty is in which atom each dash lands on plus
knowing which atoms belong to a side chain - not in reading the printed numbers,
so a failure is valid under section 6.3 rather than an OCR error.

## Before submitting
Gate on the **tool-assisted** pre-test run failing, not just single-pass runs.
Single-pass failure mispredicted the platform block twice on the retired DXPS task.

## Search method that found this
Europe PMC full-text API over ~630 CC BY open-access papers; screen figure
captions for dashed hydrogen bonds; drop any paper mentioning docking, MD,
AlphaFold, homology modelling or LigPlot; download figures from publishers that
permit it and look at them. PMC blocks direct image fetches; MDPI
(mdpi-res.com), PLOS (journals.plos.org .../figure/image?id=...&size=large) and
Springer Nature (media.springernature.com/full/springer-static/image/art%3A<doi>/
MediaObjects/<a>_<year>_<n>_Fig<k>_HTML.png) all work.
