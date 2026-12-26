# Design and rendering review

## Establish a visual direction

Identify the app's primary task and content hierarchy. Choose a coherent type scale, semantic colors, restrained surfaces and purposeful imagery. Reuse a consistent component family. Keep primary actions obvious and touch targets usable; avoid turning every section into a detached card.

Choose navigation from the content. Rich dashboards, hero sections and multi-section landing pages belong in full-width stack/tab flows. A split primary is appropriate for a compact selection list that directly drives related detail content. A wider viewport alone is not a reason to add split navigation.

## Budget actual geometry

A visible edge includes safe/content bounds, ancestor spacing, row outerMargins, row contentPadding and intrinsic template insets. Count each contribution once. Equal authored padding on different templates does not prove aligned visible content.

At a visible surface boundary, application text must never touch, cross or straddle the painted edge. Check every facing side against the actual row, card, native group or ancestor that paints the surface. Include time/value columns and nested text. Keep outer surface alignment and internal text clearance as separate constraints; moving the surface with outer margins does not add internal clearance. Count verified intrinsic template insets once.

Measure adjacent actionable rows with their actual state-dependent neighbors, especially where an occasional action appears. Review both the measured frames and the image, and remeasure after a change. Account for both rows and their parent. For example, if the first row contributes 3 units below its text and the next contributes 5 above, the visible gap is already 8 before adding any stack spacing. Adjust only the remaining difference. A card's outside alignment and its internal content padding are separate decisions. Preserve intentional carousel peeks, icon columns and media treatment. Use the actual navigation guide where measured; do not impose one hard-coded navbar margin on every device.

minCellDynamicHeight is a minimum, not the rendered height. Natural text wrapping, controls, template insets, margins and padding all matter. Let noninteractive text grow with content. Keep interactive hit areas usable; Appmost's current guidance uses at least 44 logical points. Do not enlarge every text row to a control's minimum or add padding in proportion to text length.

Do not hide excessive spacing by clipping text or applying a small maximum height. A template that renders one label does not gain a subtitle because extra label data was supplied. Confirm the selected template's content capacity.

## Check repeated rows

Compare the first text edge across visible peers in the same group, including the last item and a wrapped label. Matching outer frames can conceal a shifted text column. Measure the space reserved for each leading icon, the gap to its label and the label's own inset. A uniform icon size alone can leave unequal column widths. Keep intentional child indentation and separate groups intact.

For a reported mismatch, identify the affected pair and compare their rendered edges in the same context before and after the edit. Recheck larger text. If only images are available, describe the observed difference without inventing exact distances.

## Check forms and full-width actions

- Compare a multiline field when empty and filled at the same width and text size. Check the placeholder and first entered line against the field’s top and leading edges. Look for an unexpected jump as typing begins. Allow for intentional changes such as a floating label.
- In a group of rows with trailing values, pickers or toggles, compare the visible controls with the intended group edge. Different controls can have different built-in insets. Check their tap areas separately before changing row height or padding.
- When a full-width action should align with nearby content, compare both outer button edges with the intended grid. A plain page may use the text column. An inset list may already align the button with the group surface. Check the list and row insets before changing `contentPadding`. Preserve the space inside the button around its label.

Keep related account actions together. Measure the vertical gap between visible button edges in a native image at a known scale. Check each visible pairing as options change. Count both buttons’ insets and stack spacing once. Verify independent hit regions in the preview or running app. A screenshot alone cannot establish their size.

