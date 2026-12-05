# Contributing

Thank you for wanting to contribute. This repository holds reusable
skills in the Agent Skills format: each skill is a folder with a
`SKILL.md` and a YAML frontmatter. The rules below follow standard
market practice: fork and pull request, templated issues, Conventional
Commits, and Semantic Versioning.

## Code of conduct

Treat everyone with respect. Harassment, discrimination, insults, or
offensive content in issues, pull requests, commits, or reviews are
not accepted. Anyone who violates this rule may have their
contribution refused and their access blocked. The project is
distributed under the MIT license, see `LICENSE`.

## How to contribute

1. Fork the repository and clone your fork.
2. Create a branch from `main`, named after the subject:
   `feat/<subject>` for a new feature or `fix/<subject>` for a fix.
   Example: `feat/seo-weekly-report`.
3. Make the changes, run the tests, and open a pull request against
   the `main` branch of the original repository.
4. One subject per pull request, and keep pull requests small and
   focused. A large change should be discussed first in an issue, so
   no work is wasted on a path that will not be accepted.

Never commit directly to `main`. Everything goes in through a pull
request. The only exception is the repository's initial commit, which
already exists.

## Issues

Before opening an issue, search the open and closed issues to see
whether the subject already exists. If it does, comment on it instead
of opening another one.

Use the templates:

- **Bug report**: describe the problem, the steps to reproduce, the
  expected behavior, the actual behavior, and the version of the
  plugin or skill where the problem appears.
- **Feature request**: describe the problem, the proposal, the
  expected acceptance, and the alternatives you considered.
- **New skill proposal**: describe the problem the skill solves, what
  it does, when it fires and when it does not fire, an example of
  use, and the expected acceptance.

A well-written issue has a clear problem and an acceptance that can
be verified. "Improve the skill" is not acceptance; "the weekly
report shows organic sessions per landing page" is.

## Commits

Commits follow [Conventional Commits 1.0.0](https://www.conventionalcommits.org/en/v1.0.0/).

### Format

```text
<type>[optional scope]: <description>

[optional body]

[optional footer(s)]
```

- The **type** is a noun, followed by a colon and a space. It is
  required.
- The **scope** is a noun in parentheses, right after the type. Here
  the scope is the skill name or the area affected, for example
  `seo-organic-funnel`, `ci`, or `docs`.
- The **description** is short, in the imperative and in the present
  tense, with at most 72 characters. It says what the commit does,
  not what was done.
- The **body** explains why the change was made when that is not
  obvious from the title. Use it for context, not to repeat the
  description.
- The **footer** follows the git trailer format (`token: value`),
  with the token in uppercase when it marks a break. Use `Refs: #N`
  to link the commit to an issue.

### Types

| Type | Use | Effect on versioning |
| --- | --- | --- |
| `feat` | A new feature or a new skill | MINOR |
| `fix` | A bug fix | PATCH |
| `docs` | Documentation only | None |
| `style` | Formatting, no change in meaning | None |
| `refactor` | Restructuring without changing behavior | None |
| `perf` | A performance improvement | PATCH |
| `test` | Tests, no behavior change | None |
| `build` | Build, dependencies, packaging | None |
| `ci` | Workflows and automation | None |
| `chore` | Maintenance that fits none of the above | None |
| `revert` | Reverting a previous commit | Follows the reverted commit |

### Breaking changes

A breaking change (MAJOR) is marked in one of two ways:

- A `!` right after the type or the scope:
  `feat(seo-organic-funnel)!: ...`
- A `BREAKING CHANGE: <what broke and how to migrate>` footer.
  `BREAKING-CHANGE:` is an accepted synonym.

Every breaking change must say in the body or the footer what
changes for skill users and how to migrate.

### Examples

Correct:

```text
feat(seo-organic-funnel): add the weekly report template
fix: correct the version check in the release workflow
docs: explain how the AI traffic channel group works
feat(seo-organic-funnel)!: rename the funnel stages
```

Incorrect:

```text
added stuff
Fix bug
feat: Added The Weekly Report Template.
wip
```

### Squash

Casual contributors do not need to worry about keeping history
clean: the maintainer may clean up the commit message on merge
(squash) without burdening the contributor. The pull request title
becomes the squash message, so write the pull request title as a
valid conventional commit.

## Versioning and releases

Versioning follows [Semantic Versioning](https://semver.org/):
`fix` produces PATCH, `feat` produces MINOR, and a breaking change
produces MAJOR.

When changing a skill's behavior:

1. Bump the `version` in **both** `plugin.json` files
   (`.claude-plugin/plugin.json` and `.codex-plugin/plugin.json`) and
   in the changed skill's `metadata.version`, always to the same
   value. Also update the skill's `metadata.updated`.
2. Run the tests locally: `python3 -m unittest discover tests -v`.
   The CI workflow blocks pull requests where the versions diverge.
3. Open the pull request. After the merge, create the tag and push it:

   ```bash
   git tag v<version> && git push origin v<version>
   ```

4. The release workflow publishes the GitHub Release with the
   changelog generated from `git log <previous tag>..HEAD`, grouped
   by commit type, in English, with links to the commits.

Changes that do not alter behavior (docs, CI, or tests only) do not
need a version bump. The release **does not** create the tag: the tag
is always created by a human.

## Pull requests

1. Fill in the template: what changes, why, how to test, and the
   related issues (use `Closes #N` when the pull request closes an
   issue).
2. Run the tests locally before opening:
   `python3 -m unittest discover tests -v`. Do not open a pull
   request with a failing test.
3. Keep the pull request up to date with `main` and answer the review
   comments. Review requires one approver.
4. Merging is done with squash, and the squash message follows
   Conventional Commits — the pull request title becomes that
   message, so it must be a valid conventional commit.

## Skill standards

- The name starts with the domain prefix (`seo-`, for example) and
  the skill lives in `skills/<domain>/<name>/`.
- The `SKILL.md` has frontmatter with `name`, `description`,
  `license`, and `metadata` (version, author, category, update date).
- The skill body is in English; the output for the human is in
  Brazilian Portuguese.
- The skill does not name any harness tool, command, binary, or path.
  Access to an external service is described generically: an account
  with access and the routes the service offers.
- Long checklists, tables, and examples go in `references/`.
- When adding or renaming a skill, update the `README.md` table, the
  guide in `docs/` when there is one, and the structure in
  `docs/manutencao.md`.
- Never write secrets, keys, tokens, passwords, or card numbers into
  a skill or a commit.

## License

By contributing, you agree that your contribution will be
distributed under the MIT license of this repository.
