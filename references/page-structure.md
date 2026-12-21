# Page structure and splitting rules

## Document order

```
01   QUESTION page (optional; only if the user supplies the question)
02…  Paragraph 1: Sample Essay notes → Structure Map (2 pages) → Sentence Rewriting (2 pages per sentence)
…    Paragraph 2: same
…    Paragraph 3: same
…    Paragraph 4: same
…    Paragraph 5: same
END  Vocabulary Bank (2–3 pages, by Content, Writing + Paper 4 Speaking tags)
```

## Unified Header Convention

- **Right pink header (`.eh-right`)**: unified as **`Points to note`** across every page.
- **Left header (`.eh-left` + `<small>`)**:
  - Notes pages: `Sample Essay` / `Sample Essay continued` + `<small>Paragraph N</small>`
  - Analysis pages: `Structure Map` / `Structure Map continued` + `<small>content · organisation</small>` (omit `Paragraph N` since each map immediately follows its paragraph)
  - Worksheet practice: `Sentence Rewriting` + `<small>language · S{M}</small>`
  - Worksheet answers: `Sentence Rewriting · Model Answers` + `<small>language · S{M}</small>`
  - Word bank: `Vocabulary Bank` / `Vocabulary Bank continued` + `<small>{Topic} · by content</small>`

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

- Page A (`Structure Map`): thesis/topic/pivot/restated-stance card, single-row `.co-flow` chips, **Cohesion** explanation line, `.sm-wrap` with left `.sm-main` card + 4 `.sm-branch` cards with exam takeaways.
- Page B (`Structure Map continued`): role-specific comparison table (`Prompt Alignment` for Intro; `Contrast & Evidence` / `HK Reality vs. AI` for Body; `Risks vs. Solutions` 1-to-1 closed loop for Concession; `Echo & Elevation` for Conclusion), 10–12 cross-topic reusable Key Expressions grouped by rhetorical function, Exam-Safe Writing Frames, and a brief exam-pitfalls note.
- Do not spill into a third page unless the user explicitly asks.

## Sentence Rewriting — 2 pages per sentence

For every sentence of the paragraph:

- **Practice page**
  - header `Sentence Rewriting` `<small>language · S{M}</small>`, right title `Points to note`;
  - left column: `original sentence` label, sentence with highlights/superscripts, Chinese translation (same font size as sentence), then `Rewrite 1` / `Rewrite 2` labels with **3 dotted lines each**;
  - right column: replacement notes for the items belonging to this sentence. Use `.col-right.ws-compact` when the sentence has ≥ 6 items;
  - bottom full-width **`Sentence Structure · 句法拆解`** (`.sstruct`): single-row skeleton chips (`.ss-flow`), `Grammar Highlights`, and `Rewrite Angles`.
- **Model answers page**
  - header `Sentence Rewriting · Model Answers` `<small>language · S{M}</small>`, right title `Points to note`;
  - `.model-list` with exactly 3 `.ma-card` entries, each showing a syntactic route badge (`路线 1/2/3`), pink-bullet rewrite, `句法骨架`, and `改写亮点`.

## Vocabulary Bank — 2–3 pages at the end of the pack

- Grouped into 6 Content categories for the essay's topic (2–3 categories per page).
- Every category combines `●` **100% coverage of the essay's topic collocations** + `✦` **high-frequency same-topic expansions** usable across related writing genres and HKDSE Paper 4 Speaking.
- Tag overly formal written-only expressions with `偏书面` and nest a lilac `.spk-box` (`↳ Speaking: ...`) directly underneath with a natural spoken alternative.

## Page numbers and QA checklist

- [ ] Every sentence has exactly one practice page + one model answers page.
- [ ] Every sentence page has exactly 3 model rewrites.
- [ ] Every replacement item (01…N) appears on the notes and in the corresponding sentence worksheet notes.
- [ ] No note / translation / answer is clipped by page overflow.
- [ ] Circled page numbers run continuously without gaps from 01.
- [ ] Paragraph labels match the essay paragraph (Paragraph 1, Paragraph 2, …).
- [ ] Watermark appears on every page, including page 01.
- [ ] The first page is the QUESTION page (if the question was supplied).
