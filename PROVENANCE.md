# Provenance

Every file in this repository, and where its content came from. Prepared
2026-12-17, locally only; nothing here has been published.

| File | Provenance |
|---|---|
| `README.md` | New. Status/governance framing from the SignScore v3 design note and akvarelo `docs/SIGN.md` honesty rules. |
| `docs/format.md` | Distilled from `sign-score-design-20261217-v3.md` (elevated gloss, glyph markers, ASCII canonical storage, FSW full form) and akvarelo `docs/SIGN.md` (surface syntax, engines, lexicon schema). |
| `docs/gaps.md` | New synthesis of SIGN.md "known rig gaps", the ASL transcript gaps (name-signs, HEARING medium, shoulder-tap/handshake), and grammar sources per language. |
| `docs/governance.md` | New; licence rules from sources checked at source 2026-12-17 (see `data/sources.json`). |
| `languages/ngt.md` | Engine facts from akvarelo `examples/sign-languages.json`; grammar/sources verified by web search 2026-12-17 (Corpus NGT CC BY-NC-SA 3.0 NL, Global Signbank login-gated, Oomen & Pfau 2017, Zwitserlood). |
| `languages/asl.md` | Engine facts as above; ASL-LEX 2.0 licence (CC BY 4.0 data, videos ©) verified at asl-lex.org 2026-12-17; grammar summary from standard descriptions. |
| `languages/bsl.md` | Engine facts as above; BSL SignBank terms verified at bslsignbank.ucl.ac.uk 2026-12-17 (non-commercial, no bulk redistribution/scraping). |
| `languages/lgp.md` | Engine facts as above; grammar/dictionary/corpus verified by web search 2026-12-17 (Amaral et al. 1994, Baltazar 2010, Corpus de Referência da LGP, no open licence found). |
| `languages/libras.md` | Engine facts as above; Corpus Libras open access and INES *Gramática da Libras* free-with-credit verified 2026-12-17. |
| `languages/lsfb.md` | Engine facts as above; Corpus LSFB CC BY-NC-SA 4.0 verified at corpus-lsfb.be 2026-12-17. |
| `examples/asl-conversation-1.md` | Copied/adapted from `transcript-and-translation.md` (frame-by-frame transcription of the uploaded ASL video), confidence and gaps intact. |
| `examples/conversation1-transcribed.sgn` | The transcript's one-line form, with header noting the missing interaction tokens. |
| `lexicon/*.json` | New. Labels only where cited: ASL from the transcript, NGT `NOT` from Oomen & Pfau, LGP/Libras from grammar descriptions/convention example. BSL/LSFB deliberately empty (licence + no signer authorship). All forms placeholder. |
| `data/languages.json` | Copied verbatim from akvarelo `examples/sign-languages.json` (engine registry, status schematic-unvalidated). |
| `data/sources.json` | Extended from akvarelo `examples/sign-sources.json` (BSL/LSFB/general) with NGT/ASL/LGP/Libras/font sources verified 2026-12-17; 20 sources, each with licence. |
| `tools/validate.py` | New. Schema/provenance checks with `--self-test` mutations. |
| `study/signscore-study-20261217-v1.dj` | New study booklet source (InQuire .dj); content distilled from the language pages, format spec, transcript and gaps. PDF build: `signscore-study-20261217-v1.pdf` (7 pages), Noto Sans + Noto Sans SignWriting (OFL 1.1, 672/672 block coverage verified on the build machine). |

| `docs/video-collections.md`, `corpus/README.md`, `corpus/_template.json` | New 2026-12-17: intake workflow implementing `docs/governance.md` for video collections found by the owner; no collection content copied. |
| `data/collections.json` | New 2026-12-17, seeded from `data/sources.json` entries with licences as checked there 2026-12-17 (Corpus NGT/LSFB/Libras reuse-with-credit under their CC/open terms; BSL Corpus annotate-in-place; Corpus LGP ask-first, no open licence found; ASL-LEX videos link-only, © ASL-LEX.org) plus the YouTube teaching-video entry (standard YouTube licence, annotate-in-place). Re-check at source before first use. |
| `corpus/ase-youtube-teaching-conversation-1.json` | New 2026-12-17 from `examples/asl-conversation-1.md`; links to the video, does not redistribute it. |
| `tools/validate.py` (collections/corpus checks) | New 2026-12-17 with mutation self-tests; all 15 mutations rejected, data valid. |

No material from any private repository is included. No restricted lexicon
was scraped or bulk-copied; restricted sources are linked with their terms.
No licence has been chosen for this repository, and it has not been pushed
anywhere: name, visibility, licence and publication are the owner's call.

| `lexicon/asl.json` ASL-LEX import + `tools/import-asl-lex.py` | 2026-12-30: 2,723 rows from ASL-LEX 2.0 signdata.csv (OSF osf.io/zpha4 bulk download, cached outside repo, raw CSV not committed); CC BY-NC 4.0 adopted (BY vs BY-NC discrepancy, stricter governs); cite Sehyr et al. 2021 + Caselli et al. 2017; videos © ASL-LEX.org link-only. |
