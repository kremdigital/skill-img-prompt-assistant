# Nano Banana 2 prompting guide

## Contents

1. Identity and core direction
2. Five official frameworks
3. Text, editing, and references
4. Parameters and version caveats
5. Compact templates

## 1. Identity and core direction

Nano Banana 2 is Google's **Gemini 3.1 Flash Image**. Do not confuse it with the original Nano Banana, Nano Banana Pro, Nano Banana 2 Lite, or Nano Banana 2.1.

Official Google Cloud guidance recommends:

- Start with a strong verb: `Create`, `Generate`, `Transform`, `Edit`.
- Be specific about subject, action, location, composition, lighting, and style.
- Describe a coherent scene narratively rather than listing keywords.
- Prefer positive framing: `empty street` rather than relying on `no cars`.
- Control the camera and iterate conversationally.

Default text-to-image formula:

`Subject + Action + Location/context + Composition + Style`

## 2. Five official frameworks

### 2.1 Text-to-image

Write a complete visual scene. Put the primary operation first, then subject/action/context, composition, and style.

### 2.2 Generation with references

Use:

`Reference images + Relationship instruction + New scenario`

Example: a napkin sketch supplies structure, a fabric sample supplies texture, and the new scenario is a sunlit minimalist living room. State what each input contributes and ignores.

### 2.3 Editing

Use conversational semantic masking: identify the region or object in words and state exactly what stays the same. For style transfer, distinguish preserved content from the new visual language.

For precision, a practical provider heuristic is:

`Lock → Change → Amount → Constraints`

Treat this as a reusable heuristic, not mandatory Google syntax.

### 2.4 Real-time information and image grounding

When the host enables Google Search, use:

`Source/search request + Analytical task + Visual translation`

Name a specific real location, species, object, weather condition, or current fact; explain how to interpret it; then specify the visual form. Google's developer tutorial says image grounding cannot search for people. Do not promise factual correctness without review.

### 2.5 Text, localization, and creative direction

- Quote exact strings and describe font style, placement, and color.
- Finalize wording first when possible, then request the image with that approved text.
- Localize text without changing layout unless reflow is needed; inspect the result.
- Direct light, lens/focus, color grade/film stock, and materiality with concrete terms.

## 3. Text, editing, and references

For text-heavy layouts, give the exact format and numbered structure: four cards, three rows, one caption per icon, arrows left to right. Keep copy associated with its module and verify case and punctuation.

For edits, name the base image and one change, then preserve identity, product, framing, palette, lighting, and earlier accepted edits. Feed the latest accepted image into the next round.

For multiple references, upload order must match the labels in the prompt. Google's official 2026 guide documents up to 14 reference object images for Nano Banana 2 in its documented API/Vertex context; check the actual host limit rather than applying it everywhere.

## 4. Parameters and version caveats

Official launch material documents:

- 512px for rapid drafts, alongside 1K, 2K, and 4K.
- Standard ratios plus 1:4, 4:1, 1:8, and 8:1 in the documented Nano Banana 2 context.
- Configurable thinking levels: start minimal for ordinary work; test high/dynamic for complex layouts, infographics, or grounding with spatial reasoning.
- Search grounding where supported.
- SynthID and C2PA content credentials in the official guide's documented context.

These are settings, not magic prompt words. Availability varies across Gemini app, AI Studio, Gemini API, Vertex AI, and third parties.

Do not claim native transparent output from the model name alone. If the host exposes no transparent export, use a plain contrasting background and a cutout step.

Do not silently replace Nano Banana 2 with 2.1. Newer-version results are not clean benchmarks for this version.

## 5. Compact templates

### Generation

```text
Create a [artifact] for [use].
[Subject] [action] in [location/context].
[Composition, viewpoint, placement, negative space].
[Lighting, materials, color grade, style].
[Exact quoted text and typography if needed].
[Positive essential constraints].
```

### Reference composition

```text
Using @image1 for [role] and @image2 only for [role], [relationship instruction].
Create [new scenario].
Preserve [base invariants] and match [light, perspective, scale, shadows].
Ignore [unwanted content from references].
```

### Grounded visual

```text
Find [specific current real-world information or visual references].
Use it to [analytical interpretation].
Visualize the result as [artifact, composition, medium, exact labels].
Verify [critical facts] before use.
```

### Edit

```text
Edit @image1: change only [one edit].
Keep [identity, product, layout, lighting, framing, earlier edits] exactly consistent with the base.
Match [integration properties]. Change nothing else.
```
