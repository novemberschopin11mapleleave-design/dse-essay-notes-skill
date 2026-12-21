# DSE Essay Notes Skill

Turn **your own essay** + a **per-paragraph list of words to replace** into a complete handwritten-style study-notes PDF:

- replacement-word notes with 2–3 contextual alternatives and Chinese meanings;
- two pages of role-specific **Structure Map** (`content · organisation`) analysis per paragraph, with Cohesion lines, prompt alignment / contrast / closed-loop tables, and exam-safe writing frames;
- **Sentence Rewriting** (`language`) worksheets — every sentence gets a practice page (with 3 writing lines per rewrite + bottom **Sentence Structure · 句法拆解** card) and 3 natural model rewrites (each with syntactic route badge & skeleton breakdown);
- an end-of-pack **Vocabulary Bank** grouped by Content themes with **Writing + HKDSE Paper 4 Speaking** register tags (`偏书面` + `↳ Speaking:` natural spoken alternatives);
- a unified **`Points to note`** right-hand pink header and configurable **“ManYan Zhang” signature watermark** baked into every page.

Built for HKDSE English Paper 2 writing notes, but usable for any argumentative essay.

![Question page](assets/previews/01-question.jpg)

| Notes | Notes overflow (3 columns) |
|---|---|
| ![Replacement notes](assets/previews/02-notes.jpg) | ![Notes overflow](assets/previews/03-notes-overflow.jpg) |

| Content & Organisation · Structure Map | Content & Organisation · Comparison & Templates |
|---|---|
| ![Structure map](assets/previews/04-structure-map.jpg) | ![Comparison page](assets/previews/05-comparison.jpg) |

| Sentence Rewriting · Practice (`Sentence Structure`) | Sentence Rewriting · Model Answers (`Syntax Breakdown`) |
|---|---|
| ![Worksheet](assets/previews/06-worksheet.jpg) | ![Model answers](assets/previews/07-model-answers.jpg) |

| End-of-Pack Vocabulary Bank (`Writing + Paper 4 Speaking`) |
|---|
| ![Vocabulary bank](assets/previews/08-vocab-bank.jpg) |

## What it produces

Page order is fixed and keeps the same template throughout. The right-hand pink header is unified as **`Points to note`** across every page, while left-hand headers carry the page role plus the HKDSE rubric tag (`content · organisation` or `language`):

1. **Page 01 — QUESTION page** (if the original writing question is supplied): English question + Chinese translation.
2. **For each paragraph, in essay order:**
   - **Replacement-word notes (`Sample Essay` / `Sample Essay continued`)** — original paragraph on the left (replaceable phrases highlighted, superscript numbers), Chinese translation below, `Points to note` in the right column. Overflow notes continue on three-column `.ov3` pages reading **top-to-bottom per column** (`.ov3-col`).
   - **Content & Organisation (`Structure Map` / `Structure Map continued` · `content · organisation`) — exactly 2 pages**:
     - Page 1: thesis/topic/pivot/restated-stance card, single-row structure-flow chips, a **Cohesion** line explaining how linkers glue sentences together, main-idea card + 4 branches with exam takeaways (omits `Paragraph N` prefix since each map directly follows its paragraph);
     - Page 2: role-specific comparison table (`Prompt Alignment` / `Contrast & Evidence` / `HK Reality vs. AI` / `Risks vs. Solutions` / `Echo & Elevation`), 10–12 cross-topic reusable **Key Expressions** grouped by rhetorical function, **Exam-Safe Writing Frames** (pre-audited for zero dangling participles / loose `that`-clauses), and a concise exam-pitfalls note.
   - **Sentence Rewriting (`Sentence Rewriting` / `Sentence Rewriting · Model Answers` · `language`) — 2 pages per sentence**:
     - Practice page: original sentence with highlights, same-size Chinese translation, `Rewrite 1` / `Rewrite 2` (**3 dotted lines each**) in the left column, replacement notes in the right column (`.ws-compact` when ≥ 6 items), plus a full-width **`Sentence Structure · 句法拆解`** card at the bottom (single-row skeleton chips + `Grammar Highlights` + `Rewrite Angles`);
     - Model answers page: **3 `.ma-card` rewrites**, each with a syntactic route badge (`路线 1/2/3`), pink-bullet rewrite, `句法骨架`, and `改写亮点`.
