// A text-only entry point for API callers with supplied evidence. Native agents use their host's tools.
import { readFile } from 'node:fs/promises';
import { join, resolve } from 'node:path';
import { text } from 'node:stream/consumers';
import { parseArgs } from 'node:util';
import { pathToFileURL } from 'node:url';
import { unzipSync, strFromU8 } from 'fflate';

const root = resolve(import.meta.dirname, '..');
const usage = 'node scripts/run-agent.mjs --provider <openai|anthropic|gemini|perplexity|openai-compatible> --model <model-id> (--agent <name> | --skill <name>) < task.txt';

export async function loadInstructions({ agent, skill }, directory = root) {
  if (Boolean(agent) === Boolean(skill) || !/^[a-z0-9]+(?:-[a-z0-9]+)*$/u.test(agent || skill)) {
    throw new Error('Select one valid agent or skill name.');
  }
  if (agent) {
    const archive = unzipSync(await readFile(join(directory, 'dist/agents/ai-agents-portable.zip')), {
      filter: entry => entry.name === `prompts/${agent}.md`,
    });
    if (!Object.keys(archive).length) throw new Error(`Unknown agent: ${agent}`);
    return strFromU8(archive[`prompts/${agent}.md`]);
  }
  // The standalone ZIP is the same versioned package used for Perplexity uploads.
  const archive = unzipSync(await readFile(join(directory, 'dist/perplexity', skill + '.zip')));
  const instructions = ['SKILL.md', ...Object.keys(archive).filter(name => {
    const parts = name.split('/');
    return name.endsWith('-schema.json') || (parts.length === 3 && parts[0] === 'required-skills' && parts[2] === parts[1] + '.md');
  })];
  return instructions.map(name => strFromU8(archive[name])).join('\n\n');
}

function required(env, key) {
  if (!env[key]) throw new Error(`Set ${key} for the selected provider.`);
  return env[key];
}

export function requestFor(provider, model, instructions, task, env) {
  if (!model?.trim() || !task.trim()) throw new Error('A model ID and a nonempty task are required.');
  const headers = { 'Content-Type': 'application/json' };
  const messages = [{ role: 'user', content: task }];
  switch (provider) {
    case 'openai':
    case 'perplexity': {
      const openai = provider === 'openai';
      headers.Authorization = 'Bearer ' + required(env, openai ? 'OPENAI_API_KEY' : 'PERPLEXITY_API_KEY');
      return {
        url: openai ? 'https://api.openai.com/v1/responses' : 'https://api.perplexity.ai/v1/agent',
        headers, body: { model, instructions, input: task, ...(openai ? { store: false } : {}) },
      };
    }
    case 'anthropic':
      headers['x-api-key'] = required(env, 'ANTHROPIC_API_KEY');
      headers['anthropic-version'] = '2023-06-01';
      return { url: 'https://api.anthropic.com/v1/messages', headers, body: { model, system: instructions, messages, max_tokens: 4096 } };
    case 'gemini':
      headers['x-goog-api-key'] = required(env, 'GEMINI_API_KEY');
      return {
        url: `https://generativelanguage.googleapis.com/v1beta/models/${encodeURIComponent(model)}:generateContent`,
        headers, body: { systemInstruction: { parts: [{ text: instructions }] }, contents: [{ role: 'user', parts: [{ text: task }] }] },
      };
    case 'openai-compatible': {
      const url = new URL(required(env, 'OPENAI_COMPATIBLE_BASE_URL'));
      const local = ['localhost', '127.0.0.1', '[::1]'].includes(url.hostname);
      if (url.username || url.password || url.search || url.hash || !(url.protocol === 'https:' || (url.protocol === 'http:' && local))) {
        throw new Error('Use an HTTPS endpoint or an HTTP loopback endpoint without embedded credentials, query or fragment.');
      }
      url.pathname = url.pathname.replace(/\/$/u, '') + '/chat/completions';
      if (env.OPENAI_COMPATIBLE_API_KEY) headers.Authorization = 'Bearer ' + env.OPENAI_COMPATIBLE_API_KEY;
      return { url: url.href, headers, body: { model, messages: [{ role: 'system', content: instructions }, ...messages] } };
    }
    default: throw new Error(usage);
  }
}

export async function runTextAgent({ provider, model, instructions, task }, env = process.env, send = fetch) {
  const scope = 'You have only the supplied text. You cannot run tools, inspect files, or save changes in this API call. For work that needs execution, return a proposal and label the checks pending. Report only actions or results present in the supplied evidence.';
  const { url, headers, body } = requestFor(provider, model, instructions + '\n\n' + scope, task, env);
  const response = await send(url, { method: 'POST', headers, body: JSON.stringify(body), redirect: 'error', signal: AbortSignal.timeout(120_000) });
  if (!response.ok) throw new Error(`${provider} request failed (HTTP ${response.status}).`);
  const data = await response.json();
  let parts;
  switch (provider) {
    case 'openai':
    case 'perplexity':
      if (data.status && data.status !== 'completed') throw new Error(`${provider} response was ${data.status}.`);
      parts = data.output?.filter(item => item.type === 'message').flatMap(item => item.content ?? []).filter(item => item.type === 'output_text');
      break;
    case 'anthropic':
      if (data.stop_reason === 'max_tokens') throw new Error('Anthropic response was truncated.');
      parts = data.content?.filter(item => item.type === 'text');
      break;
    case 'gemini': {
      const candidate = data.candidates?.[0];
      if (candidate?.finishReason && candidate.finishReason !== 'STOP') throw new Error(`Gemini response stopped: ${candidate.finishReason}`);
      parts = candidate?.content?.parts?.filter(part => !part.thought);
      break;
    }
    case 'openai-compatible': {
      const choice = data.choices?.[0];
      if (choice?.finish_reason === 'length') throw new Error('Chat response was truncated.');
      parts = [{ text: choice?.message?.content }];
      break;
    }
  }
  const answer = parts?.map(part => part.text).filter(value => typeof value === 'string').join('\n');
  if (!answer?.trim()) throw new Error(`${provider} returned no answer text.`);
  return answer;
}

if (process.argv[1] && import.meta.url === pathToFileURL(resolve(process.argv[1])).href) {
  try {
    const { values } = parseArgs({ options: { agent: { type: 'string' }, skill: { type: 'string' }, provider: { type: 'string' }, model: { type: 'string' }, help: { type: 'boolean' } } });
    if (values.help) console.log(usage);
    else {
      if (process.stdin.isTTY) throw new Error(usage);
      const instructions = await loadInstructions(values);
      console.log(await runTextAgent({ ...values, instructions, task: await text(process.stdin) }));
    }
  } catch (error) {
    console.error(error.code === 'ENOENT' ? 'Built package missing. Check the name and run npm run build.' : error.message);
    process.exitCode = 1;
  }
}
