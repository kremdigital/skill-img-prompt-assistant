# IA Image Prompt Assistant

Portable Agent Skills for writing, adapting, reviewing, and teaching image prompts for:

- **OpenAI GPT Image 2**
- **Google Nano Banana 2** — Gemini 3.1 Flash Image
- **ByteDance Seedream 5.5**

The skills generate prompt text only. They do not call image-generation APIs and do not require external dependencies.

## Commands

| Command | Purpose |
| --- | --- |
| `ia-image-prompt-assistant` | Universal assistant with all four modes |
| `ia-direct-prompt` | Ready prompt without an interview |
| `ia-guided-assistant` | Six-step interactive prompt builder with preserved state |
| `ia-block-review` | Explanation or local rewrite of a specific prompt block |
| `ia-faq` | Answers and troubleshooting without a new full prompt |

Each command is autonomous and includes its own `SKILL.md` and required references. Install only the commands you need or the complete set.

## Reference labels

All skills require `@image1`, `@image2`, `@image3`, and so on in upload order.

Each reference receives one narrow role with explicit inherit/ignore instructions. Existing `@imageN` numbering is preserved, and the sole editing base is identified explicitly, for example: `@image1 is the sole base image`.

## Repository structure

```text
ia-image-prompt-assistant/
├── SKILL.md
├── references/
└── scripts/validate_prompt.py
ia-direct-prompt/
ia-guided-assistant/
ia-block-review/
ia-faq/
*.skill
```

- `SKILL.md` — portable metadata and workflow.
- `references/` — model guides, templates, FAQ, guided protocol, and source map.
- `scripts/validate_prompt.py` — optional mechanical checks with standard Python.
- `*.skill` — installable ZIP packages, one per command.

## Installation

Install a folder so the resulting path is `<skills-root>/<command>/SKILL.md`. You can copy a folder from this repository or unpack the corresponding `.skill` file.

### Kimi / Kimi Work

Import the `.skill` package through the client's skill-management interface when available, or give the archive to the agent and ask it to install the skill. Discovery depends on the installed client version; open a new chat after installation if the command does not appear.

### Kimi Code

Project scope:

```text
.agents/skills/
```

User scope:

```text
~/.config/agents/skills/
```

Invoke with:

```text
/skill:ia-image-prompt-assistant
/skill:ia-direct-prompt
/skill:ia-guided-assistant
/skill:ia-block-review
/skill:ia-faq
```

Kimi Code also supports `--skills-dir`.

### Claude Code

Project scope:

```text
.claude/skills/
```

User scope:

```text
~/.claude/skills/
```

Invoke with:

```text
/ia-image-prompt-assistant
/ia-direct-prompt
/ia-guided-assistant
/ia-block-review
/ia-faq
```

### Codex

Project scope:

```text
.agents/skills/
```

User scope:

```text
~/.agents/skills/
```

Find commands through `/skills` or mention them with `$`, for example `$ia-direct-prompt`.

## Example requests

Direct generation:

```text
Use ia-direct-prompt for all three models: a 4:5 editorial poster with one yellow can on a cobalt background and the exact headline “BRIGHT SIDE”.
```

Guided workflow:

```text
Use ia-guided-assistant to build a Seedream 5.5 product-edit prompt step by step.
```

Block review:

```text
Use ia-block-review on this block: “Use @image1 and @image2. Change the jacket and make everything else better.”
```

FAQ:

```text
Use ia-faq: why did the text inside quotation marks still change?
```

## Optional prompt validation

Save the prompt as UTF-8 text, then run:

```bash
python ia-direct-prompt/scripts/validate_prompt.py prompt.txt --model gpt-image-2
```

Other model values:

```text
nano-banana-2
seedream-5-5
```

The validator reports warnings only. Python is optional, and prompt delivery does not depend on it.

## Sources and compatibility

See [`ia-image-prompt-assistant/references/source-map.md`](ia-image-prompt-assistant/references/source-map.md) for official documentation, archived OpenAI guidance, provider tutorials, comparison methodology, and Agent Skills compatibility references.

The packages use only `name` and `description` frontmatter, relative Markdown resources, and optional standard Python. Host-specific discovery and invocation syntax depend on the installed client version.

## Interactive tutorial

The companion Prompt Academy tutorial is maintained in a separate private repository: https://github.com/kremdigital/page-imggen-prompt-tuts

Access to the tutorial repository requires the appropriate GitHub permissions.
