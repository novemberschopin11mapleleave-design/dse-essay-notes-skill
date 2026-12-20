# DSE Essay Notes Skill

Turn **your own essay** + a **per-paragraph list of words to replace** into a complete handwritten-style study-notes PDF:

- replacement-word notes with 2–3 contextual alternatives and Chinese meanings;
- two pages of **Content & Organisation** analysis per paragraph;
- **Sentence Rewriting** worksheets — every sentence gets a practice page and three natural model rewrites;
- a configurable **“ManYan Zhang” signature watermark** baked into every page.

Built for HKDSE English Paper 2 writing notes, but usable for any argumentative essay.

![Question page](assets/previews/01-question.jpg)

| Notes | Notes overflow (3 columns) |
|---|---|
| ![Replacement notes](assets/previews/02-notes.jpg) | ![Notes overflow](assets/previews/03-notes-overflow.jpg) |

| Content & Organisation · Structure Map | Content & Organisation · Comparison & Templates |
|---|---|
| ![Structure map](assets/previews/04-structure-map.jpg) | ![Comparison page](assets/previews/05-comparison.jpg) |

| Sentence Rewriting · Practice | Sentence Rewriting · Model answers |
|---|---|
| ![Worksheet](assets/previews/06-worksheet.jpg) | ![Model answers](assets/previews/07-model-answers.jpg) |

## What it produces

Page order is fixed and keeps the same template throughout:

1. **Page 01 — QUESTION page** (if the original writing question is supplied): English question + Chinese translation.
2. **For each paragraph, in essay order:**
   - **Replacement-word notes** — original paragraph on the left (replaceable phrases highlighted, superscript numbers), Chinese translation below, `Points to note` in the right column. If the column overflows, continue on three-column pages.
   - **Content & Organisation — exactly 2 pages**:
     - structure map: thesis/topic sentence, structure flow, logic chain, main-idea card + branches with evidence and sentence numbers;
     - comparison table, Key expressions and Writing frames.
   - **Sentence Rewriting — 2 pages per sentence**:
     - practice page: original sentence with highlights, same-size Chinese translation, `Rewrite 1` / `Rewrite 2` dotted lines in the left column; right column is the replacement notes for that sentence;
     - model answers page: three natural rewrites with pink bullet dots.
3. Page numbers are continuous circled numbers (`01`, `02`, …).

## Inputs

### 1. Your essay

Plain text, PDF, or a clean black-on-white image. The essay is the **source of truth**:

- paragraph breaks and title are supplied by you;
- wording, punctuation, dashes and quotation marks are preserved;
- sentences are split and numbered automatically.

### 2. Your replacement list

Grouped by paragraph, roughly one group per line:

```text
Paragraph 1
1. Gone are the days when
2. grapple with formidable challenges (原 grappling，转原形)
3. foolishly (状语保留)
...
```

The list does **not** need to be clean. Voice-input errors, spelling slips and missing grammar markers are tolerated: every line is matched back into the correct paragraph of the essay using exact → inflection → fuzzy matching plus line order and context. Parenthetical instructions are honoured:

- `原 …, 转原形` — show base form as the headword, highlight the original surface form;
- `保留`, `不替换` — keep that word untouched;
- `拆` / two groups on one line — split into two numbered items;
- repeated headwords (e.g. `celebrity tutors` at two places) — two independent items;
- frames with ellipses (`equate … with`, `lies not in … but in …`, `transforming … into …`) — highlight the frame and keep inner items as their own superscripts.

### Optional

- the original question text (English + Chinese) for page 01;
- your own Chinese translation;
- your own Content & Organisation analysis (段旨 / 分论点 / 例子 / 结构) — otherwise it is generated automatically.

## Watermark — always confirmed first

Before generating anything, the skill asks:

> **这份笔记要加水印吗？**
> - 使用固定署名（默认 **ManYan Zhang**）
> - 使用其他署名
> - 不加水印

