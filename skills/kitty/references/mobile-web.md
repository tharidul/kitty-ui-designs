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
