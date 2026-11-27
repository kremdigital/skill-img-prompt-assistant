# Task templates and model adaptation

## Contents

1. Universal task structures
2. Same-brief model adaptation
3. Special tasks
4. Revision prompts

## 1. Universal task structures

### Generation

```text
[Deliverable and intended use].
[Subject with defining properties] [action/state] in [setting].
[Framing, viewpoint, placement, grid, negative space].
[Lighting, materials, palette, medium, finish].
[Exact quoted text with placement and typography, if needed].
[Essential constraints].
```

### Editing

```text
Use [base label] as the sole base image.
[Other reference roles, if any].
Change only [one from/to edit].
Preserve [identity, geometry, pose, labels, crop, lighting, background, earlier edits].
Match [perspective, scale, occlusion, contact shadows, ambient color].
No additional edits or [specific exclusions].
```

### Multi-reference composition

```text
@image1 supplies [base subject/scene only].
@image2 supplies [object/style/clothing only]; ignore [unwanted content].
Place/apply [source element] into [destination and spatial relation].
Create [new scenario].
Preserve [base invariants] and match [light, perspective, scale, shadows].
```

### Exact-text layout

```text
Create [artifact] for [audience/use].
Layout: [grid, modules, hierarchy, arrows].
Exact text:
— “[line 1]”, [role, position, relative size, type style], exactly once.
— “[line 2]”, [role, position, relative size, type style], exactly once.
Keep [labels associated with modules]. No other words.
```

## 2. Same-brief model adaptation

Preserve the brief verbatim in meaning; change presentation only.

### GPT Image 2

Use labeled sections when helpful:

`Intended use → Scene → Subject → Details → Composition → Lighting/style → Exact text → Constraints`

For edits, make `Change only` and `Preserve` explicit. Use `photorealistic` when that mode is required.

### Nano Banana 2

Start with a strong verb and use coherent narrative sentences:

`Create → Subject + Action + Context → Composition → Style`

Use positive framing where practical. For references, emphasize the relationship and new scenario. For current real-world visuals with search enabled, add source/search + analysis + visual translation.

### Seedream 5.5

Open with the deliverable and give each decision a separate clause. For repeated edits, make the latest accepted output the sole base and repeat one change plus keep-list. For RGBA, explicitly request transparent surroundings and PNG alpha in both prompt and supported settings.

## 3. Special tasks

### Photorealistic portrait

Include medium, candid/posed intent, body framing, gaze, hand interaction, light direction, skin/fabric texture, natural imperfections, and retouching limit.

### Product hero

Include intended channel, product geometry/parts/materials, label integrity, surface, background, contact shadow, camera height, hero angle, and empty copy space.

### Infographic or diagram

Include audience, communication goal, exact module count, all labels/data, associations, arrow directions, reading order, icon consistency, and no extra text. Verify factual relationships separately from appearance.

### UI mockup

Describe a real shipped product: platform, user, core task, actual controls/content, hierarchy, spacing, states, and design system. Avoid generic concept-art language.

### Transparent sticker or cutout

Describe one complete isolated silhouette, padding, border, and material transparency. Exclude scenery, checkerboard, and unwanted shadows. Add route-specific export instructions and alpha verification outside the prompt.

### Style transfer

State which style properties to inherit (palette, brushwork, line weight, texture, grain), which content to replace or preserve, and which background/framing constraints prevent drift.

## 4. Revision prompts

### Text-only correction

```text
Edit the previous accepted image. Replace only [target text] with the exact text “[approved text]”.
Preserve [all other text, lettering style, layout, imagery, crop, palette, lighting].
Change nothing else.
```

### Composition correction

```text
Edit the previous accepted image. Move only [subject] to [position], preserving its geometry, scale relationship, label, light direction, background, and all text.
Keep [negative-space region] empty. Change nothing else.
```

### Drift recovery

Return to the last accepted file, not the drifted output. Reapply only the intended next edit with a shorter preserve list containing the properties that actually drifted.
