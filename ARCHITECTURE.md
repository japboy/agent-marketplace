# Agent Marketplace Architecture

This document owns repository-level architecture. Plugin package invariants are owned by
`plugins/ARCHITECTURE.md`.

## Purpose

Each Plugin under `plugins/` is an APM package. Consumers can install it directly from its
repository path. Claude Code and Codex users can also install the same Skills through native
marketplaces. The native catalogs and Plugin manifests are generated from the package and
marketplace definitions.

## Project structure

```text
.
├── apm.yml                             # Marketplace and ordered Plugin list
├── plugins/
│   ├── ARCHITECTURE.md
│   └── <plugin>/
│       ├── apm.yml                     # Plugin metadata and native interface
│       ├── .apm/skills/<skill>/...     # Skill source
│       ├── .codex-plugin/plugin.json   # Generated Codex manifest
│       └── .claude-plugin/plugin.json  # Generated Claude Code manifest
├── .agents/plugins/marketplace.json    # Generated Codex catalog
├── .claude-plugin/marketplace.json     # Generated Claude Code catalog
├── mise-tasks/
│   ├── hooks-install                   # Repository-local Git hook setup
│   ├── marketplace.py                  # Shared helper for generation and drift checks
│   └── skills-check                    # Full or affected Agent Skills validation
├── styles/
│   └── AgentMarketplace/               # Repository-owned Vale rules
├── tests/
│   ├── apm/                            # Installation and frozen replay
│   └── vale/                           # Vale parser-scope fixtures
├── .github/renovate.json5              # Finite dependency-update policy
├── .github/workflows/quality.yml       # Format, prose, Skill, and distribution checks
├── hk.pkl                              # Git hook events and staged-file selection
├── .vale.ini                           # Repository-owned prose style entrypoint
├── dprint.json                         # Deterministic structured-file formatting
├── mise.toml                           # Native mise tools and declarative tasks
└── README.md
```

## Data flow

```text
plugins/<plugin>/apm.yml + .apm/skills/ ── APM install ── consumer project
            │
            └─ Plugin metadata + root apm.yml ── native Plugin manifests
root apm.yml ── APM pack ── Claude Code and Codex marketplace catalogs
```

Both catalogs resolve their sources from the repository root. Each entry points to the same
`./plugins/<plugin>` directory for both products. Both Plugin manifests reference `./.apm/skills/`,
so a change to a Skill reaches all installation paths from one source.

```text
Repository Markdown/JSON/YAML ── dprint check/fmt ── structural state
Repository Markdown ───────────── Vale check ─────── prose policy
Plugin-owned SKILL.md ── skills-ref ───────── Agent Skills format
Plugin topology ──────── architecture review ─ package ownership contract
Distribution inputs ──── marketplace-check ───── generated manifests and catalogs
APM packages ─────────── isolated APM install ── Skill deployment and frozen replay
```

Renovate validates each ordinary dependency update on its own candidate branch:

```text
Dependency declarations ── weekly candidate branches ── push CI
                                                          ├── failing ── Dependency Dashboard
                                                          └── passing ── PR ── main ruleset
```

For Agent Skill validation, the two finite entry paths converge before invoking the validator:

```text
pre-commit ── hk staged files ─┐
                               ├─ mise run skills-check ── uv run --locked skills-ref validate
manual / CI ── all Skill roots ┘
```

## Invariants

- Every Skill has one source directory at `plugins/<plugin>/.apm/skills/<skill>/` containing
  `SKILL.md`, scripts, references, assets, and evaluation fixtures as needed.
- Each Plugin's `apm.yml` owns its identity, version, description, author, repository, and targets.
  Its `x-agent-marketplace-native-interface` block supplies the display name, short and long
  descriptions, and suggested prompts.
- Root `apm.yml` is the source of truth for marketplace identity, publisher, ordering, source paths,
  categories, and tags. Catalog JSON files are committed outputs of the pinned APM generator.
