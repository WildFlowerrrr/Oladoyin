# Project Lumière (Life Sciences): Protein-ligand
## DXPS active site — Ser112Ala/Tyr98Phe and the hydrogen-bond network of the butyl PLThDP adduct

> **RETIRED — do not submit.** The platform's model block solved this task twice: the
> single-mutant version (v3, GTFA 12.5) and the double-mutant version (v4, GTFA 25.0).
> The figure carries only eight drawn hydrogen bonds and one real discrimination, the
> Ser112 backbone carbonyl versus its side-chain hydroxyl, and both revisions left that
> discrimination intact while adding bookkeeping around it. A careful model absorbs that.
>
> **Methodological lesson, carried forward.** Single-pass pre-test runs failed to predict
> the block both times, while the tool-assisted run predicted it correctly: on v3 the
> tool-assisted Opus returned 12.5, exactly as the block did. Treat the tool-assisted run
> as the submission gate, not as a human-solvability control. Single-pass failure is
> necessary but not sufficient.
>
> The image, licence record and coordinate verification in this file remain accurate and
> may be reused if a harder question is ever found for this figure.

### Blind pre-test before submission (image only, no source lookup)

**Prompt v4** (section 10, as submitted). Single-pass runs: one look at the image, no cropping,
zooming, pixel analysis or scripting — the way a vision-language model block answers.

| Run | Harness | Answer | Outcome |
|---|---|---|---|
| Opus | single pass | 37.5 | **Fail**: denominator correct at 8, but panel A's 2.8 bond assigned to Ser112 OG, so three bonds counted as lost |
| Sonnet | single pass | 33.3 | **Fail**: two bonds counted as drawn in both views, giving 6 distinct, and Tyr98 bound to Ser112 OG |
| **GTFA** | | **25.0** | |

Both failed on image interpretation, neither on arithmetic or on reading text. The Opus failure is
the intended one: it read the panel A contact as reaching Ser112's side-chain hydroxyl, when
Image 1 shows that line ending on the backbone carbonyl oxygen, drawn as a double bond.

**Why this version exists.** The earlier single-mutant question (Ser112Ala alone, GTFA 12.5) was
**solved by the platform's model block**, so it failed the §9 bar that 2 of 2 responses must fail,
and §8.2 pitfall 8 forbids delivering a task the model got right. Naming one residue focused
attention on the single place the trap lived. Adding the Tyr98Phe substitution forces a second
side-chain hydroxyl to be traced while keeping the backbone-versus-side-chain discrimination
decisive: get that one call wrong and the answer moves to 37.5.

**Superseded versions**, all on the same image (see section 10 for the Prompt Checker findings):
v1 tool-assisted — Opus 33.3 fail, Sonnet 14.3 fail. v2 single pass — Opus 25.0 fail, Sonnet 28.6
fail. v3 single pass — Opus 25.0 fail, Sonnet 14.3 fail, but **passed by the platform block**, which
is what retired it. A v3 tool-assisted control returned the then-GTFA of 12.5 and confirmed the
bond count of eight with no duplicates between views; that count carries over unchanged to v4.

---

### 1. Assay type
Protein-ligand

### 2. Subdomain
Biochemistry

### 3. Image origin
External: open access (CC BY 4.0)

### 4. Source URL / DOI
```
https://doi.org/10.3390/cryst13050737
```

### 5. License type
CC BY 4.0

### 6. Full title of the paper
```
Structure of Mycobacterium tuberculosis 1-Deoxy-D-Xylulose 5-Phosphate Synthase in Complex with Butylacetylphosphonate
```

### 7. Where the reference was published
```
Crystals (MDPI), Volume 13, Issue 5, 2023, Article 737
```

### 8. License as stated by the publisher
```
Copyright: © 2023 by the authors. Licensee MDPI, Basel, Switzerland. This article is an open access article distributed under the terms and conditions of the Creative Commons Attribution (CC BY) license (https://creativecommons.org/licenses/by/4.0/).
```

### 9. Image
- `Image1.png`, uploaded as **Image 1**.
- Main-article **Figure 2**, whole, both panels, nothing cropped or removed.
- Publisher file: https://mdpi-res.com/crystals/crystals-13-00737/article_deploy/html/images/crystals-13-00737-g002.png
- The publisher's PNG is 3989 × 1840. `Image1.png` is that file resampled proportionally to
  2000 × 922 (Lanczos, no sharpening, no colour change, no re-compression of a JPEG), 0.96 MB,
  per the §5.1 target of ~2000 px on the long edge. The full-resolution original is kept in this
  directory as `source_figure2_publisher_fullres.png` for reference.
