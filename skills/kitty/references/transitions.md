# Transitions

Identify the state change and the smallest cue that clarifies it. Suggest only pairings that clarify the interaction. Apply the shared motion ceilings. Use motion to reinforce real state, never to delay it. Respect the shared motion limits.

Numbers match the original matrix. Use the checks for the selected entries.

## Cards, Media & Surfaces

| # | Pattern | Trigger | Avoid | Detail | Implementation | Check |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **3D tilt** | Hero cards, pricing spotlights, credit/membership cards | Text-heavy cards, dashboards, mobile-only views | **Glare under the cursor** | Map pointer position to restrained rotation and a noninteractive glare layer. | Reset on leave and disable for touch. |
| 8 | **Avatar group hover** | Overlapping collaborator stacks, active viewers | Single avatars, non-overlapping grids | **Neighbours lifting too** | Lift the hovered avatar about 10px and adjacent avatars about 4px. | Verify overlap and focus visibility. |
| 9 | **Card stack hover** | Photo galleries, stacked previews, deck selectors | Flat lists, serious enterprise tables | **Spring overshoot** | Fan cards with staggered transforms and gentle spring overshoot. | Keep labels readable and reset on leave. |

## Buttons, Menus & Interactive Controls

| # | Pattern | Trigger | Avoid | Detail | Implementation | Check |
| --- | --- | --- | --- | --- | --- | --- |
| 4 | **Confetti burst** | Major wins: "Publish", onboarding complete, milestones | Routine saves, secondary buttons, B2B CRUD | **Particles landing on the button** | Anchor one burst at the trigger and let a few pieces settle. This is the milestone variant of Motion effects #11. | Ensure particles ignore input and disappear. |
| 5 | **Gooey plus reveal** | Floating Action Buttons (FABs), quick-create tools | Sharp/brutalist UIs, dense desktop toolbars | **Liquid stretch** | Animate a rounded SVG mask between the trigger and revealed items. | Keep interactive elements separate from the filter and hidden actions out of tab order. |
| 6 | **Icon swap** | Play/Pause, Copy/Check, Hamburger/Close, Theme toggles | Static icons, navigation links | **Scale and blur** | Crossfade scaled icons over 150–200ms, with optional blur. | Check rapid reversals and the button’s accessible state. |
| 16 | **Dropdown menu morph** | `Popover` triggers, "New page" menus, compact actions | Full-width `Mega menu`, native `<select>` | **Grows from the button** | Scale and fade from the trigger corner with a short spring. | Check edge placement and keyboard opening. |
| 18 | **Like button** | Likes, favorites, reactions, bookmarks | Formal approvals, checkboxes, binary settings | **Scattered particles** | Pop the icon and scatter a few short-lived sparks as a single reaction. This specializes Motion effects #11. | Test rapid toggles and failed saves. |
| 19 | **Learn more hover** | Secondary CTAs, feature card links, pill buttons | Icon-only buttons, destructive actions | **Arrow opening up** | Shift the chevron slightly and draw a short stem on hover or focus. | Preserve link width and support touch. |
| 20 | **Checkbox check** | Settings forms, "Notify me", todo items | Instant settings (use `Toggle switch` instead) | **Check drawing itself** | Draw the SVG check over about 220ms and add a subtle press. | Toggle by keyboard and verify checked state immediately. |

## Forms, Validation & Feedback

| # | Pattern | Trigger | Avoid | Detail | Implementation | Check |
| --- | --- | --- | --- | --- | --- | --- |
| 7 | **Success check** | Payment complete, verification, async success | Inline minor edits (use `Icon swap` instead) | **Blur into focus when performance allows** | Scale a check into focus with a restrained glow. | Show readable success text immediately. |
| 10 | **Error state shake** | Invalid form inputs, failed login/validation | Full-page errors, non-interactive banners | **Smaller last shake** | Use decreasing horizontal offsets over roughly 400ms alongside inline error text. | Keep focus and associate the error with its field. |
| 11 | **Input clear with dissolve** | Search bars, filter inputs with clear (`×`) button | Password fields, short 1-word inputs | **Shadow under each word** | Clear the actual field immediately and fade a decorative word overlay with subtle shadows. | Exclude private values and restore caret focus. |
| 17 | **Toast open/close** | `Toast notification` ("Changes saved", "Copied") | Blocking `Modal dialog`, persistent banners | **Leaves faster than it arrives** | Slide and fade in around 350ms and out around 180ms. | Announce once and allow time to read. |

## Loading, Text & Numbers

| # | Pattern | Trigger | Avoid | Detail | Implementation | Check |
| --- | --- | --- | --- | --- | --- | --- |
| 2 | **Number pop-in** | KPI counters, prices, `Badges`, `Pagination` | Rapidly ticking timers (causes visual noise) | **Staggered digits** | Stagger changed digits by 25–40ms with tabular figures. | Keep the final value accessible and width steady. |
| 3 | **Text state swaps** | Button states ("Save" → "Saved"), status pills | Long paragraphs, static headings | **Soft blur** | Crossfade stacked labels with a small vertical shift and optional 4px blur. | Keep the button width and accessible name stable. |
| 12 | **Skeleton loader and reveal** | `Skeleton screen` → loaded card/profile | Instant local state, tiny inline labels | **Blurred cross-fade** | Reserve the loaded box and crossfade the placeholder into content. | Check slow loading and layout movement. |
| 13 | **Text reveal** | Hero greetings, `Empty state` headlines, onboarding | Body copy, dense documentation | **Second line trailing** | Reveal two masked lines with a 100–150ms delay on the second. | Keep the text readable without animation. |
| 14 | **Shimmer text** | AI thinking ("Searching the web"), inline loading | Completed static text | **Soft-edged sweep** | Sweep a soft gradient across status text over about two seconds. | Stop on completion and check forced colors. |
| 15 | **Organic shimmer** | AI media placeholders, premium `Skeleton screen` | Standard tabular skeletons | **Edge glow** | Move a soft radial highlight around the placeholder edge. | Stop before #12 begins and check repaint cost. |
