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

**Governing rule — layers by friction, never by speculation.** An
encoding layer is added only when a concrete case failed without it,
and the layer's documentation names that case. Handshapes became
first-class because ASL initialized signs and name signs could not be
written without them (see *Handshapes*); loci, scopes and role shift
exist because plain gloss demonstrably dropped grammar. A distinction
nobody has yet failed to express stays out, however real it is in the
linguistics literature: speculative completeness is how a readable
writing system turns into a transcription system nobody writes. The
core stays minimal; friction, encountered in real material, is the
only thing that grows it.

1. **Detail budget.** A marker is written only if it changes the meaning or
   a synthesis choice. Everything predictable is silent: the lexicon entry
   already knows the sign's canonical form.
2. **ID-gloss discipline.** Same sign, same gloss, lexicon-backed. A gloss
   is a stable label for a sign type, not a translation of the sentence.
   Without this, elevated gloss collapses into signed spoken language with
   decorations.
3. **Checkable structure.** Loci are bound variables, scopes must close,
   unknown glosses and unknown scopes are errors. The renderer refuses to
   invent a form. The one exception is explicit and opt-in: a known gap
   gloss may borrow a donor language's documented form for the same
   concept, written `^fb:<donor-code>` (see *Concept-keyed fallback*);
   without that marker, unknown is still an error.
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
- `IX(a)` — pointing that binds locus `a`. Loci are spatial: agreeing
  verbs travel between loci, and swapping loci reverses who does what to
  whom. `GIVE(a>b)` with an unbound locus is rejected. Two loci are
  reserved and always bound: `1` first person (the signer, at the body)
  and `2` second person (the addressee, in front) — `IX(1)`, `IX(2)`,
  `GIVE(1>2)` "I give you". There is deliberately no `IX(3)`: third
  person has no fixed place, it is whichever letter locus the discourse
  bound. (Legacy `s` for the signer canonicalises to `1`.)
- Person shorthand: a pack may codify written person glosses onto the
  reserved loci (`pointing_shorthands` in the engine). NGT writes `IK`
  for `IX(1)` and `JIJ` for `IX(2)` — person reference in NGT is
  pointing (Signbank lemma PT, no IK/JIJ lemmas), and the written
  shorthand keeps the person context the bare point drops. The gloss
  stays as written; the locus drives agreement, and the form resolves
  to the pointing entry. `IK(a)` is an error: the shorthand already
  fixes its locus.
- Locus placement, optional: `IX(a)^right-high-far`, `IX(b)^left-low-near`
  — written at binding time only when where the index points carries
  meaning (a high locus, a near/far demonstrative contrast, pointing at
  where something is). Axes `left|centre|right`, `high|low`, `near|far`
  (near/far relative to the signer); unspecified axes keep the letter's
  default slot (`a`/`b` left/right mid-forward, `c`/`d` higher-nearer,
  `e`/`f` lower-further), partial placements merge axis-wise, conflicts
  are errors — a locus cannot move mid-utterance. Person loci are fixed
  and take no placement. This is the detail budget applied to space:
  location is encodable, never obligatory.
- Named loci and signer quirks: `IX(god)^high^pointingup`. A locus may
  be named (`god`, `mother`) as well as lettered — the name carries
  who, placement carries where, and agreement/role shift use the name
  (`GIVE(1>god)`, `[rs:god …]`). A well-formed marker no pack codifies
  is a signer quirk: encoded exactly as written, flagged unofficial,
  carried through captions and timeline, and given no invented rendered
  form. That is the escape hatch that keeps the official inventory
  closed without forcing a signer's own way into it — and a quirk that
  keeps recurring across signers is precisely the friction that earns
  codification. Malformed markers and placement-word typos still error.
