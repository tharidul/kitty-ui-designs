# Transitions

Identify the state change and the smallest cue that clarifies it. Suggest only pairings that clarify the interaction. Apply the shared motion ceilings. Update the real state immediately. Use motion to make the change easier to follow.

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
| 4 | **Confetti burst** | Major wins: "Publish", onboarding complete, milestones | Routine saves, secondary buttons, B2B CRUD | **Tumbling confetti** | Launch two fans of folded paper and ribbon from the button edges. Vary height independently of angle, turn pieces edge-on and let gravity carry them down. Keep the confirmation sharp. This is the milestone variant of Motion effects #11. | Ensure particles ignore input and disappear. |
| 5 | **Gooey plus reveal** | Floating Action Buttons (FABs), quick-create tools | Sharp/brutalist UIs, dense desktop toolbars | **Liquid stretch** | Stretch a decorative rounded bridge between the trigger and revealed items using CSS or an SVG mask. | Keep interactive elements separate from the filter and hidden actions out of tab order. |
| 6 | **Icon swap** | Play/Pause, Copy/Check, Hamburger/Close, Theme toggles | Static icons, navigation links | **Scale and blur** | Overlap both icons in a fixed box. Soften the outgoing icon as the incoming one sharpens over 150–200ms. Skip blur for reduced motion. | Check rapid reversals and the button’s accessible state. |
| 16 | **Dropdown menu morph** | `Popover` triggers, "New page" menus, compact actions | Full-width `Mega menu`, native `<select>` | **Grows from the button** | Scale and fade from the trigger corner with a short spring. | Check edge placement and keyboard opening. |
| 18 | **Like button** | Likes, favorites, reactions, bookmarks | Formal approvals, checkboxes, binary settings | **Heart pulse** | Fill the heart immediately, settle with a small spring and release three staggered hearts with a fine rose ring. Cancel on unfavorite. This specializes Motion effects #11. | Test rapid toggles and failed saves. |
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
| 3 | **Text state swaps** | Button states ("Save" → "Saved"), status pills | Long paragraphs, static headings | **Soft blur** | For shared words use Text morph below. Otherwise crossfade stacked labels with a small vertical shift and optional 4px blur. | Keep the button width stable and ensure the accessible name reflects the active label. |
| 12 | **Skeleton loader and reveal** | `Skeleton screen` → loaded card/profile | Instant local state, tiny inline labels | **Blurred cross-fade** | Reserve the loaded box and crossfade the placeholder into content. | Check slow loading and layout movement. |
| 13 | **Text reveal** | Hero greetings, `Empty state` headlines, onboarding | Body copy, dense documentation | **Second line trailing** | Reveal two masked lines with a 100–150ms delay on the second. | Keep the text readable without animation. |
| 14 | **Shimmer text** | AI thinking ("Searching the web"), inline loading | Completed static text | **Soft-edged sweep** | Sweep a soft gradient across status text over about two seconds. | Stop on completion and check forced colors. |
| 15 | **Organic shimmer** | AI media placeholders, premium `Skeleton screen` | Standard tabular skeletons | **Edge glow** | Move a soft radial highlight around the placeholder edge. | Stop before #12 begins and check repaint cost. |

## Named effects

The gallery includes sixteen additional transitions here. Flipping chevron belongs to Components #9, Morphing icons to Motion #8 and Overshoot toggle to Motion #18. Use those existing entries when a request names the effect. Use one treatment for the same action. Keep the project’s timing and adjust the suggested values below to fit. With reduced motion, keep the final state clear and skip extra movement and color cycling.

### Physics drag and drop

Let a dragged photo lean in the direction of travel. Unlike the hover tilt in #1, the angle depends on speed. On a separate preview, use the change in horizontal position divided by elapsed time, smooth the result and cap the tilt around 8 degrees. Ease back to level when the pointer stops. Keep the drop target steady. Reset on drop, cancel and lost pointer capture. Provide a tap or keyboard way to move the item too.

### Hue rotation

For a playful wordmark, cycle the colors of a multicolor text fill through a full turn. Keep the change inside the letters. Use a brief cycle on hover or focus and return to the original colors on exit. Keep a solid readable fallback. Check contrast through the whole cycle and skip this for status colors. Use #14 for a light passing over text instead.

### Flipping chevron

For an accordion or details panel, turn the arrow 180 degrees as the panel opens. Reverse when it closes. Drive both from the same expanded state, including on keyboard activation. Keep focus on the heading button and skip hidden controls when tabbing. Use the arrow already in Components #9. Avoid adding a second icon swap.

### Morphing icons

For a menu turning into a close icon, move the top and bottom strokes to the center, rotate them in opposite directions and fade the middle stroke. Keep one button with an accurate label and state. Reverse from the current position on fast taps. Use Motion #8 for matching shapes or the simple fade in #6 when the shapes cannot connect cleanly.

### Reasoning scroll

For a live progress panel, show only public task updates supplied by the app, such as “Reading files” and “Checking links”. Never request private reasoning or invent progress. When new lines arrive, move the visible list up by two lines at a time, or one if only one remains. Measure wrapped lines and fade the top and bottom edges without hiding the current message. Pause when someone reads earlier updates. Let them resume or see the full log. Announce each meaningful status once and stop on completion or error.

