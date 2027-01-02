# NGT — Nederlandse Gebarentaal (Dutch Sign Language)

- **ISO 639-3:** `dse` · alias `ngt`
- **Gloss labels:** Dutch (the SignBank also carries an English annotation
  gloss; the Dutch label is canonical here)
- **Mouthing:** Dutch
- **Fingerspelling:** one-handed, French tradition; charset A–Z. Corpus
  notation `#j-o-a-o` (hyphenated letters) is accepted alongside `FS-JOAO`.
  The documented letters `#A`–`#Z` (24 of 26) are codified in the engine.
  `#L` (page not public) and `#R` (gloss does not exist) are codified only
  as borrowed fallbacks -- the common French-tradition/ASL shapes (L index
  up + thumb out, R index+middle crossed), marked fallback, warning on
  use, never counted as documented NGT -- so `FS-` renders letter by
  letter including L/R until evidence confirms or replaces them.
- **Status:** engine `schematic-unvalidated` — structural facts codified,
  scope semantics are shared defaults, not NGT facts yet.

## Grammar features that stress the format

- **Negation is nonmanual-dominant.** NGT can negate with headshake alone,
  no manual negator required, and the headshake spreads over relatively
  large parts of the sentence (Oomen & Pfau 2017, corpus-based). That makes
  `[neg …]` scope a real grammatical claim in NGT — where the shake starts
  and stops is structure, not emphasis — and it is exactly what the
  schematic default does not know.
- **Classifiers are agreement and roots at once.** Classifying hand
  configurations in NGT function both as agreement markers on verbs of
  motion, location and existence, and as lexical roots in motivated signs
  (Zwitserlood). One `CL:` token type cannot yet say which job a hand
  configuration is doing.
- **Role shift** is marked by gaze shift plus head/body lean, and its
  presence interacts with complement structure in ways elicited judgements
  do not always confirm — corpus evidence first, marker semantics second.
- **Agreement and loci** follow the usual spatial pattern (pointing binds
  referents, agreeing verbs travel between loci), with the usual caveat
  that agreement marking is not obligatory on every verb class.
- **Person is pointing.** Signbank documents person reference under the
  PT lemma (chest point = ik/mij/mijn; variable-direction point =
  jij/hij/zij/…), with no separate IK/JIJ lemmas (learner check
  2026-12-22). SignScore writes `IK`/`JIJ` as shorthand for pointing at
  the reserved first/second-person loci `IX(1)`/`IX(2)`: the written
  form keeps the person context the bare point drops, without claiming
  IK/JIJ as Signbank lemmas.

## Sources (licence checked at source, 2026-12-17)

- **Corpus NGT** (Radboud University; MPI archive) — naturalistic video
  with gloss and translation annotation, openly accessible to researchers
  and the public. Licence: **CC BY-NC-SA 3.0 NL** on the data files.
  <https://www.mpi.nl/de/node/27270>
- **Global Signbank / NGT Signbank** (Radboud CLS, expanded with the
  University of Amsterdam from 2024) — lexical database of the annotated
  NGT corpora; Dutch ID-gloss plus English annotation gloss. Access is
  per-dataset, **login required, not public by default**; it does not
  presently serve as a public dictionary. Link and cite; do not bulk-copy.
  <https://signbank-vgt.cls.ru.nl/>
- **Oomen & Pfau (2017)**, "Signing NOT (or not)", *Linguistic Typology*
  21(1) — negation typology from corpus data. Journal article; cite.
  <https://pure.uva.nl/ws/files/22732824/Signing_NOT_or_not_.pdf>
- **Zwitserlood**, *Classifying hand configurations in Nederlandse
  Gebarentaal* (Utrecht dissertation) — classifier morphology.
  <https://dspace.library.uu.nl/bitstream/handle/1874/626/inhoud.htm;jsessionid=819B1ED489286ADCFC946F41F3E12AC9?sequence=22>
- **Digging into Signs** gloss annotation standard (BSL/NGT, 2015) —
  ID-gloss discipline, LH/RH tiers, buoys, pointing, classifiers.

## Can / cannot express yet

Can: gloss lines with Dutch labels, loci and agreement paths, scope
brackets, `#a-b` fingerspelling notation, `#A` letter glosses and digit
glosses, classifier tokens with path markers. Every documented entry
(92, 0 signer-validated) renders schematically in the playground signer
from a generated render lexicon derived from its documented candidate
description — display candidate only, ambiguity kept in the dictionary,
handshape class labels approximated onto the rig, never validated forms.
Cannot: validated forms, NGT negation scope behaviour, classifier
agreement-vs-root distinction, palm orientation, mouthing patterns.
Two evidenced lemmas have no documented form yet — `GAAN` (go;
`GAAN-NAAR` go-to is documented and distinct) and `WERKEN` (work;
`MAKEN` is documented with a werken sense, ordinary citation form
for work still open). `NACHT` (night, 2026-12-30) and `VANDAAG`
(today, 2027-01-02) were documented from production pages, closing
those gaps. The two remaining are recorded as `gap` forms in
`data/concepts.json` and render only by explicit donor borrowing
(`GAAN^fb:ase`), marked fallback with a warning, never counted as
documented NGT (92) — the same discipline as the `#L`/`#R` borrowed
alphabet fallbacks above. Bare `GAAN` without `^fb:` is still an
unknown-gloss error. The openly licensed Corpus
NGT is the natural first corpus to
annotate against — with its CC BY-NC-SA terms travelling with any extract.
