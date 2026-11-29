import test from 'node:test';
import assert from 'node:assert/strict';
import { createRequire } from 'node:module';

const { rules } = createRequire(import.meta.url)('../skills/agentic-design-lint/assets/eslint-plugin-agentic-design.cjs');

const attr = (name, value) => ({ type: 'JSXAttribute', name: { name }, value: value === undefined ? null : { value } });
const opening = (tag, attrs = {}) => ({ name: { name: tag }, attributes: Object.entries(attrs).map(([k, v]) => attr(k, v)) });
const run = (rule, visitor, node) => {
  const reports = [];
  rules[rule].create({ report: r => reports.push(r.messageId) })[visitor](node);
  return reports;
};
const element = (tag, attrs, text) => ({ openingElement: opening(tag, attrs), children: [{ type: 'JSXText', value: text }] });

test('no-pseudo-buttons flags clickable div and span only', () => {
  assert.deepEqual(run('no-pseudo-buttons', 'JSXOpeningElement', opening('div', { onClick: 'x' })), ['avoidDivClick']);
  assert.deepEqual(run('no-pseudo-buttons', 'JSXOpeningElement', opening('span', { role: 'button' })), ['avoidDivClick']);
  assert.deepEqual(run('no-pseudo-buttons', 'JSXOpeningElement', opening('button', { onClick: 'x' })), []);
});

test('require-explicit-form-labels flags placeholder-only inputs', () => {
  assert.deepEqual(run('require-explicit-form-labels', 'JSXOpeningElement', opening('input', { placeholder: 'Email' })), ['placeholderAsLabel', 'missingLabel']);
  assert.deepEqual(run('require-explicit-form-labels', 'JSXOpeningElement', opening('input', { id: 'email' })), []);
  assert.deepEqual(run('require-explicit-form-labels', 'JSXOpeningElement', opening('input', { type: 'hidden' })), []);
});

test('tabular-numeric-alignment flags left-aligned money cells', () => {
  assert.deepEqual(run('tabular-numeric-alignment', 'JSXElement', element('td', {}, '$14,820.00')), ['misalignedNumber']);
  assert.deepEqual(run('tabular-numeric-alignment', 'JSXElement', element('td', { className: 'text-right tabular-nums' }, '$14,820.00')), []);
  assert.deepEqual(run('tabular-numeric-alignment', 'JSXElement', element('td', {}, 'Acme')), []);
});

test('minimum-touch-target accepts the documented adequate classes', () => {
  assert.deepEqual(run('minimum-touch-target', 'JSXOpeningElement', opening('button', { className: 'w-6 h-6' })), ['targetTooSmall']);
  for (const ok of ['w-6 min-h-[50px]', 'w-6 min-h-12', 'h-6 p-3', 'w-6 h-12', 'rounded']) {
    assert.deepEqual(run('minimum-touch-target', 'JSXOpeningElement', opening('button', { className: ok })), [], ok);
  }
});
