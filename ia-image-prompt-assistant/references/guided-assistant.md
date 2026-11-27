# Guided Assistant protocol

## Contents

1. Interaction rules
2. Six steps
3. Defaults and interruptions
4. Completion gate

## 1. Interaction rules

- Show `Step X/6` and a short purpose statement.
- Ask at most three short related questions per turn. Ask only for missing information that changes the result.
- Accept multiple answers in one message and never ask again for supplied information.
- After each answer, update a compact brief: model, operation, deliverable, subject, references, composition, look, exact text, constraints, settings.
- Offer `continue`, `skip`, and `choose for me` semantics in the user's natural language; do not require literal commands.
- Keep user choices. Do not silently replace them with a more cinematic or elaborate idea.
- Merge steps for a simple task instead of forcing a long interview.
- If the user asks FAQ mid-flow, answer it and return to the pending step with state intact.

## 2. Six steps

### Step 1/6 — Model and operation

Determine:

- GPT Image 2, Nano Banana 2, Seedream 5.5, or a comparison of several?
- Generation, Editing, or Multi-reference composition?
- Which interface/API, if it changes available parameters?

Editing needs a base image. Composition needs reference roles. Do not demand references for text-only generation.

### Step 2/6 — Deliverable and subject

Ask only for missing essentials:

- What is the finished artifact and its use?
- Who/what appears, how many, and with which defining properties?
- What action or single edit must occur?

Lock subject counts, exact names, product geometry, and the requested final state.

### Step 3/6 — Scene and composition

Ask only unresolved high-impact choices:

- Where is the subject and what surrounds it?
- What framing, viewpoint, placement, grid, or negative space is required?
- Where must text or later layout elements fit?

Translate abstract composition into observable spatial instructions.

### Step 4/6 — Light, materials, and style

Ask only for missing direction:

- Photograph, illustration, UI, flat vector, watercolor, 3D, or another medium?
- Light source/direction/quality, palette, material texture, and level of retouching?
- Any reference style, and exactly which properties should it supply?

Avoid stacking contradictory styles or generic quality packs.

### Step 5/6 — Text, references, and constraints

Ask only when relevant:

- What exact strings must appear, in what order and position?
- What does each reference supply and ignore?
- What must remain unchanged, and what must not be added?

For editing, require a change scope and preserve list. For transparency, distinguish visual request, export support, and alpha QA.

### Step 6/6 — Parameters, review, and generation

Confirm ratio, resolution/quality, background, grounding, or Thinking only when the user wants a settings note. Keep these outside the prompt body.

Show a compact brief and ask for confirmation only if a consequential assumption remains. Then load the selected model guide and `task-templates.md`, produce one best prompt per model, and run the completion gate.

## 3. Defaults and interruptions

When the user says to choose:

- Use the shortest reasonable prompt preserving the stated idea.
- Prefer one main subject, one operation, one coherent visual system, and conservative composition.
- Use natural light and minimal constraints only when needed.
- Mark any consequential assumption briefly outside the prompt.

When the user says skip:

- Skip optional style or technical details.
- Never skip model/operation, base image for editing, required identity/count, exact required text, or preserve scope when essential and ambiguous.

When the user changes an earlier answer:

- Update that field and dependent fields.
- State the change in one sentence.
- Revalidate the brief before continuing.

When FAQ interrupts:

1. Answer using the current model and block context.
2. Do not regenerate the full prompt.
3. Return to `Step X/6` with the same pending question and preserved answers.

## 4. Completion gate

Before final delivery, confirm:

- Exactly one primary operation per prompt.
- Deliverable, subject counts, actions, exact text, and user choices are unchanged.
- Every used reference has one narrow role and existing labels are preserved.
- Editing has a sole base, one change scope, preserve list, and integration instructions.
- Text strings, placement, and repetition count are explicit when relevant.
- Transparency includes provider/alpha caveats when relevant.
- Settings are outside the prompt body.
- No unsupported claims about inaccessible assets, current limits, or capabilities.
