import { createHash } from 'node:crypto';
import { zipSync } from 'fflate';
import { collectSkillFiles, hashSkillFiles, readSkillFrontmatter } from './catalog.mjs';
import { BUNDLE_DIRECTORY } from './dependencies.mjs';

export const PERPLEXITY_LIMITS = Object.freeze({ maxFiles: 100, maxArchiveBytes: 20_000_000, maxUncompressedBytes: 20_000_000 });
export const ZIP_EPOCH = new Date(1980, 0, 1, 0, 0, 0);

export function digest(bytes) {
  return createHash('sha256').update(bytes).digest('hex');
}

export function deterministicZip(files) {
  const entries = Object.create(null);
  for (const file of [...files].sort((a, b) => a.path < b.path ? -1 : a.path > b.path ? 1 : 0)) {
    entries[file.path] = [new Uint8Array(file.bytes), { mtime: ZIP_EPOCH }];
  }
  return Buffer.from(zipSync(entries, { level: 9, mtime: ZIP_EPOCH }));
}

// An uploaded skill cannot install another, so the skills it requires travel inside its ZIP:
// each under required-skills/<name>/, with its SKILL.md renamed <name>.md so the archive keeps
// one entrypoint, and a generated section in the root SKILL.md saying where they are.
async function bundleRequiredSkills(files, main, requires) {
  const lines = [
    '', '## Bundled required skills', '',
    'This upload includes the skills this one requires, because an uploaded skill cannot install another. ' +
    'When the text names one of them and it is not installed, read its bundled copy:', '',
  ];
  for (const dependency of requires) {
    const entrypoint = `${dependency.name}.md`;
    for (const file of await collectSkillFiles(dependency.directory)) {
      if (file.path === entrypoint) throw new Error(`Cannot bundle ${dependency.name}: it already has a root ${entrypoint}`);
      if (file.path.endsWith('.md') && /\]\((?![a-z][a-z0-9+.-]*:)(?:[^)\s]*\/)?SKILL\.md(?:#[^)\s]*)?\)/iu.test(file.bytes.toString('utf8'))) {
        throw new Error(`Cannot bundle ${dependency.name}: ${file.path} links to SKILL.md, which is renamed in an upload ZIP`);
      }
      const path = file.path === 'SKILL.md' ? entrypoint : file.path;
      files.push({ path: `${BUNDLE_DIRECTORY}/${dependency.name}/${path}`, bytes: file.bytes });
    }
    lines.push(`- \`${dependency.name}\`: \`${BUNDLE_DIRECTORY}/${dependency.name}/${entrypoint}\``);
  }
  main.bytes = Buffer.from(`${main.bytes.toString('utf8').trimEnd()}\n${lines.join('\n')}\n`);
}

// `requires` lists { name, directory } for every skill this one needs, directly or not.
export async function createPerplexityArchive(skillDir, { limits = PERPLEXITY_LIMITS, requires = [] } = {}) {
  const files = (await collectSkillFiles(skillDir)).map(file => ({ path: file.path, bytes: file.bytes }));
  return createUploadArchive(files, skillDir, { limits, requires });
}

export async function createUploadArchive(files, source, { limits = PERPLEXITY_LIMITS, requires = [] } = {}) {
  const main = files.find(file => file.path === 'SKILL.md');
  if (!main) throw new Error(`Missing root SKILL.md: ${source}`);
  const metadata = readSkillFrontmatter(main.bytes.toString('utf8'), `${source}/SKILL.md`);
  if (requires.length) await bundleRequiredSkills(files, main, requires);
  const uncompressedBytes = files.reduce((total, file) => total + file.bytes.length, 0);
  if (files.length > limits.maxFiles) throw new Error(`Perplexity file limit exceeded for ${metadata.name}: ${files.length} > ${limits.maxFiles}`);
  if (uncompressedBytes > limits.maxUncompressedBytes) throw new Error(`Perplexity extracted size limit exceeded for ${metadata.name}`);
  const archive = deterministicZip(files);
  if (archive.length > limits.maxArchiveBytes) throw new Error(`Perplexity archive size limit exceeded for ${metadata.name}`);
  return {
    name: metadata.name,
    archive,
    receipt: {
      name: metadata.name,
      file: `${metadata.name}.zip`,
      sha256: digest(archive),
      archiveBytes: archive.length,
      uncompressedBytes,
      fileCount: files.length,
      requires: requires.map(dependency => dependency.name),
      contentSha256: hashSkillFiles(files),
      files: files.map(file => ({ path: file.path, bytes: file.bytes.length, sha256: digest(file.bytes) })),
    },
  };
}
