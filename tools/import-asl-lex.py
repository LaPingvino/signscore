#!/usr/bin/env python3
"""Import ASL-LEX 2.0 into lexicon/asl.json (database-import PoC).

Source: signdata.csv from the ASL-LEX 2.0 OSF deposit
(https://osf.io/zpha4/, file signdata.csv), the bulk download offered
at https://asl-lex.org/download.html. The CSV is cached OUTSIDE the
repo (~/.cache/signscore/asl-lex/); the raw CSV is not committed --
the generated dictionary is the committed artefact, and this script
reproduces it from the offered download.

Licence (checked 2026-12-30): asl-lex.org/download.html and the OSF
node licence metadata both say CC BY 4.0 for the database (sign
reference videos © ASL-LEX.org, link-only, never copied); the
project website footer / GitHub README and the Hamburg SL Data
Compendium say CC BY-NC 4.0. Until the maintainers resolve that,
SignScore proceeds under the MORE RESTRICTIVE CC BY-NC 4.0 terms:
imported entries carry the NC carve-out in their source field and
must not be used commercially. Credit in every output: Sehyr et al.
(2021) and Caselli et al. (2017).

Merge contract:
- Existing non-ASL-LEX entries (Conversation-1 transcript etc.) are
  preserved verbatim. On gloss collision the existing entry keeps
  its source/note and gains the ASL-LEX record as a candidate +
  asl_lex field (ambiguity kept, not resolved).
- Glosses are normalised to SignScore token shape: uppercase,
  non-alphanumerics to hyphens (thank_you -> THANK-YOU,
  this/it -> THIS-IT, 5_dollars -> 5-DOLLARS). The four duplicate
  EntryIDs (type, take_off, bite, drag) get -2 suffixes, noted.
- Every imported entry: placeholder:true, validated:false,
  confidence medium, provenance "database-import", phonology record
  under asl_lex.phonology (compact keys; morphemes M2..M6 where the
  source codes them). Orientation is not in the source and is
  flagged as such per entry.
"""
import csv
import json
import pathlib
import re
import sys
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
CACHE = pathlib.Path.home() / ".cache" / "signscore" / "asl-lex" / "signdata.csv"
URL = "https://osf.io/download/9nygd/"  # signdata.csv in osf.io/zpha4
CREDIT = ("ASL-LEX 2.0 (Sehyr et al. 2021; Caselli et al. 2017), "
          "CC BY-NC 4.0 adopted (BY vs BY-NC discrepancy: stricter "
          "terms govern, see data/collections.json); videos "
          "© ASL-LEX.org, link-only")
PROVENANCE = ("database-import: ASL-LEX 2.0 researcher-coded "
              "phonology; not signer-validated; orientation not "
              "in source")

PHON_KEYS = [
    ("hs", "Handshape"), ("ndhs", "NonDominantHandshape"),
    ("sel", "SelectedFingers"), ("flex", "Flexion"),
    ("flex_change", "FlexionChange"), ("spread", "Spread"),
    ("spread_change", "SpreadChange"), ("thumb_pos", "ThumbPosition"),
    ("thumb_contact", "ThumbContact"), ("type", "SignType"),
    ("move", "Movement"), ("repeat", "RepeatedMovement"),
    ("major", "MajorLocation"), ("minor", "MinorLocation"),
    ("minor2", "SecondMinorLocation"), ("contact", "Contact"),
    ("ulnar", "UlnarRotation"),
]


def phonology(row, suffix=""):
    out = {}
    for short, col in PHON_KEYS:
        v = (row.get(f"{col}{suffix}.2.0") or "").strip()
        if v and v != "NA":
            out[short] = v
    return out


def gloss_of(entry_id):
    return re.sub(r"[^A-Z0-9]+", "-", entry_id.upper()).strip("-")


def candidate_form(row, phon, morphs):
    keys = ("hs", "ndhs", "type", "move", "major", "minor", "minor2")
    parts = [f"{k}={phon[k]}" for k in keys if k in phon]
    form = ("ASL-LEX phonology (full record in asl_lex.phonology): "
            + ", ".join(parts))
    if morphs:
        form += f"; +{len(morphs)} further morpheme(s) coded"
    form += "; orientation not in source"
    return form


