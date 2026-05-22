# Handoff: esphome-components-skill

This document hands a partially-built project to Claude Code for completion. Read it end to end before making changes.

## What this is

An agent skill for working with ESPHome on ESP32/ESP8266 devices, plus a repo wrapper that lets it be installed into Claude Code, uploaded to claude.ai as a `.skill`, or consumed by any other LLM agent that reads SKILL.md files.

The skill content is already drafted and aligned with the canonical [ESPHome Developer Documentation](https://developers.esphome.io/architecture/components/). The repo scaffolding (README, LICENSE, CI, validator) is also drafted. It has not been published yet.

## What's done

```
esphome-components-skill/
├── .github/workflows/validate.yml    # CI: validates skill + builds .skill bundle
├── .gitignore
├── CHANGELOG.md                       # 0.1.0 entry
├── LICENSE                            # MIT
├── README.md                          # install instructions for 3 runtimes
├── scripts/
│   └── validate_skill.py              # standalone validator (PyYAML only)
└── skills/
    └── esphome-components/
        ├── SKILL.md                   # router, ~70 lines
        └── references/
            ├── debugging.md           # boot loops, WiFi, OTA, OOM
            ├── external-components.md # canonical-aligned Python+C++ guide
            ├── home-assistant.md      # native API, entities, BT proxy
            └── yaml-configs.md        # YAML structure, lambdas, filters
```

- The validator at `scripts/validate_skill.py` passes against the current skill
- The skill structure follows the Anthropic Skills convention (frontmatter `name` + `description`, body, `references/` subdir)
- The yaml-configs / home-assistant / debugging references have *not* yet been reconciled against canonical ESPHome docs — only external-components.md has been. This is a known gap (see "Suggested next steps" below)

## What needs doing

In rough priority order:

1. **Publish to GitHub.**
   - User has not yet specified the repo URL or their GitHub username
   - The README contains two `YOUR_USERNAME` placeholders that need to be replaced
   - `git init -b main`, add, commit, push to a fresh GitHub repo
   - Confirm the GitHub Actions workflow runs green on the first push

2. **Reconcile the other three references against canonical sources.** The user explicitly asked for this for external-components.md and was happy with the result. The same treatment should be applied to:
   - `references/yaml-configs.md` → canonical source: https://esphome.io/components/ (the user-facing component index) and https://esphome.io/guides/configuration-types
   - `references/home-assistant.md` → canonical sources: https://esphome.io/components/api and https://www.home-assistant.io/integrations/esphome/
   - `references/debugging.md` → canonical sources: https://esphome.io/guides/faq + recent issue patterns in https://github.com/esphome/issues
   - Ask the user before doing this — they may want to do them one at a time, the way we did external-components.

3. **Test the skill in real Claude Code.** The skill has been mentally walked through a few test prompts but never actually loaded into a running Claude Code session. After installing it locally (`cp -r skills/esphome-components ~/.claude/skills/`), try a few prompts:
   - "Help me write an ESPHome config for a BME280 on an ESP32-C3 super mini, exposing temp/humidity/dewpoint to Home Assistant with deep sleep"
   - "I'm trying to write a custom component for my Modbus energy meter. The tutorial says to put a .h file in custom_components/ but it's not working."
   - "My ESP8266 with DHT22, relay, and web_server reboots every few minutes. Was fine yesterday."
   - Watch for: does the skill actually trigger? Does it route to the right reference? Does the response use canonical patterns (C++17 nested namespaces, the 7ms loop figure, MULTI_CONF when relevant)?

4. **Tag a v0.1.0 release** once the user confirms things work. Attach the `.skill` bundle from CI as a release asset so users can one-click download it for the claude.ai upload path.

## Context the user already established (don't re-ask these)

- Hardware in scope: ESP32, ESP32-S3, ESP32-C3, ESP32-C6, ESP8266
- Use cases in scope: YAML configs, C++ external components, Home Assistant integration, debugging
- Pain points the skill targets: YAML syntax confusion, ESPHome C++ API drift, boot loops/WiFi/OTA failures, RAM/flash exhaustion
- Distribution target: GitHub-ready repo, usable from Claude Code AND Anthropic Skills AND generic LLM agents
- The user wanted the external-components reference rewritten against the canonical doc. This was done. The user has not yet requested the same treatment for the other three references.

## Suggested workflow

The previous session followed this pattern and it worked:

1. Ask before making big changes (e.g. before rewriting another reference against canonical docs, confirm scope)
2. Use `ask_user_input_v0` for branching decisions — the user appreciated tappable options
3. After substantive changes to skill content, re-run `scripts/validate_skill.py` and rebuild the bundle
4. Don't over-format responses. The user prefers concise prose with minimal bullet lists

## Things to watch for

- **ESPHome breaking changes are frequent.** The external-components reference lists 2026.x breaking changes; these will need updating periodically. The skill's `description:` correctly notes that the user should verify against their target ESPHome version.
- **The README's "Pattern A — Inject SKILL.md as a system message"** is a reasonable simplification but in practice generic-agent integrations vary widely. If the user pushes on this, the right move is to point them at the harness they're actually using and adapt — not to elaborate the README with hypotheticals.
- **`name:` in frontmatter must match the directory name.** The validator enforces this. If the skill ever gets renamed, both must change.
- **The `.skill` bundle is just a zip of the skill directory.** No tooling is required to produce it beyond `zip -r`. CI does this automatically on push.

## Open questions for the user

When you start, ask:

1. GitHub username / target repo URL (needed to replace `YOUR_USERNAME` in README and `LICENSE` if they want their name there)
2. Whether to reconcile the remaining three references against canonical sources now or later
3. Whether they want a release announcement drafted for the v0.1.0 tag

Good luck.
