# Pinterest Pin Skill

Turn a product page, photo, Etsy listing or article into Pinterest Pins for different search intents. Get titles, descriptions, on-image text, visual briefs, board suggestions and a way to measure which ideas drive visits or saves.

**[Download for Claude](https://github.com/tnkling/pinterest-pin-skill/releases/latest/download/pinterest-pin-skill.zip)** · **[Download for Gemini Apps](https://github.com/tnkling/pinterest-pin-skill/releases/latest/download/pinterest-pin-skill-gemini.zip)** · [Install in a coding agent](#coding-agents)

## Example

> I sell a printable A4 weekly meal planner with a grocery column. It's a paid PDF, and my goal is visits to the listing. Give me two Pins with different angles.

| | Weekly planning | Shopping |
| --- | --- | --- |
| Search idea | Printable weekly meal planner | Meal planner with grocery list |
| Pin title | A Printable Weekly Meal Planner That Fits on One Page | Build Your Grocery List as You Plan Dinner |
| Overlay | Your week on one page | From dinner to shopping list |
| Visual brief | Photograph the full A4 sheet on a kitchen counter. Leave the weekly layout visible below the headline. | Show a handwritten dinner entry beside its ingredients in the grocery column. Put the caption above the sheet. |
| Description | See the week’s meals at a glance. This printable A4 planner keeps the menu and shopping list on one sheet. Preview the PDF in the shop. | Planning tacos for Tuesday? Write tortillas in the grocery column while dinner is still on your mind. See the printable meal planner in the shop. |
| Suggested board | Weekly Meal Planning | Grocery Shopping Ideas |

These are illustrative search ideas. With web access, the skill looks for current evidence and explains what it could verify. It can also review a finished image for alt text, suggest related topics to check in Pinterest and compare Pin performance using your data.

## Installation

### Claude.ai and Cowork

1. Download [pinterest-pin-skill.zip](https://github.com/tnkling/pinterest-pin-skill/releases/latest/download/pinterest-pin-skill.zip). Keep it zipped.
2. In [Claude Plugins](https://claude.ai/plugins), choose **Add → Upload plugin**. If your sidebar shows Customize, use **Customize → Skills → + → Create skill → Upload a skill**.
3. Select the ZIP and enable the skill. See [Claude’s guide](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

### Gemini Apps

Download [pinterest-pin-skill-gemini.zip](https://github.com/tnkling/pinterest-pin-skill/releases/latest/download/pinterest-pin-skill-gemini.zip). On the Gemini Skills page, choose **Create → Upload**, select the ZIP and finish the upload. Availability depends on your account. See [Google’s import guide](https://support.google.com/gemini/answer/18977944?hl=en).

Both packages include the same instructions, references and offline checker. Claude gets a named folder inside the ZIP. Gemini gets `SKILL.md` at the archive root. Use the download links above to skip manual repacking. GitHub’s automatic source archives contain the whole development repository.

### Coding agents

For [Codex](https://developers.openai.com/codex/skills/), [Gemini CLI](https://geminicli.com/docs/cli/using-agent-skills/) and [Google Antigravity](https://antigravity.google/docs/skills/), install once in the shared user skills directory.

```sh
git clone https://github.com/tnkling/pinterest-pin-skill.git "$HOME/.agents/skills/pinterest-pin-skill"
```

For [Claude Code](https://code.claude.com/docs/en/skills), use its personal skills directory.

```sh
git clone https://github.com/tnkling/pinterest-pin-skill.git "$HOME/.claude/skills/pinterest-pin-skill"
```

Start a new session. Ask for the skill by name, use `$pinterest-pin-skill` in Codex or `/pinterest-pin-skill` in Claude Code. For other [Agent Skills](https://agentskills.io/) clients, place the extracted `pinterest-pin-skill` folder from the Claude download in the client’s skills directory. Tools and supported features vary by client.

## Try it

- **From Etsy** — “Use Pinterest Pin Skill with this listing and photos. Research US search language, propose five Pins for different shoppers and recommend the first one to test for shop visits.”
- **From an article** — “Turn this balcony garden article into three save-worthy Pins. Give me a different visual and board for each. Stick to the plants in the article.”
- **From analytics** — “Compare these Pins over their first 30 days. Which led to more outbound clicks per impression? What should I test next?”

The [Etsy Listing Skill](https://github.com/tnkling/etsy-listing-skill) is optional. Paste its draft or provide a listing URL. The two skills do not share account access or automatically transfer data.

## What runs

- Live discovery needs web access. When Pinterest Trends or public examples are unavailable, the skill distinguishes inferred phrases from measured demand. It cannot infer sales from visible saves.
- The skill creates copy and creative briefs. It does not connect accounts, publish, schedule or buy ads. No Pinterest API key is required.
- The optional Python 3 checker runs offline with the standard library. It flags repeated copy, long fields, topic errors and malformed links. It does not fetch URLs or predict reach. Without script execution, the assistant can review fields manually.
- Run `python3 -m unittest discover -s tests` to test the checker and `python3 tools/package.py` to build both upload archives in `dist/`.

Independent project, unaffiliated with Pinterest. Released under the [MIT License](LICENSE).
