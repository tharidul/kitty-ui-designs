[![Kitty UI Designs — Explore 117 interactive patterns](assets/kitty.png)](https://tharidul.github.io/kitty-ui-designs/#library)

**Kitty helps your coding agent review, fix, and redesign web interfaces** using your existing framework and design system.

[Try the live patterns](https://tharidul.github.io/kitty-ui-designs/#library) · [Install](#install) · [Commands](#commands) · [Offline setup](INSTALL.md)

## Install

From a reviewed local copy, copy the 11 folders inside `skills/` into your project’s `.agents/skills/` for Codex and Antigravity, or `.claude/skills/` for Claude Code. Keep them together so every shortcut can find Kitty. [See setup and update instructions](INSTALL.md).

Start a new chat. Try a read-only review in **Codex** with `$kitty-audit` or use `/kitty-audit` in **Claude Code** and **Antigravity**.

```text
$kitty-audit Where could someone get stuck on mobile checkout?
```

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
<summary><strong>Combine modules or limit the scope</strong></summary>

- `/kitty ux components audit settings` reviews the flow and controls together.
- `/kitty mobile only audit sign-in` limits the review to mobile issues.
- `$kitty audit -- Pro plan` treats “Pro” as part of the name.

`lite`, `pro`, and `max` are aliases for Paw, Purr, and Roar. With permission, Kitty can check isolated local previews using synthetic data. New dependencies require separate approval.

</details>

---

Made by [Tharidu Lakmal](https://www.tharidulakmal.com/) · [Skill instructions](skills/kitty/SKILL.md) · [Security](SECURITY.md)
