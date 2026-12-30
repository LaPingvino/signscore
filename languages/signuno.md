# Signuno — manually coded Esperanto (SHOWCASE EXEMPLAR)

- **Code:** `sgnu` · alias `signuno` (not an ISO code; a code, not a language)
- **Gloss labels:** Esperanto words (`MI`, `LERNAS`, `LINGVON`)
- **Mouthing:** Esperanto
- **Fingerspelling:** one-handed manual alphabet; letters **static, upright, straight wrist,
  palm outward, no motion** — a deliberate accessibility choice, the opposite convention from
  most natural alphabets. Diacritics ĈĜĤĴŜŬ have own/derived signs. Digits one-handed.
- **Status:** engine `schematic-unvalidated`; complete root lexicon
  imported from the GPL-2.0 learning-site data (see below), 0 validated.

## What Signuno is

Signuno is a **manually coded form of Esperanto** — not a natural sign language and not
presented as one. Its anonymous author ("D-ro Signuno") presented it to the Deaf community
on 2010-12-15; the book *Signuno: Signolingvo por Esperanto* (2016) documents the full
system. Its roots draw on Gestuno/International Sign; its grammar is Esperanto's. It is the
repo's second showcase exemplar because the system is documented completely and openly
enough to codify — with one hard limit: **the book states no licence**, so the book is
linked and cited, never bulk-copied. The worked data here comes from the GPL-2.0 learning
site (reta-lernejo/relo-signuno), credited, and keeps its copyleft terms (LICENSING.md).

## The system, and how the core adapts

One Esperanto root = **one handshape** (52, written a–z A–Z) at **one of 64 locations**
(00–63). The grammatical ending is a **movement** added to the final root's hand:

| ending | movement | ending | movement |
|---|---|---|---|
| -o | `*` | -as | `--` |
| -oj | `**` | -is | `\/` |
| -on / -n | `$` | -os | `/\` |
| -e | `#` | -us | `~~` |
| -a | `/` | -u | `=` |
| -aj | `//` | -i | `-` |
| -an | `\` | | |

Three sign types: manual alphabet signs, basic signs, superior signs.

| Core stays the same | This pack adapts |
|---|---|
| Elevated-gloss line, scopes, checkable loci | Gloss is the Esperanto word; the *form* lives in the lexicon entry as the code (`lingv = l@00`, `-on = $`) |
| `[? …]` scope exists | Esperanto marks questions with the root ĈU, so the scope is a writing-system device for the signer's nonmanual, **not** a documented Signuno nonmanual — flagged in the engine notes |
| Pointing binds loci | Pronouns are ordinary roots (MI/VI/LI…); `IX` here is a SignScore convention, not a Signuno sign — flagged in the engine notes |
| Fingerspelling `FS-…` | Alphabet is no-motion by design; a synthesiser must not import natural-alphabet habits |

## Worked example

```text
# lang: signuno
MI LERNAS LINGVON
```

MI = `g@45` (location 45: one hand, fingers sideways, palm up) · LERNAS = root LERN `C@02`
(location 02: fingers slightly back, palm slightly down) + `-as` movement `--` ·
LINGVON = root LINGV `l@00` (location 00: high on the chin, just under the lips, palm
sideways) + `-on` movement `$`. Rendered by `akvarelo sign` with placeholder warnings
burned in.

## Lexicon

`lexicon/signuno.json` — the **complete root lexicon** from the GPL-2.0
learning-site data (`tools/import-signuno-relo.py`, licence verified at
source 2026-12-30): **3,211 roots** documented-from-GPL-source (code,
location description, FSW letter symbol, duplicate codes kept as
variants) + 6 derived sample word forms by the ending rule, 0
signer-validated. The file keeps **GPL-2.0 terms (carve-out)** — it is
not covered by the repo's MIT/CC BY licences. The book's dictionary
(no licence) and SignPuddle (~2,311 signs, no clear licence) were not
copied. Every entry renders schematically in the playground
(akvarelo `tools/gen-signuno-render-lexicon.py`).

## Gaps before this pack can be called faithful

- Locations are placed from the learning site's *text descriptions* of the 64 locations,
  not from the book's SignWriting graphics; coordinates are schematic.
- Handshape letters are rig-codified only where checked sources describe
  the shape (**b** flat, **C** curved); every other letter (incl. l, g, S)
  renders as a generic open hand flagged
  `handshape-letter-not-rig-codified`, FSW symbol recorded. Locations
  differing only in palm facing collapse onto one pose.
- Superior signs are documented in the book but not implemented or extracted.
- Superior signs and any roots only in the book remain out; growth only
  from GPL-2.0 learning-site data, with credit, or signer authorship.
- No Signuno user community has validated any entry (`validated: false` throughout).
