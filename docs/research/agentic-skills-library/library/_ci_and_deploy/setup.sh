#!/usr/bin/env bash
set -euo pipefail

# Symlinks all 44 domain-grouped skills into cross-client ~/.agents/skills and ~/.claude/skills
REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SKILLS_ROOT="${REPO_ROOT}/skills"

mkdir -p "${HOME}/.agents/skills" "${HOME}/.claude/skills"

count=0
for skill_dir in "${SKILLS_ROOT}"/*/*; do
  [ -d "${skill_dir}" ] || continue
  [ -f "${skill_dir}/SKILL.md" ] || continue
  skill_name="$(basename "${skill_dir}")"
  abs_dir="$(cd "${skill_dir}" && pwd)"
  ln -sfn "${abs_dir}" "${HOME}/.agents/skills/${skill_name}"
  ln -sfn "${abs_dir}" "${HOME}/.claude/skills/${skill_name}"
  count=$((count + 1))
done

echo "Linked ${count} agentic skills into ~/.agents/skills/ and ~/.claude/skills/."
