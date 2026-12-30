# Maintaining Kitty

A visitor should recognize the control, try it, and get that same behavior from either Copy or the skill. A usage example can show a whole workflow. The component must work without that workflow.

## Edit a pattern

1. Open `catalog/patterns/<id>.json`. Keep the filename, key and renderer ID stable. They connect bookmarks, command lookups and the interactive demo. Use `category`, `group`, `family` and `order` for gallery placement. The original `section` identifies the skill topic. The numeric `i` selects its visual family.
2. Put the core behavior in `instructions` or reference an existing field in `info` with `instructionField`. Use exactly one. Record the interaction check, keyboard behavior and relevant states. Include layout for components. Set `panel` only for a framed sample. The optional `example` describes a separate context shown in the detail view.
3. Update the matching renderer in `index.html` when the behavior changes. Use the record for data. Keep the default control usable without example content. Render the full workflow when `example` is true. Use the same interaction logic where possible. Review related hand-written guide text for contradictions.
4. Change common instructions or section names in `catalog/rules.json`. Check every consumer of a shared change. Never edit the generated data, tree, tags or navigation checklist directly. The generator also maintains the README catalog, core project rule, catalog index, prompt guide and component recipes.
5. For a new ID, add the renderer, record, guide entry, tags and tests together. Update inventory counts in the generator, checks, site metadata, skill references and docs deliberately. Do not recycle retired IDs.

## Generate and check

Run from the repository root with Python 3. Run the first command after editing sources. On a clean release candidate start with the second command.

```sh
python3 -B scripts/catalog.py
python3 -B scripts/catalog.py --check
python3 -B -m unittest discover -s tests
git diff --check
```

Review the generated diff. A second generation should be unchanged. An unexpected change in a different category can mean that a shared rule is too broad.

## Browser review

Use an isolated, offline browser with synthetic data. The optional QA suite uses Node, Playwright Core and an installed Chrome browser. The gallery and skills have no runtime dependency on those tools. Example setup for a temporary test environment follows.

```sh
npm install --prefix /tmp/kittyqa playwright-core@1.66.1
NODE_PATH=/tmp/kittyqa/node_modules CHROME_PATH=/opt/google/chrome/chrome node tests/gallery.cjs /tmp/kitty-review
NODE_PATH=/tmp/kittyqa/node_modules CHROME_PATH=/opt/google/chrome/chrome node tests/interactions.cjs /tmp/kitty-actions
```

Omit the output folder for a quick run. The suite intercepts clipboard writes in memory, exercises each gallery Copy button and compares the exact text to its Markdown entry. It renders all 208 previews at 1440 and 390 CSS pixels. Screenshots show batches in catalog order. The JSON reports identify each ID in that order. The component checks cover 320, 360, 390, 660, 661, 768, 981, 1024 and 1440px. At the three phone widths, they also open the details and measure usage examples. They flag clipped controls, targets below 44px, misaligned inline icons, missing icon spacing, mismatched button heights and wrapped bottom navigation. Mobile width is emulation. Use real devices for keyboard, gesture and autofill claims.

The interaction suite visits all seven Components pages in Chrome. It performs a sample action on each control at 320 × 568 and 667 × 320 with touch emulation and 1280 × 800 with a mouse. It checks open menus and dialogs, field errors and selected follow-up actions. The rest subfolder captures each preview before activation. Compare these with the screenshots in the parent folder, which capture a state after interaction and may include transient feedback. Review the images for visual and usability problems even when geometry checks pass.

Review each changed ID on both widths. Include every consumer of a changed renderer, rule or style. If that set is uncertain, review the entire category or library. Record version, IDs, viewport, expected behavior, observed result, screenshot and any unresolved issue.

- **Components** should expose the named control first. Try focus, keyboard activation, touch targets, disabled, busy, error, success and recovery where applicable. Check a separate usage example when present.
- **UX Laws** should let a visitor identify the task and try the improvement. **Polish** should isolate the intended difference. Compare both states on the same content.
- **Motion** should have a discoverable trigger. Compare start, end, timing, easing, interruption and reduced motion with the recipe. A still image alone cannot verify animation.
- **Themes** should retain the same sample content and behavior. Check text, contrast, focus and progress in every style.

Try representative builds from each changed category. For c32, compare the default Publish control with a project that overrides only the primary color and a project that styles only tables. Only the primary color should change. Check that conflicting project directions prompt one focused question. A matching string alone does not prove that a generated implementation looks right.

## Package and release

Build both editions from one reviewed revision and a new version. The packager refuses stale generated files and existing output filenames. Replace the sample version and directory as needed.

```sh
python3 -B scripts/package_release.py 1.0.0-rc.1 ../kitty-releases
python3 -B scripts/package_release.py 1.0.0-rc.1 ../kitty-releases --claude-code
```

Check the reported SHA-256 values against the archives. Extract both in new directories, rerun the read-only catalog and browser checks and verify the core skill and ten shortcuts. Claude Code adds argument hints only during packaging. Publish the website and both editions from the same revision after review. Retain the previous verified pair. Hold on any failed required check. If a mismatch reaches users, restore the previous pair and retest the affected IDs.
