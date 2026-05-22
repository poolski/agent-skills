# agent-skills

A collection of agent skills for LLM coding assistants. Each skill is a focused reference that teaches an agent domain knowledge it wouldn't otherwise have — ESPHome firmware, specific frameworks, hardware protocols, etc.

Skills follow the [Anthropic Skills convention](https://www.anthropic.com/news/skills): a `SKILL.md` with YAML frontmatter (`name` + `description`) and a `references/` subdirectory of detailed topic files that load on demand. This format is supported natively by Claude Code, OpenCode, Gemini CLI, and Codex.

## Skills in this repo

| Skill | Description |
|-------|-------------|
| [`esphome-components`](skills/esphome-components/) | ESPHome YAML configs, C++ external components, Home Assistant integration, debugging |

## Installation

Pick the section for your runtime. All installs are a copy or a config line — no scripting required.

### Claude Code

Claude Code auto-discovers skills from `~/.claude/skills/` (user-level) or `.claude/skills/` inside a project directory.

```bash
git clone https://github.com/poolski/agent-skills.git

# User-level — available in every project
cp -r agent-skills/skills/esphome-components ~/.claude/skills/

# OR project-scoped — only available in the current project
cp -r agent-skills/skills/esphome-components .claude/skills/
```

That's it. Restart Claude Code and the skill loads automatically. No configuration needed.

**If you clone this repo itself:** `.claude/skills/` is already wired up via a project-level symlink, so skills load immediately without any extra steps.

### OpenCode

OpenCode discovers skills from `~/.config/opencode/skills/` (user-level) or `.opencode/skills/` inside a project.

```bash
git clone https://github.com/poolski/agent-skills.git

# User-level
cp -r agent-skills/skills/esphome-components ~/.config/opencode/skills/

# OR project-scoped
cp -r agent-skills/skills/esphome-components .opencode/skills/
```

**Install as a plugin** so OpenCode manages it and you can update with a restart:

Add to your `~/.config/opencode/opencode.json` (or project-level `opencode.json`):

```json
{
  "plugin": ["agent-skills@git+https://github.com/poolski/agent-skills.git"]
}
```

Restart OpenCode. All skills in the `skills/` directory are registered automatically.

**If you clone this repo itself:** `.opencode/skills/` is already symlinked, so skills are available straight away.

### Gemini CLI

Gemini CLI injects files into context via `@`-references in `GEMINI.md`. Add a line to your project's `GEMINI.md` (create it if it doesn't exist):

```
@/path/to/agent-skills/skills/esphome-components/SKILL.md
```

References are relative to the GEMINI.md file, so you can also clone this repo next to your project and use a relative path:

```
@../agent-skills/skills/esphome-components/SKILL.md
```

**If you clone this repo itself:** `GEMINI.md` is already configured.

### Codex

Codex reads `AGENTS.md` for context. Add a line to your project's `AGENTS.md`:

```
@/path/to/agent-skills/skills/esphome-components/SKILL.md
```

**If you clone this repo itself:** `AGENTS.md` is already configured.

### claude.ai (web / desktop)

Upload the skill as a `.skill` bundle (zip archive):

```bash
cd agent-skills/skills
zip -r esphome-components.skill esphome-components/
```

Then in claude.ai: **Settings → Capabilities → Skills → Upload**.

Pre-built `.skill` files are attached to each [release](https://github.com/poolski/agent-skills/releases).

## Updating

```bash
cd agent-skills
git pull
# Re-run whichever copy step you used, or restart OpenCode if using the plugin
```

## Contributing

PRs welcome. Each skill lives in its own subdirectory (`<skill-name>-skill/`) and all installable skill content lives under `skills/`. Run the validator before opening a PR:

```bash
python esphome-components-skill/scripts/validate_skill.py skills/esphome-components
```

CI runs validation and builds `.skill` bundles automatically on push.

## License

MIT — see individual skill directories for their `LICENSE` files.