def main():
    check = "--check" in sys.argv
    if not CACHE.exists():
        CACHE.parent.mkdir(parents=True, exist_ok=True)
        print(f"downloading {URL} -> {CACHE}", file=sys.stderr)
        urllib.request.urlretrieve(URL, CACHE)
    rows = list(csv.DictReader(open(CACHE, encoding="latin1")))
    assert len(rows) == 2723, f"expected 2723 rows, got {len(rows)}"

    lex_path = ROOT / "lexicon" / "asl.json"
    lex = json.loads(lex_path.read_text())
    # Preserve base entries (no asl_lex record); strip old candidates
    # this script added on collisions so reruns are idempotent.
    entries = {}
    for gloss, e in lex["entries"].items():
        if "asl_lex" in e and e.get("source", "").startswith("ASL-LEX 2.0"):
            continue  # pure import entry, regenerated below
        e = dict(e)
        e.pop("asl_lex", None)
        if e.get("provenance", "").endswith(PROVENANCE):
            e["provenance"] = e["provenance"][: -len(PROVENANCE)].rstrip(" |")
            if not e["provenance"]:
                del e["provenance"]
        if "candidates" in e:
            e["candidates"] = [c for c in e["candidates"]
                               if not c.get("source", "").startswith("ASL-LEX 2.0")]
            if not e["candidates"]:
                del e["candidates"]
        entries[gloss] = e
    base = set(entries)

    seen, collisions, dups = {}, [], []
    for row in rows:
        gloss = gloss_of(row["EntryID"])
        if gloss in seen:
            dups.append(gloss)
            gloss = gloss + "-2"
        seen[gloss] = row["EntryID"]
        phon = phonology(row)
        morphs = [phonology(row, f"M{i}") for i in range(2, 7)]
        morphs = [m for m in morphs if m.get("hs")]
        record = {
            "entry_id": row["EntryID"], "lemma_id": row["LemmaID"],
            "code": row["Code"], "phonology": phon,
        }
        if morphs:
            record["morphemes"] = morphs
        for key, col in [("lexical_class", "LexicalClass"),
                         ("signbank_id", "SignBankAnnotationID"),
                         ("translation", "DominantTranslation")]:
            if (row.get(col) or "").strip():
                record[key] = row[col].strip()
        try:
            record["frequency"] = float(row["SignFrequency(M)"])
        except (TypeError, ValueError):
            pass
        for key, col in [("initialized", "Initialized.2.0"),
                         ("loan", "FingerspelledLoanSign.2.0"),
                         ("compound", "Compound.2.0")]:
            if (row.get(col) or "").strip() in ("1", "1.0", "TRUE", "True"):
                record[key] = True
        cand = {"form": candidate_form(row, phon, morphs),
                "source": f"ASL-LEX 2.0 signdata.csv row {row['EntryID']} "
                          f"(Code {row['Code']}); CC BY-NC 4.0 adopted, "
                          "cite Sehyr et al. 2021 + Caselli et al. 2017"}
        if gloss in base:
            collisions.append(gloss)
            e = entries[gloss]
            e.setdefault("candidates", []).append(cand)
            e["asl_lex"] = record
            e["provenance"] = (e.get("provenance", "") + " | " if e.get("provenance") else "") + PROVENANCE
        else:
            note_bits = []
            if record.get("lexical_class"):
                note_bits.append(record["lexical_class"])
            if "frequency" in record:
                note_bits.append(f"sign frequency {record['frequency']}")
            if record.get("signbank_id"):
                note_bits.append(f"ASL Signbank {record['signbank_id']}")
            if gloss.endswith("-2") and gloss[:-2] in dups:
                note_bits.append("second ASL-LEX row with this EntryID; -2 suffix is ours")
            entries[gloss] = {
                "placeholder": True, "validated": False,
                "confidence": "medium",
                "source": f"{CREDIT}; entry {row['EntryID']}",
                "provenance": PROVENANCE,
                "note": "; ".join(note_bits),
                "candidates": [cand],
                "asl_lex": record,
            }

    out = {
        "version": lex.get("version", 1), "language": "ase",
        "note": ("ASL dictionary: Conversation-1 transcript entries plus "
                 "ASL-LEX 2.0 database import (2,723 rows; see "
                 "tools/import-asl-lex.py and data/collections.json). "
                 + CREDIT + ". Every entry placeholder:true, "
                 "validated:false until a signer validates it."),
        "entries": dict(sorted(entries.items())),
    }
    text = json.dumps(out, ensure_ascii=False, separators=(",", ":")) + "\n"
    print(f"rows=2723 base={len(base)} collisions={sorted(collisions)} "
          f"dup-glosses={dups} total-entries={len(entries)} bytes={len(text)}")
    if check:
        if lex_path.read_text() != text:
            print("lexicon/asl.json is stale; rerun tools/import-asl-lex.py",
                  file=sys.stderr)
            return 1
        print("lexicon/asl.json current")
        return 0
    lex_path.write_text(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
