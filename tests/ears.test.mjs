import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import { mkdtempSync, readFileSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import test from 'node:test';

const skill = join(import.meta.dirname, '../skills/design-docs');
const example = readFileSync(join(skill, 'references/ears.md'), 'utf8');

test('EARS linter checks syntax and one-to-one mapping in the shipped example', t => {
  const directory = mkdtempSync(join(tmpdir(), 'ears-'));
  t.after(() => rmSync(directory, { recursive: true, force: true }));
  const spec = join(directory, 'spec.md');
  function lint(text, expectedStatus) {
    writeFileSync(spec, text);
    const result = spawnSync('python3', [join(skill, 'scripts/lint_ears.py'), spec], { encoding: 'utf8' });
    assert.equal(result.status, expectedStatus, result.error?.message ?? result.stdout + result.stderr);
    return JSON.parse(result.stdout);
  }
  assert.equal(lint(example, 0).requirements_checked, 2);
  const duplicate = example.replace('REQ-02 | If', 'REQ-01 | If');
  assert.match(lint(duplicate, 1).findings.join('\n'), /duplicate REQ-01/);
  const unmapped = example.replace('REQ-02 | When that', 'REQ-03 | When that');
  assert.deepEqual(lint(unmapped, 1).findings, ['REQ-02 lacks an acceptance criterion.', 'REQ-03 has no corresponding requirement.']);
  assert.match(lint(example.replace('shall schedule', 'should schedule'), 1).findings[0], /EARS form/);
});
