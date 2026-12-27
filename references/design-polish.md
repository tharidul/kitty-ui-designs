# Design polish

Inspect rendered edges, type, tokens, interaction states and layout stability. Compare with neighboring screens. Keep fixes local. Inspect metadata only when the task includes page presentation or sharing.

Numbers match the original matrix. Use the checks for the selected entries.

## Alignment, Layout & Mobile Stability

| # | Pattern | Symptom | Apply and avoid | Check |
| --- | --- | --- | --- | --- |
| 1 | **Fewer alignment lines** | One stray edge (icon, heading, list, or button) sits slightly off-axis | Align headings, icons and actions to common axes. Allow optical correction. | Compare edges at both widths. |
| 5 | **Buttons on one line** | Long button labels wrap awkwardly onto 2 lines on small phones | Shorten text before preventing wrapping. Allow wrapping if space is limited. | Check at 320px, large text and long translations. |
| 9 | **Highlights stick out** | Adding padding/bg to an active nav row shifts its icon & text sideways | Offset highlight padding with matching negative inline margins if space permits. | Compare active and idle positions and focus rings. |
| 12 | **Nothing scrolls sideways** | Long URLs, code blocks, or wide cards make the whole page wiggle horizontally on phones | Fix the overflowing child with sizing or wrapping. Avoid global overflow suppression that breaks sticky content. | Check long URLs, sticky controls and intentional local scrolling. |
| 15 | **Full screens in `svh`** | `100dvh` causes hero layouts to jump when mobile browser address bars hide/show | Prefer `min-height: 100svh` for stable full-screen heroes. Allow content to grow. | Toggle mobile browser chrome and rotate. |

## Color, Gradients & Shadows

| # | Pattern | Symptom | Apply and avoid | Check |
| --- | --- | --- | --- | --- |
| 4 | **All shades the same hue** | Mixing cool grays (`slate`/`gray`) on warm surfaces (`stone`/`amber`) looks disjointed | Use a coherent neutral family from project tokens. Preserve intentional semantic differences. | Check contrast across themes. |
| 6 | **Eased gradients** | Standard 2-stop `linear-gradient` fades leave a harsh visible edge | Use intermediate opacity stops when a scrim has a visible seam. | Check text contrast over varied images. |
| 8 | **Fade overlaps as a group** | Setting `opacity` on each overlapping avatar/element reveals the hidden layers behind | Fade a shared wrapper for overlapping elements. | Check intermediate opacity for bleed-through. |
| 10 | **Use my design system** | Default bright green/red alerts clash with the app's brand palette | Map status colors to accessible theme tokens. | Verify meaning with color removed. |
| 16 | **Tint shadows on color** | Default black/gray `box-shadow` looks muddy and dirty on colored backgrounds | Tint shadows to match colored surfaces when neutral shadows look dirty. | Compare elevation across themes. |

## Typography & Readability

| # | Pattern | Symptom | Apply and avoid | Check |
| --- | --- | --- | --- | --- |
| 7 | **Slashed zeros in code** | Users mix up `0` and `O` in access codes, OTPs, and API keys | Use a compatible font with `font-variant-numeric: slashed-zero` for ambiguous identifiers. | Compare 0 and O without altering copied values. |
| 13 | **No thin small text** | Thin weights can lose legibility at small sizes | Use readable body weights, typically 400 or 500 for small labels. | Check captions at normal scale and zoom. |
| 17 | **Hang the quote marks** | Opening quotation marks (`“`) push the first line inward, breaking the left text edge | Use `hanging-punctuation: first` where supported for display quotes. Avoid clipping translated text. | Check alignment and the unsupported fallback. |

## Accessibility, Metadata & Performance

| # | Pattern | Symptom | Apply and avoid | Check |
| --- | --- | --- | --- | --- |
| 2 | **Meta tags + preview image** | Page still uses starter metadata or has no link preview | Use the project’s metadata mechanism for title, description and social image. | Inspect output and confirm preview assets resolve. |
| 3 | **24 fps or more** | Choppy animations (< 24 fps) make the whole site feel laggy | Apply the shared rendering guidance to the selected effect. Treat 24 fps as a warning threshold, never a smoothness target. | Inspect dropped frames and layout work on the target device. |
| 11 | **Keep the focus ring** | Stripping `outline: none` makes keyboard users lose their place | Retain native focus or provide a high contrast visible replacement. | Tab through clipped containers and forced colors. |
| 14 | **Urgency in words** | Relying only on red text ("Due Aug 9") fails colorblind users and weakens clarity | Pair color with explicit state text and a useful action. | Read the message without its color or icon. |
