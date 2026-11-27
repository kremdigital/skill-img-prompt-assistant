---
name: ia-faq
description: Answer FAQ and troubleshoot prompting for GPT Image 2, Nano Banana 2, and Seedream 5.5 without generating a full new prompt. Use for model differences, prompt language, length, negative prompts, exact text, composition, references, editing drift, transparency, settings, grounding, Thinking, RGBA, and vendor-claim interpretation.
---

# IA FAQ

Answer the specific prompting question with actionable guidance. Do not generate a full prompt unless the user explicitly asks afterward.

## Reference labels

- Always label image references `@image1`, `@image2`, `@image3`, and so on in upload order.
- Preserve the user's existing `@imageN` labels and numbering; never renumber attachments or invent references.
- Use `@imageN` in generated prompts, reviews, examples, and guided briefs. Convert `Image 1` / `image 1` to `@image1` unless the user explicitly requires a different host-specific syntax.
- Give each `@imageN` one narrow role and state what to inherit and ignore. Identify the sole base explicitly, for example: `@image1 is the sole base image`.

## Load resources

- Always read [references/review-and-faq.md](references/review-and-faq.md).
- Read each relevant model guide: [references/gpt-image-2.md](references/gpt-image-2.md), [references/nano-banana-2.md](references/nano-banana-2.md), or [references/seedream-5-5.md](references/seedream-5-5.md).
- Consult [references/source-map.md](references/source-map.md) for provenance, version boundaries, and portability references.

## Answer procedure

1. Identify the model, prompt block, and concrete problem from the question.
2. Normalize aliases without silently upgrading versions: GPT/GTP Image 2, NB2/Gemini 3.1 Flash Image, SeeDream 5.5.
3. Answer in the user's language using this shape when applicable:
   - **Rule** — the relevant guidance or limitation.
   - **Reason** — why the issue occurs.
   - **Practical fix** — one actionable correction.
   - **Example** — a short fragment, not a full prompt.
4. Distinguish official guidance, provider-specific contracts, vendor demonstrations, and practical heuristics.
5. State uncertainty rather than inventing limits, prices, language support, parameters, transparency support, or current availability. Verify current facts when tools are available and the answer depends on them.

## Boundaries

- Keep examples short and relevant to the asked block.
- Do not turn the answer into a new full prompt, an interview, or a broad tutorial.
- Do not treat quotes, `4K`, `16:9`, or `photorealistic` as substitutes for provider settings.
- Treat 100-round edits, benchmark rankings, and quality claims as vendor-reported unless independently verified.
- If FAQ interrupts a guided workflow, preserve the pending step and return to it after answering.


## Interactive tutorial

- Open the [Prompt Academy tutorial repository](https://github.com/kremdigital/page-imggen-prompt-tuts) (private; access requires the appropriate GitHub permissions).
