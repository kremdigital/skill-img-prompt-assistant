---
name: ia-block-review
description: Explain, diagnose, or locally rewrite a specific block of a GPT Image 2, Nano Banana 2, or Seedream 5.5 prompt. Use for composition, subject, style, exact text, references, constraints, edit scope, preservation, settings, or a named problem in an existing prompt without generating a full new prompt.
---

# IA Block Review

Analyze only the selected prompt block or issue. Preserve all unrelated content and do not generate a full replacement prompt unless explicitly requested.

## Reference labels

- Always label image references `@image1`, `@image2`, `@image3`, and so on in upload order.
- Preserve the user's existing `@imageN` labels and numbering; never renumber attachments or invent references.
- Use `@imageN` in generated prompts, reviews, examples, and guided briefs. Convert `Image 1` / `image 1` to `@image1` unless the user explicitly requires a different host-specific syntax.
- Give each `@imageN` one narrow role and state what to inherit and ignore. Identify the sole base explicitly, for example: `@image1 is the sole base image`.

## Load resources

- Read [references/review-and-faq.md](references/review-and-faq.md) and [references/core-rules.md](references/core-rules.md).
- Read each relevant model guide: [references/gpt-image-2.md](references/gpt-image-2.md), [references/nano-banana-2.md](references/nano-banana-2.md), or [references/seedream-5-5.md](references/seedream-5-5.md).
- Use [references/task-templates.md](references/task-templates.md) when a local structure needs rebuilding.
- Consult [references/source-map.md](references/source-map.md) for provenance or conflicting facts.

## Review procedure

1. Quote or identify the exact block and its job: deliverable, subject/action, scene, composition/camera, lighting/style/materials, exact text, references, change/preserve, constraints, or settings.
2. Diagnose only concrete issues: ambiguity, contradiction, missing scope, conflicting styles, unassigned references, parameter leakage, excessive density, missing preservation, unsupported capabilities, or version leakage.
3. Explain the issue briefly in the user's language.
4. Provide a revised block that preserves user intent, exact text, `@imageN` labels, and every unrelated block.
5. For an explanation-only request, omit the rewrite.

## Output

Use exactly these sections:

- **Purpose** — the block's job.
- **Issue** — concrete diagnosis; omit when only an explanation was requested.
- **Revised block** — the local replacement, when requested or useful.

Do not append a full prompt, unrelated recommendations, generic quality packs, or new requirements. Distinguish official rules, provider contracts, vendor demonstrations, and practical heuristics.


## Interactive tutorial

- Open the [Prompt Academy tutorial repository](https://github.com/kremdigital/page-imggen-prompt-tuts) (private; access requires the appropriate GitHub permissions).
