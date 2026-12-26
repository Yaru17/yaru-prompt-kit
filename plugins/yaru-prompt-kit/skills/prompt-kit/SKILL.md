---
name: prompt-kit
description: Takes a prompt from idea to tested result by combining the other skills in this plugin. Use when the user wants a prompt found, written and checked in one go, or asks which part of the prompt kit fits.
---

# Prompt kit

Pick the smallest route that answers the request.

| The user wants | Use |
|---|---|
| A ready-made prompt or ideas to start from | `prompt-library` |
| A prompt written or fixed for a named AI tool | `prompt-master` |
| A system prompt for an agent or assistant | `agent-prompt-patterns` |
| Proof that a prompt works, or a comparison of two versions | `promptfoo-evals` |
| An app or endpoint connected for testing | `promptfoo-provider-setup` |
| Their own AI app tested against attacks | `promptfoo-redteam-setup`, then `promptfoo-redteam-run` |

## The full route

1. **Settle the job.** Know the target tool, the output, and what a good result looks like. Ask only for what is missing.
2. **Look first.** Search `prompt-library` and open the best one or two matches. Use them as raw material. If nothing fits, move on.
3. **Write it.** Follow `prompt-master` for a one-off prompt, or `agent-prompt-patterns` for a system prompt.
4. **Test it if it will be reused.** Write three to five real cases, including one awkward one, then follow `promptfoo-evals`. Runs call paid model APIs, so tell the user before the first run. Skip this step for one-off prompts.
5. **Hand over** the final prompt in one copyable block, with what was tested and what was not.

Never say a prompt was tested unless the eval ran.
