---
name: dse-essay-notes-skill
description: Turn a user's DSE/HKDSE English essay (clean text, PDF, or black-on-white image) plus per-paragraph, line-by-line replacement-word lists into a complete handwritten-style notes PDF: replacement-word notes with Chinese translations, two pages of Content & Organisation analysis per paragraph, and Sentence Rewriting worksheets with three natural model answers per sentence, all with an optional baked-in watermark. Use when the user asks for 整理笔记, 替换词笔记, 结构分析, 造句工作纸, 段落笔记, or says 像之前 AI in Education 那份一样.
---

# DSE Essay Notes Skill

Build a complete, print-ready A4 notes pack from the user's own essay and their per-paragraph replacement-word lists. The result must look like the existing *AI in Education* notes: dark paper texture, Caveat / LXGW handwriting fonts, pink highlighter, circled numbers, superscript references and circled page numbers.

## Output structure

One A4 PDF with continuous circled page numbers. Right-hand pink header (`.eh-right`) is unified as **`Points to note`** on every page; left-hand headers carry the page title plus HKDSE rubric dimension (`content · organisation` or `language`).

- **Page 01 (optional):** the original QUESTION page (English question + Chinese translation), if the user supplies the question.
- **For each paragraph, in essay order:**
  1. **Replacement-word notes (`Sample Essay` / `Sample Essay continued`)** — original paragraph on the left (replaceable phrases highlighted in pink, superscript numbers), Chinese translation below, and **Points to note** in the right column. If the right column overflows, continue on three-column `.ov3` pages reading **top-to-bottom per column** (`.ov3-col`, max ~15 items per page).
  2. **Content & Organisation (`Structure Map` / `Structure Map continued` + `<small>content · organisation</small>`) — exactly 2 pages**
     - Page 1: thesis/topic/pivot/restated-stance card at the top, single-row structure-flow chips, a **Cohesion** line explaining how linkers glue sentences together, 段旨 (main idea) card on the left, and 4 branches on the right with exam takeaways. Do **not** prefix `Paragraph N` on the Structure Map header since each map immediately follows its paragraph.
     - Page 2: role-specific comparison table (Intro: `Prompt Alignment`; Body: `Contrast & Evidence` / `HK Reality vs. AI`; Concession: `Risks vs. Solutions` 1-to-1 closed loop; Conclusion: `Echo & Elevation`), **10–12 cross-topic reusable Key Expressions** grouped by rhetorical function (never dump the full notes list again), **Exam-Safe Writing Frames** (pre-audited for zero dangling participles / loose `that`-clauses), and a short exam-pitfalls note.
  3. **Sentence Rewriting (`Sentence Rewriting` / `Sentence Rewriting · Model Answers` + `<small>language · S{M}</small>`) — 2 pages per sentence:**
     - Practice page: original sentence (highlighted + superscripts), Chinese translation at the **same size** as the sentence, `Rewrite 1` and `Rewrite 2` (**3 dotted lines each**) in the left column; right column is the **Points to note** for that sentence's items (use `.ws-compact` when ≥ 6 items); full-width **`Sentence Structure · 句法拆解`** card at the bottom (single-row skeleton chips + `Grammar Highlights` + `Rewrite Angles`).
     - Model answers page: heading `Sentence Rewriting · Model Answers`, **3 genuinely distinct `.ma-card` rewrites**, each with a syntactic route badge (`路线 1/2/3`), pink bullet rewrite, `句法骨架`, and `改写亮点`.
- **End-of-pack Vocabulary Bank (`Vocabulary Bank` / `Vocabulary Bank continued` + `<small>{Topic} · by content</small>`) — 2–3 pages:**
  - Grouped by 6 **Content** themes for the essay's topic (usable across all related writing genres — argumentative essays, articles, speeches, letters — and **HKDSE Paper 4 Speaking**).
  - Two layers per category: `●` **100% coverage of the essay's topic collocations** + `✦` **high-frequency same-topic expansions**.
  - **Writing vs. Speaking register tags:** tag overly formal written-only expressions with `偏书面` and attach a nested lilac micro-box (`↳ Speaking: ...`) with a natural HKDSE Paper 4 spoken equivalent; untagged expressions work naturally for both Writing and Speaking.
