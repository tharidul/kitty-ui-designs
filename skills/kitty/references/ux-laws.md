# UX laws

Identify the primary task and the bottleneck. Choose up to four applicable heuristics. Treat examples as hypotheses. Do not infer popularity without evidence, hide required prices or remove recovery paths.

Use #21 for choosing between alternatives, #13 for prioritizing frequent tasks and #8 for optional details. Use #23 for grouping codes, #18 for reducing mental comparisons and #2 for spacing related fields. Treat memory limits and 80/20 splits as heuristics. Keep familiar navigation (#24) distinct from prioritizing its endpoints (#7). Keep matching actions consistent (#11) and their targets easy to reach (#22). For #5, offer editable suggestions with manual fallback. For #20, include a next step such as tracking an order.

Numbers 1–20 match the original matrix. Use the checks for the selected entries.

## Visual Hierarchy & Grouping

| # | Pattern | Principle | Trigger | Example | Check |
| --- | --- | --- | --- | --- | --- |
| 1 | **Aesthetic-usability effect** | Pretty designs feel easier to use | UI looks raw, flat, or unpolished despite working fine | Plain gray box & raw button → Clean card, balanced padding, clear typography, high-contrast primary CTA. | Check that contrast and task completion survive the visual change. |
| 2 | **Law of proximity** | Things close together look like a group | Forms or lists have uniform spacing between unrelated fields | 6 evenly spaced inputs → Tight gap within "Personal Info" & "Address", larger gap between the two groups. | Ensure gaps distinguish related fields at narrow widths. |
| 3 | **Von Restorff effect** | The odd one out stands out | Pricing tiers or CTAs all look identical, causing decision paralysis | 3 identical pricing cards → Highlight the recommended tier ("Pro") with distinct color/elevation. | Keep one focal choice per section and make alternatives legible. |
| 9 | **Law of common region** | Things in the same box look like a group | Toolbars, metadata, and content float loosely without boundaries | Floating toolbar + notes → Wrap distinct functional zones in subtle bordered/shaded containers. | Remove redundant boundaries and confirm groups remain clear. |
| 11 | **Law of similarity** | Things that look alike seem to work alike | Peer actions have inconsistent styles (e.g., random colors/outlines) | Mixed solid/outline/text buttons for equal actions → Uniform button styling for equal-priority actions. | Check that matching styles convey matching behavior. |
| 16 | **Uniform connectedness** | Things joined by a line look related | Multi-step trackers or timelines look like disconnected icons | 4 floating status icons → Connect steps with a continuous horizontal/vertical progress line. | Confirm connectors still match the sequence when wrapping. |

## Cognitive Load & Simplification

| # | Pattern | Principle | Trigger | Example | Check |
| --- | --- | --- | --- | --- | --- |
| 5 | **Tesler's law** | Some work can't be removed, so let the app do it | Users must manually pick things the app can infer | Long manual Time Zone / Currency dropdowns → Auto-detect from browser/locale with pre-filled checkmarks. | Allow users to correct inferred values. |
| 6 | **Law of Prägnanz** | Simple shapes are quicker to read | Charts, icons, or visuals are overly decorative or 3D | 3D tilted multicolored pie chart → Clean 2D flat donut chart with clear contrast. | Verify labels and values remain exact without decoration. |
| 8 | **Progressive disclosure** | Show the basics first, the rest when asked | Creation forms overwhelm users with rare/optional fields | 7-field "New event" form → Show Date & Time first; tuck Repeat/Location/Notes under "More options". | Keep required fields, charges and critical information visible. Components #9 is one possible control for optional groups. |
| 13 | **Pareto principle** | A few features may account for most use | Toolbars give equal visual weight to 10+ tools | 10 identical tool buttons → Make top 2 tools (e.g., Crop, Filter) large/prominent; tuck the rest in a secondary row. | Base priority on observed use. Keep secondary tools reachable. |
| 14 | **Occam's razor** | If both work, pick the one with fewer parts | Hero sections or cards are cluttered with redundant badges/links | Cluttered hero (badge, bullets, 2 CTAs, avatars) → Crisp headline, 1-line subtitle, 1 primary CTA. | Keep trust signals and error recovery. |
| 18 | **Cognitive load** | Your brain can only juggle so much at once | Charts/tables force users to dart eyes back and forth to a legend | Line chart with separate bottom legend → Direct inline labels placed right beside each line. | Check labels at narrow widths and provide accessible values. |

