# Documenting from video collections

The bottleneck is data, and data will arrive slowly, one collection at a
time. This is the intake path, so a collection found today can be worked
for months without re-deciding the rules each time — and without quietly
crossing a licence or consent line. It implements
[governance.md](governance.md); where the two seem to differ, governance
wins.

## The order of operations

1. **Register the collection before transcribing anything from it.**
   One entry in `data/collections.json`: language, name, URL, licence
   checked at the source (with the date checked), access terms, whether
   annotation already exists (gloss tiers, ELAN, subtitles — subtitles are
   a translation, not a transcript), and `allowed_use`, one of:
   - `reuse-with-credit` — an open licence permits copying data/video
     under its terms; the credit line travels into every output.
   - `annotate-in-place` — we may watch and write our own gloss lines
     about it, linking to timestamps; we do not copy or redistribute
     the video or its annotation.
   - `link-only` — reference and validation only (the BSL SignBank
     pattern: it can confirm a signer-authored entry, never fill one).
   - `ask-first` — licence unclear or silent. Treated as link-only until
     the owner answers. "Probably fine" is not a licence.
2. **One record per video** in `corpus/`, named
   `<lang>-<collection-slug>-<video-slug>.json` (see
   `corpus/_template.json`). The record links to the video; the video
   itself is committed only when `allowed_use` is `reuse-with-credit`
   *and* the licence permits redistribution *and* signer consent for
   redistribution is recorded. Default: no video in the repository.
3. **Transcribe in tiers, confidence per turn.** Gloss line in elevated
   gloss, translation, and per-turn confidence (`high | medium | low`)
   with what is unresolved named, exactly as in
   `examples/asl-conversation-1.md`. Non-manuals inferred from structure
   are labelled inferred, not measured. Interaction moves with no token
   yet (shoulder-tap, handshake) are recorded in the record's `gaps`,
   not dropped silently and not invented as glosses.
4. **Lexicon entries stay placeholders.** A gloss label observed in a
   video supports the label, never the form. Entries created from a
   collection carry `placeholder: true, validated: false`, the collection
   and timestamp as `source`, and the transcription confidence. Only a
   Deaf signer of that language, with consent recorded, graduates an
   entry to `validated: true` — watching more video does not.
5. **Queue by grammar value, not by volume.** Slow documentation should
   spend its hours where the format is being tested: agreement verbs and
   loci, question/negation/topic scope, role shift, classifiers,
   fingerspelling in the wild. A collection's `queue_note` says what it
   is good for; a thousand isolated citation signs teach less than fifty
   sentences with scope.

## What never happens

- No scraping or bulk download of a restricted collection, however easy
  the endpoint makes it. Access terms are part of the licence.
- No redistributing signer video on the strength of it being publicly
  viewable. Publicly viewable is not a licence, and consent to be watched
  is not consent to be copied into a dataset.
- No name-sign resolved by guessing from a channel name or description.
  `NAME-SIGN-A` with the gap recorded beats a confident invention.
- No entry, marker semantic or glyph choice promoted because the corpus
  got bigger. Promotion is a signer decision (governance), not a
  statistics threshold.

## Status values

A collection moves `candidate` → `registered` (licence checked, entry
complete) → `active` (records being written) → `exhausted` or `parked`,
with the reason in `queue_note`. `tools/validate.py` enforces the shape:
every collection states licence, access, `allowed_use` and the date the
licence was checked; every corpus record names its collection, language,
transcription status and gaps, and a record claiming the video is
redistributed must point at a `reuse-with-credit` collection.
