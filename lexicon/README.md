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
  "handshape": "optional: a per-finger spec object, or a bare preset name (see docs/format.md, Handshapes)",
  "note": "what is known, what is not"
}
```

Conventions are per-language, declared in the language pack, not here.
ASL's pack declares `name_sign_convention: gloss+handshape`: an ASL
name-sign entry is a (gloss, handshape) pair, and `asl.json`'s
NAME-SIGN-A/B follow that. Other languages' name signs are not
initial-based by default and their entries carry a `handshape` only
where a source supports one.

`bsl.json`, `lsfb.json` and `sts.json` are deliberately empty of entries:
their best lexical sources (BSL SignBank — non-commercial, no bulk
redistribution; Lex-LSFB under CC BY-NC-SA with attribution duties;
Svenskt teckenspråkslexikon — no bulk/API and no licence stated at
source, compendium lists CC BY-NC-SA unconfirmed) do not license
bulk-importing labels into this repository, and no signer has authored
entries yet. An empty lexicon that says why is worth more than a full one
that cannot say where it came from.

`data/concepts.json` is not a lexicon: it maps concepts across
`ase`/`dse`/`lpsl` for explicit `^fb:<donor-code>` fallback borrowing
(see `docs/format.md`). Its `gap` glosses (currently NGT `VANDAAG`,
`NACHT`, `GAAN`, `WERKEN`) are evidenced labels with no entry here —
that absence is the point, and the validator rejects a gap gloss that
exists in a dictionary (documenting it forces a status change) just as
it rejects a documented gloss that does not. Fallback availability
never adds to the documented counts above.

Check the data with `python3 tools/validate.py` from the repository root.
