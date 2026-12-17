# Licensing and data policy

Decided 2026-12-17. Two tiers, one bright line: **the system is free; the data is not ours
to free.**

## Tier 1 — free (permissive)

The SignScore **format specification, documentation, and tools** (this repo's `docs/`,
`tools/`, format descriptions, and the writing-system design itself) are offered as freely
as possible — the intent is that anyone may implement, teach, and build on the writing
system without asking. Applied at publication (2026-12-17): the tools and code are under
the **MIT Licence** (see `LICENSE`); the format specification and documentation are under
**CC BY 4.0**. Neither licence reaches the carved-out data below.

## Tier 2 — carved out (training data and derivatives)

**Not** covered by the free licence, ever:

- video collections and the videos in them (`data/collections.json`),
- corpus records and transcriptions made from restricted sources (`corpus/`),
- lexicon entries drawn from restricted sources, and
- **any work derived from that training data** — pose sets, keyframes, models, or
  documentation whose content comes from the data rather than from the format.

Each dataset keeps **its own source licence and terms**, recorded per collection in
`data/collections.json` (`licence`, `licence_checked`, and the operative `allowed_use`:
`reuse-with-credit`, `annotate-in-place`, `link-only`, or `ask-first`). Where a source is
copyleft (e.g. CC BY-SA wiki text, GPL-2.0 learning-site data), the derived entries keep
those terms. Where a source states no licence, the default is *all rights reserved*:
link and cite, do not copy.

## Internal learning use

The project may itself **use restricted training data internally** — to study gloss
practice, test the format, and learn what a faithful entry needs — **without publishing or
redistributing that data**. What goes public is only the derived *documentation and format
knowledge* (conventions, gaps, designs), never the restricted data itself, and never a
derivative that would let someone reconstruct it. A form learned from restricted data
enters a lexicon only with provenance and an honest validation status, and only where the
source terms allow the entry to exist at all.

## Why

Sign data is people's language, much of it recorded by Deaf signers under specific consent
and terms. A permissive licence on the *writing system* invites everyone to build; extending
that licence over other people's recordings would be taking what was never offered. The
carve-out is what makes the invitation honest.
