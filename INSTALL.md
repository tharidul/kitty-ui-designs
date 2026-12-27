# Set up Kitty UI Designs

Use a reviewed local copy of the pack. Kitty ships no installer.

## Verify an offline release

Use a reviewed checkout at a trusted full commit ID or a versioned Kitty ZIP with a SHA-256 digest obtained from a trusted source. For a ZIP, compare the entire digest before extraction. Replace the filename below with the one you received.

```sh
sha256sum kitty-ui-designs-VERSION.zip
```

On macOS use `shasum -a 256` and on Windows use `Get-FileHash -Algorithm SHA256`. Stop if the digest differs. A checksum included alongside an untrusted archive cannot establish who published it. See [Security](SECURITY.md).

## Choose a scope

Copy the 11 folders **inside** `skills/` into the destination for your agent. Use a project folder for one workspace or a personal folder for all projects. The tilde represents your home directory.

| Agent | Project | Personal |
|---|---|---|
| Codex | `.agents/skills/` | `~/.agents/skills/` |
| Claude Code | `.claude/skills/` | `~/.claude/skills/` |
| Antigravity | `.agents/skills/` | `~/.gemini/config/skills/` |

Create the destination if needed. The result should include `kitty/SKILL.md` and `kitty-help/SKILL.md` side by side under that destination. Copy the other nine shortcuts too. Keep `references/` inside `kitty/`. Agents using the same destination share one copy. Skip the repository’s docs, scripts and demo.

## Claude Code argument hints

The shared folders work directly in Claude Code. For native suggestions such as `/kitty-redesign [paw|purr|roar] [screen or flow]`, run this from the repository root with Python 3. Choose a fresh output directory and replace the example version with your release version.

```sh
python3 -B scripts/package_release.py 1.0.0 ../kitty-releases --claude-code
```

Extract the resulting `kitty-ui-designs-1.0.0-claude-code.zip`. Copy its 11 folders from `skills/` into the Claude Code destination above. Use this copy in place of the standard Claude Code install. If your existing install uses links shared with other agents, keep those links intact and use the standard descriptions instead.

The script adds [Claude Code’s argument-hint field](https://code.claude.com/docs/en/skills) to the archived skills only. It leaves the source files and agent settings alone. For updates, rebuild from the latest shared source. Use the standard folders for Codex, Antigravity and tools that require portable skill metadata.

## Update an existing copy

If a package manager installed Kitty, use its update workflow after reviewing the new revision. For a manual install, back up only the Kitty folders outside the discovery directory, then replace them together. If an earlier setup used links, locate and update the shared source once. Leave other skills and existing links intact. Restart the agent and check the command list.

## Check autocomplete

Start a new session in the target project. Enter the prefix in chat and look for the main skill plus ten shortcuts. If the client limits results, type more of the name.

| Client | Prefix | Read-only test |
|---|---|---|
| [Codex](https://developers.openai.com/codex/skills/) | `$kitty` | `$kitty-audit checkout` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `/kitty` | `/kitty-audit checkout` |
| [Antigravity](https://antigravity.google/docs/skills/) | `/kitty` | `/kitty-audit checkout` |

In Antigravity CLI you can also run `/skills reload`. If only the main skill appears, check that `kitty-mobile/SKILL.md` and `kitty/SKILL.md` are siblings under the same skills directory and that your client is using the correct scope. See the [command table](README.md#commands) for the complete list.
