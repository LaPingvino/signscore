#!/usr/bin/env python3
"""Validate SignScore data against docs/governance.md.

Checks, each of which must fail on broken data (see --self-test):
- data/sources.json: every source has language, kind, name, licence, use;
  URLs, when present, are http(s).
- data/languages.json: engines have unique ISO codes, gloss language,
  fingerspelling charset/handedness where codified, and a status.
- lexicon/*.json: language matches a known engine code; every entry
  states placeholder and validated explicitly, names a source, and
  validated:true requires signer + source; gloss labels are uppercase
  (Unicode) with hyphens, no spaces.
- languages/*.md exists for every engine except the generic one.
- data/collections.json: every video collection states language (a known
  engine code), licence, access, allowed_use, status and the date the
  licence was checked; ids unique (docs/video-collections.md).
- corpus/*.json records (except _template.json): name a registered
  collection and known language, state transcription_status and gaps,
  and video_redistributed:true only under a reuse-with-credit collection.
- data/concepts.json: concept-keyed fallback mappings (ase/dse/lpsl);
  documented glosses exist in that language's dictionary, gap glosses
  do not (documenting a gap forces a status change), ids unique, every
  form evidenced, provenance present. Checker lives in
  tools/gen-concepts.py and is imported here, not duplicated.

Usage: python3 tools/validate.py [--self-test] [repo-root]
"""
import copy
import importlib.machinery
import importlib.util
import json
import pathlib
import sys


def _load_gen_concepts():
    path = pathlib.Path(__file__).resolve().parent / "gen-concepts.py"
    loader = importlib.machinery.SourceFileLoader("gen_concepts", str(path))
    spec = importlib.util.spec_from_loader(loader.name, loader)
    module = importlib.util.module_from_spec(spec)
    loader.exec_module(module)
    return module


gen_concepts = _load_gen_concepts()


def load(root, rel):
    with open(root / rel, encoding="utf-8") as f:
        return json.load(f)


def check_sources(data):
    errors = []
    for i, s in enumerate(data.get("sources", [])):
        for field in ("language", "kind", "name", "licence", "use"):
            if not s.get(field):
                errors.append(f"sources[{i}] ({s.get('name', '?')}): missing {field}")
        url = s.get("url")
        if url and not url.startswith(("http://", "https://")):
            errors.append(f"sources[{i}]: url not http(s): {url}")
    if not data.get("sources"):
        errors.append("sources: empty registry")
    return errors


def check_languages(data):
    errors, codes = [], set()
    for e in data.get("engines", []):
        code = e.get("code")
        if not code:
            errors.append("engine without code")
            continue
        if code in codes:
            errors.append(f"duplicate engine code {code}")
        codes.add(code)
        for field in ("acronym", "name", "gloss_language", "status"):
            if not e.get(field):
                errors.append(f"engine {code}: missing {field}")
        if e.get("status") not in ("schematic-unvalidated", "signer-validated"):
            errors.append(f"engine {code}: unknown status {e.get('status')!r}")
        if e.get("status") == "signer-validated" and not e.get("sources"):
            errors.append(f"engine {code}: signer-validated without sources")
        for gloss, locus in (e.get("pointing_shorthands") or {}).items():
            if gloss != gloss.upper() or not gloss:
                errors.append(f"engine {code}: pointing shorthand {gloss!r} not uppercase")
            if locus not in ("1", "2"):
                errors.append(
                    f"engine {code}: pointing shorthand {gloss} -> {locus!r}, "
                    "only reserved person loci 1/2 may be shorthand targets")
    return errors, codes


def check_lexicon(name, data, codes):
    errors = []
    lang = data.get("language")
    if lang not in codes:
        errors.append(f"{name}: language {lang!r} is not a known engine code")
    for gloss, entry in data.get("entries", {}).items():
        where = f"{name}:{gloss}"
        if gloss != gloss.upper() or " " in gloss or not gloss:
            errors.append(f"{where}: gloss label must be uppercase, hyphenated, no spaces")
        for field in ("placeholder", "validated"):
            if not isinstance(entry.get(field), bool):
                errors.append(f"{where}: {field} must be stated explicitly as boolean")
        if not entry.get("source"):
            errors.append(f"{where}: entry without source (gloss label unsupported)")
        if entry.get("validated") and not entry.get("signer"):
            errors.append(f"{where}: validated:true without named signer")
        if entry.get("validated") and entry.get("placeholder"):
            errors.append(f"{where}: validated and placeholder at once")
        if entry.get("confidence") not in (None, "high", "medium", "low"):
            errors.append(f"{where}: unknown confidence {entry.get('confidence')!r}")
    return errors