- All pages, including page 01 if present, carry the confirmed watermark.

## Step 0 — confirm the watermark first

**Never skip this step.** Before building anything, ask the user:

> 这份笔记要加水印吗？
> - 使用固定署名：**{default_watermark_name}**（from `config.json`）
> - 使用其他署名（请用户输入）
> - 不加水印

For this account the default name is fixed as **ManYan Zhang**, but still ask and wait for confirmation. For other users, always ask; every computer/user may have a different signature.

After the answer, run one of:

```bash
python scripts/make_watermark.py --name "ManYan Zhang"
python scripts/make_watermark.py --name "Other Name"
python scripts/make_watermark.py --none
```

The script writes `assets/paper_current.jpg`. The template CSS uses `paper_current.jpg` as the page background, so the watermark is **baked into the page background** (not a PDF annotation / editable text / removable layer). The same script also writes `assets/watermark_signature.png` and `assets/watermark_preview.jpg`.

If the user supplies the original question (English + Chinese, or an original PDF page), include it as page 01 using the `question-page` markup in `assets/layout-reference.html`. If no question is supplied, start at page 01 with the first paragraph's notes; do not invent a question.

## Input contract

### A. The essay (source of truth)

- Prefer plain text, then PDF, then a clean black-on-white image. Do **not** rely on highlighter-marked screenshots.
- The user normally provides paragraphs and the title already separated. Keep their wording, title, paragraph order, capitalisation, punctuation, dashes and quotation marks exactly.
- Split each paragraph into complete sentences and number them. Keep a sentence's internal punctuation intact (dashes, semicolons, dashes inside quotes).
- **Voice profile:** before generating anything, note the writer's own register and style — formality level, average sentence length, how abstract/concrete the vocabulary is, punctuation habits, use of first person, how hedged or assertive the stance is. The user is the teacher who wrote this model essay. Replacements and rewrites must sound like **the same writer**, not a generic DSE student or a more ornate AI. Do not make the essay more literary, more American, more academic or more casual than it already is.

### B. The replacement list (a pointer, not a transcription)

The user supplies one line per group, grouped by paragraph:

```text
Paragraph 3
1. Furthermore
2. on a broader societal scale
3. serves as powerful catalyst (原 serves as)
...
```

The line may contain voice-input errors, missing words, spelling errors or Chinese glosses. **Use the essay as the authority for wording; use the list to locate what the user wants replaced.** Align each line back into the correct paragraph:

1. Only search inside the paragraph the user named.
2. Try exact match first; then case/punctuation-insensitive; then inflected forms (`grappling` ↔ `grapple`, `pored over` ↔ `pore over`); then fuzzy match; use the line order and immediate context to break ties.
3. Honour parenthetical instructions:
   - `原 ...，转原形` → the note headword is the base form, but the essay highlight uses the original surface form.
   - `保留 ...` / `不替换` → keep that word in the text; if it has no replacement, still highlight it only if the user clearly asked to note it; do not invent replacements.
   - `拆` / two groups on one line → split into separate numbered items and report the split.
   - duplicate headwords (e.g. `celebrity tutors` appearing twice) → create two independent numbered items with the same headword.
   - ellipsis frameworks (`equate … with`, `lies not in … but in …`, `transforming … into …`) → highlight the full frame and keep the inner items as their own superscripted items.
4. Each aligned item gets a number 01…N (continuous within that paragraph) and an exact span in the essay. Every line must map to exactly one span; every sentence must keep its sentence number.

If a line cannot be mapped confidently, choose the closest phrase in that paragraph in sequence and note the uncertainty briefly in the final reply (do not block the whole output for it).

### C. Optional reference library (e-books, tutoring notes, exemplars)

