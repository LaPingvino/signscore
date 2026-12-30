#!/usr/bin/env python3
"""Generate / check data/concepts.json: concept-keyed fallback mappings.

A concept links gloss forms across languages (engine codes ase/dse/lpsl/gsg/ils)
so that a renderer may, only on explicit opt-in (`GLOSS^fb:<donor-code>`,
see docs/format.md), borrow a donor language's documented form for a
target gloss that is a known gap. Fallback is a gap/invitation, never
documentation: a gap form has an evidenced label but no documented form
in its own language, and borrowing never changes documented counts.

The curated table below is the source; data/concepts.json is generated.
Only mappings evidenced by senses/glosses in our own lexicon entries are
listed. luka pona forms are listed only where the gloss meaning is
standard Toki Pona core vocabulary (stated in each evidence string);
the form itself is the documented dictionary entry. Target labels are
never invented: a gap gloss appears only where a lemma/sense is
evidenced in the learner log / entry notes but no public production
form was reached.

Usage:
  python3 tools/gen-concepts.py           # regenerate data/concepts.json
  python3 tools/gen-concepts.py --check   # validate rules + no drift
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

# Engine code -> lexicon file. Language keys in concepts.json are engine
# codes, exactly as the renderer (Akvarelo) consumes them.
LEXICON_FILES = {"ase": "lexicon/asl.json", "dse": "lexicon/ngt.json",
                 "lpsl": "lexicon/lukapona.json",
                 "gsg": "lexicon/dgs.json", "ils": "lexicon/ils.json"}

NOTE = ("Concept-keyed fallback mappings across ase/dse/lpsl/gsg/ils. A form with "
        "status 'gap' has an evidenced gloss label but no documented form "
        "in that language; borrowing a donor form via explicit ^fb:<donor> "
        "opt-in is a gap/invitation, never documentation, and never "
        "changes documented counts. Multiple forms per language preserve "
        "ambiguity; no form here is signer-validated.")


def _form(gloss, status, evidence):
    return {"gloss": gloss, "status": status, "evidence": evidence}


def A(gloss, sense):
    """Documented ASL (ase) form; sense = gloss/sense as in our entry."""
    return _form(gloss, "documented",
                 f"ASL entry {gloss} in lexicon/asl.json; sense/gloss: {sense}")


def N(gloss, sense):
    """Documented NGT (dse) form; sense = senses as in our entry."""
    return _form(gloss, "documented",
                 f"NGT entry {gloss} in lexicon/ngt.json; senses: {sense}")


def L(gloss, sense):
    """Documented luka pona (lpsl) form, Toki Pona core sense only."""
    return _form(gloss, "documented",
                 f"luka pona entry {gloss} in lexicon/lukapona.json; "
                 f"Toki Pona core sense: {sense} (standard core gloss "
                 "meaning; form as documented in the entry)")


def gap(gloss, evidence):
    return _form(gloss, "gap", evidence)


def C(cid, label, forms, provenance):
    return {"id": cid, "label": label, "forms": forms,
            "provenance": ("mapping seeded from English senses in "
                           "documented entries; " + provenance)}


CONCEPTS = [
    # --- greetings / interaction / questions ---
    C("hello", "hello",
      {"ase": [A("HELLO", "hello (Conversation-1 transcript entry, "
                          "ASL-LEX candidate attached)")],
       "dse": [N("HALLO", "hallo/hello; three candidates A/B/C, citation "
                          "form open in entry")],
       "lpsl": [L("TOKI", "talk, speak; greeting use 'toki!' (spans "
                          "talk/language, not hello alone)")]},
      "greeting anchored on HALLO/HELLO English sense; TOKI is the "
      "nearest core form and spans more than greeting."),
    C("yes", "yes",
      {"ase": [A("YES", "yes (transcript entry, ASL-LEX candidate)")],
       "dse": [N("JA", "klopt/dat klopt/wel/ja (yes); JA-B form unread, "
                       "ambiguity open in entry")]},
      "affirmation pair JA/YES; no luka pona form listed (no core yes "
      "word), none invented."),
    C("no", "no",
      {"ase": [A("NO", "no")],
       "dse": [N("NEE", "no/not/deny (NEE-A read)")],
       "lpsl": [L("ALA", "no, not, none; negation sign in entry")]},
      "negation word across all three; scope behaviour stays per-language."),
    C("what", "what",
      {"ase": [A("WHAT", "what (transcript entry)")],
       "dse": [N("WAT", "wat/what (WAT-B read)")],
       "lpsl": [L("SEME", "what, which; wh-question word, clause-final "
                          "in entry grammar")]},
      "wh-word; SEME spans what/which."),
    C("where", "where",
      {"ase": [A("WHERE", "where")],
       "dse": [N("WAAR", "waar/where (WAAR-A read); open sense split "
                         "noted in entry")]},
      "wh-word; no single core luka pona form (ma seme is a phrase), "
      "none listed."),
    C("who", "who",
      {"ase": [A("WHO", "who (Signbank WHObent)")],
       "dse": [N("WIE", "wie/who; candidates WIE-C and a second form, "
                        "split open in entry")]},
      "wh-word; no single core luka pona form (jan seme is a phrase), "
      "none listed."),
    C("how", "how",
      {"ase": [A("HOW", "how (transcript entry, ASL-LEX candidate)")],
       "dse": [N("HOE", "hoe/how (HOE-C read)")]},
      "wh-word; no single core luka pona form (nasin seme is a phrase), "
      "none listed."),
    C("name", "name",
      {"ase": [A("NAME", "name (transcript entry, ASL-LEX candidate)")],
       "dse": [N("NAAM", "naam/heten (name/be called); nine variants "
                         "A-I, citation form open in entry")],
       "lpsl": [L("NIMI", "name, word")]},
      "introductions word; NAAM variant field preserved in entry, one "
      "lemma listed here."),
    C("pointing", "pointing",
      {"ase": [A("POINT", "point (noun)"),
               A("POINT-INDEX", "point (verb, index pointing)")],
       "dse": [N("PT", "pointing/pronominal reference lemma PT; chest "
                       "point ik/mij/mijn, variable point jij/hij/zij; "
                       "no separate IK/JIJ lemmas")],
       "lpsl": [L("NI", "this, that; the pointing/index sign, binds "
                        "loci NI(a)/NI(b) in entry")]},
      "person reference is pointing in NGT (PT) and luka pona (NI); "
      "ASL noun/verb pair kept as two forms, ambiguity preserved."),
    # --- time ---
    C("today", "today",
      {"ase": [A("TODAY", "today")],
       "dse": [gap("VANDAAG",
                   "learner log/NGT page: VANDAAG lemma exists (production "
                   "lemma search returns English TODAY / Dutch VANDAAG; "
                   "only a dev-server page surfaced, not used as form "
                   "evidence), no public production page reached; form "
                   "undocumented. DAG (day) is documented and distinct.")]},
      "gap concept: VANDAAG label evidenced, form undocumented; donor "
      "borrowing is an invitation to document it, never documentation."),
    C("night", "night",
      {"ase": [A("NIGHT", "night")],
       "dse": [gap("NACHT",
                   "learner log: NACHT page not reached on production in "
                   "repeated runs; form undocumented. AVOND (evening, "
                   "senses incl. donker/dark) is documented and distinct; "
                   "donker-vs-NACHT boundary open in AVOND entry.")],
       "lpsl": [L("PIMEJA", "dark, night, black (spans dark/black, not "
                            "night alone)")]},
      "gap concept: NACHT label evidenced in learner log queue, form "
      "undocumented."),
    C("morning", "morning",
      {"ase": [A("MORNING", "morning")],
       "dse": [N("OCHTEND", "ochtend/morning; candidates A/B/C, D not "
                            "public, citation form open in entry")]},
      "morning sense of Dutch morgen is OCHTEND; MORGEN is tomorrow only."),
    C("evening", "evening",
      {"ase": [A("EVENING", "evening (entry's Signbank id is NIGHT; "
                            "evening/night boundary as recorded, not "
                            "resolved here)")],
       "dse": [N("AVOND", "avond/evening incl. donker sense; only "
                          "AVOND-A read, B unread")]},
      "evening pair; ASL EVENING/NIGHT overlap flagged in evidence, "
      "NACHT gap stays separate."),
    C("day", "day",
      {"ase": [A("DAY", "day")],
       "dse": [N("DAG", "dag/day (DAG-A read, no variants listed)")],
       "lpsl": [L("SUNO", "sun, day (spans sun/day)")]},
      "day unit; DAG is not VANDAAG (today), SUNO spans sun."),
    C("now", "now",
      {"ase": [A("NOW", "now")],
       "dse": [N("NU", "nu/now; A (also hier/here) vs B initialised, "
                       "citation form open in entry")]},
      "time word; no single core luka pona form (tenpo ni is a phrase), "
      "none listed."),
    C("tomorrow", "tomorrow",
      {"ase": [A("TOMORROW", "tomorrow")],
       "dse": [N("MORGEN", "morgen/tomorrow only in every variant read "
                           "(A/B/C/F, D unread); morning is OCHTEND")]},
      "tomorrow pair; Dutch morgen polysemy explicitly not carried over."),
    C("yesterday", "yesterday",
      {"ase": [A("YESTERDAY", "yesterday")],
       "dse": [N("GISTEREN", "gisteren/yesterday; form identical to "
                             "ACHTER-A (behind), mutual homonyms in entry")]},
      "yesterday pair; no single core luka pona form, none listed."),
    C("week", "week",
      {"ase": [A("WEEK", "week")],
       "dse": [N("WEEK", "week; corpus example twee weken in entry")]},
      "calendar unit; same gloss label, different languages/forms."),
    C("weekend", "weekend",
      {"ase": [A("WEEKEND-2", "weekend (only the -2 entry exists in our "
                              "ASL lexicon; no plain WEEKEND)")],
       "dse": [N("WEEKEND", "weekend; A blend of ZATERDAG+ZONDAG-A "
                            "handshapes vs B, citation form open")]},
      "weekend pair; ASL -2 suffix preserved, not normalised away."),
    C("month", "month",
      {"ase": [A("MONTH", "month")],
       "dse": [N("MAAND", "maand/month; variants A-D read, A also "
                          "tijd/overdag, citation form open in entry")],
       "lpsl": [L("MUN", "moon, month (spans moon/month)")]},
      "calendar unit; MUN spans moon."),
    C("year", "year",
      {"ase": [A("YEAR", "year")],
       "dse": [N("JAAR", "jaar/year; variants B-E read, citation form "
                         "open in entry")]},
      "calendar unit; no single core luka pona form, none listed."),
    C("monday", "Monday",
      {"ase": [A("MONDAY", "Monday")],
       "dse": [N("MAANDAG", "maandag/Monday (also maart/March sense); "
                            "only MAANDAG-B read")]},
      "first weekday documented in NGT; Monday/March ambiguity in entry."),
    # --- common verbs ---
    C("eat", "eat",
      {"ase": [A("EAT-1", "eat (Signbank EAT)"),
               A("EAT-2", "eat (Signbank EAT); EAT-1/EAT-2 distinction "
                          "not stated in our entries, ambiguity kept")],
       "dse": [N("ETEN", "eten/eat, also food noun in corpus example; "
                         "two candidates A/B, split open in entry")],
       "lpsl": [L("MOKU", "eat, drink, consume (spans eat/drink)")]},
      "ASL EAT-1/EAT-2 both listed; renderer must not silently merge."),
    C("drink", "drink",
      {"ase": [A("DRINK", "drink (noun in entry's lexical class)")],
       "dse": [N("DRINKEN", "drinken/slok/teug (drink); DRINKEN-A plain "
                            "sense, B-F beverage-specific splits in entry")]},
      "drink pair; MOKU spans eat/drink and is listed under eat only, "
      "not duplicated here."),
    C("go", "go",
      {"ase": [A("GO", "go (Signbank GOix)")],
       "dse": [gap("GAAN",
                   "learner log/GAAN-NAAR entry: production search for "
                   "GAAN returned matches but no public exact GAAN, "
                   "GAAN-A or GAAN-B lemma; plain go form undocumented. "
                   "GAAN-NAAR (go-to) is documented and distinct, see "
                   "go-to concept.")],
       "lpsl": [L("TAWA", "go to, move, travel; directional between "
                          "loci in entry (spans go/go-to)")]},
      "gap concept: GAAN label evidenced, plain form undocumented; "
      "GAAN-NAAR must not be passed off as plain go."),
    C("go-to", "go to",
      {"dse": [N("GAAN-NAAR", "gaan-naar/go-to, directional form; "
                              "school-going corpus examples in entry; "
                              "not a plain intransitive go citation form")],
       "lpsl": [L("TAWA", "go to, move; directional between loci in "
                          "entry (same form as under go: spans both)")]},
      "directional go-to, distinct from plain go gap; no ASL GO-TO "
      "entry in our lexicon, none invented."),
    C("come", "come",
      {"ase": [A("COME", "come")],
       "dse": [N("KOMEN", "komen/aankomen (come/arrive); five variants "
                          "A-E, citation form open in entry")]},
      "come pair; luka pona dictionary row tawa/kama is merged under "
      "TAWA with no KAMA gloss entry, so no lpsl form listed."),
    C("leave", "leave",
      {"ase": [A("LEAVE", "leave")],
       "dse": [N("WEGGAAN", "weggaan/leave, also social go-out sense; "
                            "variants A/B, split open in entry")]},
      "leave pair, continuing the GAAN gap family (WEGGAAN documented, "
      "plain GAAN not)."),
    C("give", "give",
      {"ase": [A("GIVE", "give; directional verb, travels between loci")],
       "dse": [N("GEVEN", "geven/give; variants A-D, B also alstublieft "
                          "sense, citation form open in entry")],
       "lpsl": [L("PANA", "give, send; directional giver-to-recipient "
                          "in entry (dictionary row pana/lanpan)")]},
      "agreeing/directional verb in all three; loci behaviour stays "
      "per-language."),
    C("take", "take",
      {"ase": [A("TAKE", "take")],
       "dse": [N("PAKKEN", "pakken/nemen (take/grab; PAKKEN-B read, "
                           "no plain NEMEN lemma surfaced)")]},
      "take pair; no separate luka pona LANPAN gloss entry in our "
      "lexicon, none listed."),
    C("have", "have",
      {"ase": [A("HAVE", "have")],
       "dse": [N("HEBBEN", "hebben/have; four candidates A-D, C also "
                           "houden and I'll-handle-it senses, split open")],
       "lpsl": [L("JO", "have, hold, contain")]},
      "possession verb across all three."),
    C("can", "can",
      {"ase": [A("CAN", "can")],
       "dse": [N("KUNNEN", "kunnen/kan (can), also moeilijk sense on "
                           "KUNNEN-E, only variant read on production")],
       "lpsl": [L("KEN", "can, be able to, know how")]},
      "modal ability across all three."),
    C("must", "must",
      {"ase": [A("MUST", "must")],
       "dse": [N("MOETEN", "moeten/verplicht (must/have to); variants "
                           "A/B, A also zullen sense, split open in entry")],
       "lpsl": [L("WILE", "want, need, must (spans want/need/must; same "
                          "form as under want)")]},
      "modal obligation; WILE spans want and must, listed under both."),
    C("want", "want",
      {"ase": [A("WANT", "want"),
               A("WANT-2", "want; WANT/WANT-2 distinction not stated in "
                           "our entries, ambiguity kept")],
       "dse": [N("WILLEN", "willen/graag/liever (want/gladly/rather), "
                           "also vinden/opinion sense; only WILLEN-B read")],
       "lpsl": [L("WILE", "want, need, must (spans want/need/must; same "
                          "form as under must)")]},
      "modal desire; ASL pair and WILE span preserved."),
    C("learn", "learn",
      {"ase": [A("LEARN", "learn")],
       "dse": [N("LEREN", "leren/learn; A senses span learn/teach/study/"
                          "school, B narrower, split open in entry")]},
      "learn pair; SONA (know) is listed under know, not stretched to "
      "learn here."),
    C("see", "see",
      {"ase": [A("SEE", "see"),
               A("WATCH", "watch (kept distinct from SEE in ASL)")],
       "dse": [N("ZIEN", "zien/kijken (see/watch); both pages list both "
                         "senses, repetition split is learner observation "
                         "only in entry")],
       "lpsl": [L("LUKIN", "see, look, watch")]},
      "ZIEN spans see/watch where ASL splits SEE/WATCH; both ASL forms "
      "listed, ambiguity preserved."),
    C("live", "live (reside)",
      {"ase": [A("LIVE-1", "live (Signbank LIVEl)"),
               A("LIVE-2", "live (Signbank LIVE); LIVE-1/LIVE-2 "
                           "distinction not stated in our entries, "
                           "ambiguity kept")],
       "dse": [N("WONEN", "wonen/live-in, single sense wonen; candidates "
                          "A/C, citation form open in entry")]},
      "reside sense anchored on WONEN's single sense; ASL pair kept."),
    C("make", "make",
      {"ase": [A("MAKE", "make (Signbank MAKEstr)")],
       "dse": [N("MAKEN", "maken/make, senses also werken/doen/gedaan; "
                          "see work concept for the werken gap")],
       "lpsl": [L("PALI", "do, work, make, build (spans do/work/make; "
                          "same form as under work)")]},
      "make/do verb; MAKEN and PALI both span into work, listed there too."),
    C("work", "work",
      {"ase": [A("WORK", "work")],
       "dse": [gap("WERKEN",
                   "learner log: no separate public WERKEN lemma found "
                   "in repeated runs (only compound MEEWERKEN naming "
                   "WORK-A); WERKEN form undocumented."),
               N("MAKEN", "maken, sense list explicitly includes werken "
                          "and doen: documented candidate for work/do, "
                          "but whether it is the ordinary citation form "
                          "for werken (job/work) is open in entry")],
       "lpsl": [L("PALI", "do, work, make (spans do/work/make; same "
                          "form as under make)")]},
      "gap concept with a documented candidate: WERKEN label evidenced "
      "but undocumented, MAKEN documented with werken sense; the two "
      "must not be conflated."),
    C("alphabet", "alphabet",
      {"ase": [A("ALPHABET", "alphabet")],
       "dse": [N("ALFABET", "alfabet/handalfabet/vingerspellen "
                            "(alphabet/manual alphabet/fingerspell); "
                            "annotated '#A + FINGERSPELL' compound in entry")]},
      "alphabet pair; ALFABET senses reach into fingerspell."),
    C("fingerspell", "fingerspell",
      {"ase": [A("FINGERSPELL", "fingerspell")],
       "dse": [N("VINGERSPELLEN", "vingerspellen/alfabet/handalfabet/"
                                  "alfabetiseren (fingerspell/alphabet)")]},
      "fingerspelling verb; alphabet senses overlap in NGT entries."),
    # --- common words with ASL + luka pona evidence only ---
    # No dse form is listed for these: our NGT entries evidence no label
    # for them, and gap labels are never invented.
    C("good", "good",
      {"ase": [A("GOOD", "good (transcript entry, ASL-LEX candidate)")],
       "lpsl": [L("PONA", "good, simple, friendly")]},
      "common adjective; no dse label evidenced in our entries, none "
      "invented."),
    C("know", "know",
      {"ase": [A("KNOW", "know")],
       "lpsl": [L("SONA", "know, knowledge")]},
      "common verb; no dse label evidenced in our entries, none invented."),
    C("sleep", "sleep",
      {"ase": [A("SLEEP", "sleep")],
       "lpsl": [L("LAPE", "sleep, rest")]},
      "common verb; no dse label evidenced in our entries, none invented."),
    C("water", "water",
      {"ase": [A("WATER", "water")],
       "lpsl": [L("TELO", "water, liquid (spans water/liquid; also a "
                          "classifier handshape name in entry)")]},
      "common noun; no dse label evidenced in our entries, none invented."),
]


# DGS (gsg) forms: German word evidenced as a SignDict entry text in
# lexicon/dgs.json (video-link documentation, no phonology). MORGEN
# spans morning/tomorrow in German; both concepts list it, ambiguity
# preserved. Only words present in the import are listed.
GERMAN_FORMS = {
    "hello": "HALLO", "yes": "JA", "no": "NEIN", "what": "WAS",
    "where": "WO", "who": "WER", "how": "WIE", "name": "NAME",
    "today": "HEUTE", "night": "NACHT", "morning": "MORGEN",
    "evening": "ABEND", "day": "TAG", "now": "JETZT",
    "tomorrow": "MORGEN", "yesterday": "GESTERN", "week": "WOCHE",
    "weekend": "WOCHENENDE", "month": "MONAT", "year": "JAHR",
    "monday": "MONTAG", "eat": "ESSEN", "drink": "TRINKEN",
    "go": "GEHEN", "come": "KOMMEN", "leave": "GEHEN",
    "give": "GEBEN", "take": "NEHMEN", "have": "HABEN",
    "can": "KÖNNEN", "must": "MÜSSEN", "want": "WOLLEN",
    "learn": "LERNEN", "see": "SEHEN", "live": "WOHNEN",
    "make": "MACHEN", "work": "ARBEITEN", "alphabet": "ALPHABET",
    "good": "GUT", "know": "WISSEN", "sleep": "SCHLAFEN",
    "water": "WASSER",
}


def build():
    import copy
    concepts = copy.deepcopy(CONCEPTS)
    for concept in concepts:
        gloss = GERMAN_FORMS.get(concept["id"])
        if gloss:
            concept["forms"]["gsg"] = [_form(
                gloss, "documented",
                f"DGS entry {gloss} in lexicon/dgs.json; German word "
                f"evidenced as SignDict entry text; video-link "
                f"documentation only, no phonology, not validated")]
    # IS (ils): every concept is a gap. IS has no standardised lexicon
    # and no openly licensed dictionary we can import (languages/ils.md,
    # checked 2026-12-30); the gloss label is the English annotator
    # convention, not a documented IS form. Borrowing via ^fb:ase is
    # the honest substitute until per-item IS documentation exists.
    for concept in concepts:
        ase = concept["forms"].get("ase")
        gloss = ase[0]["gloss"] if ase else concept["label"].upper().replace(" ", "-")
        concept["forms"]["ils"] = [_form(
            gloss, "gap",
            "English gloss label by annotator convention "
            "(languages/ils.md); no IS form documented -- IS has no "
            "standardised lexicon and no openly licensed dictionary "
            "importable as checked 2026-12-30; borrow only via "
            "explicit ^fb:ase opt-in")]
    return {"version": 1, "note": NOTE, "concepts": concepts}


def load_lexica(root):
    """{engine code: set of gloss labels} from the real lexicon files."""
    lexica = {}
    for code, rel in LEXICON_FILES.items():
        with open(root / rel, encoding="utf-8") as f:
            lexica[code] = set(json.load(f).get("entries", {}))
    return lexica


def check_concepts(data, lexica):
    """Validate concepts data against lexica {code: gloss set}.

    Rules: version/note present; concept ids unique slugs with label and
    provenance; language keys are engine codes ase/dse/lpsl/gsg/ils; every form
    has gloss, status documented|gap and evidence; documented glosses
    exist in that language's dictionary, gap glosses do NOT (documenting
    a gap forces a status change here); each concept spans at least two
    languages, or carries at least one documented and one gap form, and
    always at least one documented form to borrow from.
    """
    errors = []
    if data.get("version") != 1:
        errors.append(f"concepts: version must be 1, got {data.get('version')!r}")
    if not data.get("note"):
        errors.append("concepts: missing note (fallback-is-a-gap framing)")
    concepts = data.get("concepts")
    if not isinstance(concepts, list) or not concepts:
        return errors + ["concepts: empty concept list"]
    ids = set()
    for i, concept in enumerate(concepts):
        cid = concept.get("id")
        where = f"concepts[{i}] ({cid or '?'})"
        if not cid or not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", cid):
            errors.append(f"{where}: id must be a lowercase slug")
        elif cid in ids:
            errors.append(f"{where}: duplicate concept id {cid!r}")
        ids.add(cid)
        if not concept.get("label"):
            errors.append(f"{where}: missing label")
        if not concept.get("provenance"):
            errors.append(f"{where}: missing provenance")
        forms = concept.get("forms")
        if not isinstance(forms, dict) or not forms:
            errors.append(f"{where}: forms must be a non-empty object")
            continue
        n_documented = n_gap = 0
        for lang, lang_forms in forms.items():
            if lang not in LEXICON_FILES:
                errors.append(f"{where}: unknown language code {lang!r} "
                              "(engine codes ase/dse/lpsl/gsg/ils only)")
                continue
            if not isinstance(lang_forms, list) or not lang_forms:
                errors.append(f"{where}: forms[{lang}] must be a non-empty list")
                continue
            seen = set()
            for form in lang_forms:
                gloss = form.get("gloss")
                fwhere = f"{where} {lang}:{gloss or '?'}"
                if not gloss or gloss != gloss.upper() or " " in gloss:
                    errors.append(f"{fwhere}: gloss must be uppercase, no spaces")
                    continue
                if gloss in seen:
                    errors.append(f"{fwhere}: duplicate form in concept")
                seen.add(gloss)
                if not form.get("evidence"):
                    errors.append(f"{fwhere}: form without evidence")
                status = form.get("status")
                if status == "documented":
                    n_documented += 1
                    if gloss not in lexica.get(lang, set()):
                        errors.append(
                            f"{fwhere}: documented gloss not in "
                            f"{LEXICON_FILES[lang]} dictionary")
                elif status == "gap":
                    n_gap += 1
                    if gloss in lexica.get(lang, set()):
                        errors.append(
                            f"{fwhere}: gap gloss IS in "
                            f"{LEXICON_FILES[lang]} dictionary; documenting "
                            "it forces a status change to documented")
                else:
                    errors.append(f"{fwhere}: status must be documented|gap, "
                                  f"got {status!r}")
        if len(forms) < 2 and not (n_documented >= 1 and n_gap >= 1):
            errors.append(f"{where}: concept needs at least 2 languages or "
                          "1 documented + 1 gap form")
        if n_documented < 1:
            errors.append(f"{where}: concept has no documented form to borrow")
    return errors


def main(argv):
    root = ROOT
    data = build()
    if "--check" in argv:
        with open(root / "data/concepts.json", encoding="utf-8") as f:
            on_disk = json.load(f)
        errors = check_concepts(on_disk, load_lexica(root))
        if on_disk != data:
            errors.append("data/concepts.json differs from the curated table "
                          "in tools/gen-concepts.py; regenerate with "
                          "python3 tools/gen-concepts.py")
        if errors:
            print("INVALID concepts:")
            for e in errors:
                print(f"  {e}")
            return 1
        print(f"concepts valid: {len(data['concepts'])} concepts, "
              "documented/gap status matches the dictionaries")
        return 0
    errors = check_concepts(data, load_lexica(root))
    if errors:
        print("INVALID concepts (not written):")
        for e in errors:
            print(f"  {e}")
        return 1
    out = root / "data/concepts.json"
    with open(out, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")
    counts = {}
    for concept in data["concepts"]:
        for lang, forms in concept["forms"].items():
            for form in forms:
                key = (lang, form["status"])
                counts[key] = counts.get(key, 0) + 1
    summary = ", ".join(f"{lang} {counts.get((lang, 'documented'), 0)} documented"
                        f" + {counts.get((lang, 'gap'), 0)} gap"
                        for lang in ("ase", "dse", "lpsl", "gsg", "ils"))
    print(f"wrote data/concepts.json: {len(data['concepts'])} concepts ({summary})")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
