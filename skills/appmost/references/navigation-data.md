# Navigation, state and data

## Navigation

Use stable page/row/action IDs returned or accepted by the current contract. For a new destination, prefer a structured operation such as add_page_with_navigation when available so the page and link stay consistent. Check every root tab, pushed destination, back path and return-to-root action after changes.

Use ordinary pages and existing actions for stack/tab navigation. Reserve panel replacement routing for an intentionally selected detail inside an eligible split container. Do not create a parallel menu hierarchy or new serialized navigation fields to express unsupported behavior.

Treat a trailing disclosure chevron as a promise of a push onto the current navigation stack. Check the destination's presentation as well as the source action. Verify Back returns to the same list and position. Omit the chevron for commands, browser links and modal tasks. A dedicated compose button can open a sheet.

On a tap, prefer opening the destination immediately and loading its content there. When a prerequisite must finish first, acknowledge the press immediately and keep one accessible progress indicator across the whole operation. Put status text in the indicator. While a blocking operation owns a sheet, test dismissal by gesture and by button, cancellation, failure and recovery.

## Tab transitions

Trace both the link and the destination's own actions. Inspect conditional branches at first selection, revisit, resume and automatic or manual refresh. Include preloaded tabs where supported. Check whether a background tab can present a page, reset the active selection or interrupt another task. An ordinary tab change should land on the requested section without adding an unexpected Back or Close action.

Review row and button links to existing tabs as well as toolbar actions. Prefer the visible tab for routine navigation and flag redundant shortcuts. Keep a purposeful shortcut when it clearly selects the intended tab. Test explicit incoming links, restored sessions and required access checks separately. A pending destination should open once at the intended time.

## Account entry

When sign-in and registration are two paths through the same short task, prefer one native modal from each entry point. Keep registration inside that presentation. Back can return to sign-in and closing the flow should restore the presenting context. Preserve a required standalone onboarding or provider flow.

Check cancellation from both paths, failed authentication and successful completion. On success, dismiss the modal before any intended tab selection or continuation. Verify the destination opens once. Preserve required verification steps and never treat cancellation or a failed check as success.

## Top-bar actions and destinations

Match an action's symbol and accessible name to what it actually does. A notification bell must open a real notification experience, never act as a disguised shortcut to Profile or another tab. Omit optional utility actions when the app has no useful matching destination; do not invent messages, unread badges or empty feature shells to justify an icon.

For a short, self-contained utility opened from the top bar, prefer a native modal sheet or supported popover that returns to the same context on dismissal. A notification inbox or filter task can fit this pattern when it has real content and a clear exit. Prefer push navigation for an actual detail in the current hierarchy, and a menu for immediate commands. Back, Close, Save and in-place actions retain their own semantics. Do not convert every top-bar action into a modal or add one merely because a button is in the navigation bar.

Keep peer sections in the tab bar or sidebar. An explicit, clearly labelled cross-link may select a tab when the flow needs it; do not push a duplicate tab root or use an unrelated utility symbol. Check the action destination and return path in addition to the screenshot. Respect an existing navigation choice during layout-only work; propose a flow correction separately when it changes behavior.

This is a design recommendation, not a format requirement or automatic rewrite. Use the host's existing presentation fields and native dismissal controls. Apple's [modality guidance](https://developer.apple.com/design/human-interface-guidelines/modality) limits modal presentation to a clear task benefit; its [toolbar guidance](https://developer.apple.com/design/human-interface-guidelines/toolbars) distinguishes actions and hierarchical navigation from top-level tab navigation.

## Variables and bindings

Choose root or page scope deliberately. Verify each binding against a declared variable, object model, integration and operation. Use supported upsert/binding tools and validate_data_flow_bindings or the current equivalent. A declaration is not proof of a successful request or a parsed response.

For repeated-row selection, do not assume that a similarly named root variable receives the selected item. Check the host's selection scope. Use distinct names for the row selection and shared destination state; pass the selected object through existing navigation parameters or explicitly copy it before navigation. Verify two different items and a missing selection. A separately populated destination fixture does not test that transfer.

Keep authored form values, preview values, persistent backend state and test fixtures distinct. Preserve loading, empty, error and populated states where they affect the user's flow. Do not insert real credentials, sensitive customer records or production-only identifiers into a demonstration.

## First load, refresh and recovery

For a failed native request, present a concise native alert with a useful next step. Avoid temporary error rows that move the content. Keep persistent empty states and field validation near the relevant content. Show a retry only after a confirmed failure. Keep the last valid result visible during same-context refresh and give manual refresh immediate visible feedback. Prevent repeated alerts from automatic refresh or inactive tabs.

Record transitions with the app's own tools or a simulator when available. Inspect the first and last frames, the presenting page beneath a closing sheet, and gaps between consecutive requests. Check whether a test substitute skips provider-specific feedback or dismissal handling. Test successful, failed and repeated requests independently.

- When supported, delay the first response in an isolated test. While waiting, show a supported skeleton that follows the expected layout or a concise progress indicator. Include an accessible loading status. Verify that the selected loading treatment covers the actual request path, including manually triggered reads.
- Distinguish a successful empty result, a failed request and a request that has yet to start. Show recovery actions on failure. If loading depends on a session or another read, verify that completion starts the waiting request without a second tap.
- Refresh populated content in place where safe. Keep valid values visible for the same account and selection during the request. Indicate refresh failure and make stale values clear or hide them when freshness matters. Clear or hide prior data immediately when its owner or scope changes.
- Test delayed and reordered responses, retry, and a change of account, record or filter during loading. Preserve the latest user choice. Check for duplicate reads on return and verify a late reply cannot overwrite a newer selection or expose another account's data.

Use supported isolated callbacks or a controlled model test when available. Record which transitions actually ran. A settled preview can establish layout for one state. It cannot establish response order, interaction timing or whether a loading indicator appeared between states.

## Backend work

Use the current integration and endpoint contracts. During UI generation, prefer isolated mock/test data and local validation; do not start Firebase, deploy functions, execute arbitrary JavaScript or call write-capable production endpoints merely to populate a preview.

When the user explicitly requests a real endpoint test, confirm the target, environment and effect from the existing request and contract. A network test may mutate remote state. Use the app's supported endpoint test only within that authorization, and inspect sanitized results instead of displaying secrets.

## Isolated test data

Discover list_current_project_test_data and the host's selection/testing operations. Do not assume hosted MCP or Appmost Design supports local test datasets. Preserve the normal backend selection and restore a temporary preview selection through the supported operation after testing.

If available, prepare_test_run validates an exact saved source and returns a plan; it does not prove a build ran, a simulator launched or an authenticated session exists. run_preview_test exercises only its advertised supported callbacks and conditions. Read its restrictions before proposing interactions.

Prefer app-provided isolated tests. Follow the user's authorization and host permissions for any other testing method. Report unsupported interactions and continue feasible validation.
