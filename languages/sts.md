# Swedish Sign Language (STS)

- **ISO 639-3:** `swl` · aliases `sts`
- **Gloss labels:** Swedish
- **Mouthing:** Swedish
- **Fingerspelling:** one-handed handalfabetet, charset A–Z + ÅÄÖ codified;
  letter handshapes not codified yet (STS letters differ from ASL — e.g. STS
  D/G/H/S correspond to ASL B/S/F/C shapes — so ASL specs are not borrowed silently).
- **Status:** engine `schematic-unvalidated`, shell only; lexicon deliberately empty.

## The dictionary, and why it is not imported (checked 2026-12-30)

Svenskt teckenspråkslexikon (Department of Linguistics, Stockholm University,
<https://teckensprakslexikon.su.se/>) publishes **21,690 signs** with citation
form, lexicon ID, form description, phonological transcription, handshape,
Swedish/English translations, example sentences and corpus evidence — on
paper the richest structured dictionary in this project.

Blocker, precisely: the dictionary site offers **no bulk download and no
API** (browsable search, lists, per-entry pages, PDF list export) and states
**no licence on the dictionary site itself** — its information page points
only to Stockholm University's generic copyright/cookies page. The Hamburg
SL Data Compendium lists the dictionary as **CC BY-NC-SA 4.0** with "public
access via browsable homepage", but that is a secondary claim we could not
confirm at the source. Per project rules that means **ask-first,
link/annotate only**: no per-page scraping at scale, no import, no
learner-style subset either (per-item documentation needs a licence we can
point to). If CC BY-NC-SA is confirmed, derived lexicon/render data would
live in an NC-SA carve-out, credited to Svenskt teckenspråkslexikon,
Department of Linguistics, Stockholm University, videos linked never copied.

Registered as collection `sts-dictionary` (candidate, ask-first) in
`data/collections.json` and in `data/sources.json`.

## Draft ask (not sent — needs Joop's approval)

To: teckenlexikon@ling.su.se (lexicon team; scientific lead Dag Lindeberg)

> Subject: Licence and bulk/API access to Svenskt teckenspråkslexikon for SignScore?
>
> Hej,
>
> I build SignScore (lapingvino.github.io/signscore), an open writing system
> for sign languages: elevated gloss as the stable text layer, with a
> schematic signer and counted, visible gaps. We document sign languages
> from openly licensed sources with provenance per entry — e.g. ASL-LEX 2.0
> (2,723 signs) and Global Signbank NGT descriptions — and nothing is ever
> marked signer-validated on a machine's say-so.
>
> Svenskt teckenspråkslexikon would be our richest structured source, but I
> could not find a licence statement or a bulk/API download on the site
> (the Hamburg SL Data Compendium lists CC BY-NC-SA 4.0). Could you confirm:
>
> 1. Under what licence may the dictionary data (glosses, form descriptions,
>    transcription, handshape, translations) be reused, with credit?
> 2. Is there a bulk export or API we may use, instead of reading pages?
> 3. May derived schematic poses be published under the same terms
>    (NC-SA carve-out if that is the licence), with videos linked, not copied?
>
> Happy to credit exactly as you specify and to share back any mapping
> tables (transcription → pose features) we build.
>
> Med vänliga hälsningar, Joop Kiefte

## Signread transfer test (synthetic, 2026-12-30)

With no STS data licensed, transfer was measured synthetically
(akvarelo `tools/signread-transfer-sts.py`): every ASL-LEX entry as a
segment query against the ASL lexicon, signread candidate weights.

| Observation regime | recall@1 | recall@5 | recall@10 |
|---|---|---|---|
| native (handshape+minor+type+major+handedness+contact) | 1465/2723 (53.8%) | 2390 (87.8%) | 2595 (95.3%) |
| transfer coarse (location band+movement+repeat+handedness+contact) | 42 (1.5%) | 197 (7.2%) | 369 (13.6%) |
| transfer + handshape family (selected fingers+flexion) | 521 (19.1%) | 1412 (51.9%) | 1869 (68.6%) |

Queries derive from the same phonology records matched against, so native
is an upper bound. The drop is the measurement: without a shared
handshape/location label inventory, an ASL-calibrated matcher barely
narrows STS-shaped observations; adding just the handshape *family*
mapping recovers most of recall@10. That mapping table is therefore the
first thing an STS import must build — before poses.

## Gaps

- Entire lexicon (21,690 published signs upstream, 0 here) pending licence+bulk.
- Manual-alphabet letter forms uncodified.
- Scope semantics are shared schematic defaults, not STS grammar.
