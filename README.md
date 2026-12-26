# Yaru Prompt Kit

Two Claude Code plugins in one place: a prompt kit to find, write and test prompts, and a maker of comic-style animated shorts. Put together by Yaru ([Yaru17](https://github.com/Yaru17)).

## Install

In Claude Code:

```
/plugin marketplace add Yaru17/yaru-prompt-kit
/plugin install yaru-prompt-kit@yaru-prompt-kit
/plugin install comic-print-short@yaru-prompt-kit
```

Or from a downloaded copy: `/plugin marketplace add ./yaru-prompt-kit`

## What you can ask

| Ask Claude | Skill | From |
|---|---|---|
| "Find me a prompt for TikTok scripts" | `prompt-library` | prompts.chat data, search by Yaru |
| "Write a Midjourney prompt for this idea" | `prompt-master` | Nidhin Joseph Nelson |
| "Review my agent's system prompt" | `agent-prompt-patterns` | Yaru |
| "Compare these two prompts on real cases" | `promptfoo-evals` | Promptfoo |
| "Take this from idea to tested prompt" | `prompt-kit` | Yaru |
| "Make a 10-second comic-print short about volcanoes" | `comic-print-short` | ViktorElenich |

There are six more Promptfoo skills for connecting apps and red-teaming your own AI systems. Three of those need a Promptfoo Enterprise account.

The library search needs Python 3. Testing needs Node.js and usually an API key, and test runs can cost money. The shorts maker needs Node.js 18+, Chrome, ffmpeg, and Python 3 with numpy and scipy.

## Update the library

```
git clone --depth 1 https://github.com/f/prompts.chat
python tools/build_library.py prompts.chat/prompts.csv
```

## Credits and licence

This kit combines other people's work with new parts. See [docs/SOURCES.md](docs/SOURCES.md) for what came from where, and [NOTICE.md](NOTICE.md) for licences. Yaru's own parts are under the [MIT License](LICENSE).
