# Premium animations

Choose one or two details only where the interaction benefits. Start from the control’s actual role. Never animate a routine destructive action as a reward.

Numbers match the original matrix. Use the checks for the selected entries.

## Navigation, Modals & Media

| # | Pattern | Use | Avoid | Detail | Implementation | Check |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Bending photo zoom** | Tapping a thumbnail to open a lightbox/media viewer | Dense thumbnail grids with rapid hover previews | **Subtle bend/warp along the zoom trajectory** | Interpolate thumbnail and viewer bounds with a slight mid-flight skew returning to zero. | Check aspect ratio and close destination. |
| 2 | **Blurred page slide** | Multi-step drawers, crypto/wallet sub-menus, nested settings | Full-page SEO route transitions | **Subtle blur during the horizontal slide** | Slide panels about 40px with optional 4px blur over 250ms. | Reverse direction on back and prevent hidden focus. |
| 5 | **Fast-exit modal** | Modal dialogs with animated entry | Persistent sidebars or full-screen drawers | **Closes noticeably faster than it opens** | Enter from 95% scale over roughly 280ms. Exit toward 96% over 140–160ms. | Restore focus and remove the backdrop even after rapid dismissal. |

## Controls, Toolbars & Lists

| # | Pattern | Use | Avoid | Detail | Implementation | Check |
| --- | --- | --- | --- | --- | --- | --- |
| 3 | **Rim glow button** | High-value CTAs ("Get Pro", "Upgrade", AI generate) | Secondary buttons, form submits, destructive actions | **Slowly color-shifting perimeter glow** | Rotate a conic gradient behind an opaque primary button. | Preserve focus contrast and stop unnecessary looping. |
| 4 | **Magnetic slider** | Discrete settings (quality, speed, step levels 1–5) | Continuous fine-grained values (e.g., exact RGB/timestamps) | **Snaps magnetically to the closest dot on release** | Track freely during drag and snap to the nearest valid step on release. | Support arrows and expose the selected value. |
| 7 | **Traveling tooltip** | Adjacent icon/action toolbars (Copy / Share / More) | Isolated single buttons far apart | **Single shared tooltip gliding between triggers** | Replace per-trigger entrances with one tooltip moving between measured anchors using transforms. Crossfade the label instead of resizing each frame. | Verify keyboard focus and viewport edges. |
| 9 | **Gap-opening reorder** | Sortable task lists, playlists, priority queues | Static tables or non-reorderable feeds | **Sibling items smoothly part to preview the landing slot** | Measure item positions, move siblings by transforms and reserve the drop slot. | Offer keyboard reordering and verify cancel and persisted order. |

## Streaming, Loaders & Destruction

| # | Pattern | Use | Avoid | Detail | Implementation | Check |
| --- | --- | --- | --- | --- | --- | --- |
| 6 | **Staggered fade-in** | AI chat responses, dynamic insights, short reveals | Static marketing paragraphs or long docs | **Word-by-word smooth opacity fade-in** | Fade new words with a 20–35ms stagger. Batch fast streams and skip delays when behind. | Preserve selection and avoid announcing each word separately. |
| 8 | **Dot matrix loaders** | Compact AI/system status indicators, modern loading states | Full-page content layouts (use `Skeleton screen` instead) | **Same grid of dots lighting up in distinct patterns** | Animate opacity patterns in a small 3 by 3 or 4 by 4 grid. | Supply a text status and stop on completion. |
| 10 | **Gravity dissolve** | Deleting a photo, dismissing a creative card/artifact | Routine B2B table row deletes | **Breaks apart and accelerates downward with gravity** | Animate decorative fragments downward with increasing velocity using a bounded canvas. | Preserve undo where available and release the canvas. |
