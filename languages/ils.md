# International Sign (IS)

- **ISO 639-3:** `ils` · aliases `international-sign`, `is`
- **Gloss labels:** English (in practice, the annotator's language varies)
- **Mouthing:** none codified
- **Fingerspelling:** no standardised manual alphabet — signers use their own language's
  alphabet; the engine's one-handed A–Z is a pragmatic default and is flagged as such.
- **Status:** engine `schematic-unvalidated`; lexicon **deliberately empty**
  (`lexicon/ils.json` says why in-file), 0 documented / 0 signer-validated.

## What this pack is (and is not)

International Sign is a **pidgin-like contact variety** used at international Deaf events,
with roots in the WFD's Gestuno work of the 1970s. It has no single standardised lexicon,
grammar or alphabet, and this pack does not invent one. The engine exists so that IS
material can be **registered, glossed and annotated** inside the same writing system —
with every convention marked schematic — not so that anyone can claim "the IS sign for X".

The honest substitute for a missing IS form is the concept-keyed fallback: all 45
concepts in `data/concepts.json` carry an `ils` **gap** form (English gloss label by
annotator convention, no IS form documented), so `HELLO^fb:ase` renders the borrowed
ASL form with a warning on every use, while bare `HELLO` errors naming the marker.
Borrowing never changes documented counts; documenting a real IS form per item
(provenance + licence) removes its fallback.

## Collections checked 2026-12-30 (licences at source)

| Collection | Size | Licence / access | Use here |
|---|---|---|---|
| STIL summary report IS translation (archive.org) | 19 chapter videos | CC BY-NC-ND 4.0 (item `licenseurl` re-verified 2026-12-30) | annotate in place; aggregate metrics only |
| Spreadthesign IS (European Sign Language Centre) | 718 word/sign pairs (Hamburg compendium) | proprietary; personal use only, research/commercial needs permission + licence | ask-first, link only |
| sematos IS | 440 signs, handshape-searchable | not stated (compendium: "information not available"; none found on sematos.eu) | ask-first (`contact@sematos.eu`) |
| Gestuno (BDA for WFD, 1975) | 1,470 signs, photographs | no open licence; Global Signbank `IS_WFD1975` encoding login-gated, licence blank | cite/annotate; 1975 forms, not current IS |
| Spread the sign Wikimedia donation | 119 files on Commons | per-file free licences (CC BY-SA family) | **no IS items**: prefixes are `csc`/`swl`/`bho`; the one unprefixed file is Swedish "hej" |

Registered in `data/collections.json` (`stil-is-translation`, `spreadthesign-is`,
`spreadthesign-wikimedia`, `sematos-is`, `gestuno-1975`, `ils-model-videos-joop`)
and `data/sources.json`. The Wikimedia finding matters: the often-cited "~119 donated
files" are not an IS corpus, so no per-item IS records could be registered from it.
Per-item annotation remains the only route in: a record needs the item, its licence,
and a gloss only where the item's own metadata states one.

## Signread observation: interpreted IS in place (2026-12-30)

`akvarelo tools/signread-ils.py` ran the mechanical reader on a 120 s slice
(start 37 s) of the STIL chapter "How multilingual is the internet?" (194.6 s),
downloaded to a cache outside the repos under CC BY-NC-ND for private analysis;
no frames/media committed or published, aggregate metrics only.

- **31 segments** (15.5/min), duration mean 3.52 s, median 2.50 s, max 15.40 s —
  continuous interpreting under-segments badly compared with citation-form
  dictionary video (SignDict DGS: 1.55 segments per single-sign video); long
  segments span whole clauses, so segment ≠ sign here.
- **218 unknowns** (7.0/segment): gloss, handshape, movement, non-manuals,
  locus, signer, form all unresolved per segment, as designed.
- Borrowed candidates (`--target-lang=ils`, ASL donor render lexicon) were
  proposed for **31/31 segments** (310 candidates), but top-1 is a near-constant
  rotation of `WHAT^fb:ase` / `HAVE^fb:ase` / `WEEKEND-2^fb:ase`: motion-energy
  features alone do not discriminate IS glosses. Candidates are an invitation
  list for a verifier, not a reading — the same handshape bottleneck measured
  in every other step, now on real interpreted IS.

## Draft asks (not sent — need Joop's approval)

- **Spreadthesign / European Sign Language Centre**: permission for link-only
  per-item IS records (word + entry link + licence line) and/or derived
  schematic poses under stated terms; 718 IS pairs is the largest IS video
  dictionary found, currently personal-use only.
- **sematos** (`contact@sematos.eu`): licence confirmation for the 440-sign IS
  dictionary (handshape field included), bulk/API access, derived poses under
  the same terms, videos linked not copied.

## Gaps

- Entire lexicon: entries may only be created per item, with video provenance and
  licence recorded, and stay `validated: false` until an IS-fluent signer checks them.
- Joop's archive.org ILS model videos: identifiers/per-item licences still pending.
- Scope semantics are shared schematic defaults; IS nonmanual practice varies by
  signer and region and is not codified anywhere this repo can cite.
- Signread on continuous IS needs sub-sign segmentation grain + a pose/handshape
  layer before borrowed candidates mean anything.