- Readability check at 2000 px: the residue labels, every dashed line, the double-bond rendering
  of the Ser112 backbone carbonyl and the single-stick side-chain hydroxyl all remain legible, as
  does the fact that the panel B line crosses over the carbonyl rather than terminating on it.
- **Experimental structure, not a model.** X-ray crystallography at 1.60 Å, deposited as
  **PDB 8OGH**. No docking, virtual screening, molecular dynamics, homology or AlphaFold content
  appears in this figure. (Figures 4 and 5 of the same paper do show docking; they are not used.)
- The figure legend is not part of the image. It reads: "Active site of ΔMtDXPS with butyl
  PLThDP. (A) Pyrimidine ring and phosphonolactyl interactions with residues of the active site
  highlighted in green. (B) Hydrogen bond network of C2α-hydroxyl with residues highlighted in
  green and water molecules represented as red spheres. Hydrogen bonds are shown as dashed lines
  with distances in Angstroms."
- No "Created with BioRender", no "adapted from", no "reproduced from".

### 10. Prompt
```
Image 1 shows two views, A and B, of the same active site of a bacterial thiamine diphosphate-dependent enzyme determined by X-ray crystallography at $1.60\ \text{\AA}$ resolution. The covalent cofactor adduct butyl PLThDP occupies the site, and selected residues are labelled with residue name and number. Interatomic distances are given in $\text{\AA}$.

A site-directed double mutant of this enzyme is prepared in which Ser112 is replaced by alanine and Tyr98 by phenylalanine. Assume that no other atom, water molecule or contact in the site changes position. Of the hydrogen bonds shown in Image 1, what percentage can no longer form in the mutant? Count distinct hydrogen bonds: a bond that is drawn in both views counts once, not twice. Give your answer as a percentage to one decimal place, for example 62.5.
```
(816 characters, within the 2000-character limit.)

**Prompt revisions.**
- v1 → v2, Prompt Checker MAJOR ERROR / WORDING_AMBIGUITY. The counting sentence read "Count
  each hydrogen bond drawn in the image once, including any that appears in both views", which
  could be taken as once per panel. Replaced with "Count distinct hydrogen bonds: a bond that is
  drawn in both views counts once, not twice."
- v2 → v3, Prompt Checker MAJOR ERROR / MATH_NOTATION. The resolution was written "1.60 A", and
  "A" denotes amperes. Both unit mentions now use KaTeX: $1.60\ \text{\AA}$ and $\text{\AA}$.
- v3 → v4, failure bar. The platform's model block solved the single-mutant question, so a second
  substitution (Tyr98Phe) was added. The worked format example also changed from 37.5 to 62.5,
  because 37.5 is now the most likely wrong answer and must not be shown in the prompt.

### 11. Ground Truth Final Answer (GTFA)
```
25.0
```

### 12. Answer format
Decimal (one decimal place)

### 13. Model responses
To fill in from the platform: Block 1 – Response 1: ___; Block 2 – Response 1: ___.

### 14–16. Failed responses / response to justify / error type
Mark every response that is not 25.0 as failed, justify Block 1, and choose error type
**Label–element or axis mis-binding (reads every label correctly but attaches it to the wrong
object)**. If the response instead merges bonds across the two views, **Data extraction error**
is the closer fit.

### 17. Failure justification (draft; swap each [quote …] for the model's own sentence)
```
The response sets the problem up correctly. It recognises that panels A and B are two views of one active site, that alanine carries no side-chain hydroxyl and phenylalanine none at the position of the tyrosine hydroxyl, and that only contacts requiring those two hydroxyls are lost. It reads every printed distance and residue label correctly, and it arrives at the right total of eight distinct hydrogen bonds. The error is in what it binds one of those labels to. It writes [quote …], attaching the Ser112 contact in panel A to the residue's side-chain hydroxyl. Image 1 shows otherwise. In panel A the dashed line from the ligand's aminopyrimidine nitrogen ends on an oxygen drawn as a double bond, two parallel red sticks, which is the backbone carbonyl of Ser112; the side-chain hydroxyl is the separate single red stick projecting from the opposite side of the Cα, and no dashed line reaches it in that view. Alanine retains the backbone carbonyl, so that bond survives the substitution. The only drawn contacts abolished are the two in panel B that reach the Ser112 side-chain hydroxyl and the Tyr98 hydroxyl, giving 2/8 = 25.0%. Counting a third bond as lost is a misreading of which atom a drawn line terminates on, not text recognition, not arithmetic and not downstream reasoning.
```

