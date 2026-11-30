# Agentic skills library: imported report and Drive library

Two imports, kept here as reference material:

- A shared Gemini report that proposes a library of 44 skills in 10 domains, built from seven notebooks.
- That library as files, downloaded from Google Drive.

None of the 44 proposals is an installable skill. They are not under the repository's `skills/` and have no registry entry. [Overlap with the catalog](composition.md) shows where they overlap with skills the catalog already has.

## Files

| Path | Contents |
| --- | --- |
| [report.md](report.md) | The whole Gemini report as Markdown, including its tables, code and figure captions. |
| [proposed-skills.json](proposed-skills.json) | The 44 skills the report proposes, as data: domain, name, triggers, autonomy and model tier, description, the frameworks each rests on, and the files each would bundle. |
| [figures/](figures/) | The two diagrams that the report page shows as images. |
| [composition.md](composition.md) | Where the proposals overlap with skills already in the catalog, and what each could still add. |
| [library/](library/) | The library from Drive: 44 skills, their reference guides, the root and CI files, and `skills-index.csv`. |

## What was removed before publishing

This repository is public, so four kinds of private reference were taken out of the text. The originals are unchanged in Drive and in Gemini.

- **Links to four private notebooks**, 78 links in all. The notebook's name stays, followed by "(private notebook, link removed)".
- **A Google Drive folder ID**, in six places in `report.md`, now `DRIVE_FOLDER_ID_REMOVED`. The report treats that folder as the upload target, but when checked on 30 November 2026 it was an unrelated personal folder. Its Option B command would have uploaded the library there.
- **The name of a small business** used as a reference case, and the figures from its public filings. It appeared in `report.md`, `proposed-skills.json` and one `SKILL.md`.
- **The link to the shared report.** Anyone holding it can read the unedited report.

Because of these edits, 35 of the 96 files under `library/` and `skills-index.csv` differ from the Drive copies. The other 61 are byte-identical.

Career history, salary ranges and notebook titles that the report drew from the source notebooks are still in the text.

## What is not here

The Drive folder holds 27 files. Twenty-two of them are binary and are not in this repository:

- Eleven archives. The main one is unpacked into `library/`. The ten per-domain archives hold 88 files, each byte-identical to a file in the main archive.
- Eleven Word documents: a playbook for each domain and a master plan. Six of them contain the references listed above.

A local copy of the raw download belongs in `drive/`, which `.gitignore` in this folder keeps out of the repository.

## The Gemini report

- Title: *Domain-Grouped Agentic Skills Library: Cross-Notebook Analysis, 44-Skill Specification, and Turnkey Google Drive Implementation*
- Captured: 30 November 2026

### How it was captured

The share page only fills in when a browser runs it. It was opened in a headless browser without signing in, and the rendered page was converted to Markdown.

Before the removals above, every word of the report text on the page was present in `report.md`. A word-by-word count found no losses apart from the site's own navigation text.

The page shows four figures in separate frames. Two are images and are saved in `figures/`. Two are interactive charts; `report.md` holds their labels and captions as text, not the drawings.

### What differs from the page

- **Citations are gone.** The page has 134 citation markers, but the shared page does not expose the sources they point to. No statement in `report.md` carries its source.
- **Three frontmatter blocks were repaired.** The page displays the frontmatter of each flagship skill as a heading, with indentation lost. Here each is a YAML block, and the keys under `metadata:` are indented again. That nesting follows the template in the report's own Colab script.
- **Heading levels are not a clean outline.** The report embeds an `AGENTS.md` and three `SKILL.md` examples that keep their own top-level headings.
- The characters `*`, `<`, `~` and the backtick are backslash-escaped in running text.

### What was checked

- The 44 skills in the ten domain tables agree with the skill list in the Colab script and with `library.yaml`: same names, order, domains, tiers, triggers and descriptions.
- The totals match what the report states: 10 domains and 44 skills; 18 heavy, 17 thinking and 9 workhorse; 31 at `L2-ANALYZE`, 11 at `L3-RECOMMEND` and 2 at `L4-CHANGE`.
- Every name is unique, lower-case and hyphenated. Every description starts with "Use when" and the longest is 197 characters. No trigger is used twice.
- No proposed name is the same as one of the 49 skills on `main`.

## The Drive library

Downloaded on 30 November 2026 from the Drive folder named "AI skills". All 27 files were fetched, 768,380 bytes in total, and each file's size matched Drive's listing.

- `library/skills/<domain>/<skill>/` holds 44 `SKILL.md` files, each with a `references/GUIDE.md`. Each `SKILL.md` is 38 to 50 lines, and all 44 follow the same six-section outline.
- Their frontmatter agrees with the report on every name, description, tier, trigger, domain and Drive folder.
- At the root are `AGENTS.md`, `SKILLS-INDEX.md`, `library.yaml`, `plan.md`, a pre-commit configuration and `_ci_and_deploy/`. `skills-index.csv` comes from the Drive folder's `_root/`, not from the archive.
- SkillSpector 2.13.6, run without its model pass, reported nothing on 42 of the 44 skills. It reported one finding each on `design-alter-curriculum` (AR2, high) and `run-rca-and-reflexion` (EA2, medium). Neither was changed.

`library/AGENTS.md` is the imported library's own root file. It is not guidance for this repository.

## What was not checked

- **The facts.** The report and the library are model-written. Their papers, benchmark figures, product versions, standards, dates and statistics were not verified. The report says parts of the notebooks could not be read, and it marks nine skills with `[U]` for material still to be filled in locally. Its rollout section says seven.
- **The code.** Nothing was run or reviewed: the report's Colab cell and `deploy_to_gdrive.py`, and the library's `validate_skills.py`, `setup.sh` and pre-commit configuration. `setup.sh` links all 44 skills into the agent skill folders of whoever runs it.
- **The validation claim.** The report says all 44 skills pass SkillEvaluator's first tier with no errors. SkillEvaluator was not run.
- **The token estimates.** They are the report's own.

## How it differs from this repository

- The library nests skills as `skills/<domain>/<skill>/`. This repository keeps a flat `skills/<name>/` and records the group in `category` in `registry/skills.json`.
- A skill here also needs `SOURCE.md`, `LICENSE.txt` and a registry entry with a version history. The library's skills have none of these.
- The library's frontmatter carries extra keys under `metadata`: `domain`, `drive_folder`, `autonomy_tier`, `model_tier`, `triggers` and `refusal_codes`.
- The repository's checks and CI scans cover the top-level `skills/` only, so they do not look at `library/`.
