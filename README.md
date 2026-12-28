[![Kitty UI Designs — Explore 124 interactive patterns](assets/kitty.png)](https://tharidul.github.io/kitty-ui-designs/#library)

**Kitty helps your coding agent review, fix, and redesign web interfaces** using your existing framework and design system.

[Try the live patterns](https://tharidul.github.io/kitty-ui-designs/#library) · [Install](#install) · [Commands](#commands) · [Offline setup](INSTALL.md)

## Install

Copy all 11 folders inside `skills/` from a reviewed copy into the project folder below. Keep them together. The ten shortcuts use the same seven guides in `kitty/references/`.

| Agent | Project folder | Try a review | Compatibility checks |
| --- | --- | --- | --- |
| [Codex](https://learn.chatgpt.com/docs/build-skills) | `.agents/skills/` | `$kitty-audit checkout` | Codex discovered all 11 commands and loaded the icon, pink accent and starter prompts. |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/` | `/kitty-audit checkout` | All 11 command files and optional hints checked. Live autocomplete still needs a client test. |
| [Antigravity](https://antigravity.google/docs/skills/) | `.agents/skills/` | `/kitty-audit checkout` | All 11 passed Antigravity’s strict plugin validator in a test package. |

Start a new chat and type `$kitty` or `/kitty`. For Claude Code, you can also [enable argument hints](INSTALL.md#claude-code-argument-hints) to see what to type after a command. [Personal installs and updates](INSTALL.md).

## How much should change?

Ask Kitty to improve a screen and it’ll offer three options. Pick a level up front with `/kitty-redesign purr checkout`.

| Level | What changes at checkout |
| :--- | :--- |
| <img src="assets/paw.svg" width="26" alt="" align="center"> **Paw** | Align labels and tighten spacing. |
| <img src="assets/purr.svg" width="26" alt="" align="center"> **Purr** | Group shipping fields and show errors beside each input. |
| <img src="assets/roar.svg" width="26" alt="" align="center"> **Roar** | Split delivery and payment into steps with a running total. |

## Commands

Use `$kitty` or `/kitty` to let Kitty choose the right modules.

<details>
<summary><strong>Browse all 11 commands and seven design guides</strong></summary>

| Codex | Claude Code & Antigravity | Use for |
| --- | --- | --- |
| `$kitty` | `/kitty` | Automatic module selection |
| `$kitty-audit` | `/kitty-audit` | Read-only reviews |
| `$kitty-redesign` | `/kitty-redesign` | Screen and flow redesigns |
| `$kitty-ux` | `/kitty-ux` | [Forms and user flows](skills/kitty/references/ux-laws.md) |
| `$kitty-components` | `/kitty-components` | [Controls and navigation](skills/kitty/references/components.md) |
| `$kitty-transitions` | `/kitty-transitions` | [State changes and feedback](skills/kitty/references/transitions.md) |
| `$kitty-animations` | `/kitty-animations` | [Modal exits and media zoom](skills/kitty/references/premium-animations.md) |
| `$kitty-motion` | `/kitty-motion` | [Page and chart effects](skills/kitty/references/motion-effects.md) |
| `$kitty-mobile` | `/kitty-mobile` | [Touch, scrolling, and keyboards](skills/kitty/references/mobile-web.md) |
| `$kitty-polish` | `/kitty-polish` | [Color, type, and alignment](skills/kitty/references/design-polish.md) |
| `$kitty-help` | `/kitty-help` | Syntax and examples |

</details>

<details>
<summary><strong>Ask for a transition by name</strong></summary>

- `$kitty Give the notifications toggle a slight overshoot.`
- `/kitty-transitions Add a diagonal badge pop. Keep the bell still.`
- `/kitty Add a dot field reveal while the cover photo loads.`

Search for `named effects` in the [pattern library](https://tharidul.github.io/kitty-ui-designs/#library) to try all ten. [Read the guide](skills/kitty/references/transitions.md#named-effects), including drag physics, icon morphs and stacking banners.

</details>

<details>
<summary><strong>Combine modules or limit the scope</strong></summary>

- `/kitty ux components audit settings` reviews the flow and controls together.
- `/kitty mobile only audit sign-in` limits the review to mobile issues.
- `$kitty audit -- Pro plan` treats “Pro” as part of the name.

`lite`, `pro`, and `max` are aliases for Paw, Purr, and Roar. With permission, Kitty can check isolated local previews using synthetic data. New dependencies require separate approval.

</details>

---

Made by [Tharidu Lakmal](https://www.tharidulakmal.com/) · [Skill instructions](skills/kitty/SKILL.md) · [Security](SECURITY.md)
