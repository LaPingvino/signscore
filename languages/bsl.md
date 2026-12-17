# BSL — British Sign Language

- **ISO 639-3:** `bfi` · alias `bsl`
- **Gloss labels:** English
- **Mouthing:** English (mouth patterns are part of BSL grammar, not
  borrowed decoration)
- **Fingerspelling:** **two-handed** — the non-dominant hand is the base,
  vowels touch its fingertips. `FS-…` therefore rejects `lh:`/`rh:`
  one-hand control in the engine.
- **Status:** engine `schematic-unvalidated`. BSL is the natural first
  validated lexicon for the current test circle; it is not started.

## Grammar features that stress the format

- **Two-handed fingerspelling** breaks the one-hand assumption most
  notation quietly makes: both hands are occupied, the base hand is a
  location, and letter forms are contacts. The format parses and times
  `FS-…`; it cannot yet show a single letter.
- **Verb classes:** plain, agreement (directional) and spatial/classifier
  verbs behave differently in space; the lexicon must record the class
  before agreement checking means anything.
- **Classifiers:** entity, handling and tracing/size-and-shape types,
  often two-handed with independent roles — the buoy hand is grammar here,
  which is why `lh:`/`rh:` and the `‖` independence marker exist.
- **Non-manuals:** brow-raise for yes/no questions and topics, brow-furrow
  for wh-questions, headshake for negation, plus mouth patterns that
  distinguish signs and carry adverbial meaning. Mouthing vs mouth gesture
  needs separate markers; currently only mouthing is named.
- **Regional variation** is substantial and documented in the corpus;
  variants are named in lexicon entries, never merged silently.

## Sources (licence checked at source, 2026-12-17)

- **BSL SignBank** (UCL DCAL) — dictionary and lexical database built from
  the BSL Corpus and the BSL/English Dictionary (Brien 1992); ID-glosses,
  variants, handshape/location search. Terms, in its own words:
  **non-commercial use only; not available for licensing or bulk
  redistribution; do not scrape without written permission.** Links to
  individual sign pages are permitted. This repository links and
  validates against it; it does not copy it.
  <https://bslsignbank.ucl.ac.uk/about/dictionary/>
- **BSL Corpus Project** (UCL and partners) — naturalistic usage and
  regional variation; portions open access, fuller access by
  registered-researcher request. <https://bslcorpusproject.org/projects/>
- **Sutton-Spence & Woll (1999)**, *The Linguistics of British Sign
  Language* (Cambridge University Press) — phonology, morphology, syntax,
  non-manuals and mouth patterns. Book; cite.
- **Digging into Signs** gloss annotation standard (BSL/NGT, 2015).

## Can / cannot express yet

Can: gloss lines with English labels, loci/agreement, scopes, two-handed
fingerspelling as a checked token, buoy-hand notation. Cannot: any
validated form (the lexicon file is deliberately empty of entries until a
signer authors them — SignBank labels are not ours to bulk-import),
fingerspelling letter forms, mouth-gesture markers, regional variant
selection in an utterance, BSL-specific scope semantics.