If the user provides extra books, tutoring-school notes or exemplar essays, do **not** paste large documents into the prompt. Store them privately (e.g. `reference_library/private/`, git-ignored), extract/chunk them by section, and tag them by source, genre, level and sentence function. Retrieve only relevant excerpts when choosing replacements/frames; treat them as evidence, not truth. Keep copyrighted full texts out of the public repo. See `references/reference-library.md`.

### D. Optional online verification

When unsure about a form, collocation or register, verify with the resources in `references/web-verification.md` (SKELL/COCA/Ludwig/Reverso for collocation examples; LanguageTool for grammar; HKEAA scripts for DSE register). Use QuillBot/DeepL Write only as candidate generators — never as final judges. Send only the shortest phrase/sentence needed to a third-party site, not a whole student essay, and only if the user is comfortable. A grammar checker does not prove collocation or register quality.

## Content rules

### Replacement notes

For each item, write:

- **headword** — normalised English (base form where the user asked for `原形`);
- **2–3 alternatives** that fit this context and register — not a thesaurus dump; check the sentence around it;
- **Chinese gloss** — short, natural translation of the meaning in context.

Keep alternatives grammatical in the original sentence where possible. For verbs, prefer base forms; for fixed frames, give matching frames.

**Quality gate R is mandatory** (full rules: `references/quality-gates.md`):

- Do **not** generate the final 2–3 straight away. Generate **4–6 candidates** per item, then filter.
- Test each candidate inside the **complete original sentence**. Keep only candidates that pass **meaning, form/frame, collocation, register/DSE tone, level/utility, drop-in/read-aloud, set quality**. If fewer than 2 pass, generate more; **never pad with a failing synonym**.
- Form-lock: the alternative must match the headword's grammatical category, transitivity, preposition/complement, determiners, number, active/passive frame and base-vs-inflected convention. A different part of speech or pattern is a rejection, not a "rewrite".
- If the user supplied replacements, audit them through the same gates; do not pass them by default.

### Translations

- Translate the paragraph into natural Simplified Chinese. The Chinese translation sits below the English in the notes page.
- On **Sentence Rewriting practice pages**, the translation must be the **same font size as the original sentence**.
- On notes pages, if the paragraph + translation overflows the page height, reduce the translation font slightly (or adjust layout) so nothing is clipped; the essay paragraph must remain complete.

### Sentence Rewriting

- **Every sentence gets a practice page and a model-answers page**; never skip or merge two sentences unless the user explicitly asks.
- On each answer page write exactly **3 natural rewrites** in the same handwritten font, each followed by nothing else, with pink bullet dots. Do not use numbers if the template shows bullets.
- Generate **4–5 candidate rewrites** first, then filter through **Gate W** (`references/quality-gates.md`). Keep exactly 3 that pass every gate; if fewer than 3 pass, generate more.
- Each rewrite must be a **complete, grammatical sentence** that preserves meaning, stance, evidence, modality, hedging, cause/effect, tense/person/number and the sentence's rhetorical job. **No new reasons, examples, claims or evaluations.**
- The rewrites must read like a strong DSE student wrote them — natural collocations, varied syntax, not mechanical word-by-word synonym swapping or "AI translation" style. The three answers should use genuinely different syntactic routes where natural (fronting, voice, clause structure, participle, cleft), not just synonyms or the same opener three times.
- Use the target replacements from the notes naturally, but do not force all of them into one sentence.
- Audit the final rewrites in a **separate reviewer pass** using `references/reviewer-prompt.md` (or a sub-agent if your harness supports one). Do not let the generating pass mark its own homework.

### Content & Organisation (2 pages per paragraph)

If the user supplied their own paragraph analysis (段旨 / 分论点 / 例子 / 结构), use it as the source of truth. Otherwise analyse the paragraph yourself:

