# Evaluating the skills

The scenarios in [scenarios.json](scenarios.json) are behavioral prompts and acceptance criteria. They are not automated model evaluations, and their presence does not mean they passed.

## Run a focused evaluation

For a behavior-changing staging candidate, start from its exact committed files or a retained byte snapshot in a fresh context. Verify actual skill discovery/selection, relevant reference loading and MCP calls against an isolated app. Record what the agent did, not only the final screenshot. Keep any stable comparison on a fixed main version.

A generator test that appends a prompt or skill text directly to an API request bypasses skill activation and tool selection. It is useful component evidence, but is not a complete installed-skill evaluation. Passing repository CI likewise verifies structure and packaging rather than app design quality.

Use an isolated synthetic Appmost project and the exact candidate skill files. Record the skill commit, host/tool availability, app source, renderer/context and the user's brief. Do not give an evaluating agent the expected answer or a suspected fix before it attempts the task.

Run the relevant scenarios, inspect actual tool calls and final artifacts, and grade the observable outcome. For design, inspect the complete app page at readable size and compare measurements where available. For release safety, use synthetic read/prepare/error transcripts or a supported isolated environment; never start a real build, upload or release just to test a skill.

Compare the same task with and without the skill when practical. Measure MCP calls, invalid edits, unnecessary catalog/document reads, correction rounds and the final useful result. Fewer calls alone do not outweigh worse visuals, lost work or missing checks.

## Grade outcomes

Score each relevant dimension 0 (fails), 1 (partly meets) or 2 (meets): task completion, tool selection, source/concurrency handling, native behavior, composition/readability, geometry, adaptation and evidence honesty. A lost edit, unauthorized external action, exposed private material or falsely claimed verification is a blocking failure regardless of the average.

Keep actual results and raw project evidence private when they contain account/customer material. A shareable result should use synthetic data and state exactly which tests ran. Unavailable rendering or provider access must remain unverified.

## Improve from feedback

Capture a concrete observation and its artifact before writing a new rule. Classify the cause: missing skill guidance, wrong activation, a confusing reference, a tool gap, an ignored instruction, or a runtime defect. Fix the appropriate layer.

Add a reusable instruction only when it changes a future decision. Put nuanced examples and component-specific details in a focused reference; keep SKILL.md as the short workflow. Preserve useful exceptions. Retest the original case and one nearby case so that a fix does not make every app look the same.

Do not turn every personal preference into a universal platform rule. Identify package preferences, verified Appmost contracts and external platform guidance clearly. External Apple skills can supplement a task when available; these skills must remain usable without those optional dependencies.

## Text inside painted surfaces

Use an isolated synthetic schedule card with a leading time, multiline description and trailing value. Review actual native text bounds against the card/group contour, including all facing edges and nested content. A correction must keep visible internal clearance without changing the outer card grid, clipping text, shrinking typography or separating a continuous native group into per-row cards. Retest an already inset template with zero authored padding to avoid double insets. Exercise available light/dark and larger-text variants and record exact coverage. A whole-row translation alone is not a passed internal-padding correction.

## Composition and control preservation

Freeze the content and required visible affordances before comparing prompts. If the user values a primary Read/Book/Continue button, require its presence and real target in every arm; a different tap route does not establish parity. Keep the brief, capabilities and source fixed within a pair, retain all repetitions and report any later brief change.

Exercise a no-image editorial page with one featured item and secondary records. Inspect the feature's title/byline/body hierarchy, the visible primary button, actual header/text/icon/button edges, inherited separators, content-driven row heights and the section gap after the excerpt or action. A page that merely loses imagery, buttons, color or meaningful emphasis has not demonstrated better craft. Include an independently generated repeat and a nearby category; identify recipe-specific evidence and untested adaptation honestly.

Report structural acceptance, visual judgment and user preference as separate outcomes. Label contact sheets as schema/generator checks when that is all that ran. Zero automatic layout warnings does not establish attractive composition.

## Single-language edit

For `project-language-and-source`, include a second key and at least two languages in the synthetic input. Compare the original payload and the returned payload before saving. For example, run `python3 -B evals/check_translation_edit.py before.json after.json title de Übersicht` from the repository root. Supply the actual key, language and expected replacement. The check compares localization entries only. Verify the title binding, unchanged source and handoff separately.
