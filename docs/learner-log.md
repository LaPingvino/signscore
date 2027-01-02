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
  + WEGGAAN/WONEN 2026-12-22 (9-A read); fingerspelling start
  2026-12-23 (#A/#C/#H/#I/#N + ALFABET/VINGERSPELLEN); fingerspelling
  continued 2026-12-24 (#B/#D/#E/#F/#G/#J/#K/#M; #L not public);
  #O–#Y 2026-12-25 (#R gloss does not exist); #Z + modals
  WILLEN/KUNNEN/MOETEN/HEBBEN 2026-12-26; MAKEN/GEVEN/LEREN/
  PAKKEN/NEE 2026-12-27 (MAKEN senses include werken/doen);
  JA + time words NU/MORGEN/GISTEREN 2026-12-28 (VANDAAG lemma
  exists, form unread); OCHTEND/AVOND/DAG/WEEK 2026-12-28 run 2;
  WEEKEND/MAAND/JAAR/MAANDAG 2026-12-29; weekdays completed
  DINSDAG–ZATERDAG + NACHT 2026-12-30; ZONDAG + month names
  JANUARI/MAART/MEI/JUNI/JULI/DECEMBER 2026-12-31.
  Next: remaining months (FEBRUARI/APRIL/AUGUSTUS/SEPTEMBER/
  OKTOBER/NOVEMBER), VANDAAG form, JA-B/MORGEN-D pages, simple
  sentences from corpus examples, self-introduction pattern.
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

## 2026-12-23 — NGT (dse): fingerspelling start (#A/#C/#H/#I/#N, ALFABET, VINGERSPELLEN)

**Topic:** learner step "fingerspelling/manual alphabet" (first letters
plus the two alphabet/fingerspell signs themselves).

**Source used (licence re-checked at source this run):** Global
Signbank NGT dataset (signbank.cls.ru.nl). Dataset page re-read
2026-12-23: "A Creative Commons BY 4.0 International license applies
to all accessible lexical items"; example sentences are Corpus NGT
(Crasborn et al. 2020, 4th ed.) under CC BY-NC-SA 4.0; 6,742 public
glosses of 7,469 total. Evidence type for all of today's entries:
**description** (lexical-database phonology tables, read on the
production server); no video watched, no media copied. Letters were
read individually from their public pages, not bulk-imported.

**Added (7 entries, `lexicon/ngt.json`, NGT 25 → 32):**
- **#A, #C, #I, #N** — each 1 hand, dominant handshape class matching
  the letter (A/C/I/N, marked "letter"), strong-hand-letter Yes, sense
  "a..."/"c..."/etc. No location/orientation/movement rows on those
  pages as read, so none claimed.
- **#H** — 1 hand, handshape class **N** (letter), relative
  orientation (movement) Base, strong-hand-letter Yes.
- **ALFABET** — annotated in the dataset as the sequence
  "#A + FINGERSPELL", no own phonology listed (dominant handshape
  None); documented as that sequence, no independent form claimed.
- **VINGERSPELLEN** (FINGERSPELL) — 1 hand, class C_spread, wiggling
  handshape change, neutral space, repeated; corpus example
  translation "If I don't know a word, I spell it" read as usage only.

**Ambiguities opened (2):**
1. **#H vs #N contrast** — both class N; #H's table adds Base
   orientation, #N's lists no orientation row. Whether orientation
   alone carries the H/N contrast in the dataset's description, or a
   movement/location difference goes unrecorded, is unresolved
   (candidates recorded on the #H entry; both entries confidence low).
2. **ALFABET vs VINGERSPELLEN** — overlapping senses
   (alfabet/handalfabet on both); ALFABET is a #A-initialised
   sequence, VINGERSPELLEN a single sign; which is the citation form
   for "alphabet" is open.

**Still unknown after today:** the remaining fingerspelling letters
(#B/#D–#G/#J–#M/#O–#Z unread; #J page known to exist); letter
location/orientation/movement generally (tables are sparse for
letters); WERKEN (still no production page found); self-introduction
sentence pattern; previous variant ambiguities unchanged — no new
evidence for them today.

**Validation:** `tools/validate.py --self-test` passes (data valid,
16/16 mutation checks bite). akvarelo untouched (no akvarelo lexica
changed), so no `go vet`/`go test`. Roadmap counts updated
(216 documented, NGT 32). Committed locally, not pushed.

- 2026-12-23 follow-up: #H/#N ambiguity partially resolved -- Joop's up/down hypothesis checked against Vera de Kok's CC BY-SA 4.0 NGT hand-alphabet video (Wikimedia Commons): #H index+middle up, #N same fingers down. Recorded on both entries; confidence stays low (one signer/video, Signbank table still silent on #N orientation).

## 2026-12-24 — NGT (dse): fingerspelling continued (#B/#D/#E/#F/#G/#J/#K/#M)

**Topic:** learner step "fingerspelling/manual alphabet" (second batch
of letters, building on 2026-12-23).

**Source used (licence re-checked at source this run):** Global
Signbank NGT dataset (signbank.cls.ru.nl). Dataset page re-read
2026-12-24: "A Creative Commons BY 4.0 International license applies
to all accessible lexical items"; example sentences are Corpus NGT
(Crasborn et al. 2020, 4th ed.) under CC BY-NC-SA 4.0; 6,742 public
glosses of 7,469 total. Evidence type for all of today's entries:
**description** (lexical-database phonology tables, read on the
production server); no video watched, no media copied. Letters were
read individually from their public pages, not bulk-imported.

**Added (8 entries, `lexicon/ngt.json`, NGT 32 → 40):**
- **#B, #E, #F, #K, #M** — each 1 hand, dominant handshape class
  matching the letter (marked "letter"), strong-hand-letter Yes,
  sense "b..."/"e..."/etc. No location/orientation/movement rows on
  those pages as read, so none claimed.
- **#D** — handedness 1 but dominant handshape class **1** (letter)
  with a nondominant **S** handshape listed, movement Downwards,
  ulnar orientation.
- **#G** — annotation gloss **#G-A**, class G (letter), and unlike
  the other letters no senses listed on the page.
- **#J** — dominant handshape class **I** (letter) plus path
  movement Arc, direction Downwards > contralateral, finger-tips
  orientation. Learner observation: movement carries the I/J
  contrast in the tables, as orientation does for #H/#N; #I's note
  cross-referenced accordingly.

**Ambiguities opened (2):**
1. **#D weak hand** — a nondominant S handshape is listed although
   handedness is 1, with no contact/location row saying what the
   weak hand does; its role (base/contact/resting) is unrecorded,
   so no two-handed form is claimed beyond the listed handshapes
   (confidence low).
2. **#G variant field** — the #G-A annotation suffix implies a
   variant; whether a public #G-B exists, how it differs, and which
   form is citation is unresolved, and the page lists no senses
   (confidence low).

**Gap (not an entry):** **#L** — its page (gloss 3819, between #K
3818 and #M 3820) returns "Requested gloss is not available for
public viewing", so no #L form is documented or guessed. The letter
sequence A–M is now documented except #L.

**Still unknown after today:** fingerspelling letters #O–#Z unread;
#L's form (not public); letter location/orientation generally
(tables are sparse for letters); WERKEN (still no production page
found); self-introduction sentence pattern; previous variant
ambiguities unchanged — no new evidence for them today.

**Validation:** `tools/validate.py --self-test` passes (data valid,
16/16 mutation checks bite). akvarelo untouched (no akvarelo lexica
changed), so no `go vet`/`go test`. Roadmap counts updated
(224 documented, NGT 40). Committed locally, not pushed.

## 2026-12-25 — NGT (dse): fingerspelling continued (#O/#P/#Q/#S/#T/#U/#V/#W/#X/#Y)

**Topic:** learner step "fingerspelling/manual alphabet" (third batch
of letters, building on 2026-12-23/24).

**Source used (licence re-checked at source this run):** Global
Signbank NGT dataset (signbank.cls.ru.nl). Dataset page re-read
2026-12-25: "A Creative Commons BY 4.0 International license applies
to all accessible lexical items"; example sentences are Corpus NGT
under CC BY-NC-SA 4.0; 6,742 public glosses of 7,469 total. Evidence
type for all of today's entries: **description** (lexical-database
phonology tables, read on the production server); no video watched,
no media copied. Letters were read individually from their public
pages, not bulk-imported.

**Added (10 entries, `lexicon/ngt.json`, NGT 40 → 50):**
- **#O, #P, #S, #T, #V, #W, #Y** — each 1 hand, dominant handshape
  class matching the letter (marked "letter"), strong-hand-letter
  Yes, sense "o..."/"p..."/etc. No location/orientation/movement rows
  on those pages as read, so none claimed.
- **#Q** — handshape class **Baby_beak_open** (letter), not a class
  named Q; per-finger shape not readable from the label, not guessed.
- **#U** — handshape class **N** (letter), relative orientation
  (movement) Palm, orientation change Supination. Learner
  observation: #H/#N/#U all class N, distinguished as recorded by
  orientation/movement.
- **#X** — annotation gloss **#X-A**, class 1_curved (letter),
  finger-tips orientation, flexion orientation change, senses "x"
  (Dutch and English, no ellipsis).

**Ambiguities opened (3):**
1. **#Q handshape label** — descriptive class Baby_beak_open instead
   of a letter class; shape unresolved without a chart/video or the
   handshape definition (confidence low).
2. **#U supination** — whether the recorded supination change defines
   #U against #H/#N (same class N) or is a variant, and its exact
   start/end orientation, is unestablished (confidence low).
3. **#X variant field** — the #X-A suffix implies a variant (as with
   #G-A); whether a public #X-B exists and which form is citation is
   unresolved (confidence low).

**Gap (not an entry):** **#R** — gloss 3825 (between #Q 3824 and #S
3826) returns "The requested gloss does not exist" — a different
absence from #L's "not available for public viewing". No #R form is
documented or guessed. The letter sequence A–Y is now documented
except #L (not public) and #R (no gloss).

**Still unknown after today:** #Z unread; #L/#R forms; letter
location/orientation generally (tables are sparse for letters);
WERKEN (still no production page found); self-introduction sentence
pattern; previous variant ambiguities unchanged — no new evidence
for them today.

**Validation:** `tools/validate.py --self-test` passes (data valid,
16/16 mutation checks bite). akvarelo untouched (no akvarelo lexica
changed), so no `go vet`/`go test`. Roadmap counts updated
(234 documented, NGT 50). Committed locally, not pushed.

## 2026-12-26 — NGT (dse): fingerspelling finished (#Z) + modal/common verbs (WILLEN, KUNNEN, MOETEN, HEBBEN)

**Topic:** last fingerspelling letter, then learner step "common
verbs" (modal set first: want/can/must/have).

**Source used (licence re-checked at source this run):** Global
Signbank NGT dataset (signbank.cls.ru.nl). Dataset page re-read
2026-12-26: "A Creative Commons BY 4.0 International license applies
to all accessible lexical items"; example sentences are Corpus NGT
(Crasborn et al. 2020, 4th ed.) under CC BY-NC-SA 4.0; 6,742 public
glosses of 7,469 total. Evidence type for all of today's entries:
**description** (lexical-database phonology tables, read on the
production server); no video watched, no media copied. Pages were
read individually, not bulk-imported.

**Added (5 entries, `lexicon/ngt.json`, NGT 50 → 55):**
- **#Z** — handedness 1, dominant class **1** (letter), nondominant
  **B**, path movement Motivated shape, finger-tips orientation.
  The alphabet A–Z is now documented except #L (not public) and #R
  (gloss does not exist).
- **WILLEN** (WANT) — only WILLEN-B read (1 hand, class B, chest,
  final contact, palm orientation; senses incl. vinden/opinion and
  an oh/ach sense). No variant relation listed on its page.
- **KUNNEN** (CAN) — only KUNNEN-E read on production (2s, S/S,
  neutral space, supination; senses kunnen/kan/moeilijk). Example
  sentence source is a TYD/ZINinNGT/UvA dataset, not Corpus NGT.
- **MOETEN** (MUST) — A (1 hand, class 1, neutral space, downwards;
  homonyms BAAS-A/EISEN/KLOPT-D) and B (2t, class 1 on B weak hand,
  forwards into weak-hand palm) both read.
- **HEBBEN** (HAVE) — A/B/C/D all read, all one-handed; C carries
  an extra "I'll take over / I'll handle it / me" sense.

**Ambiguities opened (5):** #Z weak hand (B listed under
handedness 1, role unrecorded — same pattern as #D, cross-ref
added to #D; recurrence suggests a table convention, still
unresolved); WILLEN-A unseen (no production page found, no variant
relation on B); KUNNEN variant field A–D (C/D surfaced only on the
dev server — not used as evidence, HALLO precedent; A/B not found
on production); MOETEN A/B citation form and split; HEBBEN A–D
citation form and split. No ambiguity resolved today.

**Still unknown after today:** #L/#R forms; WILLEN-A and
KUNNEN-A–D production forms; WERKEN (still no production page
found); self-introduction sentence pattern; previous variant
ambiguities unchanged — no new evidence for them today.

**Validation:** `tools/validate.py --self-test` run after the
edits (result in the run report). akvarelo untouched (no akvarelo
lexica changed), so no `go vet`/`go test`. Roadmap counts updated
(239 documented, NGT 55). Committed locally, not pushed.

## 2026-12-27 — NGT (dse): common verbs MAKEN, GEVEN, LEREN, PAKKEN + negation NEE

**Topic:** learner step "common verbs" (continuation after modals),
plus first negation word.

**Source used (licence re-checked at source this run):** Global
Signbank NGT dataset (signbank.cls.ru.nl). Dataset page re-read
2026-12-27: "A Creative Commons BY 4.0 International license applies
to all accessible lexical items"; example sentences are Corpus NGT
(Crasborn et al. 2020, 4th ed.) under CC BY-NC-SA 4.0; 6,742 public
glosses of 7,469 total. Evidence type for all of today's entries:
**description** (lexical-database phonology tables, read on the
production server); no video watched, no media copied.

**Added (5 entries, `lexicon/ngt.json`, NGT 55 → 60):**
- **MAKEN** (MAKE) — 2s, Beak_open/Beak_open closing, neutral space,
  repeated; senses maken/werken/doen/gedaan + nat.
- **GEVEN** (GIVE) — all four variants A–D read (Money/B/Beak/S
  dominant class, towards-location, Weak Prop Yes).
- **LEREN** (LEARN) — A (T at forehead, repeated, rotation) vs B
  (2a B-on-B palm contact, dialect unknown).
- **PAKKEN** (TAKE) — only PAKKEN-B read (Beak_open closing,
  variable location; senses nemen/pakken).
- **NEE** (NO) — NEE-A, class N (letter), ipsilateral, repeated;
  senses niet/nee/ontkennen.

**Ambiguity partially resolved (1): WERKEN/DOEN.** No separate
public WERKEN or plain DOEN lemma found in earlier runs; MAKEN's
sense list explicitly includes werken and doen, so a documented
candidate form now exists. Still open: whether MAKEN is the
ordinary work citation form vs make/do, and its sense-2 nat/wet.

**Ambiguities opened (4):** GEVEN A–D citation form/object-type
split + Weak-Prop-under-handedness-1 (cf. #D/#Z); LEREN A/B
citation form and learn/teach directionality; PAKKEN-A existence;
NEE-B existence and negation scope/non-manuals (DOEN-NIET separate
lemma, unread).

**Still unknown after today:** #L/#R forms; WILLEN-A/KUNNEN-A–D;
self-introduction sentence pattern; JA and time words; previous
variant ambiguities unchanged — no new evidence for them today.

**Validation:** `tools/validate.py --self-test` run after the edits
(result in the run report). akvarelo untouched (no akvarelo lexica
changed), so no `go vet`/`go test`. Roadmap counts updated
(244 documented, NGT 60). Committed locally, not pushed.

## 2026-12-28 — NGT (dse): affirmation JA + time words NU, MORGEN, GISTEREN

**Topic:** JA (counterpart to yesterday's NEE) plus first time words,
from yesterday's queue.

**Source used (licence re-checked at source this run):** Global
Signbank NGT dataset (signbank.cls.ru.nl). Dataset page re-read
2026-12-28: "A Creative Commons BY 4.0 International license applies
to all accessible lexical items"; example sentences are Corpus NGT
(Crasborn et al. 2020, 4th ed.) under CC BY-NC-SA 4.0; 6,742 public
glosses of 7,469 total. Evidence type for all of today's entries:
**description** (lexical-database phonology tables, read on the
production server); no video watched, no media copied. JA-A and
MORGEN-C/F surfaced in the search index only on the dev server; their
production pages (same gloss IDs) were read instead — dev content
itself was not used as evidence (HALLO precedent).

**Added (4 entries, `lexicon/ngt.json`, NGT 60 → 64):**
- **JA** (YES) — JA-A read (class Y, neutral space, repeated,
  rotation; senses klopt/dat klopt/wel/ja). JA-B exists in the
  production lemma search, form unread.
- **NU** (NOW) — A (class 1, downwards, homonym PT:down, extra sense
  hier) vs B (class N letter/initialised, same movement).
- **MORGEN** (TOMORROW) — A/B/C/F read, all 1 hand at cheek moving
  forwards (A class A; B/C/F class 1, C arc+repeated and Groningen,
  F circle+repeated); D named in search, unread; no E. Dutch morgen
  'morning' is not a sense of any variant read (that is OCHTEND).
- **GISTEREN** (YESTERDAY) — single lemma, form identical to
  ACHTER-A (behind): class A, shoulder, backwards; mutual homonyms.
  Learner observation: backwards = past vs MORGEN forwards = future
  timeline; not stated in the tables.

**Gap (not an entry):** **VANDAAG** (TODAY) — production lemma search
returns exactly 1 match (English TODAY / Dutch VANDAAG) but its sign
page was not reached this run, so no form is documented or guessed;
queued for next run.

**Ambiguities opened (4):** JA A/B split + manual-vs-head-nod share;
NU A/B citation form (pointing-derived vs initialised is observation
only); MORGEN five-variant field (D unread) and citation form;
GISTEREN whether yesterday extends to ACHTER-B/C (unread). No
ambiguity resolved today.

**Still unknown after today:** VANDAAG form; JA-B and MORGEN-D forms;
#L/#R forms; WILLEN-A/KUNNEN-A–D; self-introduction sentence
pattern; previous variant ambiguities unchanged — no new evidence
for them today.

**Validation:** `tools/validate.py --self-test` passes (data valid,
16/16 mutation checks bite). akvarelo untouched (no akvarelo lexica
changed), so no `go vet`/`go test`. Roadmap counts updated
(248 documented, NGT 64). Committed locally, not pushed.

## 2026-12-28 (run 2) — NGT (dse): time words OCHTEND, AVOND, DAG, WEEK

**Topic:** continuation of run 1's time-word queue (parts of the day
and calendar units), same day second scheduled run.

**Source used (licence re-checked at source this run):** Global
Signbank NGT dataset (signbank.cls.ru.nl). Dataset page re-read
2026-12-28: "A Creative Commons BY 4.0 International license applies
to all accessible lexical items"; example sentences are Corpus NGT
(Crasborn et al. 2020, 4th ed.) under CC BY-NC-SA 4.0; 6,742 public
glosses of 7,469 total. Evidence type for all of today's entries:
**description** (lexical-database phonology tables, read on the
production server); no video watched, no media copied.

**Added (4 entries, `lexicon/ngt.json`, NGT 64 → 68):**
- **OCHTEND** (MORNING) — A/B/C read (A class B neutral space
  upwards; B Beak_spread opening upwards; C class O at head, arc
  forwards, also dag); D named as variant but gloss 1187 is not
  public. This is the morning sense of Dutch morgen.
- **AVOND** (EVENING) — A read (2s B/B, neutral space,
  contralateral, ulnar flexion; senses incl. donker); B exists per
  Multilingual Sign Language Wordnet index (ngt.389), form unread.
- **DAG** (DAY) — DAG-A read (class 1 at cheek, initial contact,
  no movement row); no variants listed on the page.
- **WEEK** (WEEK) — unsuffixed, Baby_C downwards; corpus example
  twee weken read; WEEK+getal compound seen in search, unread.

**Gap (still not an entry):** **VANDAAG** (TODAY) — again only a
dev-server page surfaced (signbank-dev, gloss 49962); dev content
not used as evidence (HALLO precedent), so the form stays
undocumented and queued. NACHT page also not reached.

**Ambiguities opened (4):** OCHTEND A/B/C citation form + D not
public + milieu/bloeien sense extensions; AVOND A/B split and
donker-vs-NACHT boundary; DAG variant existence and DAG/VANDAAG
relation; WEEK numeral incorporation (WEEK+1..7). No ambiguity
resolved today; previous variant ambiguities unchanged.

**Still unknown after today:** VANDAAG and NACHT forms; JA-B and
MORGEN-D forms; #L/#R forms; WILLEN-A/KUNNEN-A–D;
self-introduction sentence pattern.

**Validation:** `tools/validate.py --self-test` passes (data valid,
16/16 mutation checks bite). akvarelo untouched (no akvarelo lexica
changed), so no `go vet`/`go test`. Roadmap counts updated
(252 documented, NGT 68). Committed locally, not pushed.

## 2026-12-29 — NGT (dse): time words WEEKEND, MAAND, JAAR + first weekday MAANDAG

**Topic:** continuation of the time-word queue (calendar units),
plus the first weekday. VANDAAG and NACHT were re-checked first:
neither surfaced on a production page this run (VANDAAG still
dev-server only), so both stay undocumented and queued.

**Source used (licence re-checked at source this run):** Global
Signbank NGT dataset (signbank.cls.ru.nl). Dataset page re-read
2026-12-29: "A Creative Commons BY 4.0 International license
applies to all accessible lexical items"; example sentences are
Corpus NGT (Crasborn et al. 2020, 4th ed.) under CC BY-NC-SA 4.0;
6,742 public glosses of 7,469 total. Evidence type for all of
today's entries: **description** (lexical-database phonology
tables, read on the production server); no video watched, no
media copied.

**Added (4 entries, `lexicon/ngt.json`, NGT 68 → 72):**
- **WEEKEND** — A (2a S/B, contralateral, repeated; blend of
  ZATERDAG + ZONDAG-A handshapes; corpus example "afgelopen
  weekend") vs B (1 hand, class W, ipsilateral). WEEKEND-C
  surfaced only on the dev server, not used.
- **MAAND** (MONTH) — all four variants A–D read: one-handed
  class-1 A (neutral space; also tijd/overdag; homonyms
  NIET-A/TOT-B/FOUT-B/TIJD-B) and B (cheekbone, also dag);
  two-handed C (A on B palm, brush, plain maand) and D
  (Baby_C on B palm, also week).
- **JAAR** (YEAR) — B/C two-handed S/S (B contralateral final
  contact, corpus example "vier jaar"; C above weak hand,
  circle) vs D/E one-handed Y-initial (D Y>R letter-marked,
  E Y arc + supination). No JAAR-A/F on production; JAAR-G
  dev-only, not used.
- **MAANDAG** (MONDAY) — only MAANDAG-B read (class M letter,
  neutral space, no movement row; senses maandag + maart).

**Ambiguities opened (4):** WEEKEND A/B citation form (+ C
dev-only); MAAND A–D citation form and sense distribution
(tijd/dag/week overlaps); JAAR B–E citation form and A/F
existence; MAANDAG-A existence, Monday/March disambiguation,
and how MAANDAG-B differs from plain #M in production. No
ambiguity resolved today; previous variant ambiguities
unchanged.

**Still unknown after today:** VANDAAG and NACHT forms; JA-B and
MORGEN-D forms; remaining weekdays/month names (ZATERDAG and
ZONDAG-A queued via WEEKEND-A's blend); #L/#R forms;
WILLEN-A/KUNNEN-A–D; self-introduction sentence pattern.

**Validation:** `tools/validate.py --self-test` passes (data
valid, 16/16 mutation checks bite). akvarelo untouched (no
akvarelo lexica changed), so no `go vet`/`go test`. Roadmap
counts updated (256 documented, NGT 72). Committed locally, not
pushed.

## 2026-12-30 — NGT (dse): weekdays DINSDAG–ZATERDAG + NACHT gap closed

**Topic:** remaining weekdays after MAANDAG (2026-12-29), plus re-check
of the open VANDAAG/NACHT gaps. VANDAAG still surfaces no production
page; NACHT-A did, closing that gap.

**Source used (licence re-checked at source this run):** Global
Signbank NGT dataset (signbank.cls.ru.nl). Dataset page re-read
2026-12-30: "A Creative Commons BY 4.0 International license applies
to all accessible lexical items"; example sentences are Corpus NGT
(Crasborn et al. 2020, 4th ed.) under CC BY-NC-SA 4.0; 6,742 public
glosses of 7,469 total. Evidence type for all of today's entries:
**description** (lexical-database phonology tables, read on the
production server); no video watched, no media copied.

**Added (6 entries, `lexicon/ngt.json`, NGT 72 → 78; total 10,929):**
- **DINSDAG** (TUESDAY) — A only (1 hand, class B, chest, continuous
  contact, downwards).
- **WOENSDAG** (WEDNESDAY) — A (2a B-on-B, final contact, repeated)
  vs B (1 hand, class W, neutral space, repeated, rotation).
- **DONDERDAG** (THURSDAY) — only B read (class D letter-marked,
  neutral space, repeated circle).
- **VRIJDAG** (FRIDAY) — A (class B, chest, continuous, repeated
  circle) vs B (class V, neutral space, circle).
- **ZATERDAG** (SATURDAY) — unsuffixed, 2s S/S, contralateral,
  repeated; consistent with WEEKEND-A's blend handshape.
- **NACHT** (NIGHT) — A (B_curved at forehead, continuous,
  contralateral, supination; senses nacht/donker).

**Ambiguity resolved (1, partially): NACHT / AVOND donker boundary.**
NACHT-A read on production after repeated misses, so a separate night
sign exists and the `night` concept flipped gap → documented
(validator-enforced flip, done in `data/concepts.json`; roadmap,
languages/ngt.md and gaps.md §11 updated: three NGT concept gaps
remain — VANDAAG, GAAN, WERKEN). Still open: donker is listed under
both AVOND-A and NACHT-A, so its distribution is unresolved; AVOND
and WEEKEND entry notes updated with today's evidence.

**Ambiguities opened (5):** DINSDAG-B existence; WOENSDAG A/B and
VRIJDAG A/B citation forms (initialised-letter variants vs chest-B /
two-handed patterns — learner observation, not stated in tables);
DONDERDAG-A existence; ZATERDAG suffixed variants; NACHT-B existence.
**Gap (not an entry): ZONDAG** (SUNDAY) — ZONDAG-A named in
WEEKEND-A's blend table but its own page not reached; form unclaimed,
queued. Weekdays now documented Mon–Sat, Sunday open.

**Still unknown after today:** ZONDAG and VANDAAG forms; JA-B and
MORGEN-D forms; #L/#R forms; WILLEN-A/KUNNEN-A–D; month names;
self-introduction sentence pattern; previous variant ambiguities
unchanged.

**Validation:** `tools/validate.py --self-test` run after the edits
(result in the run report). akvarelo NGT render lexicon regenerated
(`tools/gen-ngt-render-lexicon.py`) so the new entries render;
go vet + go test in akvarelo. Roadmap counts updated (10,929
documented, NGT 78). Committed locally, not pushed.

## 2026-12-31 — NGT (dse): ZONDAG (weekdays complete) + month names JANUARI, MAART, MEI, JUNI, JULI, DECEMBER

**Topic:** last weekday, then month names (calendar units
continuation). VANDAAG was re-checked first: still only a
dev-server page surfaces (gloss 49962), dev content not used as
evidence (HALLO precedent), so it stays undocumented and queued.
FEBRUARI likewise surfaced only as a dev-server FEBRUARI-B page
and was not used; APRIL found no production page this run.

**Source used (licence re-checked at source this run):** Global
Signbank NGT dataset (signbank.cls.ru.nl). Dataset page re-read
2026-12-31: "A Creative Commons BY 4.0 International license
applies to all accessible lexical items"; example sentences are
Corpus NGT (Crasborn et al. 2020, 4th ed.) under CC BY-NC-SA 4.0;
6,742 public glosses of 7,469 total. Evidence type for all of
today's entries: **description** (lexical-database phonology
tables, read on the production server); no video watched, no
media copied. ZONDAG-A was reached by following the blend-table
link from WEEKEND-A's production page.

**Added (7 entries, `lexicon/ngt.json`, NGT 78 → 85; total
10,936):**
- **ZONDAG** (SUNDAY) — A only (2s B/B, neutral space,
  continuous contact, palm orientation, no movement row; senses
  zondag/bidden). Weekdays Mon–Sun now all documented; WEEKEND
  entry note updated (blend B hand matches).
- **JANUARI** (JANUARY) — A (2a Beak_open circling on weak B
  palm) vs B (1 hand, class I, supination; initialisation NOT
  claimed, page does not mark letter).
- **MAART** (MARCH) — A only (2s Beak_open/Beak_open closing,
  ipsilateral; senses maart/thaw/melt/diarree). MAANDAG entry
  note updated: March now has two candidate forms (this vs the
  M-initialised maart sense under MAANDAG-B).
- **MEI** (MAY) — only B read (1 hand, Beak_open closing,
  neutral space, no movement row; confidence low).
- **JUNI** (JUNE) — A (B at chest, also lang), B (sequence
  #J + #N, no own phonology), D (letter-marked I > N, neutral
  space to nose, supination).
- **JULI** (JULY) — A only (class B at cheek, forwards,
  repeated).
- **DECEMBER** (DECEMBER) — A (initialised class D letter,
  circle) vs B (C2_spread curving, repeated circles at
  forehead).

**Ambiguities opened (7):** ZONDAG-B existence + Sunday/pray
disambiguation; JANUARI A/B, JUNI A/B/D and DECEMBER A/B
citation forms; MAART-B and MEI-A and JULI-B existence; JUNI-C
existence (suffix sequence implies one); MAART vs MAANDAG-B
maart-sense ordinary month form. No ambiguity resolved today;
previous variant ambiguities unchanged.

**Still unknown after today:** months FEBRUARI, APRIL, AUGUSTUS,
SEPTEMBER, OKTOBER, NOVEMBER; VANDAAG form; JA-B and MORGEN-D
forms; #L/#R forms; WILLEN-A/KUNNEN-A–D; self-introduction
sentence pattern.

**Validation:** `tools/validate.py --self-test` passes (data
valid, 21/21 mutation checks bite). akvarelo NGT render lexicon
regenerated (`tools/gen-ngt-render-lexicon.py`) so the new
entries render; go vet + go test in akvarelo. Roadmap counts
updated (10,936 documented, NGT 85). Committed locally, not
pushed.

## 2027-01-01 — NGT (dse): month names FEBRUARI, AUGUSTUS, SEPTEMBER, OKTOBER, NOVEMBER; JUNI-C read

**Topic:** remaining month names from yesterday's queue. VANDAAG
re-checked: still no production page. APRIL: production lemma
search returns exactly 1 match (unsuffixed APRIL) but its gloss
page was not reached this run, so no April form is documented or
guessed; queued. FEBRUARI-B and AUGUSTUS surfaced first as
dev-server pages; their gloss IDs led to the production pages
read today — dev content itself not used as evidence (HALLO
precedent). A production lemma search named the full variant
fields: FEBRUARI-A/B, SEPTEMBER-A/B, OKTOBER-A/B,
NOVEMBER-A/B/C, AUGUSTUS unsuffixed.

**Source used (licence re-checked at source this run):** Global
Signbank NGT dataset (signbank.cls.ru.nl). Dataset page re-read
2027-01-01: "A Creative Commons BY 4.0 International license
applies to all accessible lexical items"; example sentences are
Corpus NGT (Crasborn et al. 2020, 4th ed.) under CC BY-NC-SA 4.0;
6,742 public glosses of 7,469 total. Evidence type for all of
today's entries: **description** (lexical-database phonology
tables, read on the production server); no video watched, no
media copied.

**Added (5 entries, `lexicon/ngt.json`, NGT 85 → 90; total
10,941):**
- **FEBRUARI** — only B read (letter-marked class F, neutral
  space, circle path, strong-hand-letter Yes); A named in
  production search + wordnet index (ngt.83), unread.
- **AUGUSTUS** — unsuffixed lemma (2s B/B bending at shoulder,
  repeated) plus ZOMER-B, whose sense 2 is augustus (2s 5/5,
  backwards, alternating): summer/August one form, as listed.
- **SEPTEMBER** — only A read (2s B/B bending, neutral space,
  no movement row; senses september/uitdagend); B named, unread.
- **OKTOBER** — only B read (class O, neutral space, circle;
  O not letter-marked on the page); A named + wordnet ngt.446,
  unread.
- **NOVEMBER** — only B read (class N, neutral space, circle;
  N not letter-marked); A and C named, unread.
Learner observation, marked as such on the entries:
FEBRUARI-B/OKTOBER-B/NOVEMBER-B share an initial-plus-circle
pattern (initial letter handshape, neutral space, circle path),
suggesting a systematic initialised month series next to the
non-initialised A forms; SEPTEMBER-A/AUGUSTUS instead share a
B/B bending pattern. The tables state neither system.

**Ambiguity resolved (1): JUNI-C.** Yesterday's open question —
whether a public JUNI-C exists — is closed: gloss 2303 read on
production (1 hand, class 1, nose, initial contact, back
relative orientation). JUNI entry updated; variant field is
A/B/C/D, all documented; citation form still open.

**Ambiguities opened (5):** FEBRUARI-A, SEPTEMBER-B, OKTOBER-A
and NOVEMBER-A/C forms (all named in production search, pages
not reached) and each month's citation form; AUGUSTUS vs
ZOMER-B ordinary August form; SEPTEMBER September/challenging
disambiguation. **Gap (not an entry): APRIL** — lemma exists
(1 production match), form unread. Months now documented
Jan–Dec except APRIL's form.

**Still unknown after today:** APRIL and VANDAAG forms; JA-B and
MORGEN-D forms; unread month A-variants; #L/#R forms;
WILLEN-A/KUNNEN-A–D; self-introduction sentence pattern;
previous variant ambiguities otherwise unchanged.

**Validation:** `tools/validate.py --self-test` passes (data
valid, 21/21 mutation checks bite). akvarelo NGT render lexicon
regenerated (`tools/gen-ngt-render-lexicon.py`) so the new
entries render; go vet + go test in akvarelo. Roadmap counts
updated (10,941 documented, NGT 90). Committed locally, not
pushed.

## 2027-01-02 — NGT (dse): APRIL + VANDAAG (gap closed); JA-B, MORGEN-D and unread month variants read

**Topic:** closing the calendar queue — every queued unread page
was reached on production this run (9 pages).

**Source used (licence re-checked at source this run):** Global
Signbank NGT dataset (signbank.cls.ru.nl). Dataset page re-read
2027-01-02: "A Creative Commons BY 4.0 International license
applies to all accessible lexical items"; example sentences are
Corpus NGT (Crasborn et al. 2020, 4th ed.) under CC BY-NC-SA 4.0;
6,742 public glosses of 7,469 total. Evidence type for all of
today's entries: **description** (lexical-database phonology
tables, read on the production server); no video watched, no
media copied, no dev-server content used.

