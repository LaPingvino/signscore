# SignScore learner log

The learner mission's rotation/progress log (mission set by Joop
2026-12-17). One focus per run, basics first, building on previous
days. All entries added are `placeholder: true, validated: false` —
machine-learned, never signer-validated. Evidence types are marked
honestly per entry; ambiguities are documented, not discarded.

## Rotation state

- **NGT (dse):** started 2026-12-18 — question words + NAAM
  (introductions); numbers 2026-12-19 (cardinals 1–5, 8, 9, 10);
  numbers completed + first verbs 2026-12-20 (6, 7; ETEN, DRINKEN);
  greetings + more verbs 2026-12-21 (HALLO finally on production,
  KOMEN, ZIEN, GAAN-NAAR; DRINKEN-A read); pronouns/pointing (PT)
  + WEGGAAN/WONEN 2026-12-22 (9-A read). Next: WERKEN (no production
  page found yet), simple sentences from corpus examples,
  fingerspelling letters (#A/#H/#I/#J pages exist).
- **BSL (bfi), LSFB (sfb):** lexica deliberately empty (signer
  authorship); learner documents observations/gaps only.
- **ASL (ase):** 16 entries from Conversation 1 (2026-12-17, pre-mission).
- **LGP (psr):** 3 label-only entries (pre-mission); corpus is ask-first.
- **Libras (bzs):** 4 label-only entries (pre-mission).
- **luka pona (lpsl), Signuno (sgnu), IS (ils):** documented pre-mission;
  IS has registered interpreted material (STIL) not yet annotated.

## 2026-12-18 — NGT (dse): question words + NAAM

**Topic:** learner step "question words", plus NAAM for introductions.
Greetings were attempted first: a HALLO sign page was only found on
the Signbank *dev* server, not the production dataset, so HALLO was
left undocumented rather than sourced from a dev mirror.

**Source used (licence checked at source this run):** Global Signbank
NGT dataset public sign pages (signbank.cls.ru.nl). Dataset licence
**CC BY 4.0** per the SL Data Compendium entry for Global Signbank -
NGT (checked 2026-12-18); per-sign pages cite Crasborn et al. (2020)
Corpus NGT 4th ed. under **CC BY-NC-SA 4.0** — both recorded in
`data/sources.json`, whose Global Signbank entry was updated (it
previously said login-required/not public; 6,862 of 7,469 signs are
public, search and name signs stay gated). Evidence type for all of
today's entries: **description** (lexical-database phonology tables);
no video was watched, no media copied.

**Added (5 entries, `lexicon/ngt.json`):** WAT, WIE, HOE, WAAR, NAAM —
each with the Signbank phonology description of the variant(s) read,
`confidence` medium (NAAM low), variants named, never a guessed
per-finger spec (Signbank handshape *class labels* A/B/5/W/T/Baby_C
are recorded as class labels, not converted to finger specs).

**Ambiguities opened (4):**
1. **WAT/WIE homonymy** — WAT-B and WIE-C are the same described form
   (1 hand, A class, chin, initial contact, forwards, repeated);
   Signbank lists them as homonyms of each other. Which reading is
   context's job; whether the homonymy is regional/register is open.
2. **WIE variant choice** — WIE-C vs the formally distinct WIE-E
   (W class, final contact): citation/common form unknown; WIE-A unread.
3. **WAAR sense split** — WAAR-A's listed senses are "waarom, waar":
   one form for WHY and WHERE; a distinct WAAROM lemma and the
   disambiguation mechanism are unchecked.
4. **NAAM variant field** — nine variants A–I with differing sense
   sets (A also means tekst/woord/zin); A/B/C read, D–I open; the
   ordinary "name/be-called" citation form is unidentified.

**Still unknown after today:** NGT greetings forms (HALLO unverified
on the production dataset); the self-introduction sentence pattern
(not attested in a source read today — not assumed); HOE-A/HOE-B and
WAT-A/C–G variant forms; NGT fingerspelling letter forms; whether
Signbank handshape class labels map cleanly onto SignScore per-finger
specs (a format question, not to be faked per entry).

**Validation:** `tools/validate.py` run after the edits (result in the
run report). akvarelo untouched today (no akvarelo lexica changed),
so no `go vet`/`go test`. Note: `docs/roadmap.md` per-language counts
(NGT row) were NOT updated — that file carries unrelated uncommitted
changes from another session; counts catch up when it is next edited.

## 2026-12-19 — NGT (dse): cardinal numbers

**Topic:** learner step "numbers". Cardinals are glossed by digit in
the dataset (lemma glosses `1`, `2-A`, …), so the lexicon keys are the
digits, with the Dutch word in each note.

**Source used (licence re-checked at source this run):** Global
Signbank NGT dataset (signbank.cls.ru.nl). The dataset conditions
page, re-read 2026-12-19, states: "A Creative Commons BY 4.0
International license applies to all accessible lexical items";
example sentences on the pages are Corpus NGT (Crasborn et al. 2020,
4th ed.) under CC BY-NC-SA 4.0. Evidence type for all of today's
entries: **description** (lexical-database phonology tables; some
pages read on the production server, some via the search index where
noted per entry); no video watched, no media copied. HALLO was
re-checked first: still only the dev-server mirror is indexed, no
production page found — greetings remain undocumented.

**Added (8 entries, `lexicon/ngt.json`):** 1, 2, 3, 4, 5, 8, 9, 10 —
each one-handed or (10, and the 8-B/9-B variants) two-handed in
neutral space with the dataset's "Counting" orientation and
strong-hand-number flag; handshape *class labels* recorded as-is
(2→V, 3→W, 5→5, 10→5+5 symmetric), never converted to finger specs.
Learner observation, marked as such: the class labels do NOT line up
naively with finger counts (9-C is class 4; 4-B is class 9), so the
classes are the dataset's phonological classes, not a counting rhyme
a learner can extrapolate from. Also noted on the 2 entry: cardinal
2-A is a different lemma from TWEEEN-A ("the two of us/them, both") —
not to be merged.

**Ambiguities opened (4):**
1. **ONE citation form** — only cardinal candidate read is 1-B
   (class A, counting orientation), via the search index only; its
   production page (gloss 2896) returned "not available for public
   viewing". A class-"1" handshape is attested only in the ordinal
   1.ORD-A. Whether 1-A exists / which form is citation is open.
2. **4-A vs 4-B** — class 4 vs class 9, both "4, vier": citation
   form and any regional/register split unknown.
3. **8 one-handed vs two-handed** — 8-A (1 hand, W) vs 8-B (W over a
   5-class weak hand); 8-B attested inside "achttien" (eighteen).
4. **9 variant field** — 9-C (1 hand, class 4) vs 9-B (class 9 over
   5-class weak hand); 9-A implied by the suffix sequence, unread.

**Still unknown after today:** cardinals **6 and 7** — no indexed
production pages found this run (only ordinals surfaced for 6); NOT
guessed from the two-handed 5+n pattern, which the 9 data already
contradicts naively. NGT greetings (HALLO unverified on production);
self-introduction sentence pattern; fingerspelling letter forms;
whether Signbank handshape classes map onto SignScore per-finger
specs. Previous ambiguities (WAT/WIE, WAAR, NAAM, HOE variants)
unchanged — no new evidence for them today.

**Validation:** `tools/validate.py --self-test` passes (data valid,
15/15 mutation checks bite). akvarelo untouched (no akvarelo lexica
changed), so no `go vet`/`go test`. Committed locally, not pushed.

## 2026-12-20 — NGT (dse): cardinals 6 and 7 + first common verbs (ETEN, DRINKEN)

**Topic:** learner steps "numbers" (completion) and "common verbs"
(start). The two missing cardinals were re-checked first, then two
everyday verbs.

**Source used (licence re-checked at source this run):** Global
Signbank NGT dataset (signbank.cls.ru.nl). The dataset conditions
page, re-read 2026-12-20, again states: "A Creative Commons BY 4.0
International license applies to all accessible lexical items";
example sentences are Corpus NGT (Crasborn et al. 2020, 4th ed.)
under CC BY-NC-SA 4.0. (The live dataset page now displays 6,742
public glosses of 7,469 total; earlier cached copies said 6,862 —
noted, not material.) Evidence type for all of today's entries:
**description** (lexical-database phonology tables, all read on the
production server); no video watched, no media copied.

**Added (4 entries, `lexicon/ngt.json`):**
- **6** (6-A: 1 hand, class A, neutral space, Counting) and
  **7** (7-A: 1 hand, class L, neutral space, Counting) — both read
  on production pages this run, closing the 2026-12-19 gap.
  Cardinals 1–10 are now all documented in at least one candidate
  form. Learner observation: 6-A's class A equals 1-B's, so the
  series is not a finger-count rhyme (cf. 9-C class 4) — forms are
  never extrapolated.
- **ETEN** (EAT) — candidates ETEN-A (class Money, mouth,
  backwards/forwards, repeated) vs ETEN-B (class Beak, mouth, final
  contact, repeated; also 'pacifier' sense).
- **DRINKEN** (DRINK) — candidates B (Baby_C), C (C2_spread),
  D (A, backwards), F (Baby_beak_open), all mouth location.

**Ambiguities opened (2):**
1. **ETEN-A vs ETEN-B** — citation/common form unknown; the split
   may be sense-based (food vs eating-with-hands) or regional.
2. **DRINKEN variant field (A–F)** — the four forms read split
   partly by beverage/register (D beer, C jenever, F spirits/shot,
   B generic-with-booze); none carries only the plain sense, and
   DRINKEN-A — the would-be default — was not read; DRINKEN-E
   surfaced only on the dev server and was NOT used (HALLO
   precedent). Confidence low for this entry.

**Still unknown after today:** NGT greetings (HALLO unverified on
production); DRINKEN-A's form; whether 6-B/7-B variants exist;
self-introduction sentence pattern; fingerspelling letter forms;
pronouns/pointing forms; previous ambiguities (WAT/WIE, WAAR,
NAAM, HOE, 1, 4, 8, 9 variants) unchanged — no new evidence today.

**Validation:** `tools/validate.py --self-test` passes (data valid,
15/15 mutation checks bite). akvarelo untouched (no akvarelo lexica
changed), so no `go vet`/`go test`. `docs/roadmap.md` counts again
NOT updated — it still carries unrelated uncommitted changes from
another session. Committed locally, not pushed.

## 2026-12-21 — NGT (dse): greetings (HALLO) + common verbs KOMEN, ZIEN, GAAN-NAAR; DRINKEN-A read

**Topic:** learner steps "greetings" (retry) and "common verbs"
(continuation).

**Source used (licence re-checked at source this run):** Global
Signbank NGT dataset (signbank.cls.ru.nl). Dataset page re-read
2026-12-21: "A Creative Commons BY 4.0 International license
applies to all accessible lexical items"; example sentences are
Corpus NGT (Crasborn et al. 2020, 4th ed.) under CC BY-NC-SA 4.0;
6,742 public glosses of 7,469 total. Evidence type for all of
today's entries: **description** (lexical-database phonology
tables, all read on the production server); no video watched,
no media copied.