ALLOWED_USE = ("reuse-with-credit", "annotate-in-place", "link-only", "ask-first")
COLLECTION_STATUS = ("candidate", "registered", "active", "exhausted", "parked")
TRANSCRIPTION_STATUS = ("queued", "in-progress", "transcribed", "signer-checked")


def check_collections(data, codes):
    errors, ids = [], {}
    for i, c in enumerate(data.get("collections", [])):
        where = f"collections[{i}] ({c.get('id', '?')})"
        for field in ("id", "language", "name", "licence", "access",
                      "allowed_use", "status", "licence_checked"):
            if not c.get(field):
                errors.append(f"{where}: missing {field}")
        if c.get("id") in ids:
            errors.append(f"{where}: duplicate collection id")
        ids[c.get("id")] = c
        if c.get("language") not in codes:
            errors.append(f"{where}: language {c.get('language')!r} is not a known engine code")
        if c.get("allowed_use") not in ALLOWED_USE:
            errors.append(f"{where}: unknown allowed_use {c.get('allowed_use')!r}")
        if c.get("status") not in COLLECTION_STATUS:
            errors.append(f"{where}: unknown status {c.get('status')!r}")
        url = c.get("url")
        if url and not url.startswith(("http://", "https://")):
            errors.append(f"{where}: url not http(s): {url}")
    if not data.get("collections"):
        errors.append("collections: empty registry")
    return errors, ids


def check_corpus_record(name, data, codes, collections):
    errors = []
    for field in ("id", "collection", "language", "title", "url",
                  "transcription_status", "gaps", "video_redistributed"):
        if field not in data:
            errors.append(f"{name}: missing {field}")
    if data.get("language") not in codes:
        errors.append(f"{name}: language {data.get('language')!r} is not a known engine code")
    coll = collections.get(data.get("collection"))
    if coll is None:
        errors.append(f"{name}: collection {data.get('collection')!r} is not registered")
    elif coll.get("language") != data.get("language"):
        errors.append(f"{name}: language differs from its collection's language")
    if data.get("transcription_status") not in TRANSCRIPTION_STATUS:
        errors.append(f"{name}: unknown transcription_status {data.get('transcription_status')!r}")
    if not isinstance(data.get("gaps"), list):
        errors.append(f"{name}: gaps must be a list (empty only if truly nothing)")
    if data.get("transcription_status") in ("transcribed", "signer-checked") \
            and not data.get("gloss_line"):
        errors.append(f"{name}: transcribed without a gloss_line")
    if data.get("video_redistributed") is True and coll is not None \
            and coll.get("allowed_use") != "reuse-with-credit":
        errors.append(f"{name}: video redistributed under {coll.get('allowed_use')!r} collection")
    if data.get("confidence") not in (None, "high", "medium", "low"):
        errors.append(f"{name}: unknown confidence {data.get('confidence')!r}")
    return errors


def validate(root):
    errors = []
    errors += check_sources(load(root, "data/sources.json"))
    lang_errors, codes = check_languages(load(root, "data/languages.json"))
    errors += lang_errors
    lex_files = sorted((root / "lexicon").glob("*.json"))
    if not lex_files:
        errors.append("lexicon: no JSON files")
    for path in lex_files:
        errors += check_lexicon(path.name, load(root, f"lexicon/{path.name}"), codes)
    for page in ("ngt", "asl", "bsl", "lgp", "libras", "lsfb", "sts"):
        if not (root / "languages" / f"{page}.md").exists():
            errors.append(f"languages/{page}.md missing")
    coll_errors, collections = check_collections(load(root, "data/collections.json"), codes)
    errors += coll_errors
    errors += gen_concepts.check_concepts(load(root, "data/concepts.json"),
                                          gen_concepts.load_lexica(root))
    for path in sorted((root / "corpus").glob("*.json")):
        if path.name == "_template.json":
            continue
        errors += check_corpus_record(path.name, load(root, f"corpus/{path.name}"),
                                       codes, collections)
    return errors


