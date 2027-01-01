# Roadmap — the gaps, counted

*Signer baiting* is this project's contribution strategy. The term is
adapted from **“cousin baiting”**, used in the WikiTree genealogy
community for leaving a profile visibly incomplete so the cousins who
can complete it find and fill it. Signer baiting: leaving entries
visibly incomplete, in public, where the signers who can complete them
will trip over them. The gaps below are not hidden behind polish; they
are the bait, each one is named, counted, and framed as an invitation.

Completeness per language, counted from `lexicon/*.json` on
2026-12-30 (the playground at
<https://lapingvino.github.io/signscore/> shows the same counters live):

| Language | Documented | Signer-validated | Placeholder forms | Missing, in one line |
|---|---|---|---|---|
| luka pona (LPSL) | 143 | 0 | 143 | validation; complete small language, all 143 render schematically |
| ASL | 2,730 | 0 | 2,730 | signer validation; orientation (absent from ASL-LEX); name-sign identities |
| Signuno | 3,217 | 0 | 3,217 | handshape letters rig-codified only b/C (incl. l, g, S generic+flagged); superior signs not implemented |
| Libras | 4 | 0 | 4 | almost everything |
| LGP | 3 | 0 | 3 | almost everything (sources are ask-first) |
| NGT | 90 | 0 | 90 | fingerspelling #L not public and #R gloss does not exist (borrowed fallbacks render with a warning, not documented), self-introduction pattern, most of the dictionary |
| BSL | 0 | 0 | 0 | the entire lexicon — signer authorship pending |
| LSFB | 0 | 0 | 0 | the entire lexicon — signer authorship pending |
| International Sign | 0 | 0 | 0 | deliberately empty: no standardised lexicon, no importable open dictionary (Spreadthesign 718 proprietary, sematos 440 licence unstated, Gestuno 1975 unlicensed, Signbank IS gated, Wikimedia donation holds no IS files); 45 borrowed ASL fallbacks via ^fb:ase, per-item annotation only |
| DGS | 4,754 | 0 | 4,754 | video-link documentation only (SignDict crowdsourced, no phonology; neutral placeholder poses, watch linked video); 672 entries word-only, no current video |
| STS | 0 | 0 | 0 | dictionary publishes 21,690 signs but no bulk/API and no licence stated at source (compendium lists CC BY-NC-SA, unconfirmed) — ask-first, ask drafted not sent |

Totals: **10,941 documented entries, 0 signer-validated, 4 deliberately
empty lexica (BSL, LSFB, STS, IS).** Concept-keyed fallback (`data/concepts.json`, 45
concepts over `ase`/`dse`/`lpsl`/`gsg`/`ils`: 49 ASL + 39 NGT + 23 luka pona
+ 42 DGS documented forms mapped, plus 3 NGT gap forms — `VANDAAG`,
`GAAN`, `WERKEN` (`NACHT` documented 2026-12-30, gap closed) — and all 45 concepts as IS gaps borrowing via `^fb:ase`) does not change any count above: borrowing a donor
form via explicit `^fb:<donor-code>` opt-in is a gap/invitation, never
documentation (see `format.md`). Fallback availability is reported
separately from documented entries, so a renderable-by-borrowing gap
still counts as missing. Counts split by provenance, so a database
import does
not swamp the living-documentation story: ASL's 2,730 = 16
transcript/learner entries + 2,723 ASL-LEX 2.0 database rows
documented-from-database (9 gloss collisions merged as candidates,
so 2,714 new entries); Signuno's 3,217 = 3,211 roots documented-from-GPL-source
(reta-lernejo/relo-signuno, GPL-2.0 carve-out, complete root
lexicon imported 2026-12-30) + 6 derived sample forms; DGS's 4,754 = SignDict API import documented-from-database
(video-link only, per-video CC licences mostly BY-NC-SA 3.0 DE,
NC-SA carve-out, videos linked never copied/hotlinked); every
other language is learner/per-sign documentation. ASL-LEX credit: Sehyr et al. (2021), Caselli et al.
(2017); CC BY-NC 4.0 adopted (download page/OSF say CC BY 4.0, site
footer/GitHub say CC BY-NC — stricter terms govern until resolved);
reference videos © ASL-LEX.org, link-only. Every documented ASL
entry renders schematically in the playground signer from a
generated lexicon; orientation is absent from the source and flagged
per entry. Every engine's scope semantics are
`schematic-unvalidated`. The ASL manual alphabet is codified (26/26
letters) and NGT's alphabet is codified 24 documented + 2 borrowed
fallbacks / 26 (`#L` not public, `#R` does not exist; L/R use the
common French-tradition/ASL shapes, marked fallback and warning on
use, not documented NGT); every documented
NGT entry renders schematically in the playground signer from a
generated display-candidate lexicon. 3D-LEX calibration
(2026-12-30, CC BY 4.0 mocap, Ranum et al. 2024): measured
location/handedness/contact agree 61%/91%/73% on 982 ASL signs,
movement direction only 26%; signread recall@10 14 -> 41 with
pose-layer observed features, oracle-handshape bound 401
(gaps.md has the full table). StudioGalt calibration (2026-12-30,
CC0 hearing-signer mocap, audited 0/2,735 so unaudited labelled):
location 62%, handedness 85%, contact 70%, selected fingers exact
17%; generic movement displacement fixed toward midline, direction
agreement 28% -> 37%; signread recall@10 1 -> 6 observed -> 9 with
measured finger extension (n=270). Every other language's alphabet
is an empty slot — BSL's two-handed alphabet in particular is a
different mechanism and will not be faked with one-handed shapes.

STS check (2026-12-30): dictionary import blocked — no bulk/API offered,
no licence stated at source, Hamburg compendium's CC BY-NC-SA 4.0
unconfirmed; registered ask-first with a drafted maintainer ask
(languages/sts.md, not sent). Synthetic signread transfer test
(ASL-calibrated matcher, STS-shaped observations): recall@10 native
2595/2723 (95.3%) -> coarse transfer 369 (13.6%) -> +handshape-family
mapping 1869 (68.6%); the label-mapping table is the first import task.

## What would close the gaps

- **Signer-authored or signer-validated entries**, ~20–50 signs first
  per language, chosen to test agreement, question, negation, topic
  and role shift — with consent and provenance recorded per entry.
  BSL first (the test circle's strongest sign language), LSFB second.
- **Per-language scope semantics** codified from grammar/corpus
  sources and checked with signers, replacing the shared schematic
  defaults (see `gaps.md` §2).
- **Poses for documented entries** — luka pona is complete: all 143
  documented entries render schematically (generated poses from the
  CC BY-SA dictionary descriptions; JELO/SELI/SOKO/KU/PU flagged
  form-undocumented). Signread round-trip on 24 rendered signs:
  segmentation 24/24 after the hold/small-motion fallback fix,
  candidate recall@10 7/24 — motion energy cannot see handshape, so
  candidates narrow, never recognise. Signuno round-trip (2026-12-30,
  24 rendered roots over the complete 3,217-entry GPL lexicon):
  segmentation 24/24, motion-only recall@10 0/24 — constructed
  regularity does not help when the discriminating channel is the
  handshape letter (167 distinct pose signatures for 3,217 entries;
  same-location roots tie exactly). With verifier-observed
  letter+location (oracle bound, new signread
  --observed-handshape/--observed-location): recall@1 12/24,
  recall@5 24/24. Synthetic proof framing throughout.
- **Palm orientation** as an encoding layer: same handshape, different
  palm facing, different sign — the rig cannot distinguish them yet.
  (Layers are added by friction, never by speculation: this one has a
  concrete failure behind it, as handshapes did before it.)
- **The three remaining NGT concept gaps** (`VANDAAG`, `GAAN`,
  `WERKEN`): evidenced labels with no public production form reached.
  Each is renderable only by explicit donor borrowing (`^fb:ase` etc.)
  until a signer or a public source documents the real form, at which
  point the concept status flips from `gap` to `documented` — the
  validator enforces the flip (`NACHT` flipped exactly this way on
  2026-12-30 when NACHT-A was read on production). `GAAN-NAAR` (go-to),
  `DAG` (day) and `MAKEN` (make, werken sense) are documented
  neighbours, not substitutes.
- **An interaction-token type** for non-lexical moves — the
  shoulder-tap and handshake in the ASL Conversation-1 transcript have
  no token yet (`gaps.md` §3).

## How to contribute

Author or validate an entry: a gloss, its form (video reference,
SignWriting FSW, or a per-finger handshape spec), your provenance, and
your consent for it to be published under the terms in
`LICENSING.md`. Training data and derivatives stay carved out of the
free licence; dictionaries keep their source terms. The deliberately
empty lexica (`lexicon/bsl.json`, `lexicon/lsfb.json`, `lexicon/sts.json`, `lexicon/ils.json`) say why they
are empty, in the file, where a contributor will trip over them.

## The mechanical reader (VTT pipeline)

Documentation cannot depend on a human or an LLM watching whole
videos frame by frame — that is the token-economy bottleneck this
project started from. The pipeline is staged so each stage only does
what it is good at:

1. **Mechanical reader** — `akvarelo signread <video> <outdir>`
   (built 2026-12-17). Deterministic, no ML: ffmpeg frame sampling,
   motion-energy segmentation (rest vs activity + valley splits
   inside activity), sharpest still per segment, motion-centroid
   crops, and a verification package: `manifest.json` + labelled
   contact sheet. The manifest + sheet are the whole input for the
   next stage — not the raw video. On the 36.7 s Conversation-1
   test: 367 sampled frames became 16 stills; a verifying LLM sees
   ~16 images instead of ~1,100 video frames, roughly a 20–70×
   reduction in frames-to-look-at, and the segments carry the
   timestamps to re-open the video only where a still is ambiguous.
2. **Rough gloss draft** — a verifying LLM fills each segment's
   draft fields (gloss, handshape, movement, non-manuals, locus,
   signer) from the stills/crops. Small verifications on a rough
   mechanical draft, not open-ended video watching.
3. **Signer validation** — nothing ships on an LLM's say-so; a
   signer resolves the `form` unknown before a gloss enters a
   lexicon.

**The unknowns mechanism is the reliability design.** Every segment
in the manifest carries an explicit `unknowns` list: what the
machine could not determine, each item addressed to the stage that
resolves it (`llm_verification` → `signer_validation`). Unknowns are
counted per video in `unknowns_summary` (by field, by stage) and
only ever shrink as stages resolve them — they are never silently
filled. A manifest with 113 unknowns that comes back with 40 is a
measured improvement; a manifest that comes back with none filled
but the count unchanged is a stage that did no work. First run:
Conversation-1 → 16 segments, 113 unknowns (97 LLM, 16 signer).

**Pose layer: built 2026-12-30.** `akvarelo signread --pose` runs
MediaPipe 0.10.21 Hands+Pose (Apache-2.0, own venv, strictly
optional — signread works without it) via akvarelo
`tools/signread-pose.py`: per-segment `keypoints-NNN.json`
(21/hand + 33 pose landmarks), handshape family from
selected-finger pattern, major/minor location anchors,
two-handedness, contact, movement direction — fed into the
candidate scorer and the unknowns list (handshape/movement
resolve only at family/direction level, with confidence).
Measured motion-only vs pose (`tools/signread-pose-eval.py`):
SignDict same-gloss retrieval @1 3→5, @5 4→8, @10 8→14 of 36;
Conversation-1 unknowns 113→82; STIL IS slice 218→156. Synthetic
avatar mostly invisible to MediaPipe (trained on real hands) —
pose is a real-video layer, round-trip recall unchanged/worse.
Next bottleneck stays exact handshape/orientation and signer
validation.

**The bridge (architecture sketch, not a product).** The same
package format is what a browser extension would move: a page video
→ the extension captures stills/runs locally (signread's job, in
WASM) → the package goes to the user's *own* LLM, whichever they
already use → the LLM returns an elevated-gloss line → the akvarelo
WASM signer renders the reply as video. Two-way sign translation
bolted onto LLMs people already have, with the writing system as the
interchange. Honest gaps: extension permissions for page video,
latency (this is near-time, not real-time), no recognition claim
beyond the staged pipeline above, and signer validation remains a
human step the bridge cannot shortcut.

First-slice honesty (Conversation-1, vs the verified transcript):
14 segments in the signing region against 24 lexical signs + 2
interaction moves; 25/26 sign onsets covered; turns both merge
(one segment ≈ 6 signs) and split; 2 segments are title-card
artefacts the LLM stage must discard; still-picking can land on
the wrong side of a hard cut. The grain improves as the pose layer
and valley tuning improve — the unknowns count is how we'll know.
