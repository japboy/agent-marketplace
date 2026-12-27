# Sources for skill authors

Use the specification for format questions, the authoring guides for recommendations and client
documentation or source code for deployment behavior. Check version-sensitive details against the
target installation.

## Standard Agent Skills Sources

These are the baseline references for any portable skill:

- [Agent Skills Specification](https://agentskills.io/specification) - authoritative shared format
  and validation rules
- [Agent Skills overview](https://agentskills.io/home) - concept overview
- [How to add skills support to your agent](https://agentskills.io/client-implementation/adding-skills-support) -
  client-side integration guidance
- [skills-ref Library](https://github.com/agentskills/agentskills/tree/83021e2be457a9b6679148719c1f6074f0ad975e/skills-ref) -
  reference validator and prompt-generation tooling
- [Agent Skills spec source](https://github.com/agentskills/agentskills/blob/main/docs/specification.mdx) -
  canonical source text for the public spec

### Authoring guidance

- [Quickstart](https://agentskills.io/skill-creation/quickstart) - creating a first skill
- [Best practices for skill creators](https://agentskills.io/skill-creation/best-practices) -
  sourcing skill content from real expertise, spending context wisely, calibrating control, and
  reusable instruction patterns
- [Optimizing skill descriptions](https://agentskills.io/skill-creation/optimizing-descriptions) -
  trigger evaluation, train/validation splits, and description revision
- [Using scripts](https://agentskills.io/skill-creation/using-scripts) - bundling and running
  executable scripts
- [Evaluating skill output quality](https://agentskills.io/skill-creation/evaluating-skills) -
  eval-driven iteration, assertions, grading, and cost/benefit benchmarks

### Progressive Disclosure

The Agent Skills spec describes progressive disclosure in three layers.

1. discovery metadata including `name` and `description` (actual initial listings vary by client)
2. `SKILL.md` instructions loaded when the skill is activated
3. bundled resources loaded only when required

Spec recommendations include keeping `SKILL.md` instructions under 5,000 tokens and the main
`SKILL.md` under 500 lines, moving detail into supporting files, and using relative paths from the
skill root.

## `skills-ref` Installation and Execution

Use the
[official checkout](https://github.com/agentskills/agentskills/blob/83021e2be457a9b6679148719c1f6074f0ad975e/skills-ref/pyproject.toml)
with Python 3.11 or later. The
[project contributor confirmed](https://github.com/agentskills/agentskills/issues/355#issuecomment-4491558545)
that a third party published the package of the same name on PyPI.

For standalone validation, run the pinned source directly.

```bash
uvx --from 'git+https://github.com/agentskills/agentskills.git@83021e2be457a9b6679148719c1f6074f0ad975e#subdirectory=skills-ref' skills-ref validate ./skill-name
```

In a project that locks this Git revision, use its lockfile.

```bash
uv run --locked skills-ref validate ./skill-name
```

Record the source revision with the result. The
[validator](https://github.com/agentskills/agentskills/blob/83021e2be457a9b6679148719c1f6074f0ad975e/skills-ref/src/skills_ref/validator.py)
checks the field allowlist, NFKC-normalized name and directory match, nonblank description and
length limits. It accepts Unicode alphanumeric characters. The
[parser](https://github.com/agentskills/agentskills/blob/83021e2be457a9b6679148719c1f6074f0ad975e/skills-ref/src/skills_ref/parser.py)
also accepts lowercase `skill.md` and converts metadata map entries to strings. Check the exact
`SKILL.md` filename, nonempty `compatibility` when present, original `metadata` string map and
`allowed-tools` syntax separately. Validate the portable directory separately from client variants.
Test resource access, selection and output quality in the target client.

## Optional Client Guidance

Default to a portable skill that follows the Agent Skills specification. A named client or
deployment target guides compatibility checks only. Add client-specific fields, files, syntax or
behavior only when the user explicitly requests them. If they request both variants, keep extensions
in the client variant and test each separately.

Consult only the sections relevant to the requested deployment. These examples cover
[ChatGPT and Codex](#chatgpt-and-codex), [Claude Code](#claude-code) and
[Gemini Apps and Google Antigravity](#gemini-apps-and-google-antigravity). For any other client,
check its current documentation and implementation for discovery, invocation, permissions, resources
and packaging. Test the delivered skill in the intended environment and record any behavior you
could not verify.

### Client Validation Helpers

The
[OpenAI helper](https://github.com/openai/codex/blob/main/codex-rs/skills/src/assets/samples/skill-creator/scripts/quick_validate.py)
and
[Anthropic helper](https://github.com/anthropics/skills/blob/main/skills/skill-creator/scripts/quick_validate.py)
use ASCII name patterns. The OpenAI helper's allowlist also omits `compatibility`. Check the
installed helper before attributing a rejection to the standard. Lowercase ASCII letters, digits and
hyphens are a conservative choice across these helpers.

### ChatGPT and Codex

[Build skills](https://learn.chatgpt.com/docs/build-skills) covers both ChatGPT and Codex. See
[OpenAI Plugins](https://github.com/openai/plugins) for distribution examples.

- In
  [Codex CLI 0.176.0 and later](https://learn.chatgpt.com/docs/build-skills#skill-descriptions-in-codex-cli),
  the model's initial list defaults to names and locations. The
  [feature default](https://github.com/openai/codex/blob/rust-v0.176.0/codex-rs/features/src/lib.rs#L2296-L2301)
  changes the
  [selection instructions](https://github.com/openai/codex/blob/rust-v0.176.0/codex-rs/ext/skills/src/catalog_prompt.rs#L78-L95)
  to use names. Test whether the name communicates the task alongside competing skills.
- CLI 0.175.0 included descriptions by default. To test that setting on 0.176.0, set
  `omit_skill_descriptions = false` under `[features]` and restart. Record the visible listing.
  [Some render modes](https://github.com/openai/codex/blob/rust-v0.176.0/codex-rs/ext/skills/src/render.rs#L77-L89)
  prefer a short description when descriptions are enabled.
- The
  [initial list budget](https://learn.chatgpt.com/docs/build-skills#context-budget-for-the-initial-skill-list)
  covers names, locations and any included descriptions. The default is 2% of the context window, or
  8,000 characters if unknown. `skills.max_context_tokens` allows up to 10,000 tokens. Overflow
  shortens included descriptions first and can omit entries. This budget ends at selection.
- Use `$` in Codex CLI or the IDE extension and `@` in ChatGPT for explicit selection. Distinguish
  local Codex discovery under `.agents/skills` from plugin distribution and
  [ChatGPT workspace installation, upload scans and admin controls](https://help.openai.com/en/articles/20001066-skills-in-chatgpt).
  Test the installed plugin if users receive one. Check availability before scoring a missed
  selection.
- For [local discovery](https://learn.chatgpt.com/docs/build-skills#where-to-save-skills), Codex
  checks `.agents/skills` from the working directory up to the repository root,
  `$HOME/.agents/skills`, `/etc/codex/skills` and bundled skills. Check symlink targets, disabled
  entries in `[[skills.config]]` and the active listing before changing wording.

#### OpenAI Metadata

[OpenAI metadata](https://learn.chatgpt.com/docs/build-skills#optional-metadata) in
`agents/openai.yaml` is optional. It describes ChatGPT desktop UI fields, Codex invocation policy
and tool dependencies.

The file is an optional OpenAI extension. In Codex, `allow_implicit_invocation` defaults to `true`.
Setting it to `false` blocks implicit matching while preserving explicit `$skill` invocation.

Generate this file only for explicitly requested OpenAI features. Keep `default_prompt` short and
aligned with the intended invocation. Edit existing files directly to preserve unrelated interface
values, invocation policy and tool dependencies. The bundled
[generator writes the whole file](https://github.com/openai/codex/blob/rust-v0.169.1/codex-rs/skills/src/assets/samples/skill-creator/scripts/generate_openai_yaml.py#L169-L191).

### Claude Code

Check where the skill comes from and how the user invokes it.

- [Local and plugin skills](https://code.claude.com/docs/en/skills#where-skills-live) support Claude
  Code extensions. Check reserved names, collisions and plugin namespaces. For
  [direct invocation](https://code.claude.com/docs/en/skills#where-you-write-the-skills-name), start
  with `/name`. After plain text, a standalone `/name` permits invocation for that message without
  forcing it.
  [Invocation controls](https://code.claude.com/docs/en/skills#control-who-invokes-a-skill)
  distinguish manual use (`disable-model-invocation: true`) from model-only use (`user-invocable:
  false`). Check effective settings and visibility as well.
- [Synced skills](https://code.claude.com/docs/en/skills#skills-synced-from-claudeai) download from
  claude.ai. Edit the account copy. Confirm sync in `/skills` before testing. Cowork and cloud
  sessions cannot read your machine's personal skill directory. Desktop Cowork replaces injected
  commands with placeholders. Terminal and cloud execution depends on permissions and settings.
- [MCP skills](https://code.claude.com/docs/en/skills#skills-from-mcp-servers) require the server to
  expose supporting files as MCP resources. Verify each resource can be read. Claude Code ignores
  tool permission fields, hooks, model and effort overrides, fork settings, shell injection and `@`
  file references there. Verify access through the server and session policies.
- Local Claude Code skills accept optional frontmatter and recommend `description`. Portable skills
  require both `name` and `description`.
- For personal and project skill directories, frontmatter `name` sets the command name when
  available, and the directory name still invokes the skill. For plugins, `name` sets the last
  segment within the plugin namespace. See
  [command naming by location](https://code.claude.com/docs/en/skills#how-a-skill-gets-its-command-name)
  for defaults and collision handling.
- Claude Code accepts its own frontmatter extensions. Uploads to claude.ai and the Skills API accept
  the standard fields. See
  [frontmatter compatibility](https://code.claude.com/docs/en/skills#using-skill-frontmatter-outside-claude-code).
- For workflows with side effects, check whether automatic invocation is appropriate. Under
  [Claude Code's permission rules](https://code.claude.com/docs/en/skills#pre-approve-tools-for-a-skill),
  `allowed-tools` pre-approves matching calls for the invoking turn. Other tools remain subject to
  policy. Check `disallowed-tools` separately. Use a space-separated string for the
  [standard format](https://agentskills.io/specification#allowed-tools-field).
- [Dynamic context injection](https://code.claude.com/docs/en/skills#inject-dynamic-context) runs
  `` !`command` `` and ` ```! ` fenced commands before Claude receives the skill. Keep commands
  deterministic, verify any `${CLAUDE_SKILL_DIR}` references and check whether the session permits
  shell execution.
- Check that a task using `context: fork` can run without the main conversation history. The
  subagent receives the skill as its prompt. It runs in the background by default. Use `background:
  false` when the result is needed in the same turn or the task requires a tool unavailable in the
  background. See the
  [fork documentation](https://code.claude.com/docs/en/skills#run-skills-in-a-subagent) for
  exceptions, including non-interactive runs.

### Gemini Apps and Google Antigravity

- [Gemini Apps import](https://support.google.com/gemini/answer/18977944?hl=en) takes one skill at a
  time. Upload `SKILL.md` alone or place it at the root of a folder or ZIP. Check supported file
  types, count and sizes in a separate upload copy. Python files are supported, but scripts
  requiring internet access or external API calls are blocked at runtime. Supply data as input or
  retrieve it in an authorized environment that supports the request. Report unmet dependencies.
- [Antigravity skills](https://antigravity.google/docs/skills/) use names and descriptions for
  discovery. The client accepts an omitted name and requires a description. Keep both for portable
  skills. `disable-slash-command: true` disables manual invocation while retaining automatic use.
  Check the workspace's `.agents/skills` and test automatic selection and slash invocation
  separately in the intended local or remote deployment. Test long skills against the client’s
  separate per-read, preloaded body and shared listing budgets.

## Model guidance

Use model guides when diagnosing behavior on a specific model. Check the actual model, tools and
effort settings. An instruction that one model can do without may still matter on another. When
changing both the model and the instructions, compare the two texts on each model before attributing
a difference to the edit.

- [OpenAI prompting and migration](https://developers.openai.com/api/docs/guides/latest-model#prompting-best-practices)
- [Claude prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [Gemini prompting strategies](https://ai.google.dev/gemini-api/docs/prompting-strategies) and
  [thinking settings](https://ai.google.dev/gemini-api/docs/thinking)
