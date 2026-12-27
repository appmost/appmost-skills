# Native Appmost design choices

Use these examples where they fit the brief, platform and project. Check the actual Appmost contract for supported choices.

## Native controls first

| Intent | Prefer in Appmost | Avoid |
| --- | --- | --- |
| Top-level sections | Existing native tab/page navigation and supported tabbar settings. | A row of bottom buttons that duplicates or hides the real tab bar. |
| Hierarchical detail | Ordinary push navigation and system back behavior. | A drawn back button inside page content plus the native back control. |
| Modal exit | A supported dismissal control with a clear label or accessible symbol. | An ambiguous exit that silently commits or discards edits. |
| Save / finish | A distinct confirmation action when changes are staged. | An unlabeled control with an unexpected side effect. |
| Current-page actions | Native navigation/toolbar items or an anchored native menu when suitable. | A permanent stack of large CTA cards for every action. |
| Choice / input | The corresponding supported picker, toggle, stepper, segmented control or text input template. | Simulated native controls built from decorative labels and images. |
| Feedback | Inline guidance near a field, a brief status message for completion, or a dialog when a decision is needed. | Hiding a required recovery action in a fleeting message. |

Follow platform conventions for Back, Close, Cancel and confirmation. A native X can work for dismissal where supported. Protect unsaved changes and explain what will be discarded. [Apple toolbars](https://developer.apple.com/design/human-interface-guidelines/toolbars), [close role](https://developer.apple.com/documentation/swiftui/buttonrole/close).

A SwiftUI API being available does not mean that an Appmost payload exposes it. Use the existing page dismissal and bar-item contract first. If the required native option is not exposed, report that capability gap instead of inventing a field or rewriting the runtime.

## Align actions with content

Use the project's layout and reading direction. A compact action can align with its heading, a centered command can anchor an empty state, and a toolbar action can sit at the trailing edge. Compare the visible label, painted surface and hit area separately.

Choose emphasis by role. A filled button can highlight a primary command. A text button can suit a secondary action when its purpose and interactive state are clear. Keep static facts visually distinct from links and controls. Verify accessible labels, touch targets and wrapping.

## Selection controls

Use a consistent native segmented control for comparable short choices, including chart ranges and list filters. Verify immediate press feedback and selection animation before expensive content updates. Test rapid changes and confirm the last selection wins. On tappable rows, check the held state against both opaque and transparent backgrounds. Keep native controls responsible for their own feedback.

Use a supported checkbox or toggle for an independent setting. Use a supported segmented control, radio group or single-choice picker for mutually exclusive options. Pair selection semantics with a visible control that shows the active state. Reserve link styling for genuine links, such as terms or licenses near sign-in.

When an option needs a checkmark or radio indicator, give it a dedicated leading or trailing slot. Reserve the same space and text inset in both states. Never put a selection checkmark inline with the label or append it to the label text. Keep the entire choice usable as one target and expose its selected state to accessibility where the host supports it.

## Group settings at the page or container level

Follow the app's settings layout. A plain list can group related controls with headings and spacing. For an inset grouped list, let the page style own shared backgrounds and outer corners. Explicit row backgrounds, radii, borders or vertical margins can split a continuous group into separate cards.

Use supported header and footer roles where appropriate. In a continuous group, check separator placement between related rows.

For a group that needs custom composition or a custom surface, use one container row per group with child rows. Give the background and rounding to that parent; keep child surfaces neutral. Choose either page-owned grouping or an intentionally composed group.

Inspect adjacent rows, headings and help text together. Check the intended grouping in relevant appearances and at larger text sizes.

## Titles across presentations

Check the page through its actual navigation path. A root page, a pushed detail and a modal can present the same title differently. If an expanded title is requested, inspect the first row at the top and the title as the page scrolls. A compact title can align differently across platforms.

If the design calls for a subtitle, check what the target bar supports. When only a single title is available, supporting text can sit in the content. Keep the page name meaningful and check for a duplicated heading or a missing navigation action. A preview that omits status indicators may still reserve space for them. Confirm the full presentation before removing apparent blank space.

## Titleless navigation and top-edge images

Prefer a transparent header over leading imagery intended to reach the top edge. A hidden navigation title alone does not establish that text can flow behind system bars. Preserve useful titles on ordinary lists/settings and meaningful page/tab labels. Keep native Back/Close actions instead of hiding the whole navigation bar.

Discover the existing fields in the current schema. Native V2 uses `appearance.navBarAppearance: "transparent"` and can keep its semantic `title` while setting `appearance.showTitle: false`. For fully transparent top-edge media, use `listProperties.hideTopScrollEdgeEffect: true` to remove the automatic top gradient. Use `listProperties.ignoreTopSafeArea: true` only for imagery intended behind the bars. In native list hosts, transparent navigation can itself remove the top safe area even when that flag is false. For titleless text/forms, retain normal navigation (`"o"`) with `showTitle: false` when needed for readable clearance; verify the actual first rows. Do not compensate with a hard-coded status-bar spacer. Generated-page DTO names differ: use `navBarAppearance`, `ignoreTopSafeArea`, and `hideTopScrollEdgeEffect` only when the advertised capability/schema supports them.

Inspect the first viewport and scrolled content in light/dark and larger text. Preserve readable status text and native actions with an intentional contrast treatment or an explicit material exception when necessary; do not insert an empty opaque band by default.

Do not give multiline headings a tiny, spacer-sized row minimum: some native label templates treat that as a compact single-line mode, even with explicit newlines. Keep a content-appropriate minimum and inspect the rendered heading.

## Liquid Glass on supported iOS

When the app uses Liquid Glass, let the native layer supply its material and accessibility adaptations. Preserve other supported treatments that fit the design and maintain readability.

Where the current Appmost button contract exposes glassEffect, its choices can include glass, clearGlass and prominentGlass. Verify those values and actual renderer support before authoring:

- glass: a restrained functional control requiring a legible material.
- clearGlass: a functional control over rich imagery/media when readability holds.
- prominentGlass: the primary functional action that needs emphasis.

These are supported-style choices, not instructions to convert every button. Do not place an opaque rounded fill or a second faux-glass capsule behind a system glass control. Do not hide the native shared background merely to force a static color match. A mini player or tab accessory should use its supported native host rather than duplicate the tab bar.

Use platform-appropriate fallback styling on older iOS and other renderers. Prefer semantic colors and inspect light/dark, bright media, larger text and available contrast/transparency settings. Do not disable system adaptation or claim an accessibility variant was tested without evidence. [Apple materials](https://developer.apple.com/design/human-interface-guidelines/materials), [Liquid Glass adoption](https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass).

## Discover the actual Appmost choices

Check the current schema/contract for these existing concepts before editing. Names below identify fields to look up, not a complete ready-to-apply payload:

| Concern | Contract concepts to inspect | Verification |
| --- | --- | --- |
| Dismissal | allowDismissButton, modal presentation and existing dismissal actions. | Exactly one appropriate visible exit, correct action and no lost edits. |
| Toolbar appearance | Existing bar items, appearanceStyle, grouping/spacing and hidesSharedBackground where exposed. | Native spacing/material preserved; primary emphasis intentional. |
| Glass buttons | glassEffect and supported renderer/OS behavior. | Actual native material rather than an image or translucent fill. |
| Top-level navigation | tabbarItems, page relationships and upsert_tabbar_settings where exposed. | Tab selection reaches tab roots; tabs are not ordinary push targets. |
| Readable wide content | maxCellWidth where exposed, applied coherently to the relevant row family. | Phone still fits; tablet content has an intentional shared readable width. |
| Content spacing | outerMargins, contentPadding, template insets and container spacing. | Actual measured edges and natural text growth. |
| Content clearance | review_page safeAreaFrame, navigationAlignmentFrame, visible accessory/sticky frames. | Important content clears the real chrome without double subtraction. |

## Insets have owners

The reported content bounds account for native navigation, tab bars, supported accessories and sticky content in that preview. Treat that as the baseline. Do not add a guessed tabbar-height spacer or another hardware safe-area inset to every row.

For short decision, onboarding or account screens, prefer a supported native pinned action area when primary and subordinate secondary actions should stay reachable while content scrolls. Discover the current host fields and count the actual footer and safe-area clearance once so the last content scrolls clear. Verify that its rendered background also shields scrolled content through the bottom safe area. Check long text, accessibility sizes, keyboard and compact heights; use a supported adaptive fallback if the footer would consume the viewport. Keep contextual list actions with their content.

On a continuous onboarding, account or editorial page, let the pinned action area continue the effective page canvas through the bottom safe area. Pinning alone is not a reason to add a different card or panel color. Use the same resolved theme surface and keep it opaque where it shields scrolled content; transparency that reveals text underneath does not provide continuity. Inspect the actual boundary in light/dark and at the initial and final scroll positions: identical authored colors can still resolve on different painted owners. Use a contrasting footer only when the design intentionally makes it a separate panel. Native navigation and tab bars retain their own system material.

Background imagery may extend under translucent chrome while readable content and tappable controls remain clear. These are different layout decisions. Check the first and last scrollable rows, keyboard/form state and any active player/accessory in the actual render.

Use native adaptation on wider layouts only where supported and appropriate. A rich full-width landing page should remain full-width; do not put it into a narrow split primary simply because the device is wider.
