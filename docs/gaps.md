# What SignScore cannot do yet

The gaps, ranked by how much they block real use. Each entry says what is
missing, where the evidence came from, and what would close it. Nothing
here is a roadmap promise; several items are signer-governance decisions
before they are engineering tasks.

These gaps are published on purpose — *signer baiting*, adapted from
WikiTree's “cousin baiting” (leaving a genealogy profile visibly
incomplete so the cousins who can complete it trip over it): visibly
incomplete entries, left where the signers who can complete them will
find them. [docs/roadmap.md](roadmap.md) counts them per language.

## 1. No validated lexicon for any language

Every form in this repository is a placeholder. The format can check
structure, but it cannot say what HELLO looks like in BSL or how
`ENTENDER-NÃO` is actually signed in Libras — and it must not guess.
*Evidence:* the prototype's demo lexicon is labelled placeholder movement
in every frame; the ASL transcript's entries are `placeholder: true`.
*Closes with:* signer-authored or signer-validated entries, ~20–50 signs
first per language, chosen to test agreement, question, negation, topic
and role shift, with consent, provenance and comprehension testing
(signer comprehension, not gloss BLEU). BSL is the natural first lexicon
for the current test circle, LSFB second; neither is started.

## 2. Scope semantics are schematic, shared, and probably wrong per language

`[? …]`, `[neg …]`, `[topic …]` currently carry one shared set of
non-manual defaults for all six languages. Real languages differ: NGT is
nonmanual-dominant for negation (headshake alone can negate, spreading
over large spans), ASL topic and conditional share brow-raise with
different scope behaviour, Libras topic marking interacts with focus and
negation marking that follows it. A marker inventory without per-language
semantics is punctuation in search of a grammar.
*Evidence:* engine registry status `schematic-unvalidated` on every
language; grammar sources per language page.
*Closes with:* per-language codification from grammar/corpus sources,
checked with signers, recorded in the language pack with its source —
then, and only then, status `signer-validated`.

## 3. Non-lexical interaction has no token type

A shoulder-tap to get attention and a handshake to close are real,
meaningful moves in a signed conversation, and the format has nowhere to
put them: they are not glosses, not scopes, not markers on a sign.
*Evidence:* the transcribed ASL conversation opens with a shoulder-tap and
closes with a handshake; both had to be left out of the `.sgn` line
because the renderer refuses to invent forms.
*Closes with:* a designed interaction-token type (attention, greeting
contact, turn-yielding, backchannel) tested against corpus conversation,
not invented from one example.

## 4. Name-signs and fingerspelling resolution

Partly closed (2026-12-17). Handshape is now a per-finger model (see
`format.md`), so a name sign *can* be represented as (gloss, handshape):
the ASL pack declares exactly that convention (`name_sign_convention:
gloss+handshape` — an ASL particularity, not a core default), and both
Conversation-1 name signs now carry their observed handshapes
(`NAME-SIGN-A^hs:thumb`, `NAME-SIGN-B^hs:v`). ASL fingerspelling renders
letter by letter from per-finger letter specs, all 26 letters with
distinct signatures. What remains open:

- **Identity and consent.** The two name signs are still not identified
  as *whose* names they are, and a name sign is owned by a person and a
  community: recording the form is not permission to publish it.
- **Other alphabets.** The rig still cannot show FS-Ç in LGP or the
  two-handed BSL alphabet, where the non-dominant hand is the base and
  vowels touch its fingertips; those engines' alphabet slots are
  deliberately empty rather than faked. Movement-distinguished letters
  (LGP/Libras accented vowels, Libras letters distinguished by movement)
  have a motion slot in the model but no codified data.
- **Validation.** Every letter spec and name-sign handshape here is
  schematic-unvalidated; the ASL alphabet specs in particular were
  written from general knowledge, not checked against a signer or a
  cited chart.
