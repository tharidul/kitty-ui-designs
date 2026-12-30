[![Kitty UI Designs — Explore 208 interactive patterns](assets/kitty.png)](https://tharidul.github.io/kitty-ui-designs/#library)

**Kitty helps your coding agent review, fix, and redesign web interfaces** using your existing framework and design system.

[Try the live patterns](https://tharidul.github.io/kitty-ui-designs/#library) · [Install](#install) · [Commands](#commands) · [Offline setup](INSTALL.md)

## Check accessibility

[Try four accessibility checks](https://tharidul.github.io/kitty-ui-designs/accessibility.html) for text contrast, button names, keyboard navigation and help. Run `$kitty-audit accessibility checkout` in Codex or `/kitty-audit accessibility checkout` in Claude Code or Antigravity. Replace checkout with your page. This review leaves files unchanged.

The [accessibility guide](skills/kitty/references/accessibility.md) keeps the original Pawlice Officer IDs. For example, try `$kitty-audit accessibility CHK-14 on checkout`.

For security, privacy, SEO, speed and legal checks, use [Pawlice Officer](https://github.com/tharidul/pawlice-officer).

## Themes

[Browse nine interactive themes](https://tharidul.github.io/kitty-ui-designs/?category=themes#library) or read the [theme guide](skills/kitty/references/themes.md). Each style uses the same Design sprint checklist. Open a theme, tick a task and switch styles without losing your selections. Copy the prompt for your chosen theme. Each prompt applies the palette, type and surface treatment to your own interface.

Try `$kitty themes apply Warm Pastel Glass to the contact drawer` or `/kitty themes use Dark Glassmorphism for the device panel`.

## Try a pattern

Search the [library](https://tharidul.github.io/kitty-ui-designs/#library) for **Gift card redemption**, **Input field states** or **Hick's law**. Switch between Before and After, then try the improved design. Copy the prompt from the card or open its title to read it first.

Copy a prompt from a card or its detail view, or use `$kitty prompt <ID>` to get the same instructions without editing files.

| Category | What Kitty does | Example |
| --- | --- | --- |
| UX Laws | Apply a principle to friction in an existing flow | `$kitty-ux apply u2 checkout` |
| Components | Build one reusable, interactive component | `$kitty-components build c58` |
| Motion | Animate the target’s actual state change | `$kitty-motion apply m18 settings switch` |
| Polish | Fix the specific issue in the current UI | `$kitty-polish apply q1 checkout` |
| Themes | Restyle existing surfaces without changing behavior | `$kitty themes apply s2 dashboard` |

Use `$kitty-polish prompt q1` for the alignment instructions alone. Use `$kitty-polish audit q1 checkout` for a read-only check.

Every prompt and Kitty implementation command prioritizes applicable project instructions such as `AGENTS.md`, then design guidance such as `DESIGN.md` and theme tokens, then existing components and global styles (`globals.css` or `global.css`). Example styling fills gaps. Pattern prompts include a verification step. Theme prompts apply the chosen style while preserving your content and interactions.

## Browse the library

Each of the 208 patterns has its own card, preview, bookmark and copy button. Choose a category to reveal its subcategories. On smaller screens, choose a subcategory from the dropdown. The URL keeps the category, subcategory and page when you refresh or share a link. Search by title, family, ID or tag. Favorites are local to the browser.

<!-- catalog -->
| Category | Patterns | Subcategories |
| --- | ---: | --- |
| [UX Laws](https://tharidul.github.io/kitty-ui-designs/?category=ux#library) | 24 | [Cognitive psychology](https://tharidul.github.io/kitty-ui-designs/?category=ux&section=cognitive-psychology#library) · [User behavior](https://tharidul.github.io/kitty-ui-designs/?category=ux&section=user-behavior#library) · [Decision making](https://tharidul.github.io/kitty-ui-designs/?category=ux&section=decision-making#library) · [Usability laws](https://tharidul.github.io/kitty-ui-designs/?category=ux&section=usability-laws#library) |
| [Components](https://tharidul.github.io/kitty-ui-designs/?category=components#library) | 80 | [Buttons & Actions](https://tharidul.github.io/kitty-ui-designs/?category=components&section=buttons-actions#library) · [Forms & Inputs](https://tharidul.github.io/kitty-ui-designs/?category=components&section=forms-inputs#library) · [Selection](https://tharidul.github.io/kitty-ui-designs/?category=components&section=selection#library) · [Navigation](https://tharidul.github.io/kitty-ui-designs/?category=components&section=navigation#library) · [Feedback & Status](https://tharidul.github.io/kitty-ui-designs/?category=components&section=feedback-status#library) · [Overlays & Dialogs](https://tharidul.github.io/kitty-ui-designs/?category=components&section=overlays-dialogs#library) · [Data Display](https://tharidul.github.io/kitty-ui-designs/?category=components&section=data-display#library) · [Pickers](https://tharidul.github.io/kitty-ui-designs/?category=components&section=pickers#library) · [Cards & Content](https://tharidul.github.io/kitty-ui-designs/?category=components&section=cards-content#library) · [Layout](https://tharidul.github.io/kitty-ui-designs/?category=components&section=layout#library) · [Commerce](https://tharidul.github.io/kitty-ui-designs/?category=components&section=commerce#library) |
| [Motion](https://tharidul.github.io/kitty-ui-designs/?category=motion#library) | 66 | [Microinteractions](https://tharidul.github.io/kitty-ui-designs/?category=motion&section=microinteractions#library) · [State Transitions](https://tharidul.github.io/kitty-ui-designs/?category=motion&section=state-transitions#library) · [Entrance & Exit](https://tharidul.github.io/kitty-ui-designs/?category=motion&section=entrance-exit#library) · [Loading & Progress](https://tharidul.github.io/kitty-ui-designs/?category=motion&section=loading-progress#library) · [Text & Numbers](https://tharidul.github.io/kitty-ui-designs/?category=motion&section=text-numbers#library) · [Gestures & Physics](https://tharidul.github.io/kitty-ui-designs/?category=motion&section=gestures-physics#library) · [Celebrations & Reactions](https://tharidul.github.io/kitty-ui-designs/?category=motion&section=celebrations-reactions#library) · [Visual Effects](https://tharidul.github.io/kitty-ui-designs/?category=motion&section=visual-effects#library) |
| [Polish](https://tharidul.github.io/kitty-ui-designs/?category=polish#library) | 29 | [Typography](https://tharidul.github.io/kitty-ui-designs/?category=polish&section=typography#library) · [Colors & Contrast](https://tharidul.github.io/kitty-ui-designs/?category=polish&section=colors-contrast#library) · [Spacing & Layout](https://tharidul.github.io/kitty-ui-designs/?category=polish&section=spacing-layout#library) · [Forms & Inputs](https://tharidul.github.io/kitty-ui-designs/?category=polish&section=forms-inputs#library) · [Touch & Scrolling](https://tharidul.github.io/kitty-ui-designs/?category=polish&section=touch-scrolling#library) · [Responsive Design](https://tharidul.github.io/kitty-ui-designs/?category=polish&section=responsive-design#library) · [Accessibility](https://tharidul.github.io/kitty-ui-designs/?category=polish&section=accessibility#library) · [Performance & Polish](https://tharidul.github.io/kitty-ui-designs/?category=polish&section=performance-polish#library) |
| [Themes](https://tharidul.github.io/kitty-ui-designs/?category=themes#library) | 9 | [Minimal](https://tharidul.github.io/kitty-ui-designs/?category=themes&section=minimal#library) · [Glassmorphism](https://tharidul.github.io/kitty-ui-designs/?category=themes&section=glassmorphism#library) · [Dark](https://tharidul.github.io/kitty-ui-designs/?category=themes&section=dark#library) · [Soft & Pastel](https://tharidul.github.io/kitty-ui-designs/?category=themes&section=soft-pastel#library) · [Gradients](https://tharidul.github.io/kitty-ui-designs/?category=themes&section=gradients#library) · [Neumorphism](https://tharidul.github.io/kitty-ui-designs/?category=themes&section=neumorphism#library) |
<!-- /catalog -->

Choose **Components → Bottom navigation → Floating pill** or search for `p12`. Search for `mobile` across categories. Keyboard and input patterns live in **Components**, and touch and scrolling patterns live in **Polish**. The [skill catalog](skills/kitty/references/catalog.md) lists every variant and its implementation guide.

Each [pattern record](catalog/patterns) drives its preview data, copied prompt and skill instructions. Select a component title to open its guidance and copy its name. The Copy button on the card copies the full prompt. Where available, expand **Usage example** to try the control in context. The copied prompt keeps the reusable control separate.

Edit a record or [shared rule](catalog/rules.json), then run `python3 scripts/catalog.py`. Follow the [maintenance and review checklist](MAINTENANCE.md) before packaging either edition.

## Install

Run this once in your terminal if you trust the current contents of [Kitty’s GitHub repository](https://github.com/tharidul/kitty-ui-designs). It requires Node.js and npm.

```sh
npx skills@1.12.2 add tharidul/kitty-ui-designs --skill "*" --copy
```

The CLI version is pinned. It copies all 11 skills from the current default branch, which can change. Choose your agent and installation scope when prompted. For manual installation, follow the [offline guide](INSTALL.md#verify-an-offline-release).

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
<summary><strong>Browse all 11 commands and eight design guides plus accessibility</strong></summary>

| Codex | Claude Code & Antigravity | Use for |
| --- | --- | --- |
| `$kitty` | `/kitty` | Automatic module selection |
| `$kitty-audit` | `/kitty-audit` | Read-only reviews, including [accessibility](skills/kitty/references/accessibility.md) |
| `$kitty-redesign` | `/kitty-redesign` | Screen and flow redesigns |
| `$kitty-ux` | `/kitty-ux` | [Forms and user flows](skills/kitty/references/ux-laws.md) |
| `$kitty-components` | `/kitty-components` | [Build, audit or get a component prompt by ID or name](skills/kitty/references/components.md) |
| `$kitty-transitions` | `/kitty-transitions` | [State changes and feedback](skills/kitty/references/transitions.md) |
| `$kitty-animations` | `/kitty-animations` | [Modal exits and media zoom](skills/kitty/references/premium-animations.md) |
| `$kitty-motion` | `/kitty-motion` | [Page and chart effects](skills/kitty/references/motion-effects.md) |
| `$kitty-mobile` | `/kitty-mobile` | [Touch, scrolling, and keyboards](skills/kitty/references/mobile-web.md) |
| `$kitty-polish` | `/kitty-polish` | [Color, type, and alignment](skills/kitty/references/design-polish.md) |
| `$kitty-help` | `/kitty-help` | Syntax and examples |

</details>

<details>
<summary><strong>Use a gallery component</strong></summary>

Open a component and expand **Use with Kitty**. Paste the command into your assistant. Use `$` for Codex or `/` for Claude Code and Antigravity.

- `$kitty-components fix the primary button here` repairs the current button in place. Kitty consults relevant guidance as needed and may suggest one related improvement. Use `$kitty-components only fix the primary button here` to stay within Components and skip suggestions.
- `$kitty-components build c58` returns a working file context menu. Add a target to integrate it into a specific screen.
- `/kitty-components prompt c58` returns just the website prompt.
- `$kitty-components audit c58 file list` checks an existing implementation without edits.
- `/kitty components build p14` builds bottom navigation with a center action menu.

All 80 [component recipes](skills/kitty/references/components.md#component-recipes) support these tasks. Titles also work. Use an ID to select a specific style.

</details>

<details>
<summary><strong>Ask for a transition by name</strong></summary>

- `$kitty-transitions Add squash and stretch to the night light toggle. Keep the track still.`
- `$kitty Give the notifications toggle a slight overshoot.`
- `/kitty-transitions Add a diagonal badge pop. Keep the bell still.`
- `/kitty Add a dot field reveal while the cover photo loads.`

Search for `named effects` in the [pattern library](https://tharidul.github.io/kitty-ui-designs/#library) to try all 19. [Read the guide](skills/kitty/references/transitions.md#named-effects), including drag physics, icon morphs and stacking banners.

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
