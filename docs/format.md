# The SignScore format

Elevated gloss: one flowing line of ID-glosses that reads like written
language, with sparse markers for what gloss drops. Canonical storage is
plain text (ASCII gloss + marker names, with Unicode uppercase where a
language's gloss labels need it, e.g. Libras `ENTENDER-NÃO`). SignWriting
glyphs are a rendering of the markers, never the storage.

## What kind of thing this is

A **writing system** — elevated gloss as orthography. Not a phonetic
transcription: SLIPA/HamNoSys-style detail is real and useful, but it
belongs in lexicon entries (a sign's canonical form, stated once), not in
every sentence a person has to read. And not pure gloss: plain gloss drops
loci, agreement direction, non-manual scope and role shift — the grammar
itself — so the format adds back a closed inventory of short markers for
exactly those, written only when they change meaning or a synthesis choice.

That choice is what makes the format the **intermediate representation of
a VTT/TTV pipeline** (video-to-text / text-to-video). Recognition outputs
SignScore text; synthesis consumes the same text; humans read and correct
it in between with ordinary text tools; LLMs can transcribe, translate and
proofread it because it is text all the way down. One artefact, every
endpoint, corrections as diffs.

Per language, a **pack** adapts the core: gloss-label language and
conventions, pointing gloss (ASL `IX`, luka pona `NI`), scope semantics
(luka pona overrides the `[? …]` nonmanuals — its documented yes/no marking
is brow-furrow + head tilt, not brow-raise), manual alphabet (Signuno's is
deliberately motionless), classifier inventory (luka pona's nine
handshapes). The core syntax — gloss line, loci as bound variables, scopes,
pauses, repetition — does not change. The two constructed-system packs
(`lpsl`, `sgnu`) are complete worked proofs of this adaptation; see their
language pages.

## Principles

1. **Detail budget.** A marker is written only if it changes the meaning or
   a synthesis choice. Everything predictable is silent: the lexicon entry
   already knows the sign's canonical form.
2. **ID-gloss discipline.** Same sign, same gloss, lexicon-backed. A gloss
   is a stable label for a sign type, not a translation of the sentence.
   Without this, elevated gloss collapses into signed spoken language with
   decorations.
3. **Checkable structure.** Loci are bound variables, scopes must close,
   unknown glosses and unknown scopes are errors. The renderer refuses to
   invent a form.
4. **Three density levels, same text.** Plain gloss (markers hidden;
   stripping markers must always yield valid gloss) · gloss + grammar
   markers (the default reading form) · full form (complete SignWriting
   signbox stored as FSW, or SLIPA) only in the lexicon entry, for a new
   sign, a variant or a minimal pair.

## Surface syntax

```text
# lang: bsl
rh:HELLO IX(b) [? IX(a) GIVE(a>b)^arc BOOK~ ] | THANK-YOU
```

- `GLOSS` — ID-gloss. Hyphenated compounds (`THANK-YOU`, `ENTENDER-NÃO`)
  are one sign. Classifier glosses: `CL:VEHICLE(a>b)`.
- `IX(a)` — pointing that binds locus `a`; `s` is the signer. Loci are
  spatial: agreeing verbs travel between loci, and swapping loci reverses
  who does what to whom. `GIVE(a>b)` with an unbound locus is rejected.
- Scopes bracket a span and carry non-manual grammar over it:
  `[? …]` yes/no question, `[wh …]` wh-question, `[topic …]`,
  `[neg …]` negation (headshake over the span), `[cond …]` conditional,
  `[rs:a …]` role shift into referent `a` (requires `a` bound),
  `[mouth:pt …]` mouthing in a named language.
- `lh:` / `rh:` — one-hand control; the other hand rests as buoy base.
  (BSL fingerspelling is two-handed, so `FS-…` rejects `lh:`/`rh:` there.)
- Movement markers: `^arc ^circle ^straight ^fast ^slow ^big ^small
  ^toward ^away`. Toward/away is depth movement in signing space.
- `WALK++` repetition, `BOOK~` hold, `|` / `||` pauses.
- Fingerspelling: `FS-LISBOA`, charset-checked per language (`FS-Ç` is
  LGP/Libras and a charset error in ASL). Corpus notations are accepted
  where codified: NGT `#j-o-a-o`, ASL `#BACK` as the loan sign
  `LOAN-BACK`, distinct from `FS-BACK`.

## Marker inventory (closed, dozens not hundreds)

| Family | Carries | Example (storage) |
|---|---|---|
| Non-manual scope | question, topic, negation, conditional | `[? … ]`, `[neg … ]`, `[topic … ]` |
| Face/gaze | brow, gaze target, mouthing vs mouth gesture | `gaze:b`, `[mouth:pt … ]` |
| Head/torso | shake, nod, tilt, lean, role shift | `[rs:a … ]` |
| Loci & agreement | referent binding, verb path direction | `IX(a)`, `GIVE(a>b)` |
| Classifiers | class + path/manner, productively | `CL:VEHICLE(a>b)^slow` |
| Prosody/aspect | repetition, hold, tempo, emphasis | `WALK++`, `BOOK~` |
| Two hands | buoy + dominant hand, independence | `lh:HOLD ‖ …` |
| Form deviation | variant, changed handshape/location only | `BOOK.2` (rare) |

Marker *semantics* are per-language. The inventory above is a starting set;
what a brow-raise scopes over, whether negation needs a manual sign, and
where a wh-sign sits are facts of each language, codified in its engine and
page — currently schematic defaults everywhere, labelled
`schematic-unvalidated`.

## SignWriting and Unicode: glyphs as markers, FSW as full form

Sutton SignWriting has an official Unicode block, U+1D800–U+1DAAF
(Unicode 8, 2015; ISO 15924 script code `sgnw`), encoding symbol bases plus
fill modifiers (U+1DA9B–U+1DA9F) and rotation modifiers (U+1DAA1–U+1DAAF).
But a SignWriting sign is a two-dimensional cluster — symbols at coordinates
in a signbox — and the Unicode block carries no coordinates. Plain Unicode
text therefore cannot compose a sign; it needs a markup/rendering layer,
like music notation.

What the SignWriting community actually exchanges is Formal SignWriting in
ASCII (FSW, stable since 2012): a temporal prefix plus a spatial signbox
with coordinates. Its Unicode twin SWU is experimental, not part of the
Unicode standard — it overwrites the official block's meanings and uses
unassigned plane 4 — and must never be an interchange format here.

So SignScore borrows the part that fits: **glyphs as inline markers**. A
face glyph for brow-raise, a head glyph for shake, an arrow for path —
closer to punctuation and diacritics than to markup, visually separate from
the gloss channel, ignorable when skimming (the furigana trick). The rules:

- Canonical storage stays text: gloss + marker names. Diffable, greppable,
  keyboard-typeable, no font dependency.
- Glyphs render from a fixed marker→glyph table using official block
  symbols only, composited on a head circle where needed, in a covering
  font (Noto Sans SignWriting covers all 672 assigned code points of the
  block; SIL Open Font License 1.1). Fill/rotation modifiers are combining
  marks: shown alone they print as labelled badges, so a marker glyph is
  always a base symbol, with modifiers applied to it.
- Full form in the lexicon is stored as FSW and rendered to a signbox by
  existing Sutton tools.
- Round-trip: gloss+markers ⇄ rendered line is lossless; rendered glyphs
  copied as plain text degrade to gloss, never to garbage code points.
  Screen readers read marker names, never glyph code points.

Which glyph reads instantly as "brow-raise" is a design act, not a lookup,
and borrowing glyphs out of signbox context may read oddly to SignWriting
users. Glyph choice needs signer testing, with SignWriting users inside the
governance, not outside it. Until that testing exists, the ASCII marker
form is the honest default and glyph display is an experiment.

## Lexicon entries

JSON, one file per language (see `lexicon/`). Each entry: ID-gloss,
duration, schematic pose keyframes where a rig needs them, and provenance —
`full_form` (FSW/SLIPA, stored once), `source`, `signer`, `validated`,
`placeholder`, `variants`. Validation rejects unknown shapes/contacts and
hands outside signing space, and warns on placeholder, unvalidated or
provenance-free entries instead of letting them pass silently. An entry
with `validated: true` must name its signer and source; the validator
enforces this.

## Engines

Elevated gloss is one surface syntax, not one language. Each language has a
codified engine (`data/languages.json`): ISO 639-3 code and aliases,
gloss-label language, mouthing languages, fingerspelling
handedness/charset/rate, notation conventions, marker set and scope
semantics. Rules the engines enforce: unknown language is an error (codify
it, don't guess it); lexicon language must match utterance language,
alias-aware (`bsl` = `bfi`), because gloss labels are per-language;
unexpected mouthing language warns. A language pack merges over the
built-in engine and states only what it codifies differently — that is
where signer-checked per-language non-manual semantics go, flipping status
to `signer-validated` only when actually checked.
