import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import { mkdtempSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import test from 'node:test';

const extractor = join(import.meta.dirname, '../skills/ci-failure-triage/scripts/extract_failure_signals.py');

test('bounded extraction retains tail failures and emits only fixed signal labels and offsets', t => {
  const dir = mkdtempSync(join(tmpdir(), 'triage-'));
  t.after(() => rmSync(dir, { recursive: true, force: true }));
  const path = join(dir, 'job.log');
  function read(content) {
    writeFileSync(path, content);
    const result = spawnSync('python3', [extractor, '--log-path', path], { encoding: 'utf8' });
    assert.equal(result.status, 0, result.stderr);
    return JSON.parse(result.stdout);
  }
  assert.deepEqual(read(''), { truncated: false, signals: [] });
  const head = 'ERESOLVE secret=demo-only\n';
  const padding = 'normal preamble\n'.repeat(10_000);
  assert.deepEqual(read(head + padding + 'AssertionError token=demo-only'), {
    truncated: true, signals: [
      { category: 'dependency-resolution', byteOffset: 0 },
      { category: 'test-assertion', byteOffset: Buffer.byteLength(head + padding) },
    ],
  });
});
