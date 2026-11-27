# Examples of the four modes

## 1. Direct Prompt

User: `Сделай один постер для всех трёх моделей: жёлтая банка на синем фоне, заголовок BRIGHT SIDE.`

Behavior: read core rules and all three model guides, preserve the same fictional product and exact text, then output three headed prompts without an interview.

GPT Image 2 shape:

```text
Intended use: a vertical launch poster for a fictional sparkling-water brand.
Scene: a flat cobalt-blue studio background.
Subject: one matte lemon-yellow can with a silver top, centered.
Composition: whole can visible, generous margins.
Lighting: hard midday light from the upper left, clean contact shadow.
Exact text (verbatim, once): “BRIGHT SIDE”, large white geometric sans-serif at the top.
Constraints: no other words, logos, or extra cans.
```

Nano Banana 2 shape:

```text
Create a finished vertical launch poster for a fictional sparkling-water brand. One matte lemon-yellow can with a silver top stands centered against a flat cobalt-blue studio wall. Hard midday light from the upper left creates a clean contact shadow. Keep the whole can visible with generous margins. Print “BRIGHT SIDE” once at the top in large white geometric sans-serif. The poster contains only the product, its shadow, and this headline.
```

Seedream 5.5 shape:

```text
A vertical product-launch poster for a fictional sparkling-water brand. One matte lemon-yellow can with a silver top, centered. Flat cobalt-blue studio wall. Hard midday light from the upper left, clean contact shadow. Whole product visible, generous margins. Headline: “BRIGHT SIDE”, top, large white geometric sans-serif, exactly once. No other text, logos, or cans.
```

## 2. Guided Assistant

User: `Хочу пошагово собрать промпт для Seedream 5.5.`

Assistant:

```text
Step 1/6 — Model and operation

Seedream 5.5 selected. Are we generating a new image, editing one base image, or combining several references? Which interface will you use if you need output settings?
```

After the answer, proceed to Step 2/6 without repeating known facts. If the user asks `А что такое RGBA?`, answer briefly, then return to the same pending step.

## 3. Block Review

User block:

```text
Use images 1 and 2. Change the jacket and make everything else better.
```

Response shape:

**Purpose:** Assign references and define one edit.

**Issue:** No base image, no source for the jacket, several undefined improvements, and no preservation scope.

**Revised block:**

```text
@image1 is the sole base image. @image2 supplies only the jacket; ignore its person and background.
Change only the jacket to match @image2, fitted naturally to the pose in @image1.
Preserve identity, facial features, body shape, pose, crop, lighting direction, and background.
Match fabric folds, occlusion, contact shadows, and ambient color. Change nothing else.
```

## 4. FAQ

User: `Почему надпись в кавычках всё равно неправильная?`

Response shape:

- **Rule:** Quotes indicate literal copy but do not guarantee glyph accuracy.
- **Reason:** Text can degrade through length, small size, dense layout, or regeneration of the whole scene.
- **Fix:** Keep only approved copy, specify position/count, increase size/quality if available, and make a text-only edit.
- **Example:** `Replace only the headline with “NORTH / 02”. Preserve all other text, layout, colors, imagery, and lighting.`

Do not append a new full prompt unless requested.