## Navigation, Memory & Speed

| # | Pattern | Principle | Trigger | Example | Check |
| --- | --- | --- | --- | --- | --- |
| 7 | **Serial position effect** | We remember the first and last items best | Key nav items or primary CTAs are buried in the middle of a list | "Upgrade" buried in middle of sidebar → Keep "Home" first and anchor "Upgrade" at the very bottom. | Check reading order and access to the main action. |
| 12 | **Recognition over recall** | Picking from a list is easier than remembering | Empty search bars or inputs force users to type from memory | Blank "Type to search" box → Show "Recent" searches or popular suggestions on focus. | Exclude sensitive history and support keyboard selection. |
| 15 | **Parkinson's law** | Work fills the time you give it | Repetitive input flows (OTP, address, forms) take unnecessary time | Manual code transcription → Keep six readable digit slots over one labeled text field for full-code paste and autofill. Use auto-advance only for split inputs with reliable correction. Mobile web #5 covers field attributes. | Test paste, correction, autofill and leading zeros. |
| 17 | **Paradox of the active user** | People skip instructions and dive right in | Blocking multi-step product tours interrupt first-time users | "Quick tour: Step 1 of 5" modal → Let users into the UI immediately with a single inline hint ("Tap + to add a task"). | Keep help discoverable after dismissing hints. |
| 19 | **Default effect** | Most people keep what's already selected | Radio groups or settings force an extra click for the obvious choice | Unselected shipping options → Pre-select the standard/free option by default. | Prefer safe free options. Never preselect paid extras or marketing consent. |

## Motivation & Emotional Finish

| # | Pattern | Principle | Trigger | Example | Check |
| --- | --- | --- | --- | --- | --- |
| 4 | **Zeigarnik effect** | Unfinished tasks stay on your mind | Onboarding checklists lack visible progress | Plain bulleted setup list → Add a progress counter ("3 of 5") with clear completed vs. remaining states. | Verify progress reflects actual completed steps. |
| 10 | **Goal-gradient effect** | The closer the goal, the harder we push | Loyalty, referral, or completion flows feel distant | Static text ("Buy 10, get 1 free") → Visual stamp grid ("9/10 — 1 more for a free coffee"). | Ensure the remaining distance is accurate. |
| 20 | **Peak-end rule** | The big moment and the end decide how it felt | Checkout, payment, or publish confirmations feel anticlimactic | Plain text "Payment complete." → Dedicated confirmation card with success checkmark and clear summary. | Confirm the outcome, next action and recovery route are explicit even without the optional check animation in Transitions #7. |

## Decision making and memory

| # | Pattern | When it helps | Implementation | Check |
| --- | --- | --- | --- | --- |
| 21 | **Hick's law** | A short list helps people decide when many formats look alike. | Offer PNG and JPG first, with More formats for SVG, PDF and WebP. Let people select one format with a keyboard or tap. Keep common choices visible and use the project’s real export options. | Keep every format reachable and show the selected one. |
| 22 | **Fitts's law** | Small, distant buttons take more effort to hit. | Place minus and plus beside the item count under Canvas tote. Give each a clear name and a generous hit area around 44–48px. Start at one, disable minus at one and update the $32 per item subtotal immediately. | Make targets easy to tap without hitting the nearby action. |
| 23 | **Miller's law** | Short groups make a long reference easier to read back. | Show a pickup code such as 0048 2917 in two clear groups with evenly spaced digits and one Copy code button. Announce success or allow manual copying. Choose groups that fit the actual code format. | Keep leading zeros and copy the whole value without display spaces. |
| 24 | **Jakob's law** | Familiar controls help people find their way in a new shop. | Use familiar search, bookmark and shopping bag icons with Search, Saved and Bag labels. Put them in a stable row above their matching views. Update the content and selected state when a person switches destinations. | Keep names visible and mark the current destination. |
