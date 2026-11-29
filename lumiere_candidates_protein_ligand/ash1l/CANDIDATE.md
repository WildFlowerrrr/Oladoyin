# Candidate: ASH1L SET domain + inhibitor AS-5 (two question variants tested)

## Source
- Structure-based design of inhibitors of the ASH1L histone methyltransferase.
- Nature Communications 2021, 12, 2792. DOI 10.1038/s41467-021-23152-6. PMC8121805.
- Licence: CC BY 4.0.
- Image: **Figure 3**, whole, four panels. `Image1.png` is the publisher PNG
  (1751 x 1460) resampled to 2000 x 1667, 1.6 MB.
- X-ray structures **6WZW** and **6X0P**. No docking, MD, AlphaFold or homology
  modelling anywhere in the paper.

## Panel (c): six contacts, each drawn with a labelled length
| Drawn | Inhibitor group | Protein partner | Nature |
|---|---|---|---|
| 2.6 | aminomethyl N | Asn2256 **side-chain** amide | hydrogen bond |
| 3.0 | aminomethyl N | Gly2280 main-chain C=O | hydrogen bond |
| 2.7 | hydroxyethyl O | Ile2279 main-chain C=O | hydrogen bond |
| 2.9 | thioamide N-H | Phe2260 main-chain C=O | hydrogen bond |
| 2.7 | thioamide N-H | Cys2195 main-chain C=O | hydrogen bond |
| 3.1 | thioamide **S** | His2193 main-chain C=O | **chalcogen bond, not an H-bond** |

Verified in 6WZW: thioamide N to CYS2195.O 2.82 and PHE2260.O 2.87; thioamide
S to HIS2193.O 3.17. The paper states the same assignments in its Results.

## Why it looked promising
The chalcogen bond is drawn in exactly the same dashed style as the hydrogen
bonds, so excluding it requires knowing that a thioamide sulfur contacting a
backbone carbonyl shares no hydrogen. Asn2256 is the only side-chain partner.

## Blind-test results: the 2-of-2 failure bar is NOT met
Single-pass runs = one look at the image, no zooming, scripting or pixel work.

**v1** - "what percentage of the labelled contacts are hydrogen bonds?" GTFA 83.3 (5/6)
| Run | Answer | Outcome |
|---|---|---|
| Opus single pass | 100.0 | Fail - counted the chalcogen contact as a hydrogen bond |
| Sonnet single pass | 83.3 | **Pass** |

**v2** - "...are hydrogen bonds in which the protein partner is a main-chain atom?" GTFA 66.7 (4/6)
| Run | Answer | Outcome |
|---|---|---|
| Sonnet single pass | 83.3 | Fail - counted the chalcogen contact as a main-chain H-bond |
| Opus single pass | 66.7 | **Pass** |

Each variant is solved by one model and failed by the other. Six contacts with a
binary classification leave too few ways to go wrong, so neither variant clears
section 9.

## Verdict
Hold. The figure and its provenance are sound and the chemistry trap is real,
but the question needs more items to classify so that errors compound. Either
find a denser figure or combine panels (b) and (c), noting that panel (b)'s
contacts carry no labelled lengths.

## Note on reverse-search, learned here and on APE1
Structure papers describe their own figures. Both the APE1 paper and this one
enumerate every contact in the Results, so any question of the form "which
residues contact the ligand" is answerable from the text and fails section 9.
The answer has to be a quantity the paper never computes - which is exactly what
the accepted Petri-dish tasks in this repository do with hypothetical cohorts.

## Tool-assisted gate result (v2)

| Run | Answer | Outcome |
|---|---|---|
| Opus, crops + high zoom | 66.7 | **Pass** |

The gate behaved as intended for the first time: it says the platform block would
very likely solve v2 as well, so this variant was dropped before costing a
submission. Its reasoning differed from the GTFA's route in one respect - it read
the 3.1 contact as running to SAM rather than to the His2193 carbonyl - but it
excluded that contact and identified Asn2256 as the only side-chain partner, so it
reached the right number.

## The next thing to try on this figure

Do not ask for another classification proportion over six contacts; two variants
show that ceiling. Instead borrow the pattern from the accepted Petri-dish tasks
in this repository: put the structure read inside a hypothetical cohort so the
final number cannot exist in any paper. For example, a stated number of analogues
split between defined chemical modifications, asking how many would lose at least
one of the labelled contacts. The chalcogen bond stays the crux, the arithmetic is
trivial, and the answer space is wide. The chemistry of each modification must be
unambiguous, which needs care: replacing the thioamide sulfur with oxygen removes
the chalcogen bond but may create a hydrogen bond, and that must not be arguable.

## Dense alternative, parked

`../DtolTA_fig6_2000.png` - Dtol transaminase with PLP, Biomolecules 2024, 14(12),
1591, DOI 10.3390/biom14121591, CC BY 4.0, PDB 9J0U / 9J0V. Panel A carries about
sixteen labelled hydrogen bonds and three ordered waters, which is the density
needed for errors to compound. Two blockers: the paper uses AlphaFold3 in
Supplementary Figure S6 (the figure itself is experimental, so this is a
pre-answerable flag), and the number of dashes meeting the upper water could not be
fixed confidently from the image, so the denominator is not yet defensible. Resolve
the enumeration against 9J0V coordinates before using it.
