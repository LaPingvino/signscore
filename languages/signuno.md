# Signuno — manually coded Esperanto (SHOWCASE EXEMPLAR)

- **Code:** `sgnu` · alias `signuno` (not an ISO code; a code, not a language)
- **Gloss labels:** Esperanto words (`MI`, `LERNAS`, `LINGVON`)
- **Mouthing:** Esperanto
- **Fingerspelling:** one-handed manual alphabet; letters **static, upright, straight wrist,
  palm outward, no motion** — a deliberate accessibility choice, the opposite convention from
  most natural alphabets. Diacritics ĈĜĤĴŜŬ have own/derived signs. Digits one-handed.
- **Status:** engine `schematic-unvalidated`; lexicon a documented subset (see below).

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

`lexicon/signuno.json` — a **documented subset** (10 roots with codes from the learning-site
data, derived word forms by the system's own ending rule, ĈU). The full ~2,800-root
dictionary exists only in the book: linked, not copied (no licence at source).

## Gaps before this pack can be called faithful

- Locations are placed from the learning site's *text descriptions* of the 64 locations,
  not from the book's SignWriting graphics; coordinates are schematic.
- Handshape letters (a–z A–Z as shapes) are not renderable by the akvarelo rig; poses are
  placeholders for the codes.
- Superior signs are documented in the book but not implemented or extracted.
- The remaining ~2,800 roots are not in this repo and will not be bulk-copied from the book;
  a fuller subset could grow only from the GPL-2.0 learning-site data, with credit.
- No Signuno user community has validated any entry (`validated: false` throughout).
