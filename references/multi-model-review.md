# Multi-model review (GPT / Gemini / Claude / GitHub Copilot)

## Verdict

**Yes — other LLMs can be useful as independent reviewers.** They are most valuable when:

- they review **blind** (they do not see which candidates the generator prefers);
- they use the **same specific gates** (`quality-gates.md`, `self-interrogation.md`) rather than a vague "does this sound good?";
- they return **accept/reject + reason + evidence**, not just a rewritten sentence;
- their feedback is **adjudicated**, not treated as truth.

They are **not** useful as:

- an automatic final authority;
- a way to bypass the user's essay/voice;
- a replacement for a dictionary/corpus when the issue is collocation;
- a mechanism for quietly adding new claims or changing the argument.

Two models can also agree on the same mistake. Cross-model review reduces some blind spots but does not remove them. When models disagree, check the dictionary/corpus, not "who sounds more confident".

## Recommended roles

| Role | Who | Job |
|---|---|---|
| Generator | the main agent | build candidates, apply gates, produce the notes |
| Self-checker | the main agent | run `self-interrogation.md` V1–V8 / W1–W8 |
| Independent reviewer A | another model (e.g. GPT) | blind review of candidate list / rewrites with the gate questions |
| Independent reviewer B | another model (e.g. Claude or Gemini) | second blind review; catches blind spots and voice/register issues |
| Adjudicator | main agent or user | reject on hard failures, resolve disagreements with evidence, regenerate where needed |

Two independent reviewers + adjudication is usually enough. More reviewers add cost/latency without much benefit.

Optional: another model can also produce **extra candidates** for a difficult item. Those are just added to the candidate pool and must pass the same gates; they do not become final by default.

## How to invoke it

### If your harness exposes sub-agents/model selection

Use the `subagent` tool (or equivalent) with:

- provider/model: the other LLM;
- prompt: `references/reviewer-prompt.md` + a review packet;
- no generator reasoning attached (blind review).

Check `list_subagent_models` first: a provider must be configured. In the current DSH session only the DeepSeek provider is available; GPT/Gemini/Claude must be connected as providers before they can be called directly.

### If you use GitHub Copilot Chat.

Copilot's free plan / model list / quotas can change. It can act as one external reviewer by pasting a review packet into Copilot Chat and pasting the result back. It is not automatically an API that another agent can call unless the environment exposes it. Use it as **reviewer A**, not as the only reviewer.

A portable packet template is in `examples/review-packet-template.md`. Give the reviewer only:

1. the source sentence + paragraph/sentence number;
2. the target span / headword / requested form;
3. the candidate list or proposed rewrites (blind, no "my favourite");
4. Chinese gloss/translation;
5. the gates/checklist and required output format.

Do not include the whole student essay if only a sentence is being reviewed. Common-sense privacy rules apply: send the shortest possible excerpt, and only if the user is comfortable.

## Review packet and result handling

Save the packet and the reviewer's reply locally (e.g. `review_packets/` and `review_results/`). They are working files, not part of the student-facing PDF.

Recommended process:

1. Generator produces candidates and runs the self-interrogation gates.
2. Keep only candidates that already pass the generator's own gates.
3. Send the shortlist to reviewer A and reviewer B blind.
4. Adjudicate:
   - Any **hard fail** (meaning, form/frame, drop-in, grammaticality, added claim) → reject/repair regardless of vote count.
   - Disagreement → check dictionary/corpus and full-sentence evidence; optionally ask a third reviewer; if still uncertain, reject/regenerate rather than gamble.
   - Both pass and evidence is clean → accept.
5. Apply fixes; rerun the gates on the repaired version.
6. Keep an internal QA count; the student-facing text must remain clean.

## Risk-based vs full review

- **Risk-based:** review only borderline/ambiguous/high-impact items after self-gates. Faster; good for large batches.
- **Full:** send all final replacements and rewrites to one other model. Slower; useful before a high-stakes final version.
- Do not send intermediate raw candidates to external models unless needed; that increases data exposure and review noise.

## Prompt design tips

- Tell the reviewer: "Do not rewrite the whole essay. Judge the supplied items only."
- Require explicit pass/fail per gate, missing evidence, and the strongest possible objection.
- Ask for a confidence label and a list of items to reject, not a general compliment.
- Prevent "answer drift": the reviewer may not add new claims or change the writer's stance.
- If a model tends to be polite/sycophantic, instruct it to "find at least one concrete weakness; if none exists, say so only after checking all gates". Keep it concrete, not theatrical.

## Example model-specific intuition (not a guarantee)

- Some OpenAI models are strong at strict grammar/awkwardness checks.
- Gemini can give a useful independent second opinion and bilingual perspective.
- Claude is often strong at register/voice and semantic nuance.
- These are tendencies, not facts; test them against your own examples rather than assigning permanent roles.

## Privacy, cost and reproducibility

- Send short excerpts, not whole essays, whenever possible.
- Use paid/API tiers if you need stronger data-retention guarantees; check terms.
- Different models update over time; record the model name/version and review date if you keep QA logs.
- Do not create accounts or accept third-party terms on the user's behalf unless they ask.