- Catalogs are thin routing and classification layers. They expose the same ordered Plugin set and
  use explicit repository-relative source paths.
- Plugin directories contain physical files, not symlinks or references to a former canonical Skill
  tree.
- Cross-Plugin semantic recommendations may be optional, but runtime file references never cross a
  Plugin root.
- `.agents/skills/` and `.claude/skills/`, if generated for local authoring, are disposable
  projections. They are ignored by Git and never used for package installation.
- Licensing state does not define Plugin grouping. The repository, Plugin manifests, catalogs, and
  Skill frontmatter represent one repository-wide state described in `Licensing state`.
- `mise-tasks/` contains executable file tasks and non-executable helper scripts shared by tasks.
- Child Git submodules belong in `repos/`.
- Root `mise.toml` owns pinned development tools, direct single-command tasks, and the declarative
  read-only quality-gate graph. The repository has no Node.js runtime or JavaScript package-manager
  dependency.
- Root `hk.pkl` owns Git hook events and staged-file filtering. Its read-only pre-commit step passes
  changed paths as separate arguments to the same mise task used for full validation; the task maps
  them to unique owning Skill roots. A completely deleted Skill is absent and requires no format
  validation, while any remaining root is validated as a whole. The step explicitly disables fixing
  and stashing, so validation never mutates the working tree.
- Document quality has two explicit owners: dprint owns deterministic Markdown, JSON,
  JSONC-compatible Renovate JSON5, and YAML formatting, while the repository Vale style owns
  Markdown prose policy without automatic correction. `.github/renovate.json5` deliberately uses the
  JSONC subset of JSON5 and is explicitly associated with dprint's JSON plugin. The official Agent
  Skills reference CLI owns Skill format validation.
- dprint formats Markdown tables with one space around cell text and a short separator to keep
  source lines compact on narrow screens and reduce padding in agent inputs.
- Vale follows its native repository layout: `.vale.ini` is the root entrypoint, `styles/` is the
  `StylesPath`, and `tests/vale/` owns integration fixtures. The entrypoint selects only the
  repository-owned `AgentMarketplace` style; no external Vale package or `vale sync` step
  contributes policy. None belongs to an application or language workspace.
