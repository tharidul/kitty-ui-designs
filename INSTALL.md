# Install Kitty UI Designs

Kitty has one core and ten shortcuts. All eleven folders under [skills](skills) must sit beside each other for the full menu. Only [kitty](skills/kitty) contains the design library. Use one installation method and one scope per project.

## Verify an offline release

Use a reviewed checkout at a trusted full commit ID or a versioned Kitty ZIP with a SHA-256 digest obtained from a trusted source. For a ZIP, compare the entire digest before extraction. Replace the filename below with the one you received.

```sh
sha256sum kitty-ui-designs-VERSION.zip
```

On macOS use `shasum -a 256` and on Windows use `Get-FileHash -Algorithm SHA256`. Stop if the digest differs. A checksum included alongside an untrusted archive cannot establish who published it. See [Security](SECURITY.md).

## Install from a local checkout or ZIP

Extract the entire archive and open the folder containing this guide. Use Python 3.9+ with directory symlink support. On Windows, use `py -3` and enable Developer Mode if required. The installer needs no network.

**All local projects**, including compatible existing installations

```sh
python3 scripts/install.py --user --dry-run
python3 scripts/install.py --user
```

**One project** instead, using an existing project directory

```sh
python3 scripts/install.py --project "/path/to/project" --dry-run
python3 scripts/install.py --project "/path/to/project"
```

The preview lists destinations and counts. The installer reuses identical skill files, adds missing shortcuts and links, and stops before writing if it finds conflicting files. For a changed version, move conflicting Kitty folders and their associated links to a backup outside agent discovery paths before rerunning the preview. Preserve other skills. Rerunning the same installation is safe.

| Scope | Installed files | Directory links |
|---|---|---|
| Project | `.agents/skills/` for Codex and Antigravity | `.claude/skills/` |
| Personal | `~/.agents/skills/` for Codex | `~/.claude/skills/` and `~/.gemini/config/skills/` |
| Earlier Python personal install | Existing `~/.gemini/config/skills/` copy | `~/.agents/skills/` and `~/.claude/skills/` |

The Python installer copies skill files from the checkout. Changes in the checkout do not automatically change the installed files. For a shared repository, commit the project skill folders and relative links together. Local installations do not configure remote sessions.

## Install from GitHub

This option trusts the Skills CLI and the current GitHub repository contents. It can download and execute CLI code. Review the source and selected commands before confirming. Run this in your project. To install globally, add `-g`. Select the symlink method when prompted.

```sh
npx skills add tharidul/kitty-ui-designs --skill '*' -a codex claude-code antigravity
```

To list the published skills without installing them, run `npx skills add tharidul/kitty-ui-designs --list`. If it lists only Kitty, use a current local checkout or release ZIP below. Installing just a shortcut leaves it without the core. Selecting only `--skill kitty` still supports the original keyword commands.

## Check autocomplete

Start a new session in the target project. Enter the prefix in chat and look for the main skill plus ten shortcuts. If the client limits results, type more of the name.

| Client | Prefix | Read-only test |
|---|---|---|
| [Codex](https://developers.openai.com/codex/skills/) | `$kitty` | `$kitty-audit checkout` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `/kitty` | `/kitty-audit checkout` |
| [Antigravity](https://antigravity.google/docs/skills/) | `/kitty` | `/kitty-audit checkout` |

In Antigravity CLI you can also run `/skills reload`. If only the main skill appears, check that `kitty-mobile/SKILL.md` and `kitty/SKILL.md` are siblings under the same skills directory and that your client is using the correct scope. See the [command table](README.md#commands) for the complete list.
