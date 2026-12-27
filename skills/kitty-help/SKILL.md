---
name: kitty-help
description: Show Kitty commands, scope levels and examples. Use when explicitly invoking kitty-help with Kitty UI Designs.
---

# Kitty Help

Read the [shared Kitty instructions](../kitty/SKILL.md) relative to this skill directory. Resolve all of Kitty’s reference paths from that sibling kitty directory. If the core is missing, ask the user to install the complete Kitty pack and stop.

Treat this invocation as the main Kitty command with `help` prepended to the user's remaining arguments. Preserve their order, scope, permissions and any `--` separator. Follow the shared workflow once, without invoking another shortcut.

Show the ten shortcuts kitty-ux, kitty-components, kitty-transitions, kitty-animations, kitty-motion, kitty-mobile, kitty-polish, kitty-audit, kitty-redesign and kitty-help with the host prefix. Explain the equivalent main command, levels, aliases and two examples. Stop after help without inspecting the project or loading design references.
