# Fractagraph for AI assistants

This plugin adds one skill, **fractagraph-board-builder**, to ChatGPT and Claude
(and any other assistant that reads Agent Skills). Ask for a plan and the assistant
answers with a link that opens it as a board at [fractagraph.com](https://fractagraph.com/landing/):
task cards joined by arrows that show what waits on what, where any card opens into
its own board of subtasks. Fractagraph is free and needs no account. The plan
travels inside the link, after the `#`, so it never passes through a server, and
the board is stored only in your browser.

To change a board later, copy it out of Fractagraph into the chat. The assistant
sends back a review link, and nothing on your board changes until you approve
each card.

## What's inside

- `skills/fractagraph-board-builder/SKILL.md` tells the assistant when and how to build a board.
- `skills/fractagraph-board-builder/references/` holds the planning contract and the JSON Schema
  that Fractagraph's own AI uses.
- `skills/fractagraph-board-builder/scripts/encode_link.py` turns the board into a link. It uses
  only the Python standard library and makes no network calls.

## Install

- **Claude Code:** `/plugin marketplace add Fractagraph/fractagraph-ai-plugins`, then
  `/plugin install fractagraph@fractagraph`.
- **Claude, ChatGPT:** add Fractagraph from the app's plugin or skill directory.
- **Claude, by hand:** download `fractagraph-board-builder-claude.zip` from this repository's
  [releases](https://github.com/Fractagraph/fractagraph-ai-plugins/releases) and upload it under Customize > Skills.

Questions or problems: feedback@fractagraph.com. See the [privacy policy](https://fractagraph.com/landing/privacy).
