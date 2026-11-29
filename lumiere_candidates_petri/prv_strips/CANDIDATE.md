# Candidate: PRV detection, 30 samples x 3 readouts — SOLVED by both models

## Source
- Development and application of a RAA-CRISPR/Cas12a-based detection system for the
  pseudorabies virus gE gene. Frontiers in Microbiology 2025.
  DOI 10.3389/fmicb.2025.1641525. PMC12479477. CC BY.
- Image: **Figure 7**, 1831 x 1394 (already under the 2000 px target, no resize).
- Panel A: agarose gel, two rows, lanes M / PRV / NC / samples 1-30.
  Panel B: reaction tubes under blue light. Panel C: 30 lateral flow strips.

## Ground truth, triple-corroborated
Positives = **2, 3, 8, 11, 12, 16, 21, 22, 25, 26, 28** (11 samples).
- My read of the gel (panel A), row by row.
- My read of the strips (panel C), confirmed independently.
- The caption states "11/30 positive", matching the count.

## Blind test: FAILED THE BAR
Question: considering only the strips in panel (C), list in ascending order the
positive samples.

| Run | Answer | Outcome |
|---|---|---|
| Opus single pass | 2, 3, 8, 11, 12, 16, 21, 22, 25, 26, 28 | **Pass** |
| Sonnet single pass | 2, 3, 8, 11, 12, 16, 21, 22, 25, 26, 28 | **Pass** |

Both named strips 3 and 8 as fainter but present, and both cross-checked against
panels A and B.

## What this rules out
**Presence/absence reads are solved no matter how many items there are.** Thirty
strips with faint lines was not enough, because each item is an easy binary and the
items are cleanly separated. Item count alone is not the answer; I had that wrong.

## Refined criterion for the next search
What broke the models in the project's own golden examples was per-item
**morphological or colour classification** needing domain knowledge, not detection:
- Hematology (32 tiles): reticulocytes are convoluted/multilobular but lack a spiky
  surface and internal granules - the model called them granular and answered 38
  instead of 25.
- Cytogenetics: chromosomes linked at centromeres counted as one instead of two.

That also matches the accepted tasks in this repository: the Brilliance and CHROMagar
tasks were colour-class calls on chromogenic agar, not presence/absence.

**Next target: many items, each needing a classification into one of several
categories** - chromogenic agar with several colour classes, a colony-morphology
montage, Gram stains or cytology fields.

## Reverse-search note
The caption publishes "11/30 positive" and "100% concordance with PCR", so any
question about how many are positive, or about discordance between the panels, is
answerable from the text. Only the identities are unpublished. Also note the caption
names samples 2, 3, 4, 7, 24, 26 as the bright tubes in panel B, which does not match
the PCR positives - an internal inconsistency in the paper. Do not build on panel B.
