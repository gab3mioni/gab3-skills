# gab3-skills

Plugin `gab3-toolkit`, distributed to Claude Code (`.claude-plugin/`) and
Codex (`.codex-plugin/`, `.agents/plugins/`). Skills in `skills/<domain>/`
ship to both.

## Releasing a change

1. Bump `version` in **both** `.claude-plugin/plugin.json` and
   `.codex-plugin/plugin.json`, same value. The marketplace cache is keyed
   by version: a push without a bump never reaches an installed copy. Bump
   the skill's own `metadata.version` and `updated` too. The CI workflow
   (`.github/workflows/ci.yml`) runs `tests/test_release.py` on every pull
   request and fails when the versions diverge.
2. Run `python3 -m unittest discover tests -v`. Commit and push to `main`
   through a pull request; never commit directly to `main`.
3. Tag the release: `git tag v<version> && git push origin v<version>`.
   Pushing the tag triggers `.github/workflows/release.yml`, which checks
   that the tag matches the manifests and the skills, runs the tests,
   builds the changelog from `git log <previous tag>..HEAD` grouped by
   commit type, and publishes the GitHub Release. The release never
   creates the tag; a human always creates it. The changelog is in
   English and says what changed in behavior, not which files moved.
4. Refresh both hosts: `claude plugin marketplace update gab3-skills` then
   `claude plugin update gab3-toolkit@gab3-skills`; `codex plugin
   marketplace upgrade` (Codex has no `plugin update`). The change loads in
   a new session.
5. A skill that still behaves old after that is usually a local copy in
   `~/.agents/skills` or `~/.claude/skills`, which wins over the plugin.
   Remove it with `skills remove <name>`.

## Writing skills

- The `description` decides when a skill fires. Say what it does and the
  concrete phrases that trigger it; avoid "ANY", "always", "if unsure" —
  they make it fire on work it does not fit.
- Keep `SKILL.md` to the loop and its guardrails. Long checklists, examples
  and catalogues go in `references/` and are loaded when the step needs
  them.
- Every skill name starts with its domain: `seo-` lives in `skills/seo/`.
  A new domain is a new prefix in `tests/test_structure.py`, a folder
  listed under `skills` in `.claude-plugin/plugin.json` (Claude Code does
  not look below `skills/<name>/`), and a row in the README.
- Name the specific behaviors you want or want avoided. Emphasis (caps,
  MUST, CRITICAL) adds over-triggering, not compliance.
- No "double-check" or "verify again" instructions: the model already
  verifies its own work. A separate reviewer on another agent's diff is
  fine.
- Documentation (README, CONTRIBUTING, docs) is English. Skill bodies
  are English; a skill's output meant for the human is Brazilian
  Portuguese.
- When a skill is added or renamed, update the README table, its guide in
  `docs/`, and the structure in `docs/manutencao.md`. The README stays an
  index: what exists, how to install, links. Usage detail goes in `docs/`.
- Commits follow Conventional Commits; contributions follow
  `CONTRIBUTING.md`.
- A skill must not name a harness tool, command, binary or path. Access to
  an external service is described generically: an account with access, and
  the routes that service offers. The agent uses the route that is available
  in its session.
- Never write secrets, keys, tokens, passwords or card numbers into a
  skill.