*Evidence:* both name turns in the ASL transcript are unresolved as
identities at 640×360 — held signs that do not resolve to fingerspelling;
glossed `NAME-SIGN-A/B` with observed handshapes, not invented as names.
*Closes with:* name-sign identification with the bearers' consent, and
per-language fingerspelling letter lexicons, signer-checked.

## 5. Palm orientation and contact are marked, not modelled

Orientation in the prototype is finger direction only — there is no true
palm facing, though palm orientation is one of the five classic sign
parameters. Contact (`touch tap brush hold rub`) is annotated and
validated but not felt: nothing enforces that a touching hand meets the
body or the other hand.
*Evidence:* rig gap list in the prototype documentation; LGP's five
parameters include hand orientation explicitly.
*Closes with:* a palm-normal in the pose model and contact constraints in
the renderer, tested by minimal pairs a signer chooses.

## 6. Non-manuals are asserted, not measured

In transcription, brow and head non-manuals are inferred from question
structure, and mouthing is visible but unreadable at teaching-video
resolution. The format writes `[? …]` confidently over a span whose actual
brow behaviour nobody measured. Mouthing vs mouth gesture, gaze target
timing, and where a headshake starts and stops are all scope facts the
line currently takes on faith.
*Evidence:* the ASL transcript's confidence column; `HEARING` at medium
confidence because the circling movement is unclear in stills.
*Closes with:* annotation practice against corpus video (ELAN tiers for
brow/head/gaze/mouth), import/export so existing gloss tiers and
non-manual tiers meet in one line, and per-token confidence in the format
itself rather than in a side table.

## 7. Classifiers and free spatial description

`CL:VEHICLE(a>b)^slow` covers the common case. Productive classifier
constructions — two classifiers interacting, size-and-shape tracing,
handling vs entity vs body classifiers with independent paths — outrun a
gloss token quickly, and free spatial description (a room layout, a route)
has no honest gloss at all. This is the least gloss-friendly part of every
sign language here.
*Evidence:* classifier typologies in the NGT, ASL and Libras grammar
sources; Zwitserlood's NGT work shows classifying hand configurations are
both agreement markers and lexical roots, which one token type cannot say.
*Closes with:* corpus-driven design: annotate classifier passages from
Corpus NGT / Corpus LSFB / Corpus Libras (all openly licensed) and let the
constructions that actually occur shape the marker set. Fallback until
then: full form in the lexicon, or performance.

## 8. Aspect, plurals and agreement detail

Repetition (`WALK++`) is one aspectual device among many; distributive
plurals, reciprocal agreement, number incorporation and verb-class
differences (plain vs agreeing vs spatial verbs) have no markers yet, and
the languages differ in which of these are grammaticalised.
*Evidence:* verb-class descriptions for ASL and Libras; LGP plural by
repetition, two-handed redoubling or numeral incorporation.
*Closes with:* per-language grammar codification (gap 2) naming which
distinctions a marker must carry, tested on minimal pairs.

## 9. Glyph markers are untested as reading

The marker→glyph table is a design sketch. Whether a borrowed SignWriting
glyph reads instantly, reads oddly out of signbox context, or misleads
SignWriting users is unknown. Font coverage is solved (Noto Sans
SignWriting, OFL 1.1, all 672 assigned code points); legibility is not.
*Closes with:* reading-speed and comprehension tests with signers,
including SignWriting users, comparing plain gloss, ASCII markers and
glyph markers on the same lines.

## 10. Interchange with existing annotation

Corpora live in ELAN with ID-gloss tiers, LH/RH tiers, buoy and classifier
conventions (the *Digging into Signs* standard). SignScore has no
import/export yet, so every corpus example must be retyped by hand — the
exact re-annotation cost the format promises to avoid.
*Closes with:* ELAN import/export for gloss tiers, mapping scope brackets
to non-manual tiers, round-trip tested on an openly licensed corpus
extract (Corpus LSFB or Corpus NGT, both CC BY-NC-SA).

