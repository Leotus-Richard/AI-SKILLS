import { lstat, readdir, writeFile } from 'node:fs/promises';
import { basename, join, resolve } from 'node:path';
import { pathToFileURL } from 'node:url';
import { createPerplexityArchive, deterministicZip, digest, PERPLEXITY_LIMITS } from './archives.mjs';
import { createAgentOutputs } from './build-agents.mjs';
export { createPerplexityArchive, ZIP_EPOCH, PERPLEXITY_LIMITS } from './archives.mjs';
import {
  createCatalog, ensureSafeOutputDirectory,
  outputMatches, parseToolArguments, renderCatalogMarkdown, serializeCatalog,
} from './catalog.mjs';
import { requiredClosure } from './dependencies.mjs';

export function renderCollectionReadme(count) {
  return [
    '# Perplexity skill collection', '',
    `This download contains ${count} separate skill ZIP files in perplexity/.`, '',
    'Extract this collection first, then upload each desired ZIP separately through Perplexity Computer: Plugins > Add custom > Upload plugin or skill.', '',
    'This collection ZIP is a transport bundle, not a single uploadable skill: it intentionally has no root SKILL.md. Each nested skill ZIP has its own root SKILL.md and local support files. A skill that requires other skills carries them under required-skills/, so no sibling ZIP needs uploading with it.', '',
    'manifest.json records SHA-256 checksums for the individual ZIP files and every source file. catalog.json and CATALOG.md describe the skills. The source repository is the canonical editable copy.', '',
  ].join('\n');
}

async function inspectExistingOutputs(repoRoot, relativeDirectory, expectedNames) {
  const directory = join(repoRoot, relativeDirectory);
  try {
    const info = await lstat(directory);
    if (info.isSymbolicLink() || !info.isDirectory()) throw new Error(`Build output must be a regular directory: ${directory}`);
    for (const name of await readdir(directory)) {
      const path = join(directory, name);
      const entry = await lstat(path);
      if (entry.isSymbolicLink() || !entry.isFile()) throw new Error(`Unexpected build output entry: ${path}`);
      if (!expectedNames.has(name)) {
        throw new Error(`Unexpected or stale build output: ${relativeDirectory}/${name}. Reconcile this file explicitly; the build does not delete it.`);
      }
    }
  } catch (error) {
    if (error.code !== 'ENOENT') throw error;
  }
}

export async function buildPerplexity(repoRoot, { check = false, collection = true } = {}) {
  const root = resolve(repoRoot);
  const catalog = await createCatalog(root);
  const agentOutputs = await createAgentOutputs(root, catalog);
  const expected = new Set(['manifest.json', ...catalog.skills.map(skill => `${skill.name}.zip`)]);
  // Verify ancestor directories before inspecting or creating generated files.
  // Check mode never creates directories or files.
  for (const directory of ['dist', 'dist/perplexity']) {
    try {
      const info = await lstat(join(root, directory));
      if (info.isSymbolicLink() || !info.isDirectory()) throw new Error(`Unsafe build directory: ${directory}`);
    } catch (error) {
      if (error.code !== 'ENOENT') throw error;
    }
  }
  try {
    const allowed = new Set(['perplexity', 'SHA256SUMS', ...(agentOutputs.length ? ['agents'] : []), ...(collection ? ['ai-skills-perplexity-collection.zip'] : [])]);
    for (const name of await readdir(join(root, 'dist'))) {
      if (!allowed.has(name)) throw new Error(`Unexpected or stale build output: dist/${name}. Reconcile this file explicitly; the build does not delete it.`);
    }
  } catch (error) {
    if (error.code !== 'ENOENT') throw error;
  }
  await inspectExistingOutputs(root, 'dist/perplexity', expected);
  if (agentOutputs.length) {
    await inspectExistingOutputs(root, 'dist/agents', new Set(agentOutputs.map(file => basename(file.path))));
  }
  const artifacts = [];
  const outputs = [];
  for (const skill of catalog.skills) {
    const requires = requiredClosure(catalog.skills, skill.name).map(name => ({ name, directory: join(root, 'skills', name) }));
    const built = await createPerplexityArchive(join(root, skill.path), { requires });
    artifacts.push(built.receipt);
    outputs.push({ path: `dist/perplexity/${built.receipt.file}`, bytes: built.archive });
  }
  const manifest = {
    schemaVersion: 1,
    format: 'perplexity-skill-zip',
    packagingVersion: 2,
    zipTimestamp: '1980-01-01T00:00:00-local',
    limits: PERPLEXITY_LIMITS,
    artifacts,
  };
  const manifestBytes = Buffer.from(`${JSON.stringify(manifest, null, 2)}\n`);
  outputs.push({ path: 'dist/perplexity/manifest.json', bytes: manifestBytes });
  if (collection) {
    const collectionFiles = artifacts.map((artifact, i) => ({ path: `perplexity/${artifact.file}`, bytes: outputs[i].bytes }));
    collectionFiles.push(
      { path: 'README.md', bytes: Buffer.from(renderCollectionReadme(artifacts.length)) },
      { path: 'manifest.json', bytes: manifestBytes },
      { path: 'catalog.json', bytes: Buffer.from(serializeCatalog(catalog)) },
      { path: 'CATALOG.md', bytes: Buffer.from(renderCatalogMarkdown(catalog, { linkMode: 'archive' })) },
    );
    outputs.push({ path: 'dist/ai-skills-perplexity-collection.zip', bytes: deterministicZip(collectionFiles) });
  }
  outputs.push(...agentOutputs);
  const releaseNames = outputs.map(output => basename(output.path));
  if (new Set(releaseNames).size !== releaseNames.length) throw new Error('Release artifact basenames must be unique');
  const checksumText = [...outputs]
    .sort((a, b) => basename(a.path) < basename(b.path) ? -1 : basename(a.path) > basename(b.path) ? 1 : 0)
    .map(output => `${digest(output.bytes)}  ${basename(output.path)}`)
    .join('\n') + '\n';
  // Basenames match flattened GitHub release downloads; the checksum file excludes itself.
  outputs.push({ path: 'dist/SHA256SUMS', bytes: Buffer.from(checksumText) });
  const changed = [];
  // Inspect every target before writing any; a symlink or stale file never causes partial replacement.
  for (const output of outputs) {
    if (!(await outputMatches(join(root, output.path), output.bytes))) changed.push(output.path);
  }
  if (check && changed.length) throw new Error(`Build drift: ${changed.join(', ')}. Run npm run build.`);
  if (!check) {
    await ensureSafeOutputDirectory(root, 'dist/perplexity');
    if (agentOutputs.length) await ensureSafeOutputDirectory(root, 'dist/agents');
    for (const output of outputs) {
      if (changed.includes(output.path)) await writeFile(join(root, output.path), output.bytes);
    }
  }
  return { catalog, manifest, changed, agentPackageCount: agentOutputs.length, collectionPath: collection ? 'dist/ai-skills-perplexity-collection.zip' : null };
}

if (process.argv[1] && import.meta.url === pathToFileURL(resolve(process.argv[1])).href) {
  try {
    const options = parseToolArguments(process.argv.slice(2));
    const { validateRepository } = await import('./validate.mjs');
    await validateRepository(options.root);
    const result = await buildPerplexity(options.root, options);
    console.log(`Packages ${options.check ? 'verified' : 'built'}: ${result.manifest.artifacts.length} skills and ${result.agentPackageCount} agent archives.`);
  } catch (error) {
    console.error(error.message);
    process.exitCode = 1;
  }
}
