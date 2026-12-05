# Atomic Splitting, Branch Safety & Hook Recovery Playbook

Use this playbook whenever a working tree contains mixed changes, untracked files, default-branch edits, or pre-commit hook failures.

---

## 1. Splitting Mixed Changes Into Atomic Commits

To keep `git bisect` and `git revert` surgically clean, commit categories in this recommended order (foundational/mechanical changes first, behavior changes last):

1. **Dependency bumps (`chore(deps)` / `build(deps)`)**
   - Stage only `package.json` + lockfile (`package-lock.json`, `pnpm-lock.yaml`, `uv.lock`, `Cargo.lock`, `go.mod`/`go.sum`).
   - Never mix a library upgrade with feature code that uses it; if a revert is needed later, you can revert the feature without rolling back security patches.
2. **Formatting / lint-only sweeps (`style`)**
   - Stage pure whitespace, import-sort, or formatter diffs separately so reviewers (and `git blame`) aren't drowned in noise during logic review.
3. **Behavioral-preserving refactors (`refactor`)**
   - Extract helpers, rename symbols, move modules, or reorganize types in their own commit. Tests should pass identically before and after.
4. **Feature additions or bug fixes (`feat` / `fix`)**
   - Stage the minimal behavior change together with the unit/integration tests that prove it works.
   - A repository whose convention is the failing test as its own commit, then the fix on top, keeps that order.
5. **Documentation (`docs`)**
   - Commit standalone README/ADR/guide updates separately unless a doc update is strictly coupled to a feature flag or CLI change.

### When a Single File Contains Two Concerns
Use patch/hunk staging—never dump both concerns into one commit:
- Interactive hunk staging (when interactive terminal is available): `git add -p path/to/file`
- Non-interactive agent workflow: stage the exact clean hunks by applying a targeted edit or patch (`git apply --cached`), verify with `git diff --cached path/to/file`, commit the first logical unit, then stage the remaining hunks for the second commit.

### Handling Untracked Files
- Inspect every untracked file listed by `git status --short` (`??`).
- Stage newly created source/test/doc files **explicitly by path**.
- Leave unrelated scratch files, local notes, editor backups, or generated artifacts unstaged (or suggest adding recurring artifact patterns to `.gitignore` in a dedicated `chore: ignore ...` commit).

---

## 2. Default Branch Protection Workflow

Never commit directly to `main`, `master`, or the repository's configured default branch (`origin/HEAD`).

If you discover edits while sitting on the default branch:
1. **Do not commit yet.** Your uncommitted changes safely move with you when creating a new branch from the current `HEAD`.
2. Create and switch to a clear branch immediately:
   ```bash
   git switch -c feat/<short-topic>
   # or fix/<short-topic>, refactor/<short-topic>, chore/<short-topic>
   ```
3. Verify you are off the default branch:
   ```bash
   git branch --show-current
   ```
4. Proceed with explicit staging, `pre_commit_guard.py --check-staged`, and committing.

*(Exception: Only commit on the default branch if the human user explicitly overrides this rule in the current turn, e.g., for an initial single-commit bootstrap of a brand-new empty repo where no branch exists yet—and even then, prefer creating a branch or confirming first.)*

---

## 3. Default Hygiene Blocklist Reference

When a repo does not define stricter custom tooling, block staging/committing any of the following (enforced automatically by `scripts/pre_commit_guard.py --check-staged`):

| Category | Blocked Patterns | Allowed Exceptions |
|---|---|---|
| **Environment / Secrets files** | `.env`, `.env.local`, `.env.production`, `.env.*`, `*.pem`, `*.key`, `*.p12`, `*.pfx`, `*.jks`, `*.keystore`, `id_rsa`, `id_dsa`, `id_ecdsa`, `id_ed25519`, `credentials.json`, `service-account*.json`, `secrets.yaml` / `secret.json` / `secrets.toml`, `.netrc`, and an `.npmrc` or `.pypirc` that holds a literal token or password | `.env.example`, `.env.sample`, `.env.template`, `.env.schema`, `.env.dist` (with dummy placeholder values only); an `.npmrc` or `.pypirc` with settings only, or with an environment reference such as `${NPM_TOKEN}` |
| **Inline Credentials / Tokens** | Private key headers (`-----BEGIN ... PRIVATE KEY-----`), AWS keys (`AKIA...`), GitHub tokens (`ghp_`, `gho_`, `github_pat_`), OpenAI/Anthropic keys (`sk-...`, `sk-ant-...`), Slack tokens (`xoxb-...`), Stripe live keys (`sk_live_...`), hardcoded `password`/`api_key`/`secret` assignments with non-placeholder literals | Explicit mock strings clearly labeled `EXAMPLE`, `DUMMY`, `REDACTED`, or env lookups (`process.env.X`, `os.environ["X"]`) |
| **Large Binaries** | Non-text/binary files > 1 MB (`*.zip`, `*.tar.gz`, `*.exe`, `*.dll`, `*.so`, `*.dylib`, `*.pdf`, `*.mp4`, `*.sqlite`, `*.db`, large images). The guard goes by content, not by extension: a staged file over the limit with a NUL byte in its first 8 KB | Git LFS pointers (`version https://git-lfs.github.com/spec/v1`); `--allow-large` with the reason in the commit body |
| **Build Outputs & Caches** | `node_modules/`, `dist/`, `build/`, `out/`, `.next/`, `.nuxt/`, `.astro/`, `target/`, `coverage/`, `__pycache__/`, `.pytest_cache/`, `.mypy_cache/`, `.venv/`, `venv/`, `*.pyc`, `*.pyo`, `*.class`, `*.o`, `*.obj`, `*.exe`, `*.dll` | Repo explicitly tracks a committed distribution artifact (e.g., GitHub Action `dist/index.js` documented in `CONTRIBUTING.md`): name each such file with `--allow-build-output <path>` |
| **Stray Debug Code (Added Lines Only)** | `console.log(`, `console.debug(`, `console.trace(`, `debugger;`, `pdb.set_trace()`, `breakpoint()`, `binding.pry`, `byebug`, `fmt.Println("DEBUG`, `print("DEBUG`, `TODO(remove)` / `FIXME(temp)` | Intentional CLI/logging modules when explicitly verified (use `--allow-debug` with justification). Markdown files are not scanned for debug code, and the word "debugger" in a sentence or a helper called `breakpoint(md)` is not a match |

---

## 4. Forbidden Operations & Safe Recovery

| Never Do This | Why It Is Dangerous | Do This Instead |
|---|---|---|
| `git add -A` / `git add .` / `git commit -a` | Silently sweeps in `.env`, WIP edits, untracked scratch files, and mixed concerns | `git add file1 file2` after checking `git status --short` |
| `git commit --amend` after a failed hook | The failed commit never happened—`--amend` rewrites and corrupts the *previous* commit | Fix the hook error, re-stage explicitly, run a fresh `git commit` |
| `git commit --amend` on a pushed commit | Rewrites shared history and forces teammates into broken rebases | Create a follow-up `fix:` commit |
| `git commit --no-verify` / `-n` | Bypasses repo lint, secret, and test gates silently | Fix the underlying hook failure; report to the user if a hook is broken |
| `git push` without approval | Publishes unreviewed commits or triggers CI/deploys prematurely | Commit locally, summarize commits, and wait for explicit user approval to push |
| `git push --force` / `-f` | Destroys remote commit history | Never force-push unless the user explicitly commands it for a specific private branch |