The default name lives in `config.json` (`default_watermark_name`) and is pre-set to **ManYan Zhang** for this account, but the question is still asked every time. Other users/computers can supply their own name or choose no watermark.

![ManYan Zhang watermark](assets/watermark_preview.jpg)

How it is applied:

- signature in **Great Vibes** with a hand-drawn swash and sparkles (✦);
- large faint signature across the centre (≈ 8.5 % opacity) + smaller, more visible signature at bottom-left (≈ 30 %), both **under the text**;
- baked into `assets/paper_current.jpg` — not a PDF annotation, not selectable text, not a removable watermark layer; there is no “remove watermark” toggle;
- applies to every page, including the QUESTION page;
- choosing “不加水印” copies the clean `assets/paper.jpg` to `paper_current.jpg`.

Rebuild it manually:

```bash
python scripts/make_watermark.py --name "ManYan Zhang"
python scripts/make_watermark.py --name "Other Name"
python scripts/make_watermark.py --none
```

## Design template

The look is the *AI in Education* handwritten-notes style. Full stylesheet: [`assets/notes.css`](assets/notes.css); skeleton markup: [`assets/layout-reference.html`](assets/layout-reference.html).

| Element | Spec |
|---|---|
| Page | A4 210 × 297 mm; padding `12mm 14mm 10mm 15mm` |
| Paper | dark paper texture `#2a2826` + `paper_current.jpg` |
| Ink | `#d9cbf1` body, `#f1e6ff` strong, `#b3a5cf` muted, `#8b7fa6` faint |
| Highlighter | pink `#f3aecb` / soft pink gradient (not flat yellow) |
| English font | **Caveat** (handwritten) |
| Chinese font | **LXGW WenKai Light** |
| Signature font | **Great Vibes** |
| Headings | Caveat `17pt`; right title in pink: `Points to note` / `Model answers` / `Structure Map`, hand-drawn rule below |
| Notes | circled number 5.2 mm · headword 9pt on pink highlight · alternatives 7.65pt · Chinese 6.8pt |
| Page number | 9 mm pink circle, bottom-right |
| Overflow notes | 3-column grid (`ov3`) |
| Dense sentence right column | `compact` mode when a sentence has > 7 items |
| Watermark | baked into page background; never an annotation |

## Repository structure

```text
dse-essay-notes-skill/
├── README.md
├── SKILL.md
├── config.json
├── LICENSE
├── dse-essay-notes-skill.skill
├── assets/
│   ├── notes.css
│   ├── layout-reference.html
│   ├── layout-reference.pdf
│   ├── paper.jpg               # clean background
│   ├── paper_current.jpg       # active background (watermark baked in)
│   ├── watermark_signature.png
│   ├── watermark_preview.jpg
│   ├── previews/               # README preview images
│   └── fonts/
│       ├── Caveat.ttf
│       ├── LXGWWenKai-Light.ttf
│       └── GreatVibes-Regular.ttf
├── references/
│   ├── design-system.md
│   ├── input-format.md
│   └── page-structure.md
├── scripts/
│   ├── make_watermark.py
│   └── render_pdf.py
└── examples/
    └── sample-input.md
```

## Install / use

1. Put this folder in your agent's skills directory (or load `SKILL.md` as the skill instruction).
2. Requirements: Python 3.10+, Pillow (for watermark generation), and Chrome / Edge / Chromium for HTML→PDF rendering.
3. Give the agent:
   - your essay text/PDF/image;
   - your replacement list grouped by paragraph;
   - optionally the question and/or your own content analysis.
4. The agent asks for the watermark name (or none), builds one HTML file, renders it with `scripts/render_pdf.py`, and returns one PDF + the HTML source.

Example prompt:

```text
帮我整理这份范文的笔记，像之前 AI in Education 那样。
水印用 ManYan Zhang。
[范文]
[每段替换词清单]
```

## License

MIT for the scripts and template. Bundled fonts (Caveat, LXGW WenKai Light, Great Vibes) are distributed under the SIL Open Font License; the licence texts are included in `assets/fonts/OFL-*.txt`.
