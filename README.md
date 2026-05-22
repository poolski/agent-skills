# agent-skills

A collection of agent skills for LLM coding assistants. Each skill is a focused reference that teaches an agent domain knowledge it wouldn't otherwise have — ESPHome firmware, specific frameworks, hardware protocols, etc.

Skills follow the [Anthropic Skills convention](https://www.anthropic.com/news/skills): a `SKILL.md` with YAML frontmatter (`name` + `description`) and a `references/` subdirectory of detailed topic files that load on demand. This format works across runtimes.

## Skills in this repo

| Skill | Description | Directory |
|-------|-------------|-----------|
| `esphome-components` | ESPHome YAML configs, C++ external components, Home Assistant integration, debugging | [`esphome-components-skill/`](esphome-components-skill/) |

## Installation

### Claude Code

Claude Code reads skills from `~/.claude/skills/` (all projects) or `.claude/skills/` inside a project.

```bash
git clone https://github.com/poolski/agent-skills.git
# User-level: available in every project
cp -r agent-skills/esphome-components-skill/skills/esphome-components ~/.claude/skills/
# Project-scoped: only available in one project
cp -r agent-skills/esphome-components-skill/skills/esphome-components /path/to/project/.claude/skills/
```

Restart Claude Code. The skill is auto-discovered by matching its `description` against your prompts.

### claude.ai (web / desktop)

Skills upload as `.skill` files (zip archives). Build one:

```bash
cd agent-skills/esphome-components-skill/skills
zip -r esphome-components.skill esphome-components/
```

Then in claude.ai: **Settings → Capabilities → Skills → Upload**.

Pre-built `.skill` files are attached to each [release](../../releases).

### Any other LLM agent

Any runtime that can read files and inject text into a system prompt works. Two patterns:

**Pattern A — inject `SKILL.md` as a system message:**

```python
from pathlib import Path

skill_dir = Path("esphome-components-skill/skills/esphome-components")
# Strip YAML frontmatter, prepend body to system prompt
skill_body = skill_dir.joinpath("SKILL.md").read_text().split("---", 2)[-1]
# Give the agent file-read access to skill_dir so it can pull references as needed
```

**Pattern B — auto-discover from a skills root:** point your harness at `<skill-dir>/skills/` and treat each subdirectory as a skill. Read each `SKILL.md`'s frontmatter for `name` + `description`; expose the body and `references/` files via a file-read tool.

Both patterns work without modification for any skill in this repo.

## Updating

```bash
cd agent-skills
git pull
# Re-run whichever install step you used above
```

Skills don't self-update; re-copy after pulling.

## Contributing

PRs welcome. Each skill lives in its own subdirectory (`<skill-name>-skill/`) containing a `skills/` folder and a `scripts/validate_skill.py` validator. Run the validator before opening a PR:

```bash
python <skill>-skill/scripts/validate_skill.py <skill>-skill/skills/<skill-name>
```

CI runs validation and builds `.skill` bundles automatically on push.

## License

MIT — see individual skill directories for their `LICENSE` files.