## 11. Concept fallback borrows forms; it does not close gaps

`data/concepts.json` maps 45 concepts across ASL (`ase`), NGT (`dse`)
and luka pona (`lpsl`) so a known gap gloss can borrow a donor
language's documented form — but only when the writer opts in per token
with `^fb:<donor-code>` (e.g. NGT `VANDAAG^fb:ase` borrows ASL
`TODAY`). Without the marker, unknown glosses still error; with it, the
rendered form is the donor's, marked fallback, and documented counts
(ASL 2,730, NGT 78, luka pona 143) do not move. The three
current gaps are all NGT: `VANDAAG` (today; `DAG` day is distinct),
`GAAN` (go; `GAAN-NAAR` go-to is distinct) and `WERKEN` (work;
`MAKEN` is documented with a werken sense but is not thereby the
documented citation form for work). `NACHT` (night) left this list
2026-12-30 when NACHT-A was read on production and its concept status
flipped to documented. Donor ambiguity is preserved in the mapping (ASL `EAT-1`/`EAT-2`,
`LIVE-1`/`LIVE-2`) rather than silently resolved.
*Evidence:* learner-log lemma searches (production pages not reached;
dev-server pages not used as form evidence) and entry sense lists.
*Closes with:* signer-authored or publicly sourced forms for the
remaining gap lemmas; documenting one forces its concept status from `gap` to
`documented` (validator-enforced). Until then fallback availability
must never be reported as documentation.

## Smaller known gaps

- Depth in the rig is a normalised schematic axis, not measured signing
  space; loci positions are conventional, not corpus-derived.
- Handshapes are now per-finger specs (the old categories survive as
  presets), but still schematic: a spec is not a language's handshape
  inventory, and it says nothing about palm orientation (gap 5), which
  interacts with handshape — the same spec at a different palm facing is
  a different sign. Signuno's complete root lexicon (3,211 roots,
  GPL-2.0 carve-out from relo-signuno, 2026-12-30) renders every
  entry, but handshape letters are rig-codified only where checked
  sources describe the shape (b, C); all other letters (incl. l, g, S)
  show a generic open hand flagged per entry, FSW symbol recorded,
  rather than a guessed shape. Signread round-trip over 24 roots:
  segmentation 24/24, motion-only recall@10 0/24 (167 pose signatures
  for 3,217 entries — same-location roots tie), oracle
  letter+location recall@1 12/24, @5 24/24.
- No representation yet for constructed action gradations between role
  shift and narration, or for gaze as a grammatical argument.
- Regional and register variation is named in lexicon `variants` but has
  no selection mechanism in an utterance.

## ASL-LEX import gaps (2026-12-30)

- **Orientation absent from source.** ASL-LEX codes handshape,
  location, movement, contact and repetition, but not palm/finger
  orientation; generated poses use neutral orientation and every
  imported entry flags it. Pose calibration against 3D-LEX
  (CC BY 4.0 mocap, vocabularies aligned to ASL-LEX) and audited
  StudioGalt (CC0) calibration done 2026-12-30 (below); audited
  subset turned out empty (0/2,735), unaudited motions labelled so.
