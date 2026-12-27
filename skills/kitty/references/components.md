# Components

Identify whether the action blocks progress, how many options exist and what input devices are supported. Choose structure first. Pairings are optional. Unqualified pairing numbers refer to Transitions. When restricted to Components, use only the local guidance.

Numbers match the original matrix. Use the checks for the selected entries.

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
| 9 | **Accordion** | Clickable headers to show/hide content | FAQs, dense settings groups, progressive disclosure | Content users need to compare side-by-side | Toggle layout once and rotate the chevron. For a smooth size change, animate the difference between measured positions without tweening height. | Use a button with expanded state and verify keyboard toggling. |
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
