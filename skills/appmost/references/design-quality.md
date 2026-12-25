# Design quality checks

Use this during actual image review. It is a set of decision criteria, not a requirement to emit a long report or invent measurements. Correct concrete defects and preserve the app's identity.

## 1. Task and composition

Map the real content roles and required visible affordances first. A featured item should have a deliberate headline, supporting metadata, description and primary action appropriate to its subject. Keep the useful button, meaningful color and recognizable emphasis while correcting geometry. A text-only brief can draw character from typography and composition; it does not require reducing its main item to the same small icon row as the secondary list.

Can someone identify the screen's purpose, current location and next useful action? Does the composition fit its actual content and app category? Name the one characteristic visual choice: relevant imagery, a strong content hierarchy, informative data treatment or a deliberately calm utility. Remove decoration without a purpose.

Avoid recurring generated defaults: identical card stacks on every page, excessive gradients, giant empty headers, arbitrary KPI tiles, ornamental eyebrows, repeated CTA buttons and glass on every surface. These can be appropriate only when they communicate real information; a generic style habit is not a reason.

Check user-facing copy in conditional rows, alternate states and relevant translations. Flag placeholder promises and actions that lead to unavailable features. Describe a real limitation or next step briefly. Preserve genuine field hints, verified availability dates and required disclosures. Confirm product scope before removing a feature.

## 2. Platform and behavior

Check navigation, dismissal, menus and controls against the target platform and design system. Avoid duplicate controls. Verify that back, close, cancel and confirm perform their intended actions. Compare each icon and accessible name with its actual [destination](navigation-data.md#top-bar-actions-and-destinations).

Review the same [selection control](native-design.md#selection-controls) in its selected and unselected states. Verify a clear state change, stable label edges and wrapping, and a usable hit area. Compare the actual rendered labels and adjacent options. Where supported, verify that accessibility reports the state. Include a genuine neighbor link or disclosure in the review when present.

## 3. Hierarchy and density

Use a small coherent type hierarchy and semantic foreground roles. Keep body copy readable and meaningful labels visible. System typography is a strong default for controls; brand expression can live in content, imagery and limited display moments.

Check actual row heights and section grouping across a few representative items, including a long label. If the list feels sparse, compare the gap before its heading with the clearance inside each row. An icon and its label can contribute different amounts of space. Review the toolbar, pinned actions and scrollable content together. If several actions compete for attention, check which matter in the current state. A browsing screen may need no primary action, and peer choices can deserve equal emphasis.

Keep automatic loading automatic. Offer a short retry label and an explanation only in the recovery state. Separate content-driven height from interactive hit regions. Avoid compensating for long text with excessive padding or truncation.

Inspect the boundary below controls such as filters, segmented controls and action buttons, including the visible distance from the control's painted edge to the next visible heading, chart or content group. Check actual visible neighbors when conditional content is shown or hidden; spacing owned only by a hidden block can disappear with it. Check painted-edge gaps between adjacent independent controls too, including filled or outlined buttons and input fields. Give each gap one owner using existing margins, container spacing or a spacer; preserve meaningful grouping and intentionally joined controls such as segmented controls and steppers. Judge the rendered result at normal and larger text sizes rather than applying a universal gap value. Absence of clipping alone does not establish balanced spacing.

Check [action alignment](native-design.md#align-actions-with-content) against the intended composition. A centered text action can be appropriate. Look for actual problems such as a command that appears static, an ambiguous destination or a label that truncates at larger sizes.

## 4. Geometry

Choose a final visible grid, then subtract verified template/ancestor contributions. Check the painted outside edge of a standalone button against unboxed text and headings, separately from the centered button label. Header and icon-row templates can already contain side insets; another matching outer margin can double them. Review the distance between actual text bounds across a section boundary: a header's intrinsic top spacing plus minimum height plus an authored margin can create a large hole even when each value seems modest. Use a supported content-sized label when a heading template's built-in rhythm does not fit; keep control hit areas and natural wrapping.

Text must have visible internal clearance from every facing edge where its background or border changes. This includes leading times, trailing values, wrapped descriptions and text near rounded corners. Identify the actual painted owner: the row, card, continuous native group or ancestor. Outer margins do not create an inset inside that surface. Judge the actual text and painted bounds; zero authored padding is not proof of contact when the template already supplies an inset. Correct the existing inner-spacing owner and preserve wrapping, hit areas and the intended outer grid.

Measure shared content edges, card interior versus exterior grids, image crops, repeated row frames and useful horizontal spacing. Count template/parent insets once. Use the reported unobscured content bounds and actual navigation alignment guide. Check first/last content and any floating accessory.

Correct the source of a layout issue. Use measurements where precise alignment matters and distinguish estimates from verified geometry.

## 5. Readability and adaptability

Review relevant light/dark appearances, long translations, larger text and the narrowest supported viewport. Inspect icon-only controls for meaningful accessibility labels where the contract exposes them. Verify contrast from actual colors when available rather than claiming a numeric result from a screenshot alone. An input needs a persistent, visually distinct boundary or surface in light and dark appearances. Inspect it empty and filled, with focus when the renderer supports it. Check the required control boundary against its surrounding surface; placeholder text alone does not communicate the field extent.

Treat reduced transparency, contrast and motion settings through the supported native behavior. Do not claim those states were exercised unless they were. An unavailable setting is a verification limit, not a fabricated pass.

Check complete values and words at larger text sizes. A multi-column metric can wrap a currency amount into misleading fragments, and a fixed-width carousel can split a person's name inside a word. Use a supported adaptive composition or enough measure for those meanings; do not solve it by disabling text scaling, truncating a key value or assuming that natural growth alone establishes readability.

## 6. Refine and stop

Prioritize unusable navigation and obscured content, then hierarchy, alignment and decorative details. When a correction is needed, inspect the affected and adjacent content afterward.

Finish when requested flows work within the tested scope, critical visual defects are resolved and the design has a coherent purpose and character. Name remaining unsupported contexts. Avoid endless arbitrary restyling or adding a universal rule for every isolated observation.

A useful handoff is short: the main improvements, actual reviewed variants/artifacts, and precise verification limits.
