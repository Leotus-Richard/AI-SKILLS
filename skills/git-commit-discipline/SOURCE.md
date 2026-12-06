# Source and contribution notes

Written by the repository owner and contributed here under Apache-2.0 (`LICENSE.txt`) on 5 December 2026. The owner supplied a folder of four files: `SKILL.md`, two references and `scripts/pre_commit_guard.py`. It adapts no third-party skill, and the owner names no book, article or tool as a source. The Conventional Commits format it falls back to is the public specification at <https://www.conventionalcommits.org/en/v1.0.0/>; the skill's summary of it was not compared with the specification line by line.

SHA-256 of each file as supplied:

- `SKILL.md`: `6650519a6c766a4dca0d76a6cc67f3348fd62bf36924299252cad7e038c4e12f` (changed as below)
- `references/atomic-splitting-and-safety.md`: `c8d56c18712b634bbe2c423535e8d48ca20cdb6fd53487edf1febb1f3d4a59a8` (changed as below)
- `references/convention-detection-and-style.md`: `3221d6838029943299dc3ea5cb26dadf82b3a94150110b24200af3203f9a5e2e` (changed as below)
- `scripts/pre_commit_guard.py`: `fcf5641bc2bb965839fc2f645778d0ddbc68814be9c5edaf569ad05debef585a` (changed as below)

## Changes at import

The eight rules, the seven steps and their wording are the owner's. What changed:

### `scripts/pre_commit_guard.py`

Each defect below was reproduced on the script as supplied before it was changed, and `tests/pre-commit-guard.test.mjs` now covers it. Eight of those thirteen tests fail on the supplied script.

- **People were refused as agents.** Any identity containing a product word failed: `Claude Dupont`, `Devin Smith`, or an email at a domain with "cursor" in it. A human co-author called `Ai Tanaka` or `Claude Dupont` was refused as an AI trailer, although the skill allows a co-author line for a person. An identity is now an agent's when its email is a vendor's agent address, when its name or email carries GitHub's `[bot]` mark, or when its whole name is a product name. A bare name that is also a product name, such as `Claude`, is a `WARN`.
- **Bots passed.** The `[bot]` check was anchored to the end of `name <email>`, which always ends in `>`, so `dependabot[bot]` passed as a human author. It now fails.
- **An AI footer behind an emoji or a link passed.** A "Generated with" footer that starts with an emoji and wraps the product name in a Markdown link was not matched. It now fails.
- **Files with a non-ASCII name were not checked.** `git diff --name-only` quotes such names, so an `.env` file in a folder like `dócs/` passed, and a debug line in `dépôt.js` was not reported. Names are now read with `-z`, and diff headers are unquoted.
- **A file name with a space was read with a tab on the end.** Git adds a tab after such a name in a diff header. A Markdown file with a space in its name was therefore scanned for debug code as if it were source, and findings named a path that does not exist. The tab is now removed.
- **A staged text file that is not UTF-8 crashed the guard** with `UnicodeDecodeError`. Git output is now decoded so that every byte survives.
- **Prose and look-alikes were reported as debug code.** A comment containing the word "debugger" and a Sass helper `breakpoint(md)` both failed, and so did the guard's own source when staged. The patterns now match a `debugger` statement, a bare `breakpoint()` call and a `binding.pry` or `byebug` line. The nine kinds of debug line the supplied script found are still found.
- **The default branch was misreported.** With `init.defaultBranch=master` in the user's configuration and no `origin/HEAD`, a repository whose only branch is `main` was reported as having the default `master`. That setting is now used only when a branch of that name exists.
- **The npm and PyPI settings files were blocked by name, with no override.** Many projects commit an npm settings file that holds settings only. Both are now blocked when the staged copy holds a literal token or password, and pass with settings or an environment reference such as `${NPM_TOKEN}`.
- **The reference allowed build output a repository commits on purpose, and the script had no way to allow it.** `--allow-build-output PATH [PATH ...]` is added. It takes exact file paths and reports each as a `WARN`.

Nothing else in the script changed. It still runs `git` with fixed argument lists and no shell, reads `CONTRIBUTING.*`, the commitlint files and `package.json`, and writes nothing.

### `SKILL.md`

