// A skill has to work when it is installed alone, so the website skills do not share code:
// website-audit-master and web-design-system-and-brand-tokens each carry a WCAG contrast
// calculation, and website-audit-master looks for the llms.txt that
// web-aeo-and-agent-readiness generates. These tests keep the copies in step.
// They run the bundled Python scripts, so they need python3.
import test from 'node:test';
import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import { mkdirSync, mkdtempSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

const script = path => fileURLToPath(new URL(`../skills/${path}`, import.meta.url));
const AUDIT = script('website-audit-master/scripts/audit_html.py');
const TOKENS = script('web-design-system-and-brand-tokens/scripts/verify_tokens.py');
const LLMS = script('web-aeo-and-agent-readiness/scripts/generate_llms_txt.py');

// Without python3 the tests are skipped on a contributor's machine. CI has to run them.
const hasPython = spawnSync('python3', ['--version']).status === 0;
const skip = !hasPython && !process.env.CI ? 'python3 is not installed' : false;

// -I ignores the environment and the user's site-packages; -B writes no __pycache__ into a skill folder.
function python(args) {
  const result = spawnSync('python3', ['-I', '-B', ...args], { encoding: 'utf8' });
  assert.equal(result.error, undefined, 'python3 is needed to run the scripts the skills bundle');
  return result;
}

const LOAD = `
import importlib.util, json, sys
from pathlib import Path

def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module  # dataclasses find their module by name
    spec.loader.exec_module(module)
    return module
`;

const CONTRAST = `${LOAD}
audit = load("audit_html", sys.argv[1])
tokens = load("verify_tokens", sys.argv[2])
print(json.dumps([
    {
        "audit": audit.wcag_contrast_ratio(audit._parse_hex_rgba(fg), audit._parse_hex_rgba(bg)),
        "tokens": tokens.contrast_ratio(tokens.parse_hex_color(bg), tokens.parse_hex_color(fg)),
    }
    for fg, bg in json.loads(sys.argv[3])
]))
`;

const AUDIT_LLMS = `${LOAD}
audit = load("audit_html", sys.argv[1])
finding = audit.check_llms_txt(Path(sys.argv[2]))
print(json.dumps({"severity": finding.severity, "file": finding.file}))
`;

// Each pair is [foreground, background].
function contrast(pairs) {
  const result = python(['-c', CONTRAST, AUDIT, TOKENS, JSON.stringify(pairs)]);
  assert.equal(result.status, 0, result.stderr);
  return JSON.parse(result.stdout);
}

function auditLlms(site) {
  const result = python(['-c', AUDIT_LLMS, AUDIT, site]);
  assert.equal(result.status, 0, result.stderr);
  return JSON.parse(result.stdout);
}

function withSite(run) {
  const site = mkdtempSync(join(tmpdir(), 'ai-skills-site-'));
  try {
    return run(site);
  } finally {
    rmSync(site, { recursive: true, force: true });
  }
}

test('both contrast calculations give the WCAG ratio for opaque colours', { skip }, () => {
  // The expected values are WCAG's own: black on white is 21, and #767676 is the lightest
  // grey that reaches 4.5 on white, one step above #777777.
  const cases = [
    ['#000000', '#ffffff', 21],
    ['#767676', '#ffffff', 4.54],
    ['#777777', '#ffffff', 4.48],
    ['#fff', '#000', 21],
    ['#0b5fff', '#ffffff', 5.13],
    ['#e2e8f0', '#0f172a', 14.48],
    ['#94a3b8', '#0f172a', 6.96],
  ];
  const ratios = contrast(cases.map(([fg, bg]) => [fg, bg]));
  cases.forEach(([fg, bg, expected], index) => {
    const { audit, tokens } = ratios[index];
    assert.ok(Math.abs(audit - tokens) < 1e-9, `${fg} on ${bg}: audit ${audit}, tokens ${tokens}`);
    assert.equal(Number(audit.toFixed(2)), expected, `${fg} on ${bg}`);
  });
});

test('both composite a translucent foreground over its background', { skip }, () => {
  // verify_tokens.py rounds the blended colour to whole channels and audit_html.py does not,
  // so the two differ by a fraction of a percent, most on dark colours. Only a pair that sits
  // within that margin of a threshold can be graded differently by the two scripts.
  const cases = [
    ['#00000099', '#ffffff'],
    ['#ffffffb3', '#111827'],
    ['#2563eb80', '#f8fafc'],
    ['#0f172acc', '#f1f5f9'],
  ];
  contrast(cases).forEach(({ audit, tokens }, index) => {
    assert.ok(Math.abs(audit - tokens) / tokens < 0.01, `${cases[index].join(' on ')}: audit ${audit}, tokens ${tokens}`);
  });
});

test(
  'both give the same ratio on a translucent background',
  { skip, todo: 'audit_html.py ignores the alpha of a background colour; verify_tokens.py composites it over white first' },
  () => {
    const cases = [
      ['#000000', '#00000080'],
      ['#ffffff', '#11182780'],
    ];
    contrast(cases).forEach(({ audit, tokens }, index) => {
      assert.ok(Math.abs(audit - tokens) / tokens < 0.01, `${cases[index].join(' on ')}: audit ${audit}, tokens ${tokens}`);
    });
  },
);

test('the audit finds and passes the llms.txt the AEO skill generates and accepts', { skip }, () => {
  withSite(site => {
    writeFileSync(
      join(site, 'index.html'),
      '<!doctype html><html lang="en"><head><title>Acme Cloud</title>'
        + '<meta name="description" content="Managed Kubernetes for small teams."></head>'
        + '<body><h1>Acme Cloud</h1><p>Managed Kubernetes for small teams.</p></body></html>\n',
    );
    writeFileSync(
      join(site, 'pricing.html'),
      '<!doctype html><html lang="en"><head><title>Pricing</title>'
        + '<meta name="description" content="Three plans, billed monthly."></head>'
        + '<body><h1>Pricing</h1><p>Three plans, billed monthly.</p></body></html>\n',
    );
    const output = join(site, 'public', 'llms.txt');
    const generated = python([
      LLMS, '--root', site, '--base-url', 'https://example.com',
      '--site-name', 'Acme Cloud', '--summary', 'Managed Kubernetes for small teams.', '--output', output,
    ]);
    assert.equal(generated.status, 0, generated.stderr);

    const validated = python([LLMS, '--validate', output, '--json']);
    assert.equal(validated.status, 0, validated.stdout + validated.stderr);
    assert.equal(JSON.parse(validated.stdout).valid, true);

    assert.deepEqual(auditLlms(site), { severity: 'PASS', file: join('public', 'llms.txt') });
  });
});

test('neither accepts an empty or missing llms.txt', { skip }, () => {
  withSite(site => {
    assert.equal(auditLlms(site).severity, 'WARN');
    assert.equal(python([LLMS, '--validate', join(site, 'llms.txt')]).status, 1);

    mkdirSync(join(site, 'public'));
    writeFileSync(join(site, 'public', 'llms.txt'), '');
    assert.equal(auditLlms(site).severity, 'WARN');
    assert.equal(python([LLMS, '--validate', join(site, 'public', 'llms.txt')]).status, 1);
  });
});
