# Governance, provenance and licences

Sign languages belong to Deaf communities. A repository that writes them
down is a guest in that house, and these rules are how it behaves.

## Who decides

- **Lexicon forms** are authored or validated by Deaf signers of that
  language, with consent recorded per entry. Nobody else coins a form.
- **Marker semantics and glyph choices** for a language are codified with
  its signers and researchers, from named grammar/corpus sources or signer
  sessions. Schematic defaults stay labelled `schematic-unvalidated`
  until then.
- **Publication** — repository name, public or private, licence — is the
  repository owner's decision, taken with the governance above in view,
  not a default a tool chooses.

## Provenance rules (enforced by `tools/validate.py`)

- Every lexicon entry states `placeholder` and `validated` explicitly.
- `validated: true` requires a named `signer` and a `source`.
- A gloss label may only appear where a cited source supports the label.
  Form fields stay placeholder until signer-validated; a supported label
  is not a supported form.
- Uncertainty is data: confidence, unresolved name-signs and medium-
  confidence readings are recorded in the entry or example, not smoothed
  away.
- Synthesised or schematic material is labelled as such wherever it
  appears, including in rendered frames and print.

## Source licences

Every source in `data/sources.json` carries its licence and access terms,
checked at the source, with the date checked. The standing rules:

- **Link, don't scrape.** Restricted lexica are linked to at entry level.
  BSL SignBank is the clearest case: non-commercial use only, not
  available for licensing or bulk redistribution, no scraping without
  written permission. It validates a signer-authored entry; it does not
  fill one.
- **Open corpora keep their terms.** Corpus NGT and Corpus LSFB are
  CC BY-NC-SA; Corpus Libras is openly accessible; ASL-LEX data is
  CC BY 4.0 per its download page/OSF metadata but CC BY-NC 4.0 per
  its site footer/GitHub — we follow the stricter CC BY-NC terms
  (NC carve-out on imported entries) until resolved, with its
  reference videos under separate copyright, link-only. Reuse
  follows the licence, with credit, in every output including print.
- **Books are cited, not copied.** Grammars and dictionaries in print are
  referenced by author, title and year; their text and illustrations are
  not reproduced.
- **Fonts are credited.** Print and PDF output set in Noto Sans / Noto
  Sans SignWriting credits the SIL Open Font License 1.1 in the document.
- When a licence is unclear, the source is treated as link-only until
  clarified at the source. "Probably fine" is not a licence.

## Consent and identity

Name-signs, signer video and signer-authored entries carry the person's
consent and chosen attribution. Identity or style layers in synthesis are
opt-in only. A signer's image or signing style is never a default.