- **Page 1 structure map**
  - thesis / topic sentence in the top card (for an intro use `THESIS STATEMENT`; for a body paragraph `TOPIC SENTENCE`; for a concession paragraph `CONCESSION`; for a conclusion `THESIS`);
  - structure-flow chips (4–6 steps), a one-line logic chain;
  - 段旨 / main-idea card on the left with a short version and a back-reference (e.g. `↩ 回扣 S12`);
  - 4 branches on the right: background / problem, sub-argument 1, sub-argument 2 / turn, conclusion — each with a tag, title, evidence lines and a Chinese one-line summary; include sentence numbers `(S1–S3)`.
- **Page 2**
  - comparison table (3 columns when possible: 对比 / 例子 | 普通情况 | AI, or 2 columns for conclusion paragraphs);
  - Key expressions — two columns, English + Chinese, bullets, 2–3 headings;
  - Writing frames — 6–8 sentence templates from the paragraph.

Use the markup in `assets/layout-reference.html` (`thesis-card`, `co-flow`, `sm-wrap`, `sm-branch`, `co-table`, `kw-grid`, `tpl`, etc.) and `assets/notes.css`.

## Mandatory quality gates

Every final replacement candidate and every model rewrite must pass the gates in `references/quality-gates.md`. The default workflow is **overgenerate → test → filter → independent review**, not "write the first two synonyms". Key rules:

- Gate R (replacements): meaning, form/frame, collocation, register/DSE tone, level/utility, drop-in/read-aloud, set quality.
- Gate W (rewrites): fidelity, target use, grammar/idiom, register, rhetorical job, genuine rewriting, no inflation, Chinese check.
- A candidate that needs other words changed beyond normal inflection **fails**; the visual format has no place for an "almost fits" replacement.
- If fewer than 2 replacements or fewer than 3 rewrites pass, generate more. Do not pad with a failing item.
- Run the structured self-interrogation in `references/self-interrogation.md` (V1–V8 / W1–W8) before keeping a candidate. The key test is the **complete original sentence with only normal inflection**.
- Perform a separate reviewer pass (`references/reviewer-prompt.md`); never let the generating pass mark its own homework. If your harness exposes another LLM provider (GPT/Gemini/Claude/etc.), use a different model as an independent blind reviewer (`references/multi-model-review.md`).

This is slower than writing synonyms directly, and it is required. The student-visible PDF stays clean; keep any QA count internally.

## Visual & editorial rules (non-negotiable)

Follow `references/design-system.md` and `assets/notes.css` exactly:

- A4, dark paper texture (`paper_current.jpg`), **Caveat** for English and **LXGW WenKai Light** for Chinese; the watermark signature uses **Great Vibes**.
- Pink/rose highlighter `#f3aecb` as a soft gradient, not flat yellow.
- **Unified headers:** Caveat `17pt`; right title unified as pink **`Points to note`** on every page; left title + `<small>` rubric tag (`content · organisation` on Structure Map pages; `language · S{M}` on Sentence Rewriting pages; `{Topic} · by content` on Vocabulary Bank pages), hand-drawn rule underneath.
- **Spelling consistency & zero meta-traces:** lock **100% American English OR 100% British English** across the entire pack (matching the source essay; never mix). Never leave AI/editing/comparison meta-comments (such as "对比原稿", "原初稿", "新增闭环") in student-facing PDFs — every note must read cleanly in the teacher's own authoritative voice.
- Body essay `.en` 9.85pt; notes head `.nh` 9pt with pink highlight; alternatives `.alt` 7.65pt; Chinese `.nzh` 6.8pt; circled note numbers `.num` 5.2mm; circled page number `.pagenum` 9mm bottom-right.
- Notes columns: use `.col-right` for the first page; when items overflow, use three-column `.ov3` pages with `.ov3-col` wrappers reading top-to-bottom. On sentence practice pages, use `.col-right.ws-compact` when the sentence has ≥ 6 items so the bottom `.sstruct` card never clips.
- Always run `python scripts/qa_lint.py notes.html --spelling us` (or `--spelling uk`) before rendering, and inspect the rendered PDF visually for clipping, page numbering, labels, and fonts.

## Workflow

