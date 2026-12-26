# What came from where

Upstream versions are the commits read on 27 December 2026.

| Source | Commit | What it is | In this kit |
|---|---|---|---|
| [f/prompts.chat](https://github.com/f/prompts.chat) | `0b5fb18` | Community prompt library and website | 3,232 of 3,259 prompts, offline. The website and its online connector are left out |
| [nidhinjs/prompt-master](https://github.com/nidhinjs/prompt-master) | `b9f82f6` | Skill that writes prompts for a named AI tool | Whole skill, unchanged |
| [promptfoo/promptfoo](https://github.com/promptfoo/promptfoo) | `9c63098` | Prompt testing and red-team tool | All seven agent skills, unchanged. The tool itself installs from npm |
| [ViktorElenich/comic-print-short](https://github.com/ViktorElenich/comic-print-short) | `f6ba534` | Skill that makes animated shorts in code | Whole skill as its own plugin, without its README and most demo media |
| [Piebald-AI/claude-code-system-prompts](https://github.com/Piebald-AI/claude-code-system-prompts) | `0328a6b` | Prompts extracted from Claude Code | Measurements and link only |
| [asgeirtj/system_prompts_leaks](https://github.com/asgeirtj/system_prompts_leaks) | `cf1f575` | Leaked system prompts from many companies | Measurements and link only |
| [x1xhlol/system-prompts-and-models-of-ai-tools](https://github.com/x1xhlol/system-prompts-and-models-of-ai-tools) | `162db92` | Leaked prompts from AI coding tools | Measurements and link only |
| [langgptai/awesome-claude-prompts](https://github.com/langgptai/awesome-claude-prompts) | `2da45d4` | Claude prompt list | Link only |

## Why four are links

- **The three system-prompt collections** hold text written by Anthropic, OpenAI, Cursor and others. The collectors' licences cannot give away rights those companies hold.
- **awesome-claude-prompts** has no licence file. Its MIT badge points to a different project.

## Prompts left out of the library

27 entries: jailbreaks, adult themes, betting, digging into people, exact duplicates, and entries carrying other licence terms or a personal email address. The rules are in `tools/build_library.py`.