- Scopes bracket a span and carry non-manual grammar over it:
  `[? …]` yes/no question, `[wh …]` wh-question, `[topic …]`,
  `[neg …]` negation (headshake over the span), `[cond …]` conditional,
  `[rs:a …]` role shift into referent `a` (requires `a` bound),
  `[mouth:pt …]` mouthing in a named language.
- `lh:` / `rh:` — one-hand control; the other hand rests as buoy base.
  (BSL fingerspelling is two-handed, so `FS-…` rejects `lh:`/`rh:` there.)
- Movement markers: `^arc ^circle ^straight ^fast ^slow ^big ^small
  ^toward ^away`. Toward/away is depth movement in signing space.
- Concept fallback: `GAAN^fb:ase` — in an NGT (`dse`) line, the
  target gloss `GAAN` is a known gap (evidenced lemma, no documented
  form) and `^fb:ase` explicitly opts in to borrowing the ASL (`ase`)
  documented form for the same concept (`GO`, via
  `data/concepts.json`). See *Concept-keyed fallback* below.
- Handshape override: `^hs:<value>` — a preset name (`^hs:v`,
  `^hs:pinch`) or a manual-alphabet letter in the utterance's language
  (`^hs:a`). Overrides the lexicon entry's handshape for that token;
  unknown values are parse errors, never silently rendered. See
  *Handshapes* below.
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
| Loci & agreement | referent binding, verb path, person, optional placement | `IX(a)^right-high`, `GIVE(1>2)`, NGT `IK`/`JIJ` |
| Classifiers | class + path/manner, productively | `CL:VEHICLE(a>b)^slow` |
| Prosody/aspect | repetition, hold, tempo, emphasis | `WALK++`, `BOOK~` |
| Two hands | buoy + dominant hand, independence | `lh:HOLD ‖ …` |
| Handshape override | initialized sign / name-sign handshape, per gloss | `NAME-SIGN^hs:v` |
| Concept fallback | borrowed donor form for a known gap gloss, opt-in only | `GAAN^fb:ase` |
| Form deviation | variant, changed handshape/location only | `BOOK.2` (rare) |

Marker *semantics* are per-language. The inventory above is a starting set;
what a brow-raise scopes over, whether negation needs a manual sign, and
where a wh-sign sits are facts of each language, codified in its engine and
page — currently schematic defaults everywhere, labelled
`schematic-unvalidated`.

## Handshapes

Handshape is first-class, because sign languages are: initialized signs
and (in some languages) name signs are distinguished by handshape alone,
so a gloss that cannot carry one is incomplete.

**The model is per-finger, not a category list.** A handshape spec states
each finger (`extended`, `bent`, `curved`, `folded`, `touching`,
`crossed`), the thumb (`out`, `up`, `side`, `across`, `between`,
`touching`, `bent`, `tucked`, `under-two`, `under-three`) and `spread`.
The familiar categories — open, flat, bent, claw, curved, v, thumb,
point, pinch, fist — are presets over this model, not a closed
vocabulary: any composition the states allow is a legal spec. Specs are
validated on load; impossible combinations (a crossed ring finger, a
thumb `under-two` over unfolded fingers, spread with nothing raised)
are errors, never silently rendered.

**Where a handshape lives.** A lexicon entry may carry a `handshape`
field (a spec object, or a bare preset name) that applies to every pose
that does not state its own; a pose may carry `left_handshape` /
`right_handshape` specs directly. In the gloss line, `^hs:<value>`
overrides per token. Precedence: pose spec > `^hs:` > entry `handshape`
> pose category > entry default.

**Fingerspelling renders from the same model.** An engine's
`manual_alphabet` maps letters to specs (plus orientation and, where a
letter is movement-defined like ASL J and Z, a motion); `FS-…` then
expands letter by letter. ASL's one-handed alphabet is codified this way
(all 26 letters, schematic-unvalidated). Engines whose alphabet is a
different mechanism — BSL's is two-handed — keep an empty slot rather
than a faked one-handed version.

