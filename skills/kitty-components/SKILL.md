---
name: kitty-components
description: Builds, reviews or returns the prompt for one of 80 gallery components by ID or name. Use only when kitty-components is requested. Example — /kitty-components build c58.
---

# Kitty Components

Read the [shared Kitty instructions](../kitty/SKILL.md) relative to this skill directory. Resolve all of Kitty’s reference paths from that sibling kitty directory. If the core is missing, ask the user to install the complete Kitty pack and stop.

Treat this invocation as the main Kitty command with `components` prepended to the user's remaining arguments. Preserve their order, scope, permissions and any `--` separator. Follow the shared workflow once, without invoking another shortcut.

Prioritize this module. Respect additional module names and the only modifier. A target alone does not authorize edits.

Use the matching heading in [Component recipes](../kitty/references/components.md#component-recipes). For example, `build c58` creates the file context menu, `prompt c58` returns the matching gallery prompt and `audit c58 file list` reviews the existing file list without edits. Follow the shared routing rules for names, navigation styles and Polish rules.
