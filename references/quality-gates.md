# Replacement & Rewrite Quality Gates

## Why this file exists

LLMs can produce a plausible synonym and still be wrong for the slot. In the **ProLex** lexical-substitution benchmark, only **39%** of GPT-4's candidate substitutes were accepted by expert annotators (51% were rejected, 10% uncertain). ProLex judges acceptability by:

- **semantic meaning preservation**;
- **common English collocations** (with reference to COCA);
- **lexical diversity**;
- **grammar correctness**;
- **CEFR level** (equal or higher proficiency than the target).

Source: [ProLex: A Benchmark for Language Proficiency-oriented Lexical Substitution](https://arxiv.org/abs/2401.11356).

The DSE Writing Level 5 descriptors also say:

- "Vocabulary is wide and appropriate, with some use of more ambitious and sophisticated language."
- "Register, tone and style are appropriate to the text type."
- "Meaning is conveyed through accurate and appropriate punctuation and grammar."

Source: [HKEAA — Level Descriptors, English Language, Writing](https://www.hkeaa.edu.hk/DocLibrary/HKDSE/Subject_Information/eng_lang/LevelDescriptors-ENG-Writing.pdf).

So the goal is not "a more difficult word". The goal is **an appropriate, grammatical, idiomatic substitute that a strong DSE student could actually use.**

I also checked existing writing-quality skills such as [avoid-ai-writing](https://github.com/practicalswan/agent-skills/blob/main/avoid-ai-writing/SKILL.md) and [humanize-writing](https://github.com/XGENT-ai/skills/blob/main/skills/humanize-writing/SKILL.md). Their most useful principles are:

- "The fix isn't a synonym" — often the sentence needs restructuring, not word swapping;
- preserve meaning, register, and the author's existing level;
- do not force variation for its own sake;
- read the whole sentence aloud;
- compare the finished rewrite with the source for fidelity.

## Core method: generate candidates, then filter

Do **not** generate "the final two or three" in one shot. Do this instead:

1. **Overgenerate** 4–6 candidates per target phrase.
2. **Filter** every candidate through Gate R (replacements).
3. Keep only candidates that pass **all** gates. If fewer than 2 pass, generate more candidates. Never pad the list with a failing synonym.
4. For each sentence, **overgenerate** 4–5 rewrites.
5. Filter through Gate W. Keep only 3 that pass **all** gates. If fewer than 3 pass, generate more.
6. Run the **independent reviewer pass** (see `reviewer-prompt.md`).

This mirrors the "generate candidates, then judge" approach used by ProLex / Swords; the point is that the generator's first idea is not evidence of quality.

Before accepting a candidate, run the structured verification questions in `self-interrogation.md` (V1–V8 for replacements, W1–W8 for rewrites) and record the answers/evidence internally. "Asking yourself again" only works when each round asks a different concrete question and consults the full sentence/dictionary/corpus; repeating "is this good?" with no new evidence is not verification.

---

## Gate R — replacement words / collocations

For every candidate substitute, write out the **full original sentence** with the candidate inserted. Mark PASS/FAIL.

| Gate | Question | Reject when |
|---|---|---|
| **R1 · Meaning** | Does the candidate preserve the meaning, intensity, polarity and hedging of the original phrase **in this sentence**? Does the Chinese gloss still match? | It changes how strong/extreme the claim is; adds a claim; drops a claim; or changes a positive/negative stance. |
| **R2 · Form / frame lock** | Does it have the same grammatical category and syntactic frame as the highlighted phrase? | It changes part of speech, transitivity, required preposition, complement, determiners, plural/singular form, or needs extra words to become grammatical. |
| **R3 · Collocation** | Is the exact combination (verb + object, verb + preposition, adjective + noun, adverb + adjective) a normal English collocation? | It is "semantically thinkable" but not how a native/academic writer would actually say it. Check a dictionary or corpus (e.g. COCA/BNC/Cambridge Collocations/Oxford Collocations) when unsure. |
| **R4 · Register / DSE tone** | Is it appropriate for a formal-neutral HKDSE argumentative essay **and consistent with this writer's own register**? | It is slang, archaic, over-literary, legalistic, promotional, or an AI-cliché that does not fit the user's voice. |
| **R5 · Level & utility** | Is it at least as precise/advanced as the original (ProLex principle) without becoming obscure? Is the pattern reusable? | It is an obscure C2 word that only works here; or a one-off context-specific phrase students cannot reuse. |
| **R6 · Drop-in / read-aloud** | Does the full sentence sound natural when the candidate replaces the highlighted phrase, with only normal inflection? | It sounds like a thesaurus exercise; a reader would pause; or you had to add/remove/change other words. |
| **R7 · Set quality** | Are the final 2–3 candidates genuinely usable and not near-duplicates? | Two candidates are the same word family with no useful difference; or one is only there to make the number 3. |

### Form-lock details (R2)

Check the form the user asked for in their list. If the list says `原 …, 转原形`, the headword is base form, but the highlighted phrase in the essay uses the original surface form. The alternative should match the **headword's form convention** and still be inflectable into the sentence.

- Verb: preserve transitivity and complement. `discuss` (transitive) cannot be swapped with `discuss about`.
- Verb + preposition: preserve the preposition. `depend on` cannot become `depend of`.
- Noun: preserve countability/number/determiner. `a ubiquitous presence` cannot become `omnipresent` without changing the noun phrase.
- Adjective/adverb: preserve gradability, position and whether a degree word is allowed.
- Full frame: do not mix active/passive forms. If the headword is `circumscribe by`, the alternative must not silently become `be bound by` unless the headword itself includes `be`.
- Do not drop words such as "highly", "immediately", "simultaneously" if they are inside the highlighted span.

### Gate R examples

| Target in sentence | Candidate | Verdict | Reason |
|---|---|---|---|
| `pored over an overwhelming array of reference guides` | `leaf through mountains of reference guides` | **Reject** | Meaning shift: *pore over* = careful, effortful reading; *leaf through* = casual browsing. |
| `pored over an overwhelming array of reference guides` | `buried themselves in piles of reference guides` | **Accept** (if conjugated to `buried`) | Same effortful-reading sense; common collocation; same verb-phrase frame. |
| `a ubiquitous presence` | `omnipresent` | **Reject** | Form mismatch: the slot needs a noun phrase (`has become a ...`), not an adjective. |
| `a ubiquitous presence` | `an ever-present reality` | **Accept** | Same noun-phrase form; same "everywhere/always there" sense; common collocation. |
| `circumscribed by stringent regulatory frameworks` | `be bound by strict regulatory frameworks` | **Reject** (for a headword stored as `circumscribe by`) | Form/frame mismatch: active base vs passive `be`. Either store the headword as `be circumscribed by` or use `be` consistently. |
| `foster cognitive atrophy and facilitate blatant plagiarism` | `dull thinking and normalise blatant plagiarism` | **Reject** | "normalise" changes the claim from *enable/encourage* to *make socially accepted*; intensity and meaning shift. |

### Candidate quality note

If the target itself is simple and the user's essay is plain, a slightly more sophisticated but **natural** option is fine. Do not jump from B1 to an obscure C2 word just to sound impressive. HKEAA's Level 5 explicitly requires "appropriate" as well as "wide and sophisticated".

---

## Gate W — model sentence rewrites

For each sentence, every rewrite must be a **complete, grammatical sentence** that could stand alone in a DSE essay.

| Gate | Question | Reject when |
|---|---|---|
| **W1 · Fidelity** | Are the claim, stance, examples, cause/effect, degree of certainty, hedging, tense, person and number preserved? | It adds/removes a reason, example or claim; strengthens/weakens the stance; changes "may/can/should" modality; or adds a new consequence. |
| **W2 · Target use** | Does it use the relevant target replacement(s) from that sentence's notes naturally (not force every item into one sentence)? | The target word sounds bolted on, or the rewrite avoids the target entirely when the exercise is about that sentence. |
| **W3 · Grammar / idiom** | Is it fully grammatical and idiomatic? | Agreement, articles, preposition, complement, punctuation, comma splice, dangling modifier, sentence fragment, parallel structure error. |
| **W4 · Register / DSE tone** | Would it fit the same formal-neutral argumentative paragraph **and still sound like the same writer**? | Slang, archaic/literary wording, overblown journalistic tone, forced "AI" wording, or a register shift. |
| **W5 · Rhetorical job** | Does it still do the same job (topic sentence, explanation, evidence, concession, rebuttal, conclusion)? | The rewrite turns an evidence sentence into an opinion, a concession into a rebuttal, etc. |
| **W6 · Genuine rewriting** | Does it change structure/ emphasis/ information order in a natural way (not merely swapping synonyms)? Are the 3 answers genuinely different? | All 3 are the same skeleton with a synonym changed; or the same opener repeated three times. |
| **W7 · No inflation / padding** | Is it approximately the same length? Does every added word carry the same content? | It adds vague evaluation ("revolutionizing education", "a game-changer"), or cuts an important qualifier. |
| **W8 · Chinese / translation check** | Does the Chinese translation still match the rewrite? | The Chinese version says something different from the rewrite. |

### Rewrite examples

Source sentence: "AI can pinpoint the exact cognitive bottleneck in the student's thought process."

| Rewrite | Verdict | Reason |
|---|---|---|
| "AI can pinpoint the exact cognitive bottleneck in the student's thought process, thereby revolutionizing education." | **Reject** | W1/W7: new claim and evaluation not in the source. |
| "AI can pinpoint the exact cognitive bottleneck in a student's thought process at a granular level." | **Reject** | W7: "at a granular level" is an added claim; "granular" also shifts register. |
| "AI can locate precisely where a student's thinking breaks down." | **Accept** | Same claim; natural academic register; different structure. |
| "The precise point at which a student's reasoning fails can be identified by AI." | **Accept** | Same meaning; passive/nominal structure; natural. |
| "By locating exactly where a student's thinking breaks down, AI can provide more targeted help." | **Reject** (unless the source already says this) | W1: adds "provide more targeted help", a new consequence. |

### Three-answer diversity

Generate more than 3 candidates and keep 3 that pass. The final three should preferably use **different syntactic routes**, for example:

1. keep the original lexical frame but tighten it;
2. front a phrase or subordinate clause;
3. change voice / use a nominal or participial structure;
4. use a cleft or preparatory subject.

Only use a route if it is natural in that sentence. Do not force inversion, passives or participle clauses where they sound contrived.

---

## Independent reviewer pass (mandatory)

Generate first, then **separately** audit. The reviewer must not care whether the generator is attached to its candidates.

- Use `references/reviewer-prompt.md` as the reviewer instruction.
- If your environment supports sub-agents, give the reviewer this file and the draft items/answers. A fresh reviewer is better than self-review because the generator tends to defend its own output.
- The reviewer accepts/rejects and points to specific fixes. The generator may revise and resubmit **once**; after that, if a candidate still fails, replace it.
- If fewer than 2 replacements pass for one item, regenerate candidates.
- If fewer than 3 rewrites pass for one sentence, regenerate rewrites.
- Keep a short internal QA log (counts accepted/rejected/regenerated). Do **not** print it in the student-facing PDF unless the user asks; the PDF must stay clean.

## Final fidelity check

Before rendering:

- [ ] Every replacement item has 2–3 candidates, all passing Gate R. (If the user supplied candidates, still audit them.)
- [ ] Each candidate has been swapped into the full original sentence and read aloud.
- [ ] All target items 01…N are present, in order, once.
- [ ] Every sentence has 3 model answers, all passing Gate W.
- [ ] Each sentence's three answers are structurally distinct.
- [ ] Chinese glosses/translations match the final English.
- [ ] No new reasons, facts, examples, evaluations or claims appear in any rewrite.
- [ ] Register stays formal-neutral and appropriate for HKDSE argumentative writing.
- [ ] Nothing is cut off, no extra notes/answers missing.
