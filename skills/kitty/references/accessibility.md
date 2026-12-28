# Accessibility checks

Use these four checks for an accessibility review. Keep the IDs in findings so old Pawlice Officer reports still work. If the user gives one ID, focus on that check. For each check, name the control or page, what happened, who it affects, and the smallest useful change. List any tests that still need a person, a device or a screen reader. An automated test alone cannot confirm accessibility.

For the contrast example, use the actual colors and text size in the project. The numbers below describe the example only. For GAP-02, check how people find help and send feedback. Leave legal decisions to a qualified reviewer.

### CHK-14 • Faint checkout text

Measure the rendered 16px label. Contrast rises from 2.32 to 7.46. Check 4.5 for normal text and 3 for large text, in each theme. Exclude incidental decoration. [Source](https://www.w3.org/TR/WCAG22/)

Example — Delivery address · #aaa on white → Delivery address · #555 on white

### CHK-13 • Nameless controls

Inspect the accessibility tree and meaningful image alternatives. Decorative artwork can use empty alt. Avoid repeating adjacent text. [Source](https://www.w3.org/TR/WCAG22/)

Example — Cart button · no accessible name → Cart button · Open basket

### CHK-15 • Keyboard dead end

Walk the page by keyboard, including Escape, focus return, visible focus, target size and drag alternatives. Test zoom, forms and assistive technology manually before sign-off. [Source](https://www.w3.org/TR/WCAG22/)

Example — Tab → dialog → background → Tab → dialog → Close → launcher

### GAP-02 • Accessibility information

Determine whether the service is covered by applicable accessibility law and exemptions. Review accessibility information and feedback paths. A widget cannot establish conformance. [Source](https://eur-lex.europa.eu/eli/dir/2019/882/oj/eng)

Example — Help → overlay only → Help → accessible service guide
