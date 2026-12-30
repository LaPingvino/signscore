# SignScore — sign languages in elevated gloss

Documentation, dictionary scaffolding and grammar notes for writing sign
languages as **elevated gloss**: one flowing line of ID-glosses, with sparse
markers for the grammar gloss alone drops (non-manual scope, loci and
agreement, role shift, classifiers, mouthing, prosody). Full sign form lives
once, in the lexicon entry — never spelled out per sentence.

```text
# lang: asl
HELLO IX(b) || [? HOW IX(b) ] || [rs:b FINE NAME IX(1) ]
```

## Why

Gloss is what annotators, corpora and learners already produce, but plain
gloss loses exactly the grammar that makes a signed sentence mean what it
means: where referents sit in space, which way an agreeing verb travels,
what span a headshake or brow-raise covers, whose perspective is being
signed. A full phonetic notation (HamNoSys, complete SignWriting signboxes)
keeps everything and reads like code — too much detail for a reader, and too
much detail for a text-to-video model to use well. SignScore takes the
middle path: gloss that reads like written language, plus a closed inventory
of short markers, written only when they change the meaning or a synthesis
choice. Defaults stay silent; the lexicon knows the canonical form.

That makes the same line usable for study, for corpus annotation, for
sign-to-text correction, and as a sparse, checkable target for synthesis.
Loci are variables: `IX(a)` binds locus `a`, and `GIVE(a>b)` is an error if
either locus was never introduced. Structure the format can check is
structure a transcriber does not have to remember.

## A writing system, and the pipeline it makes possible

SignScore's core is a **writing system**: elevated gloss as *orthography*.
It is not a phonetic transcription (not SLIPA/HamNoSys-style — phonetic
detail lives in lexicon entries, where it belongs) and not pure gloss either
(plain gloss drops the grammar; the markers put back exactly the grammar
that changes meaning, and nothing else).

The writing system is the core necessity for a working **VTT/TTV pipeline**
(video-to-text / text-to-video): it is the **stable, editable intermediate
representation both directions pass through**. Recognition outputs it;
synthesis consumes it; a human can read a line, spot the wrong locus, and
correct it with a text editor. Because it is plain text, every endpoint —
recogniser, synthesiser, corpus tool, and LLM assistants that transcribe,
translate and correct — works on the same artefact, and every correction is
a diff someone can review. No intermediate that only a model can read can
do that job.

The core stays the same for every language. What changes is a **language
pack**: gloss conventions and label language, the pointing gloss, scope
(non-manual) semantics, the manual alphabet, classifier inventory. Two
packs in this repo are **complete showcase exemplars** — luka pona
(`lpsl`) and Signuno (`sgnu`), constructed/auxiliary systems whose
communities documented them openly, so their packs can be finished without
inventing a single form (see their language pages). They exist to prove
the adaptation mechanism and to invite the same for other languages —
whose packs, deliberately, wait for their own communities: the BSL and
LSFB lexica here are empty on purpose, gated on signer authorship.

## Try it — the playground

