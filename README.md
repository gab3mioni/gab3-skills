# gab3-skills

Plugin with reusable skills. It runs in the harnesses that read the
Agent Skills format: a skill is a folder with a `SKILL.md` and a YAML
frontmatter. The skill body uses no harness-specific tool, command or path,
so the same skill loads wherever the format is supported.

## What exists

| Domain | Prefix | Skills | Guide |
| --- | --- | --- | --- |
| SEO | `seo-` | `seo-organic-funnel` | [docs/manutencao.md](docs/manutencao.md) |

`seo-organic-funnel` runs a complete organic-traffic funnel analysis from
GA4 and Search Console: discovery, click, arrival, engagement, conversion,
the off-site second step, and AI-referred traffic. It diagnoses the stage
that drops and reports SEO, AEO and GEO fixes with measurable acceptance.

How the repository is structured and how to publish a version:
[docs/manutencao.md](docs/manutencao.md).

## Install

Claude Code:

```text
/plugin marketplace add gab3mioni/gab3-skills
/plugin install gab3-toolkit@gab3-skills
```

Codex:

```bash
codex plugin marketplace add gab3mioni/gab3-skills
codex plugin add gab3-toolkit@gab3-skills
```

Open a new session after installing or updating.

A local copy with the same name in `~/.claude/skills` or `~/.agents/skills`
wins over the plugin: remove it with `skills remove <name>`.

## Contributing

Contributions are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md):
fork the repository, open a pull request from a `feat/` or `fix/`
branch, write Conventional Commits, and keep the versions in the two
`plugin.json` files and in each changed skill's `metadata.version`
equal — CI blocks pull requests where they diverge.

## License

MIT, see `LICENSE`.
