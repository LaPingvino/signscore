#!/usr/bin/env python3
"""Import SignDict (DGS) via its official GraphQL API -> lexicon/dgs.json.

Licence/terms verified at source 2026-12-30:
- API docs (github.com/signdict/website/wiki/API): GraphQL at
  https://signdict.org/graphql-api; "respect the license of the videos
  and display it next to the video"; "do not hotlink the content on
  the CDN, copy it and serve it with your own CDN. A link back to the
  page on SignDict would be great, too."
- Per-video licences vary and are carried in the API `license` field
  (mostly by-nc-sa/3.0/de, some by-sa/3.0/de, by-nc-sa/4.0, by/4.0).
  There is no single collection licence: each entry here records its
  current video's licence + copyright verbatim. Derived data is
  therefore a CC BY-NC-SA carve-out (strictest common terms), credited
  per entry; videos are LINKED (SignDict entry page + original href),
  never copied or hotlinked.
- Code is MPL-2.0 (github.com/signdict/website); content crowdsourced,
  hearing-led origin (CODA founder), anyone can add via webcam.
- No phonology fields exist (word -> video only): entries are
  video-link documentation, placeholder:true, validated:false,
  confidence low. No poses are derived here.

Raw API pages are cached OUTSIDE the repo (--cache, default
/tmp/signdict-cache). Pagination is capped at 100/page by the API;
requests are spaced 0.5s. Stop on any error/block; do not retry-loop.

Usage: python3 tools/import-signdict.py [--cache DIR] [--offline]
"""
import json
import pathlib
import re
import sys
import time
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
API = "https://signdict.org/graphql-api"
QUERY = """{ index(page: %d, perPage: 100) { id text type url description
  language { iso6393 longName shortName }
  currentVideo { id license copyright originalHref user { name } }
  videos { id license } } }"""


def fetch_all(cache):
    cache.mkdir(parents=True, exist_ok=True)
    raw_file = cache / "index.json"
    rows = []
    for page in range(1, 200):
        req = urllib.request.Request(
            API, data=json.dumps({"query": QUERY % page}).encode(),
            headers={"Content-Type": "application/json",
                     "User-Agent": "SignScore-import "
                                   "(github.com/LaPingvino/signscore)"})
        with urllib.request.urlopen(req, timeout=60) as r:
            data = json.load(r)
        if "errors" in data:
            raise SystemExit(f"API error page {page}: {data['errors']}")
        batch = data["data"]["index"]
        print(f"page {page}: {len(batch)}")
        if not batch:
            break
        rows += batch
        time.sleep(0.5)
    raw_file.write_text(json.dumps(rows, ensure_ascii=False),
                        encoding="utf-8")
    return rows


def gloss_of(text):
    g = text.upper().replace("ß", "SS")
    g = re.sub(r"[^A-ZÄÖÜ0-9]+", "-", g).strip("-")
    return g


def licence_label(code):
    if not code:
        return "no video / no licence recorded"
    return "CC " + code.strip("/").upper().replace("/", " ")


def build(rows):
    entries, excluded = {}, []
    for r in rows:
        gloss = gloss_of(r["text"])
        if not gloss:
            excluded.append((r["id"], r["text"], "no gloss-shaped label"))
            continue
        cv = r.get("currentVideo")
        cand_form = (
            f"SignDict entry {r['id']} '{r['text']}'"
            + (f" ({r['description']})" if r.get("description") else "")
            + ": video-only, no phonology documented; "
            + (f"current video {licence_label(cv['license'])} "
               f"© {cv['copyright']}" if cv else
               "no current video (word documented, sign missing)")
            + f"; {len(r.get('videos') or [])} video(s) total"
            + (f"; original: {cv['originalHref']}"
               if cv and cv.get("originalHref") else ""))
        cand = {"form": cand_form, "source": r["url"]}
        e = entries.get(gloss)
        if e is None:
            e = entries[gloss] = {
                "placeholder": True, "validated": False,
                "confidence": "low",
                "source": ("SignDict API import 2026-12-30; per-video "
                           "CC licence per candidate; videos linked, "
                           "never copied/hotlinked"),
                "provenance": ("database-import: SignDict word->video "
                               "only; crowdsourced; no phonology; "
                               "not signer-validated"),
                "note": f"German word '{r['text']}'",
                "video_only": True,
                "candidates": [],
                "links": [],
            }
        e["candidates"].append(cand)
        e["links"].append({
            "label": f"SignDict entry {r['id']}: {r['text']}",
            "url": r["url"],
            "licence": licence_label(cv["license"]) if cv else "",
            "copyright": cv["copyright"] if cv else "",
        })
    return entries, excluded


def main():
    cache = pathlib.Path("/tmp/signdict-cache")
    offline = "--offline" in sys.argv
    if "--cache" in sys.argv:
        cache = pathlib.Path(sys.argv[sys.argv.index("--cache") + 1])
    if offline:
        rows = json.loads((cache / "index.json").read_text(
            encoding="utf-8"))
    else:
        rows = fetch_all(cache)
    entries, excluded = build(rows)
    with_video = sum(1 for e in entries.values()
                     if any("no current video" not in c["form"]
                            for c in e["candidates"]))
    out = {
        "version": 1, "language": "gsg",
        "note": (f"SignDict import 2026-12-30: {len(rows)} API entries "
                 f"-> {len(entries)} gloss entries ({with_video} with a "
                 f"current video, rest word-only gaps); "
                 f"{len(excluded)} excluded (no gloss-shaped label). "
                 "Video-link documentation only: no phonology in "
                 "source, no poses derived, per-video CC licence "
                 "(mostly BY-NC-SA 3.0 DE) recorded per candidate, "
                 "videos linked never copied/hotlinked. Crowdsourced, "
                 "confidence low, 0 signer-validated."),
        "entries": dict(sorted(entries.items())),
    }
    path = ROOT / "lexicon" / "dgs.json"
    path.write_text(json.dumps(out, ensure_ascii=False,
                               separators=(",", ":")), encoding="utf-8")
    print(f"{len(rows)} rows -> {len(entries)} entries "
          f"({with_video} with video), excluded {excluded}, "
          f"{path.stat().st_size} bytes")


if __name__ == "__main__":
    main()