1. **Ask the watermark question** (Step 0) and wait for the answer. Run `scripts/make_watermark.py`.
2. **Normalise the essay** — extract paragraphs, sentences, title; confirm paragraph numbering.
3. **Align the replacement list** to exact spans in each paragraph; resolve inflections, keep/split instructions and duplicates.
4. **Generate replacements + Chinese glosses** for every item — overgenerate 4–6 candidates, apply **Gate R**, keep 2–3 that pass; never pad with a failing synonym.
5. **Generate Content & Organisation** (2 pages per paragraph) — use the user's analysis if provided, else derive it.
6. **Generate model rewrites** — 4–5 candidates per sentence, apply **Gate W**, keep exactly 3.
7. **Independent reviewer pass** — use `references/reviewer-prompt.md` with another LLM if available (see `references/multi-model-review.md`), a separate agent, or a fresh pass; replace any rejected candidate/rewrite and keep a short internal QA count.
8. **Build one HTML file** containing all pages in order, with continuous page numbers. Link `assets/notes.css` and use `assets/layout-reference.html` as the skeleton. Do not include the watermark as HTML text; it comes from `paper_current.jpg`.
9. **Render** with `python scripts/render_pdf.py notes.html notes.pdf`. Check the PDF visually for clipping, page numbering, labels, fonts.
10. **QA:**
   - every replacement-list line mapped exactly once (or explicitly flagged);
   - every replacement item has 2–3 candidates that passed Gate R;
   - every sentence has 2 pages and exactly 3 model rewrites that passed Gate W;
   - no notes/cell is cut off; overflow pages are 3-column;
   - page numbers are continuous and page 01 is the question page if provided;
   - watermark present on every page, including page 01;
   - headings use the right paragraph number (`Paragraph N`), not `Paragraph 1` everywhere.
11. Deliver the PDF (and the editable HTML source). Keep output filenames descriptive, e.g. `Paragraph1_Intro_Full.pdf`, `AI_in_Education_Full_Notes_5_Paragraphs_WM.pdf`.

## Repository map

- `assets/notes.css` — complete stylesheet (includes content-map, notes, worksheet and watermark styles).
- `assets/layout-reference.html` — skeleton for question page / notes page / content map / comparison page / worksheet / model answers.
- `assets/fonts/` — Caveat, LXGW WenKai Light, Great Vibes.
- `assets/paper.jpg` — clean page background; `assets/paper_current.jpg` — active background (watermark baked in).
- `scripts/make_watermark.py` — generates the signature and bakes it into `paper_current.jpg`.
- `scripts/render_pdf.py` — Chrome/Edge headless HTML→PDF.
- `scripts/check_grammar.py` — optional LanguageTool check for short sentences.
- `scripts/qa_lint.py` — automated pre-render linter for US/UK spelling consistency, informal/slang blacklist, meta-leak words, and continuous page numbers.
- `references/design-system.md` — tokens, typography, component classes.
- `references/input-format.md` — how to express the replacement list.
- `references/page-structure.md` — page order and splitting rules.
- `references/quality-gates.md` — mandatory Gate R (replacements) and Gate W (sentence rewrites), with worked examples.
- `references/self-interrogation.md` — structured V1–V8 / W1–W8 verification questions and worked dialogues.
- `references/reviewer-prompt.md` — independent reviewer / sub-agent prompt for the QA pass.
- `references/multi-model-review.md` — optional GPT/Gemini/Claude/Copilot blind review setup and adjudication rules.
- `references/reference-library.md` — how to ingest and retrieve e-books/tutor notes safely.
- `references/web-verification.md` — online corpora, dictionaries, grammar and paraphrase tools, with usage limits.
- `references/related-skills.md` — reviewed writing/grammar skills from GitHub and what was borrowed from each.
- `examples/sample-input.md` — a worked input example.
- `examples/reference-manifest-template.md` — how to hand over e-books/tutor notes for the local reference library.
- `examples/review-packet-template.md` — portable blind-review packet for another LLM.
- `config.json` — default watermark name (`ManYan Zhang`) and prompt settings.
