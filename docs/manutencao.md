# Maintenance

How this repository is structured and how to publish a version.

## Structure

```text
gab3-skills/
├── .agents/plugins/marketplace.json   # third distribution path
├── .claude-plugin/
│   ├── plugin.json                    # plugin manifest (Claude Code)
│   └── marketplace.json               # marketplace catalog
├── .codex-plugin/
│   └── plugin.json                    # plugin manifest (Codex)
├── .github/
│   ├── ISSUE_TEMPLATE/
│   │   ├── bug_report.md
│   │   ├── feature_request.md
│   │   └── skill_proposal.md
│   ├── pull_request_template.md
│   └── workflows/
│       ├── ci.yml                     # tests + version checks on PRs
│       └── release.yml                # publishes the release on tag push
├── CLAUDE.md                          # repo rules
├── CONTRIBUTING.md                    # how to contribute
├── LICENSE
├── README.md                          # index: what exists, how to install
├── docs/
│   └── manutencao.md                  # this file
├── scripts/
│   └── build_changelog.py             # changelog from conventional commits
├── skills/
│   └── seo/
│       └── seo-organic-funnel/
│           ├── SKILL.md
│           └── references/
│               ├── ai-traffic.md
│               ├── diagnosis.md
│               ├── funnel.md
│               └── report-template.md
└── tests/
    ├── test_structure.py              # structure checks
    └── test_release.py                # version, JSON, YAML, changelog checks
```

The three manifests carry the same plugin name (`gab3-toolkit`) and the
same version. Only `plugin.json` goes inside `.claude-plugin/`; every other
component sits at the plugin root.

## Publishing a version

1. Bump `version` in **both** `.claude-plugin/plugin.json` and
   `.codex-plugin/plugin.json`, same value. Bump the changed skill's
   `metadata.version` and `updated` in its `SKILL.md` frontmatter.
   The CI workflow (`.github/workflows/ci.yml`) runs on every pull
   request and on pushes to `main`: it runs the full test suite,
   including `tests/test_release.py`, which fails when the versions
   diverge, when a JSON file is invalid, or when a workflow file is
   not valid YAML.
2. Run `python3 -m unittest discover tests -v` from the repository root.
   Do not publish while a test fails.
3. Commit and push to `main` through a pull request; never commit
   directly to `main`. Commits follow Conventional Commits, see
   `CONTRIBUTING.md`.
4. Create the tag and push it:

   ```bash
   git tag v<version> && git push origin v<version>
   ```

   Pushing the tag triggers `.github/workflows/release.yml`. It checks
   that the tag version matches the two `plugin.json` files and every
   skill's `metadata.version` (and fails without creating a release
   when they diverge), runs the tests, builds the changelog with
   `scripts/build_changelog.py` from `git log <previous tag>..HEAD`,
   and publishes the GitHub Release with `softprops/action-gh-release`.
   The changelog is in English, grouped by commit type
   (Features, Fixes, Breaking Changes, Docs, Others), and says what
   changed in behavior, not which files moved.
   The release never creates the tag; a human always creates it.
5. Refresh both hosts: `claude plugin marketplace update gab3-skills` then
   `claude plugin update gab3-toolkit@gab3-skills`; `codex plugin
   marketplace upgrade`. The change loads in a new session.

The marketplace cache is keyed by version: a push without a bump never
reaches an installed copy.

**v0.1.0 has no tag or release yet.** The first release is published
when the tag `v0.1.0` is created and pushed; the workflow does the
rest.

## Adding a skill

1. Create `skills/<domain>/<name>/SKILL.md` with the frontmatter (name,
   description, license, metadata version, author, category, updated) and
   put long checklists in `references/`.
2. Add the domain folder to the `skills` list in
   `.claude-plugin/plugin.json`.
3. Add a row to the README table and a guide in `docs/` when the skill
   needs one.
4. Add the domain prefix to `tests/test_structure.py`.
5. Follow the publishing steps above.
