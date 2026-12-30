---
name: kitty-components
description: Fixes, builds, reviews or returns the prompt for one of 80 gallery components by ID or name. Use only when kitty-components is requested. Example — /kitty-components build c58.
---

# Kitty Components

Read the [shared Kitty instructions](../kitty/SKILL.md) relative to this skill directory. Resolve all of Kitty’s reference paths from that sibling kitty directory. If the core is missing, ask the user to install the complete Kitty pack and stop.

Treat this invocation as the main Kitty command with `components` prepended to the user's remaining arguments. Preserve their order, scope, permissions and any `--` separator. Follow the shared workflow once, without invoking another shortcut.

Read just the matching [component recipe](../kitty/references/components.md#component-recipes). A target alone does not authorize edits. Respect the only modifier and additional named modules.

For “fix the primary button here”, resolve c32 and inspect the existing control. Keep its label, handler and project styling. Fix the observed issue. Leave Publish, the plane icon and success timer in the demo unless requested. If “here” is ambiguous, ask which button.

Use the shared routing rules. Look up a supporting row only when needed. Examples include competing primary actions (UX u3), a small target (UX u22), a jumping label (Transitions t3), a slow modal exit (Animations a5) or a requested vector morph (Motion m8). Fix layout shifts with stable dimensions first. Skip decorative effects.
