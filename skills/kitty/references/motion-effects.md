# Motion effects

Match page purpose, frequency of use and rendering budget. Prefer functional feedback in utility products. Choose one hero treatment. Profile expensive surfaces, cap work on mobile and supply static alternatives. Never combine flash effects with rapid repetition.

Numbers match the original matrix. Use the checks for the selected entries.

## Page & Section Transitions

| # | Pattern | Use | Avoid | Signature | Implementation | Check |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Zoom through** | Bold hero intros, brand reels, immersive portfolios | Utility dashboards, frequent page reloads | Camera diving forward through layered 3D cards/media | Scale foreground layers more than distant layers over a bounded scroll interval or a reversible zoom control. | Keep native scrolling and a static alternative. |
| 3 | **Liquid transition** | Switching products, flavor/color variants, lookbooks | Text-heavy documentation, B2B tables | Organic curved/liquid wipe sweeping across the viewport | Animate a curved clip or SVG wave mask during a variant change. | Verify the selected variant stays accurate on interruption. |
| 6 | **Mask transition** | Opening a project card into a full case study | Standard modal forms, quick tooltips | Circular or geometric mask expanding to reveal media | Expand a circular clip from the trigger to cover the farthest corner. | Handle keyboard origins and resizing. |
| 12 | **Shape transition** | Hiding heavy page loads or dramatic route changes | Fast SPA tab switches (<200ms) | Staggered colored bars/blocks wiping across the viewport | Stagger narrow overlay strips across a major route change. | Ensure navigation and errors remain accessible if interrupted. |

## Typography, Data & Streaming

| # | Pattern | Use | Avoid | Signature | Implementation | Check |
| --- | --- | --- | --- | --- | --- | --- |
| 4 | **Count-up** | Stats, revenue counters, landing page social proof | Rapidly fluctuating live prices | Numbers smoothly rolling up to their final target | Interpolate the value with locale formatting and tabular numerals. | Expose the final amount once, including decimals. |
| 7 | **Kinetic typography** | Big hero headlines, creative campaigns, brand statements | Body copy, dense UI labels | Expressive letters/words scaling, rotating, or morphing | Stagger short decorative letter transforms. Keep an intact text equivalent. | Verify line wrapping and screen reader output. |
| 13 | **Typewriter** | AI chat replies, prompt placeholders, terminal UIs | Static headings, long-form articles | Characters streaming in sequentially with a blinking cursor | Reveal incoming tokens with an optional caret without artificial delays. | Keep complete text selectable and avoid repeated announcements. |
| 17 | **Line draw** | Charts, fitness/map routes, signature illustrations | Dense multi-series financial tables | Continuous line tracing its path smoothly | Animate SVG stroke dash offset along a measured path. | Preserve readable values and a static path. |

## Interactive Surfaces, Depth & Backgrounds

| # | Pattern | Use | Avoid | Signature | Implementation | Check |
| --- | --- | --- | --- | --- | --- | --- |
| 5 | **Particles** | Interactive hero backgrounds, creative canvases | Dense text backgrounds, battery-sensitive mobile views | A field of dots or stars reacting to pointer movement or taps | Use a capped canvas loop for a continuous field. For a tap, stagger four-point glints along opposite arcs with fine specks between them. Keep the label clear, vary peak brightness and remove the layer after completion or interruption. | Pause when hidden and check battery-sensitive devices. |
| 9 | **Parallax** | Storytelling landscapes, hero banners, editorial pages | Forms, data grids, mobile-first utility apps | Multi-layer depth scrolling at different speeds | Move layers at different rates with bounded transforms. Provide a replay control in a compact preview. | Disable for reduced motion and check scroll performance. |
| 10 | **Glitch** | Gaming, cybersecurity, music, edgy creative brands | Banking, healthcare, corporate SaaS | Brief RGB split / horizontal slice jitter on hover or trigger | Use a brief clipped offset on deliberate interaction. Avoid trust-sensitive contexts and flashing. | Check type remains readable. |
| 15 | **Flip** | Flashcards, credit card CVV reveal, front/back previews | Long text blocks that clip when flipped | 3D 180° rotation revealing the back face | Rotate two faces with hidden backs. Expose only the active face. | Check keyboard operation and hidden data exposure. |
| 16 | **Liquid motion** | Portfolio portrait hovers, art galleries, creative cards | Standard e-commerce grids, small avatars | A brief image ripple on activation or a distortion following the pointer | Use a short displacement filter with an unfiltered fallback. | Check paint cost and stop on pointer exit. |
| 19 | **Light sweep** | Premium membership cards, metal/dark surfaces, hero badges | Flat pastel or brutalist UIs | Diagonal specular sheen gliding across the surface | Translate a skewed translucent gradient across a clipped surface. | Keep contrast and avoid persistent distraction. |

## Tactile Feedback & Physics

| # | Pattern | Use | Avoid | Signature | Implementation | Check |
| --- | --- | --- | --- | --- | --- | --- |
| 2 | **Pop-in** | Cards, tooltips, badges, staggered grid reveals | Huge full-screen containers | Snappy scale-up from slightly reduced size into place | Scale from about 0.85 with a short settling spring. | Check repeated activation and readable labels. |
| 8 | **Morphing icons** | Icon swaps (menu ↔ close, play ↔ pause), brand logos | Unrelated complex illustrations | Seamless vector path interpolation between two shapes | For a menu, transform the same strokes into a close icon. For a shape morph, interpolate compatible SVG paths. If incompatible, switch to a single crossfade as in Transitions #6. | Check both endpoints on quick reversal. |
| 11 | **Burst** | General tap rewards such as upvotes. Transitions #18 and #4 specialize this for likes and milestones. | Destructive actions, routine form saves | Radial shapes/sparks exploding outward from tap point | For an upvote, lift and tilt the thumb briefly. Fan tapered strokes upward in the active hue, followed by tiny points. Fade within 480ms and cancel on reversal. | Remove particles and suppress them for routine actions. |
| 14 | **Motion trail** | Add-to-cart throws, fast swipes, cursor followers | Static layouts, slow transitions | Subtle ghosted afterimages trailing a fast-moving item | Use two to four fading decorative copies along the trajectory. | Hide copies from assistive technology and pointer input. |
| 18 | **Overshoot toggle** | Segmented toggles, tabs, switches, interactive cards | Serious error banners, subtle fades | Motion slightly passes its target and settles back naturally | Tune the existing spring to settle just past the target and return. Avoid a second bounce layer. | Check the indicator settles exactly on the target. |
| 20 | **Impact shake** | "PAID" stamps, heavy confirmations, level-ups, slams | Subtle saves, passive notifications | Element slams down (`scale: 1.6 -> 1`) triggering a brief container jolt | Scale toward the final size and add a short decaying local jolt. | Keep the page stable and omit jolts for reduced motion. |
