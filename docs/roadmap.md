# Roadmap — the gaps, counted

*Signer baiting* is this project's contribution strategy. The term is
adapted from **“cousin baiting”**, used in the WikiTree genealogy
community for leaving a profile visibly incomplete so the cousins who
can complete it find and fill it. Signer baiting: leaving entries
visibly incomplete, in public, where the signers who can complete them
will trip over them. The gaps below are not hidden behind polish; they
are the bait, each one is named, counted, and framed as an invitation.

Completeness per language, counted from `lexicon/*.json` on
2026-12-17 (the playground at
<https://lapingvino.github.io/signscore/> shows the same counters live):

| Language | Documented | Signer-validated | Placeholder forms | Missing, in one line |
|---|---|---|---|---|
| luka pona (LPSL) | 143 | 0 | 143 | validation; poses for 133 of 143 |
| ASL | 16 | 0 | 16 | most of the dictionary; name-sign identities |
| Signuno | 18 | 0 | 18 | letters l, g, S uncodified; rest of the dictionary |
| Libras | 4 | 0 | 4 | almost everything |
| LGP | 3 | 0 | 3 | almost everything (sources are ask-first) |
| NGT | 1 | 0 | 1 | almost everything |
| BSL | 0 | 0 | 0 | the entire lexicon — signer authorship pending |
| LSFB | 0 | 0 | 0 | the entire lexicon — signer authorship pending |
| International Sign | 0 | 0 | 0 | no dictionary shipped yet |

Totals: **185 documented entries, 0 signer-validated, 2 deliberately
empty lexica.** Every engine's scope semantics are
`schematic-unvalidated`. The ASL manual alphabet is codified (26/26
letters); every other language's alphabet is an empty slot — BSL's
two-handed alphabet in particular is a different mechanism and will
not be faked with one-handed shapes.

## What would close the gaps

- **Signer-authored or signer-validated entries**, ~20–50 signs first
  per language, chosen to test agreement, question, negation, topic
  and role shift — with consent and provenance recorded per entry.
  BSL first (the test circle's strongest sign language), LSFB second.
- **Per-language scope semantics** codified from grammar/corpus
  sources and checked with signers, replacing the shared schematic
  defaults (see `gaps.md` §2).
- **Poses for documented entries** — luka pona has 143 documented
  forms and schematic poses for 10; the other 133 are dictionary-only.
- **Palm orientation** as an encoding layer: same handshape, different
  palm facing, different sign — the rig cannot distinguish them yet.
  (Layers are added by friction, never by speculation: this one has a
  concrete failure behind it, as handshapes did before it.)
- **An interaction-token type** for non-lexical moves — the
  shoulder-tap and handshake in the ASL Conversation-1 transcript have
  no token yet (`gaps.md` §3).

## How to contribute

Author or validate an entry: a gloss, its form (video reference,
SignWriting FSW, or a per-finger handshape spec), your provenance, and
your consent for it to be published under the terms in
`LICENSING.md`. Training data and derivatives stay carved out of the
free licence; dictionaries keep their source terms. The deliberately
empty lexica (`lexicon/bsl.json`, `lexicon/lsfb.json`) say why they
are empty, in the file, where a contributor will trip over them.