### (Backup) Failure justification — merge error (Block 2)
```
This response fails by a different route. It reports [quote …], treating bonds drawn in panel A as redrawn in panel B and so counting fewer than eight distinct hydrogen bonds. Image 1 repeats no bond between the views. Every bond in panel A joins the adduct directly to a residue or to itself, whereas every bond in panel B involves one of the two ordered water molecules. The panel B line that appears to duplicate the panel A contact begins on a ligand oxygen and ends on a water sphere; it passes in front of the Ser112 backbone carbonyl without terminating there, which is what makes it look like the same bond. With three bonds in panel A and five in panel B, none shared, the denominator is eight. Two of them require a hydroxyl that the double mutant removes, so the answer is 2/8 = 25.0%. The error is in extracting which atoms a drawn line connects, not in calculation.
```

### 18. Image description
```
The image is a two-panel colour figure, labelled A on the left and B on the right, each a close-up three-dimensional rendering of the same region of a protein interior viewed from a different angle. In both panels the protein backbone is drawn as pale, almost white ribbons and coils that fill the background, and the foreground is occupied by stick models of individual molecules.

In panel A a large multi-part molecule with grey carbon sticks runs diagonally across the centre. It carries a six-membered ring with two blue nitrogen atoms at the upper right, a five-membered ring containing a yellow sulphur atom at the centre left, and, at the lower left, a chain ending in two orange phosphorus atoms each surrounded by red oxygens. A text label reading "butyl PLThDP" sits at the upper left. A single orange phosphorus atom with attached red oxygens sits at the centre of the panel. Three other molecules are drawn with pale green carbon sticks and are labelled, in black text, Phe390 at the upper right, Ser112 at the right edge and His40 at the bottom. A solid teal sphere lies at the left edge. Three short yellow dashed lines appear, each accompanied by a black number: 2.7, between a blue nitrogen of the six-membered ring and a red oxygen on the central phosphorus; 2.8, running to the right from that same blue nitrogen and ending on a red oxygen that is drawn as two parallel red sticks on the green Ser112 molecule; and 2.9, running downward from a red oxygen to a blue nitrogen of the five-membered green ring labelled His40. On the green Ser112 molecule a second, separate red stick, drawn as a single stick rather than a pair, projects upward from the opposite side of the junction point, and a blue stick projects to the right.

In panel B the same grey molecule appears rotated, with its rings at the left and its orange phosphorus at the lower centre. Two small solid red spheres appear, one in the upper middle of the panel and one at the centre right. Green-stick molecules are labelled His426 at the upper right, Ser112 at the centre right and Tyr98 at the lower right. Five yellow dashed lines with numbers appear: 2.7 at the left, between the grey molecule and the upper red sphere; 2.8 at the top, between that sphere and a blue nitrogen of His426; 2.8 in the middle, beginning on a red oxygen of the grey molecule and running rightward across the panel, passing in front of a pair of parallel red sticks on the green Ser112 molecule and continuing to the second red sphere; 2.7, a short line from that second sphere up and to the right, ending on a single red stick; and 2.9, a longer line from the same region running down and to the right to a red atom on the green Tyr98 molecule.

Both panels are sharp and evenly lit on a white background. Colours are saturated and uniform. There are no scale bars, axes, arrows, insets or captions within the image, and no count or total is written anywhere in the frame.
```

