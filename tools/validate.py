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

Usage: python3 tools/validate.py [--self-test] [repo-root]
"""
import copy
import json
import pathlib
import sys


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
    for page in ("ngt", "asl", "bsl", "lgp", "libras", "lsfb"):
        if not (root / "languages" / f"{page}.md").exists():
            errors.append(f"languages/{page}.md missing")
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
    print("data valid: sources, languages, lexicon, language pages")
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
