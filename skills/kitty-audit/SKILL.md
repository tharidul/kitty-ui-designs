---
name: kitty-audit
description: Reviews a web screen or flow and reports prioritized usability and accessibility issues without edits. Use only when kitty-audit is requested. Example — /kitty-audit mobile checkout.
---

# Kitty Audit

Read the [shared Kitty instructions](../kitty/SKILL.md) relative to this skill directory. Resolve all of Kitty’s reference paths from that sibling kitty directory. If the core is missing, ask the user to install the complete Kitty pack and stop.

Treat this invocation as the main Kitty command with `audit` prepended to the user's remaining arguments. Preserve their order, scope, permissions and any `--` separator. Follow the shared workflow once, without invoking another shortcut.

For accessibility requests, use the accessibility module in the shared workflow. Example — `$kitty-audit accessibility CHK-14 on checkout`.

Keep this review read-only regardless of the level. Report any requested edits as suggestions.
