# 🐱 Kitty UI Designs

Created by [Tharidu Lakmal](https://www.tharidulakmal.com/)

**One web design skill for Codex, Claude Code and Google Antigravity.** Kitty helps your coding agent review a screen, fix a specific interaction or redesign a flow using your existing framework and design system.

Start with a question about a real screen. For example, try this in Codex.

```text
$kitty audit the mobile checkout. Where could a customer get stuck?
```

Kitty points to the relevant files or controls, explains the impact and suggests fixes in priority order. An audit leaves your files unchanged.

[Install](#install) · [Commands](#commands) · [Seven modules](#seven-modules) · [Improvement levels](#improvement-levels) · [Verification](#verification)

## Install

From your project directory, run the [Skills CLI](https://skills.sh/docs/cli) and select your coding agent when prompted.

```sh
npx skills add tharidul/kitty-ui-designs --skill kitty
```

To share one local copy across all three agents, you can use the [Python installer](INSTALL.md) instead. From the root of a cloned repository, preview the destination paths first.

```sh
python3 scripts/install.py --project "/path/to/your/web-project" --dry-run
```

Remove `--dry-run` to install. Choose one installation method to avoid duplicate entries.

Start a new session in your web project. Type the following commands **in your agent’s chat**.

| Agent | Show commands | Try a read-only review |
|---|---|---|
| [Codex](https://developers.openai.com/codex/skills/) | `$kitty help` | `$kitty audit checkout` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `/kitty help` | `/kitty audit checkout` |
| [Google Antigravity](https://antigravity.google/docs/skills/) | `/kitty help` | `/kitty audit checkout` |

## Commands

Only Kitty appears in the skill menu. The words after its name tell Kitty which parts of the task to focus on. Use `$kitty` in Codex and `/kitty` in Claude Code or Antigravity.

| What you want | Example | What happens |
|---|---|---|
| See available commands | `/kitty help` | Shows usage without inspecting the project. |
| Let Kitty choose modules | `/kitty improve the signup flow` | Inspects the flow and offers a choice of changes before editing. |
| Review without edits | `/kitty audit roar checkout` | Reviews the flow in depth. Even a Roar audit stays read-only. |
| Fix a specific issue | `/kitty mobile fix the keyboard on the email field` | Makes the focused change and checks the result. |
| Combine modules | `/kitty ux components audit settings` | Reviews the layout and choice of controls together. |
| Restrict modules | `/kitty mobile only audit sign-in` | Reads only the mobile reference. Shared accessibility rules still apply. |
| Choose a scope | `/kitty polish paw pricing page` | Refines the visual details while preserving layout and behavior. |
| Redesign a flow | `/kitty redesign roar signup` | Allows structural changes within signup. |

Put keywords before the task. If the task starts with a word that could be a command, use `--` to separate them. For example, `$kitty audit -- Pro plan pricing card` treats “Pro” as part of the product name.

## Seven modules

Kitty selects from **117 patterns and checks**. Name a module to prioritize it, or add `only` to restrict the selection. Each link opens the full reference.

| Keyword | Focus | Entries |
|---|---|---:|
| [`ux`](references/ux-laws.md) | Form friction, hierarchy, grouping and defaults | 20 |
| [`components`](references/components.md) | Controls, navigation, overlays and feedback | 20 |
| [`transitions`](references/transitions.md) | State changes, validation and loading feedback | 20 |
| [`animations`](references/premium-animations.md) | Modal exits, media zoom and reorder previews | 10 |
| [`motion`](references/motion-effects.md) | Page transitions, interactive surfaces and data reveals | 20 |
| [`mobile`](references/mobile-web.md) | Touch targets, virtual keyboards, autofill and scrolling | 10 |
| [`polish`](references/design-polish.md) | Alignment, typography, color, focus and layout stability | 17 |

### How Kitty combines recommendations

Suppose a sign-in form blocks pasting a code, lacks autofill and zooms when the field receives focus. The UX and mobile modules both identify the code-entry problem. Kitty combines their advice into one fix for paste and autofill, then reports focus zoom separately so you can address it independently.

When two effects compete for the same moment, Kitty chooses one. A like button can use a brief pop with sparks. A separate confetti burst would repeat the feedback.

## Improvement levels

For a broad request like “improve checkout,” Kitty explains what each level would change on your screen and waits for your choice. You can also select a level up front or ask for a custom combination.

| Level | Alias | Example checkout changes | What stays intact |
|---|---|---|---|
| **Paw — Light Polish** | `lite` | Align labels and even out spacing | Layout, field order and behavior |
| **Purr — Design Enhancement** | `pro` | Group shipping fields and add inline error recovery | Single-page checkout and payment logic |
| **Roar — Full Transformation** | `max` | Split delivery and payment into steps with a persistent summary | Prices, required disclosures and payment contract |

Use the short name in chat. For example, `/kitty redesign purr checkout` and `/kitty redesign pro checkout` request the same changes. In Codex, use `$kitty redesign purr checkout`.

Accessibility applies at every level. A specific fix can proceed directly without a level selection.

## Verification

Kitty uses the project’s existing tools and native browser features first. It asks before adding dependencies or using a browser, DevTools or an equivalent visual inspection tool unless you already granted permission for that work.

After an edit, Kitty runs available code checks. With permission and suitable tools, it also checks the affected flow at desktop and mobile widths, including keyboard focus, touch behavior, overflow and reduced motion. It reports what passed, what failed and what remains unverified, distinguishing emulation from physical device testing.

Read the [full skill instructions](SKILL.md) for routing, permissions and verification behavior.

## License

No license has been selected for this repository.
