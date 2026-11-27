# GPT Image 2 prompting guide

## Contents

1. Model-specific direction
2. Generation and editing patterns
3. Text, references, and realism
4. Parameters and version caveats
5. Compact templates

## 1. Model-specific direction

Use the historical OpenAI Cookbook guidance captured for `gpt-image-2` on 2026-04-23, together with current OpenAI prompting principles when they do not change the requested version's contract.

For complex prompts, use a maintainable labeled order:

`Intended use → Scene → Subject → Key details → Composition/camera → Lighting/style → Exact text → Constraints`

Short prompts, paragraphs, JSON-like structures, instructions, and tags can all work. Do not claim that JSON or XML has special model power; choose the format easiest to inspect and update.

Name the intended artifact early: advertisement, UI mockup, infographic, educational diagram, product photo. This sets the expected design register.

## 2. Generation and editing patterns

### Generation

- Describe visible materials, shapes, textures, medium, framing, and placement.
- For people, specify body boundaries, relative scale, gaze, pose, and object interaction.
- For diagrams and slides, write an artifact specification: audience, lesson/communication goal, modules, labels, real data, arrows, hierarchy, and readability constraints.
- For comics, give each panel one concrete visual beat.

### Editing

Use:

`Edit the supplied base image → Change only X → Preserve list → Integration → Exclusions`

Repeat critical preservation details on subsequent edits. For multi-region or many independent changes, prefer separate rounds.

For multi-image composition, identify each input by number and narrow purpose. State what moves where, and preserve scene, identity, product geometry, labels, lighting, perspective, scale, and shadows as relevant.

For sketch-to-image, preserve exact layout, proportions, and perspective; add plausible materials and lighting without new objects or text.

## 3. Text, references, and realism

### Exact text

- Quote the literal copy and optionally label it `EXACT, verbatim, no extra characters`.
- Specify typography, position, relative size, and exact repetition count.
- Ask for no extra text, unrelated logos, or watermarks when required.
- For unusual brand spellings, letter-by-letter spelling can help.
- Use medium/high quality for dense or small text when available, then proofread.

### Natural photorealism

Explicitly write `photorealistic`, `real photograph`, or a similar clear medium cue. Add available light, real skin/fabric texture, wear, pores, wrinkles, and imperfections. Avoid conflicting demands for candid realism and heavy studio glamorization.

Treat detailed camera settings as look-and-feel cues, not exact optical simulation.

### Reference roles

Examples:

- `@image1 supplies only the person and base pose.`
- `@image2 supplies only the jacket; ignore its person and background.`
- `Use the palette, brushwork, line weight, texture, and film grain of the style reference, but generate the new subject described below.`

## 4. Parameters and version caveats

Historical `gpt-image-2` examples use quality levels `low`, `medium`, and `high` conceptually as draft/balanced/detail choices; actual accepted values belong in API settings, not prompt prose. Common example sizes include `1024x1024`, `1536x1024`, and `1024x1536`; verify current custom-size rules.

The historical Cookbook shows high-fidelity image inputs and iterative edits. Do not copy an `input_fidelity` field from GPT Image 1/1.5 into a new request without checking the current GPT Image 2 API contract.

Transparency support for `gpt-image-2` changed over time and can differ by route. Never promise `background="transparent"` without current verification. If support is unknown, provide an isolated-subject prompt and a downstream cutout fallback.

Current OpenAI documentation may describe 2.5 or 2.6 features such as complexity, SVG, GIF, or markup. Do not assign those features to GPT Image 2.

## 5. Compact templates

### Generation

```text
Intended use: [artifact and audience/use].
Scene: [environment].
Subject: [count, appearance, action, pose].
Details: [materials, textures, palette].
Composition: [framing, viewpoint, placement, negative space].
Lighting: [source, direction, quality].
Style: [medium and processing].
Exact text (verbatim, each line once): [quoted lines, position, typography].
Constraints: [essential exclusions and invariants].
```

### Edit

```text
Edit @image1 as the sole base image.
Reference roles: [@image2 role and ignored content].
Change only: [one from/to edit].
Preserve: [identity, geometry, pose, crop, lighting, labels, background].
Integration: [perspective, scale, occlusion, contact shadows, ambient color].
Constraints: do not change anything else; [specific exclusions].
```

### Transparent asset with support check

```text
Create one isolated [asset] with a complete silhouette and even padding.
Output: fully transparent surroundings and clean alpha edges.
No backdrop, checkerboard, floor, cast shadow, text, or extra objects.
```

Add a separate note: select transparent + PNG/WebP only if the current route supports it; otherwise use a cutout step and verify the file.