**Conventions are per-language, never core defaults.** The core format
only guarantees the mechanism: any gloss *can* carry a handshape. What a
handshape *means* for a class of signs is declared by the language pack.
The ASL pack declares `name_sign_convention: gloss+handshape` — in ASL,
name signs are conventionally (gloss, handshape) pairs, so an ASL
`NAME-SIGN…` gloss without a handshape (in the line or its entry) draws
a validator warning. Other engines do not inherit this: name signs in
other sign languages are not generally initial-based, and the format
must not pretend otherwise.

**Known limit:** a spec says nothing about palm orientation. Orientation
is a separate pose field today (0–360°), and the interaction — a spec
read at the wrong palm facing is a different sign — is a real gap, not
a solved one. See `gaps.md`.

## Concept-keyed fallback: borrowing across languages, never documenting

Some gloss labels are evidenced but their forms are not: NGT `GAAN`
(go) has no public exact lemma page in the production search, so
`lexicon/ngt.json` has no `GAAN` entry and must not gain an invented
one. (`VANDAAG` was this section's example until its production page
was read 2027-01-02 and it became a documented entry.) `data/concepts.json` (generated
by `tools/gen-concepts.py` from a curated table; 45 concepts over the
engine codes `ase`/`dse`/`lpsl`) links such gaps to documented forms for
the same concept in other languages, each form carrying its evidence and
a status of `documented` or `gap`. Multiple forms per language preserve
ambiguity (ASL `EAT-1`/`EAT-2`, `LIVE-1`/`LIVE-2`; NGT variant fields
stay in the entries).

The borrowing is written explicitly, per token, and is opt-in only:

```text
# lang: dse
HALLO GAAN^fb:ase
```

`^fb:<donor-code>` names the donor language by engine code. The rules:

- **Without `^fb:`, unknown still errors.** A gap gloss written bare, an
  unknown gloss, an unknown donor code, a donor with no documented form
  for the concept, or a gloss with no concept mapping at all are all
  errors, exactly as before. Nothing falls back silently.
- **Fallback is never documentation.** The borrowed form renders as the
  donor's form, marked fallback with a warning, in the donor's identity —
  never as the target language's sign. Documented counts do not move:
  NGT stays 92 documented however often `GAAN^fb:ase` is written. The
  gap stays visible as signer bait: an invitation to document the real
  form, after which the concept's status must change (the validator
  rejects a `gap` gloss that exists in the dictionary, and a
  `documented` gloss that does not).
- **Ambiguity is preserved, not resolved by borrowing.** Where the donor
  language lists several forms for a concept, the mapping keeps them
  all; a renderer choosing among them must say so, and the choice is a
  rendering decision, not evidence about the target language.
- **Labels are evidenced, never invented.** A gap gloss appears only
  where a lemma or sense is evidenced in our entries or learner log
  (currently two, both NGT: `GAAN`, `WERKEN`; `NACHT` and
  `VANDAAG` flipped to documented 2026-12-30 / 2027-01-02).
  Near neighbours stay distinct: `GAAN-NAAR` (go-to) is not plain
  `GAAN`, `AVOND` (evening) is not `NACHT`, and `MAKEN` — documented, with a werken sense — is a
  candidate for work, not proof that `WERKEN` is documented.

Fallback availability is therefore a separate axis from documentation:
a concept can be renderable-by-borrowing while remaining undocumented
in the target language, and the roadmap counts only the latter.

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
duration, schematic pose keyframes where a rig needs them, an optional
`handshape` (per-finger spec or preset name — see *Handshapes*), and
provenance — `full_form` (FSW/SLIPA, stored once), `source`, `signer`,
`validated`, `placeholder`, `variants`. Validation rejects unknown
shapes/contacts, impossible handshape specs and hands outside signing
space, and warns on placeholder, unvalidated or provenance-free entries
instead of letting them pass silently. An entry with `validated: true`
must name its signer and source; the validator enforces this.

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
