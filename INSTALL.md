# Install Kitty UI Designs

Kitty has one core and ten shortcuts. All eleven folders under [skills](skills) must sit beside each other for the full menu. Only [kitty](skills/kitty) contains the design library. Use one installation method and one scope per project.

## Install from GitHub

Run this in your project after the multi-skill version is published. To install globally, add `-g`. Select the symlink method when prompted.

```sh
npx skills add tharidul/kitty-ui-designs --skill '*' -a codex claude-code antigravity
```

To inspect the published version without installing it, run `npx skills add tharidul/kitty-ui-designs --list`. If it lists only Kitty, use a current local checkout or release ZIP below. Installing just a shortcut leaves it without the core. Selecting only `--skill kitty` still supports the original keyword commands.

## Install from a local checkout or ZIP

Extract the entire archive and open the folder containing this guide. Use Python 3.9+ with directory symlink support. On Windows, use `py -3` and enable Developer Mode if required. The installer needs no network.

**All local projects**, including an upgrade from the original global Kitty installation

```sh
python3 scripts/install.py --user --dry-run
python3 scripts/install.py --user
```

**One project** instead, using an existing project directory

```sh
python3 scripts/install.py --project "/path/to/project" --dry-run
python3 scripts/install.py --project "/path/to/project"
```

The preview lists destinations and counts. The installer reuses identical skill files, adds missing shortcuts and links, and stops before writing if it finds conflicting files. Back up local changes before replacing a conflicting folder. Rerunning the same installation is safe.

| Scope | Installed files | Directory links |
|---|---|---|
| Project | `.agents/skills/` for Codex and Antigravity | `.claude/skills/` |
| Personal | `~/.agents/skills/` for Codex | `~/.claude/skills/` and `~/.gemini/config/skills/` |
| Earlier Python personal install | Existing `~/.gemini/config/skills/` copy | `~/.agents/skills/` and `~/.claude/skills/` |

The Python installer copies skill files from the checkout. Changes in the checkout do not automatically change the installed files. For a shared repository, commit the project skill folders and relative links together. Local installations do not configure remote sessions.

## Check autocomplete

Start a new session in the target project. Enter the prefix in chat and look for the main skill plus ten shortcuts. If the client limits results, type more of the name.

| Client | Prefix | Read-only test |
|---|---|---|
| [Codex](https://developers.openai.com/codex/skills/) | `$kitty` | `$kitty-audit checkout` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `/kitty` | `/kitty-audit checkout` |
| [Antigravity](https://antigravity.google/docs/skills/) | `/kitty` | `/kitty-audit checkout` |

In Antigravity CLI you can also run `/skills reload`. If only the main skill appears, check that `kitty-mobile/SKILL.md` and `kitty/SKILL.md` are siblings under the same skills directory and that your client is using the correct scope. See the [command table](README.md#commands) for the complete list.
