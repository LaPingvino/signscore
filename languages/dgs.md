# German Sign Language (DGS)

- **ISO 639-3:** `gsg` · aliases `dgs`
- **Gloss labels:** German words, uppercase (HALLO, WASSER, KÖNNEN)
- **Mouthing:** German
- **Fingerspelling:** one-handed, charset A–Z + ÄÖÜ codified; letter
  handshapes not codified yet (empty slot, not borrowed silently).
- **Status:** engine `schematic-unvalidated`; lexicon is video-link
  documentation only (see below), 0 signer-validated.

## SignDict import (checked/imported 2026-12-30)

SignDict (<https://signdict.org>) is a crowdsourced DGS dictionary
(Prototype Fund/BMBF funded, code MPL-2.0, hearing-led origin — CODA
founder, anyone can add a sign via webcam). Imported via its official
GraphQL API (`https://signdict.org/graphql-api`, docs at
github.com/signdict/website/wiki/API): **5,291 API entries → 4,754
gloss entries** in `lexicon/dgs.json` (4,082 with a current video, the
rest word-only gaps; 2 entries excluded, no gloss-shaped label).
Regenerate with `tools/import-signdict.py` (raw cache outside repo).

Licence, precisely: there is **no single collection licence**.
Per-video licences vary and are carried in the API `license` field —
mostly CC BY-NC-SA 3.0 DE (2,939 current videos), plus BY-SA 3.0 DE
(709), BY-NC-SA 4.0 (553), BY 4.0 (43). API terms: respect/display the
video licence, **do not hotlink the CDN**. So: derived lexicon data is
a **CC BY-NC-SA carve-out** (strictest common terms), each entry records
its video's licence + copyright, and videos are **linked** (SignDict
entry page), never copied or hotlinked.

SignDict has **no phonology fields** (word → video only). Entries are
therefore `video_only:true`, confidence low, placeholder, unvalidated;
the playground signer shows a neutral flagged placeholder pose and the
dictionary detail links the video with licence + copyright. No DGS form
is invented from the German word. Concept spine (`data/concepts.json`)
gains 42 documented DGS forms evidenced by German entry words
(MORGEN spans morning/tomorrow, ambiguity preserved).

## Signread in-place test (2026-12-30)

`akvarelo tools/signread-signdict.py`: 42 videos (24 glosses, up to 2
variants each) downloaded to cache for analysis only under their CC
licences; nothing redistributed or committed. Results:

| Measure | Result |
|---|---|
| Segments per single-sign video | mean 1.55, exactly 1 in 20/42, max 3 |
| Video duration | 1.44–6.96 s, mean 3.62 s |
| Same-gloss retrieval by motion features (LOO, n=36) | @1: 3, @5: 4 (≈ chance) |
| True gloss in signread candidate top-10 | 0/42 |

Honest reading: segmentation mostly finds the citation sign (rest/
lead-in splits the rest), but motion features alone do not narrow
gloss candidates — and with neutral placeholder poses every DGS
candidate scores identically, so top-10 is arbitrary. Candidate
narrowing needs phonology (handshape/location labels, e.g. from a
future DW-DGS-style source) or a pose layer; the video links are the
documentation until then. Pose estimation not run (no pose runtime
installed; not installed for this step).

## Gaps

- Phonology for all 4,754 entries (video-only); 672 entries have no
  current video at all (word documented, sign missing).
- Manual-alphabet letter forms uncodified.
- Scope semantics are shared schematic defaults, not DGS grammar.
- Crowdsourced quality varies; regional variants unlabelled.