- **Licence discrepancy open.** CC BY 4.0 (download page, OSF) vs
  CC BY-NC 4.0 (site footer, GitHub, compendium); stricter NC terms
  adopted, maintainer clarification still wanted (Joop's call to ask).
- **Documented-from-database ≠ validated.** 2,723 imported rows are
  researcher coding with Deaf-signer frequency/iconicity ratings;
  signer-validated stays 0.

## 3D-LEX calibration (2026-12-30)

Measured against 3D-LEX v1.0 Vicon body pose (Ranum et al. 2024,
CC BY 4.0, OSF osf.io/cv276; raw mocap cached outside the repo,
derived report only). Overlap: ASL 987 of 990 body-pose files match
our lexicon (982 usable; 3 missing markers, 2 no active segment);
NGT 51 files / 29 lemmas of our 72 documented entries. Agreement of
measured features with documented phonology (akvarelo
`tools/calibrate-3dlex.py`):

| channel | ASL (n=982) | NGT |
| --- | --- | --- |
| location (major vs measured anchor band) | 599/982 = 61% | 18/35 = 51% |
| handedness | 891/982 = 91% | 39/47 = 83% |
| contact | 720/982 = 73% | — |
| repetition | 548/982 = 56% | 0/25 documented-repeated detected |
| movement direction (render vs measured) | 48/183 = 26% | 7/15 = 47% documented vs measured |
| handshape | not measured (glove data ~15 GB deferred) | not measured |

Honest reading: location/handedness/contact in our schematic poses
are broadly right; movement direction is the weak channel (render
displacement is generic where the source gives no path detail), and
the repetition detector is insensitive to small taps. Schematic
poses stay placeholder/unvalidated; mocap keyframe extremes are
calibration evidence, not silent pose replacement.

Signread recall over the 982-sign ASL overlap (candidate pool all
2,723 ASL-LEX rows): motion-energy-style features only recall@1/5/10
= 2/10/14 (median rank 825); adding pose-layer observed features
(measured major location, two-handedness, contact — now accepted by
the akvarelo candidate scorer) = 5/24/41 (median 450); oracle
handshape (from ASL-LEX itself, not measured) = 82/288/401
(median 16). Handshape remains the bottleneck by an order of
magnitude; glove-data calibration is the named next step.

## StudioGalt calibration (2026-12-30)

Measured against the StudioGalt Sign Language Mocap Archive
(CC0, hearing signer — not a substitute for Deaf-led translation;
cite Studio Galt 2026, doi:10.5281/zenodo.24378054; JSON pose pack
cached outside the repo, derived report only). The audited subset
is empty: catalog shows **0 of 2,735 current motions audited**, so
this uses current unaudited motions and says so. Overlap with our
ASL-LEX lexicon: 299 glosses (archive covers A–E mostly), 270
usable, 29 no signing-space segment. Agreement with ASL-LEX
phonology / schematic render (akvarelo
`tools/calibrate-studiogalt.py`), same channels as 3D-LEX:

| channel | StudioGalt (n=270) | 3D-LEX (n=982) |
| --- | --- | --- |
| location (major vs median band) | 167/270 = 62% | 61% |
| handedness | 230/270 = 85% | 91% |
| contact (fingertip proxy) | 189/270 = 70% | 73% |
| repetition | 164/270 = 61% | 56% |
| movement direction (render vs measured) | 14/51 = 28% → 19/51 = 37% after fix | 26% |
| selected fingers exact / mean Jaccard | 46/270 = 17% / 0.52 | not measured |
| flexion open vs measured bend | 174/243 = 72% | not measured |

Direction fix landed from this: where ASL-LEX codes movement but
no second location, the generator's generic displacement was
down-right; measured direction for that subset is side 46% / down
25% (3D-LEX, n=76) and side 38% / down 14% (StudioGalt, n=21),
side movement toward the midline 31/35. Generic displacement is
now toward the midline; StudioGalt direction agreement rose
28% → 37%. Finger channels are measurable here (skeleton includes
fingers) but weak: selected-fingers exact only 17%, so measured
finger extension is a hint, not handshape recognition.

Signread recall over the 270-sign overlap (pool all 2,723 ASL-LEX
rows): baseline motion features recall@1/5/10 = 1/1/1 (median rank
1029); +observed location/handedness/contact = 1/2/6 (median 663);
+measured finger extension = 2/7/9 (median 496); oracle selected
fingers = 5/14/20 (median 173). Segmentation not evaluated:
archive motions are isolated signs, no continuous signing.
Schematic poses stay placeholder/unvalidated; hearing-signer mocap
is calibration evidence, never signer validation.
