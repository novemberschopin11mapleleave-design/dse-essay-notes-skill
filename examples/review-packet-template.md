# Review packet template

Use this when asking a second LLM (GPT / Gemini / Claude / Copilot Chat) to review replacements or rewrites. Paste only the relevant sections. Do **not** include the generator's reasoning or favourite candidate.

```text
You are reviewing a DSE English essay notes pack. Follow the attached quality gates.
Do not rewrite the whole essay. Do not add content. Judge only the items below.
Return a table with PASS/FAIL for every gate, the full sentence with the candidate inserted, and a final verdict (ACCEPT/REJECT + reason).

## Source sentence
Paragraph 2, Sentence 3:
"Original sentence here."

## Target item
- Item number: 07
- Headword (requested form): "grapple with formidable challenges" (原 grappling，转原形)
- Highlighted span in source: "grappling with formidable challenges"
- Chinese gloss: "努力应对严峻挑战"

## Candidates (blind)
| # | Candidate | Chinese gloss |
|---|---|---|
| A | ... | ... |
| B | ... | ... |
| C | ... | ... |

## Proposed model answers (if any)
| # | Sentence | Chinese translation |
|---|---|---|
| 1 | ... | ... |
| 2 | ... | ... |
| 3 | ... | ... |

## Required checks
- Replacement: meaning, form/frame, collocation, register/DSE, level/utility, full-sentence drop-in (only normal inflection), set quality.
- Rewrites: fidelity, target use, grammar/idiom, register, rhetorical job, genuine rewriting, no inflation, Chinese match.

Output format:
| Candidate / rewrite | Meaning | Form | Collocation | Register | Full-sentence | Verdict | Reason |
```

## What to send back to the main agent

Paste the reviewer's table as text. The main agent will adjudicate and reject any hard failure, even if the majority of reviewers say "accept".
