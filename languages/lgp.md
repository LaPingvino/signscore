# LGP — Língua Gestual Portuguesa (Portuguese Sign Language)

- **ISO 639-3:** `psr` · alias `lgp`
- **Gloss labels:** Portuguese
- **Mouthing:** Portuguese
- **Fingerspelling:** one-handed datilologia, 26 letters + Ç and accented
  vowels distinguished by added movement. Swedish-origin alphabet,
  distinct from Libras — same gloss language, different sign language.
- **Recognition:** constitutionally recognised as a language of education
  in 1997 (article 74).
- **Status:** engine `schematic-unvalidated`.

## Grammar features that stress the format

- **Five parameters:** hand configuration, place of articulation,
  movement, hand orientation, and the non-manual component. Orientation is
  named in the language's own description — and is precisely what the
  prototype rig does not model (finger direction only, no palm facing).
- **Word order is LGP's, not Portuguese's**, and there is no consensus yet
  on the predominant order (SOV and OSV are both argued). A gloss line
  must therefore record observed order, never Portuguese order with signs
  substituted.
- **Questions:** facial expression plus interrogative signs, typically
  sentence-final. **Negation:** head movement, the sign `NÃO`, or a
  negative verb form (e.g. `NÃO-QUERER` as a form of its own) — three
  strategies the format must distinguish, not one `[neg …]` for all.
- **No indirect speech:** reported discourse is done by shifting position
  in space and taking each role — role shift as a grammatical obligation,
  not a narrative option. `[rs:a …]` carries real weight here.
- **Gender and number:** feminine marking for animates with `MULHER` as a
  prefix-like element; plural by repetition, two-handed redoubling, or
  numeral/determinative incorporation. Repetition is already a marker
  (`++`); redoubling and incorporation are not.
- **Tense** is lexical and spatial (time signs, direction, aspectual
  non-manuals), not verbal conjugation — aspect markers matter more than
  tense markers.

## Sources (licence checked at source, 2026-12-17)

- **Amaral, Coutinho & Delgado-Martins (1994)**, *Para uma gramática da
  Língua Gestual Portuguesa* (Caminho) — the pioneering grammar; still the
  foundation teaching rests on. Book; cite.
- **Baltazar (2010)**, *Dicionário de Língua Gestual Portuguesa* (Porto
  Editora) — dictionary. Book; cite. The first LGP dictionary was
  Bettencourt's *Gestuário* (1992).
- **Corpus de Referência da LGP** (Universidade Católica Portuguesa,
  project PTDC/LLT-LIN/29887/2017) — 117 hours of discourse, partially
  annotated, lexical units transcribed in gloss with grammatical
  annotation; basis of the "LGP Fundamental" digital vocabulary and the
  PE2LGP Portuguese→LGP gloss translator. Access terms are the project's;
  no open licence was stated at the sources checked — treat as
  link-and-ask, not bulk reuse.
  <http://web.tecnico.ulisboa.pt/hugo.nicolau/publications/2021/Goncalves-Linguamatica-2021.pdf>

## Can / cannot express yet

Can: Portuguese gloss labels including diacritics, `FS-Ç` charset,
role-shift scopes, repetition. Cannot: validated forms, palm orientation,
negative-verb forms as a class, plural redoubling/incorporation markers,
fingerspelling letter forms (including movement-distinguished accented
vowels), LGP scope semantics. LGP is the least openly resourced language
in this repository: no open corpus licence found, grammar consensus still
forming. That makes signer-led codification more important here, not less.
