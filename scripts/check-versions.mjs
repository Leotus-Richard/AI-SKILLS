#!/usr/bin/env node
// Fail when a skill changed since a base commit without a metadata.version bump.
// Usage: node scripts/check-versions.mjs --base <git-ref>
// Needs the base commit in the local clone (fetch-depth: 0 in CI).
import { execFileSync } from 'node:child_process';
import { existsSync, readFileSync } from 'node:fs';
import { join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { bumpKind, findVersionIssues, parseSemver, readSkillVersion } from './versioning.mjs';

const root = resolve(import.meta.dirname, '..');
const git = (...args) => execFileSync('git', args, { cwd: root, encoding: 'utf8', maxBuffer: 64 * 1024 * 1024 });

function showAtRef(ref, path) {
  // A path that is not at that ref is an expected answer, so Git's message for it is not shown.
  try { return execFileSync('git', ['show', `${ref}:${path}`], { cwd: root, encoding: 'utf8', maxBuffer: 64 * 1024 * 1024, stdio: ['ignore', 'pipe', 'ignore'] }); }
  catch { return null; }
}

// A renamed skill is compared with the folder it had at the base, found through `aliases`
// in the registry, so the version check sees the rename and not a deletion and a new skill.
export function changedSkills(base) {
  const mergeBase = git('merge-base', base, 'HEAD').trim();
  const names = new Set(
    git('diff', '--name-only', mergeBase, 'HEAD', '--', 'skills/')
      .split('\n')
      .filter(Boolean)
      .map(path => path.split('/')[1]),
  );
  const registry = JSON.parse(readFileSync(join(root, 'registry', 'skills.json'), 'utf8'));
  const aliases = new Map(registry.skills.map(entry => [entry.name, Array.isArray(entry.aliases) ? entry.aliases : []]));
  const changed = [...names].sort().map(name => {
    const path = `skills/${name}/SKILL.md`;
    const local = join(root, path);
    return {
      name,
      baseText: showAtRef(mergeBase, path),
      headText: existsSync(local) ? readFileSync(local, 'utf8') : null,
    };
  });
  const renamedAway = new Set();
  for (const skill of changed) {
    if (skill.baseText !== null || skill.headText === null) continue;
    for (const alias of aliases.get(skill.name) ?? []) {
      const text = showAtRef(mergeBase, `skills/${alias}/SKILL.md`);
      if (text === null) continue;
      skill.baseText = text;
      skill.renamedFrom = alias;
      renamedAway.add(alias);
      break;
    }
  }
  return changed.filter(skill => !(skill.headText === null && renamedAway.has(skill.name)));
}

if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const index = process.argv.indexOf('--base');
  const base = index > 0 ? process.argv[index + 1] : undefined;
  if (!base) {
    console.error('Usage: node scripts/check-versions.mjs --base <git-ref>');
    process.exit(2);
  }
  const changed = changedSkills(base);
  if (!changed.length) {
    console.log('No skill changed; no version bump needed.');
    process.exit(0);
  }
  for (const { name, baseText, headText, renamedFrom } of changed) {
    const from = baseText === null ? 'new' : (() => { try { return readSkillVersion(baseText) ?? 'unversioned'; } catch { return 'unreadable'; } })();
    const to = headText === null ? 'deleted' : (() => { try { return readSkillVersion(headText) ?? 'missing'; } catch { return 'unreadable'; } })();
    console.log(`${name}${renamedFrom ? ` (renamed from ${renamedFrom})` : ''}: ${from} -> ${to}`);
  }
  const issues = findVersionIssues(changed);
  const registry = JSON.parse(readFileSync(join(root, 'registry', 'skills.json'), 'utf8'));
  for (const { name, baseText, headText } of changed) {
    if (headText === null) continue;
    let head;
    try { head = readSkillVersion(headText); } catch { continue; }
    if (!parseSemver(head)) continue;
    const entry = registry.skills.find(skill => skill.name === name)?.versions?.find(version => version.version === head);
    if (!entry) {
      issues.push(`${name}: add { "version": "${head}", "date", "bump", "expectedBehavior" } to its versions in registry/skills.json`);
      continue;
    }
    let base = null;
    try { base = baseText === null ? null : readSkillVersion(baseText); } catch { base = null; }
    const kind = parseSemver(base) ? bumpKind(base, head) : null;
    if (kind) console.log(`  ${kind} ${base} -> ${head}: ${entry.expectedBehavior}`);
  }
  if (issues.length) {
    for (const issue of issues) console.error(`::error title=Skill version::${issue}`);
    console.error('Bump rules and the expected-behavior entry are described in docs/VERSIONING.md.');
    process.exit(1);
  }
  console.log('Every changed skill has a valid version bump.');
}
