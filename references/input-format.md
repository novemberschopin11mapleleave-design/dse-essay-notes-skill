# Input formats

## 1. Essay

Accepted:

1. **Plain text** (best) — paragraphs and title already separated, one blank line between paragraphs.
2. **PDF** — text extraction; keep paragraph breaks.
3. **Image** — clean black-on-white text; OCR. Do not use highlighter-marked screenshots as the source of wording.

The essay is the source of truth. Do not alter the user's wording, stance, examples, title or paragraph order. Split each paragraph into sentences for the worksheet stage and keep a count.

## 2. Replacement list

Grouped by paragraph. One group per line. Line numbers are optional but helpful.

```text
Paragraph 3
1. Furthermore
2. on a broader societal scale
3. serves as powerful catalyst (原 serves as)
4. educational equity
...
```

### Clean list

```text
Paragraph 1
1. In conclusion
2. I firmly believe that
...
```

### Messy list (accepted)

Voice input may garble the line. Treat the line as a pointer; look for the nearest sensible phrase in the same paragraph, in sequence.

```text
Paragraph 2
1. tobe in with            → To begin with
2. show on an individual level → on an individual level
...
```

### Parenthetical instructions

| Mark | Meaning |
|---|---|
| `原 ...，转原形` | Use the base form as the note headword; highlight the original form in the essay. |
| `原 are expected to` / `原 hoarded by` | Base-form headword, surface form highlighted. |
| `保留`, `不替换`, `Hong Kong 不替换` | Do not replace that word. Keep it in the text. |
| `拆` or two obvious groups on one line | Split into two numbered items and say so in the reply. |
| `语音单列这一组` | Keep this repeated occurrence as its own item (e.g. `celebrity tutors` twice). |
| `A …… B` | Frame pattern: highlight the full frame; inner phrases can be separate superscript items. |

### Repeated headwords

Two occurrences of the same phrase can be two different items (e.g. `celebrity tutors` #18 and #42). Each occurrence gets its own number.

## 3. Optional inputs

- **Question page**: original question English + Chinese, or the first page of the original PDF. If provided, it becomes page 01. If not, the notes begin at page 01 with the first paragraph and no question page is invented.
- **Chinese translations**: if supplied, use them; otherwise translate naturally.
- **Content & Organisation analysis**: if supplied, use it verbatim as the basis for the two pages; otherwise generate it.

## Matching rules

1. Restrict the search to the paragraph the user named.
2. Exact match → case/punctuation-insensitive → inflected/base-form match → fuzzy match.
3. Use line order + context to choose between candidates.
4. Every line must map to exactly one span in the essay.
5. Record the mapping (item number → sentence → surface span) for QA; report only genuinely uncertain lines in the final reply.
