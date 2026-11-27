# Block review and FAQ

## Contents

1. Block diagnosis
2. General FAQ
3. GPT Image 2 FAQ
4. Nano Banana 2 FAQ
5. Seedream 5.5 FAQ
6. Troubleshooting map

## 1. Block diagnosis

Use these jobs and common failures:

- **Deliverable:** defines the artifact/use. Fix vague output type or conflicting artifact modes.
- **Subject/action:** defines count, identity, properties, and event. Fix ambiguity, impossible interactions, or accidental count changes.
- **Scene:** defines environment/background. Fix missing context or reference contamination.
- **Composition/camera:** defines framing, angle, layout, and negative space. Fix missing placement, crowded layouts, or camera contradictions.
- **Lighting/style/materials:** defines visible finish. Fix adjective piles, incompatible styles, or realism without textures.
- **Exact text:** defines literal copy and typography. Fix unquoted copy, missing positions, excessive text, or unspecified reading order.
- **References:** defines input roles and base. Always use `@image1`, `@image2`, and so on in upload order; fix multiple supposed bases, broad roles, bare `Image 1` labels, or missing ignore instructions.
- **Change/preserve:** defines edit scope and invariants. Fix several major edits, vague `make it better`, or absent keep-list.
- **Constraints:** defines essential exclusions. Fix generic negative packs and contradictions with positive instructions.
- **Settings:** defines output controls outside prose. Fix `quality=`, fake API fields, unsupported 4K/transparency claims, or sizes that belong in provider settings.

For a local rewrite, preserve every unrelated block and the user's exact content.

## 2. General FAQ

### Which prompt language should I use?

Use a language supported by the selected channel. English is the default for portable templates, not a universal requirement. Preserve exact on-image text in its target language and proofread it.

### Is a longer prompt better?

No. Include decisions, not volume. A short prompt intentionally delegates choices; a structured prompt controls them. Seedream's provider guidance suggests roughly under 600 English words, but do not invent a universal limit for all models.

### Do I need a separate negative prompt?

Only if the host documents one. Otherwise put targeted exclusions in the main prompt. For Nano Banana, prefer a positive desired state where practical.

### Does `4K` or `16:9` in the prompt set output dimensions?

It can guide composition but does not replace output settings. Set ratio/size in the interface/API and inspect the returned file.

### Why did quoted text change?

Quotes communicate literal intent but do not lock glyphs. Reduce copy, enlarge it, specify placement/count, use higher quality if available, and make a text-only correction. Verify every character, number, accent, and line break.

### Why did an edit change the whole image?

The scope or base was underspecified. Use the last accepted file as sole base, one from/to change, a preserve list, and relevant integration constraints. Compare untouched regions afterward.

### Why do references blend together?

Roles are too broad. Give each input one narrow role and specify inherited and ignored properties, the destination, and base invariants.

### Can I ask for factual current information?

Only Nano Banana 2's documented grounding workflow explicitly uses web search when enabled. Supply/verify facts for all models. A visually plausible infographic can still be wrong.

### Is a vendor demonstration a guarantee?

No. Treat 100-round edits, benchmark rankings, and quality claims as vendor-reported until independently reproduced on your assets and route.

## 3. GPT Image 2 FAQ

### Must prompts use labeled blocks?

No. OpenAI allows multiple maintainable formats. Labels help complex requests but have no special syntax power.

### Should I explicitly write `photorealistic`?

Yes when that is the goal; the historical Cookbook recommends it. Add light, textures, and natural imperfections rather than relying on the word alone.

### Are lens settings physically exact?

No. Treat them as appearance cues.

### Can I promise transparent output?

Not without checking the current GPT Image 2 route. Support changed over time. Provide an isolated-subject prompt, verify transparent format/alpha if exposed, or use a cutout fallback.

### Can I use GPT Image 2.6 features?

Not by assumption. Complexity, markup, SVG, GIF, and newer model parameters are not automatically GPT Image 2 capabilities.

## 4. Nano Banana 2 FAQ

### Why narrative instead of tags?

Google's official formula connects subject, action, location, composition, and style. Narrative makes relationships explicit; tags leave more choices to the model.

### When should I use positive framing?

When a positive state expresses the same intent: `empty street`, `plain wall`, `isolated subject`. Keep targeted exclusions for text, identity, edit scope, or transparency when clearer.

### When should I enable Thinking?

Start minimal for ordinary tasks. Test high/dynamic for complex infographics, spatial reasoning, or grounding. Compare the same prompt and output settings.

### How do I prompt grounding?

Use source/search request + analytical task + visual translation, only with search enabled. Name specific places, species, or objects. Do not request people search and do not assume retrieved facts are correct.

### Does Nano Banana 2 export transparent PNG?

Do not infer this from the model name. Check the host. If unsupported, request a plain contrasting background and use a separate cutout step.

## 5. Seedream 5.5 FAQ

### How do I chain edits?

Use the preceding accepted output as the next input, one change per round, and repeat the keep-list. For stable RGB edits, BytePlus recommends RGB input and opaque background. Save versions.

### Does the 100-round demo guarantee stability?

No. It demonstrates a vendor-run sequence. Test your own faces, labels, textures, untouched colors, and small objects.

### How do I request real transparency?

Ask for fully transparent RGBA surroundings in the prompt, select transparent + PNG on the supporting route, then inspect alpha and edges on light/dark backgrounds.

### Resolution tier or exact dimensions?

In Runware's contract, resolution is a pixel budget and prompt wording guides shape; width + height fixes the frame. Do not send both. Other providers can differ.

### Can an ordinary prompt request editable layers?

Do not assume so. Layer decomposition/OCR is a separate capability or endpoint in some providers; verify and route it separately.

## 6. Troubleshooting map

- **Generic AI look:** replace quality adjectives with medium, light direction, material texture, natural imperfections, and processing limits.
- **Subject cropped:** state full-body/complete-product visibility, included feet/edges, padding, and final frame.
- **No copy space:** name the empty region, its share of the frame, and what must stay outside it.
- **Wrong label/icon association:** enumerate each module and its exact heading, caption, icon, and arrow; reduce decorative freedom.
- **Identity drift:** use one identity reference, repeat defining features, change one property, and preserve pose/face/proportions explicitly.
- **Product geometry drift:** lock silhouette, parts, label, proportions, and hero angle; add only the requested environment change.
- **Fake transparency:** check export format and alpha channel, not the preview checkerboard.
- **Contradictory prompt:** choose one operation, one base, one leading medium, and compatible light/style instructions; remove the rest.
