import assert from 'node:assert/strict';
import { mkdtemp, mkdir, rm, writeFile } from 'node:fs/promises';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import test from 'node:test';
import { zipSync, strToU8 } from 'fflate';
import { loadInstructions, requestFor, runTextAgent } from '../scripts/run-agent.mjs';

const env = {
  OPENAI_API_KEY: 'openai-fixture', ANTHROPIC_API_KEY: 'anthropic-fixture',
  GEMINI_API_KEY: 'gemini-fixture', PERPLEXITY_API_KEY: 'perplexity-fixture',
  OPENAI_COMPATIBLE_BASE_URL: 'http://127.0.0.1:8080/v1/',
};
const message = { type: 'message', content: [{ type: 'output_text', text: 'resolved' }] };
const cases = {
  openai: ['https://api.openai.com/v1/responses', { status: 'completed', output: [message] }],
  perplexity: ['https://api.perplexity.ai/v1/agent', { status: 'completed', output: [message] }],
  anthropic: ['https://api.anthropic.com/v1/messages', { content: [{ type: 'text', text: 'resolved' }] }],
  gemini: ['https://generativelanguage.googleapis.com/v1beta/models/test-model:generateContent', {
    candidates: [{ finishReason: 'STOP', content: { parts: [{ thought: true, text: 'hidden' }, { text: 'resolved' }] } }],
  }],
  'openai-compatible': ['http://127.0.0.1:8080/v1/chat/completions', { choices: [{ message: { content: 'resolved' }, finish_reason: 'stop' }] }],
};
for (const [provider, [endpoint, reply]] of Object.entries(cases)) {
  test(provider + ' sends the task and instructions to its provider and reads its answer', async () => {
    const args = { provider, model: 'test-model', instructions: 'role instructions', task: 'user task' };
    const answer = await runTextAgent(args, env, async (url, options) => {
      assert.equal(url, endpoint);
      assert.equal(options.method, 'POST');
      assert.equal(options.redirect, 'error');
      const body = JSON.parse(options.body);
      const headers = options.headers;
      if (provider === 'gemini') {
        assert.equal(headers['x-goog-api-key'], env.GEMINI_API_KEY);
        assert.match(body.systemInstruction.parts[0].text, /^role instructions/);
        assert.equal(body.contents[0].parts[0].text, args.task);
      } else {
        assert.equal(body.model, args.model);
        if (provider === 'anthropic') {
          assert.equal(headers['x-api-key'], env.ANTHROPIC_API_KEY);
          assert.ok(headers['anthropic-version'] && body.max_tokens > 0);
          assert.match(body.system, /^role instructions/);
          assert.deepEqual(body.messages, [{ role: 'user', content: args.task }]);
        } else if (provider === 'openai-compatible') {
          assert.equal(headers.Authorization, undefined);
          assert.equal(body.messages[0].role, 'system');
          assert.match(body.messages[0].content, /^role instructions/);
          assert.deepEqual(body.messages[1], { role: 'user', content: args.task });
        } else {
          assert.equal(headers.Authorization, 'Bearer ' + env[provider.toUpperCase() + '_API_KEY']);
          assert.equal(body.input, args.task);
          assert.match(body.instructions, /^role instructions/);
        }
      }
      return Response.json(reply);
    });
    assert.equal(answer, 'resolved');
  });
}

test('API errors and incomplete responses cannot pass as results', async () => {
  const options = { model: 'm', instructions: 'i', task: 't' };
  for (const [provider, data] of Object.entries({
    openai: { status: 'incomplete', output: [message] }, perplexity: { output: [] },
    gemini: { candidates: [{ finishReason: 'SAFETY' }] }, anthropic: { stop_reason: 'max_tokens' },
    'openai-compatible': { choices: [{ finish_reason: 'length' }] },
  })) {
    await assert.rejects(runTextAgent({ ...options, provider }, env, async () => Response.json(data)));
  }
  await assert.rejects(runTextAgent({ ...options, provider: 'openai' }, env, async () => new Response(null, { status: 429 })), /HTTP 429/);
  assert.throws(() => requestFor('perplexity', 'm', 'i', 't', {}), /PERPLEXITY_API_KEY/);
  assert.throws(() => requestFor('openai-compatible', 'm', 'i', 't', { OPENAI_COMPATIBLE_BASE_URL: 'http://example.org/v1' }), /HTTPS/);
});

test('runner loads selected role or skill and includes bundled requirements', async t => {
  const root = await mkdtemp(join(tmpdir(), 'agent-api-'));
  t.after(() => rm(root, { force: true, recursive: true }));
  await mkdir(join(root, 'dist/agents'), { recursive: true });
  await mkdir(join(root, 'dist/perplexity'));
  await writeFile(join(root, 'dist/agents/ai-agents-portable.zip'), zipSync({ 'prompts/review.md': strToU8('review body') }));
  await writeFile(join(root, 'dist/perplexity/check.zip'), zipSync({
    'SKILL.md': strToU8('check body'), 'required-skills/walk/walk.md': strToU8('walk body'),
    'required-skills/walk/SOURCE.md': strToU8('metadata'),
    'references/test-schema.json': strToU8('{"type":"object"}'),
  }));
  assert.equal(await loadInstructions({ agent: 'review' }, root), 'review body');
  assert.equal(await loadInstructions({ skill: 'check' }, root), 'check body\n\nwalk body\n\n{"type":"object"}');
  await assert.rejects(loadInstructions({ agent: 'missing' }, root), /Unknown agent/);
  await assert.rejects(loadInstructions({ agent: '../outside' }, root), /Select/);
  await assert.rejects(loadInstructions({ agent: 'review', skill: 'check' }, root), /Select/);
});
