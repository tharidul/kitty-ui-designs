# Set up Kitty UI Designs

Run this once in your terminal if you trust the current contents of [Kitty’s GitHub repository](https://github.com/tharidul/kitty-ui-designs). It requires Node.js and npm.

```sh
npx skills@1.12.2 add tharidul/kitty-ui-designs --skill "*" --copy
```

The CLI version is pinned. It copies all 11 skills from the current default branch, which can change. Choose your agent and installation scope when prompted. Review the destination before confirming. Start a new chat and try `$kitty-help` in Codex or `/kitty-help` in Claude Code and Antigravity.

## Verify an offline release

Use a reviewed checkout at a trusted full commit ID or a versioned Kitty ZIP with a SHA-256 digest obtained from a trusted source. For a ZIP, compare the entire digest before extraction. Replace the filename below with the one you received.

```sh
sha256sum kitty-ui-designs-VERSION.zip
```

On macOS use `shasum -a 256` and on Windows use `Get-FileHash -Algorithm SHA256`. Stop if the digest differs. A checksum included alongside an untrusted archive cannot establish who published it. See [Security](SECURITY.md).

Open the extracted `index.html` locally to see the gallery for that skill version. Keep the gallery and skills from the same archive. The installed skills work without Node or the catalog sources. See [maintenance](MAINTENANCE.md) to verify the generated files.

## Install a reviewed snapshot with npx

From your target project, replace the path below with the absolute path to the verified copy. This uses local skill files and can still download the CLI from npm. For a fully offline install, skip this command and copy the folders manually.

```sh
npx skills@1.12.2 add "/path/to/kitty-ui-designs/skills" --skill "*" --copy
```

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

Keep `kitty/references/catalog.md` with the skill for category and variant lookup. Try `$kitty explain p12` to check that Floating pill resolves under Components → Navigation → Bottom navigation.

For the four accessibility checks, make sure the updated `kitty/references/accessibility.md` is installed. Try `$kitty-audit accessibility checkout` in Codex or `/kitty-audit accessibility checkout` in Claude Code or Antigravity.

Start a new session in the target project. Enter the prefix in chat and look for the main skill plus ten shortcuts. If the client limits results, type more of the name.

| Client | Prefix | Read-only test |
|---|---|---|
| [Codex](https://developers.openai.com/codex/skills/) | `$kitty` | `$kitty-audit checkout` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `/kitty` | `/kitty-audit checkout` |
| [Antigravity](https://antigravity.google/docs/skills/) | `/kitty` | `/kitty-audit checkout` |

In Antigravity CLI you can also run `/skills reload`. If only the main skill appears, check that `kitty-mobile/SKILL.md` and `kitty/SKILL.md` are siblings under the same skills directory and that your client is using the correct scope. See the [command table](README.md#commands) for the complete list.
