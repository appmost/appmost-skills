# Implementing an approved visual reference

Use this guide when matching a design. For routine edits, work from the brief and current app.

## Choose a reference

Use the approved design, existing screen or written requirements. Check the intended state. An active loan can show the style of a receipt, but only a completed loan can show the returned state. Use relevant parts of a mismatched reference and explain significant uncertainty.

When asked for alternatives, preserve the original and compare proposals against the brief. Share images with other tools only when authorized. Verify implementation with a real render of the intended state.

## Optional reference check

For repeated comparisons, the [reference checker](../scripts/check_visual_reference.py) can detect changed image bytes or mismatched page, state or revision. It cannot verify approval or visual quality. Skip this step when unnecessary or when Python or local files are unavailable.

```sh
python3 -B scripts/check_visual_reference.py record review.json \
  --page receipt --state returned --revision SOURCE_REVISION \
  --image reference.png --provenance 'Approved receipt design' \
  --target 'The return date and receipt action share the summary group'
python3 -B scripts/check_visual_reference.py check review.json \
  --page receipt --state returned --revision SOURCE_REVISION
```

Use the installed script path. Keep records private as they include the local image path. Omit `--revision` for later comparisons when the source has changed and the design target stays the same.

## Map the complete reference before building

For substantial work, a short map can help identify which data and actions support each part of the design.

| State | Essential part of the reference | Intended native component and data or action | Evidence or open discrepancy |
| --- | --- | --- | --- |
| Reservation ready | Time and venue, availability, ticket total, confirmation and secondary edit action | Native heading and summary, current reservation data, and the existing confirmation and edit actions | Compare the full mounted screen with a populated reservation. Check both actions in that state. |
| No times available | Empty message and a way to change the date | Native empty state and existing date selector | Verify the empty state and recover via the actual selector. |

Include structural regions such as a focal header, graph and legend, grouped details, forms, or a primary action area wherever they define the reference. Include control placement and state, reading order, grouping and emphasis. Map a useful data role to its actual source, including whether unavailable values have an intentional empty state. When a component, binding or capability is missing, record the intended result, user-visible effect and what would resolve it. Continue independently implementable work with the original reference available for review. Use clearly labeled fixtures for layout experiments and carry any unresolved essential difference into acceptance. A later sketch can explore that difference. Use it as the acceptance target only if the user selects it or the established decision process approves it.

## Prove the hardest component first

Choose the relationship the template is most likely to break, such as a dense two-column item with independently tappable actions, a chart with a legend, or a grouped form with a long field value. Render one representative populated component in its actual native screen, with realistic long content and at least two items if list rhythm matters. Open that image before reusing the layout. Verify the visible text edges and control arrangement, not just the presence of the correct slots in source. If the template centers an action or adds spacing that breaks the reference, inspect its intrinsic layout and try a supported native composition before rolling it out. Keep the essential content and controls in the design while evaluating alternatives.

## Check the first viewport

From the full reference, choose one or two landmarks that identify the main task, such as the first result, the order total or the first recent activity. Note their top edge and what is fully visible at the expected initial scroll position. When density matters, count complete repeated items. An item behind or cut by a bar does not count. Include native navigation and sheet insets. If chrome or aspect ratio differs, set the viewport expectation explicitly and compare within-content spacing as a separate check.

A layout can contain every part of the map yet push the key content out of view. Check the height contributed by headings, selectors, auxiliary actions and each template's default insets before adjusting colors or repeating the layout. Review the longest realistic label and relevant selected or toggled states. At larger text sizes allow more scrolling and reflow, and check that important content and actions remain readable and reachable.

## Compare before declaring completion

**Define what passes.** Check the issues the user raised and the relationships that matter to the design. For a small edit, a direct visual comparison may suffice. When precise fidelity matters, choose relevant tolerances and use the measurement techniques below.

**Match the viewport.** Use the same renderer, appearance, language, text size, scroll position and control state where possible. For close comparisons, align viewport origins and scale images proportionally. Distinguish screen placement from spacing inside a component.

