# Seedream 5.5 prompting guide

## Contents

1. Core direction
2. Editing and references
3. RGBA, realism, and text
4. Parameters and version caveats
5. Compact templates

## 1. Core direction

Write a production brief. Open with the deliverable, then give each visual decision its own clause:

`Deliverable → Subject → Setting → Lighting → Camera/framing → Materials/style → Exact text → Constraints`

A short prompt delegates decisions to the model. A layered prompt takes control of setting, light, lens, and framing without requiring keyword stuffing.

For composition, explicitly reserve space: `open sky to the left`, `plain slate across the top third`, or `subject on the right third`.

Runware's provider guide relays ByteDance's recommendation to keep prompts under about 600 English words. Treat this as a concision ceiling, not a target length.

## 2. Editing and references

Official BytePlus guidance recommends:

- Use the preceding turn's output as the next input.
- State clearly what to change and what to preserve.
- For more consistent multi-turn editing, use an RGB input without alpha and set `background="opaque"` while editing.

Use one major change per round:

`Sole base → Reference roles → Change only X → Keep-list → Integration → Exclusions`

Repeat the accepted keep-list and earlier changes each round. Save every accepted version for rollback.

ByteDance's 100-round editing sequence is a vendor demonstration, not a guaranteed success rate for arbitrary assets. Check untouched regions, colors, small objects, faces, text, and edges after each round.

For multiple references, assign one narrow role per input: base person/product, clothing, texture, composition, or style. State what to ignore.

## 3. RGBA, realism, and text

### Native RGBA

Official ByteDance/BytePlus material documents full and partial transparency from text or references.

Use both:

1. Prompt language: `fully transparent RGBA background outside the complete subject`, plus any partial transparency required inside glass, smoke, bubbles, or fine materials.
2. Settings: `background="transparent"` and `output_format="png"` on the official ModelArk route.

Request no solid backdrop, checkerboard, floor, or unwanted cast shadow. Verify actual alpha and edges over light and dark backgrounds. Do not treat a white background as alpha.

### Realism

Name natural light, materials, skin texture, and imperfections. Connect light to texture: crisp shadows revealing plaster, fabric folds, rust, petals, glass, or wet surfaces. Limit excessive gloss, overexposure, and heavy retouching when relevant.

### Text

Quote every line and specify position, typography, color, reading order, and relative hierarchy. For dense text, supply the actual content rather than asking for plausible copy. ByteDance reports improvements in complex and densely arranged small text; these vendor metrics do not remove the need for visual proofreading.

## 4. Parameters and version caveats

Official ModelArk identifies the documented route as `dola-seedream-5-5-261028`; other providers use other IDs.

Runware's documented contract distinguishes:

- `resolution`: `1K`, `1.5K`, or `2K`, a pixel-budget tier; prompt wording guides the resulting shape.
- `width` + `height`: exact output dimensions for a fixed slot.
- Never send both sizing methods in that provider's request.
- Its documented explicit dimensions must remain within its pixel and aspect-ratio limits; verify current values rather than memorizing them for another provider.

Do not claim 4K output merely because another model offers it. Layer decomposition and OCR are separate capabilities/endpoints in some providers, not something to request implicitly in an ordinary text-to-image prompt.

## 5. Compact templates

### Generation

```text
A [artifact] for [use].
[Subject with concrete parts and materials], [action/state].
[Setting and background].
[Light source, direction, quality, resulting shadows/textures].
[Camera, framing, placement, negative space].
[Medium, palette, finish].
Text: [quoted lines with roles and placement].
[Essential exclusions].
```

### Multi-turn edit

```text
Use the latest accepted image as the sole base.
Change only [one from/to edit].
Keep [identity, geometry, earlier edits, layout, crop, light, background] unchanged.
Match [perspective, contact shadows, occlusion, ambient color].
No additional edits or new elements.
```

### RGBA asset

```text
A single [asset] with a complete silhouette and even padding.
[Material, style, exact text if any].
Fully transparent RGBA background outside the subject; [partial transparency inside the material if required].
No backdrop, checkerboard, floor, cast shadow, or extra objects.
Output PNG with an alpha channel.
```

Separate settings note: `background="transparent"`, `output_format="png"` where supported; inspect the downloaded alpha channel.