### Overshoot toggle

When asked to “give this toggle an overshoot”, move just the switch thumb a little past its destination and settle once. Start with 1–2px of extra travel in the direction of the change, within the track’s padding. Keep the track and hit area still. Use Motion #18 to tune the existing slide, or use a single transform animation with a keyframe just past the endpoint. Update the checked state immediately. Test both directions, rapid reversals, Space and right-to-left layouts.

### Stacking banners

When another message arrives, show the newest banner in front. Move the previous one up slightly, shrink it to about 96% and fade it a little. Keep only a few layers visible. Bring the next one forward on dismissal. Preserve reading order and keep covered controls out of the tab order. Never bury an error or a focused action. Test a burst of messages and make older notices reachable. Use #17 for a single toast.

### Diagonal badge pop

Keep the bell still. When an unread count first appears, bring just the badge in from the top outer corner. Move it about 4px inward while scaling from roughly 80% to full size. Mirror the direction for right-to-left layouts. Keep the count readable and give the bell a meaningful accessible name. For later count changes, use #2 if needed. Avoid bouncing the entire icon on every update.

### Ease-out resize

When a card expands or shrinks, start fast and slow down as it reaches its new size. Measure the old and new bounds, apply the final layout once, then animate the visual difference back to rest with ease-out. Move the frame and nearby items without scaling text. Handle changes during the animation from the current visible size. Test long labels, a second toggle mid-change and narrow screens.

### Dot field reveal

While a photo loads, reserve its final shape and show a field of small dots that gently fade at different times. Use a few staggered groups and low contrast to avoid flashing. Hide decorative dots from screen readers. Once the image is ready, stop the dots and fade in the photo using #12. Skip the effect for cached images. On failure replace it with an error and retry action. Stop work when offscreen or removed. Use Premium animations #8 for a compact status indicator instead.

### Edge glow

Trace a rounded border with a soft gradient while work is pending. Keep a visible status inside the frame. Pause the glow offscreen. Stop it on completion, failure or cancellation. Keep the status visible with reduced motion. Simulate loading only in the demo. Does the status stay readable without the glow?

### Arc motion

Update the bag count immediately. Measure the product and bag centers, then move a decorative copy along a quadratic curve with a raised midpoint over 420ms. Shrink it on arrival. Reuse one copy for repeated adds and remove it when the flight ends. Skip the flight with reduced motion. Try repeated adds at narrow widths. Does the count match?

### Squash and stretch

Update the switch immediately. Translate a wrapper between logical endpoints in 220ms. Scale only the inner thumb from (1,1) through (1.28,0.78) at peak speed and (0.94,1.06) on contact back to (1,1). Keep its area nearly constant and the track and hit target fixed. On reversal, start from the current shape and soften the stretch. Skip deformation and travel with reduced motion. Reverse quickly with Space and test RTL. Does the thumb settle inside the track?

### Text morph

Center Save draft and Save changes in a fixed button. Keep Save mounted. Measure its position before and after the update and translate it from the old position. Crossfade only the changing words over 180ms. Cancel stale fades on repeat taps. Hide outgoing text from assistive technology. Is the active name correct even during a rapid reversal?

### Staggered fan

Stack three illustrated tiles behind a dark Attach button. On activation, fan Photo, File and Email into a shallow arc with visible labels. Rotate the plus into a close icon. Animate transforms over 340ms with a 32ms stagger. Fold the tiles back in reverse over 220ms. Let a second tap reverse the motion smoothly. After selection, show the chosen tile above Change and announce the selection. Keep closed options inert, follow the arc in tab order and return focus to the trigger on selection or Escape. Skip transitions for reduced motion. Can you reach each shortcut with Tab and skip all closed actions?

### Genie effect

Measure the postcard and launcher. Move a noninteractive copy toward the launcher over 320ms, tapering the near edge with a polygon clip while shrinking the rest. Keep the button available to reopen the original. Reverse the running animation on a second tap. Keep the original space reserved to prevent layout shifts. Does the card land on the button after resizing?

### Odometer

Use a labeled range input and align tabular digits by place value. Roll changed digits up on increase and down on decrease inside clipped columns over 160ms. Reuse the digit columns. During fast dragging, skip rolls and show the latest value immediately. Expose the value once through the slider. Try 19 to 20 and back, then drag quickly. Does the value stay current?

### Icon to search bar

Expand a rounded field from the search icon using a clipped reveal. Mirror the reveal for RTL and focus the labeled input immediately. Filter local results as the query changes. Let Escape and the close button collapse the field and return focus. Preserve the query for reopening. Can you type immediately and reach the close control on mobile?

### Ring to checkbox

Keep a native labeled checkbox. On change fill a decorative ring from its center, then draw the check with SVG stroke offset. On uncheck erase the mark before shrinking the fill. Preserve a visible focus ring and a native fallback for forced colors. Show the final mark immediately with reduced motion. Test Space, focus visibility and rapid changes. Is the state clear without color?