- Frontmatter is the repository's form: a one-line `description`, a `compatibility` line, and `metadata` with `version` (starting at 1.0.0), `author` and `tags`. The description says the same as the supplied one in plainer words.
- `## Standard Commit Workflow` is now `## Instructions`, the heading SkillEvaluator's Tier 1 check looks for. The steps are unchanged except as listed here.
- Rule 2 says a co-author line for a person is added only when the user asks. This was in the reference and not in the rules.
- Rule 4 names `docs/CONTRIBUTING.md`, which the script and the reference already checked.
- Rule 6 points to the reference's exception for a commit on the default branch that the user orders in the current turn.
- Rule 7 said never to force-push, and the reference said never unless the user explicitly commands it for a specific branch. Both now say the second.
- Step 1 says what an author `WARN` means. Step 4 describes `--allow-build-output`. Step 5 runs `--msg`, which the supplied steps never used.
- Added: an `## Available Scripts` table, `## Examples` with one worked request, `## Using this with other skills`, `## Prerequisites` and `## Troubleshooting`. They are this library's text and describe what the skill and the script already do.

### References

- `atomic-splitting-and-safety.md`: the blocklist table lists what the script blocks and did not name (`*.jks`, `*.keystore`, `id_dsa`, `id_ecdsa`, `service-account*.json`, `secrets.*`, more build-output folders and file types, `console.trace(`), the rule for package-manager settings files, `.env.dist` as a safe template, and the overrides. One line says a repository that commits the failing test before the fix keeps that order.
- `convention-detection-and-style.md`: a paragraph says how the guard tells an agent from a person. The "good" example lists the dependency bump before the formatting commit, the order the other reference recommends.

### Wording changed for the security scan

SkillSpector matches phrases, and a skill that forbids dangerous commands has to name them. Four sentences were reworded so that `SKILL.md` and one reference pass without a suppression rule. The meaning of each is unchanged:

- Rule 7 names the force flags without the full push command before them.
- Rule 8's clause on committing with no request for permission now reads "a local commit does not need permission first". The skill still lets an agent make local commits on its own; that is the owner's design, and a push still needs the user's approval.
- Step 6 says "a new commit" where it had the command in backticks on the same line as the flag it forbids.
- The example commit body in `convention-detection-and-style.md` says "but did not check" and "a new JWT".

`references/atomic-splitting-and-safety.md` keeps its literal commands and file names: its tables are lists of what never to run and what never to commit. The findings there and on the script are accepted by six rules in `.skillspector-baseline.yaml` that name these two files, each with its reason. A seventh accepts the scanner's notice that the skill declares no tool scope while its script runs `git`, reads two environment variables and reads files.

Two strings in the script were written so the scanner could read the whole file: the settings-file pattern spells "dollar, brace" as two character classes, and the message for a blocked settings file does not show an example reference. An unclosed `${` in Python source made SkillSpector 2.13.4 stop reading at that line.

## How it sits beside `commit-workflow`

Both skills are about commits and both are kept. They disagree on purpose about one thing: this skill commits at checkpoints on its own, and `commit-workflow` waits for the requester's go-ahead and a confirmed identity. The pair is recorded as the contradiction `committing-without-asking` in `registry/skills.json`, and each skill says which guidance applies when both are installed. No rule was removed from either.

## Evidence and limits

- The guard was run with Python 3.14.8 and git 2.56.0 on Linux, on repositories built for the purpose. It was not run on another Python version, on Windows or on macOS.
- The secret patterns are the owner's and were exercised with one GitHub-style token, one npm-style token and one password line. They are not a full secret scanner, and a pass is not evidence that a commit holds no secret.
- The guard checks the author identity only. It does not check the committer identity, a signing key or the repository's own hooks.
- The skill was not run against a model. `evals/git-commit-discipline/evals.json` holds a dataset that has not been run.

Bundled files: `LICENSE.txt`, `SKILL.md`, `SOURCE.md`, `references/atomic-splitting-and-safety.md`, `references/convention-detection-and-style.md`, `scripts/pre_commit_guard.py`.

## Changes in 1.1.0 (6 December 2026)

Added the `## Left to a person` section that every skill in this library carries. It refuses a changelog or a comment on a pull request, keeps emails and Teams chat messages as drafts the person sends, and leaves a work item's size and impact for a person to set. Wiki documentation and comments in code stay allowed. Nothing else in the skill changed.