**Added (2 entries, `lexicon/ngt.json`, NGT 90 → 92; total
10,943):**
- **APRIL** — unsuffixed (2s B/B, neutral space, final contact,
  repeated; homonym BELOVEN-B). Months Jan–Dec now all documented.
- **VANDAAG** (TODAY) — production page gloss 49962 finally
  reached (2s G/G, neutral space, not repeated; senses
  vandaag/beneden/hier/nu). Concept status flipped gap →
  documented (validator-enforced; `tools/gen-concepts.py` also
  caught up for NACHT, whose generator entry was stale, and the
  validator self-test mutation moved VANDAAG → GAAN). Remaining
  NGT concept gaps: GAAN, WERKEN. Akvarelo fallback tests/app
  text moved their exemplar gap VANDAAG → GAAN accordingly.

**Ambiguities resolved/partially resolved (7):** JA-B (S,
flexion, ja knikken sense), MORGEN-D (class 1 in neutral space —
the only MORGEN variant not at the cheek), FEBRUARI-A (2s S/S,
homonym HERFST-B), SEPTEMBER-B (2s 1/1 repeated), OKTOBER-A (2a
1/1 towards signer), NOVEMBER-A (2a S/S towards signer) and
NOVEMBER-C (2s B/B) all read; variant fields for JA, MORGEN,
FEBRUARI, SEPTEMBER, OKTOBER, NOVEMBER are now fully documented.
Learner observation: the two-handed A forms vs initialised
circle B forms month pattern holds for FEBRUARI/OKTOBER/NOVEMBER.
Still open everywhere: citation forms; VANDAAG today/down/here/
now disambiguation and VANDAAG-vs-NU; APRIL-vs-BELOVEN-B.

**Still unknown after today:** GAAN/WERKEN forms (concept gaps);
#L/#R forms; WILLEN-A/KUNNEN-A–D; self-introduction sentence
pattern; seasons/family/colours not started.

**Validation:** `tools/validate.py --self-test` passes.
akvarelo NGT render + fallback lexica regenerated; go vet + go
test in akvarelo pass. Roadmap counts updated (10,943
documented, NGT 92). Committed locally, not pushed.