**Added (4 entries, `lexicon/ngt.json`):**
- **HALLO** — A (class B, forehead, straight downwards; corpus
  example "HALLO-A ALLEMAAL"), B (class B, ear, downwards),
  C (class B, neutral space, sideways arc). Greetings gap from
  2026-12-18/19/20 is CLOSED: production pages exist now (B/C
  carry high gloss IDs, suggesting later dataset releases).
- **KOMEN** — A/B/E one-handed class Y, arc downwards, repeated,
  neutral space; C/D two-handed symmetric class Y, same
  description plus initial contact on the nondominant hand.
- **ZIEN** — A (class V, eye, straight forwards, not repeated)
  vs B (same, repeated); examples split suggestively (A "see
  that…", B film/TV/watch) but both pages list zien+kijken.
- **GAAN-NAAR** (GO-TO) — A/B near-identical (class B, shoulder,
  forwards). Plain GAAN has NO public exact lemma: a production
  search returned 15 matches, all compounds/derived forms.

**Ambiguities opened (3):** HALLO A/B/C citation form; KOMEN
one-handed (A/B/E) vs two-handed (C/D) citation form, A vs B
indistinguishable in the tables as read; ZIEN A/B repetition and
possible see-vs-watch split (learner observation only).

**Ambiguity partially resolved (1): DRINKEN.** DRINKEN-A read
(gloss 2389): class C, mouth, arc upwards, plain senses
drinken/slok/teug, example "DRINKEN-A WATER" — the only variant
with the plain sense and now the strongest default candidate.
Entry confidence raised low → medium. Still open: corpus
frequencies confirming A, and DRINKEN-E's form.

**Still unknown after today:** self-introduction sentence
pattern; fingerspelling letter forms; pronouns/pointing forms;
plain GAAN citation form (may not exist as a public lemma);
WEGGAAN/UITGAAN forms; previous variant ambiguities (WAT/WIE,
WAAR, NAAM, HOE, 1, 4, 8, 9) unchanged.

**Validation:** `tools/validate.py --self-test` passes (data
valid, 15/15 mutation checks bite). akvarelo untouched (no
akvarelo lexica changed), so no `go vet`/`go test`.
`docs/roadmap.md` counts again NOT updated — it still carries
unrelated uncommitted changes from another session. Committed
locally, not pushed.

## 2026-12-22 — NGT (dse): pronouns/pointing (PT) + WEGGAAN, WONEN; 9-A read

**Topic:** learner step "pronouns/pointing", plus two common verbs
from yesterday's queue (WEGGAAN, WONEN).

**Source used (licence re-checked at source this run):** Global
Signbank NGT dataset (signbank.cls.ru.nl). Dataset page re-read
2026-12-22: "A Creative Commons BY 4.0 International license
applies to all accessible lexical items"; example sentences are
Corpus NGT (Crasborn et al. 2020, 4th ed.) under CC BY-NC-SA 4.0;
6,742 public glosses of 7,469 total. Evidence type for all of
today's entries: **description** (lexical-database phonology
tables, read on the production server; a few PT variant names via
the search index, marked as such); no video watched, no media
copied.

