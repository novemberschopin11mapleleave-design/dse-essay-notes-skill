# Page structure and splitting rules

## Document order

```
01  QUESTION page (optional; only if the user supplies the question)
02…  Paragraph 1: notes → Content & Organisation (2 pages) → Sentence Rewriting (2 pages per sentence)
…    Paragraph 2: same
…    Paragraph 3: same
…    …
```

- One continuous PDF. Page numbers are circled numbers at bottom right, starting at `01`.
- No cover page, no table of contents.
- If multiple paragraphs are provided, keep the above order and continue numbering; do not restart at 01 per paragraph.

## Notes pages

Per paragraph:

1. **First notes page** — header `Sample Essay` (or `Sample Essay continued` for paragraphs after the first) + `Points to note`; left column: original paragraph with highlights/superscripts + Chinese translation; right column: notes `01…` + subsequent notes until the page is full.
2. **Overflow pages** — three-column `.ov3` grid of the remaining notes, each with the circled page number. Use as many pages as needed.

Splitting rules of thumb:

- Keep the first page's right column full but never clipped: check the rendered page; reduce the number of notes on the first page until the bottom note is fully visible.
- Place the remaining notes in three columns. If a page still overflows, move notes to another page instead of shrinking fonts below the template sizes.
- Each note block should stay intact (do not split a note across pages/columns).
- Never let a note become clipped: `.page` hides overflow.

## Content & Organisation — always 2 pages per paragraph

- Page A: structure map (`thesis-card`, `co-flow`, `pnote`, `sm-wrap` with left `.sm-main` card + 4 `.sm-branch` cards on the right).
- Page B: comparison table (`co-table`), Key expressions (`kw-grid` two columns) and Writing frames (`tpl`).
- Do not spill into a third page unless the user explicitly asks; if content is too long, reduce keyword selections or template count rather than clipping.

## Sentence Rewriting — 2 pages per sentence

For every sentence of the paragraph:

- **Practice page**
  - header `Sentence Rewriting` + `Paragraph N · Sentence M`, right title `Points to note`;
  - left column: `original sentence` label, sentence with highlights/superscripts, Chinese translation (same font size as sentence), then `Rewrite 1` / `Rewrite 2` labels and dotted lines;
  - right column: replacement notes for the items belonging to this sentence. Use `.col-right.compact` if the sentence has more than 7 items.
- **Model answers page**
  - header same left title, right title `Model answers`;
  - `.model-list` with exactly 3 `.ans` entries (pink bullet + highlighted/soft text); no practice content repeated.

## Page numbers and QA checklist

- [ ] Every sentence has exactly one practice page + one model answers page.
- [ ] Every sentence page has exactly 3 model rewrites.
- [ ] Every replacement item (01…N) appears on the notes and in the corresponding sentence worksheet notes.
- [ ] No note / translation / answer is clipped by page overflow.
- [ ] Circled page numbers run continuously without gaps from 01.
- [ ] Paragraph labels match the essay paragraph (Paragraph 1, Paragraph 2, …).
- [ ] Watermark appears on every page, including page 01.
- [ ] The first page is the QUESTION page (if the question was supplied).
