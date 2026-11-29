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
