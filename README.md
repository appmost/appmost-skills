# Appmost skills

Practical agent workflows for creating, reviewing and delivering apps through Appmost's MCP tools.

**Beta:** these workflows have passed package checks and selected native app trials. The full behavioral evaluation is still in progress; app output needs visual review.

| Skill | Use it for |
| --- | --- |
| [appmost](skills/appmost/SKILL.md) | Build and edit Appmost apps; choose components; connect navigation and data; validate and improve actual rendered pages. |
| [appmost-release](skills/appmost-release/SKILL.md) | Prepare store material, verify exact source and build evidence, and carry out explicitly authorized distribution operations. |

The skills target **Appmost**. Appmost Design is a separate product with a different capability set; a dedicated Design skill is outside this initial package. These workflows do not develop the Appmost editor's implementation.

## Install

An existing Appmost MCP connection is required. A skill supplies workflow knowledge; it does not start Appmost, grant account access or install an MCP server.

In Codex, ask the built-in skill installer:

```text
Install the appmost skill from https://github.com/appmost/appmost-skills/tree/main/skills/appmost
Install the appmost-release skill from https://github.com/appmost/appmost-skills/tree/main/skills/appmost-release
```

For other Agent Skills hosts, install the complete selected skill directory using that host's supported mechanism. Read [installation](docs/installation.md) for local folders, authenticated access where required and the optional plugin package. Licensing follows the revision you install; consult its included license.

Example requests:

```text
Use $appmost to build a small library app with a searchable list and a detail page.
Use $appmost to review the current app on a phone and tablet and fix the measured layout issues.
Use $appmost-release to prepare TestFlight for internal testers with an App Store-eligible build; inspect readiness before starting a build.
```

## Development channel

Develop and test candidates on staging, then promote verified content to main without pull requests. The main installation URLs above remain the stable default. For candidate installation, linked local checkouts and the distinction between complete skill tests and prompt experiments, read [stable and candidate installations](docs/installation.md#stable-and-candidate-installations) and the [contribution workflow](CONTRIBUTING.md#development-and-promotion).

## What the workflows improve

- Discover the connected host's actual tools and current schemas before authoring.
- Use focused template queries and structured edits instead of repeatedly transmitting an entire project.
- Check rendered results and make focused, revision-guarded corrections where needed.
- Distinguish a preview image, a build receipt, review acceptance and current store availability.
- Preserve existing authorization boundaries, project data and concurrent changes.

The appmost skill follows the project's language, design system and target platform. It includes examples of native controls and Appmost layout behavior. Image generation, sketches and local measurement scripts are optional.

Both skills include an installed format compatibility record: targeted document major, exact reviewed public format release, review date, evidence scope and immutable source. That review baseline is separate from the skill version and the running host's capabilities. Read [compatibility](docs/compatibility.md) for the current baseline and update process.

The skills use public MCP contracts and synthetic examples. They neither copy the full format specification nor guarantee that a renderer, backend or store review will succeed.

## License

This revision uses the [Appmost Skills Limited Use License 1.0](LICENSE), a custom restricted license, not an open-source license.

- Use with Appmost is free, including professional and commercial work building apps for customers. Private adaptations and processing by AI hosts acting on your behalf are allowed for that purpose.
- Republishing or redistributing the skill material, and using it in a competing app-building, app-generation or app-editing product or service, requires prior written permission from Appmost AB and any other applicable rights holder.
- Apps and other output you create through permitted use can be distributed and commercialized without adopting this skill license. Redistributing the skill files, reference documentation or helper tooling themselves remains restricted.

The license does not make Appmost subscriptions or third-party services free. See the full license for its scope and conditions. If the repository becomes public, [GitHub's hosting terms](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository) still permit viewing and forking within GitHub. This license does not expand those platform permissions into broader reuse rights.

## Validate and package

Python 3.10 or later is sufficient; repository tooling has no third-party Python dependencies.

```sh
python3 -B scripts/validate.py
python3 -B -m unittest discover -s tests -v
python3 -B scripts/package.py
```

The packager creates reproducible skill ZIPs under `.build/packages/`, includes only validated skill contents and never overwrites an existing output. Use a fresh `--output` directory for a new packaging run. Tests keep temporary files under `.build/tests/` unless `TMPDIR` selects another project-local location.

The root [plugin.json](plugin.json) and [marketplace catalog](.agents/plugins/marketplace.json) offer an optional skills-only plugin. They contain no credentials or bundled MCP connection. Nothing in this repository installs itself or changes global agent settings.

Read [the initial synthetic trial](evals/initial-trial.md) for actual findings and verification limits.

See [compatibility and sources](docs/compatibility.md), [evaluation scenarios](evals/README.md), and [contribution and publication rules](CONTRIBUTING.md). Repository checks validate structure and packaging; meaningful skill quality still needs the documented behavioral and visual evaluation.