### 19. Step-by-step solution
```
Step 1: Read the layout. Panels A and B show one active site from two viewpoints. The grey-carbon molecule is the covalent adduct butyl PLThDP; the pale green molecules are protein residues, labelled with name and number; the solid red spheres in panel B are ordered water molecules. Yellow dashed lines with numbers mark hydrogen bonds and their lengths in $\text{\AA}$.
Step 2: Enumerate the hydrogen bonds drawn in panel A. There are three: the aminopyrimidine nitrogen of the adduct to an oxygen of the phosphonolactyl group (2.7); that same nitrogen to an oxygen of Ser112 (2.8); and an oxygen of the adduct to a ring nitrogen of His40 (2.9).
Step 3: Enumerate the hydrogen bonds drawn in panel B. There are five: the adduct to the upper water (2.7); that water to a ring nitrogen of His426 (2.8); an adduct oxygen to the second water (2.8); that second water to an oxygen of Ser112 (2.7); and that second water to the hydroxyl oxygen of Tyr98 (2.9).
Step 4: Check for bonds drawn in both views. Compare the atom pairs joined in Step 2 and Step 3. No pair is repeated: every panel A bond joins the adduct directly to a residue or to itself, while four of the five panel B bonds involve a water molecule, and the fifth joins an adduct oxygen to a water. In particular the panel B line labelled 2.8 in the middle of the panel begins on an adduct oxygen and terminates on the red sphere; it crosses in front of the Ser112 backbone carbonyl without ending on it, so it is not a second drawing of the panel A contact. The total number of distinct hydrogen bonds drawn is therefore 3 + 5 = 8.
Step 5: Identify which Ser112 atoms are involved. Serine has a backbone amide nitrogen, a backbone carbonyl oxygen and a side chain ending in a hydroxyl oxygen. In panel A the 2.8 line ends on an oxygen rendered as two parallel sticks, the double bond of the backbone carbonyl. In panel B the line running from the second water up to the right ends on a single-stick oxygen projecting from the opposite side of the Calpha, the side-chain hydroxyl. So one drawn bond reaches the Ser112 backbone and one reaches its side chain.
Step 6: Identify the Tyr98 atom involved. Tyrosine is a benzene ring carrying a single hydroxyl group. The remaining line in that cluster runs down and to the right and ends on the red oxygen at the end of the Tyr98 ring, its phenolic hydroxyl. One drawn bond reaches it.
Step 7: Apply the substitutions. Alanine has a methyl side chain and no hydroxyl, while its backbone amide and carbonyl are unchanged. Phenylalanine has the same ring as tyrosine but no hydroxyl on it. The double mutant therefore deletes the Ser112 side-chain hydroxyl and the Tyr98 phenolic hydroxyl, and nothing else.
Step 8: Count the losses. The bond from the second water to the Ser112 side-chain hydroxyl cannot form, and neither can the bond to the Tyr98 hydroxyl: two bonds. The panel A bond at 2.8 is retained, because it uses the Ser112 backbone carbonyl, which alanine keeps. The remaining five bonds involve the adduct, His40, His426 or the waters, none of which is altered.
Step 9: Convert to a percentage. $\frac{2}{8} \times 100 = 25$.
Final Answer: 25.0
```

### 20. References
```
1. Image source: Gawriljuk, V.O.; Oerlemans, R.; Gierse, R.M.; Jotwani, R.; Hirsch, A.K.H.; Groves, M.R. Structure of Mycobacterium tuberculosis 1-Deoxy-D-Xylulose 5-Phosphate Synthase in Complex with Butylacetylphosphonate. Crystals 2023, 13(5), 737. https://doi.org/10.3390/cryst13050737
   - Figure 2 and its legend: the two views of the active site, the identity of butyl PLThDP, the green-highlighted residues, the red spheres as water molecules, and dashed lines as hydrogen bonds with distances in $\text{\AA}$. Supports Steps 1–3.
   - Section 3.1: the BAP–ΔMtDXPS structure was refined to $1.60\ \text{\AA}$. Supports Step 1.
   - Section 3.3: the C2α-hydroxyl interacts with His426 through a water molecule. Supports Step 3.
2. Deposited coordinates: PDB 8OGH (M. tuberculosis DXPS in complex with butylacetylphosphonate), https://www.ebi.ac.uk/pdbe/entry/pdb/8ogh
   - Chain A contacts confirm the atoms joined by each drawn line, including ligand N4′ to Ser112 backbone O at $2.77\ \text{\AA}$ and the bridging water to Ser112 OG at $2.89\ \text{\AA}$, Tyr98 OH at $2.76\ \text{\AA}$ and the ligand at $2.73\ \text{\AA}$. Supports Steps 2–5.
```

