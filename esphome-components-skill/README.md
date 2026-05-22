# esphome-components-skill

An [agent skill](https://www.anthropic.com/news/skills) for working with [ESPHome](https://esphome.io/) on ESP32 (including S3/C3/C6) and ESP8266 devices, with a focus on:

- Writing ESPHome YAML device configurations
- Building **external components** in Python + C++ (the modern replacement for the removed "custom components" mechanism)
- Integrating devices with Home Assistant (entities, automations, dashboards, Bluetooth proxy)
- Debugging boot loops, WiFi instability, OTA failures, and RAM/flash exhaustion

The skill aligns with the canonical [ESPHome Developer Documentation](https://developers.esphome.io/architecture/components/) and links back to it as the source of truth for anything that drifts.

## What's in the box

```
skills/esphome-components/
├── SKILL.md                              # router: identifies which stack layer you're in
└── references/
    ├── yaml-configs.md                   # device YAML structure, lambdas, filters, naming
    ├── external-components.md            # Python + C++ external component development
    ├── home-assistant.md                 # native API vs MQTT, entities, automations, BT proxy
    └── debugging.md                      # boot loops, WiFi, OTA, sensor garbage, OOM
```

The design follows the progressive-disclosure pattern recommended for skills: `SKILL.md` is small (~70 lines) and routes to detailed references that only load when relevant.

## Installation

This skill works with three different agent runtimes. Pick the one(s) you use.

### Option 1: Claude Code

Claude Code reads skills from `~/.claude/skills/` (user-level, available in every project) or `.claude/skills/` inside a project (project-scoped).

```bash
# Clone this repo somewhere
git clone https://github.com/poolski/agent-skills.git
cd agent-skills/esphome-components-skill

# User-level install (available everywhere)
mkdir -p ~/.claude/skills
cp -r skills/esphome-components ~/.claude/skills/

# OR project-scoped install (only available in this project)
mkdir -p /path/to/your/project/.claude/skills
cp -r skills/esphome-components /path/to/your/project/.claude/skills/
```

Restart Claude Code and the skill will be auto-discovered. Verify with `/skills` or by mentioning ESPHome in conversation — Claude should consult the skill.

### Option 2: Anthropic Skills (claude.ai web/desktop)

The claude.ai interface accepts skills as `.skill` files, which are zip archives with a specific layout.

Build the bundle:

```bash
# From the repo root
cd skills
zip -r esphome-components.skill esphome-components/
mv esphome-components.skill ../
```

Then in claude.ai: **Settings → Capabilities → Skills → Upload**, and select `esphome-components.skill`.

A prebuilt `.skill` file is also attached to each [release](../../releases) on GitHub.

### Option 3: Generic LLM agents (LangChain, custom harnesses, OpenCode, Cursor, etc.)

Any agent runtime that can read files and inject text into a system prompt can use this skill. Two common patterns:

**Pattern A — Inject SKILL.md as a system message.** Read `skills/esphome-components/SKILL.md`, strip the YAML frontmatter, and prepend it to your system prompt (or add as a separate system message). The references load on demand when the agent's filesystem tool reads them.

```python
from pathlib import Path

skill_dir = Path("skills/esphome-components")
skill_body = skill_dir.joinpath("SKILL.md").read_text().split("---", 2)[-1]
# Prepend skill_body to your system prompt, give the agent file-read access
# to skill_dir so it can pull in references as needed.
```

**Pattern B — Auto-discover from a skills root.** If your harness supports a skills directory convention, point it at `skills/` and treat each subdirectory as a skill. The agent's tool registry should expose:

- A way to list skills (read each `SKILL.md` frontmatter for `name` + `description`)
- A way to read a skill's body and reference files

The skill format used here matches the Anthropic Skills convention: YAML frontmatter with `name` and `description`, body in markdown, references in a `references/` subdirectory. Any harness implementing that convention will work without modification.

### Option 4: Read it as documentation

The skill is also just good ESPHome reference material. If you don't use an agent at all, the `references/` files stand alone as a focused cheat sheet.

## Triggering — when the skill should fire

The frontmatter `description` is what an agent reads to decide whether to consult the skill. This one triggers on:

- Direct mentions: "ESPHome", "ESP32 YAML", "external component", "custom component"
- Indirect mentions: descriptions of hardware projects involving ESP32/ESP8266 + sensors + Home Assistant, even without naming ESPHome
- Symptom reports: boot loops, OTA failures, devices going "unavailable" in HA, WiFi instability on ESPs

If you find the skill not firing when it should (or firing when it shouldn't), tweak the `description:` field in `skills/esphome-components/SKILL.md` and re-install.

## Updating

```bash
cd path/to/esphome-components-skill
git pull
# Then re-run whichever install step you used above
```

Skills don't self-update; you re-copy after pulling.

## Contributing

PRs welcome, particularly for:

- New ESPHome breaking changes (the API moves monthly — patches to the version notes in `external-components.md` and `SKILL.md` are valuable)
- Additional debugging recipes that pay rent
- HA integration patterns that aren't covered

Open an issue first for larger restructures so we can agree on shape.

## License

MIT — see [LICENSE](LICENSE).

## Acknowledgments

Built against the canonical [ESPHome Developer Documentation](https://developers.esphome.io/). When this skill and the upstream docs disagree, **upstream wins** — file an issue and we'll reconcile.
