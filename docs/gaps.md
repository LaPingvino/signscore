# What SignScore cannot do yet

The gaps, ranked by how much they block real use. Each entry says what is
missing, where the evidence came from, and what would close it. Nothing
here is a roadmap promise; several items are signer-governance decisions
before they are engineering tasks.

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

Name-signs are lexical items owned by a person and a community; a format
that can only write `NAME-SIGN-A` has a slot, not a representation. And
fingerspelling parses and times correctly but has no letter forms: the
rig cannot yet show FS-Ç in LGP or the two-handed BSL alphabet, where the
non-dominant hand is the base and vowels touch its fingertips.
*Evidence:* both name turns in the ASL transcript are unresolved at
640×360 — held signs that do not resolve to fingerspelling; glossed
`NAME-SIGN-A/B`, not invented as names. Fingerspelling letter forms are a
known rig gap in every engine.
*Closes with:* a name-sign entry type (form recorded once, with the
bearer's consent, like a lexicon entry) and per-language fingerspelling
letter lexicons, signer-checked, including movement-distinguished letters
(LGP/Libras accented vowels, Libras letters distinguished by movement).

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

## Smaller known gaps

- Depth in the rig is a normalised schematic axis, not measured signing
  space; loci positions are conventional, not corpus-derived.
- Handshapes are schematic categories (`open flat bent claw curved v thumb
  point pinch fist`), not a language's handshape inventory.
- No representation yet for constructed action gradations between role
  shift and narration, or for gaze as a grammatical argument.
- Regional and register variation is named in lexicon `variants` but has
  no selection mechanism in an utterance.
