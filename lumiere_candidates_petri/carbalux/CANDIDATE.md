# Candidate: carbapenem heteroresistance at 20 h vs 40 h (Petri dish / culture plate)

## Source
- The Rapid CarbaLux Combination Test to Uncover Bacterial Resistance and
  Heteroresistance Prior to Antibiotic Treatment.
- Diagnostics 2025, 15(20), 2624. DOI 10.3390/diagnostics15202624. PMC12564019.
- Licence: CC BY 4.0, MDPI. No BioRender, no "adapted from" or "reproduced from".
- Not one of the papers used by the six existing tasks in this repository.
- Image: **Figure 4**, whole, both photographs. `Image1.png` is the publisher PNG
  (3526 x 1760) resampled to 2000 x 998 (Lanczos, no sharpening, nothing cropped),
  2.3 MB. Full-resolution original kept alongside.

## What the figure shows
One Mueller-Hinton agar plate inoculated with a single OXA-48-producing
*Klebsiella pneumoniae* (strain No. 3), photographed after 20 h (left) and after
40 h (right). Both photographs are of the same plate.

Disk layout, from the caption: meropenem 10 µg (top), then clockwise avibactam
5 µg (right), avibactam 5 µg + meropenem 10 µg combination (bottom), ertapenem
10 µg (left).

## Verified reads (by zooming the full-resolution file)
| Zone | 20 h | 40 h |
|---|---|---|
| Ertapenem (left) | essentially clear; the bright points are specular glints at the zone edge, not colonies | filled with distinct colonies, each casting a shadow |
| Meropenem (top) | clear | colonies present |
| AVI + MEM (bottom) | clear | **still completely clear** |
| Avibactam alone (right) | no real zone, only a narrow dark halo at the disk edge | same |

The caption confirms the meropenem and combination behaviour. It says nothing
about the ertapenem zone.

## Why this is a promising adversarial candidate
Three traps in one unannotated photograph:
1. The bottom disk is **printed "MEM 10" but is the combination disk**. Reading the
   printed label alone inverts the biology. The prompt must state the layout, which
   the saved notes say is expected ("give the full assay layout in the prompt").
2. **Avibactam alone produces no inhibition zone**, having no antibacterial activity
   of its own. A naive read scores this as a failed or very small zone rather than an
   expected null.
3. **Colonies versus specular glints.** At 20 h the carbapenem zones carry highlights
   that resemble colonies at low magnification; at 40 h the colonies are
   unmistakable. This is the same perceptual judgement the accepted ertapenem task
   used, and a failure on it cannot be dismissed as an OCR error under section 6.3.

## Reverse-search position
The caption describes only the meropenem and AVI/MEM zones, so a question anchored on
the **ertapenem** zone is not answerable from the text. As with the accepted
Petri-dish tasks in this repository, the final number should come from an invented
cohort so that it cannot exist in any publication.

## Status
Image sourced, licence checked, reads verified. Question not yet designed, no blind
tests run. Gate on the tool-assisted run as well as the two single-pass runs.

## Task formed and blind-tested — SOLVED by both models

Prompt tested (cohort wrapper, two load-bearing traps):

> Image 1 shows a single Mueller-Hinton agar plate inoculated with one
> carbapenemase-producing *Klebsiella pneumoniae* isolate and photographed twice:
> after 20 h of incubation (left) and after 40 h (right). Four disks were applied:
> meropenem 10 µg at the top, avibactam 5 µg at the right, a combination disk
> carrying avibactam 5 µg plus meropenem 10 µg at the bottom, and ertapenem 10 µg at
> the left.
>
> A reference laboratory applies this same four-disk panel to 240 consecutive
> carbapenemase-producing isolates, every one of which reproduces exactly the
> appearances shown. It reads 90 of the plates after 20 h and the other 150 after
> 40 h. On each plate it examines only those disks that produced an inhibition zone,
> and records a zone as positive when isolated colonies lie wholly within the clear
> zone; growth at the zone margin is not counted.
>
> Across all 240 plates, how many zones in total are recorded as positive?

GTFA 300 (90 x 0 at 20 h; 150 x 2 at 40 h).

| Run | Answer | Outcome |
|---|---|---|
| Opus single pass | 300 | **Pass** |
| Sonnet single pass | 300 | **Pass** |

Both worked through every intended trap: they excluded the avibactam disk as
producing no zone, excluded margin growth at 20 h, and recognised that the
combination zone stays clear at 40 h because avibactam restores meropenem activity.

## The lesson this demonstrates
**The convention that makes an answer defensible is the same thing that makes it
easy.** The margin-growth rule was added to protect the GTFA from a reviewer dispute
about specular glints, and it handed the models the reasoning. Every variant in this
search has run into some form of that trade-off.

## What the accepted tasks in this repository have in common
They carry **many items**, so that independent reads compound: 32 red-cell tiles,
9 lateral-flow strips, 12 gel lanes, 6 D-zone panels, 5 chromogenic plates. Four
disks on one plate does not give errors enough surface. A single binary judgement,
however subtle, is now within reach of these models.

**Next target: a microbiology figure with at least ten discrete items** - a strip
array, a tile montage, a multi-plate panel, or a replica-plate grid - where the
question needs a per-item call and the total cannot be reached by one judgement.
Screened and rejected so far: a Congo red figure (only 4 plates plus 8 wells) and a
96-well microdilution photograph (taken at an angle, turbidity unreadable, and the
figure also contains a line graph).