**Measure the visible relationship.** Prefer `review_page` and, when exposed, `compare_page_layout` for the app's before/after geometry. Bind the image to its source revision and render context, and use the returned model paths to find the relevant template or property. Verify whether a reported frame bounds the whole control, its text layout or the visible glyphs. Use comparable edges and units on both sides. For a raster-only sketch, use crop guides or a few tight regions around the same visible glyphs or edges. Record rendered image pixels or percentages of viewport width when the logical scale is unknown. Confirm estimates at readable size and allow for raster noise. Check type role, apparent size and weight, wrapping and line spacing by eye. Use source or renderer evidence for font identity, logical font size, exact baselines and touch targets.

For example, an equipment list has a name and availability on the first line, with Details and Reserve below. Its review could use the following checks. Use the screen's own targets and units.

| Required relationship | Example pass condition | Evidence to inspect |
| --- | --- | --- |
| Details aligned with the item name | `Details.left − name.left` stays within the stated tolerance at default text size | Visible glyph edges in both rows, with one leading guide inside each item |
| Reserve aligned with availability and Details | Right edges match within tolerance and the two actions share the row at default text size | Visible labels and their vertical placement, including the Reserved state with a longer label |
| Type hierarchy | The item name remains more prominent than the metadata, and the title retains the intended prominence | Compare the visible glyph size and weight at matched scale. Verify authored type roles if available |
| List rhythm and first viewport | Repeated item intervals fit the agreed range, and the expected number of complete items clears native chrome | Same name-to-name anchors across two intervals, full viewport and last visible action |

If the images disagree with template or validator output, inspect the images at readable size and trace the owning component. Use a surgical crop, vertical guide or overlay to resolve uncertainty while retaining the full comparison.

**Address visible issues.** Trace a discrepancy to the owning row, container or native control. Check template slots and intrinsic insets. After a correction, inspect adjacent content too. Equal button widths can still leave an oversized gap.

**Review adaptations in their own states.** Use a narrow supported width, larger system text or a long translation when these can change the layout. Use meaningful fixtures such as both toggle states, long values and an empty or error state. Allow natural wrapping and reflow while preserving action meaning, focus order, independent touch targets and scroll access to the last important control. Verify critical activation and data-driven transitions with an applicable app-owned test.

## Decide visual acceptance

Stop when the result meets the brief. A correct first render needs no further edits. Resolve obscured actions, incorrect states and unreachable content where possible. Identify unresolved differences and missing evidence. A fixture can demonstrate layout. To verify a transition, exercise the supported action and inspect the resulting state.

## Disclosure on rich content

A hero, image-led feature or multi-section container should not acquire a trailing chevron solely because it is tappable. Its position can float beside the image and consume the intended media/text width. Omit it by default and retain the navigation action and accessible interaction. Use the current supported disclosure setting on the actual owner; do not remove navigation to hide its arrow.

Compact single-destination list rows may retain native chevrons. A user-requested visible CTA should remain visible; hiding a chevron does not authorize replacing the CTA or adding a duplicate action. If the user explicitly requests another affordance, follow that choice and inspect its full component bounds.

## Optional fidelity score

A numeric score can make successive reviews comparable, but it is a declared review rubric, not an objective percentage of visual sameness. Choose weights before scoring and keep them fixed across a comparison. For example:

| Dimension | Example weight |
| --- | --- |
| Typography and wrapping | 30 |
| Composition and hierarchy | 25 |
| Spacing and alignment | 20 |
| Imagery and crop | 15 |
| Colors and component details | 10 |

Rate each dimension 0–4: absent/incompatible, major differences, several material differences, minor differences, or close within the stated adaptations. Compute `sum(weight × rating / 4)` on a 0–100 scale. Preserve per-dimension observations, context and unverified items; do not invent scores for unseen states. Report measured geometry separately from visual judgments. A high total cannot cancel a missing primary action, unreadable text, incorrect font role or broken flow. Agree any pass threshold with the task rather than making one universal.

Pixel differences or SSIM can flag changed regions when images are aligned. LPIPS provides a learned perceptual distance. Neither alone proves that an interface matches its hierarchy, type roles or behavior, and neither should be relabeled as a percentage of design fidelity. Reference: [SSIM example](https://scikit-image.org/docs/stable/auto_examples/transform/plot_ssim.html), [LPIPS research](https://richzhang.github.io/PerceptualSimilarity/).

## Evidence and handoff

Summarize the result and remaining differences. Include comparable captures or measurements when requested or useful. For detailed audits, identify the source, renderer and state each capture covers. Keep private evidence in an authorized location. Report visual findings separately from tested behavior.
