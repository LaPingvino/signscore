# Lexicon

One JSON file per language. An entry exists only where a cited source
supports the **gloss label**; that never implies a supported **form**.
Every entry here is `placeholder: true, validated: false` until a Deaf
signer authors or validates it, with consent and provenance recorded —
see [docs/governance.md](../docs/governance.md).

Entry shape:

```json
{
  "duration": 0.8,
  "placeholder": true,
  "validated": false,
  "confidence": "high | medium | low, where transcription is the source",
  "full_form": "FSW:... or SLIPA:... (recorded once, from a checked source; absent until then)",
  "source": "where the gloss label is supported, with date checked",
  "signer": "who authored/validated the form, with consent recorded; absent until then",
  "variants": ["regional or register variants, named not merged silently"],
  "note": "what is known, what is not"
}
```

`bsl.json` and `lsfb.json` are deliberately empty of entries: their best
lexical sources (BSL SignBank — non-commercial, no bulk redistribution;
Lex-LSFB under CC BY-NC-SA with attribution duties) do not license
bulk-importing labels into this repository, and no signer has authored
entries yet. An empty lexicon that says why is worth more than a full one
that cannot say where it came from.

Check the data with `python3 tools/validate.py` from the repository root.
