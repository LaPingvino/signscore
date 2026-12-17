# GitHub `sign-language-datasets` topic — evaluation (2026-12-17)

The topic page lists 15 public repositories; the GitHub API topic search returned 14 (one
listing — a second copy of the Boğaziçi keyword-search project — did not come back in the
API pull). Licences below are the repos' GitHub licence fields, checked 2026-12-17, with
the standing caveat that **a repo licence covers the repo's code, not automatically the
dataset behind it**. Registered collections are in `data/collections.json`; the licensing
carve-out (LICENSING.md) governs all of them: restricted data may be learned from
internally, never republished.

## Ranked for SignScore

### 1. StudioGalt/Sign-Language-Mocap-Archive — CC0-1.0 — REGISTERED (`asl-mocap-archive`)
2,600+ ASL signs + fingerspelling as motion capture (FBX/.blend; Blender, Unreal, Mixamo
rigs). The only large dataset here that is genuinely free (CC0). **Use:** pose keyframes
can ground ASL lexicon entries with clean provenance — entries still ship
`placeholder`/`validated: false` until a signer checks them, but this is the first source
that could move ASL entries from "gloss label only" to "documented form".

### 2. leekezar/SemLex (Sem-Lex Benchmark) — data terms with download — REGISTERED (`semlex`, candidate)
84,568 isolated ASL videos, 3,149 signs, phonological-feature annotation (ASSETS '23).
Deaf signers, informed consent, compensated — the ethical gold standard in this list.
**Use:** internal learning (gloss + phoneme practice at scale) under the carve-out;
per-entry provenance still required before anything enters the ASL lexicon.

### 3. dxli94/WLASL — no repo licence — REGISTERED (`wlasl`, candidate, link-only)
Word-level ASL: 2,000 glosses, 21k+ video instances indexed by gloss (WACV 2020); the
repo holds metadata + source URLs, videos belong to their source sites. **Use:** gloss
inventory and annotation queue for ASL; link, never copy.

### 4. ZhengdiYu/SignAvatars — no repo licence — REGISTERED (`signavatars`, candidate, ask-first)
ECCV 2024: large-scale 3D holistic motion (SMPL-X/MANO) aggregated from existing datasets,
each under its own terms, data by agreement. **Use:** internal learning about pose/motion
representation only; nothing derived is published.

### 5. enhuiz/phoenix-datasets — MIT (wrapper code only) — not registered
PyTorch wrappers for PHOENIX-2014 / PHOENIX-2014-T (DGS weather-domain continuous signing
with gloss annotation). The PHOENIX data itself is RWTH's, under a research licence, and
is not in the repo. **Use:** the best public example of gloss-annotated continuous signing
to learn conventions from — but there is no DGS engine in this repo yet, so nothing is
registered. First candidate if a DGS pack is ever codified.

### 6. vpavlenko/rsl — licence not reliably attributable from the topic pull — not registered
Aggregator searching multiple Russian Sign Language dictionaries. **Use:** a model for how
dictionary aggregation with per-source provenance could work for a future RSL pack; the
underlying dictionaries keep their own rights. Verify the repo licence on the repo page
before relying on it.

### 7. Reference only (no sign data)
- **jackyjsy/awesome-sign-language-recognition** (MIT) and **asnsams/Video-Sign-Language-Dateset**
  (MIT): curated resource list / comparison table of word-level video datasets. Registered
  as a discovery source in `data/sources.json`.
- **aras-batu/Keyword-Search-for-Sign-Language** (MIT, ×2 listings): Boğaziçi senior
  project, keyword spotting over Turkish Sign Language with MediaPipe pose. Method
  reference; no reusable dataset, and no TİD engine here.
- **Sign Language dataset viewer application** (licence unverified from the pull): a
  viewer tool, no data.

### 8. Not usable
- **bunnysaini/Sign-Language-Classification**: self-made small Indian Sign Language image
  set for a ResNet-50 classifier demo; no gloss, no provenance trail, no ISL engine here.
- **Daliaalkilani/Sign-Language-Translator**: a two-way translation app whose dataset
  pipeline **scrapes psl.org.pk** — the scraped Pakistan Sign Language material belongs to
  its source; the app's own licence does not transfer it. Do not use its data.
- **Modeling Intensification for Sign Language Generation** (Inan et al.): paper code for
  ASL generation research; no dataset suitable for lexicon or corpus use here.

## Lesson the ranking teaches

Of 15 listed repos, exactly **one** dataset is freely reusable (CC0 mocap), one is
ethically sourced at scale under research terms (Sem-Lex), and the rest are code, lists,
scrapes, or licence-less. That is the data bottleneck in miniature — and why this repo
registers and links instead of copying, and why its two complete packs are the constructed
systems whose communities published their documentation for exactly this kind of use.
