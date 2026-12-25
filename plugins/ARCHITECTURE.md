# Plugin Collection Architecture

This document owns the structure and release invariants shared by every Plugin under `plugins/`.
Individual Skill workflows and runtime requirements remain owned by their `SKILL.md`.

## Classification

| Plugin | Install intent | Owned Skills |
| - | - | - |
| `workflow-tooling` | Maintain and extend agent workflows | `agent-memory`, `agent-skill-authoring`, `handoff-context-summarization` |
| `software-delivery` | Refine plans and record delivered changes | `git-commit-creation`, `github-pull-request-creation`, `github-issue-plan-refinement` |
| `language-quality` | Research terms, improve Japanese, and interpret remarks | `japanese-naturalization`, `term-translation-research`, `interpretation` |
| `design-engineering` | Reconstruct design systems from evidence | `design-system-reverse-engineering` |
| `web-engineering` | Review Web implementation, tests, and state architecture | `web-design-standards-review`, `frontend-test-value-assessment`, `xstate-architecture-review` |
| `software-architecture` | Apply documented architecture patterns | `architecture-pattern-application` |

Plugin names express install intent in approximately two words. The marketplace already establishes
the agent context, so Plugin names do not use an `agent-` prefix.

In `language-quality`, `japanese-naturalization` revises the wording of an assistant response,
`term-translation-research` selects terminology from evidence, and `interpretation` relays one
participant's remarks to another so they can understand the speaker's purpose, conditions, and
expected response. Interpreting can take place within the same language or between the agent and its
user.

## Canonical Plugin layout

```text
plugins/<plugin>/
├── apm.yml
├── .codex-plugin/plugin.json       # Generated
├── .claude-plugin/plugin.json      # Generated
└── .apm/skills/
    └── <skill>/
        ├── SKILL.md
        └── scripts|references|assets|evals (when needed)
```

- The Plugin's `apm.yml` owns shared release metadata, including its version.
- The `x-agent-marketplace-native-interface` block in that file supplies presentation metadata such
  as the display name and suggested prompts.
- Both generated Plugin manifests point to the same physical `.apm/skills/` directory.
- Root `apm.yml` declares the ordered Plugin list for both generated marketplace catalogs.
- Each Skill directory is complete and uses relative references within its own root. Optional
  references to another Skill by name do not create a file or installation dependency.

## Architecture contract

This document is the normative source for collection structure. Contributors and reviewers confirm
these states when changing a Plugin, Skill, catalog, or manifest. `marketplace-check` verifies both
generated manifests and both catalogs. `apm-test` verifies installation and Skill file preservation.

A Plugin release is ready only when all of these states are true:

1. `Owned`: every Skill name is unique across the collection.
2. `SelfContained`: no file in a Plugin is a symlink and no runtime file path escapes the Plugin
   root.
3. `Described`: both generated manifests match the Plugin's `apm.yml` and the corresponding
   marketplace entry.
4. `Cataloged`: both marketplaces expose the same ordered Plugin set and resolve each entry to its
   directory under `plugins/`.
5. `RightsStateKnown`: every distribution artifact agrees with the repository-wide licensing state.
   The current `LicenseUndecided` state contains no license files, metadata, or Skill terms.
6. `Reviewed`: the complete change has been reviewed against this architecture contract, and the
   applicable Agent Skills, Codex Plugin, Claude strict validators, and APM integration gate pass.

Do not publish or install a release from an intermediate state.

## Change review

For every collection change:

1. Confirm each Skill appears under exactly one owning Plugin listed in `Classification`.
2. Confirm every Plugin matches `Canonical Plugin layout` and contains only physical files.
3. Update the Plugin's `apm.yml` as needed, including its native interface extension. For catalog
   changes, edit root `apm.yml`. Each local source points to `./plugins/<plugin>`.
4. Run `mise run marketplace-build` and `mise run format`. Commit the generated Plugin manifests and
   marketplace catalogs with their inputs.
5. Confirm every Plugin, manifest, catalog, and bundled Skill agrees with the licensing state in the
   repository `ARCHITECTURE.md`.
6. Run the repository and product validators in `Release validation` before release.

## Release validation

Run the complete read-only repository gate:

```bash
mise run check
```

Validate every Codex Plugin:

```bash
for plugin in workflow-tooling software-delivery language-quality design-engineering web-engineering software-architecture; do
  uv run --with pyyaml python ~/.codex/skills/.system/plugin-creator/scripts/validate_plugin.py "plugins/$plugin"
done
```

Validate the Claude marketplace and every Claude Plugin:

```bash
claude plugin validate . --strict
for plugin in workflow-tooling software-delivery language-quality design-engineering web-engineering software-architecture; do
  claude plugin validate "plugins/$plugin" --strict
done
```

## Authoring quality

The repository-level dprint gate inspects physical Markdown, JSON, and YAML under this directory;
Vale inspects its physical Markdown directly. Generated discovery projections never become the
input. dprint owns deterministic structure, Vale owns non-correcting prose policy, and the official
Agent Skills validator owns Skill format validation. Reviewers confirm Plugin ownership. The
automated checks cover generated manifests, catalogs, and APM installation.

Formatting exceptions are local proof obligations. The literal reviewer prompt inside
`software-delivery` is range-ignored because its helper extracts and sends those exact bytes at
runtime. Four nested-fence templates in `design-system-reverse-engineering` are range-ignored
because recursive formatting removes bracketed placeholders or collapses significant ASCII-diagram
line breaks. Their outer four-backtick fences keep the embedded three-backtick examples valid and
keep the entire template in Vale's code-block exclusion. Other fenced Markdown examples may be
canonicalized.
