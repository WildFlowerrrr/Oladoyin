# Candidate: Dtol transaminase + PLP — closest yet, one blocker left

## Source
- From Structure to Function: Analysis of the First Monomeric Pyridoxal-5'-Phosphate-
  Dependent Transaminase from the Bacterium *Desulfobacula toluolica*.
- Biomolecules 2024, 14(12), 1591. DOI 10.3390/biom14121591. PMC11673721. CC BY 4.0.
- Image: **Figure 6**, whole. `Image1.png` = publisher PNG (3334 x 2240) resampled to
  2000 x 1343, 2.1 MB.
- X-ray structures **9J0U** (low res) and **9J0V** (high res). The paper uses AlphaFold3
  only in Supplementary Figure S6; Figure 6 itself is experimental, so this is a
  pre-answerable flag, not a disqualifier.

## Panel (A): 16 labelled hydrogen bonds, enumerated and coordinate-checked
Verified against 9J0V chain A. Waters: W1 = HOH457, W2 = HOH413, W3 = HOH442.

| # | Å | Partners | Main/side |
|---|---|---|---|
| 1 | 2.9 | W1 ··· Val36 carbonyl O (2.84) | **main** |
| 2 | 3.2 | W1 ··· Thr234 OG1 (3.33) | side |
| 3 | 2.8 | Arg53 NH2 ··· phosphate OP3 (2.76) | side |
| 4 | 2.8 | W1 ··· phosphate OP1 (2.86) | - |
| 5 | 2.8 | W2 ··· Tyr34 OH (2.81) | side |
| 6 | 2.9 | Arg53 NH1 ··· phosphate OP3 (2.96) | side |
| 7 | 2.5 | phosphate OP1 ··· Thr234 OG1 (2.51) | side |
| 8 | 2.6 | W2 ··· PLP O3 (2.61) | - |
| 9 | 2.8 | phosphate OP1 ··· Thr234 N (2.86) | **main** |
| 10 | 2.9 | phosphate OP2 ··· Thr198 N (2.94) | **main** |
| 11 | 2.7 | **ambiguous - see blocker** | ? |
| 12 | 2.8 | W3 ··· phosphate OP2 (2.79) | - |
| 13 | 2.9 | W3 ··· Arg199 N (2.90) | **main** |
| 14 | 2.7 | W3 ··· Asn175 ND2 (2.75) | side |
| 15 | 2.9 | PLP N1 ··· Glu170 OE1 (2.94) | side |
| 16 | 2.8 | W3 ··· Thr232 OG1 (2.88) | side |

Total 16 confirmed two ways: label detection with blank-and-rescan, and an independent
count of dashed chains (W1 3, W2 2, W3 4, Arg53 2, phosphate-to-Thr 4, PLP N1 1).

## Blind-test results

**Water variant** - "what percentage have an ordered water as a partner?" GTFA 56.3 (9/16)
| Run | Answer | Outcome |
|---|---|---|
| Opus single pass | 50.0 | Fail |
| Sonnet single pass | 56.3 | **Pass** |
| Opus tool-assisted | 56.3 | **Pass** |

**Main-chain variant** - "what percentage have a protein main-chain atom as a partner?"
| Run | Answer | Outcome |
|---|---|---|
| Sonnet single pass | 31.3 (5/16) | **Fail** |
| Opus single pass | 37.5 (6/16) | **Fail** |

Both single-pass runs fail, both count 16 correctly, and both fail purely on
backbone-versus-side-chain classification. This is the first variant in this search to
fail 2 of 2, and the failure mode is image interpretation, not arithmetic or OCR.

## THE BLOCKER - resolve before submitting
9J0V contains two contacts that both round to 2.7 Å:
- Thr198 **OG1** (side chain) to phosphate OP2 = 2.70
- Val197 **N** (main chain) to phosphate OP3 = 2.73

The figure draws one "2.7" in that cluster and the dashed lines overlap in projection.
Which one it is decides the GTFA:
- if Thr198 OG1 -> 4 main-chain bonds -> **25.0 %**
- if Val197 N  -> 5 main-chain bonds -> **31.3 %**, which is exactly Sonnet's answer,
  so the variant would then fail only 1 of 2.

A tool-assisted pass read it as Thr198 OG1 but flagged this cluster as its single
uncertainty. Do not submit until this is settled. Ways to settle it:
1. Work out the projection: fit the viewpoint from several unambiguous atom positions in
   panel (A) against 9J0V coordinates, then test which candidate atom projects onto the
   observed dash endpoint.
2. Check whether the 2.7 dash terminates on the same green stick as the 2.9 (Thr198 N)
   or on a different residue's stick, at maximum zoom.
3. If it cannot be settled, use the water variant's denominator but a different
   classification that avoids bonds 9-11 entirely.

## Status
Closest candidate found. Image, licence and enumeration are sound; one label assignment
blocks certification of the answer.

## Way around the blocker: classify by the phosphate, not by main/side chain

The ambiguous bond #11 is a contact to the **cofactor phosphate** whichever atom it
reaches - Thr198 OG1 and Val197 N both bond a phosphate oxygen. So any classification
framed on the phosphate is immune to the ambiguity, while still requiring all 16 bonds
to be traced.

Phosphate contacts (8): #3 Arg53 NH2, #4 W1, #6 Arg53 NH1, #7 Thr234 OG1, #9 Thr234 N,
#10 Thr198 N, #11 (ambiguous, phosphate either way), #12 W3.
Non-phosphate (8): #1 W1-Val36 O, #2 W1-Thr234 OG1, #5 W2-Tyr34 OH, #8 W2-PLP O3,
#13 W3-Arg199 N, #14 W3-Asn175 ND2, #15 PLP N1-Glu170, #16 W3-Thr232 OG1.

GTFA would be 8/16 = **50.0 %**.

Caution before using it: 50.0 is a round number models drift toward - the single-pass
Opus run produced exactly 50.0 on the water variant by a different route - so a correct
answer here may be luck rather than competence. Test it, but treat a pass as weak
evidence and a fail as weak evidence too. Consider instead a phosphate-based question
whose answer is not a round fraction, for example restricting to phosphate contacts that
do not involve a water: #3, #6, #7, #9, #10, #11 = 6/16 = 37.5 %.

## Attempted resolution of bond #11, for the record
Zooming to 3-4x on the full-resolution figure was not decisive. Thr198's side-chain OG1
is clearly drawn (red stick, right of the label) and appears to have no dashed line
reaching it, while a dash chain plainly terminates on a blue nitrogen - which would
favour Val197 N and an answer of 31.3 %. But the dashes from the three phosphate oxygens
overlap in projection in this region, so the apparent endpoint is not reliable. A proper
projection fit (estimate the camera from several unambiguous atom positions against 9J0V,
then test which candidate atom projects onto the observed endpoint) remains the only
rigorous route.
