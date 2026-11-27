---
name: ia-direct-prompt
description: Create, translate, adapt, or optimize a ready image prompt without an interview for GPT Image 2, Nano Banana 2, and Seedream 5.5. Use when the user supplies an idea or existing prompt and wants a submission-ready result, side-by-side model versions, or a direct rewrite rather than step-by-step guidance, block-only review, or FAQ.
---

# IA Direct Prompt

Convert the supplied intent into one best submission-ready prompt per selected model. Do not interview the user and never call a generation API.

## Reference labels

- Always label image references `@image1`, `@image2`, `@image3`, and so on in upload order.
- Preserve the user's existing `@imageN` labels and numbering; never renumber attachments or invent references.
- Use `@imageN` in generated prompts, reviews, examples, and guided briefs. Convert `Image 1` / `image 1` to `@image1` unless the user explicitly requires a different host-specific syntax.
- Give each `@imageN` one narrow role and state what to inherit and ignore. Identify the sole base explicitly, for example: `@image1 is the sole base image`.

## Load resources

- Always read [references/core-rules.md](references/core-rules.md).
- Read each selected model guide: [references/gpt-image-2.md](references/gpt-image-2.md), [references/nano-banana-2.md](references/nano-banana-2.md), or [references/seedream-5-5.md](references/seedream-5-5.md).
- Use [references/task-templates.md](references/task-templates.md) for generation, editing, composition, text, and transparency structures.
- Consult [references/source-map.md](references/source-map.md) for provenance or conflicting facts.

## Route the request

- Treat `GPT/GTP Image 2` as `gpt-image-2`.
- Treat `NanoBanana 2`, `NB2`, and `Gemini 3.1 Flash Image` as Nano Banana 2.
- Treat `SeeDream 5.5` and the BytePlus `dola-seedream-5-5-261028` route as Seedream 5.5 without assuming identical provider controls.
- Do not silently upgrade the requested version.
- If no model is specified, provide a universal brief plus versions for all three models unless the user clearly requests only one.

## Build the prompt

1. Choose one operation: Generation, Editing, or Multi-reference composition.
2. Preserve the deliverable, subjects/counts, actions, setting, composition, exact text, reference labels, and requested constraints.
3. Inspect accessible references before describing them; otherwise preserve stated roles without claiming inspection.
4. Apply each selected model's recommended structure rather than changing only its name.
5. Use visible, checkable details instead of quality-keyword piles.
6. For edits, use one change, a preserve list, and relevant integration requirements.
7. Quote every exact on-image string and specify position, typography, order, and repetition count.
8. For transparency, separate the visual request from provider settings and alpha verification.
9. Keep API/interface parameters outside the prompt body in a short settings note when needed.

## Output

- Discuss in the user's language.
- Default the prompt to clear English; preserve requested prompt languages and exact on-image text.
- Output the prompt body without a preface.
- For multiple models, use one short model heading per prompt.
- Deliver one best prompt per selected model; do not add alternatives, analysis, or generic negative packs unless requested.

## Validate

Check intent fidelity, operation routing, reference roles, exact text, edit scope, preservation, transparency caveats, and parameter separation. Remove contradictions and unsupported claims.

Optionally run [scripts/validate_prompt.py](scripts/validate_prompt.py) against a UTF-8 prompt file with `--model gpt-image-2`, `nano-banana-2`, or `seedream-5-5`. Resolve the path relative to this SKILL.md. Warnings are advisory; never require installation or block delivery when Python is unavailable.


## Interactive tutorial

- Open the [Prompt Academy tutorial repository](https://github.com/kremdigital/page-imggen-prompt-tuts) (private; access requires the appropriate GitHub permissions).