For related iOS buttons with visible shapes, try a 12 pt edge gap as a starting point. This is a layout heuristic. Apple’s [accessibility guidance](https://developer.apple.com/design/human-interface-guidelines/accessibility) suggests roughly 12 pt around shaped controls and 24 pt around borderless ones. Aim for [button hit regions](https://developer.apple.com/design/human-interface-guidelines/buttons) of at least 44 × 44 pt. Allow more space between separate tasks.

Check a short form before, during and after keyboard use. Repeat on a small screen and with larger text. Keep the focused field and last action reachable as content grows. With pinned actions and the keyboard visible, verify that the last field clears the footer and every button remains reachable. If a form that fits still bounces, check renderer support for adapting bounce to content size. Keep scrolling available for overflow and preserve any pull-to-refresh gesture.

## Review loop

Choose checks proportionate to the task. Skip adjustment steps if the result already meets the brief. The measurement script below is optional.

1. Discover list_preview_contexts and choose supported variants for the actual target.
2. Use review_page when available. For detailed comparisons, retain the relevant revision, render context and measurements in one logical coordinate space.
3. Inspect the complete page at readable size. Check alignment, text hierarchy, truncation, controls, contrast, media cropping, empty space and navigation. Inspect the states users actually encounter, including first-use, signed-in, recovery and edited-sheet states when relevant. A signed-out or default preview cannot verify an authenticated variant. Use the existing isolated preview/test dataset or a clearly labeled synthetic fixture.
4. For supported narrow alignments/gaps, call plan_layout_adjustment with the returned nodes, exact revision and same context. Pass its plan unchanged to apply_layout_adjustment. Read the measured result and verification flags.
5. For other changes, edit existing source properties through a guarded operation. Render again and verify affected elements and surrounding content.
6. Inspect the final images after the final source edit. Keep before/after exports in separate directories when the renderer can reuse filenames.

A resolved text or button frame may extend beyond its visible label. Check visible edges, wrapping and typographic hierarchy in the matching image. Use a reported hit region to check target geometry, and confirm activation with an applicable app-owned test. With a screenshot-only reference, record approximate image measurements in pixels and keep them separate from logical Appmost coordinates. Use the [reference comparison workflow](reference-fidelity.md#compare-before-declaring-completion) to choose what to measure.

A stale context, unsupported row relationship or verification failure calls for fresh inspection, not a modified plan. Do not infer row indexes from visual order. Resolved x/y coordinates are measurements, not a new absolute-positioning model.

## Capture tab navigation

Identify the owning tab, including when the page uses an adaptive split layout. Select that tab and reach the page through its intended navigation. Export the full app view and open the image to verify that the tab bar is visible in its device-specific position and highlights the owning tab. If a standalone render omits the bar, recapture through the tab container. Report any remaining renderer limitation. For a modal or full-screen state designed to hide the bar, preserve that presentation.

## Verify vertical spacing

Choose gaps by relationship before editing. A compact starting scale is 4–8 logical points for related labels and explanations, 8–12 within a group, around 16 for a card inset, and 24–32 between independent sections. Follow the app's established scale and let wrapping grow naturally. Prefer an even outer inset on a simple card. Assign spacing once to the container or the separation at that boundary. Compare the title-to-first-text gap with regular row gaps and check the distance from the final visible text to the painted bottom edge.

Use `review_page` for native. For web, discover `render_web_page` and set `includeLayout: true` when its schema advertises the option. Use the exact measured text node IDs and the row that paints the card. Verify in the matching image that floating bars and other overlays leave the selected text and card edges unobscured. In `python3 -B scripts/measure_vertical_spacing.py REPORT --surface CARD_NODE --line TITLE_NODE --line FIRST_LABEL,FIRST_VALUE --line LAST_LABEL,LAST_VALUE --expected 16 12 8 16`, replace the placeholders with exact node IDs selected from the same report. The script reads the report's logical unit and checks both text gaps and surface insets against the stated tolerance. Exit status 1 marks an out-of-tolerance measurement and status 2 marks unusable inputs, including missing or vertically clipped nodes. The check uses the painted frame when reported. With an older report that only has a row frame, supply `--surface-margins TOP BOTTOM` only when the image confirms that the measured row includes those external margins. Remeasure the final revision in the same context. Use `compare_page_layout` for native comparisons when available. For web, keep the same viewport, appearance and full-page setting and check the same selected nodes in both reports. Read reported card-spacing findings as review cues, preserving deliberate section boundaries.

Inspect both the row height and its rendered content alignment if the card padding is even but visible insets differ. A noninteractive metadata row with an inherited minimum height can introduce asymmetric clearance. Use a content-sized composition while preserving readable text, wrapping, column alignment and control hit areas. Check a conditional-content variation and a narrow or larger-text context where relevant. If the target renderer only provides images, inspect its own export at the reported scale. A native layout report is evidence for that native render.

## Coverage and evidence

Prioritize the narrowest supported phone, an intended wider composition, relevant light/dark appearances and long translations. Use contact sheets for page coverage and individual images for detailed judgment.

For routine reviews, compare the default text size with a moderately larger size, such as two steps up on iOS (XXL). Check `list_preview_contexts` for available intermediate sizes, which can vary by renderer. Verify the applied size in the render metadata. Report any missing intermediate option, scaling lock or unconfirmed size. Add a separate stress test at the largest supported size for accessibility reviews, dense values, pinned actions or suspected clipping.

Label native SwiftUI, other native renderers and web output accurately. A web render does not verify native layout. A preview image does not verify a store binary, authenticated backend or personal device. Check actual device/renderer support before proposing a matrix.

Where run_preview_test supports isolated input callbacks, exercise the relevant control and assert its effect on dependent content against the exact saved source. Logical row visibility can include offscreen content; inspect a supported scroll export before claiming the last content is reachable above floating native chrome. A separately authored empty-state fixture verifies that state, not the tap or transition that would produce it. Preserve the original source-bound receipt and identify unsupported actions explicitly.

Prefer app-owned rendering. Other capture or automation methods require appropriate user authorization and host permissions. When a comparable render is unavailable, finish source checks and identify the unverified variant.

Platform reference: [Apple Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/). Fetch relevant current component guidance when a task depends on platform-specific behavior.

## Surface-padding corrections

Use existing inner-padding fields on the editable surface owner and render again. Preserve the card/group outer edge, natural wrapping and interactive hit areas; do not shrink or clip text to manufacture clearance. For continuous native groups, respect the group boundary and avoid inserting separate vertical gaps or rounded backgrounds between every row.

Read each automatic adjustment contract. A plan that translates a whole row while conserving total padding does not add internal space against its own background. Do not use such a plan as a surface-inset fix. Use an eligible existing edit/review operation instead. If the actual painted owner or its editable spacing cannot be established, retain the source and report that specific correction as unverified; do not claim a safe automatic fix.
