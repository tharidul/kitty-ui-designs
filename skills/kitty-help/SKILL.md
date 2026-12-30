---
name: kitty-help
description: Explains Kitty commands, modules and improvement levels without inspecting the project. Use only when kitty-help is requested. Example — /kitty-help mobile.
---

# Kitty Help

Read the [shared Kitty instructions](../kitty/SKILL.md) relative to this skill directory. Resolve all of Kitty’s reference paths from that sibling kitty directory. If the core is missing, ask the user to install the complete Kitty pack and stop.

Treat this invocation as the main Kitty command with `help` prepended to the user's remaining arguments. Preserve their order, scope, permissions and any `--` separator. Follow the shared workflow once, without invoking another shortcut.

Show the ten shortcuts kitty-ux, kitty-components, kitty-transitions, kitty-animations, kitty-motion, kitty-mobile, kitty-polish, kitty-audit, kitty-redesign and kitty-help with the host prefix. Explain the equivalent main command, levels, aliases and two examples. For component help show `build c58`, `prompt c58` and `audit c58 file list` with the host’s kitty-components prefix. Explain that prompt returns text only and audit is read-only. For gallery help, show `kitty-polish prompt q1` for text only and `kitty-polish apply q1 checkout` for an existing target, with the host prefix. Use `kitty themes` for visual styles. Stop after help without inspecting the project or loading design references.
