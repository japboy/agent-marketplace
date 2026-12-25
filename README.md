# Agent Marketplace

Install Agent Skills with [Agent Package Manager (APM)](https://microsoft.github.io/apm/). Each
Plugin is an APM package that you can also install through Claude Code or Codex.

## Plugins

| Plugin | Purpose |
| - | - |
| `workflow-tooling` | Maintain and extend agent workflows |
| `software-delivery` | Refine plans and record delivered changes |
| `language-quality` | Research terms, improve Japanese, and interpret remarks |
| `design-engineering` | Reconstruct design systems from evidence |
| `web-engineering` | Review Web implementation, tests, and architecture |
| `software-architecture` | Apply documented architecture patterns |

## Installation

### APM

From the consuming project, install a Plugin directly from its repository path. This example uses
APM 1.0.1 and targets both Claude Code and Codex.

```bash
apm install japboy/agent-marketplace/plugins/workflow-tooling --target claude,codex
```

Replace `workflow-tooling` with any Plugin above and select the targets you use. APM deploys Skills
by name, so invoke `agent-memory` without a Plugin prefix. Commit the project's `apm.yml`,
`apm.lock.yaml`, and deployed Skills. Run `apm install --frozen --target claude,codex` to reproduce
the locked installation.

### Native Plugins

Choose one installation method per Skill in a project to avoid duplicate discovery. Start a new
session after installation and check each Skill's runtime prerequisites.

For Codex, run:

```bash
codex plugin marketplace add japboy/agent-marketplace
codex plugin add workflow-tooling@agent-marketplace
```

For Claude Code, run:

```bash
claude plugin marketplace add japboy/agent-marketplace
claude plugin install workflow-tooling@agent-marketplace
```

## Architecture pattern migration

`architecture-pattern-application` is now owned by `software-architecture`. It replaces
`web-engineering:web-architecture-pattern-application` and includes both route-state product
analytics and monorepo workspace layout. Install `software-architecture` and use
`architecture-pattern-application` with APM or
`software-architecture:architecture-pattern-application` with a native Plugin.

## Maintaining the marketplace

Edit the inputs for your change:

- Root `apm.yml` lists Plugins in display order and defines marketplace metadata.
- `plugins/<plugin>/apm.yml` defines the Plugin version and shared metadata. Edit its
  `x-agent-marketplace-native-interface` block to change the display name, descriptions, or
  suggested prompts for native Plugins.
- `plugins/<plugin>/.apm/skills/<skill>/` contains the Skill and all its resources.

Regenerate both products' Plugin manifests and catalogs, then check the result:

```bash
mise run marketplace-build
mise run format
mise run check
```

Commit the generated JSON files with the inputs. `marketplace-check` detects drift without writing
files. `apm-test` checks local installation and frozen replay in an isolated consumer. See
[APM distribution](ARCHITECTURE.md#apm-distribution) for details.
