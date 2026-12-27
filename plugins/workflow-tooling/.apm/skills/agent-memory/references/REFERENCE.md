# Sources for Agent Memory

- [Andrej Karpathy, LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)
  describes keeping source material intact, integrating findings into linked pages, answering
  questions with evidence, and checking for stale claims. The original includes personal goals as a
  use case. This Skill defines its own [knowledge schema](knowledge-schema.md), reconciliation
  rules, and handling of personal information.
- [Obsidian tags](https://obsidian.md/help/tags) and
  [properties](https://obsidian.md/help/properties) describe YAML lists, valid tag characters,
  case-insensitive matching, and nested tags. Frontmatter-only tags and lowercase kebab-case for
  English terms are conventions of this Skill.
- [Internal links](https://obsidian.md/help/links) and [aliases](https://obsidian.md/help/aliases)
  cover links to notes and headings and alternative names for a note.
- [Graph view](https://obsidian.md/help/plugins/graph) describes tag visibility and filtering.
  [Search](https://obsidian.md/help/plugins/search) covers finding notes by tag, path, and content.
  The caller supplies the namespace independently of these features.
