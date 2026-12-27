# Kitty UI Designs

Extract the ZIP. From the directory containing the extracted `kitty` folder, choose one scope. The installer uses Python 3.9+ and directory symlinks. It installs no packages and needs no network. On Windows use `py -3` in place of `python3` and enable Developer Mode if directory symlinks are blocked.

## One project

Replace the example path with your existing project root. Use `.` if you already extracted the archive in the project root.

```sh
python3 kitty/scripts/install.py --project "/path/to/project"
```

Codex and Antigravity read the installed copy at `.agents/skills/kitty/`. Claude Code uses a relative link at `.claude/skills/kitty`. For a shared repository, commit the installed folder and the link together and use a checkout that preserves symlinks.

## All local projects

```sh
python3 kitty/scripts/install.py --user
```

Antigravity reads the installed copy at `~/.gemini/config/skills/kitty/`. Codex and Claude Code use relative links at `~/.agents/skills/kitty` and `~/.claude/skills/kitty`. Use only one scope to avoid duplicate entries. Local installs do not configure remote sessions.

## Check the installation

Append `--dry-run` to either command to preview paths. Rerunning an identical installation is safe. A different Kitty folder or an unrelated link stops installation. To update, back up the installed folder, move it aside and run the new installer with the same scope. Existing links to that path can stay. The extracted folder is only the installer source. Edit the installed copy to change all three agents together.

Start a new session in the target project. Select Kitty from the skill or slash menu and try the help command in chat.

| Agent | Help | Example |
|---|---|---|
| [Codex](https://developers.openai.com/codex/skills/) | `$kitty help` | `$kitty ux components only audit checkout` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `/kitty help` | `/kitty mobile only fix the sign-in keyboard` |
| [Google Antigravity](https://antigravity.google/docs/skills/) | `/kitty help` | `/kitty polish paw checkout` |

Kitty interprets the words after its name. Only Kitty appears in the host menu. You can also use natural language or prefix each argument with a slash.

- Choose one or more of `ux`, `components`, `transitions`, `animations`, `motion`, `mobile`, `polish`. Add `only` to exclude supporting modules.
- Use `audit` for read-only feedback or `redesign` to request a change. Choose Paw (Light Polish), Purr (Design Enhancement) or Roar (Full Transformation). The aliases `lite`, `pro` and `max` still work, respectively. For example, `/kitty redesign roar signup`.
- Use `--` before ambiguous task text. Browser inspection and new dependencies still need permission.
