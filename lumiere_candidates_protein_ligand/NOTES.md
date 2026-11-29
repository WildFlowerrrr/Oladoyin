# Protein-ligand candidate search — findings

Search method that worked (web search did not): the Europe PMC REST API over
open-access full text, then screening **figure captions** for dashed hydrogen
bonds, then downloading the publisher's figures from mdpi-res.com and looking
at them. PMC blocks direct image fetches; MDPI does not.

```
curl -G "https://www.ebi.ac.uk/europepmc/webservices/rest/search" \
  --data-urlencode 'query="hydrogen bonds are shown as dashed lines" AND "active site" AND LICENSE:"cc by" AND OPEN_ACCESS:Y' \
  --data 'format=json&pageSize=60&resultType=core'
```
MDPI image URL shape: `https://mdpi-res.com/<journal>/<journal>-<vol>-<5-digit article>/article_deploy/html/images/<slug>-g00N.png`
(the DOI prefix is not the folder name: cryst -> crystals, biom -> biomolecules, ph -> pharmaceuticals).

## Chosen candidate

**ReAV class 3 L-asparaginase, R47A mutant — Figure 2**
- Biomolecules 2025, 15(7), 944. DOI 10.3390/biom15070944. CC BY 4.0, MDPI.
- Image: 2728 x 1557 PNG, publisher file.
- Experimental X-ray structure, **PDB 9qct**. Sibling mutants: 9qcu (S48A),
  9qcw (K51A), 9qcy (S80A), 9qcz (K263A); wild type 7os5.
- **Zero mentions of docking, molecular dynamics, AlphaFold or homology
  modelling anywhere in the paper.** This is why it was chosen over the
  runner-up.

### Why it is promising
- Panel A draws two different bond types in two colours: black dashed
  hydrogen bonds and blue dashed zinc-coordination bonds. Telling them apart
  is real chemistry, not line-tracing.
- Six numbered waters (w1-w6) anchor the enumeration.
- The zinc is drawn with only three coordination bonds (w1, Cys135 SG,
  Cys189 SG) although the coordinates show a fourth ligand, Lys138 NZ at
  2.09 A, which is not drawn. Do NOT build the answer on that: it is a
  discrepancy between figure and structure and would be disputed.

### Verified from 9qct chain A
- Zn coordination: CYS135.SG 2.31, LYS138.NZ 2.09, CYS189.SG 2.27, HOH520.O 2.10
- w1 = HOH520 (Zn 2.10; ASP187.OD2 2.53)
- w2/w3/w4 = HOH502/509/515, the Ser48 water triad (mutual 2.38-2.45)
- w5 = HOH555 (ASP187.OD1 2.64)
- w6 = HOH697 (LYS263.NZ 2.88)
- Others drawn: LYS263.NZ-LEU264.O 2.76; LYS263.NZ-SER80.OG 2.71;
  LYS51.NZ-ALA79.O 2.55; LYS51.NZ-SER80.OG 3.09; SER48.OG-LYS51.NZ 2.88
- The site holds 46 polar contacts under 3.4 A; the figure draws about a
  dozen. The caption says "the most important hydrogen bonds", so the drawn
  set is an editorial selection and must be read off the image, with the
  coordinates used only to confirm what each drawn dash connects.

### Open design question
A count-and-proportion question is what the platform block solved twice on the
DXPS figure. Before building another one, consider a question type that is not
a proportion: a comparison across two mutant figures (two images), or one
turning on the coordination-versus-hydrogen-bond distinction alone.
Whatever is chosen, the difficulty must sit in which atoms a dash connects,
never in reading the printed numbers: OCR errors are an invalid failure mode
under section 6.3.

## Runner-up (not chosen)

**Dtol transaminase with PLP — Figure 6**, Biomolecules 2024, 14(12), 1591,
DOI 10.3390/biom14121591, CC BY 4.0. PDB 9J0U / 9J0V.
Panel A is denser still, with about 16 printed distances around the PLP
cofactor and three ordered waters. Rejected only because the paper uses
AlphaFold3 in Supplementary Figure S6; the figure itself is experimental, so
this remains a good fallback if the ReAV enumeration proves unstable.

## Rejected
- Figures whose panels come from MD or docking (pharmaceuticals-18-01462,
  biomolecules-15-01725): disqualified outright.
- Scoring figures by panel count backfires: docking and LigPlot figures have
  the most panels. Filter that language out first.

## Standing lesson
Gate submission on the **tool-assisted** pre-test run failing, not just the
single-pass runs. Single-pass failure is necessary, not sufficient: it
mispredicted the platform block twice on the DXPS task.

## Wider sweep: Springer-family shortlist (screened, not inspected)

The same caption screen over Nature Communications / Scientific Reports /
Communications Biology gave 222 clean candidate figures (no docking, MD,
AlphaFold, homology modelling or LigPlot in paper or caption). Best by score,
kept as alternatives if the APE1 figure does not work out:

- **PMC12217528**, 10.1038/s41467-025-60688-3, topoisomerase IV + delafloxacin.
  Figs 7, 9, 10: magnesium coordination sphere with water-metal ion links and
  electron density. Offers the coordination-versus-hydrogen-bond discrimination.
- **PMC9666459**, 10.1038/s41598-022-24117-5, obelin. Fig 4 is a two-dimensional
  hydrogen-bond network across two structures (PDB 8A9S, 7O3U).
- **PMC12313940**, 10.1038/s41467-025-62387-5, Fl8CE20_II. Figs 2, 3: active site
  with mutated residues highlighted.
- **PMC11611611**, 10.1038/s41557-024-01603-z, AetD diiron enzyme. Fig 2.
- **PMC8121805**, 10.1038/s41467-021-23152-6, ASH1L SET + AS-5 inhibitor. Fig 3,
  with 2Fo-Fc density over the ligand.

Full ranked list is reproducible with the screen described above; it was not
kept, since it lives in the scratchpad.
