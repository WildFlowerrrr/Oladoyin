# Candidate: Cat cafe (Bangkok) — Toxocara vs Physaloptera

Built after the Jatai task was solved by Block 1. Blind tests in progress.

## Source
- Zoonotic Enteric Nematodes and Dermatophytes in Cat Cafes: An Investigation in
  the Bangkok Metropolitan Area, Thailand.
- Veterinary Sciences 2024, 11(8), 358. DOI 10.3390/vetsci11080358. PMC11360450.
- Licence: CC BY 4.0 (MDPI). Published 2024.
- Source figure: **Figure 2**, 2570 x 2561 px, four panels.
  mdpi-res.com/vetsci/vetsci-11-00358/article_deploy/html/images/vetsci-11-00358-g002.png
- Upload: `Image1_AC_crop.png`, 1285 x 2561, the left column = panels A and C.
  Licence note required: "Figure 2, modified: cropped to panels A and C (panels B
  and D omitted). No other changes."

## Why this figure, after Jatai failed
Jatai died because panel E was a fluke (2 hosts) and every plausible misreading of
a small operculate egg - *Spirometra*, *Alaria*, any trematode - is also 2, so the
error could not change the number. Block 1 called it *Spirometra* and still scored 6.

Here the flip runs the other way. Panel C is a **spirurid (1 host)** whose default
misreading is a **direct-cycle nematode (0)**. The prior gives a different number.

## Panels
| Panel | Caption | Bar | Measured | Obligatory IH |
|---|---|---|---|---|
| A | *Toxocara* spp. | 50 um (115 px) | ~84 um, round, thick pitted shell | 0 (direct; rodents paratenic) |
| C | *Physaloptera* spp. | 50 um (168 px) | **~43 x 30 um**, smooth shell, larvated | **1** (insect; lizards/rodents paratenic) |

Bars differ (115 vs 168 px), so the panels are at different magnifications.

**Critically, "50 um" is printed on the image beside each bar.** This fixes the
defect that made the Jatai prompt unsolvable from the image alone, where the bar
values existed only in the caption.

Size discrimination: ~43 x 30 um is too small for *Ancylostoma* (55-75 x 34-47)
and far too small for *Toxocara* (65-90). It fits *Physaloptera* (42-58 x 29-42).

## Counts
The paper's own numbers are unusable (a single *Physaloptera*-positive sample), so
the prompt uses invented survey counts, 24 and 31, following the **accepted canid
task's own framing** ("7 animals shed only the egg type shown in panel A and 5
animals shed only the egg type shown in panel B").

## GTFA
**31** = 24 x 0 + 31 x 1.
A hookworm or ascarid reading of panel C gives **0**.

## Still to check if the blind runs fail
- *Eucoleus aerophilus* was deliberately cropped out (panel D): its earthworm host
  is facultative/paratenic in most texts but not uniformly stated, so its count is
  not settled enough to use.
- Confirm no panel label is contradicted by its bar (A and C both check out).
