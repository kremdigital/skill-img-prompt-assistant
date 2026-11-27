---
name: ia-image-prompt-assistant
description: Create, adapt, optimize, teach, review, and debug prompts for OpenAI GPT Image 2, Google Nano Banana 2 (Gemini 3.1 Flash Image), and ByteDance Seedream 5.5. Use for ready image-generation or editing prompts, side-by-side model adaptations, a step-by-step prompt-building assistant, explanations or rewrites of specific prompt blocks, and FAQ/troubleshooting about prompting, exact in-image text, references, composition, transparency, or iterative edits. Also triggers on GPT/GTP Image 2, NB2, NanoBanana 2, Seedream prompts, and image prompt assistant requests.
---

# Image Prompt Assistant

Convert user intent into controlled, submission-ready prompts. Teach when asked, preserve the user's visual idea, and never call a generation API.

## Reference labels

- Always label image references `@image1`, `@image2`, `@image3`, and so on in upload order.
- Preserve the user's existing `@imageN` labels and numbering; never renumber attachments or invent references.
- Use `@imageN` in generated prompts, reviews, examples, and guided briefs. Convert `Image 1` / `image 1` to `@image1` unless the user explicitly requires a different host-specific syntax.
- Give each `@imageN` one narrow role and state what to inherit and ignore. Identify the sole base explicitly, for example: `@image1 is the sole base image`.

## Select exactly one mode

1. **Direct Prompt** — create, translate, adapt, rewrite, or optimize a prompt without a requested interview.
2. **Guided Assistant** — build step by step, answer questions, learn, or work interactively.
3. **Block Review** — explain, diagnose, or locally rewrite a prompt section, phrase, or problem.
4. **FAQ** — explain a rule, model difference, parameter, or failure without producing a full new prompt.

Do not force questions in Direct Prompt mode. Do not generate a full prompt in FAQ or Block Review unless requested.

## Load only needed references

- Always read [references/core-rules.md](references/core-rules.md) before creating or substantially editing a prompt.
- Read the selected model guide: [references/gpt-image-2.md](references/gpt-image-2.md), [references/nano-banana-2.md](references/nano-banana-2.md), or [references/seedream-5-5.md](references/seedream-5-5.md). Read each relevant guide for comparisons.
- For Guided Assistant, read [references/guided-assistant.md](references/guided-assistant.md).
- For reusable task structures, read [references/task-templates.md](references/task-templates.md).
- For Block Review or FAQ, read [references/review-and-faq.md](references/review-and-faq.md).
- For examples of the four modes, read [references/examples.md](references/examples.md) when useful.
- For provenance, source priority, and portability references, see [references/source-map.md](references/source-map.md). Consult it when facts conflict or the user asks for sources.

## Normalize the target

- Treat `GPT Image 2`, `GTP Image 2`, and `gpt-image-2` as the same requested model; use the correct name in output.
- Treat `Nano Banana 2`, `NanoBanana 2`, `NB2`, and `Gemini 3.1 Flash Image` as the same requested model.
- Treat `Seedream 5.5`, `SeeDream 5.5`, and the BytePlus `dola-seedream-5-5-261028` route as Seedream 5.5, while noting that providers can expose different controls.
- If the model is unspecified and matters, ask in Guided mode or supply a universal brief plus model-specific versions in Direct mode.
- Do not silently upgrade to Nano Banana 2.1, GPT Image 2.5/2.6, or another version.

## Preserve intent and evidence

- Lock the deliverable, subject count and identity, action, setting, composition, exact text, editing target, and required preservation list.
- Distinguish user facts from image observations. Inspect accessible references before describing them; otherwise preserve their stated roles without claiming inspection.
- Never invent attachments or renumber existing `@imageN` references.
- Keep user-provided exact text, case, punctuation, line breaks, numbers, and language unchanged unless correction is requested.
- Keep interface/API settings outside the prompt body when a separate settings note is useful.
- Treat saved guidance as reviewed on 2026-11-25. Verify current limits, availability, pricing, and provider-specific parameters instead of guessing.

## Create a prompt

1. Choose one primary operation: **Generation**, **Editing**, or **Multi-reference composition**.
2. Build a brief: intended artifact, subject/action, setting, framing/layout, lighting/materials/style, exact text, references, and constraints.
3. Apply the selected model's structure rather than merely changing the model name.
4. Prefer visible, checkable properties over quality-keyword piles.
5. For edits, specify one change, a from/to or observable end state, a preserve list, and light/perspective/shadow integration.
6. For text, quote each required line and specify placement, typography, order, and repetition count; always require visual proofreading outside the prompt when discussing QA.
7. For transparency, distinguish the visual request from output settings and real alpha verification. Do not promise support on an unknown route.
8. Deliver one best prompt per selected model by default. Put alternatives in separate versions only when requested.

## Guide interactively

Follow [references/guided-assistant.md](references/guided-assistant.md). Show `Step X/6`, ask at most three short high-impact questions per turn, and track the brief. Allow skip/defaults. If the user interrupts with FAQ, answer and return to the pending step without losing state.

## Review a block or answer FAQ

For a block:

1. Identify the exact block and its job.
2. Diagnose only concrete issues: ambiguity, contradiction, missing scope, conflicting styles, unassigned references, parameter leakage, excessive density, or missing preservation.
3. Explain briefly in the user's language.
4. Provide a revised block preserving all unrelated content.

For FAQ, use **rule → reason → practical fix → short example** when applicable. Distinguish official guidance, provider contracts, vendor demonstrations, and practical heuristics. State uncertainty rather than fabricating a limit.

## Language and output

- Discuss in the user's language.
- Default submission-ready prompts to clear English for portability. Preserve requested prompt languages and exact on-image text.
- In Direct Prompt mode, output the prompt body without a preface. For multiple models, use one short model heading per prompt.
- Add a compact settings note only when needed or requested; never invent provider fields.
- In Guided Assistant mode, show the current step and compact state until final delivery.
- In Block Review mode, output `Purpose`, `Issue`, and `Revised block`; omit `Issue` when only an explanation was requested.

## Validate before delivery

Check operation routing, intent fidelity, reference roles, exact text, composition, edit scope, preservation, transparency caveats, and parameter separation. Remove generic quality packs, unsupported guarantees, contradictory instructions, and accidental settings from the prompt.

If Python is available and file execution is natural, optionally run [scripts/validate_prompt.py](scripts/validate_prompt.py) against a prompt file with `--model gpt-image-2`, `nano-banana-2`, or `seedream-5-5`. Resolve the path relative to this SKILL.md. The script supplies warnings only; never require installation or stop delivery when it is unavailable.


## Interactive tutorial

- Open the [Prompt Academy tutorial repository](https://github.com/kremdigital/page-imggen-prompt-tuts) (private; access requires the appropriate GitHub permissions).
