# Worked example — ASL Conversation 1, transcribed

A real conversation, transcribed into elevated gloss, with confidence and
gaps intact. Source: a 36.7-second silent teaching video (640×360), title
card "American Sign Language / Conversation 1". Two signers at teaching
pace, each sign held ~1–2 s: **A** (blue shirt, left), **B** (red shirt,
right). Transcribed frame by frame from extracted frames at 2–4 fps, with
enlarged crops per turn.

## Transcript

| time | who | gloss | translation | confidence |
|---|---|---|---|---|
| 5.7s | A | *(taps B's shoulder — attention)* | — | high |
| 6.0–7.0 | A | HELLO | Hello! | high |
| 7.0–8.0 | B | HELLO | Hello! | high |
| 8.7–9.7 | A | [? HOW IX(b) ] | How are you? | high |
| 10.7–13.7 | B | FINE NAME-SIGN-B NAME IX(a) | Fine. [name sign]. What's your name? | FINE/NAME/IX high; name sign unresolved |
| 14.3–17.3 | A | NAME-SIGN-A | [name sign — both thumbs up, held] | slot certain, form unresolved |
| 18.7–20.7 | A | [? IX(b) DEAF ] | Are you Deaf? | high |
| 21.0–25.7 | B | MY HEARING IX(a) DEAF WHAT | I'm hearing. Are you Deaf? / What about you? | DEAF/WHAT high; HEARING medium |
| 26.0–27.7 | A | IX(s) DEAF YES | Yes, I'm Deaf. | high |
| 29.3–31.0 | B | NICE MEET IX(a) | Nice to meet you. | high |
| 31.7–32.3 | A | SAME | Same / me too. | medium-high (Y-hand shake) |
| 32.7–34.0 | A+B | *(handshake)* | — | high |
| 34.3–35.3 | A | GOODBYE IX(b) | Goodbye! | medium-high |
| 34.3–35.7 | B | GOOD *(thumb up, nod, held)* | Good. | medium |

## As one SignScore line

`conversation1-transcribed.sgn` (A = signer `s`, B = locus `b`,
role-shifted for B's turns):

```text
# lang: asl
HELLO IX(b) || [rs:b HELLO ] || [? HOW IX(b) ] || [rs:b FINE NAME-SIGN-B^hs:v NAME IX(s) ] || NAME-SIGN-A^hs:thumb || [? IX(b) DEAF ] || [rs:b MY HEARING IX(s) DEAF WHAT ] || IX(s) DEAF YES || [rs:b NICE MEET IX(s) ] || SAME || GOODBYE IX(b) || [rs:b GOOD ]
```

Rendered with the akvarelo prototype against a schematic lexicon (every
entry `placeholder: true, validated: false`), this produces video, gloss
captions and a timeline; every frame is labelled "schematic prototype ·
placeholder forms · not ASL". The poses approximate the transcribed signs;
they are not signer-validated ASL.

## What is not resolved

- **The names.** Both name turns are held signs that do not resolve to
  fingerspelling at 640×360: B's is a two-finger handshape held at
  chest/neck, A's is both thumbs up held ~2 s. They read as name signs (or
  very slow fingerspelling caught between letters). Since 2026-12-17 the
  handshape model records them the ASL way — as (gloss, handshape) pairs,
  `NAME-SIGN-B^hs:v` and `NAME-SIGN-A^hs:thumb`, with per-finger specs in
  the lexicon entries (B: index+middle extended; spread not resolvable at
  this resolution, the spec follows the earlier 'v' schematic). *Whose*
  names they are stays unresolved — glossed `NAME-SIGN-A/B`, not invented
  as names the channel might suggest but the frames do not prove.
- **HEARING** (21.3–22.1s): fingers at chin/mouth, consistent with
  HEARING, but the circling movement is not clear in stills. Medium
  confidence, recorded as such in the lexicon entry.
- **Non-manuals** are inferred from question structure, not measured;
  mouthing is visible throughout but not readable at this resolution.
- **The shoulder-tap and the handshake have no gloss token.** They are
  real interaction moves with no lexicon entry, and the renderer refuses
  to invent forms — so the line above silently drops the opening and
  closing of the conversation. That is a format gap, recorded in
  [docs/gaps.md](../docs/gaps.md) §3, not a transcription choice.

## Why this example matters

Sign-to-text → elevated gloss → schematic rendering works end to end on
real material, and correcting any gloss is a one-token edit. The
bottlenecks are exactly where the design predicted: name-sign *identity*
resolution at low resolution, non-manual measurement, and lexicon forms
needing signer validation. (Fingerspelling itself now renders letter by
letter from per-finger specs; the name signs are representable as
(gloss, handshape) — what neither fix supplies is a signer.)
