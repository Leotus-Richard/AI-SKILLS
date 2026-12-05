// git-commit-discipline bundles a script that inspects a repository before a commit. These tests
// run it on small repositories built in a temporary folder and check what it reports.
// They run a bundled Python script against git, so they need python3 and git.
// They do not show that an agent follows the skill.
import test from 'node:test';
import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import { copyFileSync, mkdirSync, mkdtempSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const SCRIPT = fileURLToPath(new URL('../skills/git-commit-discipline/scripts/pre_commit_guard.py', import.meta.url));

// Without python3 or git the tests are skipped on a contributor's machine. CI has to run them.
const hasTools = ['python3', 'git'].every(tool => spawnSync(tool, ['--version']).status === 0);
const skip = !hasTools && !process.env.CI ? 'python3 and git are needed' : false;

const scratch = mkdtempSync(join(tmpdir(), 'pre-commit-guard-'));
test.after(() => rmSync(scratch, { recursive: true, force: true }));

// The contributor's own git settings and identity must not reach the fixtures.
const emptyConfig = join(scratch, 'empty-gitconfig');
writeFileSync(emptyConfig, '');
function cleanEnv(extra = {}) {
  const env = { ...process.env, GIT_CONFIG_GLOBAL: emptyConfig, GIT_CONFIG_NOSYSTEM: '1' };
  for (const key of Object.keys(env)) {
    if (/^GIT_(AUTHOR|COMMITTER)_/.test(key)) delete env[key];
  }
  return { ...env, ...extra };
}

function git(cwd, ...args) {
  const result = spawnSync('git', args, { cwd, env: cleanEnv(), encoding: 'utf8' });
  assert.equal(result.status, 0, `git ${args.join(' ')} failed: ${result.stderr}`);
  return result.stdout;
}

let count = 0;
// A repository with one commit on main, checked out on a feature branch.
function repo({ name = 'Sam Tester', email = 'sam@example.org', branch = 'feat/guard-test' } = {}) {
  const dir = join(scratch, `repo-${++count}`);
  mkdirSync(dir);
  git(dir, 'init', '-q', '-b', 'main', '.');
  git(dir, 'config', 'commit.gpgsign', 'false');
  writeFileSync(join(dir, 'README.md'), 'hello\n');
  git(dir, 'add', 'README.md');
  git(dir, '-c', 'user.name=Fixture', '-c', 'user.email=fixture@example.org', 'commit', '-q', '-m', 'docs: add readme');
  if (name) git(dir, 'config', 'user.name', name);
  if (email) git(dir, 'config', 'user.email', email);
  if (branch) git(dir, 'switch', '-q', '-c', branch);
  return dir;
}

function stage(dir, files) {
  for (const [path, content] of Object.entries(files)) {
    mkdirSync(dirname(join(dir, path)), { recursive: true });
    writeFileSync(join(dir, path), content);
  }
  git(dir, 'add', '--', ...Object.keys(files));
}

// -I ignores the environment's Python settings; -B writes no __pycache__ into the skill folder.
function guard(dir, args, env = {}) {
  const result = spawnSync('python3', ['-I', '-B', SCRIPT, '--repo', dir, ...args], { env: cleanEnv(env), encoding: 'utf8' });
  assert.equal(result.error, undefined, 'python3 is needed to run the script the skill bundles');
  return result;
}

function report(dir, args, env) {
  const result = guard(dir, [...args, '--json'], env);
  assert.ok([0, 1].includes(result.status), `the guard stopped with ${result.status}: ${result.stderr}`);
  return { status: result.status, ...JSON.parse(result.stdout) };
}

const staged = (dir, ...args) => report(dir, ['--check-staged', ...args]);
const failures = result => result.findings.filter(f => f.severity === 'FAIL').map(f => `${f.rule} ${f.path ?? ''}`.trim());
// --msg on its own still needs a repository to run in.
let messageRepo;
const message = text => {
  messageRepo ??= repo();
  const result = guard(messageRepo, ['--msg', text, '--json']);
  return { status: result.status, ...JSON.parse(result.stdout) };
};

// Built at run time so that no line of this file looks like a credential to a secret scanner.
const githubToken = `gh${'p'}_${'a1B2c3D4e5'.repeat(4)}`;
const npmToken = `np${'m'}_${'a1B2c3D4e5'.repeat(4)}`;

test('init reports the convention, the default branch and the author', { skip }, () => {
  const dir = repo();
  // What new repositories would be called says nothing about this one, which has no "master".
  git(dir, 'config', 'init.defaultBranch', 'master');
  const result = report(dir, ['--init']);
  assert.equal(result.status, 0);
  assert.equal(result.current_branch, 'feat/guard-test');
  assert.equal(result.default_branch, 'main');
  assert.equal(result.on_default_branch, false);
  assert.match(result.convention_precedence.selected_source, /git log.*Conventional Commits \(1\/1/);
  assert.deepEqual(result.author_checks.map(f => f.severity), ['PASS']);

  writeFileSync(join(dir, 'CONTRIBUTING.md'), '# Contributing\n\n## Commit messages\n\nPrefix the subject with the ticket.\n');
  const documented = report(dir, ['--init']);
  assert.match(documented.convention_precedence.selected_source, /CONTRIBUTING\.md/);
  assert.equal(documented.convention_precedence['1_contributing_md'].path, 'CONTRIBUTING.md');
});

test('a commit on the default branch is refused unless the override is given', { skip }, () => {
  const dir = repo({ branch: null });
  stage(dir, { 'src/a.txt': 'one\n' });
  const refused = staged(dir);
  assert.equal(refused.status, 1);
  assert.deepEqual(failures(refused), ['default-branch-guard']);
  assert.equal(staged(dir, '--allow-default-branch').status, 0);
});

test('an empty index is refused', { skip }, () => {
  const result = staged(repo());
  assert.equal(result.status, 1);
  assert.deepEqual(failures(result), ['no-staged-files']);
});

test('secret files, build output, tokens and debug lines are blocked, whatever the file is called', { skip }, () => {
  const dir = repo();
  stage(dir, {
    '.env': 'KEY=1\n',
    'dócs/.env.local': 'KEY=1\n',
    '.env.example': 'KEY=\n',
    'build/gen.js': 'x\n',
    'src/conf.py': `token = "${githubToken}"\n`,
    'src/dépôt.js': 'debugger;\n',
    'src/my file.ts': 'export const a = 1;\nconsole.log(a);\n',
    'certs/server.key': 'not a real key\n',
  });
  const result = staged(dir);
  assert.equal(result.status, 1);
  assert.deepEqual(failures(result).sort(), [
    'build-output build/gen.js',
    'inline-secret src/conf.py',
    'sensitive-file .env',
    'sensitive-file certs/server.key',
    'sensitive-file dócs/.env.local',
    'stray-debug src/dépôt.js',
    'stray-debug src/my file.ts',
  ]);
  assert.equal(result.findings.find(f => f.path === 'src/my file.ts').line, 2);
});

test('each kind of debug statement is found, and look-alikes are not', { skip }, () => {
  const lines = [
    'function f() { debugger; }',
    'if (x) debugger',
    'breakpoint()',
    'import pdb; pdb.set_trace()',
    '  binding.pry',
    'byebug',
    'console.debug(1)',
    'print("DEBUG value")',
    '// TODO(remove) before merge',
  ];
  const dir = repo();
  stage(dir, { 'src/dbg.txt': `${lines.join('\n')}\n` });
  const found = staged(dir).findings.filter(f => f.rule === 'stray-debug').map(f => f.line);
  assert.deepEqual(found, lines.map((_, index) => index + 1));

  const clean = repo();
  mkdirSync(join(clean, 'tools'));
  copyFileSync(SCRIPT, join(clean, 'tools/pre_commit_guard.py'));
  stage(clean, {
    'src/notes.py': '# attach the debugger here when needed\nconst_debugger_enabled = True\nobj.breakpoint()\n',
    'src/card.scss': '.card { @include breakpoint(md) { color: red; } }\n',
    'docs/my notes.md': 'Use console.log("x") to print, or drop in a debugger; statement.\n',
  });
  // The guard's own source, with every pattern in it, is not debug code either.
  git(clean, 'add', 'tools/pre_commit_guard.py');
  const result = staged(clean);
  assert.deepEqual(failures(result), []);
  assert.equal(result.status, 0);
});

test('a staged file that is not UTF-8 is read, not crashed on', { skip }, () => {
  const dir = repo();
  mkdirSync(join(dir, 'src'));
  writeFileSync(join(dir, 'src/latin1.py'), Buffer.from([0x63, 0x61, 0x66, 0xe9, 0x20, 0x3d, 0x20, 0x31, 0x0a, ...Buffer.from('breakpoint()\n')]));
  git(dir, 'add', 'src/latin1.py');
  const result = staged(dir);
  assert.deepEqual(failures(result), ['stray-debug src/latin1.py']);
  assert.equal(result.findings.find(f => f.rule === 'stray-debug').line, 2);
});

test('package settings files are blocked for a credential, not for their name', { skip }, () => {
  const settings = repo();
  stage(settings, { '.npmrc': 'save-exact=true\n//registry.npmjs.org/:_authToken=${NPM_TOKEN}\n' });
  assert.equal(staged(settings).status, 0);

  const token = repo();
  stage(token, { '.npmrc': `//registry.npmjs.org/:_authToken=${npmToken}\n` });
  assert.deepEqual(failures(staged(token)), ['sensitive-file .npmrc']);

  const pypi = repo();
  stage(pypi, { 'pkg/.pypirc': '[pypi]\nusername = __token__\npassword = not-a-real-password\n' });
  assert.deepEqual(failures(staged(pypi)), ['sensitive-file pkg/.pypirc']);
});

test('build output passes only for the paths the user named', { skip }, () => {
  const dir = repo();
  stage(dir, { 'dist/index.js': 'x\n', 'dist/other.js': 'x\n' });
  const result = staged(dir, '--allow-build-output', 'dist/index.js');
  assert.deepEqual(failures(result), ['build-output dist/other.js']);
  assert.deepEqual(result.findings.filter(f => f.rule === 'build-output-allowed').map(f => f.path), ['dist/index.js']);
  assert.deepEqual(failures(staged(dir, '--allow-build-output', 'dist')), ['build-output dist/index.js', 'build-output dist/other.js']);
  assert.equal(staged(dir, '--allow-build-output', 'dist/index.js', 'dist/other.js').status, 0);
});

test('a large binary is blocked, and a Git LFS pointer or the override is not', { skip }, () => {
  const dir = repo();
  mkdirSync(join(dir, 'assets'));
  writeFileSync(join(dir, 'assets/blob.bin'), Buffer.alloc(4096));
  writeFileSync(join(dir, 'assets/big.txt'), 'text\n'.repeat(1000));
  writeFileSync(join(dir, 'assets/pointer.bin'), `version https://git-lfs.github.com/spec/v1\noid sha256:${'0'.repeat(64)}\nsize 99999999\n${' '.repeat(2000)}`);
  git(dir, 'add', 'assets');
  assert.deepEqual(failures(staged(dir, '--max-binary-kb', '1')), ['large-binary assets/blob.bin']);
  assert.equal(staged(dir, '--max-binary-kb', '1', '--allow-large').status, 0);
  assert.equal(staged(dir).status, 0);
});

test('an agent or a bot cannot be the author, and a person with the same name can', { skip }, () => {
  const author = (name, email, env) => {
    const dir = repo({ name, email });
    return report(dir, ['--init'], env).author_checks.map(f => `${f.severity} ${f.rule}`);
  };
  for (const [name, email] of [
    ['Claude Dupont', 'claude.dupont@example.org'],
    ['Devin Smith', 'dsmith@example.org'],
    ['Sam Tester', 'sam@cursor-users.example'],
    ['Ai Tanaka', 'ai.tanaka@example.org'],
  ]) {
    assert.deepEqual(author(name, email), ['PASS author-identity'], `${name} is a person`);
  }
  for (const [name, email] of [
    ['Claude Fable 5.2', 'noreply@anthropic.com'],
    ['Sam Tester', 'noreply@anthropic.com'],
    ['dependabot[bot]', '49699333+dependabot[bot]@users.noreply.github.com'],
    ['Cursor Agent', 'cursoragent@cursor.com'],
    ['GitHub Copilot', 'copilot@example.org'],
  ]) {
    assert.deepEqual(author(name, email), ['FAIL author-not-agent'], `${name} <${email}> is an agent`);
  }
  assert.deepEqual(author('Claude', 'claude@example.org'), ['WARN author-name']);
  assert.deepEqual(author('Sam Tester', null), ['FAIL author-identity']);
  // The environment decides the author of a commit before the configuration does.
  assert.deepEqual(
    author('Sam Tester', 'sam@example.org', { GIT_AUTHOR_NAME: 'Claude Code', GIT_AUTHOR_EMAIL: 'noreply@anthropic.com' }),
    ['FAIL author-not-agent'],
  );

  const dir = repo({ name: 'Claude Code', email: 'noreply@anthropic.com' });
  stage(dir, { 'src/a.txt': 'one\n' });
  assert.deepEqual(failures(staged(dir)), ['author-not-agent']);
});

test('a message is refused for AI credit and passed for a person', { skip }, () => {
  const check = line => message(`fix: reject expired refresh tokens\n\nThe session expiry was not checked.\n\n${line}`);
  for (const line of [
    'Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>',
    'Co-authored-by: Copilot <175728472+Copilot@users.noreply.github.com>',
    'Co-authored-by: dependabot[bot] <49699333+dependabot[bot]@users.noreply.github.com>',
    'Co-authored-by: AI Assistant <ai@example.com>',
    'Generated by ChatGPT',
    '🤖 Generated with [Claude Code](https://claude.com/claude-code)',
  ]) {
    const result = check(line);
    assert.equal(result.status, 1, line);
    assert.deepEqual(result.findings.filter(f => f.severity === 'FAIL').map(f => [f.rule, f.line]), [['no-ai-trailer', 5]], line);
  }
  for (const line of [
    'Co-authored-by: Ai Tanaka <ai.tanaka@example.org>',
    'Co-authored-by: Claude Dupont <claude.dupont@example.org>',
    'Co-authored-by: Robert Botha <rbotha@example.org>',
    'Signed-off-by: Sam Tester <sam@example.org>',
    'Fixes #42',
  ]) {
    const result = check(line);
    assert.equal(result.status, 0, line);
    assert.deepEqual(result.findings.map(f => f.rule), ['commit-message'], line);
  }
  const bare = check('Co-authored-by: Claude <claude@example.org>');
  assert.equal(bare.status, 0);
  assert.deepEqual(bare.findings.map(f => `${f.severity} ${f.rule}`), ['WARN co-author-name', 'PASS commit-message']);

  const style = message(`fix: ${'a very long subject '.repeat(5)}.`);
  assert.equal(style.status, 0);
  assert.deepEqual(style.findings.filter(f => f.severity === 'WARN').map(f => f.rule), ['subject-length', 'subject-trailing-period']);
  assert.equal(message('   ').status, 1);

  // With --check-staged the message is checked in the same run.
  const dir = repo();
  stage(dir, { 'src/a.txt': 'one\n' });
  const both = staged(dir, '--msg', 'fix: one\n\nCo-Authored-By: Claude Code <noreply@anthropic.com>');
  assert.deepEqual(failures(both), ['no-ai-trailer']);
});

test('the guard changes nothing in the repository', { skip }, () => {
  const dir = repo();
  stage(dir, { 'src/a.txt': 'one\n', '.env': 'KEY=1\n' });
  writeFileSync(join(dir, 'untracked.txt'), 'left alone\n');
  const snapshot = () => [
    git(dir, 'status', '--porcelain=v1', '--branch'),
    git(dir, 'write-tree'),
    git(dir, 'for-each-ref'),
    git(dir, 'config', '--local', '--list'),
    git(dir, 'stash', 'list'),
  ].join('\n--\n');
  const before = snapshot();
  guard(dir, ['--init']);
  guard(dir, ['--check-staged', '--msg', 'fix: one']);
  assert.equal(snapshot(), before);
});

test('wrong use stops with exit code 2', { skip }, () => {
  const outside = mkdtempSync(join(scratch, 'not-a-repo-'));
  const result = guard(outside, ['--init']);
  assert.equal(result.status, 2);
  assert.match(result.stderr, /Not inside a git repository/);
  assert.equal(spawnSync('python3', ['-I', '-B', SCRIPT], { encoding: 'utf8' }).status, 2);
});
