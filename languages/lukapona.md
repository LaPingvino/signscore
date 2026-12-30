# luka pona — Luka Pona Sign Language (SHOWCASE EXEMPLAR)

- **Code:** `lpsl` · aliases `luka-pona`, `lukapona` (not an ISO code; community system)
- **Gloss labels:** the Toki Pona words themselves, uppercase (`SOWELI`, `PAN`, `MOKU`)
- **Mouthing:** none codified
- **Fingerspelling:** 14-letter manual alphabet (a e i j k l m n o p s t u w), documented in
  one-handed (French-family) and two-handed (BANZSL) variants; the engine codifies one-handed.
  Words without signs are fingerspelled (`ku`, `pu` in the dictionary are spelling-only).
- **Status:** engine `schematic-unvalidated`; lexicon complete-as-documented, all entries
  `placeholder` / `validated: false`.

## Why this pack is the showcase

luka pona is a **constructed sign language**, created communally since 2020 (initiated by
jan Olipija, a hard-of-hearing BSL user; hub maintained by jan Lakuse and jan Tepo) and
documented openly by its community. That makes it the one system where this repo can show a
**complete** pack — full documented lexicon, grammar, worked examples — without inventing a
single form and without taking anything a Deaf community has not chosen to publish. It is the
worked example of what a finished language pack looks like, and an invitation: if your
language's community wants a pack like this, the shape is here; the content decisions stay
yours. The hub itself is explicit that luka pona is **not a substitute for natural sign
languages**.

Disambiguation (three different things get confused):

- **luka pona** (this pack, 2020–): own signs, own SOV grammar.
- **toki pona luka** (Signed Toki Pona, Sonja Lang, *Toki Pona: The Language of Good*, 2014):
  a manually coded relex of Toki Pona — TP word order and grammar signed word by word.
  Lang's *Toki Pona Dictionary* (2021) recommends luka pona over it.
- **Chuff's TPSL** (2013): an earlier, separate signed-TP project; a few dictionary etymologies
  cite it.

## How the core adapts (what this pack changes, and what it does not)

| Core stays the same | This pack adapts |
|---|---|
| Elevated-gloss line, loci as bound variables, scopes, `\|` pauses, `++` repetition | Pointing gloss is **NI**, not IX — NI is the language's own index sign |
| Unknown gloss = error; lexicon-backed forms only (sole exception: explicit `^fb:<donor>` concept fallback, marked, never documentation) | Gloss labels are Toki Pona words; `NI-1`/`NI-2` locus suffixes in community gloss are written `NI(a)`/`NI(b)` |
| `[? …]` scope exists in every pack | Its nonmanuals are **overridden**: documented yes/no marking is a confused expression / head tilted to the side — brow **furrow** + head tilt, not the brow-raise default |
| Classifier glosses `CL:…` | The classifier inventory is the language's own nine handshapes (below) |
| Fingerspelling `FS-…` | 14-letter alphabet; charset rejects every other letter |

## Grammar (as documented)

- **Basic order SOV.** No `li`/`e` signs exist. Order: subject `NI-1`, object `NI-2`, verb —
  `NI` is omitted after pointing-type subjects (MI, SINA, ONA, IJO).
- **Postpositions and postverbs** (unlike spoken Toki Pona, where they precede).
- **PI** may be replaced by a brief pause (write `|`); **LA** by a longer pause.
- **Negation:** the sign ALA, *or* headshake + furrowed brows + frown spread over the negated
  span — exactly the shared `[neg …]` scope semantics.
- **Wh-questions** end in SEME. **Yes/no questions:** confused expression / head tilt (above).
- **Timeline:** TENPO NI anchors time reference. Intensifier *a* is not used; emphasis is
  two-handed production or force, not a sign.
- **Nine handshapes only** — wan (1), tu (V), tawa (L), kiwen (OpenA), supa (FlatB),
  nena (BentB), sike (O), telo (5), lili (9). An accessibility feature of the system; the
  akvarelo rig maps them onto its schematic shape categories and says so per entry.

## Worked example

The dictionary's own grammar example:

```text
# lang: lpsl
SOWELI NI(a) PAN NI(b) MOKU
```

= Toki Pona "soweli li moku e pan" — the animal eats the bread. SOWELI (tu handshape, palm
out, fingertips up, move down; from ASL ANIMAL), NI pointing down binds each locus, PAN
(telo at chin, palm in; from BSL RICE), MOKU (sike, fingertips at chin, palm down). Rendered
by `akvarelo sign` with placeholder warnings burned in: the poses are schematic stand-ins
for these documented descriptions, not the signs themselves.

## Lexicon

`lexicon/lukapona.json` — the complete dictionary as published (128 sign rows incl. merged
variant rows, plus 15 classifier entries), transcribed 2026-12-17 from the sona pona wiki
(CC BY-SA 3.0 or later for the text; per-sign videos linked, not copied). Recorded gaps,
never filled: JELO (no description), SELI (no description), SOKO (entire row empty),
KU and PU (fingerspelled only).

## Gaps before this pack can be called faithful

- The dictionary itself warns it "may be misleading or lack nuance; do not assume correct" —
  every entry is confidence `medium` for that reason.
- Variant *nasin* (styles) are not separated in the source; variant rows are merged with notes.
- Some signs are documented with VR-space handshape substitutions in community practice; not codified.
- Our lexicon entries carry the dictionary's *descriptions*; nobody has yet checked a rendered
  pose against the per-sign videos sign by sign. All 143 entries now render schematically
  (generated poses, `tools/gen-lukapona-render-lexicon.py` in akvarelo; 10 hand-tuned
  showcase entries preserved). JELO/SELI/SOKO/KU/PU have no documented form and carry
  flagged neutral placeholder poses.
- No luka pona signer has validated any entry here (`validated: false` throughout, on purpose).

Concept-keyed fallback (`data/concepts.json`) maps 23 luka pona forms
over the shared 45 concepts, listed only where the gloss meaning is
standard Toki Pona core vocabulary (stated per form). Several core
words span two concepts and are listed under both, ambiguity kept:
`TAWA` (go / go-to), `PALI` (make / work), `WILE` (want / must);
`PIMEJA` (dark/night/black) is the donor for NGT's `NACHT` gap.
Borrowing (`NACHT^fb:lpsl`) renders the luka pona form marked
fallback; it documents nothing in NGT, and luka pona's own count
stays 143 documented, 0 signer-validated.
