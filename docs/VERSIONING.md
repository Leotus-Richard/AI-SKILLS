# Skill versioning

Each skill has its own [semantic version](https://semver.org/). Everything in `skills/<name>/` ships to users, so any change there needs a new version and a short description of the new expected behavior. CI enforces both.

## Where it lives

| What | Where |
| --- | --- |
| Current version | `metadata.version` in the skill's `SKILL.md` frontmatter, as a quoted `"MAJOR.MINOR.PATCH"` string. This is the field SkillEvaluator's semantic version check reads |
| Version history and expected behavior | `versions` in the skill's entry in `registry/skills.json`, oldest first |
| Models that tested a version | `evaluations` in the same registry entry, added by live evaluation runs |
| Other skills it needs | `requires` and `related` in the same registry entry; see [dependencies](#dependencies) |
| Skills it contradicts | `contradictions` at the top of `registry/skills.json`; see [contradictions](#contradictions) |

The [catalog](CATALOG.md) shows each skill's version, what each version is expected to do, and which models last tested it.

## Choosing the bump

A skill's public contract is what users and agents depend on: **when it triggers** (name and description), **what it does and refuses** (its workflow and authorization rules), **what it produces** (output formats, file names, plan schemas), and **what it needs** (prerequisites, bundled scripts and their arguments, exit codes and error codes).

### MAJOR: existing users must adapt

- The skill is renamed, or its description changes so that requests it used to handle no longer trigger it, or it now claims a different domain.
- A capability, mode, section the workflow depends on, reference, asset or script is removed or renamed.
- An output contract changes incompatibly: a plan or document format, required fields, a script's arguments, exit codes or error codes.
- A new required prerequisite, such as a tool, credential, account or another skill, or a higher minimum runtime version.
- Safety or authorization behavior changes in either direction, for example acting without asking where it used to ask, or the reverse.

### MINOR: new behavior, nothing existing breaks

- A new capability, mode, provider adapter, example, reference, section or script.
- A new optional input, script option, or output field that existing consumers can ignore.
- The description broadens to cover more requests while still matching the ones it handled before.
- Guidance that changes what the agent does in a case the skill previously left open.

### PATCH: same behavior, better wording

- Clarifications, typo and grammar fixes, fixed links, formatting.
- Metadata changes such as tags or author.
- `SOURCE.md` and license-notice updates.
- Script fixes that restore the documented behavior without changing its interface.

When unsure, choose the higher bump.

**No bump is needed** for changes outside `skills/<name>/`: eval datasets in `evals/`, registry evaluation records, CI, or docs. Re-testing an unchanged skill with another model is also not a version change. It adds an evaluation record instead.

Versions start at `1.0.0`. Never reuse or lower a version.

## Dependencies

A skill's registry entry may list `requires` (skills its workflow sends the agent to, installed with it) and `related` (skills its text names as optional). They describe what `SKILL.md` says, and `npm run validate` fails when the two disagree, so a dependency change always comes with a text change. The bump follows that change:

- A new `requires` entry is **major**: existing users must install another skill.
- Dropping a `requires` entry is **minor**, or major if a capability went with it.
- Adding or dropping a `related` entry is **minor**.

### Renaming a skill

A rename is **major** for the renamed skill. Do it in one change:

- Move `skills/<old>/` to `skills/<new>/` and `evals/<old>/` to `evals/<new>/`, and set `name` in the frontmatter.
- In the registry entry, set `name` and add the old name to `aliases`. The installer then accepts the old name and says what it installed, and `check-versions.mjs` compares the new folder with the old one, so a rename without a major bump fails.
- Replace the old name wherever a skill, doc, test or eval names the skill. A skill that only names the renamed one takes a **patch**: its link follows the new name and nothing else changes.
- Leave the old name where it is history or someone else's: earlier notes in `SOURCE.md`, earlier `versions` entries, and upstream names and URLs.
- For a skill adapted from another repository, cite the upstream folder and name the file apart, as in "`SKILL.md` in <.../skills/old-name>". SkillSpector reads a path that ends in another name and `SKILL.md` as a reference to another installed skill, and the upstream path has the old name.

A former name can never be given to another skill; `npm run validate` rejects it. The [catalog](CATALOG.md#former-names) lists every former name.

Do not copy a library skill into another skill to avoid a dependency. See [installation](INSTALLATION.md#skills-that-require-other-skills) for how required skills are installed.

## Contradictions

Two skills may give different guidance on the same point when each serves its own goal. Record the pair once under `contradictions` at the top of `registry/skills.json`:

```json
{
  "id": "stress-testing-a-design",
  "topic": "Stress-testing a design",
  "sides": [["adversarial-review"], ["grill-with-docs"]],
  "rule": "Use adversarial-review to review an existing design or diff without the user and return findings. Use grill-with-docs when the user wants to be questioned or the decisions are still theirs to make."
}
```

- `sides` holds two lists. Every skill in one list contradicts every skill in the other. Skills in the same list do not contradict each other.
- `rule` says which guidance applies when, in 20–500 characters. `topic` names the point of disagreement in at most 80.
- Each skill names the skills on the other side in its `SKILL.md` and says there what to do when both are installed. An agent reads the skill text, not the registry.
- A skill that names another only because the two contradict needs no `requires` or `related` entry for it.

Record a contradiction only when both behaviors are wanted. When two skills give opposite guidance for the same situation and no goal separates them, decide which one holds and change the other.

Joining or leaving a contradiction comes with a text change, so it is **minor**. It is **major** when the new text reverses what the skill does when it is installed alone.

The [catalog](CATALOG.md#contradictions) lists every contradiction, and the install command prints the rule when one selection holds both sides; see [installation](INSTALLATION.md#skills-that-contradict-each-other).

## The expected-behavior entry

Add an entry for the new version at the end of the skill's `versions` list in `registry/skills.json`:

```json
{
  "version": "1.1.0",
  "date": "2026-12-01",
  "bump": "minor",
  "expectedBehavior": "Also projects the hierarchy onto Asana. Existing Linear, GitHub, Azure DevOps and Jira behavior is unchanged."
}
```

- `bump` is `major`, `minor` or `patch`, and must match the version change; the first entry is `initial`.
- `expectedBehavior` is 20–600 characters, saying what the skill should now do, in terms someone could check. For a major bump, say what existing users must change. For a patch, say that behavior is unchanged.
- Write it before testing, so a Tier 3 run (`skill-eval.yml`) can be read against it.

## What CI checks

- `npm run validate`: every skill has a strict `metadata.version`; every registry `versions` list is ordered, its bump types match its versions, and its last entry is the current version with an expected-behavior description; evaluation records are well formed and don't claim a version newer than the current one; every contradiction names real skills on two sides, and each of those skills names the other side in its text.
- **Skill versions** in `validate.yml`, on pull requests: every skill whose files changed has a version greater than at the PR's base, with a matching registry entry. It prints each change and its expected behavior in the job summary. You can run it locally with `node scripts/check-versions.mjs --base origin/main`.

## Models used to test a version

Each run of `skill-eval.yml` writes one record per skill it evaluated: the version tested, provider, judge, agent and embedding models, tiers run and their results, tool versions, and the run link. For Tier 3 it also keeps the scores: the score with the skill, the score without it, the lift between them, how many cases each side scored, and how often the agent activated the skill. A `record` job adds them to `registry/skills.json`, regenerates the catalog on a branch, and opens a PR.

GitHub only lets Actions open that PR if **Settings → Actions → General → Allow GitHub Actions to create and approve pull requests** is enabled. If it's off, the job pushes the branch and prints a link to open the PR yourself.

Recording is informational. A version without a record shows as "not yet tested with a model". Scores from different models are not comparable, which is why the record names the models and the catalog lists every model that tested the current version, not only the latest.

A run that loses an attempt, for example to a timeout, reports no lift. The record keeps what was measured and leaves the lift empty, and the catalog says why. It never works out a lift the evaluator did not report.
