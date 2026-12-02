# Candidate: Lesser grison (Galictis cuja) - Dioctophyme renale vs Strongylida

## Source
- "Renal dioctophymosis in a free-ranging lesser grison (Galictis cuja):
  antemortem diagnosis and nephrectomy". Veterinary Research Communications 2026.
  DOI 10.1007/s11259-026-11517-5. PMC13582075. Licence CC BY 4.0.
- Figure 1, publisher full-resolution file, 2056 x 894 JPEG, used whole and unedited:
  https://media.springernature.com/full/springer-static/image/art%3A10.1007%2Fs11259-026-11517-5/MediaObjects/11259_2026_11517_Fig1_HTML.jpg
- Caption: a Strongylida-type eggs (arrowhead) and a Dioctophyme renale egg (arrow).
  b Capillariid-type egg (arrowhead) and an unsporulated coccidian oocyst compatible
  with Cystoisospora spp. (arrow). Scale bar = 60 um.
  Bar value is in the caption only, so the prompt states it.

## Size gate (measured, bar = 302 px = 60 um in both panels)
| Object | Measured | Reference | Pass |
|---|---|---|---|
| Arrow, panel a (D. renale) | 60.8 x 41 um, brown, barrel, pitted shell | 60-80 x 39-47 | yes |
| Arrowheads, panel a (Strongylida) | 71-83 x 45 um, thin shell, morula | strongylid type | yes |
| Arrowhead, panel b (capillariid) | 54.7 x 29 um, bipolar plugs | not used | - |
| Arrow, panel b (Cystoisospora) | 25 x 18 um | not used | - |

## Answer
- D. renale: 1 obligatory IH (aquatic oligochaete, Lumbriculus variegatus);
  fish and frogs are paratenic.
- Strongylida-type egg shedders: direct, 0.
- GTFA = 17 x 1 + 22 x 0 = **17**.
- Expected misreading: the brown pitted egg read as an ascarid (Toxocara,
  Toxascaris, Baylisascaris; all 0) -> **0**.

Panel b's capillariid is deliberately not asked about: some capillariids of
carnivores need an earthworm, so its count is not settled.

## RETIRED - blind run A answered 17 (correct)
It identified the arrowed egg as D. renale from size (61 x 41 um), barrel shape
and pitted brown shell, and gave the correct oligochaete intermediate host. The
egg is a textbook image, and the model's prior on mustelids as D. renale hosts
helped. Lesson: an egg that passes the size gate cleanly is, for the same reason,
easy to identify. The workable zone is narrow: the egg must be defensible by
measurement yet resemble a common look-alike closely enough that a model's prior
wins.
