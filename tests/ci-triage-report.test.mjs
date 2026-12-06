import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import { mkdtempSync, readFileSync, rmSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { tmpdir } from 'node:os';
import test from 'node:test';

const skill = join(import.meta.dirname, '../skills/ci-failure-triage');
const schema = JSON.parse(readFileSync(join(skill, 'references/triage-schema.json'), 'utf8'));

function checkContract(report) {
  assert.deepEqual(Object.keys(report).sort(), [...schema.required].sort());
  for (const [key, rule] of Object.entries(schema.properties)) {
    const value = report[key];
    if (rule.type === 'array') {
      assert.ok(Array.isArray(value) && value.every(item => typeof item === rule.items.type));
    } else {
      assert.equal(typeof value, rule.type);
    }
    if (rule.minLength) assert.ok(value.length >= rule.minLength);
    if (rule.enum) assert.ok(rule.enum.includes(value));
    if (rule.type === 'number') assert.ok(value >= rule.minimum && value <= rule.maximum);
  }
}

test('reports follow the shipped schema for repeated, truncated and inconclusive deliveries', t => {
  const dir = mkdtempSync(join(tmpdir(), 'ci-report-'));
  t.after(() => rmSync(dir, { recursive: true, force: true }));
  const path = join(dir, 'job.log');
  function generate(log) {
    if (log !== undefined) writeFileSync(path, log);
    const result = spawnSync('python3', [join(skill, 'scripts/triage_report.py'), '--repository', 'acme/billing', '--job', 'unit', '--log-path', path], { encoding: 'utf8' });
    assert.equal(result.status, 0, result.stderr);
    const report = JSON.parse(result.stdout);
    checkContract(report);
    return report;
  }
  assert.equal(generate().confidence, 0);
  assert.equal(generate('').failureCategory, 'unknown');
  assert.equal(generate('process completed with exit code 1').confidence, 0);
  const report = generate('AssertionError token=demo-value');
  assert.equal(report.dedupKey, 'acme/billing:unit:test-assertion');
  assert.ok(!JSON.stringify(report).includes('demo-value'));
  const long = generate('noise\n'.repeat(20_000) + 'AssertionError');
  assert.equal(long.dedupKey, report.dedupKey);
  assert.ok(long.confidence < report.confidence);
  assert.equal(generate('ERESOLVE\nAssertionError').confidence, 0);
});

test('provider reports distinguish failed and queued jobs across the three pipelines', t => {
  const dir = mkdtempSync(join(tmpdir(), 'ci-providers-'));
  t.after(() => rmSync(dir, { recursive: true, force: true }));
  const path = join(dir, 'job.log');
  const providers = [
    ['github', '##[error]Process completed with exit code 1.', /runs-on/],
    ['gitlab', 'ERROR: Job failed: exit code 1', /tags/],
    ['azure-devops', "##[error]Bash exited with code '1'.", /pool/],
  ];
  for (const [provider, wrapper, queueCheck] of providers) {
    const generate = (...source) => {
      const result = spawnSync('python3', [join(skill, 'scripts/triage_report.py'), '--repository', 'acme/billing',
        '--job', 'unit', '--provider', provider, ...source], { encoding: 'utf8' });
      assert.equal(result.status, 0, result.stderr);
      const report = JSON.parse(result.stdout);
      checkContract(report);
      return report;
    };
    writeFileSync(path, wrapper);
    const inconclusive = generate('--log-path', path);
    assert.equal(inconclusive.dedupKey, `${provider}:acme/billing:unit:unknown`);
    assert.equal(inconclusive.confidence, 0);
    writeFileSync(path, 'AssertionError\n' + wrapper);
    const diagnosed = generate('--log-path', path);
    assert.equal(diagnosed.dedupKey, `${provider}:acme/billing:unit:test-assertion`);
    const queued = generate('--queued');
    assert.equal(queued.dedupKey, `${provider}:acme/billing:unit:queued:unknown`);
    assert.equal(queued.confidence, 0);
    assert.match(queued.recommendedNextStep, queueCheck);
  }
});
