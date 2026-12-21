# Optional online verification toolkit

Use these resources **as evidence**, not as final judges. Different tools answer different questions:

| Question | Tool examples |
|---|---|
| Is this grammatical / spelled correctly? | LanguageTool, Grammarly, Hemingway Editor |
| Is this an attested collocation? What register do the examples have? | SKELL, COCA/English-Corpora, Ludwig, Reverso Context, SentenceStack |
| What is the dictionary meaning, pattern, countability, complement? | Cambridge Dictionary, Oxford Learner's, Longman LDOCE |
| Is there a common collocation pattern? | OzDic, Oxford Collocations, Cambridge/Oxford entries |
| What would a paraphrase engine produce? | QuillBot, DeepL Write |
| How frequent is it over time? | Google Books Ngram Viewer, COCA/BNC frequency |
| Spoken usage / pronunciation? | YouGlish (limited relevance for formal writing) |
| DSE register and rhetorical moves? | HKEAA sample papers and writing level descriptors; EDB materials |

## Links

- [LanguageTool](https://languagetool.org/) — grammar/spelling/style; free public API endpoint `https://api.languagetool.org/v2/check` (does **not** judge DSE register or collocation).
- [SKELL — Sketch Engine for Language Learning](https://www.sketchengine.eu/skell/) — free corpus examples and word sketches aimed at learners.
- [English-Corpora.org / COCA](https://www.english-corpora.org/coca/) — corpus evidence; free access may require registration.
- [Ludwig.guru](https://ludwig.guru/) — search real English sentences; use the examples' register as a clue.
- [Reverso Context](https://context.reverso.net/translation/) — bilingual examples; treat translations/examples as evidence, not authority.
- [OzDic](https://ozdic.com/) — English learner collocation dictionary.
- [Cambridge Dictionary](https://dictionary.cambridge.org/) · [Oxford Learner's Dictionaries](https://www.oxfordlearnersdictionaries.com/) · [Longman LDOCE](https://www.ldoceonline.com/) — definitions, patterns, usage labels.
- [Google Books Ngram Viewer](https://books.google.com/ngrams) — frequency trends; not a correctness test.
- [YouGlish](https://youglish.com/) — spoken examples; useful for pronunciation, weaker for formal written register.
- [QuillBot paraphraser](https://quillbot.com/) · [DeepL Write](https://www.deepl.com/write) — **candidate generators only**; they do not know the source meaning or DSE standards.
- [HKEAA DSE English Paper 2 sample paper](https://www.hkeaa.edu.hk/DocLibrary/HKDSE/subject_information/eng_lang/2026-Sample-ENG-Paper2-68VN.pdf) — question styles.
- [HKEAA Writing Level Descriptors](https://www.hkeaa.edu.hk/DocLibrary/HKDSE/Subject_Information/eng_lang/LevelDescriptors-ENG-Writing.pdf) — DSE standards for content, language/style and organisation.

## How to use them

### 1. Collocation check

For an uncertain combination, search the **exact phrase** in SKELL/COCA/Ludwig, or the key pair (e.g. `"pore over" "guides"`). Look at 3–5 authentic examples:

- Do they use the same sense?
- Are they the same register (formal argumentative vs casual/spoken)?
- Does the pattern recur, or is it a one-off?
- If examples are only conversational or from another genre, reject for a formal DSE comparison.

Prefer learner dictionaries and corpus examples over random search snippets.

### 2. Grammar check

Run generated sentences through LanguageTool/Grammarly for agreement, tense, punctuation and obvious complement errors. A grammar checker will miss errors of meaning, collocation and register; passing it does not prove naturalness.

### 3. Paraphrase check (candidate generation only)

Putting a sentence into QuillBot/DeepL Write can surface alternative ways of saying it. **Never copy the output directly.** These tools:

- do not know the original's full paragraph or the Chinese translation;
- tend to standardise or flatten style, and can introduce new claims;
- are not calibrated to HKDSE Paper 2.

Use their output only as candidate ideas, then pass through Gate W (`quality-gates.md`) and an independent reviewer.

### 4. DSE register calibration

Compare against HKEAA sample scripts and Level 5 descriptors. The target is "wide and appropriate" formal-neutral English, not the fanciest C2 vocabulary. Use the DSE questions and scripts for task type, register and argumentative moves.

### 5. Privacy and practical rules

- **Do not paste a whole student essay** into a third-party site. Send only the short phrase/sentence you need to check, and only if the user is comfortable with that.
- Prefer checking the **collocation or sentence fragment**, not full student work.
- Free tiers/terms change; check the current site and avoid creating accounts on the user's behalf unless asked.
- If uncertain, write the evidence in the QA log: source, date, example, verdict.
- Do not use AI-writing detectors as a quality gate for L2/DSE writing; they are unreliable for naturalness/register and are not part of this workflow.