**Added (3 entries, `lexicon/ngt.json`):**
- **PT** (pointing/pronominal reference) — the day's real finding:
  searches for separate IK and JIJ lemmas surfaced no such public
  lemma pages; person reference sits under the PT lemma instead.
  PT-Bhand:1 at the chest = ik/mij/mijn; PT-1hand and PT-Bhand in
  neutral space with variable direction carry senses spanning
  demonstratives and pronouns (dat/dit/daar, hij/zij/hun, jij/jou)
  — the referent is where the point is directed (locus), not a
  distinct pronoun sign in the pages read. PT-3hand:wijs-mid-ring
  also read (no senses listed); PT:down, PT-1hand:1, PT:wijs,
  PT:duim, PT-alt named from the search table, unread. 16 PT
  matches in the dataset in total.
- **WEGGAAN** (LEAVE) — A (Baby_beak, closing, forwards; also
  'buiten' sense, going-out corpus example) vs B
  (Beak2_open_spread, same movement/senses minus buiten). No
  separate UITGAAN lemma found; the social go-out sense is listed
  under WEGGAAN.
- **WONEN** (LIVE-IN) — A (class T, cheek, final contact,
  repeated) vs C (class 1, neutral space, repeated), identical
  single sense, no examples on either page.

**Ambiguities opened (3):** PT class-1 vs B-hand choice and the
unread PT inventory (what PT-3hand/PT:down/PT-alt/weak-hand finger
points are for; ik/mij/mijn sharing one form); WEGGAAN A/B
citation form and whether 'buiten' is A-only; WONEN A/C citation
form and whether a public WONEN-B exists.

**Ambiguity partially resolved (1): cardinal 9.** 9-A read on its
production page (gloss 2454): 1 hand, class 9 (number), neutral
space, Counting — it exists as a one-handed form, closing the
"implied by suffix" gap from 2026-12-19. Still open: citation
form among 9-A/9-B/9-C.

**Still unknown after today:** WERKEN — no production sign page
found this run (only compound MEEWERKEN naming WORK-A, a wordnet
listing, and dev-server lemma rows, none used as form evidence);
self-introduction sentence pattern; fingerspelling letter forms
(#A/#H/#I/#J pages surfaced in searches — next step material);
previous variant ambiguities (WAT/WIE, WAAR, NAAM, HOE, 1, 4, 8,
HALLO, KOMEN, ZIEN, ETEN) unchanged.

**Validation:** `tools/validate.py --self-test` run after the
edits (result in the run report). akvarelo untouched (no akvarelo
lexica changed), so no `go vet`/`go test`. `docs/roadmap.md`
counts again NOT updated — it still carries unrelated uncommitted
changes from another session. Committed locally, not pushed.
