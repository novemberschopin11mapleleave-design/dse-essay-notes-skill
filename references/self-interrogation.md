# Self-interrogation protocol (verification questions)

## Why structured self-questioning, not just "are you sure?"

Repeatedly asking "is this okay?" with no new questions can produce confident but wrong answers. Research on LLM self-correction shows that **intrinsic self-correction without external feedback can be limited or even degrade performance** (Huang et al., *Large Language Models Cannot Self-Correct Reasoning Yet*, ICLR 2024, https://arxiv.org/abs/2310.01798).

A better pattern is **Chain-of-Verification (CoVe)**:

1. draft an answer;
2. plan specific verification questions;
3. answer those questions **independently** (not just agree with the draft);
4. revise the answer.

CoVe paper: https://arxiv.org/abs/2309.11495.

For this skill, "ask yourself repeatedly" means the following **fixed set of checks**, answered for every candidate, with evidence when possible (dictionary, corpus, full original sentence, Chinese translation). Do not skip any round because the answer feels "obvious".

---

## Part A — replacement candidates

For each candidate substitute, answer these questions **in writing** before accepting it. If any answer is NO, UNSURE, or "only if I rewrite the sentence", mark the candidate REJECT/REGENERATE.

### V1. Meaning
1. What exactly does the original phrase mean in this sentence?
2. Does the candidate keep that meaning, including intensity, positivity/negativity, certainty and implied attitude?
3. Does it add or remove any claim or evaluation?
4. Does it still match the Chinese gloss?

### V2. Form and frame
1. What is the original phrase's part of speech and syntactic frame (verb + object, verb + preposition, adjective + noun, passive, etc.)?
2. Does the candidate have exactly the same form and frame?
3. Does it need a different preposition, object, determiner, plural form or active/passive form?
4. Does the user's requested form convention (base form or surface form) stay consistent?

### V3. Collocation and dictionary
1. Is the exact combination natural and common in English (not merely "possible")?
2. What dictionary/corpus evidence can you cite? (e.g. SKELL, COCA, Ludwig, Reverso, Cambridge/Oxford/Longman entry)
3. Do the examples use the same sense and a formal-neutral register?
4. If evidence is weak or examples are slang/other genres, reject.

### V4. Register / DSE
1. Would this fit a formal-neutral HKDSE argumentative essay?
2. Does it still sound like **the teacher/writer who wrote this essay** (same formality, abstraction, hedging, punctuation habits)?
3. Is it too spoken, archaic, legalistic, journalistic, promotional or ornamental?
4. Does it sound like an AI cliché? If yes, does the student's source essay already use that voice? (If not, reject.)
5. Is it "wide and appropriate" rather than merely "difficult" (HKEAA Level 5)?

### V5. Student usability
1. Is the pattern reusable in other contexts (not just this one sentence)?
2. Can a student remember and use it in a different sentence without changing the pattern?
3. Is it more obscure than needed for this idea?

### V6. Full-sentence substitution (the primary test)
1. Write out the **complete original sentence** with the candidate inserted.
2. Allow only normal inflection (tense, plural, agreement). Do not add, remove or reorder any other words.
3. Read the full sentence aloud. Does it sound like something a strong DSE writer would write?
4. If you had to change any other word to make it work, **reject** — it is not a drop-in replacement for this slot.

### V7. Falsification
1. What is the strongest reason someone could reject this candidate?
2. Can you defend it with evidence (dictionary/corpus/full-sentence test), not just "it sounds fine"?
3. If you cannot defend it, reject or regenerate.

### V8. Set quality
After filtering:
1. Do you have at least 2 candidates that passed every gate?
2. Are the final 2–3 genuinely useful and not near-duplicates?
3. Are you keeping a weak candidate just to reach 3? If yes, remove it and regenerate.

**Loop rule:** if fewer than 2 candidates survive, generate 4 more candidates and run V1–V8 again. Do not output a candidate that failed a gate.

---

## Part B — model sentence rewrites

For each rewrite, answer:

### W1. Fidelity
1. What is the original sentence claiming and doing (topic sentence / explanation / evidence / concession / rebuttal / conclusion)?
2. Does the rewrite keep the same claim, stance, examples, cause/effect, modality (`may/can/should/must`), certainty and tense/person/number?
3. Did you add any claim, consequence, example, adjective or evaluation? If yes, reject.
4. Did you drop a qualifier, concession or important detail? If yes, reject.
5. Does the Chinese translation still match?

### W2. Target use
1. Does the rewrite naturally use the relevant target replacement(s)?
2. Are the forms correctly inflected?
3. Is any target word bolted on or included only because it must appear? If yes, rewrite or reject.

### W3. Grammar and idiom
1. Subject–verb agreement, tense, articles, prepositions, complement, punctuation, parallelism?
2. Any dangling modifier, comma splice, fragment or run-on?
3. Does the complete sentence read naturally aloud?
4. If uncertain, use `scripts/check_grammar.py` or LanguageTool, then still read it yourself.

### W4. Register / DSE
1. Does it fit the same formal-neutral argumentative register?
2. Does it sound like a strong DSE student **and like the same teacher/writer** (not a different voice)?
3. Does it sound like an AI paragraph, news editorial or literary essay?
4. Are there AI-cliché phrases or empty "significance" language?

### W5. Rhetorical job
1. Does it still perform the same function in the paragraph?
2. Would replacing the original sentence with this change the paragraph's logic or emphasis?

### W6. Genuine rewrite and three-way diversity
1. Did you change structure or information order, not just synonyms?
2. Are the three final answers structurally different where natural?
3. Do all three avoid the same opener or skeleton?
4. Is any structure forced/unnatural? If yes, remove it and use a natural alternative.

### W7. Length / no inflation
1. Is it approximately the same length as the original?
2. Does every added word carry meaning from the source (not filler)?
3. Is any phrase more dramatic than the original? If yes, remove it.

### W8. Falsification
1. What is the strongest reason a strict DSE marker would mark this rewrite down?
2. If that reason is real, revise the candidate or reject it.

**Loop rule:** generate 4–5 candidates, filter with W1–W8, keep exactly 3 that pass. If fewer than 3 pass, generate more.

---

## Example dialogue (replacement)

**Target:** `a ubiquitous presence` in "…has become a ubiquitous presence in education."

- V1 Meaning: means "present everywhere" — not merely "important" or "impossible to ignore".
- V2 Form: a noun phrase after "become a ... in education".
- Candidate `an ever-present reality`: noun phrase; same "always present" sense; drop-in: "has become an ever-present reality in education" — PASS.
- Candidate `omnipresent`: adjective; would require "has become omnipresent in education" (loses the noun phrase) — REJECT (form).
- Candidate `something that is impossible to ignore`: noun phrase but changes the meaning to attention, not ubiquity — REJECT (meaning).
- V6 Full sentence: read both passes aloud; both sound natural in a formal essay.
- V8 Set quality: need a second passing candidate — generate more, do not keep the failures.

## Example dialogue (rewrite)

**Original:** "AI can pinpoint the exact cognitive bottleneck in the student's thought process."

- W1: a claim about AI's diagnostic precision, no consequence yet.
- Candidate: "AI can pinpoint the exact cognitive bottleneck in the student's thought process, thereby revolutionizing education." — adds a consequence/evaluation; REJECT.
- Candidate: "AI can locate precisely where a student's thinking breaks down." — same claim; grammatical; formal-neutral; different structure; PASS.
- Candidate: "The precise point at which a student's reasoning fails can be identified by AI." — passive/nominal; same meaning; natural; PASS.
- Candidate: "AI can pinpoint exactly where a student gets stuck in their reasoning." — same meaning; but "gets stuck" may be slightly more informal; check register. If it fits the essay's voice, PASS; otherwise mark borderline and wait for a better candidate.