- Tool versions, remote artifacts, checksums, and supported platforms are finite repository state.
  mise resolves the independent dprint, Vale, and hk CLI versions from the native root `mise.toml`;
  its Aqua backend verifies upstream release checksums. APM uses mise's GitHub backend and its
  upstream release checksum verification. The root development dependency and lockfile pin
  [`skills-ref` to the official Git repository](https://github.com/agentskills/agentskills/blob/83021e2be457a9b6679148719c1f6074f0ad975e/skills-ref/pyproject.toml#L16-L17)
  because the maintainers
  [do not control the PyPI package of the same name](https://github.com/agentskills/agentskills/issues/355#issuecomment-4491558545).
  CI, hooks, and local commands use the same revision.
- `.github/renovate.json5` owns dependency discovery and update policy. Its enabled manager list is
  exhaustive for the repository: native managers own GitHub Actions, mise, and PEP 621 declarations;
  custom regex managers own uv's required version, duplicated hk versions, and dprint plugin
  versions with their content digests. The uv requirement uses PyPI's `uv` package name because PEP
  621 artifact updates pass dependencies from the same file to `uv lock --upgrade-package`. GitHub
  repository identifiers are not valid Python package requirements.
- Renovate creates ordinary update branches and PRs during the weekly Monday 00:00–03:59
  `Asia/Tokyo` window. Open PR branches may rebase outside that window to rerun CI against the
  latest `main`. Independent dependencies, including APM, have separate branches. Explicit groups
  cover the dprint CLI and its format plugins, hk and its Pkl declarations, the CI mise action and
  binary, and the Python and uv pins used to maintain the workspace lockfile.
- Renovate opens ordinary PRs after the candidate branch's checks pass. Internal checks such as
  minimum release age cannot substitute for CI. Failed candidates remain visible through the
  Dependency Dashboard and Actions. Major candidates have separate branches and require manual
  review. Minor, patch, pin, digest, rollback, and bump updates use Renovate-managed automerge after
  checks pass. Pre-1.0 minor and patch releases remain non-major by this policy.
- PyPI releases must be at least three days old before Renovate creates an update branch, matching
  uv's `exclude-newer` resolution policy. Lock-file maintenance uses the same weekly window in a
  separate manual PR. Dependency replacements also remain separate because Renovate does not combine
  replacement or lock-file-maintenance updates with ordinary dependency groups.
- Tracked code and documentation remain authoritative for project behavior and decisions.
  `agent-memory` searches, edits, and organizes notes in one externally specified Obsidian
  namespace. It maintains internal links and frontmatter tags to help readers reuse knowledge.

## Licensing state

Licensing is explicit finite state rather than an inference from absent or inconsistent files:

- `LicenseUndecided` is the current state. The repository contains no repository- or Plugin-level
  `LICENSE` / `LICENSES.md` files, no `license` metadata in catalogs or manifests, and no `license`
  field or repository-originated license terms in bundled Skills.
- `LicenseDeclared` is a future state entered only by an explicit maintainer decision. That
  transition must update this architecture, every affected distribution artifact, and user-facing
  documentation together.

`LicenseUndecided` is not an open-source declaration or a grant of reuse rights. Copyright and
provenance records remain distinct from a license declaration. Any future third-party material must
retain notices required by its source terms; if those requirements conflict with the current state,
the material must not be added until the licensing decision is resolved.

## Command ownership

The root `pyproject.toml` owns Python metadata and dependencies, not repository task aliases. The
standard `[project.scripts]` table declares installed Python console entry points whose values are
Python object references; uv therefore requires the project to define a build system before those
entry points can be installed. This repository does not introduce a Python package and build backend
solely to wrap `skills-ref`. `mise.toml` defines single commands and task dependencies. The
`marketplace-build` and `marketplace-check` tasks invoke the same non-executable helper,
`mise-tasks/marketplace.py`, through `uv run --locked python`. Only `marketplace-check` passes
`--check`.

File tasks are thin executable adapters. They resolve the repository root independently of the
caller's working directory, use portable POSIX shell where practical, and orchestrate locked tools
without reimplementing their validation semantics. `skills-check` has exactly two invocation states:
without arguments it validates every Plugin-owned Skill in stable path order and fails when the
collection is empty; with changed-path arguments it validates the unique remaining owning Skill
roots and succeeds without work when none remain.

The resulting ownership is explicit: `pyproject.toml` and `uv.lock` pin `skills-ref`,
`mise-tasks/skills-check` owns its repository invocation, and `hk.pkl` owns Git event and file
selection policy. The `hooks-install` task invokes hk with its `--mise` option, so hook execution
resolves the pinned tool environment without depending on interactive shell activation.

## Validation

`mise run format-check`, `mise run prose-check`, `mise run skills-check`, `mise run
marketplace-check`, and `mise run apm-test` are independent read-only gates. The executable mise
task enumerates every Plugin-owned Skill when called without arguments; hk passes only staged paths
under Skill roots during pre-commit. Both paths invoke the locked official Agent Skills reference
CLI. Cross-product directory, ownership, catalog, manifest, and licensing-state rules are
architecture review contracts owned by `plugins/ARCHITECTURE.md`; the repository does not
reimplement product schema validation. Native manifest and catalog drift and installation checks are
automated. Codex and Claude product validators remain release checks documented in
`plugins/ARCHITECTURE.md`.

The Quality workflow runs on pushes, including Renovate candidate branches before a PR exists. The
GitHub ruleset for `main` requires the format, prose, Skill, and APM distribution jobs to pass and
requires PR branches to be up to date with `main` before merge.

## APM distribution

Root `apm.yml` declares a marketplace with local sources under `plugins/`. The
`marketplace.versioning.strategy` setting is `per_package`, so each Plugin keeps its own version
when the marketplace or another Plugin changes. Consumers select the Plugin by its repository path.
Consumer dependency declarations, lockfiles, and installed Skills belong in the consuming project.

`x-agent-marketplace-native-interface` is a top-level extension in each Plugin's `apm.yml`. APM
preserves this data under `extensions` in the dependency's `apm.lock.yaml` entry without
interpreting or validating the values. The repository's generator reads the extension from the
Plugin manifest to supply the native presentation details.

`mise run marketplace-build` generates the native Plugin manifests and both catalogs. The generator
in `mise-tasks/marketplace.py` runs `apm pack --offline` for each Plugin in a temporary directory
containing only its `apm.yml`. This keeps existing generated manifests out of the inputs. It then
sets the Skill path, derives the homepage from the repository and Plugin path, uses the catalog tags
as keywords, and fills in product-specific fields from the extension and the catalog category. At
the repository root, `apm pack --offline --check-versions` validates versions and renders the Claude
Code and Codex catalogs. Commit these outputs so native clients can discover the Plugins without
running a build. `mise run marketplace-check` checks the generated JSON for drift without rewriting
the files. dprint checks formatting separately.

`mise run apm-test` installs local Plugins in an isolated consumer for Claude Code and Codex,
compares deployed Skill files with their sources, and repeats installation with `--frozen`. This
checks local delivery and replay. It does not exercise remote repository resolution or execute Skill
scripts. APM deploys Skills under their bare names. Installing the same Skill through a native
Plugin and APM in one project risks duplicate discovery.

## Official references

- [pyproject.toml `[project.scripts]` specification](https://packaging.python.org/en/latest/specifications/pyproject-toml/#entry-points)
- [uv project configuration and build-system requirement](https://docs.astral.sh/uv/concepts/projects/config/#project-packaging)
- [hk configuration](https://hk.jdx.dev/configuration.html)
- [hk and mise integration](https://hk.jdx.dev/mise_integration.html)
- [mise TOML tasks](https://mise.jdx.dev/tasks/toml-tasks.html)
- [mise file tasks](https://mise.jdx.dev/tasks/file-tasks.html)
- [uv dependency groups](https://docs.astral.sh/uv/concepts/projects/dependencies/#dependency-groups)
- [Vale `.vale.ini` and `StylesPath`](https://vale.sh/docs/vale-ini)
- [Vale styles and rule layout](https://vale.sh/docs/styles)
- [Vale `BasedOnStyles`](https://vale.sh/docs/keys/basedonstyles)
- [dprint JSON Plugin](https://dprint.dev/plugins/json/)
- [dprint configuration and plugin associations](https://dprint.dev/config/)
- [dprint Pretty YAML Plugin](https://dprint.dev/plugins/pretty_yaml/)
- [Renovate configuration options](https://docs.renovatebot.com/configuration-options/)
- [Renovate regex custom manager](https://docs.renovatebot.com/modules/manager/regex/)
- [Renovate GitHub release-attachments datasource](https://docs.renovatebot.com/modules/datasource/github-release-attachments/)
- [Agent Skills specification](https://agentskills.io/specification)
- [Claude Code Plugins reference](https://code.claude.com/docs/en/plugins-reference)
- [GitHub repository licensing guidance](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository)
- [APM manifest extension keys](https://github.com/microsoft/apm/blob/v1.0.1/docs/src/content/docs/reference/manifest-schema.md#312-extension-keys)
- [APM marketplace authoring](https://microsoft.github.io/apm/reference/manifest-schema/#7-marketplace-authoring-block)
- [APM pack and read-only drift checks](https://microsoft.github.io/apm/reference/cli/pack/)
- [APM marketplace package layouts and versioning](https://github.com/microsoft/apm/blob/v1.0.1/docs/src/content/docs/producer/publish-to-a-marketplace.mdx)
