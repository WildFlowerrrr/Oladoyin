# Lumière task checklist: screen every candidate against this BEFORE any work

The sources are the Project Lumière guidelines PDF (`Project_Lumiere_Guidelines_and_Feedback_Rules.pdf`) and every checker and reviewer finding received so far. See also `lumiere_candidates_parasitology/LESSONS.md`.
A candidate that fails any hard rule is rejected outright. Do not try to "fix it later".

## 1. Hard gates (reject the candidate if any one fails)
- [ ] **Pen and paper.** A domain expert can solve the task with pen, paper and a calculator within 45 minutes.
  - No pixel counts.
  - No x,y coordinates.
  - No colour sampling, scripts or image analysis.
  - Measurements are estimated by eye against the scale bar only.
- [ ] **Answer not findable in the source publication.** It must not be in the caption, text or tables. No isolate or sample codes, case IDs or other searchable labels on the image that lead to the paper (the haemolysis task risk).
- [ ] **Image type** is one of the listed subtypes of the assigned supertype (Section 2 of the guidelines).
- [ ] **Real image.** Not a schematic, illustration or BioRender figure.
- [ ] **Licence and source.**
  - CC BY 2.0/3.0/4.0, CC BY-SA or CC0, verified on the article and in the figure caption.
  - Peer-reviewed and published, 2025 or earlier.
  - Not a preprint, ResearchGate, Wikimedia or OpenStax.
  - No "adapted/reproduced from".
- [ ] **Not reused.** The image has not been used as the sole image in an earlier task (wildcat, jaguar, Gabon, pentastome, haemolysis, etc.).
- [ ] **No templating.** The image type, assay, biological question and answer logic all differ from every earlier task. The faecal-egg and host-count pattern is retired. The per-plate classification list was used by the haemolysis task, so do not repeat it.
- [ ] **No annotations that give the answer away.** No arrows pointing at the answer, no printed +/− marks, no answer labels. Annotations must cover less than 40% of the image.
- [ ] **Resolution** is good enough for a human to get the answer: about 2000 px on the long edge, under 5 MB, JPEG or PNG, whole and unedited. Only downscaling and cropping of whole panels are allowed.

## 2. Prompt
- [ ] One question only, with no stacked questions. The prompt is under 2000 characters.
- [ ] No answer options listed, explicitly or implicitly. The implied answer space has at least 10 possible answers. Format examples use values that are not real options.
- [ ] The answer format is stated with an example. There is exactly one possible way to write the answer: fixed rank or unit, separator, order (alphabetical, A→Z, etc.) and rounding or significant figures.
- [ ] The GTFA and all five distractors follow the example format exactly.
- [ ] **Domain-knowledge floor.** Never explain how to read the image, define the qualifying pattern or give the criterion. Only arbitrary conventions are spelled out.
- [ ] Every panel shown is needed for the answer.
- [ ] Every abbreviation printed on the image is defined.
- [ ] No vague qualifiers such as "usual" or "typical". Every assumption is stated.
- [ ] Not answerable from the assay type alone, and needs 2–3 biological reasoning steps.
- [ ] Not a bare count or a panel-letter answer. A count must feed a further judgement.
- [ ] Knowledge cutoff is 31 Dec 2025.
- [ ] Maths and units are written in LaTeX in the prompt (`$500\ \mu\mathrm{m}$`, `$15\ ^{\circ}\mathrm{C}$`), not Unicode µ, ° or ×.

## 3. Testing
- [ ] Blind runs use the image only, with 3 Opus and 1 Sonnet, plus one run with web access allowed to check whether the answer can be searched.
- [ ] Both platform blocks fail (2/2). The later stages need at least 1 of 2 and at least 2 of 4 to fail.
- [ ] Each failure comes from **misreading the image**. These do not count as valid failures:
  - optical character recognition (OCR) errors;
  - sequence-parsing errors;
  - arithmetic-only errors;
  - reasoning errors outside image reading;
  - a perceptual miss with no biological misinterpretation.
- [ ] After any prompt change, re-run both blocks and quote the NEW responses.

## 4. Fields
- [ ] **Image description.**
  - At least 200 words, observational only.
  - Do not name the medium, assay or organism unless it is printed on the image.
  - Covers modality, content (general to specific), quality, artifacts and annotations.
  - Never states or implies the GTFA.
- [ ] **Golden solution.**
  - Step 1 … Step N, then "Final Answer:".
  - One reasoning step per step. The opening steps are observation only.
  - Names the biological principle, shows the arithmetic, and ends with the GTFA word for word.
  - Original (does not copy model reasoning) and human-style: no tools, pixels or scripts.
  - All maths in `$...$` or `$$...$$`, checked to render in KaTeX. No `\[ \]`, siunitx, `\ce`, Unicode inside maths or `\textit` inside maths.
- [ ] **References.**
  - Links with section, figure or table numbers, and the step numbers each source supports.
  - No scripts or tools cited.
  - Verify every DOI resolves. Quote captions and tables exactly.
- [ ] **Distractors.**
  - Five, unique, none equal to the GTFA.
  - Each one maps to a plausible error, ideally the model's actual error.
  - The required note goes above the list.
- [ ] **Failure justification.**
  - Quotes the selected block word for word.
  - Uses an error type from the platform list: Label–element mis-binding; Axis, scale & unit misread; Data extraction error; Connectivity/topology error; Geometric relation error; Chemical structure misinterpretation; Direction & sign-convention error; Figure-based quantitative estimation error; Unextracted given / prior override.
- [ ] **Reference fields.**
  - Title = article title.
  - Where published = journal, volume, issue and year.
  - Licence statement copied exactly from the publisher.
  - Answer format is one of the platform options.
