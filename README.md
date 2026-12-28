[![Kitty UI Designs — Explore 148 interactive patterns](assets/kitty.png)](https://tharidul.github.io/kitty-ui-designs/#library)

**Kitty helps your coding agent review, fix, and redesign web interfaces** using your existing framework and design system.

[Try the live patterns](https://tharidul.github.io/kitty-ui-designs/#library) · [Install](#install) · [Commands](#commands) · [Offline setup](INSTALL.md)

## Check accessibility

[Try four accessibility checks](https://tharidul.github.io/kitty-ui-designs/accessibility.html) for text contrast, button names, keyboard navigation and help. Run `$kitty-audit accessibility checkout` in Codex or `/kitty-audit accessibility checkout` in Claude Code or Antigravity. Replace checkout with your page. This review leaves files unchanged.

The [accessibility guide](skills/kitty/references/accessibility.md) keeps the original Pawlice Officer IDs. For example, try `$kitty-audit accessibility CHK-14 on checkout`.

For security, privacy, SEO, speed and legal checks, use [Pawlice Officer](https://github.com/tharidul/pawlice-officer).

## Styles & Themes

[Browse nine interactive themes](https://tharidul.github.io/kitty-ui-designs/?category=themes#library) or read the [theme guide](skills/kitty/references/themes.md). Each style uses the same Design sprint checklist. Open a theme, tick a task and switch styles without losing your selections. Copy the prompt for your chosen theme. Each prompt applies the palette, type and surface treatment to your own interface.

Try `$kitty themes apply Warm Pastel Glass to the contact drawer` or `/kitty themes use Dark Glassmorphism for the device panel`.

## Try a pattern

Search the [library](https://tharidul.github.io/kitty-ui-designs/#library) for **Gift card redemption**, **Input field states** or **Hick's law**. Switch between Before and After, then try the improved design. Copy the prompt from the card or open its title to read it first.

Copy a prompt from a card or its detail view to get the same instructions. Pattern prompts include a verification step. Theme prompts apply the chosen style while preserving your content and interactions.

Use the category filters and Previous or Next above or below the grid. The library shows up to 12 patterns per page.

<details>
<summary><strong>Browse all 148 patterns by category</strong></summary>

| Gallery | Count | Kitty reference | Patterns |
| --- | ---: | --- | --- |
| [UX laws](https://tharidul.github.io/kitty-ui-designs/?category=ux#library) | 24 | [Guide](skills/kitty/references/ux-laws.md) | Aesthetic-usability effect · Law of proximity · Von Restorff effect · Zeigarnik effect · Tesler's law · Law of Prägnanz · Serial position effect · Progressive disclosure · Law of common region · Goal-gradient effect · Law of similarity · Recognition over recall · Pareto principle · Occam's razor · Parkinson's law · Uniform connectedness · Paradox of the active user · Cognitive load · Default effect · Peak-end rule · Hick's law · Fitts's law · Miller's law · Jakob's law |
| [Components](https://tharidul.github.io/kitty-ui-designs/?category=components#library) | 31 | [Guide](skills/kitty/references/components.md) | Bottom sheet · Drawer · Modal dialog · Toast notification · Mega menu · Popover · Tooltip · Hamburger menu · Accordion with flipping chevron · Stepper · Segmented control · Toggle switch · Carousel · Range slider · Chips · Breadcrumbs · Skeleton screen · Pagination · Badges · Empty state · Input field states · Field width · Input and button alignment · Storage breakdown · Profile actions · Interactive data card · Device status · Currency converter · Gift card redemption · Transaction history · Story viewer |
| [Transitions](https://tharidul.github.io/kitty-ui-designs/?category=transitions#library) | 27 | [Guide](skills/kitty/references/transitions.md) | 3D tilt · Number pop-in · Text state swaps · Confetti burst · Gooey plus reveal · Icon swap · Success check · Avatar group hover · Card stack hover · Error state shake · Input clear with dissolve · Skeleton loader and reveal · Text reveal · Shimmer text · Organic shimmer · Dropdown menu morph · Toast open/close · Like button · Learn more hover · Checkbox check · Physics drag and drop · Hue rotation · Reasoning scroll · Stacking banners · Diagonal badge pop · Ease-out resize · Dot field reveal |
| [Animations](https://tharidul.github.io/kitty-ui-designs/?category=animations#library) | 10 | [Guide](skills/kitty/references/premium-animations.md) | Bending photo zoom · Blurred page slide · Rim glow button · Magnetic slider · Fast-exit modal · Staggered fade-in · Traveling tooltip · Dot matrix loaders · Gap-opening reorder · Gravity dissolve |
| [Motion](https://tharidul.github.io/kitty-ui-designs/?category=motion#library) | 20 | [Guide](skills/kitty/references/motion-effects.md) | Zoom through · Pop-in · Liquid transition · Count-up · Particles · Mask transition · Kinetic typography · Morphing icons · Parallax · Glitch · Burst · Shape transition · Typewriter · Motion trail · Flip · Liquid motion · Line draw · Overshoot toggle · Light sweep · Impact shake |
| [Mobile](https://tharidul.github.io/kitty-ui-designs/?category=mobile#library) | 10 | [Guide](skills/kitty/references/mobile-web.md) | 16px inputs · No tap highlight · Numeric inputmode · Hover media query · OTP autofill · Overscroll contain · Email input type · No double-tap zoom · Enter key hint · Scroll snap |
| [Polish](https://tharidul.github.io/kitty-ui-designs/?category=polish#library) | 17 | [Guide](skills/kitty/references/design-polish.md) | Fewer alignment lines · Meta tags + preview image · 24 fps or more · All shades the same hue · Buttons on one line · Eased gradients · Slashed zeros in code · Fade overlaps as a group · Highlights stick out · Use my design system · Keep the focus ring · Nothing scrolls sideways · No thin small text · Urgency in words · Full screens in svh · Tint shadows on color · Hang the quote marks |
| [Styles & Themes](https://tharidul.github.io/kitty-ui-designs/?category=themes#library) | 9 | [Guide](skills/kitty/references/themes.md) | Soft Glassmorphism · Frosted Minimalism · Warm Pastel Glass · Dark Glassmorphism · Monochrome Minimalism · Aurora Gradients · Immersive Glass · Soft Neumorphism · Rounded Blue Minimalism |

The Transitions guide also explains three variations already counted elsewhere. The flipping chevron belongs to Accordion in Components. Morphing icons and Overshoot toggle belong to Motion.

</details>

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
