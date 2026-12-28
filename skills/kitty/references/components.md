# Components

Identify whether the action blocks progress, how many options exist and what input devices are supported. Choose structure first. Pairings are optional. Unqualified pairing numbers refer to Transitions. When restricted to Components, use only the local guidance.

Numbers 1–20 match the original matrix. For #21–31, adapt illustrative values, labels and units to the product. Use #21 for field behavior, #22 for sizing by content and #23 for aligning a paired action. Icons and helper text are optional. Keep labels close, use visible focus, link errors, and keep text readable at zoom. Mobile web covers keyboard and autofill details. Use #24 for capacity, #26 for exploring proportions and #27 for device readiness. Use #31 when viewed status and returning to a story matter, otherwise use #13. Use the checks for the selected entries.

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
| 22 | **Field width** | The width of a field can hint at how much to type. | Stack labeled street, phone and postal code fields in descending widths. Let street fill the row, use a medium telephone field and a compact postal field. Use address autofill and allow letters where postcodes need them. Let each field shrink on phones. | Keep room for long values, local formats and zoom. |
| 23 | **Input and button alignment** | Matching heights make the field and its action feel connected. | Put a persistent Promo code label above an input and Apply button. Use a shared minimum height near 48px. Show a helpful message below, accept Enter and keep invalid entries editable. For a local demo let KITTY save $5 once on a $32 order. | Keep the row aligned when feedback wraps and stack it if space runs out. |
| 24 | **Storage breakdown** | Show what takes up space and how much is left. | Show 80 of 100 GB used. Draw a segmented horizontal meter for Photos 48 GB, Video 24 GB and Docs 8 GB. Keep the remaining 20 GB visible. Select a labeled category to show its size and file count, with a clear selected state. | Make the values readable without color and include free space in the scale. |
| 25 | **Profile actions** | Put the person’s name and availability next to the actions people need. | Show an avatar with initials fallback, name and availability. Offer labeled Message and Details actions. Open an editable local draft or show the contact’s role and time zone. Retain the draft when switching. Never send anything from the demo. | Respect privacy settings and keep a text fallback for missing photos. |
| 26 | **Interactive data card** | A total makes more sense when people can inspect its parts. | Pair a flat ring chart with March spending of $800. Let people select Rent $480, Food $200 or Travel $120 to see its percentage and amount. Keep the total in view, highlight the chosen segment and announce the new value. | Make the numbers add up and expose the same values without a chart. |
| 27 | **Device status** | Show what a device needs before someone tries to start it. | Show a coffee machine with water in ml and beans in grams, two labeled meters and a Brew button. Simulate a cup using 150 ml and 15 g. Show brewing, completion and refill states. Use local fixtures and never contact a real device. | Prevent repeated starts and explain how to recover when supplies run out. |
| 28 | **Currency converter** | Keep both currencies and the rate beside the amount. | Stack a labeled editable amount and a read-only converted total. Offer USD, EUR and GBP selectors and a Swap button. Recalculate on input, selection or swap. Show the rate and use fixed sample values in the demo. Preserve precision until display and never initiate a transfer. | Handle zero, missing amounts and invalid input. Identify sample rates clearly. |
| 29 | **Gift card redemption** | At checkout people need the balance and a code they can present quickly. | Lead with $63.40 remaining of $100 on a deep red gift card. Offer Show code and Activity. Reveal a high-contrast barcode with clear margins and a grouped number with a copy action. Let people hide it again. Use a clearly labeled sample in the demo and the project’s approved barcode source in production. Keep existing reload and supported wallet actions available. | Use fictional data for previews and keep redemption details hidden until requested. |
| 30 | **Transaction history** | Plain names and signed amounts make money in and out easier to scan. | Show recent activity as rows with a plain merchant name above the date and a right-aligned signed currency amount. Show two purchases of $14.10 and $22.50 and a $100 credit. Let people expand the list and collapse it again. Use tabular digits. | Keep dates and amounts clear without color. Preserve tables where column comparison matters. |
| 31 | **Story viewer** | Keep the story in view while people move between posts. | Show three illustrated story thumbnails with names. Open the chosen image with its author, a position indicator, previous, next and close controls over a dark fade. Mark viewed stories with text, support Escape and restore focus to the opener. | Support keyboard controls, readable overlays and manual navigation without autoplay. |
