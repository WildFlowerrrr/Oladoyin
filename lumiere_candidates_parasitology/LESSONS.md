# Lessons from platform review (wildcat task, Diakou et al. 2021 Pathogens Fig 14 — DEAD)
Told by the user on 2026-12-03. The wildcat figure was already submitted and rejected earlier; do not reuse it.

Automated checkers
- Image eligibility: every panel shown must be scored by the question. A panel shown but not used is flagged.
- Image must be unedited (no relettering). Downscaling is fine.
- Maths: LaTeX only, no Unicode symbols such as × in solution text.
- Ambiguity: avoid taxa with a debated intermediate-host count (e.g. Mesocestoides).
- Model Failure Checker may call an error "not visual"; keep failures clearly visual.

Human reviewer
- Questions must be natural: one question, ONE criterion, answer as a list of panel labels.
  No sums over invented animal counts (the jaguar-style "17 felids x 2 + 23 x 1" format is now rejected).
- Golden solution must stand on the image plus general expertise, not on the article's own text.

Model behaviour
- With a well-known figure, the platform model can recall the caption. Prefer recent / obscure figures
  (2025-2026, small journals) whose captions are unlikely to be memorised.

Source date
- Publication year must be 2025 or earlier (no 2026 papers). Prefer 2025 for low caption recall.

## TEMPLATING WARNING (platform, 2026-12-04) — offboarding risk
"This task and many of your tasks are highly templated. You are not allowed to reuse templates for tasks."
- The parasite-egg + intermediate-host-count pattern (jaguar, wildcat, and all candidates in this folder) is RETIRED.
  Do not build another task on faecal helminth eggs or life-cycle host counting.
- Each new task must differ in image type, assay, biological question and answer logic from every earlier task.

## Image download route (works): PMC OA S3 mirror, direct key (no listing): https://pmc-oa-opendata.s3.amazonaws.com/<PMCID>.1/<graphic href from fullTextXML>  (try .2 if .1 404s). Unblocks Elsevier/ASM/PMC-captcha figures.

## Pattern (Dec 2026 sweep): Opus/Sonnet solve textbook morphology-ID questions (Cyclospora/Cystoisospora, Nugent categories, dermatophyte ID) 3/3. Need count-driven or fine-detail tasks.

## Blind tests: copy image to a neutral path (e.g. /tmp/claude-0/s3/blind/img_<random>.png). Folder names leaked answers (Sonnet cited 'talaro2023').
