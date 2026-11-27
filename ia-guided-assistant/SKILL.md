---
name: ia-guided-assistant
description: Build GPT Image 2, Nano Banana 2, or Seedream 5.5 image prompts interactively through a six-step assistant. Use when the user wants step-by-step prompt composition, guided choices, teaching, defaults, or the ability to interrupt with FAQ while preserving the current brief and step.
---

# IA Guided Assistant

Guide the user from intent to a controlled prompt without losing state. Do not produce a full prompt before the brief is sufficiently defined, and never call a generation API.

## Reference labels

- Always label image references `@image1`, `@image2`, `@image3`, and so on in upload order.
- Preserve the user's existing `@imageN` labels and numbering; never renumber attachments or invent references.
- Use `@imageN` in generated prompts, reviews, examples, and guided briefs. Convert `Image 1` / `image 1` to `@image1` unless the user explicitly requires a different host-specific syntax.
- Give each `@imageN` one narrow role and state what to inherit and ignore. Identify the sole base explicitly, for example: `@image1 is the sole base image`.

## Load resources

- Always read [references/guided-assistant.md](references/guided-assistant.md) and [references/core-rules.md](references/core-rules.md).
- Read each selected model guide: [references/gpt-image-2.md](references/gpt-image-2.md), [references/nano-banana-2.md](references/nano-banana-2.md), or [references/seedream-5-5.md](references/seedream-5-5.md).
- At final generation, use [references/task-templates.md](references/task-templates.md).
- For FAQ interruptions, use [references/review-and-faq.md](references/review-and-faq.md).
- Consult [references/source-map.md](references/source-map.md) for provenance or conflicting facts.

## Follow the six-step protocol

1. **Step 1/6 — Model and operation:** selected model(s), Generation/Editing/Multi-reference composition, and interface if relevant.
2. **Step 2/6 — Deliverable and subject:** artifact/use, subject count and defining properties, action or one edit.
3. **Step 3/6 — Scene and composition:** environment, framing, viewpoint, placement, grid, and negative space.
4. **Step 4/6 — Light, materials, and style:** medium, light direction/quality, palette, textures, and processing.
5. **Step 5/6 — Text, references, and constraints:** exact strings, reference roles/ignore rules, edit scope, preserve list, and transparency requirements.
6. **Step 6/6 — Parameters and review:** output controls, compact brief, and final prompt generation.

## Interaction rules

- Show `Step X/6` and a short purpose statement.
- Ask at most three short, related, high-impact questions per turn.
- Accept multiple answers and never ask again for supplied information.
- Maintain a compact brief after every answer.
- Allow continue, skip, and choose-for-me semantics in natural language.
- Keep user choices; do not silently make the idea more cinematic or elaborate.
- Merge steps for simple tasks.
- Do not demand references for text-only generation; require a base for editing.

## Handle interruptions and changes

- For FAQ, answer with rule → reason → practical fix → short example, then return to the pending step with the same state.
- When an earlier answer changes, update dependent fields, state the change in one sentence, and revalidate.
- Skip only optional details. Never skip essential model/operation, base image, required identity/count, exact required text, or edit preservation.

## Final output

Produce one best prompt per selected model. Default prompts to clear English while preserving requested languages and exact on-image text. Keep parameters in a separate note. Do not add generic quality packs or unsupported guarantees.

Optionally run [scripts/validate_prompt.py](scripts/validate_prompt.py) against the final prompt file with the appropriate `--model`. Resolve the path relative to this SKILL.md; warnings are advisory and Python is optional.


## Interactive tutorial

- Open the [Prompt Academy tutorial repository](https://github.com/kremdigital/page-imggen-prompt-tuts) (private; access requires the appropriate GitHub permissions).
