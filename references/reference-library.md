# Feeding a local reference library (e-books, tutor notes, exemplars)

## Will more material help?

**Yes, but not by "absorbing" it into model weights.** This skill does not fine-tune the model. A large pile of books becomes useful only if it is:

1. **stored locally**,
2. **searchable**,
3. **quality-filtered**, and
4. **retrieved in small, relevant excerpts** when a phrase or sentence is being built.

Used that way, high-quality references genuinely improve:

- natural DSE-level collocations (`raise a valid concern`, `be bound by strict rules`);
- register/argumentative moves (concession, rebuttal, evidence, conclusion);
- the range of acceptable alternatives for a target phrase;
- Chinese gloss accuracy.

Simply dumping 50 PDFs into the prompt will not help, and uncritically copying tutor notes can make the writing worse. Quality and verification still come first.

## What to provide (highest value first)

| Source | Why it helps | Caution |
|---|---|---|
| HKEAA DSE English Paper 2 sample scripts and question papers | Real DSE register and argumentative moves | Public exam scripts; use as calibration, not as templates to copy verbatim |
| DSE model essays and writing guides aimed at HKDSE | DSE-level sentence frames and vocabulary | Some are over-written; filter for "wide and appropriate", not just "advanced" |
| Learner dictionaries: Oxford, Cambridge, Longman, Collins | Definitions, collocation patterns, usage labels | No whole-essay guidance |
| Collocation/corpus material: COCA, BNC, SKELL, Oxford Collocations | Attested natural combinations | Corpus frequency is evidence, not an automatic quality score |
| Your own marked essays and corrections | Your actual recurring weaknesses | Use to personalise, not to lower standards |
| Tutoring-school notes/handouts | DSE-specific tips, vocabulary and frames | Must be verified; may contain errors, outdated style or over-memorised templates |

## How to hand it over

**Simplest option:** create a folder on your computer, e.g. `DSE_References/`, put the files inside, and give me the folder path (or upload a zip). I will extract the text and build the private index.

Suggested folder layout:

```text
DSE_References/
├── hkeaa/              # DSE sample papers, sample scripts, level descriptors
├── model-essays/       # DSE-level model essays / writing guides
├── grammar-books/      # grammar, usage, learner dictionaries
├── collocations/       # collocation books, vocabulary lists
├── tutor-notes/        # tutoring-school notes/handouts
├── marked-essays/      # your own marked essays / corrected versions
└── manifest.md         # optional: title, type, year, DSE-specific?, trust note
```

You do not need to fill a formal manifesto. A one-line note per source is enough:

```text
hkeaa/2026-sample-paper2.pdf — HKEAA Paper 2 sample paper, official, high trust
tutor-notes/xxx.pdf — tutoring-school writing notes, DSE-oriented, verify sample claims
grammar-books/xxx.pdf — advanced grammar reference, not DSE-specific
```

If you prefer, just say in chat what each file is and how much you trust it, and I will tag it. For PDFs, text-based PDFs are easier to extract than scans; scanned PDFs/images are still usable but OCR errors are possible. When the library is built, I will give you an `INDEX.md` listing every source and its tags. The originals and extracted text stay local/private; only distilled rules or short permitted examples go into the public repo.

## What to extract

For each source, extract **small usable units**, not whole chapters:

- phrase/chunk (English) + Chinese gloss;
- grammatical pattern (e.g. `verb + noun`, `verb + preposition`, `adjective + noun`);
- sentence function (`hook`, `topic sentence`, `explanation`, `evidence`, `concession`, `rebuttal`, `conclusion`);
- register/level label (`DSE formal-neutral`, `too literary`, `spoken`, etc.);
- one or two attested example sentences;
- source reference (book/notes title + page/section).

Then keep a **private** reference library and a **public** distilled layer:

```text
reference_library/private/       # git-ignored; full extracted text/chunks from your sources
references/dse-collocations.md   # synthesized, verified patterns and glosses (if you choose)
references/dse-sentence-frames.md
```

Do **not** commit full copyrighted e-books, tutoring notes or long copied extracts to the public GitHub repository. Keep originals local. Public files should contain synthesized rules and short exemplars, not the source text in bulk.

## Retrieval workflow before generating

1. Search the local library for the target phrase, its key verbs/nouns and its collocation patterns.
2. Search for possible alternatives in the same grammatical frame and sentence function.
3. Compare them with the learner dictionary and (if uncertain) an online corpus/collocation tool (see `web-verification.md`).
4. Pass every candidate through Gate R.
5. Prefer patterns that are **attested repeatedly** in DSE-level, formal-neutral material — not one-off phrases from an advanced book.
6. For model rewrites, search for examples of the same sentence function (e.g. concession → rebuttal) from DSE scripts, then generate fresh sentences. Never copy a candidate verbatim.

## What "digesting" looks like in practice

- The agent reads or extracts the text with a PDF/EPUB/DOCX/text extractor.
- Long documents are chunked by section, with metadata (source, genre, level, year).
- The agent searches for relevant chunks when needed (grep search, full-text search, or a local embedding/RAG index if available).
- The agent should quote/consult only the relevant excerpts and must not treat the book's advanced/academic style as the target register for DSE.
- Any recurring patterns that prove useful can be distilled into `references/` with citations. The model's underlying weights do not change.

## Important caveats

- **Higher reading level is not automatically better.** A C2 academic phrase from a degree-level book may be inappropriate in a DSE essay. The target is "wide and appropriate".
- **Do not let a tutor note override the user's essay.** The essay stays the source of truth; source material only offers options.
- **Cross-check tutor notes.** Handouts can contain typos, unnatural collocations or dated phrases. Run them through the same gates as generated candidates.
- **Students need reusable frames, not isolated words.** Extract patterns that can be reused in other sentences.
- **Copyright/privacy:** keep e-books/tutor materials in the local private library; do not publish them as part of the skill or upload whole student essays to third-party sites.

## If you want this set up

Bring the books/notes in PDF, EPUB, DOCX or text form and say which are private reference material. The skill can extract, chunk, tag and search them locally. Only synthesized rules/examples (with attribution and permissions) should go into the public repo.
