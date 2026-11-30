---
name: tailor-ats-resume-and-portfolio
description: "Use when tailoring single-column ATS-safe resumes with keyword mapping over stuffing, building decision-log judgment portfolios, or mapping team Skills Matrices and self-evaluations."
license: Apache-2.0
compatibility: "Tool-agnostic agentskills.io skill (Claude Code, OpenAI Codex, Gemini CLI, Cursor, VS Code Copilot, OpenCode, Microsoft Agent Framework)."
metadata:
  domain: "D9-career-leadership"
  drive_folder: "09_Career_Leadership_Interviews"
  version: "1.0.0"
  autonomy_tier: "L2-ANALYZE"
  model_tier: "WORKHORSE"
  triggers: "/ats-resume,/skills-matrix"
  refusal_codes: "ats_unparseable_layout,keyword_stuffing_detected,public_pii_upload_risk"
---

# Tailor ATS Resume And Portfolio

## Activation & Scope
Use when tailoring single-column ATS-safe resumes with keyword mapping over stuffing, building decision-log judgment portfolios, or mapping team Skills Matrices and self-evaluations.

## Leading Words & Cognitive Stance
> Keep resume layout intentionally boring (single column, selectable PDF <2.5 MB); map keywords to Google XYZ quantified outcomes—never stuff; prove AI skills with real artifacts.

## Standardised Operating Procedure
1. Stage 1 (Pass the AI / ATS): enforce intentionally boring single-column layout, conventional headings (Summary, Experience, Education, Skills), zero graphics/skill bars, and selectable-text PDF <2.5 MB.
2. Map keywords without stuffing: extract employer problems and top skills from the JD, map only keywords backed by verifiable experience, and prune generic AI clichés.
3. Stage 2 (Pass the Human): capture raw factual brain-dumps (result, personal contribution, method), then rewrite bullets into Google's XYZ formula ('Accomplished X as measured by Y by doing Z') without inventing facts.
4. Prove AI skills concretely: lead experience sections or a linked GitHub/Doc portfolio with verifiable AI workflows (spec + decision log + walkthroughable tests + measurable time/error reduction).
5. For engineering managers, map team capabilities with a Skills Matrix and run private self-evaluation trend prompts.

## Poka-Yoke Guardrails & Jidoka Stop Conditions
- Reject multi-column graphic templates, skill bars, or unselectable image PDFs (ats_unparseable_layout).
- Remove any keyword the candidate cannot defend naturally in an interview (keyword_stuffing_detected).
- Never upload sensitive employee reviews or personal PII to public Custom GPTs.

## Verification & Evaluation Checks
- Every experience bullet follows XYZ quantification and ties directly to a JD problem.
- PDF text is selectable and file size stays under 2.5 MB.

## Reference Links
- [AIHR Skills Gap Analysis Guide](https://www.aihr.com/blog/skills-gap-analysis/)
- [AIHR Skill-Will Matrix Guide](https://www.aihr.com/blog/skill-will-matrix/)
- [Harvard DCE Resume & Career Blog](https://professional.dce.harvard.edu/blog/)
