# ASL — American Sign Language

- **ISO 639-3:** `ase` · alias `asl`
- **Gloss labels:** English
- **Mouthing:** English
- **Fingerspelling:** one-handed; charset A–Z. Lexicalised fingerspelling
  is common, so `FS-` duration/rate matters; `#BACK` is a loan sign,
  parsed as gloss `LOAN-BACK`, distinct from `FS-BACK`.
- **Status:** engine `schematic-unvalidated`.

## Grammar features that stress the format

- **Topic–comment structure** with raised brows and a pause over the
  topic; the same brow-raise marks yes/no questions and conditionals, so
  `[topic …]`, `[? …]` and `[cond …]` must differ in scope behaviour, not
  just in name. Wh-signs typically come last, with furrowed brows over the
  question span.
- **Negation** by headshake, a manual negator, or both; the headshake
  often spreads across the clause — again a scope fact, not decoration.
- **Directional (agreeing) verbs** carry subject and object in their path
  between loci (`GIVE(a>b)`); plain verbs do not inflect this way, so the
  lexicon must say which class a verb is before the format can check it.
- **Classifiers** by handshape class (person, vehicle, flat surface…)
  moving through space for location, movement and handling; two-handed
  classifier interaction is where one token per hand starts to strain.
- **Role shift / constructed action:** body and gaze shift mark whose
  perspective is signed; gradations between narration and full role shift
  have no marker yet.
- **Name-signs** are community-given lexical items. ASL particularity,
  declared in this pack (`name_sign_convention: gloss+handshape`): a name
  sign is conventionally a (gloss, handshape) pair, written
  `NAME-SIGN…^hs:<value>` or carried in the entry's `handshape` field.
  This is an ASL rule, not a SignScore core default — other packs do not
  inherit it. See the worked example for two of them in the wild.

## Sources (licence checked at source, 2026-12-17)

- **ASL-LEX 2.0** (SDSU / Boston University / Tufts) — lexical and
  phonological database for 2,723 signs, with ID-glosses designed for
  corpus compatibility and cross-references to ASL Signbank and SLAAASh.
  Licence, rechecked 2026-12-30: the download page and the OSF node
  (osf.io/zpha4) licence metadata say **CC BY 4.0** for the database;
  the project website footer/GitHub README and the Hamburg SL Data
  Compendium say **CC BY-NC 4.0**. SignScore proceeds under the more
  restrictive CC BY-NC 4.0 terms until the maintainers resolve it:
  imported entries carry the NC carve-out, no commercial use. Sign
  reference videos are © ASL-LEX.org, link-only, never copied. Cite
  Sehyr et al. (2021) and Caselli et al. (2017).
  <https://asl-lex.org/download.html>
- **Database import (2026-12-30):** all 2,723 ASL-LEX rows imported
  by `tools/import-asl-lex.py` as documented-from-database entries
  (`placeholder: true, validated: false`, phonology record per entry,
  orientation absent from source and flagged). 9 gloss collisions
  with the Conversation-1 entries keep the transcript entry and gain
  the ASL-LEX record as a candidate; 4 duplicate EntryIDs get `-2`
  suffixes. ASL dictionary: 2,730 entries, 0 signer-validated.
- **ASL Signbank** (Haskins/Yale) and **SLAAASh** (UConn) — cross-referenced
  from ASL-LEX; check each site's terms before reuse.
- No large open ASL corpus comparable to Corpus NGT/LSFB exists yet;
  ASL-LEX was explicitly designed to complement one when it arrives. That
  absence is itself a finding for annotation work.

## Worked example

[examples/asl-conversation-1.md](../examples/asl-conversation-1.md): a real
36.7-second teaching conversation transcribed frame by frame, with
confidence per turn. It is the one place in this repository where gloss
labels come from observed signing rather than documentation — and it
exposes two format gaps directly (shoulder-tap and handshake have no token
type; name-signs are representable as (gloss, handshape) since 2026-12-17,
but their bearers stay unidentified).

## Can / cannot express yet

Can: the full surface syntax, loan-sign vs fingerspelling distinction,
role-shifted dialogue, question/negation/topic scopes as brackets.
Cannot: validated forms (every entry is a placeholder), orientation
(absent from ASL-LEX, neutral in the rig and flagged), measured
non-manual scope, name-sign identities, interaction tokens, classifier
interaction, aspect beyond repetition. ASL is the largest donor in
concept-keyed fallback (`data/concepts.json`: 49 ASL forms mapped over
45 concepts, e.g. `TODAY` for NGT's `VANDAAG` gap via `^fb:ase`);
borrowing renders the ASL form marked fallback and documents nothing
in the target language. Donor ambiguity is kept, not merged:
`EAT-1`/`EAT-2` and `LIVE-1`/`LIVE-2` are separate mapped forms.
ASL-LEX is the proof-of-concept
database import — labels and phonological coding with credit under
adopted CC BY-NC 4.0; videos stay theirs. Next calibration step:
3D-LEX and StudioGalt mocap calibration done 2026-12-30
(gaps.md tables; StudioGalt audited subset empty, hearing signer,
unaudited motions labelled as such).