3. **End-of-pack Vocabulary Bank (`Vocabulary Bank` / `Vocabulary Bank continued` · `{Topic} · by content`) — 2–3 pages**:
   - Organized into 6 Content categories (`●` 100% full coverage of the essay's topic collocations + `✦` high-frequency same-topic expansions usable across related writing genres and HKDSE Paper 4 Speaking).
   - Overly formal written-only expressions carry a `偏书面` tag and a nested lilac micro-box (`↳ Speaking: ...`) with natural spoken equivalents; untagged expressions work naturally for both Writing and Speaking.
4. Page numbers are continuous circled numbers (`01`, `02`, …).

## Inputs

### 1. Your essay

Plain text, PDF, or a clean black-on-white image. The essay is the **source of truth**:

- paragraph breaks and title are supplied by you;
- wording, punctuation, dashes and quotation marks are preserved;
- sentences are split and numbered automatically;
- the essay's voice is profiled first (formality, abstraction, hedging, sentence length) and replacements/rewrites must still sound like the same writer.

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

## Quality gates — how replacements and rewrites are checked

The skill does **not** generate the final two or three replacements in one shot. It over-generates candidates and filters them, because LLM synonym generation is unreliable: in the ProLex benchmark, only **39%** of GPT-4's candidate substitutes were accepted by expert annotators (51% rejected, 10% uncertain). ProLex judges meaning preservation, common collocations, grammatical correctness and proficiency level. The HKEAA DSE Writing Level 5 descriptors add the DSE requirement: vocabulary must be **wide and appropriate**, and register/tone/style must fit the text type.

Sources: [ProLex benchmark](https://arxiv.org/abs/2401.11356) · [HKEAA Writing Level Descriptors](https://www.hkeaa.edu.hk/DocLibrary/HKDSE/Subject_Information/eng_lang/LevelDescriptors-ENG-Writing.pdf). The gate also borrows practical checks from the [avoid-ai-writing](https://github.com/practicalswan/agent-skills/blob/main/avoid-ai-writing/SKILL.md) and [humanize-writing](https://github.com/XGENT-ai/skills/blob/main/skills/humanize-writing/SKILL.md) skills.

**How it works:**

1. Generate 4–6 replacement candidates per item.
2. Pass each candidate through **Gate R**: meaning, form/frame, collocation, register/DSE tone, level/utility, drop-in/read-aloud, set quality.
3. Keep only 2–3 that pass every gate; if fewer pass, generate more. Never pad with a bad synonym.
4. Generate 4–5 rewrite candidates per sentence.
5. Pass each through **Gate W**: fidelity, target use, grammar/idiom, register, rhetorical job, genuine rewriting, no inflation, Chinese check.
6. Keep exactly 3 that pass.
7. Run an independent reviewer pass using [`references/reviewer-prompt.md`](references/reviewer-prompt.md).
8. Run `python scripts/qa_lint.py notes.html --spelling us` (or `--spelling uk`) before rendering to enforce **100% US or UK spelling consistency**, block informal/slang expressions and grammar traps, strip any AI/editing meta-comments from student-facing pages, and verify continuous page numbers.

The central test is the **drop-in test**: put the candidate into the complete original sentence and read it aloud. If you need to add/remove words, change the preposition/pattern, or change the part of speech, it is not a replacement — it gets rejected. This is how **form** and **reuse** are protected: alternatives share the target's grammatical frame instead of being loose synonyms.

Full rules, tables and worked examples: [`references/quality-gates.md`](references/quality-gates.md).

### Structured self-interrogation

The skill also runs a fixed self-questioning protocol, not a vague "is this good?" loop. It follows a Chain-of-Verification pattern: draft → plan verification questions → answer them independently → revise. For every replacement it asks V1–V8 (meaning, form, collocation, register, usability, full-sentence drop-in, falsification, set quality); for every rewrite it asks W1–W8 (fidelity, target use, grammar, register, rhetorical job, genuine rewriting, length/no inflation, falsification). The primary test is: **does the candidate make the complete original sentence sound natural when only inflection changes?**

Research note: intrinsic self-correction without external feedback can be limited or even degrade performance, so the protocol pairs self-questioning with dictionaries/corpora and a separate reviewer pass. See [`references/self-interrogation.md`](references/self-interrogation.md).

### Using another LLM as independent reviewer

If your environment exposes other models (GPT, Gemini, Claude, etc.), they can serve as **blind second reviewers**, not final authorities. Use `references/reviewer-prompt.md` with a review packet; require gate-by-gate PASS/FAIL and a full-sentence drop-in test. A hard failure from any reviewer means reject/repair; if reviewers disagree, resolve with dictionary/corpus evidence (or a third reviewer). Never let a reviewer rewrite the whole essay or add new claims.

- In this DSH session, `list_subagent_models` currently shows only the DeepSeek provider. To call GPT/Gemini/Claude directly, those providers must be configured first.
- GitHub Copilot Chat (free plan model availability/quota may change) can be used manually as one reviewer by pasting a packet. It is not automatically an API for another agent unless exposed.
- Details and privacy/adjudication rules: [`references/multi-model-review.md`](references/multi-model-review.md).
- Portable packet: [`examples/review-packet-template.md`](examples/review-packet-template.md).

### Writing and grammar skills reviewed

A curated list of DSE-specific and general writing/grammar skills found on GitHub — with what was borrowed from each and what was deliberately not imported — is in [`references/related-skills.md`](references/related-skills.md).

## Using your own e-books / tutoring notes

Extra reference material can improve the notes — but as a **local, searchable reference library**, not as model fine-tuning. Store it privately (e.g. `reference_library/private/`, git-ignored; it is excluded from this repo), extract the text, chunk it by section and tag entries by source, level and sentence function. The skill then retrieves only the relevant excerpts when choosing alternatives or writing frames.

- Good additions: HKEAA sample scripts, DSE-level model essays/writing guides, learner dictionaries, collocation/corpus material, your own marked essays, and tutoring notes you can verify.
- Do not trust tutor notes automatically: Cross-check them through the same quality gates as generated candidates.
- Do not commit full copyrighted e-books or tutoring notes to this public repo. Keep originals local; only distilled rules and short permitted examples belong in the public skill.
- A C2 academic book may not match DSE register. The target is still "wide and appropriate".

Details and a recommended extraction/retrieval workflow: [`references/reference-library.md`](references/reference-library.md).

## Optional online verification

For an uncertain phrase or sentence, the skill can consult online resources as **evidence**, not as final judges:

- **Grammar:** LanguageTool (free API; `scripts/check_grammar.py`), Grammarly.
- **Collocation/context:** SKELL, COCA/English-Corpora, Ludwig, Reverso Context, SentenceStack.
- **Dictionary patterns:** Cambridge, Oxford Learner's, Longman LDOCE, OzDic.
- **Paraphrase candidates only:** QuillBot, DeepL Write — never final judges; they do not know the source meaning or DSE standards.
- **DSE register:** HKEAA sample papers and writing level descriptors.

Privacy: send only the short phrase/sentence being checked to third-party sites, never a whole student essay, and only if the user is comfortable. Details, links and verification steps: [`references/web-verification.md`](references/web-verification.md).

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
| Headings | Caveat `17pt`; unified pink right title **`Points to note`** on every page; left rubric `<small>` (`content · organisation` / `language · S{M}` / `{Topic} · by content`), hand-drawn rule below |
| Notes | circled number 5.2 mm · headword 9pt on pink highlight · alternatives 7.65pt · Chinese 6.8pt |
| Page number | 9 mm pink circle, bottom-right |
| Overflow notes | 3-column grid (`ov3` + `ov3-col`, reading top-to-bottom per column) |
| Dense sentence right column | `.ws-compact` mode when a sentence has ≥ 6 items (keeps bottom `.sstruct` card unclipped) |
| Sentence syntax & model cards | `.sstruct` (single-row skeleton chips + Grammar Highlights + Rewrite Angles) & `.ma-card` (route badge + skeleton + takeaway) |
| Vocabulary Bank | 6 Content categories (`.vb-cat`), `●` essay core + `✦` expansions, `.w-only` (`偏书面`) + `.spk-box` (`↳ Speaking:`) |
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
│       ├── GreatVibes-Regular.ttf
│       └── OFL-*.txt
├── references/
│   ├── design-system.md
│   ├── input-format.md
│   ├── page-structure.md
│   ├── quality-gates.md
│   ├── self-interrogation.md
│   ├── reviewer-prompt.md
│   ├── multi-model-review.md
│   ├── reference-library.md
│   ├── web-verification.md
│   └── related-skills.md
├── scripts/
│   ├── make_watermark.py
│   ├── render_pdf.py
│   ├── check_grammar.py
│   └── qa_lint.py
└── examples/
    ├── sample-input.md
    ├── reference-manifest-template.md
    └── review-packet-template.md
```

## Install / use

1. Put this folder in your agent's skills directory (or load `SKILL.md` as the skill instruction).
2. Requirements: Python 3.10+, Pillow (for watermark generation), and Chrome / Edge / Chromium for HTML→PDF rendering.
3. Give the agent:
   - your essay text/PDF/image;
   - your replacement list grouped by paragraph;
   - optionally the question and/or your own content analysis.
4. The agent asks for the watermark name (or none), builds the HTML, runs `scripts/qa_lint.py`, renders the PDF with `scripts/render_pdf.py` (with visual QA inspection), and returns the final PDF + editable HTML source.

Example prompt:

```text
帮我整理这份范文的笔记，像之前 AI in Education 那样。
水印用 ManYan Zhang。
[范文]
[每段替换词清单]
```

## License

MIT for the scripts and template. Bundled fonts (Caveat, LXGW WenKai Light, Great Vibes) are distributed under the SIL Open Font License; the licence texts are included in `assets/fonts/OFL-*.txt`.
