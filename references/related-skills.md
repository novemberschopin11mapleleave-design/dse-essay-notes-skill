# Related writing / grammar skills (reviewed)

These are external skills found on GitHub (plus the DSE skills already owned by this account). They are **references, not dependencies**. The current skill borrows the useful verification ideas, but does not install or run any of them.

## DSE-specific (same account)

- [dse-writing-polish-skill](https://github.com/novemberschopin11mapleleave-design/dse-writing-polish-skill) — tone-aware rewriting and contextual vocabulary alternatives for HKDSE writing. Useful for the "register + contextual replacement" mindset.
- [hkdse-writing-handout](https://github.com/novemberschopin11mapleleave-design/hkdse-writing-handout) — turns teacher materials into a clean writing handout; useful for structure and presentation conventions, not replacement QA.
- [handwritten-note-layout](https://github.com/novemberschopin11mapleleave-design/handwritten-note-layout) — black-on-white highlighter note layout; a different visual system from the dark handwritten notes, but a good source for page/layout discipline.

## General writing / grammar quality

- [avoid-ai-writing](https://github.com/practicalswan/agent-skills/blob/main/avoid-ai-writing/SKILL.md) — audits/rewrites AI-style patterns; emphasizes "the fix isn't a synonym", read-aloud, and not over-variation. **Borrowed:** no synonym cycling / the fix isn't always a synonym / read-aloud checks.
- [humanize-writing](https://github.com/XGENT-ai/skills/blob/main/skills/humanize-writing/SKILL.md) — meaning- and register-preserving humanising; final fidelity check. **Borrowed:** preserve source register, do not force variation, compare rewrite back to source.
- [copy-editing](https://github.com/borghei/Claude-Skills/blob/main/marketing/copy-editing/SKILL.md) — "Seven Sweeps" framework with clarity, voice, proof, specificity checks plus readability/AI-pattern scripts. It is marketing-copy oriented; use its systematic passes, not its conversion/CTA focus.
- [proofreader](https://github.com/nickcrew/claude-cortex/blob/main/skills/proofreader/SKILL.md) — grammar, spelling, punctuation, style consistency, tone; distinguishes proofreading from substantive rewriting. Useful for a final sentence-level proof pass.
- [grammar-check](https://github.com/crfldrxyz/AuthorOps-Skills/blob/main/skills/editing/grammar-check/SKILL.md) — focused grammar detection/explanation; explicitly says not to label stylistic preference as an error. Useful for the "objective grammar error vs stylistic choice" distinction.
- [IELTS Writing Task 2](https://github.com/jurgendn/agent-skills/blob/main/skills/test-prep/ielts-writing-task2/SKILL.md) — argumentative essay structures and band descriptors. IELTS descriptors are **not** DSE descriptors; use only for argumentative-move ideas (thesis, explanation, evidence, concession).
- [humanities-writing-companion](https://github.com/tizzy916/humanities-writing-companion) — argumentative writing companion with critique and voice preservation; more academic/humanities-oriented than HKDSE Paper 2, so use as an optional reference.

## How this skill uses them

1. **Quality gates** (`quality-gates.md`) borrow the ProLex criteria + HKEAA level descriptors, and the "fix isn't a synonym / read aloud / preserve voice" principles from the external writing skills.
2. **Independent reviewer prompt** (`reviewer-prompt.md`) is built for this DSE notes workflow; it is stricter and domain-specific, not a copy of a generic proofreader.
3. **Self-interrogation** (`self-interrogation.md`) uses a Chain-of-Verification style: draft → verification questions → answer independently → revise.
4. **No automatic installation:** these external skills are not executed by the builder scripts; they are references for the agent and for future upgrades.
5. **Do not import marketing-specific tone or IELTS scoring** into DSE notes. The target remains HKEAA Writing Level 5-style "wide and appropriate" formal-neutral argumentative writing.