### 21. Distractors
```
Distractors (incorrect answers only). Note that in testing we provided the model all potential answers, including the GTFA.
1) 37.5
2) 33.3
3) 12.5
4) 42.9
5) 28.6
```

**How each distractor arises (for reference, not for the form):**
- 37.5 = 3/8: the denominator right, but the panel A Ser112 contact wrongly assigned to the side
  chain, so a third bond is counted as lost. **This is the single-pass Opus answer.**
- 33.3 = 2/6: two bonds wrongly treated as drawn in both views. **This is the single-pass Sonnet
  answer.**
- 12.5 = 1/8: only one of the two deleted hydroxyls traced to a drawn bond.
- 42.9 = 3/7: the side-chain misreading plus one bond counted as shared.
- 28.6 = 2/7: the losses identified correctly but one bond counted as shared.

### 22. Answers to likely checker or reviewer flags
- **SYNTHETIC_OR_SCHEMATIC.** Image 1 is a rendering of experimentally determined coordinates:
  X-ray diffraction at 1.60 Å, PDB 8OGH. It is not a docking pose, a molecular dynamics snapshot,
  a homology model or an AlphaFold prediction. Section 5.3 of the playbook lists protein-ligand
  active-site renderings among the sub-domains where on-image labels are the data and cannot be
  stripped.
- **DOMAIN_KNOWLEDGE_FLOOR.** The prompt names the technique, the adduct and the mutation, and
  states only the unit convention and the counting convention. It does not say what the dashed
  lines, the colours or the spheres represent, does not state which Ser112 atom is involved, and
  does not say that alanine lacks a hydroxyl. The solver supplies all of that. Replacing the
  biological terms with neutral labels would destroy the task, since the answer depends on serine
  and alanine side-chain chemistry.
- **COUNTING_IS_THE_TASK.** The count is not the answer. It feeds a modification prediction — the
  effect of a defined substitution on a hydrogen-bond network — and is then expressed as a
  proportion. Both the numerator and the denominator require a judgement the count alone does not
  give.
- **MULTIPLE_CHOICE_IMPLIED.** No answer options appear in the prompt, and the answer space is any
  percentage to one decimal place, not a short list.
- **Ambiguity / single answer.** Each drawn line has two identifiable endpoints, so the set of
  bonds is fixed. The prompt fixes the counting convention (distinct bonds; one drawn in both
  views counts once, not twice), the output format and the precision. The "no other atom moves"
  clause removes any argument about the waters relaxing into the cavities left by the mutations.
- **The Tyr98 line, if read differently.** Both pre-test models took the line into Tyr98 to run
  from the Ser112 side-chain hydroxyl rather than from the water. The answer is unchanged either
  way: on that reading one drawn bond still requires the Ser112 hydroxyl and one still requires the
  Tyr98 hydroxyl, so two of eight are abolished and the result is still 25.0. The deposited
  coordinates settle the geometry — the bridging water contacts the ligand at $2.73\ \text{\AA}$,
  Tyr98 OH at $2.76\ \text{\AA}$ and Ser112 OG at $2.89\ \text{\AA}$ — but no part of the GTFA
  depends on which of those two readings a solver takes.
- **Failure bar (§9).** The single-mutant predecessor of this task was solved by the platform's
  model block and was retired for that reason rather than submitted. This version adds a second
  substitution; both single-pass pre-test runs fail, at 37.5 and 33.3.
- **WORDING_AMBIGUITY (raised and resolved).** The v1 counting sentence could be read as "once
  per panel"; see the note under section 10. The current wording states the rule in one direction
  only and leaves the question of whether any bond repeats to the solver.
- **MATH_NOTATION (raised and resolved).** v2 wrote the resolution as "1.60 A", which denotes
  amperes. The prompt, the golden solution and the references now use KaTeX $\text{\AA}$ for
  every angstrom, with no Unicode unit glyphs anywhere in the submitted fields.
- **Is the answer in the publication?** No. The paper never counts the bonds in Figure 2, never
  discusses a Ser112Ala mutant and reports no such percentage. A reverse image search returns the
  paper, which does not contain the answer.
- **Pen-and-paper solvable?** Yes. It needs eight endpoint reads, one side-chain identification and
  a single division, with no tools and no coordinates.
- **Image reuse.** This figure has not been used in any earlier task in this repository, and it is
  not used here as part of a set.
