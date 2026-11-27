# Source map and portability

Reviewed through 2026-11-25.

## Priority

1. Current official model/API documentation.
2. Official release examples and vendor demonstrations, attributed as such.
3. Provider-specific guides, valid only for that provider's exposed contract.
4. Independent tutorials, comparisons, and community playbooks as optional heuristics.

When advice conflicts, prefer the current official contract for the exact model and route. Do not let newer-version documentation silently override the user's chosen version.

## GPT Image 2

- Current OpenAI image prompting guide (currently covers newer 2.6; use only applicable principles): https://developers.openai.com/api/docs/guides/image-prompting
- Historical OpenAI Cookbook source notebook for `gpt-image-2`: https://github.com/openai/openai-cookbook/blob/main/examples/multimodal/image-gen-models-prompting-guide.ipynb
- Accessible historical capture dated 2026-04-23: https://github.com/wuyoscar/GPT-Image2-Skill/blob/main/skills/gpt-image/references/openai-cookbook.md
- OpenAI GPT Image 1.5 Cookbook for still-accessible fundamentals: https://cookbook.openai.com/examples/multimodal/image-gen-1.5-prompting_guide
- Cuty, 12 techniques based on the Cookbook: https://www.cuty.ai/article/models/gpt-image-2-prompting-guide
- PixVerse, 80 prompts and API tips: https://pixverse.ai/en/blog/gpt-image-2-review-and-prompt-guide
- Independent production playbook (documentation CC BY 4.0): https://github.com/dirktbilisi/image-prompting-guide

## Nano Banana 2

- Google Cloud ultimate prompting guide: https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana
- Official Nano Banana 2 developer announcement: https://blog.google/innovation-and-ai/technology/developers-tools/build-with-nano-banana-2/
- Google AI developer tutorial for new capabilities: https://dev.to/googleai/getting-the-most-out-of-nano-banana-2-502k
- Living Gemini image-generation documentation: https://ai.google.dev/gemini-api/docs/image-generation
- DataCamp full Python guide: https://www.datacamp.com/tutorial/nano-banana-2
- fal editing patterns for the Nano Banana family (different version; heuristic only): https://fal.ai/learn/tools/nano-banana-pro-prompting-guide

## Seedream 5.5

- ByteDance Seed official introduction: https://seed.bytedance.com/en/blog/more-realistic-images-more-stable-editing-across-100-rounds-introducing-seedream-5-5
- BytePlus ModelArk Seedream 5.5 tutorial: https://docs.byteplus.com/en/docs/modelark/seedream-5-5
- BytePlus image-generation tutorial: https://docs.byteplus.com/en/docs/modelark/image-generation-tutorial
- BytePlus image-generation API: https://docs.byteplus.com/en/docs/modelark/image-generation-api
- Runware prompting guide and provider-specific size contract: https://runware.ai/docs/models/bytedance-seedream-5-5/guides/prompting
- ChatCut 30 tested prompt examples: https://chatcut.io/blog/seedream-5-5-prompts

## Cross-model comparison methodology

- ChatCut same-brief comparison: https://chatcut.io/blog/seedream-vs-nano-banana-vs-gpt-image

That comparison uses Seedream 5.5, Nano Banana 2.1, and GPT Image 2.6. Use its QA methodology, not as a clean benchmark for GPT Image 2 or Nano Banana 2.

## Agent Skills compatibility

- Kimi Code Agent Skills: https://moonshotai.github.io/kimi-cli/en/customization/skills.html
- Claude Code Skills: https://code.claude.com/docs/en/skills
- OpenAI Codex Build Skills: https://developers.openai.com/codex/build-skills

The package uses only `name` and `description` frontmatter, relative Markdown links, and optional standard Python. It contains no host-specific invocation commands, dynamic shell injection, mandatory tools, or API calls.

Project-level discovery:

- Generic `.agents/skills/` works for Kimi Code and Codex.
- Claude Code uses `.claude/skills/`.
- Kimi Code also supports `~/.config/agents/skills/` and `--skills-dir`.
- Codex user scope is `~/.agents/skills/`.
- Claude Code user scope is `~/.claude/skills/`.

Kimi/Kimi Work import and manual discovery depend on the installed client version. Use its documented skill-management interface or provide the `.skill` archive to the agent for installation; do not claim discovery without verification.
