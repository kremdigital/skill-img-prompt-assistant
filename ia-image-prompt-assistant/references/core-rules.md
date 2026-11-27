# Core prompting rules

## Contents

1. Brief contract
2. Generation
3. References and editing
4. Text and transparency
5. Iteration and QA
6. Evidence boundaries

## 1. Brief contract

Capture only decisions that affect the result:

- **Deliverable and use:** photograph, ad, poster, UI, infographic, logo, sticker, diagram, product asset.
- **Subject and action:** count, identity, appearance, pose, gaze, object interaction, final state.
- **Scene:** environment, background, important objects, atmosphere.
- **Composition:** canvas intent, framing, viewpoint, placement, grid, arrows, negative space.
- **Look:** medium, light source/direction/quality, palette, materials, texture, processing.
- **Exact content:** every required word, number, label, line break, and language.
- **Inputs:** reference roles and which input is the sole base.
- **Constraints:** exclusions and invariants that matter, not a generic negative-keyword pack.

One prompt should have one primary operation. Split a generate-then-edit sequence into separate requests.

Prefer observable language:

- Weak: `stunning premium matte cinematic 8K masterpiece`.
- Strong: `matte ceramic surface, soft window light from the left, medium close-up, muted mineral colors, subtle film grain`.

## 2. Generation

Use this universal order unless a model guide recommends a more specific presentation:

1. Intended result.
2. Subject and action.
3. Setting.
4. Composition and camera.
5. Lighting, materials, and style.
6. Exact text.
7. Essential constraints.

A short prompt is acceptable when the user intentionally delegates choices. Do not fill every optional field merely to make the prompt longer.

Camera and lens language directs appearance; it does not guarantee physically exact simulation. For photorealism, name the medium and real textures rather than relying on `hyperrealistic` alone.

## 3. References and editing

### Required @imageN labels

Always use `@image1`, `@image2`, `@image3`, and so on in upload order. Preserve existing `@imageN` numbering, never invent attachments, and use these labels in every generated prompt or revised block unless the user explicitly requires another host-specific syntax.

For every reference, record:

`@imageN → narrow role → inherit → ignore`

For composition, also record:

`source element → destination → spatial relation → preserved base properties`

For a surgical edit, use:

1. Identify the sole base image.
2. `Change only X`.
3. State from/to or the observable result.
4. List identity, geometry, pose, framing, lighting, labels, background, or other invariants.
5. Request natural perspective, contact shadows, occlusion, scale, and ambient color only as relevant.
6. Change one major thing per round and feed the latest accepted output back as the next input.

A preservation instruction is guidance, not a mathematical pixel lock. Compare the result with the source after each round.

## 4. Text and transparency

For exact text:

- Put every required string in quotes.
- Preserve case, punctuation, accents, digits, and line order.
- Specify each string's role, position, relative size, style, color, and number of appearances.
- Supply data and copy; do not ask the model to invent factual labels when accuracy matters.
- Proofread the downloaded image at native size. Quotes never guarantee spelling.

For transparency:

- Request an isolated subject and transparent surroundings in words.
- Set the provider's transparent/background and format controls when supported.
- Use a format with alpha, normally PNG; a drawn checkerboard or white rectangle is not transparency.
- Inspect the actual alpha channel and composite over light and dark backgrounds.
- If the selected model/route has no transparent export, use a plain contrasting background plus a separate cutout step instead of claiming alpha.

## 5. Iteration and QA

1. Save prompt, model/version, provider, settings, references, and outputs.
2. Classify the weakest issue: task, subject, composition, light, style, text, identity, reference contamination, or edit drift.
3. Change one prompt block or one setting at a time.
4. Preserve successful wording rather than rewriting the entire prompt.
5. Check subject/count, composition, exact text, factual relationships, identities, untouched regions, dimensions, and alpha as relevant.
6. Compare models with the same brief, references, dimensions, and equivalent settings. Record route-specific differences instead of declaring an overall winner.

## 6. Evidence boundaries

Use this priority:

1. Current official model/API documentation.
2. Official release examples and vendor demonstrations, attributed as such.
3. Provider-specific guides, valid only for that provider's exposed contract.
4. Independent tutorials and tests, useful as heuristics rather than guarantees.

Do not invent negative-prompt fields, model limits, language support, prices, maximum references, output sizes, or transparency support. If current facts matter and verification tools are available, verify; otherwise mark the item as requiring a provider check.
