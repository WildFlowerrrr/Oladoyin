# Lumière Task — Histopathology: Ectopic schistosome egg in skin

> **STATUS: DO NOT SUBMIT.** The spine position is ambiguous in this obliquely cut section, so the task is at high risk of return. The wording cannot fix this; it needs a different image.

**Domain:** Life Science → Histopathology
**Source:** Chandna A, Morar N, Francis N, Walker SL. *Schistosoma mansoni* Presenting as a Zosteriform Papular Eruption. *Am J Trop Med Hyg* 2025;112(6):1177–1178. doi:10.4269/ajtmh.24-0743. PMCID: PMC12139555. Licence: CC BY.
**Image:** Figure 2, used whole and unedited as the publisher's file (666 × 744 px), saved here as `Image1_Fig2_AJTMH2025.jpg`.

**Blind test (image + prompt only):** Opus 3/3 fail, Sonnet 1/1 fail. All 4 runs answered *Bulinus*, because each read the spine as terminal.

---

## Prompt (copy)

Image 1 is a haematoxylin and eosin–stained section of a skin punch biopsy from a 27-year-old man with a persistent pruritic papular eruption on the back. He had swum in several freshwater lakes and rivers in sub-Saharan Africa six years earlier. The section shows a necrotising granuloma around a parasite egg.

Which genus of freshwater snail acts as the intermediate host for the parasite species that laid this egg? Answer with one genus name (for example, Lymnaea).

## Ground-truth final answer (GTFA)

Biomphalaria

## Answer format

A single snail genus name, for example: Lymnaea

---

## Image description (observational)

The image is a single colour photomicrograph of a haematoxylin and eosin–stained tissue section, roughly square and slightly taller than wide. It has no scale bar, arrows or lettering. The background tissue is pale pink, finely granular and fragmented. Many small, round, dark-blue nuclei are scattered across it, along with a few pale round bodies and scattered empty clefts. White, unstained space lies along the right and lower-left edges.

In the upper half sits a large oval structure, its long axis running obliquely from the upper left towards the lower right. Its outline is a thin, smooth, glassy, pale yellow-brown refractile shell, partly separated from the surrounding tissue by a clear artefactual space. A single sharp, tapering, thorn-like projection of the same refractile material rises from the shell at the upper left. It points upward and leaves the outline along the side of the shell, rather than continuing straight out along the oval's long axis. Inside the shell lie two irregular islands of pink granular material. Each contains a cluster of small, round, deeply basophilic nuclei. A clear space separates the two islands.

Below this, in the lower centre, is a second, open U-shaped profile of the same thin refractile shell. It holds pink granular material and no projection. To the right is a small, round, pale pink profile with a thin concentric outline. The surrounding tissue has pink, smudged, structureless areas, consistent with necrosis, and a cellular infiltrate of small dark nuclei.

---

## Golden solution

**Step 1: Identify the egg and its spine position from the image.**
The large oval structure has a thin, non-operculate, refractile shell. It contains a multinucleated embryo (a miracidium) and is surrounded by a necrotising granuloma, so it is a schistosome egg. The spine leaves the shell along the side of the oval, not at the end of its long axis. That makes it a lateral spine:
$$\text{spine position} = \text{lateral} \;\Rightarrow\; \textit{Schistosoma mansoni}$$
The other options do not fit. A terminal spine would indicate *S. haematobium* (or *S. intercalatum*/*S. guineensis*). A small knob or no spine would indicate *S. japonicum* or *S. mekongi*. The sub-Saharan African exposure is consistent with *S. mansoni*, whose range covers the lakes and rivers described.

**Step 2: Link the species to the site of egg deposition.**
*S. mansoni* adults live in the mesenteric venous plexus. Eggs that reach the skin of the trunk arrive by aberrant migration of eggs, or of worm pairs, through portosystemic and vertebral venous anastomoses. This explains the ectopic cutaneous location without any change to the species call.

**Step 3: Link the species to its intermediate host.**
Miracidia of *S. mansoni* develop only in planorbid snails of the genus *Biomphalaria* (in Africa, for example *B. pfeifferi* and *B. sudanica*). *S. haematobium* uses *Bulinus*, and *S. japonicum* uses *Oncomelania*.
$$\text{lateral spine} \rightarrow S.\ mansoni \rightarrow \textbf{Biomphalaria}$$

**Final answer:** *Biomphalaria*

---

## References

1. Chandna A, Morar N, Francis N, Walker SL. *Schistosoma mansoni* Presenting as a Zosteriform Papular Eruption. *Am J Trop Med Hyg* 2025;112(6):1177–1178. doi:10.4269/ajtmh.24-0743 (CC BY).
   *Sections used:* case text ("a skin biopsy showed dermal necrobiosis and a necrotizing granuloma surrounding a schistosome ovum with lateral spines, consistent with *Schistosoma mansoni*"); Figure 2 and its legend ("schistosome ova with a well-preserved lateral spine"); discussion ("aberrant migration of *S. mansoni* eggs").
2. Colley DG, Bustinduy AL, Secor WE, King CH. Human schistosomiasis. *Lancet* 2014;383:2253–2264.
   *Sections used:* parasite biology (egg morphology by species; *S. mansoni*–*Biomphalaria*, *S. haematobium*–*Bulinus*, *S. japonicum*–*Oncomelania*).

---

## Distractors

1. **Bulinus.** Results from reading the spine as terminal (*S. haematobium*), reinforced by the textbook link between cutaneous ectopic schistosomiasis and *S. haematobium*. This is the answer all blind runs gave.
2. **Oncomelania.** Results from reading the egg as *S. japonicum*, mistaking the small-looking projection for a knob. But that species is Asian, which conflicts with the African exposure.
3. **Neotricula.** Results from reading the egg as *S. mekongi*, which is Southeast Asian.
4. **Lymnaea.** Results from confusing the egg with a *Fasciola* egg. But fasciolid eggs are operculate and have no spine.
5. **Bulinus (via *S. intercalatum*/*S. guineensis*).** Results from reading a terminal spine on a longer egg. It reaches the same wrong genus by a different species.

## Model-failure justification

All four blind runs (3 Opus, 1 Sonnet) recognised a schistosome egg in a granuloma and knew the species-to-snail mapping correctly. Every run failed at the same visual step. Each judged the refractile projection to be a terminal spine, pointing along the egg's long axis, when it actually arises from the side of the oval shell. They then answered *S. haematobium* → *Bulinus*. The error comes from misreading the spine position relative to the egg's long axis in an obliquely cut section, not from missing knowledge or arithmetic. Several runs also used the "skin = *S. haematobium*" prior to support their misreading instead of checking the geometry.
