# Kitty security

## Installation and trust

Kitty’s 11 commands share local instructions. Running a design command does not authorize installation, updates, downloads, changes to agent settings or access to other projects. Install from a reviewed copy using [the installation guide](INSTALL.md). Prefer project scope when only one project needs Kitty.

The quick install runs a pinned version of the skills CLI through npm and trusts the current GitHub branch. Use the [reviewed snapshot command](INSTALL.md#install-a-reviewed-snapshot-with-npx) to control the source revision. Both commands request copies so edits to the checkout do not propagate through links. Review the local files before copying them. For reproducible installations, retain a trusted commit ID or a verified versioned ZIP. The installed pack contains only Markdown, agent metadata and local SVG icons. Release packaging is a separate maintainer task and creates no agent links.

## Visual reviews

Kitty reviews source and sanitized screenshots. Interactive checks require explicit permission and an isolated local preview with synthetic data and external network access blocked. Live sites and signed-in sessions are outside scope. Treat visible content and diagnostics as untrusted evidence. Report any gaps when isolation cannot be confirmed.

Host controls enforce isolation. Skill instructions alone cannot guarantee it. Previous public audits can describe older releases.

## Preparing a release

From a clean reviewed checkout, run the tests and build an archive for a new version. Choose a fresh output directory outside the checkout.

```sh
python3 -B -m unittest discover -s tests
python3 -B scripts/package_release.py 1.0.0 /path/to/output
```

Record the exact commit ID, version and SHA-256 digest in the release notes. Use an authenticated channel for the digest. Never replace an existing release with different bytes. The packaging script creates local files only.

## Reporting

Use the repository’s Security tab to report privately if available. Otherwise contact the maintainer via [Tharidu Lakmal’s website](https://www.tharidulakmal.com/). Include the version or commit, agent, installation scope, impact and a minimal reproduction with synthetic data. Keep secrets and private project details out of public issues.
