# Translation guide (for translation agents)

Status: proposal for owner review (stage 8.2, decision 0055)

You are translating one document of the Uniti Standard from Indonesian into
English. The English text becomes the **only** normative text, and the
Indonesian text is archived and never used again. Nothing can be recovered
later, so anything you lose is lost for good.

## 1. The golden rule

**Same meaning, nothing more, nothing less.**

- Translate every sentence, table cell, list item, example, and note. Do not
  summarize or merge sentences, and do not drop anything.
- Do not improve, clarify, correct, or "tidy up" the content, even when a
  sentence looks clumsy or a rule looks wrong. That is not your job. Record
  the doubt instead (§7).
- Do not add explanations, examples, or rules that are not in the source.
- When the source can be read two ways, keep both readings possible in
  English if you can, and record it (§7). Never pick one silently.

## 2. Names and terms

- Use [`tabel-nama.md`](tabel-nama.md) for every machine-read name and every
  glossary term. **One Indonesian term always becomes the same English term.**
  Never use a synonym for variety.
- Section 12 of the table lists the prose terms. If you meet a term that is
  defined in `01-istilah.md` but missing from the table, stop and record it
  (§7). Do not invent a translation.
- Inside code blocks and `inline code`, every name follows the table exactly.
  Notation must still be valid after translation (§5).
- Owner names stay as they are (`rudi`, `kemah-ceria`, `klinik-sehat`).
  Person names stay too (Rudi, Dewi). Module, concept, property, rule, and
  example names in examples are translated into plain English
  (`rudi/penyewaan/Sewa` → `rudi/rental/Rental`). Keep a list of every such
  example name you choose, in your notes file (§7), so the other documents
  use the same ones.

## 3. Requirement keywords and rule numbers

| Indonesian | English |
|---|---|
| WAJIB | MUST |
| TIDAK BOLEH | MUST NOT |
| SEBAIKNYA | SHOULD |
| SEBAIKNYA TIDAK | SHOULD NOT |
| BOLEH | MAY |

- Keep them in capitals, exactly where the source has them. Do not add
  requirement keywords where the source has none, and do not remove any.
- Rule IDs keep their number, and only the prefix changes (table §10):
  `**FAKTA-3.**` → `**FACT-3.**`. Every rule ID in the source must appear in
  the translation, in the same order. That includes revoked rules and rules
  written out of numeric order.

## 4. Structure must be identical

A script will compare source and translation. These must match one to one:

- headings, with the same level, order, and numbering (`## 2.`, `### 2.5`);
- tables, with the same number of rows and columns in the same order;
- lists, with the same number of items;
- code blocks, with the same count, order, and fence tag (`uniti` stays
  `uniti`);
- rule IDs, and principle IDs P1–P12;
- bold markers on defined terms and rule IDs.

Line wrapping: wrap prose at about 80 characters, as the source does.

## 5. Notation inside code blocks

- Apply the name table to every keyword, operation, card part, example part,
  value type, direction, and result phrase.
- Numbers: `150.000` → `150,000`, and `2,5` → `2.5`.
- Times: `09.00` → `09:00`.
- Dates: `6 Okt 2026` → `6 Oct 2026`, and `6 Oktober 2026` → `6 October 2026`.
- Time units: use natural English singular or plural (`1 day`, `3 days`,
  `1 month`).
- In examples, `D:` becomes `R:`. In prose, the letter **D** (diketahui per)
  becomes **R**, for example "per D" → "as of R". **T** stays **T**.
- Labels: `label.id Sewa` becomes `label.en Rental` in examples. Content
  vocabulary cards (`isi/kamus/`) keep **both** `label.en` and the original
  `label.id`. Other card parts (`definition`, `includes`, …) are English only.
- `penjelasan`, `nama`, `arti`, `pesan`, and other free text inside examples
  is translated like prose.
- Expected results must stay the same value: `150.000 IDR` → `150,000 IDR`,
  `ya` → `yes`, `ditolak oleh tidak_bentrok, hal r2` →
  `rejected by no_overlap, entity r2` (using the example names you chose).

## 6. Links

- Links to other normative documents use the new English file names (table
  §11): `[`01-fakta.md`](01-fakta.md)` → `[`01-facts.md`](01-facts.md)`.
- Links to `keputusan/NNNN-…` become `decisions/NNNN-…`. Keep the number. The
  file names of translated decisions will be given to you. If they are not
  given, write `decisions/NNNN` and record it.
- Links to archived material are removed from the standalone standard. This
  covers `uji/*.md` reports, `uji/periksa/`, `kajian/`, and `PERUBAHAN.md`.
  Keep the sentence, drop only the link, and put the marker
  `<!-- ARCHIVE-LINK: original-path -->` right after it. The reviewer decides
  each one. Links to `uji/acuan/kasus/...` are marked the same way, with
  `<!-- CASE-LINK: original-path -->`.

## 7. Notes file

For every translated document, write `‹name›.notes.md` in the notes folder
given in your task, never inside the standard's folder. It has four sections.
An empty section says "none".

1. **Doubts.** Sentences that can be read two ways, sentences you could not
   translate without changing meaning, and possible errors in the source.
   Give the source line and your translation.
2. **Missing terms.** Terms that are not in the name table.
3. **Example names chosen.** Indonesian → English.
4. **Links marked.** Every ARCHIVE-LINK and CASE-LINK.

## 8. Style

- Plain English with short sentences, one rule per sentence, as in the source.
- US spelling.
- Present tense, active voice where the source allows it.
- No jargon beyond the terms in the table.
- Keep the source's tone: neutral, exact, no marketing words.

## 9. Self-check before you finish

- [ ] Every heading, table row, list item, code block, and rule ID is present.
- [ ] Every requirement keyword is in the same place.
- [ ] Every machine-read name follows the table, with no Indonesian word left
      in code. Owner and person names are the only exception.
- [ ] Every link is either updated or marked.
- [ ] The notes file is written.
