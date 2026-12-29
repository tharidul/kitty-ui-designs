# Mobile web

Trace a real touch or input problem to its control. Inspect viewport settings and inherited styles before changing individual elements. Keep pinch zoom enabled. Pair these input behaviors with a persistent label, a useful hint when needed and a specific correction beneath the field. Leave space around verification codes and distinguish a texted code from an authenticator code. Preserve typed values on errors. Test on the target browser where possible.

Numbers match the original matrix. Use the checks for the selected entries.

## Inputs & Virtual Keyboards

| # | Pattern | Symptom | Apply and avoid | Check |
| --- | --- | --- | --- | --- |
| 1 | **16px inputs** | Small inputs can trigger focus zoom on iOS Safari | Use a computed size of at least 16px for mobile form controls. Keep desktop sizing independent. | Focus a field on iOS and check scale and readability. |
| 3 | **Numeric inputmode** | Number fields open the full QWERTY keyboard instead of the numpad | Use `inputmode="numeric"` for digits, decimal for fractions and tel for phones. Keep text input for signed or mixed values. | Try leading zeros, local separators and valid nonnumeric formats. |
| 5 | **OTP autofill** | Users have to memorize and manually type SMS verification codes | Use a text field with `autocomplete="one-time-code"`, numeric mode only for numeric codes. Accept the whole pasted code. Preserve existing validation rules. Combine numeric mode from #3 here for digit-only codes. | Paste a full code starting with zero and test autofill on a supported device. |
| 7 | **Email input type** | Email fields auto-capitalize the first letter and hide the `@` key | Use `type="email" autocapitalize="none" autocorrect="off"` for email addresses. | Check the @ key, paste and validation. |
| 9 | **Enter key hint** | Mobile keyboard shows generic "return" instead of the actual action | Match `enterkeyhint` to send, next, search or done. Wire the actual action separately. | Press Enter and confirm the advertised action occurs once. |

## Touch, Tap & Hover Ergonomics

| # | Pattern | Symptom | Apply and avoid | Check |
| --- | --- | --- | --- | --- |
| 2 | **No tap highlight** | Native tap highlight competes with custom pressed feedback | Suppress WebKit tap highlight only on controls with clear custom pressed feedback. | Tap and hold. Feedback and keyboard focus must remain visible. |
| 4 | **Hover media query** | `:hover` styles get stuck after tapping a button on touchscreens | Gate hover enhancements with `@media (hover: hover)`. Provide focus and tap equivalents. | Tap twice and switch to mouse input without a stuck state. |
| 8 | **No double-tap zoom** | Rapidly tapping `+` / `-` stepper or quantity buttons zooms the page | Use `touch-action: manipulation` on rapid tap targets such as quantity buttons. | Repeat taps, count changes and confirm pinch zoom. |

## Scrolling & Containers

| # | Pattern | Symptom | Apply and avoid | Check |
| --- | --- | --- | --- | --- |
| 6 | **Overscroll contain** | Scrolling to the end of a popup/sheet scrolls the page behind it | Use `overscroll-behavior: contain` on a scrollable panel. Handle background locking separately for modal surfaces. | Scroll to both boundaries and dismiss. Page position must survive. |
| 10 | **Scroll snap** | Horizontal carousels stop awkwardly halfway between cards | Use horizontal overflow and snap alignment for existing rails. Let native scrolling settle without a competing scripted spring. Use mandatory snap only for cards that fit. Avoid it on tables. | Reach both ends and read every card without trapping vertical scroll. |

## Bottom navigation

Choose one style for the same primary routes. Start with Minimal clean when the content should lead. Preserve route history and derive the selection from the current route, including on reload and Back.

### Five checks before shipping

1. Keep 3–5 primary destinations. Move secondary links into their parent sections.
2. Mark one current route with `aria-current="page"` and a visible cue beyond color.
3. Use short labels alongside icons. For a compact dock, give each icon an accessible name and show all labels when recognition is uncertain.
4. Allow at least 48 × 48 CSS pixels per target. Check adjacent taps, keyboard focus, zoom and long translations.
5. Keep controls above the home indicator with `env(safe-area-inset-bottom, 0px)` plus the desired gap. Reserve the full occupied height under scrolling content. Test rotation and the on-screen keyboard on a device.

Use a named navigation landmark with links for destinations. Use a button for creation. The gallery simulates destinations locally. Its phone frame and home indicator are decorative.

| # | Pattern | Good for | Implementation | Check |
| --- | --- | --- | --- | --- |
| 11 | **Minimal clean** | Content-heavy screens | Stack each outline icon above a short label. Use blue, a heavier stroke and bold text for the current destination. | Can you identify the current page without color? |
| 12 | **Floating pill** | An inset bar above a scrolling feed | Inset the capsule on both sides. Use a soft shadow and reserve space for the bar, its gap and the safe area. | Scroll to the end. Is the final action fully reachable? |
| 13 | **Pill highlight** | Frequent switching between sections | Keep equal columns and move the tint to the current item. Pair it with a heavier label and icon. | Do labels stay still during rapid changes? |
| 14 | **Center action button** | Apps where adding content is a frequent action | Place a named Create button between two pairs of links. Open a compact group of labeled actions above the bar. Offer Add print, New album and Save pair in the gallery demo. Only open a picker after Add print. Keep the current page selected and return focus to the plus on dismissal. Support a second tap and Escape. | Can you choose an action or close the options without changing pages or opening the keyboard? |
| 15 | **Glassmorphism** | Colorful screens with readable foregrounds | Use a light tinted surface, a thin highlight and localized backdrop blur. Provide an opaque fallback for unsupported blur or reduced transparency. | Check contrast against both light and dark content with blur off. |
| 16 | **Tab indicator** | Screens where location needs a precise cue | Center a thin marker above the current icon. Reserve its space and mirror its position in RTL. Skip movement with reduced motion. | Does the marker stay centered after resizing or reversing direction? |
| 17 | **iOS dock** | A subdued inset navigation surface | Use a pale neutral tint, continuous rounded corners and a subtle border. Keep clear of the gesture area and fall back to a solid surface. | Check home indicator clearance in portrait and landscape. |
| 18 | **Dark + expanding label** | Compact navigation with familiar icons | Keep accessible names on every item. Reveal the current label beside its icon. Stack labels below icons when space is tight. Keep focus visible and respect reduced motion. | Try every destination with a keyboard and check the longest label at narrow widths. |
