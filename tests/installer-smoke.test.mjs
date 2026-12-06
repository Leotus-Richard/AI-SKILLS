import test from 'node:test';
import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import { mkdtempSync, mkdirSync, readFileSync, readdirSync, rmSync, existsSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { resolve, dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { collectSkillFiles } from '../scripts/catalog.mjs';
import { PROJECT_HOSTS } from '../scripts/build-agents.mjs';

const repoRoot = resolve(dirname(fileURLToPath(import.meta.url)), '..');

test('pinned installer places complete skills in each supported host’s project layout', { timeout: 60_000 }, async t => {
  const fixture = mkdtempSync(join(tmpdir(), 'ai-skills-installer-'));
  t.after(() => {
    assert.equal(dirname(resolve(fixture)), resolve(tmpdir()));
    rmSync(fixture, { recursive: true, force: true });
  });
  const profile = join(fixture, 'profile');
  mkdirSync(profile);
  // Override only this child process. The contributor's profile is not an install target.
  const environment = {
    ...process.env,
    HOME: profile,
    USERPROFILE: profile,
    APPDATA: join(profile, 'appdata'),
    LOCALAPPDATA: join(profile, 'localappdata'),
    XDG_CONFIG_HOME: join(profile, 'config'),
    XDG_DATA_HOME: join(profile, 'data'),
    XDG_CACHE_HOME: join(profile, 'cache'),
    XDG_STATE_HOME: join(profile, 'state'),
    CODEX_HOME: join(profile, '.codex'),
    CLAUDE_CONFIG_DIR: join(profile, '.claude'),
    NPM_CONFIG_CACHE: join(profile, 'npm-cache'),
    DISABLE_TELEMETRY: '1',
    DO_NOT_TRACK: '1',
    NODE_DISABLE_COMPILE_CACHE: '1',
    CI: '1',
  };
  const installed = JSON.parse(readFileSync(join(repoRoot, 'node_modules', 'skills', 'package.json'), 'utf8'));
  assert.equal(installed.version, '1.7.4');
  const registry = JSON.parse(readFileSync(join(repoRoot, 'registry', 'skills.json'), 'utf8'));
  const sources = new Map();
  for (const { name } of registry.skills) sources.set(name, await collectSkillFiles(join(repoRoot, 'skills', name)));
  for (const [host, layout] of Object.entries(PROJECT_HOSTS)) {
    const project = join(fixture, host);
    mkdirSync(project);
    const command = spawnSync(process.execPath, [
      join(repoRoot, 'node_modules', 'skills', 'bin', 'cli.mjs'),
      'add', join(repoRoot, 'skills'), '--skill', '*', '--agent', host, '--copy', '--yes',
    ], { cwd: project, env: environment, encoding: 'utf8', timeout: 45_000, maxBuffer: 4_000_000 });
    assert.equal(command.error, undefined, command.error?.message);
    assert.equal(command.status, 0, command.stdout + command.stderr);
    for (const [name, files] of sources) {
      const installedFiles = await collectSkillFiles(join(project, layout.skills, name));
      assert.deepEqual(installedFiles.map(f => f.path), files.map(f => f.path));
      for (const [i, source] of files.entries()) {
        assert.deepEqual(installedFiles[i].bytes, source.bytes, host + '/' + name + '/' + source.path);
      }
    }
    assert.ok(existsSync(join(project, 'skills-lock.json')), host + ' project lock');
  }
});

test('the install command adds required skills and leaves optional ones out', { timeout: 60_000 }, t => {
  const fixture = mkdtempSync(join(tmpdir(), 'ai-skills-installer-'));
  t.after(() => {
    assert.equal(dirname(resolve(fixture)), resolve(tmpdir()));
    rmSync(fixture, { recursive: true, force: true });
  });
  const project = join(fixture, 'project');
  const profile = join(fixture, 'profile');
  mkdirSync(project);
  mkdirSync(profile);
  const environment = {
    ...process.env,
    HOME: profile,
    USERPROFILE: profile,
    APPDATA: join(profile, 'appdata'),
    LOCALAPPDATA: join(profile, 'localappdata'),
    XDG_CONFIG_HOME: join(profile, 'config'),
    XDG_DATA_HOME: join(profile, 'data'),
    XDG_CACHE_HOME: join(profile, 'cache'),
    XDG_STATE_HOME: join(profile, 'state'),
    CODEX_HOME: join(profile, '.codex'),
    CLAUDE_CONFIG_DIR: join(profile, '.claude'),
    NPM_CONFIG_CACHE: join(profile, 'npm-cache'),
    DISABLE_TELEMETRY: '1',
    DO_NOT_TRACK: '1',
    NODE_DISABLE_COMPILE_CACHE: '1',
    CI: '1',
  };
  const command = spawnSync(process.execPath, [
    join(repoRoot, 'scripts', 'install.mjs'),
    '--skill', 'recon', 'principle-attack-the-premise', '--agent', 'claude-code', '--copy', '--yes',
  ], { cwd: project, env: environment, encoding: 'utf8', timeout: 45_000, maxBuffer: 4_000_000 });
  assert.equal(command.error, undefined, command.error?.message);
  assert.equal(command.status, 0, `${command.stdout}\n${command.stderr}`);
  assert.match(command.stderr, /Also installing grill-with-docs \(required by recon\)\./);
  const installed = readdirSync(join(project, '.claude', 'skills')).sort();
  // recon requires grill-with-docs. The principle only names other principles as optional.
  assert.deepEqual(installed, ['grill-with-docs', 'principle-attack-the-premise', 'recon']);
  assert.ok(existsSync(join(project, '.claude', 'skills', 'grill-with-docs', 'SKILL.md')));
});
