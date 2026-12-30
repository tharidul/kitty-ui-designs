# Components

Identify whether the action blocks progress, how many options exist and what input devices are supported. Choose structure first. Pairings are optional. Unqualified pairing numbers refer to Transitions. When restricted to Components, use only the local guidance.

Numbers 1–20 match the original matrix. For #21–31, adapt illustrative values, labels and units to the product. Use #21 to build a complete text field. Field sizing and action alignment belong to [Polish → Forms & Inputs](design-polish.md#forms--inputs). Icons and helper text are optional. Keep labels close, use visible focus, link errors, and keep text readable at zoom. Mobile web covers keyboard and autofill details. Use #24 for capacity, #26 for exploring proportions and #27 for device readiness. Use #31 when viewed status and returning to a story matter, otherwise use #13. Use the checks for the selected entries.

## Building a component

Choose one component and one variant. Return runnable code and a small usage example with local data. Connect every control and show how state changes. Include labels, focus handling, keyboard controls and touch targets. Omit gallery controls and comparison switches. Follow the existing framework, or provide a self-contained HTML example when no framework is specified. For bottom navigation use the chosen style from the recipes below.

## Overlays & Panels

| # | Pattern | Role | Use | Avoid | Optional pairing | Check |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Bottom sheet** | Panel sliding up from the bottom | Mobile action menus, map details, quick drawers | Desktop primary workflows (use `Modal` or `Popover`) | Spring slide-up with drag-to-dismiss | Provide a close control independent of dragging and check scroll containment. |
| 2 | **Drawer** | Panel sliding in from the side | Filters, shopping carts, secondary navigation, detail inspectors | Short confirmations (use `Modal` or `Toast`) | Asymmetric slide (faster close than open) | Test Escape, focus return and background behavior for modal drawers. |
| 3 | **Modal dialog** | Window over a dimmed page | Blocking decisions, share dialogs, focused forms | Non-blocking feedback or mobile-heavy browsing | Scale with a fading backdrop and optional blur. Premium animations #5 sets timing for this same transition. | Provide a label, contain focus when modal and restore focus on close. |
| 4 | **Toast notification** | Temporary message that goes away | "Copied", "Changes saved", non-blocking async status | Errors requiring user action or long reading | **#17 Toast open/close** (faster exit) | Announce status without stealing focus. Keep essential errors available. |
| 6 | **Popover** | Small panel opened on click | App launchers, date pickers, compact action menus, rich previews | Hover-only labels (use `Tooltip`) | **#16 Dropdown menu morph** | Check outside dismissal, Escape and viewport edges. |
| 7 | **Tooltip** | Short label on hover/focus | Clarifying icon-only buttons ("Search by voice") | Interactive content, mobile-only touch targets | For one trigger, fade and shift slightly over 100–150ms. For adjacent toolbar triggers, prefer one shared label surface (Premium animations #7). | Expose the label on focus. Keep essential text and actions elsewhere. |

## Navigation & Structure

| # | Pattern | Role | Use | Avoid | Optional pairing | Check |
| --- | --- | --- | --- | --- | --- | --- |
| 5 | **Mega menu** | Large multi-column panel of links | Deep e-commerce or enterprise sites (e.g., Apple nav) | Simple apps with <6 routes | Soft blur/opacity cross-fade | Navigate groups by keyboard and close without losing the trigger. |
| 8 | **Hamburger menu** | Three-line menu icon | Mobile navigation or collapsible desktop sidebars | Desktop apps with only 3–4 top-level links | **#6 Icon swap** (bars ↔ close) + `Drawer` | Expose expanded state and preserve visible primary links where space permits. |
| 9 | **Accordion with flipping chevron** | Clickable headers to show/hide content | FAQs, dense settings groups, progressive disclosure | Content users need to compare side-by-side | Toggle layout once and rotate the chevron. For a smooth size change, animate the difference between measured positions without tweening height. | Use a button with expanded state and verify keyboard toggling. |
| 16 | **Breadcrumbs** | Hierarchical path trail | Deep nested pages, docs, e-commerce categories | Flat single-level apps | Subtle hover underline | Mark the current location and verify parent links. |
| 18 | **Pagination** | Numbered page controls | Large datasets, search results, tables where jump-to-page matters | Social feeds (use infinite scroll) | **#2 Number pop-in** / active pill slide | Mark current page and preserve filters when navigating. |

## Controls & Inputs

| # | Pattern | Role | Use | Avoid | Optional pairing | Check |
| --- | --- | --- | --- | --- | --- | --- |
| 10 | **Stepper** | Multi-step progress or increment control | Checkout flows, onboarding wizards, quantity pickers | Single-step forms | **#2 Number pop-in** / **#7 Success check** | Expose current step or quantity, bounds and disabled actions. |
| 11 | **Segmented control** | Joined mutually exclusive option buttons | Switching 2–4 views/modes (e.g., Individual vs. Business) | Multi-select filters or >5 options (use `Chips`) | Slide the active indicator between options | Limit to a few mutually exclusive choices. Check arrow navigation. |
| 12 | **Toggle switch** | Flips a setting immediately on/off | Instant preferences (Autoplay, Dark Mode, Notifications) | Forms requiring a "Save" button (use `Checkbox`) | Spring thumb slide | Confirm the setting changes immediately and has a stable label. |
| 14 | **Range slider** | Dual-handle min/max picker | Price ranges, histograms, numeric bounds | Exact text entry (pair with numeric inputs) | Smooth thumb scale on drag | Label each bound and provide precise entry where needed. |
| 15 | **Chips** | Compact pills that filter or tag | Category filters (YouTube), multi-select tags | Primary page navigation | Subtle scale tap + active background morph | Expose selection and removable chip names. |

## Content, Status & Feedback

| # | Pattern | Role | Use | Avoid | Optional pairing | Check |
| --- | --- | --- | --- | --- | --- | --- |
| 13 | **Carousel** | Horizontally sliding content row | Media rows ("Trending Now"), image galleries | Critical text/CTAs that get hidden off-screen | Mobile web #10 for touch rails or spring momentum for custom dragging. Use Transitions #9 Card stack hover only for stacked pointer previews. | Provide non-swipe navigation. Keep important actions visible. |
| 17 | **Skeleton screen** | Content-shaped loading placeholder | Async cards, feeds, profiles (**must match final layout to prevent shifts**) | Instant local updates | Optional #15 Organic shimmer while waiting. Stop it before #12 Skeleton loader and reveal. | Reserve final dimensions and hide decorative placeholders from assistive technology. |
| 19 | **Badges** | Count or status dot on an icon | Unread notifications, cart item counts | Long text labels (use `Chips` or pills) | **#2 Number pop-in** / subtle scale pop | Read the status in context without relying on color. |
| 20 | **Empty state** | Helpful placeholder when there's nothing | First-time user libraries, zero search results, cleared inboxes | Loading states (use `Skeleton screen`) | **#13 Text reveal** + clear primary CTA | Distinguish first use from no matches and offer a useful next step. |

## Form fields and product interfaces

| # | Pattern | When it helps | Implementation | Check |
| --- | --- | --- | --- | --- |
| 21 | **Input field states** | A label that stays visible helps people correct their entry. | Place Email above a 48px field with a mail icon, 16px text and a receipt hint. Support empty, focused, filled, error, success and disabled states. Check on blur or submit. For a missing @, say “Add an @ to your email.” Link feedback to the input and announce changes. Offer a saved email option that disables editing until unchecked. | Preserve the address on errors and explain why a field is locked. |
| 24 | **Storage breakdown** | Show what takes up space and how much is left. | Show 80 of 100 GB used. Draw a segmented horizontal meter for Photos 48 GB, Video 24 GB and Docs 8 GB. Keep the remaining 20 GB visible. Select a labeled category to show its size and file count, with a clear selected state. | Make the values readable without color and include free space in the scale. |
| 25 | **Profile actions** | Put the person’s name and availability next to the actions people need. | Show an avatar with initials fallback, name and availability. Offer labeled Message and Details actions. Open an editable local draft or show the contact’s role and time zone. Retain the draft when switching. Never send anything from the demo. | Respect privacy settings and keep a text fallback for missing photos. |
| 26 | **Interactive data card** | A total makes more sense when people can inspect its parts. | Pair a flat ring chart with March spending of $800. Let people select Rent $480, Food $200 or Travel $120 to see its percentage and amount. Keep the total in view, highlight the chosen segment and announce the new value. | Make the numbers add up and expose the same values without a chart. |
| 27 | **Device status** | Show what a device needs before someone tries to start it. | Show a coffee machine with water in ml and beans in grams, two labeled meters and a Brew button. Simulate a cup using 150 ml and 15 g. Show brewing, completion and refill states. Use local fixtures and never contact a real device. | Prevent repeated starts and explain how to recover when supplies run out. |
| 28 | **Currency converter** | Keep both currencies and the rate beside the amount. | Stack a labeled editable amount and a read-only converted total. Offer USD, EUR and GBP selectors and a Swap button. Recalculate on input, selection or swap. Show the rate and use fixed sample values in the demo. Preserve precision until display and never initiate a transfer. | Handle zero, missing amounts and invalid input. Identify sample rates clearly. |
| 29 | **Gift card redemption** | At checkout people need the balance and a code they can present quickly. | Lead with $63.40 remaining of $100 on a deep red gift card. Offer Show code and Activity. Reveal a high-contrast barcode with clear margins and a grouped number with a copy action. Let people hide it again. Use a clearly labeled sample in the demo and the project’s approved barcode source in production. Keep existing reload and supported wallet actions available. | Use fictional data for previews and keep redemption details hidden until requested. |
| 30 | **Transaction history** | Plain names and signed amounts make money in and out easier to scan. | Show recent activity as rows with a plain merchant name above the date and a right-aligned signed currency amount. Show two purchases of $14.10 and $22.50 and a $100 credit. Let people expand the list and collapse it again. Use tabular digits. | Keep dates and amounts clear without color. Preserve tables where column comparison matters. |
| 31 | **Story viewer** | Keep the story in view while people move between posts. | Show three illustrated story thumbnails with names. Open the chosen image with its author, a position indicator, previous, next and close controls over a dark fade. Mark viewed stories with text, support Escape and restore focus to the opener. | Support keyboard controls, readable overlays and manual navigation without autoplay. |

## Component recipes

Find the heading by ID or title. For a prompt request return only the text below the command line up to the next heading.

### Profile actions (`c25`)

`$kitty-components build c25` · `/kitty-components build c25`

Build a reusable “Profile actions” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Show an avatar with initials fallback, name and availability. Offer labeled Message and Details actions. Open an editable local draft or show the contact’s role and time zone. Retain the draft when switching. Never send anything from the demo. Respect privacy settings and keep a text fallback for missing photos.

Use a 48px circular avatar beside two lines of identity text. Put actions below with an 8px gap and allow long names to wrap.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Segmented control (`c11`)

`$kitty-components build c11` · `/kitty-components build c11`

Build a reusable “Segmented control” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Group Day, Week and Month in one rounded track. Start with Day active and give the selected segment a distinct filled background. Selecting another option updates the time view and clears the previous selection. Keep exactly one selected, expose it to screen readers and support arrow keys. Update the visits total and bar chart together.

Inset three equal segments by 4px in a track with 12px corners. Reserve 68px for the chart so switching periods keeps the controls still.

Check the interaction. Can you use the arrow keys? Only one choice should be active.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Chips (`c15`)

`$kitty-components build c15` · `/kitty-components build c15`

Build a reusable “Chips” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Show Art, Travel and Food as separate rounded buttons, with Art active initially. Each click or keyboard activation independently toggles one filter. Allow several or none, keep the chips visible when off, expose their pressed state and update matching results without moving focus.

Space chips 8px apart, wrap whole chips on narrow screens and reserve room for the selected mark to prevent reflow.

Check the interaction. Can people tell which filters are on? Give each remove button the name of its filter.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Primary button (`c32`)

`$kitty-components build c32` · `/kitty-components build c32`

Build a reusable “Primary button” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Show a draft titled Coastal walks and a single high-contrast Publish button. Replace the draft status with Published and offer Undo on success.

Place a 56 × 48px print beside the title and status. Put the full-width Publish action below and keep Undo easy to find after publishing.

For the sample, use a fluid white panel up to 268px wide with 18px padding, 19px corners and a soft shadow. Use 12px between rows, 8px between adjacent controls and 6px from labels to fields. Use 16px field text, 44px minimum action targets and a clear 2px focus ring. Let content wrap without clipping.

Von Restorff effect — Give the single next action the strongest contrast so it stands out from the draft status.

Check the interaction. Prevent repeat publication and restore the draft on Undo.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Secondary button (`c33`)

`$kitty-components build c33` · `/kitty-components build c33`

Build a reusable “Secondary button” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Pair a quiet Preview button with a dark Publish button for a newsletter. Preview toggles a sample excerpt in place. Publishing updates the issue status and offers Undo.

Align the outlined Preview and solid Publish actions side by side. Hide the decorative Publish icon first when space runs short.

For the sample, use a fluid white panel up to 268px wide with 18px padding, 19px corners and a soft shadow. Use 12px between rows, 8px between adjacent controls and 6px from labels to fields. Use 16px field text, 44px minimum action targets and a clear 2px focus ring. Let content wrap without clipping.

Law of proximity — Keep Preview beside Publish so it is clear that both affect the same draft.

Check the interaction. Keep the preview independent of publication.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Ghost button (`c34`)

`$kitty-components build c34` · `/kitty-components build c34`

Build a reusable “Ghost button” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Show an order total and a low-emphasis Show details button with a chevron. Expand an itemized price and delivery breakdown. Rotate the chevron and change the label on disclosure.

Keep the order total visible beside the quiet disclosure button. Align the $32 subtotal and $5 delivery fee beneath it when expanded.

For the sample, use a fluid white panel up to 268px wide with 18px padding, 19px corners and a soft shadow. Use 12px between rows, 8px between adjacent controls and 6px from labels to fields. Use 16px field text, 44px minimum action targets and a clear 2px focus ring. Let content wrap without clipping.

Progressive disclosure — Keep the itemized charges tucked away until someone requests them.

Check the interaction. Expose expanded state and make the whole label clickable.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Destructive button (`c35`)

`$kitty-components build c35` · `/kitty-components build c35`

Build a reusable “Destructive button” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Show a named draft and red Delete action. Ask for explicit confirmation with Cancel first. Remove only the local sample and offer Undo.

Separate the red destructive action from Cancel. Put Cancel first in confirmation and replace the deleted content with a clear Undo action.

For the sample, use a fluid white panel up to 268px wide with 18px padding, 19px corners and a soft shadow. Use 12px between rows, 8px between adjacent controls and 6px from labels to fields. Use 16px field text, 44px minimum action targets and a clear 2px focus ring. Let content wrap without clipping.

Jakob's law — Offer a clear Cancel action and an immediate Undo so a quick click is recoverable.

Check the interaction. Cancel must preserve the draft and focus must follow each step.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Icon button (`c36`)

`$kitty-components build c36` · `/kitty-components build c36`

Build a reusable “Icon button” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Pair a print thumbnail with a bookmark button. Toggle saved status, fill the icon and update aria-pressed. Give the button a stable accessible name.

Align a 44px bookmark button opposite the print name. Shrink the 56 × 48px thumbnail to 40px before squeezing the hit target.

For the sample, use a fluid white panel up to 268px wide with 18px padding, 19px corners and a soft shadow. Use 12px between rows, 8px between adjacent controls and 6px from labels to fields. Use 16px field text, 44px minimum action targets and a clear 2px focus ring. Let content wrap without clipping.

Fitts's law — Give the small bookmark icon a generous hit area.

Check the interaction. Make the target at least 44px and show state beyond color.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Loading button (`c37`)

`$kitty-components build c37` · `/kitty-components build c37`

Build a reusable “Loading button” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Create a Save changes button with a stable width. Simulate a short local save, show a spinner with Saving, then a check and Saved. Offer a way to repeat the example.

Reserve the full button width through Saving, Saved and Save again. Center the spinner beside the label during the 900ms sample delay.

For the sample, use a fluid white panel up to 268px wide with 18px padding, 19px corners and a soft shadow. Use 12px between rows, 8px between adjacent controls and 6px from labels to fields. Use 16px field text, 44px minimum action targets and a clear 2px focus ring. Let content wrap without clipping.

Law of similarity — Keep the button in place as its label changes so people recognize the same action.

Check the interaction. Block duplicate submissions and announce completion.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Split button (`c38`)

`$kitty-components build c38` · `/kitty-components build c38`

Build a reusable “Split button” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Use a joined Export PNG button and a separately named chevron. List PNG, JPG and SVG in an anchored format picker. Change the default and show the chosen format in a simulated export receipt.

Place the joined export controls beneath an 84px print preview. Use a 1px seam and a separate 44px menu trigger for PNG, JPG and SVG.

For the sample, use a fluid white panel up to 268px wide with 18px padding, 19px corners and a soft shadow. Use 12px between rows, 8px between adjacent controls and 6px from labels to fields. Use 16px field text, 44px minimum action targets and a clear 2px focus ring. Let content wrap without clipping.

Hick's law — Make the frequent export action available in one click and put alternative formats behind the arrow.

Check the interaction. Keep the two targets distinct, with Escape dismissal and focus return.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Input field states (`c21`)

`$kitty-components build c21` · `/kitty-components build c21`

Build a reusable “Input field states” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Place Email above a 48px field with a mail icon, 16px text and a receipt hint. Support empty, focused, filled, error, success and disabled states. Check on blur or submit. For a missing @, say “Add an @ to your email.” Link feedback to the input and announce changes. Offer a saved email option that disables editing until unchecked. Preserve the address on errors and explain why a field is locked.

Leave 6px between label and field. Keep the icon inside the shared outline, with one reserved line below for hint or error text.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Text input (`c39`)

`$kitty-components build c39` · `/kitty-components build c39`

Build a reusable “Text input” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Build a labeled Display name field with a 24-character limit, live remaining count and Save action. Reject blank names inline and show the saved value.

Keep the 24-character counter beneath the name field and above Save. Replace the count with inline validation or save feedback in the same space.

For the sample, use a fluid white panel up to 268px wide with 18px padding, 19px corners and a soft shadow. Use 12px between rows, 8px between adjacent controls and 6px from labels to fields. Use 16px field text, 44px minimum action targets and a clear 2px focus ring. Let content wrap without clipping.

Law of proximity — Keep the limit and correction beside the name being edited.

Check the interaction. Keep the label visible, associate feedback and support Enter.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Password input (`c40`)

`$kitty-components build c40` · `/kitty-components build c40`

Build a reusable “Password input” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Create a masked demo field with an eye button that reveals or hides the value without moving the caret. Show whether the example reaches eight characters. Use only dummy input and never store or transmit it.

Reserve 44px inside the password outline for the visibility button. Apply one focus ring to the group and keep text clear of the icon.

For the sample, use a fluid white panel up to 268px wide with 18px padding, 19px corners and a soft shadow. Use 12px between rows, 8px between adjacent controls and 6px from labels to fields. Use 16px field text, 44px minimum action targets and a clear 2px focus ring. Let content wrap without clipping.

Jakob's law — Place the familiar reveal button at the end of the password field.

Check the interaction. Show a clear toggle name and preserve the value.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Search input (`c41`)

`$kitty-components build c41` · `/kitty-components build c41`

Build a reusable “Search input” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Filter a list of three print titles as the user types. Include a labeled clear button, no-results feedback and a persistent Search prints label.

Keep search and clear icons inside one outline. Put matching thumbnail rows below it and replace the list with a readable empty message when needed.

For the sample, use a fluid white panel up to 268px wide with 18px padding, 19px corners and a soft shadow. Use 12px between rows, 8px between adjacent controls and 6px from labels to fields. Use 16px field text, 44px minimum action targets and a clear 2px focus ring. Let content wrap without clipping.

Recognition over recall — Show matching titles as people type so they can recognize a print from a partial name.

Check the interaction. Clear restores all results and returns focus to the input.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Textarea (`c42`)

`$kitty-components build c42` · `/kitty-components build c42`

Build a reusable “Textarea” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Provide a labeled multiline Bio field with an example, an 80-character limit and a remaining counter. Preserve line breaks and allow vertical resizing.

Start with three lines of text and keep the 80-character counter outside the editable area. Update the count on each edit.

For the sample, use a fluid white panel up to 268px wide with 18px padding, 19px corners and a soft shadow. Use 12px between rows, 8px between adjacent controls and 6px from labels to fields. Use 16px field text, 44px minimum action targets and a clear 2px focus ring. Let content wrap without clipping.

Goal-gradient effect — Show how much space remains while the author writes.

Check the interaction. Typing and pasting must update the same counter.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Verification code input (`c43`)

`$kitty-components build c43` · `/kitty-components build c43`

Build a reusable “Verification code input” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Use one labeled six-digit text input with numeric keyboard hints, one-time-code autofill and spaced digits. Include a visible sample code starting with zero and local Verify feedback.

Display 004821 as the example. Use a single centered field with 21px digits and up to 0.4em tracking. Put errors between the field and Verify.

For the sample, use a fluid white panel up to 268px wide with 18px padding, 19px corners and a soft shadow. Use 12px between rows, 8px between adjacent controls and 6px from labels to fields. Use 16px field text, 44px minimum action targets and a clear 2px focus ring. Let content wrap without clipping.

Law of common region — Keep all six digits inside one boundary so users can paste the whole code.

Check the interaction. Handle a full paste, non-digits, incomplete codes and leading zeros.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Phone input (`c44`)

`$kitty-components build c44` · `/kitty-components build c44`

Build a reusable “Phone input” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Put a calling-code picker beside a telephone input. Show a formatted preview using the chosen prefix. Allow punctuation and preserve the typed number when switching countries.

Offer +1, +44 and +94. Align the prefix and number at the same height and wrap the pair on narrow screens. Place the preview below both.

For the sample, use a fluid white panel up to 268px wide with 18px padding, 19px corners and a soft shadow. Use 12px between rows, 8px between adjacent controls and 6px from labels to fields. Use 16px field text, 44px minimum action targets and a clear 2px focus ring. Let content wrap without clipping.

Law of proximity — Keep the prefix and local number together so their relationship stays clear.

Check the interaction. Label both controls and keep leading zeros.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Number input (`c45`)

`$kitty-components build c45` · `/kitty-components build c45`

Build a reusable “Number input” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Build a Seats field with an editable integer and large minus and plus buttons. Accept one to ten seats, show the updated total at $12 per seat and explain invalid entries.

Center the quantity between equal minus and plus controls. Limit the count to 1–10, show the $12 unit price in the label and the total below.

For the sample, use a fluid white panel up to 268px wide with 18px padding, 19px corners and a soft shadow. Use 12px between rows, 8px between adjacent controls and 6px from labels to fields. Use 16px field text, 44px minimum action targets and a clear 2px focus ring. Let content wrap without clipping.

Fitts's law — Give the step controls large targets on either side of the number.

Check the interaction. Disable stepping beyond either bound and handle empty values.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Stepper (`c10`)

`$kitty-components build c10` · `/kitty-components build c10`

Build a reusable “Stepper” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Put a large minus button, a centered count starting at 1 and a plus button in one compact row. Change by one per activation and stop at zero or the product's limits. Name the buttons Subtract and Add. Announce the new count, keep the layout stable at two digits and support rapid taps and keyboard use. Update the subtotal for a $32 tote and disable unavailable steps at 0 and 99.

Use two equal 44px controls around a fixed-width tabular count. Keep both controls stationary as the number changes.

Check the interaction. Can people tell the current value and limits? Disable a button when it can’t change the value.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Toggle switch (`c12`)

`$kitty-components build c12` · `/kitty-components build c12`

Build a reusable “Toggle switch” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Place a pill switch beside Notifications. Start off in the sample. Clicking the label or pressing Space should slide the thumb across over 250ms and change the track color. Expose the on or off state, save immediately and restore the prior value with an error if saving fails.

Keep the label and switch on opposite sides of one tappable row. Give the thumb equal inset at both ends and a 44px hit area.

Check the interaction. Does the setting change right away while the label stays the same?

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Range slider (`c14`)

`$kitty-components build c14` · `/kitty-components build c14`

Build a reusable “Range slider” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Stack two labeled sliders from 0 to 100 below a shared “25 – 75” readout. Start at 25 and 75. Update both displayed values during input and prevent either limit from crossing the other. Support precise arrow-key changes and touch dragging. Keep the lower and upper controls clearly distinguished. Show the number of matching products or a hint to widen the range.

Give each thumb a separate 44px interaction row. Align the track endpoints and use tabular digits for the shared readout.

Check the interaction. Label both ends and check that the minimum can’t go above the maximum.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Checkbox (`c46`)

`$kitty-components build c46` · `/kitty-components build c46`

Build a reusable “Checkbox” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Create a native checkbox group for email updates with News, Releases and Events. Add a Select all control that shows a mixed state for partial selections.

Put the mixed-state master above the individual choices. Align all checkbox marks and make each complete label row tappable.

For the sample, use a fluid white panel up to 268px wide with 18px padding, 19px corners and a soft shadow. Use 12px between rows, 8px between adjacent controls and 6px from labels to fields. Use 16px field text, 44px minimum action targets and a clear 2px focus ring. Let content wrap without clipping.

Jakob's law — Use square checkboxes to show that several topics can be selected.

Check the interaction. Test Space, label clicks and the indeterminate state.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Radio group (`c47`)

`$kitty-components build c47` · `/kitty-components build c47`

Build a reusable “Radio group” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Use a fieldset with two full-width labeled radio rows. Let Standard and Express update the displayed delivery price.

Align each delivery radio with its label and trailing price. Keep Standard and Express in separate rows with Free and $5 right-aligned.

For the sample, use a fluid white panel up to 268px wide with 18px padding, 19px corners and a soft shadow. Use 12px between rows, 8px between adjacent controls and 6px from labels to fields. Use 16px field text, 44px minimum action targets and a clear 2px focus ring. Let content wrap without clipping.

Law of common region — Keep both delivery methods under a single legend to signal one decision.

Check the interaction. Keep exactly one choice selected and allow arrow keys.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Select (`c48`)

`$kitty-components build c48` · `/kitty-components build c48`

Build a reusable “Select” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Use a labeled Delivery day select with three weekdays and a clearly marked current value. Use an anchored dropdown, preserve native fallback and confirm the scheduled day below.

Use a full-width trigger with a trailing chevron. Anchor the Monday, Wednesday and Friday list to it, distinguishing keyboard focus from the selected checkmark.

For the sample, use a fluid white panel up to 268px wide with 18px padding, 19px corners and a soft shadow. Use 12px between rows, 8px between adjacent controls and 6px from labels to fields. Use 16px field text, 44px minimum action targets and a clear 2px focus ring. Let content wrap without clipping.

Recognition over recall — Display the selected day when the list is closed.

Check the interaction. Support typeahead, arrows, Escape and keyboard selection.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Multiselect (`c49`)

`$kitty-components build c49` · `/kitty-components build c49`

Build a reusable “Multiselect” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Build a Topics dropdown containing three independent checkboxes. Reflect choices in the trigger and keep it open for multiple selections. Include Done.

Keep the selection summary visible above Art, Music and Travel. Align the checkbox rows and separate Done from the last choice.

For the sample, use a fluid white panel up to 268px wide with 18px padding, 19px corners and a soft shadow. Use 12px between rows, 8px between adjacent controls and 6px from labels to fields. Use 16px field text, 44px minimum action targets and a clear 2px focus ring. Let content wrap without clipping.

Progressive disclosure — Reveal the full checklist on demand while keeping the selected topics visible.

Check the interaction. Retain choices on dismissal and allow keyboard toggling.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Combobox (`c50`)

`$kitty-components build c50` · `/kitty-components build c50`

Build a reusable “Combobox” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Build an editable City combobox filtering local suggestions. Keep focus in the field, highlight the active result, support arrows and Enter, and show an empty state.

Match the suggestion panel to the City input width. Keep the active city in view and display the empty message in the same region.

For the sample, use a fluid white panel up to 268px wide with 18px padding, 19px corners and a soft shadow. Use 12px between rows, 8px between adjacent controls and 6px from labels to fields. Use 16px field text, 44px minimum action targets and a clear 2px focus ring. Let content wrap without clipping.

Hick's law — Narrow the list with each keystroke to reduce the number of cities to scan.

Check the interaction. Test pointer choice, Escape, Tab and accessible active option announcements.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Slider (`c51`)

`$kitty-components build c51` · `/kitty-components build c51`

Build a reusable “Slider” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Connect a labeled native range input to a live zoom percentage and cropped landscape preview. Offer 100 to 180 percent in 5 percent steps.

Put the landscape above the slider and show the zoom percentage below the track. Start at 115% and step by 5% from 100% to 180%.

For the sample, use a fluid white panel up to 268px wide with 18px padding, 19px corners and a soft shadow. Use 12px between rows, 8px between adjacent controls and 6px from labels to fields. Use 16px field text, 44px minimum action targets and a clear 2px focus ring. Let content wrap without clipping.

Fitts's law — Make the full track draggable with enough vertical space for a fingertip.

Check the interaction. Arrow keys must change both preview and readout.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Bottom navigation — Minimal clean (`p11`)

`$kitty-components build p11` · `/kitty-components build p11`

Build a reusable “Bottom navigation — Minimal clean” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Build mobile bottom navigation. A full-width white bar with a fine divider. Stack each outline icon above a short label. Use blue, a heavier stroke and bold text for the current destination.

Separate the white bar from content with a hairline. Center each icon 4px above a 12px label and use a bold blue current label.

Use Home, Search, Saved, Inbox and Profile. Selecting a destination updates both the active control and the visible content.

Use 3–5 primary destinations in a named navigation landmark. Mark the current link with aria-current=page and a visible cue beyond color. Give every icon a clear name and show short labels wherever the icon could be ambiguous. Keep tap targets at least 48 × 48 CSS pixels and show keyboard focus. Add env(safe-area-inset-bottom, 0px) below the controls and reserve space so the bar never covers the final item.

Check the interaction. Can you identify the current page without color?

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Bottom navigation — Floating pill (`p12`)

`$kitty-components build p12` · `/kitty-components build p12`

Build a reusable “Bottom navigation — Floating pill” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Build mobile bottom navigation. A white capsule floats above the bottom edge. Inset the capsule on both sides. Use a soft shadow and reserve space for the bar, its gap and the safe area.

Inset the white pill by 8px with 6px padding, 40px corners and a soft shadow. Keep the outer destinations clear of the curve.

Use Home, Search, Saved, Inbox and Profile. Selecting a destination updates both the active control and the visible content.

Use 3–5 primary destinations in a named navigation landmark. Mark the current link with aria-current=page and a visible cue beyond color. Give every icon a clear name and show short labels wherever the icon could be ambiguous. Keep tap targets at least 48 × 48 CSS pixels and show keyboard focus. Add env(safe-area-inset-bottom, 0px) below the controls and reserve space so the bar never covers the final item.

Check the interaction. Scroll to the end. Is the final action fully reachable?

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Bottom navigation — Pill highlight (`p13`)

`$kitty-components build p13` · `/kitty-components build p13`

Build a reusable “Bottom navigation — Pill highlight” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Build mobile bottom navigation. A soft blue shape surrounds the active icon and label. Keep equal columns and move the tint to the current item. Pair it with a heavier label and icon.

Use a pale blue active tile with 14px corners behind both icon and label. Change tint over 140ms without resizing the tab.

Use Home, Search, Saved, Inbox and Profile. Selecting a destination updates both the active control and the visible content.

Use 3–5 primary destinations in a named navigation landmark. Mark the current link with aria-current=page and a visible cue beyond color. Give every icon a clear name and show short labels wherever the icon could be ambiguous. Keep tap targets at least 48 × 48 CSS pixels and show keyboard focus. Add env(safe-area-inset-bottom, 0px) below the controls and reserve space so the bar never covers the final item.

Check the interaction. Do labels stay still during rapid changes?

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Bottom navigation — Center action button (`p14`)

`$kitty-components build p14` · `/kitty-components build p14`

Build a reusable “Bottom navigation — Center action button” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Build mobile bottom navigation. Tap the raised plus to see quick actions for the current page. Place a named Create button between two pairs of links. Open a compact group of labeled actions above the bar. Offer Add print, New album and Save pair in the gallery demo. Only open a picker after Add print. Keep the current page selected and return focus to the plus on dismissal. Support a second tap and Escape.

Raise the circular blue 48px plus by 22px. Keep the action menu clear of the other destinations. Never open a text field on the first tap.

Use Home, Search, Create, Inbox and Profile. Create opens a menu of actions and preserves the current destination.

Use 3–5 primary destinations in a named navigation landmark. Mark the current link with aria-current=page and a visible cue beyond color. Give every icon a clear name and show short labels wherever the icon could be ambiguous. Keep tap targets at least 48 × 48 CSS pixels and show keyboard focus. Add env(safe-area-inset-bottom, 0px) below the controls and reserve space so the bar never covers the final item.

Check the interaction. Can you choose an action or close the options without changing pages or opening the keyboard?

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Bottom navigation — Glassmorphism (`p15`)

`$kitty-components build p15` · `/kitty-components build p15`

Build a reusable “Bottom navigation — Glassmorphism” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Build mobile bottom navigation. A translucent capsule lets soft background color through. Use a light tinted surface, a thin highlight and localized backdrop blur. Provide an opaque fallback for unsupported blur or reduced transparency.

Use a translucent light pill with a 12px backdrop blur and fine rim. Provide a solid fallback and test label contrast over every background.

Use Home, Search, Saved, Inbox and Profile. Selecting a destination updates both the active control and the visible content.

Use 3–5 primary destinations in a named navigation landmark. Mark the current link with aria-current=page and a visible cue beyond color. Give every icon a clear name and show short labels wherever the icon could be ambiguous. Keep tap targets at least 48 × 48 CSS pixels and show keyboard focus. Add env(safe-area-inset-bottom, 0px) below the controls and reserve space so the bar never covers the final item.

Check the interaction. Check contrast against both light and dark content with blur off.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Bottom navigation — Tab indicator (`p16`)

`$kitty-components build p16` · `/kitty-components build p16`

Build a reusable “Bottom navigation — Tab indicator” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Build mobile bottom navigation. A short blue line follows the current destination. Center a thin marker above the current icon. Reserve its space and mirror its position in RTL. Skip movement with reduced motion.

Center a 3px blue indicator across half the active slot at the top edge. Move it in 180ms, mirror in RTL and skip travel for reduced motion.

Use Home, Search, Saved, Inbox and Profile. Selecting a destination updates both the active control and the visible content.

Use 3–5 primary destinations in a named navigation landmark. Mark the current link with aria-current=page and a visible cue beyond color. Give every icon a clear name and show short labels wherever the icon could be ambiguous. Keep tap targets at least 48 × 48 CSS pixels and show keyboard focus. Add env(safe-area-inset-bottom, 0px) below the controls and reserve space so the bar never covers the final item.

Check the interaction. Does the marker stay centered after resizing or reversing direction?

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Bottom navigation — iOS dock (`p17`)

`$kitty-components build p17` · `/kitty-components build p17`

Build a reusable “Bottom navigation — iOS dock” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Build mobile bottom navigation. A softly rounded translucent dock groups the destinations. Use a pale neutral tint, continuous rounded corners and a subtle border. Keep clear of the gesture area and fall back to a solid surface.

Inset a translucent neutral dock with 20px corners. Align the five icon and label stacks and leave the home indicator unobstructed.

Use Home, Search, Saved, Inbox and Profile. Selecting a destination updates both the active control and the visible content.

Use 3–5 primary destinations in a named navigation landmark. Mark the current link with aria-current=page and a visible cue beyond color. Give every icon a clear name and show short labels wherever the icon could be ambiguous. Keep tap targets at least 48 × 48 CSS pixels and show keyboard focus. Add env(safe-area-inset-bottom, 0px) below the controls and reserve space so the bar never covers the final item.

Check the interaction. Check home indicator clearance in portrait and landscape.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Bottom navigation — Dark + expanding label (`p18`)

`$kitty-components build p18` · `/kitty-components build p18`

Build a reusable “Bottom navigation — Dark + expanding label” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Build mobile bottom navigation. A white capsule expands to reveal the selected label on a dark bar. Keep accessible names on every item. Reveal the current label beside its icon. Stack labels below icons when space is tight. Keep focus visible and respect reduced motion.

Use a near-black capsule and an 88px white current pill. Reveal the active label over 160ms. Below 284px use a compact layout and preserve accessible names.

Use Home, Search, Saved, Inbox and Profile. Selecting a destination updates both the active control and the visible content.

Use 3–5 primary destinations in a named navigation landmark. Mark the current link with aria-current=page and a visible cue beyond color. Give every icon a clear name and show short labels wherever the icon could be ambiguous. Keep tap targets at least 48 × 48 CSS pixels and show keyboard focus. Add env(safe-area-inset-bottom, 0px) below the controls and reserve space so the bar never covers the final item.

Check the interaction. Try every destination with a keyboard and check the longest label at narrow widths.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Navigation menus — Mega menu (`c5`)

`$kitty-components build c5` · `/kitty-components build c5`

Build a reusable “Mega menu” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Open a wide floating navigation panel beneath Shop collections. Lay out Home, Accessories and Paper as three columns with three destinations each. Add an illustrated New arrivals link in a fourth column. Reflow into two columns on phones and keep every destination reachable. Support keyboard navigation, Escape and outside dismissal. On selection show the collection, a product and its price, then restore focus.

Use a panel up to 790px wide with three aligned link columns and a distinct feature area. Collapse columns into a single reading order on narrow screens.

Check the interaction. Can you reach every group by keyboard and return to the menu button with Escape?

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Navigation menus — Hamburger menu (`c8`)

`$kitty-components build c8` · `/kitty-components build c8`

Build a reusable “Hamburger menu” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Open a full-height navigation panel from the right with prominent Work, About and Contact links and a labeled close button. Show the selected page content and return focus to the menu trigger on dismissal. Support Escape and outside clicks.

Use a full-height side panel with a separate close control and generously spaced 30px navigation links. Allow scrolling on short screens.

Check the interaction. Can a screen reader tell if the menu is open? Keep key links visible when space allows.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Breadcrumbs (`c16`)

`$kitty-components build c16` · `/kitty-components build c16`

Build a reusable “Breadcrumbs” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Show Shop, Bags and Totes in order with small decorative chevrons. Show only the path to the current level. Offer child collections below it and show the product at the final level. Make each level navigable, update the summary and current page marker together and preserve keyboard access and readable labels on narrow screens.

Align separators to the text baseline. Wrap at path boundaries and visually distinguish the current destination without relying on color alone.

Check the interaction. Mark the current page and test that each link leads to the right section.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Pagination (`c18`)

`$kitty-components build c18` · `/kitty-components build c18`

Build a reusable “Pagination” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Show Invoices, “Showing 1–10 of 40” and four numbered buttons. Start on page one, mark only the current page and replace the visible invoices and range on selection. Use ten items per page, handle partial and empty pages, retain filters and announce the updated range.

Place the invoice range above four evenly spaced 44px controls. Use a filled current page and a separate focus outline.

Check the interaction. Can you tell which page you’re on? Do filters stay in place when you switch pages?

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Tabs (`c52`)

`$kitty-components build c52` · `/kitty-components build c52`

Build a reusable “Tabs” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Build Overview, Files and Notes tabs for one project. Underline the selected tab and show only its associated panel. Use linked tab and tabpanel roles with roving focus.

Give Overview, Files and Notes equal room above the panel. Use a 2px active underline and keep the strip stationary as panels change.

For the sample, use a fluid white panel up to 268px wide with 18px padding, 19px corners and a soft shadow. Use 12px between rows, 8px between adjacent controls and 6px from labels to fields. Use 16px field text, 44px minimum action targets and a clear 2px focus ring. Let content wrap without clipping.

Law of proximity — Place the selected tab directly above its content.

Check the interaction. Support arrows, Home and End without losing focus.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Navigation bar (`c53`)

`$kitty-components build c53` · `/kitty-components build c53`

Build a reusable “Navigation bar” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Place Home, Prints and Studio links in a horizontal navigation landmark. Change the sample page on selection and mark the current destination visually and with aria-current.

Align Home, Prints and Studio in a horizontal row above an 84px preview. Distinguish the current page from keyboard focus.

For the sample, use a fluid white panel up to 268px wide with 18px padding, 19px corners and a soft shadow. Use 12px between rows, 8px between adjacent controls and 6px from labels to fields. Use 16px field text, 44px minimum action targets and a clear 2px focus ring. Let content wrap without clipping.

Jakob's law — Keep the navigation in a fixed position within the preview as pages change.

Check the interaction. Keep navigation visible while content changes.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Sidebar (`c54`)

`$kitty-components build c54` · `/kitty-components build c54`

Build a reusable “Sidebar” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Create a compact vertical navigation rail beside a workspace preview. Use named icons for Projects, Files and Team. Show the active item and update its adjacent content.

Keep a vertical rail of 44px square icon targets 12px from the content. Let the content shrink and wrap before reducing the rail.

For the sample, use a fluid white panel up to 268px wide with 18px padding, 19px corners and a soft shadow. Use 12px between rows, 8px between adjacent controls and 6px from labels to fields. Use 16px field text, 44px minimum action targets and a clear 2px focus ring. Let content wrap without clipping.

Law of common region — Group the destinations in a persistent rail beside the changing content.

Check the interaction. Expose the current page and provide keyboard focus.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Toast notification (`c4`)

`$kitty-components build c4` · `/kitty-components build c4`

Build a reusable “Toast notification” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Add a Weekly digest card with Subscribe. On success show a compact floating message with a check icon, “Subscribed” and a labeled close button. Fade and slide up 15px over 350ms, then reverse in 180ms after about three seconds or on dismissal. Replace duplicates, pause while focused or hovered and announce politely without moving focus.

Float the charcoal toast 24px above the bottom safe area with 12px corners. Keep the message and Undo separated and allow text to wrap.

Check the interaction. Can a screen reader announce the message while you keep typing? Keep important errors visible.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Skeleton screen (`c17`)

`$kitty-components build c17` · `/kitty-components build c17`

Build a reusable “Skeleton screen” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Show an avatar, name and team above Reload profile. While loading, keep the row's exact footprint and replace its contents with a softly rounded placeholder and a slow light sweep. Mark the row busy and prevent repeat requests. Restore the profile with a short fade or show a retry action on failure. Use a simulated delay only in the standalone example.

Match the placeholder circle and both text bars to the loaded avatar and baselines. Keep the reload action in the same position throughout.

Check the interaction. Does the page stay still when loading ends? Screen readers should skip the shapes.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Badges (`c19`)

`$kitty-components build c19` · `/kitty-components build c19`

Build a reusable “Badges” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Put a compact count badge beside Notifications with a bell and a readable summary such as Three unread. Let users mark individual messages read. Mark all as read hides the badge, changes the summary to All caught up and offers Undo. Restore the previous count on undo. Keep the summary and accessible count synchronized.

Keep the badge snug beside its label. Use tabular digits and horizontal padding so a two-digit count fits without overlapping the bell.

Check the interaction. Can people tell what the number means without seeing its color?

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Empty state (`c20`)

`$kitty-components build c20` · `/kitty-components build c20`

Build a reusable “Empty state” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Show an open folder icon, “No projects yet”, a short invitation and Create project. Ask for a project name in a dialog, defaulting to Untitled project. After creation replace the empty view with a folder row showing the chosen name, a creation time and a Remove action. Return to the empty state when the final item is removed. Preserve real deletion safeguards and move focus to the next usable action.

Center the folder above the title and supporting line. Leave 12px before the action and maintain the same gap below the project name field.

Check the interaction. Offer Create project for a new workspace or Clear filters for a search with no matches.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Device status (`c27`)

`$kitty-components build c27` · `/kitty-components build c27`

Build a reusable “Device status” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Show a coffee machine with water in ml and beans in grams, two labeled meters and a Brew button. Simulate a cup using 150 ml and 15 g. Show brewing, completion and refill states. Use local fixtures and never contact a real device. Prevent repeated starts and explain how to recover when supplies run out.

Use a dark surface with high-contrast labels and aligned values above two equal-width meters. Leave clear space between the second meter and Brew.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Inline alert (`c55`)

`$kitty-components build c55` · `/kitty-components build c55`

Build a reusable “Inline alert” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Show a local sync warning with a short explanation and Retry. Replace it with a success confirmation and allow replay.

Group the status icon with Sync paused and its explanation. Leave a separate action row for Retry or Replay and keep feedback in place.

For the sample, use a fluid white panel up to 268px wide with 18px padding, 19px corners and a soft shadow. Use 12px between rows, 8px between adjacent controls and 6px from labels to fields. Use 16px field text, 44px minimum action targets and a clear 2px focus ring. Let content wrap without clipping.

Law of proximity — Keep the retry action next to the explanation of the problem.

Check the interaction. Use words and an icon for each state and announce the result.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Progress bar (`c56`)

`$kitty-components build c56` · `/kitty-components build c56`

Build a reusable “Progress bar” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Create a labeled progress element for exporting four prints. Advance a local simulation in steps, show the count and support pause, resume and replay.

Place the completed print count below the controls. Place the bar between the count and Pause, Resume or Replay and keep the track width stable.

For the sample, use a fluid white panel up to 268px wide with 18px padding, 19px corners and a soft shadow. Use 12px between rows, 8px between adjacent controls and 6px from labels to fields. Use 16px field text, 44px minimum action targets and a clear 2px focus ring. Let content wrap without clipping.

Goal-gradient effect — Show the number of completed prints so the remaining work is easy to estimate.

Check the interaction. Keep the visible count and accessible progress value in sync.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Loading spinner (`c57`)

`$kitty-components build c57` · `/kitty-components build c57`

Build a reusable “Loading spinner” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Use a Load preview control to simulate a short wait with an indeterminate spinner and text. Replace it with the print and support reloading.

Reserve the print frame while loading. Center a spinner with readable status during the 900ms delay and keep the reload action stationary.

For the sample, use a fluid white panel up to 268px wide with 18px padding, 19px corners and a soft shadow. Use 12px between rows, 8px between adjacent controls and 6px from labels to fields. Use 16px field text, 44px minimum action targets and a clear 2px focus ring. Let content wrap without clipping.

Aesthetic-usability effect — Pair the moving indicator with a steady text label that also works without motion.

Check the interaction. Show a static status with reduced motion and prevent repeat loads.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Panels & dialogs — Bottom sheet (`c1`)

`$kitty-components build c1` · `/kitty-components build c1`

Build a reusable “Bottom sheet” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Show a Studio tee card with price, material and Choose size. Slide a rounded sheet up from the bottom over a dim backdrop in 280ms. Include a close button, heading, helper text, XS through XL radios with M selected, Cancel and Add to bag. Slide out in 150ms. On success show the chosen size and Undo. Keep focus inside, support Escape and outside dismissal, restore focus, lock background scrolling and respect safe areas.

Constrain the sheet to 410px, round its top corners to 22px and leave room for the bottom safe area. Keep the size choices together above the full-width action.

Check the interaction. Can you close it with a button? When you scroll inside, does the page behind it stay still?

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Panels & dialogs — Drawer (`c2`)

`$kitty-components build c2` · `/kitty-components build c2`

Build a reusable “Drawer” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Show a bag summary with item count, total and View bag. Slide a full-height panel in from the right over a dim backdrop in 280ms and out in 150ms. Include a heading, item thumbnail, name, variant, price, close button, Cancel and Save for later. On success show confirmation and Undo. Allow scrolling inside, contain focus, support Escape and backdrop dismissal and return focus when closed.

Anchor the drawer to the trailing edge at full viewport height. Give bag rows 20px of breathing room and let the item list scroll independently of checkout.

Check the interaction. Press Escape. Does focus return to the button that opened it? If the drawer blocks the page, check that the page stays still.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Panels & dialogs — Modal dialog (`c3`)

`$kitty-components build c3` · `/kitty-components build c3`

Build a reusable “Modal dialog” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Show a draft card with title, page count and Publish draft. Open a centered rounded modal with a close button, “Publish your draft?”, the document name and who will see it. Focus Cancel first and offer Publish. Dim the background, contain focus and scrolling, and support Escape and outside dismissal. On success show Draft published and Undo. On cancel return focus without changing the draft.

Center a dialog up to 410px wide. Use a 23px heading, a short summary and a separate action row with Cancel first. Stack actions if they would clip.

Check the interaction. Give it a clear title. Tab should stay inside until you close it, then focus should return to the opener.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Contextual help — Popover (`c6`)

`$kitty-components build c6` · `/kitty-components build c6`

Build a reusable “Popover” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Place a clock icon and chevron beside Remind me. Open a compact anchored list below it with In 10 minutes, This evening and Tomorrow. Slide in gently over 190ms. On selection set the reminder, show the chosen time on the trigger and close. Allow Escape and outside dismissal without changing the choice. Keep the list in view.

Leave 8px between trigger and panel. Use at least 44px per option and flip the panel when space below is limited.

Check the interaction. Try clicking outside and pressing Escape. Make sure the panel fits near screen edges.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Contextual help — Tooltip (`c7`)

`$kitty-components build c7` · `/kitty-components build c7`

Build a reusable “Tooltip” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Use a round bookmark icon button. On hover or keyboard focus fade in a small dark “Save article” tooltip above it over 120ms. Activating toggles the bookmark and changes the hint to Saved. Keep an accessible button name and pressed state, allow Escape to hide the hint and make the action clear on touch.

Center the short dark label above the round control with a small gap. Keep the label inside the viewport and clear of the pointer.

Check the interaction. Can you see the hint with Tab? Keep essential instructions visible without it.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Context menu (`c58`)

`$kitty-components build c58` · `/kitty-components build c58`

Build a reusable “Context menu” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Offer a visible More actions control and right-click on a named sample file. Open an anchored menu with Rename and Duplicate. Show an editable name or the duplicate locally.

Align a file icon, Cover.pdf and a 44px More actions button with 8px gaps. Anchor the menu to the trigger. For Rename, put File name 6px above the field. Leave 12px below the field before equal-width Cancel and Save buttons spaced 8px apart. Trim the name, reject blank input inline and limit it to 30 characters. Enter saves. Cancel or Escape keeps the prior name and returns focus to the trigger. Put the duplicate below a divider with 12px clearance and announce the result.

For the sample, use a fluid white panel up to 268px wide with 18px padding, 19px corners and a soft shadow. Use 12px between rows, 8px between adjacent controls and 6px from labels to fields. Use 16px field text, 44px minimum action targets and a clear 2px focus ring. Let content wrap without clipping.

Recognition over recall — Expose the same file actions through a visible button and the context menu.

Check the interaction. Support keyboard opening, arrow navigation, Escape and focus return.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Storage breakdown (`c24`)

`$kitty-components build c24` · `/kitty-components build c24`

Build a reusable “Storage breakdown” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Show 80 of 100 GB used. Draw a segmented horizontal meter for Photos 48 GB, Video 24 GB and Docs 8 GB. Keep the remaining 20 GB visible. Select a labeled category to show its size and file count, with a clear selected state. Make the values readable without color and include free space in the scale.

Use an 11px rounded meter with proportional segments and a label for each. Align amounts along the trailing edge of the legend.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Transaction history (`c30`)

`$kitty-components build c30` · `/kitty-components build c30`

Build a reusable “Transaction history” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Show recent activity as rows with a plain merchant name above the date and a right-aligned signed currency amount. Show two purchases of $14.10 and $22.50 and a $100 credit. Let people expand the list and collapse it again. Use tabular digits. Keep dates and amounts clear without color. Preserve tables where column comparison matters.

Pair each merchant with a muted date underneath. Allow the name to wrap and keep signed tabular amounts right-aligned on one line.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Sortable table (`c59`)

`$kitty-components build c59` · `/kitty-components build c59`

Build a reusable “Sortable table” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Use a semantic table with three print names and sales. Make both column headers buttons. Sort text alphabetically and quantities numerically with a visible direction marker.

Align print names to the start and numeric sales to the end. Reserve space for the sort arrow inside each sortable heading.

For the sample, use a fluid white panel up to 268px wide with 18px padding, 19px corners and a soft shadow. Use 12px between rows, 8px between adjacent controls and 6px from labels to fields. Use 16px field text, 44px minimum action targets and a clear 2px focus ring. Let content wrap without clipping.

Law of similarity — Align values of the same kind so readers can scan down a column.

Check the interaction. Set aria-sort on the active column only.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Avatar (`c60`)

`$kitty-components build c60` · `/kitty-components build c60`

Build a reusable “Avatar” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Show a landscape avatar alongside the account name and a status dot with a text equivalent. Offer an initials fallback and a way to restore the image.

Use a 48px circular avatar with centered initials. Place the presence dot beside Online under the name. Offer a switch between the photo and initials.

For the sample, use a fluid white panel up to 268px wide with 18px padding, 19px corners and a soft shadow. Use 12px between rows, 8px between adjacent controls and 6px from labels to fields. Use 16px field text, 44px minimum action targets and a clear 2px focus ring. Let content wrap without clipping.

Recognition over recall — Keep the account name next to both the photo and the initials.

Check the interaction. Keep the name available with either representation.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### List (`c61`)

`$kitty-components build c61` · `/kitty-components build c61`

Build a reusable “List” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Use a semantic list of three project tasks. Each row toggles completion using a labeled checkbox. Update the completed count and strike through completed titles.

Align all three checkbox rows on a shared axis. Let names wrap within their rows and keep the completion count separate.

For the sample, use a fluid white panel up to 268px wide with 18px padding, 19px corners and a soft shadow. Use 12px between rows, 8px between adjacent controls and 6px from labels to fields. Use 16px field text, 44px minimum action targets and a clear 2px focus ring. Let content wrap without clipping.

Law of proximity — Keep each checkbox and its title in one tappable row.

Check the interaction. Keep rows stable when a task is completed.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Date picker (`c62`)

`$kitty-components build c62` · `/kitty-components build c62`

Build a reusable “Date picker” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Pair a labeled native date control with a localized written date and a Today shortcut. Keep the selected day in local time.

Start on tomorrow in local time. Leave a full row gap before Today and show the written date below the button.

For the sample, use a fluid white panel up to 268px wide with 18px padding, 19px corners and a soft shadow. Use 12px between rows, 8px between adjacent controls and 6px from labels to fields. Use 16px field text, 44px minimum action targets and a clear 2px focus ring. Let content wrap without clipping.

Jakob's law — Use the platform calendar so people can use familiar date controls.

Check the interaction. Clear the field and check the empty state without shifting dates.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Time picker (`c63`)

`$kitty-components build c63` · `/kitty-components build c63`

Build a reusable “Time picker” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Create a labeled native time control with a live local time summary and a shortcut to add 15 minutes.

Start at 09:30. Put the formatted time below the 15-minute shortcut and handle rollover through midnight.

For the sample, use a fluid white panel up to 268px wide with 18px padding, 19px corners and a soft shadow. Use 12px between rows, 8px between adjacent controls and 6px from labels to fields. Use 16px field text, 44px minimum action targets and a clear 2px focus ring. Let content wrap without clipping.

Jakob's law — Use the platform clock and its local time conventions.

Check the interaction. Handle midnight rollover and blank input.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Color picker (`c64`)

`$kitty-components build c64` · `/kitty-components build c64`

Build a reusable “Color picker” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Pair a native color control with an editable hexadecimal value and a matching swatch. Show an inline correction for invalid values.

Pair a 62px color swatch with the editable hex value. Keep the last valid swatch visible while the value is incomplete.

For the sample, use a fluid white panel up to 268px wide with 18px padding, 19px corners and a soft shadow. Use 12px between rows, 8px between adjacent controls and 6px from labels to fields. Use 16px field text, 44px minimum action targets and a clear 2px focus ring. Let content wrap without clipping.

Aesthetic-usability effect — Keep a large preview in sync with both ways of entering a color.

Check the interaction. Keep the last valid color visible during edits.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Date range picker (`c65`)

`$kitty-components build c65` · `/kitty-components build c65`

Build a reusable “Date range picker” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Show two labeled date controls and calculate the number of nights between them. Require an end after the start and report invalid ranges inline.

Stack the start and end date fields with distinct labels. Place the night count or validation message below both fields.

For the sample, use a fluid white panel up to 268px wide with 18px padding, 19px corners and a soft shadow. Use 12px between rows, 8px between adjacent controls and 6px from labels to fields. Use 16px field text, 44px minimum action targets and a clear 2px focus ring. Let content wrap without clipping.

Law of proximity — Keep the two dates together and show their duration immediately below.

Check the interaction. Check missing dates, reversed dates and daylight-saving boundaries.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### File upload (`c66`)

`$kitty-components build c66` · `/kitty-components build c66`

Build a reusable “File upload” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Build an accessible file chooser for one PNG or JPEG up to 5 MB. Allow drop or browse, show name and size, and offer Remove. Keep the preview local and send nothing.

Give the dashed drop area a clear inset. Show the local file name and size above Remove with a 12px gap. Wrap long names.

For the sample, use a fluid white panel up to 268px wide with 18px padding, 19px corners and a soft shadow. Use 12px between rows, 8px between adjacent controls and 6px from labels to fields. Use 16px field text, 44px minimum action targets and a clear 2px focus ring. Let content wrap without clipping.

Progressive disclosure — Show file details and removal only after a valid selection.

Check the interaction. Reject unsupported or oversized files and allow reselection.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Interactive data card (`c26`)

`$kitty-components build c26` · `/kitty-components build c26`

Build a reusable “Interactive data card” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Pair a flat ring chart with March spending of $800. Let people select Rent $480, Food $200 or Travel $120 to see its percentage and amount. Keep the total in view, highlight the chosen segment and announce the new value. Make the numbers add up and expose the same values without a chart.

Align a 65px ring with the spending total. Keep category names and amounts in stable columns while the selected segment changes.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Accordion with flipping chevron (`c9`)

`$kitty-components build c9` · `/kitty-components build c9`

Build a reusable “Accordion with flipping chevron” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Put a truck icon, Delivery times and a downward chevron in one heading button. Reveal shipping and tracking details below it. Turn the chevron 180 degrees as the panel opens over 220ms. Reverse both together on close, even halfway through. Drive the panel and arrow from one expanded state. Support Enter and Space, keep focus on the heading and keep collapsed content out of the tab order.

Align the truck, heading and trailing chevron on one row. Indent the answer to the heading and reserve space for the chevron when the title wraps.

Check the interaction. Can you open and close it with Enter or Space? Does a screen reader announce the change?

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Carousel (`c13`)

`$kitty-components build c13` · `/kitty-components build c13`

Build a reusable “Carousel” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Show one landscape print between labeled previous and next arrows. Below it show the title and position, starting with “Lavender Hills · 1 of 3”, then Orange Sky and Glacier Lake. Wrap in both directions and support swiping and arrow keys. Fade each new picture in from 14px to the appropriate side over 230ms. Keep focus on the controls and announce the new caption.

Keep both arrow targets at least 44px wide. Crop each print to the same frame and reserve a separate line for the caption and position.

Check the interaction. Can you move both ways without swiping? Keep the main actions visible.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Story viewer (`c31`)

`$kitty-components build c31` · `/kitty-components build c31`

Build a reusable “Story viewer” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Show three illustrated story thumbnails with names. Open the chosen image with its author, a position indicator, previous, next and close controls over a dark fade. Mark viewed stories with text, support Escape and restore focus to the opener. Support keyboard controls, readable overlays and manual navigation without autoplay. Use a large modal viewer with left and right arrow keys.

Use equal thumbnail frames and aligned captions. Keep the author, position and close control legible over the story with a shaded edge.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Product card (`c67`)

`$kitty-components build c67` · `/kitty-components build c67`

Build a reusable “Product card” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Show a landscape print, name, price and Add to bag button. Replace it with quantity controls and a live line total. Removing the last unit restores Add to bag.

Use an 84px landscape frame above Sunset and its $24 price. Separate the purchase action from the product details.

For the sample, use a fluid white panel up to 268px wide with 18px padding, 19px corners and a soft shadow. Use 12px between rows, 8px between adjacent controls and 6px from labels to fields. Use 16px field text, 44px minimum action targets and a clear 2px focus ring. Let content wrap without clipping.

Law of common region — Keep the product, price and purchase controls together as quantity changes.

Check the interaction. Keep totals consistent and preserve keyboard focus.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Pricing card (`c68`)

`$kitty-components build c68` · `/kitty-components build c68`

Build a reusable “Pricing card” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Create a Studio plan with Monthly and Yearly options. Display the price for the entire billing period, one benefit and a confirmation action for the selected plan.

Emphasize the Studio price below the billing selector. Keep $12 per month and $120 per year on the same baseline when switching.

For the sample, use a fluid white panel up to 268px wide with 18px padding, 19px corners and a soft shadow. Use 12px between rows, 8px between adjacent controls and 6px from labels to fields. Use 16px field text, 44px minimum action targets and a clear 2px focus ring. Let content wrap without clipping.

Default effect — Display the initial billing period and its full price before confirmation.

Check the interaction. State the billing period explicitly and make no real purchase.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Notification card (`c69`)

`$kitty-components build c69` · `/kitty-components build c69`

Build a reusable “Notification card” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Show a sender, a shared-file message, relative time and read status. Provide a reversible Mark read control and distinguish unread content with a dot and text.

Align the unread dot with the sender. Let the shared file name wrap and put the read action below the message and timestamp.

For the sample, use a fluid white panel up to 268px wide with 18px padding, 19px corners and a soft shadow. Use 12px between rows, 8px between adjacent controls and 6px from labels to fields. Use 16px field text, 44px minimum action targets and a clear 2px focus ring. Let content wrap without clipping.

Law of proximity — Keep the read action inside the message it affects.

Check the interaction. Update both the visual cue and action label.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Statistics card (`c70`)

`$kitty-components build c70` · `/kitty-components build c70`

Build a reusable “Statistics card” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Show Visits with a large value, a short comparison and a compact bar chart. Switch between 7 and 30 days and update all three elements.

Keep Visits and its value above a 54px chart. Use the same plot area for the 7-day and 30-day views.

For the sample, use a fluid white panel up to 268px wide with 18px padding, 19px corners and a soft shadow. Use 12px between rows, 8px between adjacent controls and 6px from labels to fields. Use 16px field text, 44px minimum action targets and a clear 2px focus ring. Let content wrap without clipping.

Law of Prägnanz — Use one prominent total and a simple chart for the trend.

Check the interaction. Label the time window and describe the trend in text.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Divider (`c71`)

`$kitty-components build c71` · `/kitty-components build c71`

Build a reusable “Divider” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Build two groups of workspace links separated by a semantic horizontal rule. Provide a compact spacing toggle to show the effect on both groups.

Use a 1px horizontal rule between related groups. Maintain equal spacing on both sides of the rule when compact mode changes.

For the sample, use a fluid white panel up to 268px wide with 18px padding, 19px corners and a soft shadow. Use 12px between rows, 8px between adjacent controls and 6px from labels to fields. Use 16px field text, 44px minimum action targets and a clear 2px focus ring. Let content wrap without clipping.

Law of proximity — Use more space between link groups than between links in a group.

Check the interaction. Keep the separator visible and leave the links usable.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Toolbar (`c72`)

`$kitty-components build c72` · `/kitty-components build c72`

Build a reusable “Toolbar” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Group Bold, Italic and Underline buttons in a named toolbar. Toggle the corresponding formatting on sample text with independent pressed states.

Keep Bold, Italic and Underline in one row with distinct pressed states. Separate the sample text from the toolbar by 12px.

For the sample, use a fluid white panel up to 268px wide with 18px padding, 19px corners and a soft shadow. Use 12px between rows, 8px between adjacent controls and 6px from labels to fields. Use 16px field text, 44px minimum action targets and a clear 2px focus ring. Let content wrap without clipping.

Law of similarity — Give all formatting controls the same shape and selected treatment.

Check the interaction. Support arrow navigation and visible keyboard focus.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Button group (`c73`)

`$kitty-components build c73` · `/kitty-components build c73`

Build a reusable “Button group” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Join zoom out, reset and zoom in buttons in one bordered group. Display the scale and apply it to a landscape. Clamp the range from 75 to 150 percent.

Place the joined controls below the image. Use 25% steps and a stable center reset width so three-digit values never move the outer buttons.

For the sample, use a fluid white panel up to 268px wide with 18px padding, 19px corners and a soft shadow. Use 12px between rows, 8px between adjacent controls and 6px from labels to fields. Use 16px field text, 44px minimum action targets and a clear 2px focus ring. Let content wrap without clipping.

Law of common region — Join the controls in one track so the shared zoom target is clear.

Check the interaction. Label each action and disable unavailable steps.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Collapsible panel (`c74`)

`$kitty-components build c74` · `/kitty-components build c74`

Build a reusable “Collapsible panel” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Use a native details element with an Advanced settings summary, directional chevron and editable export preferences. Preserve changes when collapsed.

Align the Advanced settings label and chevron in one disclosure row. Leave 4px above the expanded options and align the two checkbox labels.

For the sample, use a fluid white panel up to 268px wide with 18px padding, 19px corners and a soft shadow. Use 12px between rows, 8px between adjacent controls and 6px from labels to fields. Use 16px field text, 44px minimum action targets and a clear 2px focus ring. Let content wrap without clipping.

Progressive disclosure — Show the advanced settings only when requested and retain edits when closed.

Check the interaction. Verify Enter and Space on the summary and hide closed settings from Tab.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Currency converter (`c28`)

`$kitty-components build c28` · `/kitty-components build c28`

Build a reusable “Currency converter” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Stack a labeled editable amount and a read-only converted total. Offer USD, EUR and GBP selectors and a Swap button. Recalculate on input, selection or swap. Show the rate and use fixed sample values in the demo. Preserve precision until display and never initiate a transfer. Handle zero, missing amounts and invalid input. Identify sample rates clearly.

Align each currency selector with its amount. Place Swap between the rows with its own hit area and keep long totals inside the card.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.

### Gift card redemption (`c29`)

`$kitty-components build c29` · `/kitty-components build c29`

Build a reusable “Gift card redemption” component with working interactions. Use the project’s real content and handlers when integrating it. Treat the following names, values and preview dimensions as sample data and defaults.

Lead with $63.40 remaining of $100 on a deep red gift card. Offer Show code and Activity. Reveal a high-contrast barcode with clear margins and a grouped number with a copy action. Let people hide it again. Use a clearly labeled sample in the demo and the project’s approved barcode source in production. Keep existing reload and supported wallet actions available. Use fictional data for previews and keep redemption details hidden until requested.

Use a 32px balance on the red card and reserve 49px for the revealed barcode. Keep the readable code separate from the bars.

Return complete working code and a runnable usage example in the project’s framework. For an empty project, provide one self-contained HTML file with CSS and JavaScript. Keep sample data and local state in the example. Wire every control, support keyboard and touch, show focus and respect reduced motion.

Before implementing, check for applicable project instructions such as AGENTS.md. Follow those first, then the documented design system in DESIGN.md, theme configuration and design tokens, then existing components and global styles such as globals.css or global.css. Reuse matching components and follow the project’s typography, colors, spacing, corner radii and interaction conventions. Use example styling only where the project has no convention.