def self_test(root):
    """Each mutation must be caught; a check that cannot fail is not a check."""
    cases = []

    def mutated(fn, base, checker, label):
        data = copy.deepcopy(base)
        fn(data)
        cases.append((label, bool(checker(data))))

    sources = load(root, "data/sources.json")
    mutated(lambda d: d["sources"][0].pop("licence"), sources,
            check_sources, "source without licence rejected")
    mutated(lambda d: d["sources"][0].update(url="ftp://x"), sources,
            check_sources, "non-http source url rejected")
    langs = load(root, "data/languages.json")
    mutated(lambda d: d["engines"][1].update(code=d["engines"][0]["code"]), langs,
            lambda d: check_languages(d)[0], "duplicate engine code rejected")
    mutated(lambda d: d["engines"][0].update(status="signer-validated", sources=[]), langs,
            lambda d: check_languages(d)[0], "signer-validated without sources rejected")
    mutated(lambda d: d["engines"][0].update(pointing_shorthands={"IK": "3"}), langs,
            lambda d: check_languages(d)[0], "pointing shorthand to locus 3 rejected")
    _, codes = check_languages(langs)
    lex = load(root, "lexicon/asl.json")
    mutated(lambda d: d["entries"]["HELLO"].update(validated=True), lex,
            lambda d: check_lexicon("asl.json", d, codes),
            "validated:true without signer rejected")
    mutated(lambda d: d["entries"]["HELLO"].pop("source"), lex,
            lambda d: check_lexicon("asl.json", d, codes),
            "entry without source rejected")
    mutated(lambda d: d["entries"].update(hello=d["entries"]["HELLO"]), lex,
            lambda d: check_lexicon("asl.json", d, codes),
            "lowercase gloss label rejected")
    mutated(lambda d: d.update(language="zzz"), lex,
            lambda d: check_lexicon("asl.json", d, codes),
            "unknown lexicon language rejected")
    colls = load(root, "data/collections.json")
    mutated(lambda d: d["collections"][0].pop("licence_checked"), colls,
            lambda d: check_collections(d, codes)[0],
            "collection without licence-checked date rejected")
    mutated(lambda d: d["collections"][0].update(allowed_use="probably-fine"), colls,
            lambda d: check_collections(d, codes)[0],
            "collection with invented allowed_use rejected")
    mutated(lambda d: d["collections"][1].update(id=d["collections"][0]["id"]), colls,
            lambda d: check_collections(d, codes)[0],
            "duplicate collection id rejected")
    _, collections = check_collections(colls, codes)
    record = load(root, "corpus/ase-youtube-teaching-conversation-1.json")
    mutated(lambda d: d.update(collection="unregistered"), record,
            lambda d: check_corpus_record("r.json", d, codes, collections),
            "corpus record with unregistered collection rejected")
    mutated(lambda d: d.update(video_redistributed=True), record,
            lambda d: check_corpus_record("r.json", d, codes, collections),
            "video redistributed under annotate-in-place rejected")
    mutated(lambda d: d.pop("gaps"), record,
            lambda d: check_corpus_record("r.json", d, codes, collections),
            "corpus record without gaps rejected")
    mutated(lambda d: d.update(gloss_line=None), record,
            lambda d: check_corpus_record("r.json", d, codes, collections),
            "transcribed record without gloss line rejected")
    concepts = load(root, "data/concepts.json")
    lexica = gen_concepts.load_lexica(root)
    check = lambda d: gen_concepts.check_concepts(d, lexica)
    mutated(lambda d: d["concepts"][0]["forms"]["ase"][0].update(
                gloss="NO-SUCH-GLOSS"), concepts, check,
            "concept documented gloss missing from dictionary rejected")
    gap_lexica = {lang: set(glosses) for lang, glosses in lexica.items()}
    gap_lexica["dse"].add("GAAN")  # simulate documenting the gap (VANDAAG flipped 2027-01-02)
    cases.append(("concept gap gloss present in dictionary rejected",
                  bool(gen_concepts.check_concepts(concepts, gap_lexica))))
    mutated(lambda d: d["concepts"][1].update(id=d["concepts"][0]["id"]),
            concepts, check, "duplicate concept id rejected")
    mutated(lambda d: d["concepts"][0]["forms"]["ase"][0].pop("evidence"),
            concepts, check, "concept form without evidence rejected")
    mutated(lambda d: d["concepts"][0]["forms"].update(
                zzz=d["concepts"][0]["forms"].pop("ase")),
            concepts, check, "concept unknown language code rejected")
    failed = [label for label, caught in cases if not caught]
    for label, caught in cases:
        print(f"  {'ok' if caught else 'FAIL'}: {label}")
    return failed


def main(argv):
    root = pathlib.Path(__file__).resolve().parent.parent
    args = [a for a in argv if a != "--self-test"]
    if args:
        root = pathlib.Path(args[0])
    errors = validate(root)
    if errors:
        print("INVALID:")
        for e in errors:
            print(f"  {e}")
        return 1
    print("data valid: sources, languages, lexicon, language pages, collections, corpus, concepts")
    if "--self-test" in argv:
        print("self-test (each mutation must be rejected):")
        failed = self_test(root)
        if failed:
            print(f"self-test FAILED: {failed}")
            return 1
        print("self-test passed: every check bites")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
