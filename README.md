# Fractagraph for AI assistants

This plugin adds one skill, **fractagraph**, to Claude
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

- `skills/fractagraph/SKILL.md` tells the assistant when and how to build a board.
- `skills/fractagraph/references/` holds the planning contract and the JSON Schema
  that Fractagraph's own AI uses.
- The plugin ships no code. The assistant makes each link with its own code tool,
  following the steps in `SKILL.md`, and nothing is sent anywhere.

## Install

- **Claude Code:** `/plugin marketplace add Fractagraph/fractagraph-ai-plugins`, then
  `/plugin install fractagraph@fractagraph`.
- **Claude:** add Fractagraph from Claude's plugin directory.
- **Claude, by hand:** download `fractagraph-claude.zip` from this repository's
  [releases](https://github.com/Fractagraph/fractagraph-ai-plugins/releases) and upload it under Customize > Skills.

## Troubleshooting

- **The assistant answered without a link.** Making the link needs the assistant's code
  tool. In Claude, turn on Settings > Capabilities > Code execution, then ask again. You
  can also copy the JSON it gave you into Fractagraph: choose New board with AI, then
  Your chat AI, and paste it where it says Paste the reply here.
- **The link doesn't open as a board.** Make sure you copied the whole link, including
  everything after the `#`. If it still doesn't open, paste the JSON as above.
- **The board is too large for a link.** Ask the assistant to shorten the notes or move
  detail into sub-boards, or paste the JSON as above.

## Support

Questions, problems or security reports: email feedback@fractagraph.com. See the
[privacy policy](https://fractagraph.com/landing/privacy).