The engines, the writing system and these dictionaries run in your
browser at **<https://lapingvino.github.io/signscore/>** (the akvarelo
sign core compiled to WebAssembly; source in
[LaPingvino/akvarelo](https://github.com/LaPingvino/akvarelo)). Pick a
language, edit the gloss line, look entries up — and notice what is
missing. The landing page signs an NGT sample by itself, shows the
documented counts per language with their sources credited, and
every dictionary entry shows its provenance and licence. If the
default signer is hard to read, pick another signer style (high
contrast, big hands, silhouette, line figure, night, robot — styles
that differ where reading differs: hand size, contrast, silhouette,
skeleton); style is presentation only and never changes the gloss
or the form. Hands are a hybrid: a contoured silhouette (palm +
extended/folded finger mass, real webbing) with solid filled
long-U digits drawn over it where thumb/finger placement carries
the contrast, padded palm volume (knuckle ridge,
thenar/hypothenar, wrist into the sleeve) — finger count and
thumb placement read at signing size, no internal line work, no
detached oval fingers. That is deliberate:

**Signer baiting.** Adapted from “cousin baiting” in the WikiTree
genealogy community — leaving a profile visibly incomplete so the
cousins who can complete it trip over it — this project leaves its
entries visibly incomplete, in public, where the signers who can
complete them will find them. The counted gaps live in
[docs/roadmap.md](docs/roadmap.md); the playground shows the same
counters per language. Incompleteness here is an invitation, not an
embarrassment.

## Licensing in one paragraph

The format, docs and tools are as free as possible; **training data is
carved out** — video collections, corpus records, and lexica drawn from
restricted sources keep their own source licences, and so does any work
derived from them. The project may learn from restricted data internally
without publishing it; only derived documentation and format knowledge goes
public. Full policy: [LICENSING.md](LICENSING.md).

## Status — read this first

**Schematic and unvalidated.** No lexical sign form in this repository is
claimed for any language. Gloss labels appear only where a cited source
supports the label; every form field is `placeholder` / `validated: false`
unless a Deaf signer authored or validated it, with consent and provenance
recorded. Scope (non-manual) semantics are shared schematic defaults, not
per-language facts: brow grammar is not universal, and each language's
marker semantics must be codified with signers and grammar sources before
anyone relies on them.

Deaf-signer governance is a requirement, not a finishing touch. Decisions
about a language's lexicon, marker semantics and glyph choices belong to
that language's Deaf community and its researchers; this repository is
scaffolding for that work, and a study aid that says plainly what it does
not yet know.

## Languages

| Language | ISO 639-3 | Gloss labels in | Fingerspelling | Page |
|---|---|---|---|---|
| NGT — Nederlandse Gebarentaal | `dse` | Dutch | one-handed | [languages/ngt.md](languages/ngt.md) |
| ASL — American Sign Language | `ase` | English | one-handed | [languages/asl.md](languages/asl.md) |
| BSL — British Sign Language | `bfi` | English | **two-handed** | [languages/bsl.md](languages/bsl.md) |
| LGP — Língua Gestual Portuguesa | `psr` | Portuguese | one-handed, Ç + accents | [languages/lgp.md](languages/lgp.md) |
| Libras — Língua Brasileira de Sinais | `bzs` | Portuguese | one-handed, Ç + accents | [languages/libras.md](languages/libras.md) |
| LSFB — Langue des signes de Belgique francophone | `sfb` | French | one-handed | [languages/lsfb.md](languages/lsfb.md) |
| International Sign | `ils` | English | no standard alphabet | [languages/ils.md](languages/ils.md) |
| luka pona ⭐ showcase exemplar | `lpsl` | Toki Pona | one-handed, 14 letters | [languages/lukapona.md](languages/lukapona.md) |
| Signuno ⭐ showcase exemplar | `sgnu` | Esperanto | one-handed, no-motion | [languages/signuno.md](languages/signuno.md) |

Gloss-label language is not the sign language: LGP and Libras both gloss in
Portuguese and remain different languages with different lexicons, and an
NGT gloss label is Dutch, not an English label in disguise.

## What is here

- [docs/format.md](docs/format.md) — the format specification: surface
  syntax, marker inventory, storage vs display, the SignWriting Unicode
  question, validation rules.
- [docs/gaps.md](docs/gaps.md) — what the format and the prototype rig
  still cannot express, ranked, with the evidence that would close each gap.
- [docs/governance.md](docs/governance.md) — who decides what, provenance
  and consent rules, licence discipline for sources.
- `languages/` — one page per language: fingerspelling, mouthing, grammar
  features that stress the format, dictionary/corpus/grammar sources with
  licences, and an honest can/cannot-express-yet section.
- `lexicon/` — per-language lexicon JSON. Entries exist only where a source
  supports the gloss label; forms are placeholders until signer-validated.
- [examples/asl-conversation-1.md](examples/asl-conversation-1.md) — a real
  transcribed ASL conversation as a worked example, confidence and gaps
  intact, with its `.sgn` line.
- [docs/video-collections.md](docs/video-collections.md) — the intake
  path for documenting slowly from video collections: register the
  collection and check its licence before transcribing, one record per
  video, entries stay placeholders until signer-validated.
- `data/sources.json`, `data/languages.json`, `data/collections.json` —
  machine-readable source registry (licence and access terms per source),
  language engines, and the video-collection registry with each
  collection's allowed use under its licence.
- `corpus/` — one record per documented video, linking to it; the video
  itself is committed only where licence and consent both permit.
- `tools/validate.py` — checks the JSON data against the rules in
  [docs/governance.md](docs/governance.md). Run `python3 tools/validate.py`.
- `study/` — the study booklet source (`.dj`, built with InQuire); the PDF
  is a dated, versioned build of it.

A prototype renderer exists in akvarelo (`akvarelo sign`): it parses and
checks a gloss line, refuses unknown glosses rather than inventing forms,
and renders deterministic schematic video. Its demo movements are
placeholders and are labelled as such in every frame.

## Contributing

1. **Signers first.** A lexicon entry needs a signer author or validator,
   recorded consent, and a source. Hearing contributors prepare, transcribe
   and check structure; they do not coin forms.
2. **Link, don't copy.** Restricted lexica (for example BSL SignBank:
   non-commercial, no bulk redistribution, no scraping) are linked to, never
   bulk-imported. Every source in `data/sources.json` carries its licence
   and access terms, checked at the source; credit travels into every
   output, print included.
3. **Label uncertainty.** `placeholder: true`, `validated: false`, medium
   confidence, unresolved name-signs — say it in the data, not in a footnote
   nobody reads. Unknown glosses are errors, by design.
4. **Tests must bite.** A validation rule counts only if removing it makes a
   test fail. `python3 tools/validate.py --self-test` proves the checks
   reject broken data.
5. **One language at a time.** Marker semantics, fingerspelling letter
   forms and scope behaviour are per-language facts. Codify them in that
   language's page and engine, with the grammar or signer session they came
   from.

## Licence

No licence has been chosen for this repository yet; that decision, and
whether and where it is published, rests with the repository owner together
with the signer-governance question above. Source material linked from here
keeps its own licence, stated per source. The study PDF is set in Noto Sans
and Noto Sans SignWriting (SIL Open Font License 1.1), credited in the PDF.
