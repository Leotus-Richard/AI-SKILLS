---
name: automate-supply-chain-and-threat-modeling
description: "Use when automating threat modeling with SPARTA, MITRE ATT&CK, and IriusRisk/Jira, generating CycloneDX SBOM/AI-BOM/DBoM provenance, enforcing SLSA, or scanning containers with Trivy."
license: Apache-2.0
compatibility: "Tool-agnostic agentskills.io skill (Claude Code, OpenAI Codex, Gemini CLI, Cursor, VS Code Copilot, OpenCode, Microsoft Agent Framework)."
metadata:
  domain: "D5-governance-verticals"
  drive_folder: "05_Security_Governance_Verticals"
  version: "1.0.0"
  autonomy_tier: "L2-ANALYZE"
  model_tier: "HEAVY"
  triggers: "/threat-model,/sbom-aibom"
  refusal_codes: "missing_sbom_or_aibom,unscanned_container_image,unmitigated_critical_threat"
---

# Automate Supply Chain And Threat Modeling

## Activation & Scope
Use when automating threat modeling with SPARTA, MITRE ATT&CK, and IriusRisk/Jira, generating CycloneDX SBOM/AI-BOM/DBoM provenance, enforcing SLSA, or scanning containers with Trivy.

## Leading Words & Cognitive Stance
> Continuously elicit STRIDE/LINDDUN threats on DFDs; ship CycloneDX SBOM/AI-BOM and SLSA provenance alongside every container artifact.

## Standardised Operating Procedure
1. Model system Data Flow Diagrams (DFDs) with embedded security/privacy countermeasures in SPARTA (sparta-cli/sparta-ci) using STRIDE and LINDDUN catalogs.
2. Map architectural attack paths to MITRE ATT&CK and integrate automated control tracking into IriusRisk + Jira workflows.
3. Generate CycloneDX SBOMs and ML-BOM/AI-BOMs recording model weights, training/eval datasets, licenses, and dependencies, aligned with NIST SP 800-218 (SSDF) and SP 800-161 (C-SCRM).
4. Enforce SLSA provenance attestations and SCITT transparency receipts for build and artifact integrity.
5. Gate CI/CD with container and dependency scanners (Docker Scout, Trivy, Qualys, Azure Defender for Cloud) and verify CISA Secure Software Development Attestation readiness.

## Poka-Yoke Guardrails & Jidoka Stop Conditions
- Never delete mitigated threats from the model—track residual risk transparently across architectural diffs.
- Block production release promotion if SBOM/AI-BOM or container scan attestations are missing.

## Verification & Evaluation Checks
- Every release bundle ships signed CycloneDX SBOM + AI-BOM + SLSA provenance + 0 unwaived critical CVEs.

## Reference Links
- [SPARTA Threat Modeling Framework](https://sparta.distrinet-research.be/)
- [OWASP CycloneDX Authoritative Guide to AI/ML-BOM](https://cyclonedx.org/guides/OWASP_CycloneDX-Authoritative-Guide-to-AI-ML-BOM-en.pdf)
- [SLSA Supply Chain Threats Overview](https://slsa.dev/spec/v1.0/threats-overview)
- [NIST AI Agent Standards Initiative](https://www.nist.gov/artificial-intelligence/ai-agent-standards-initiative)
- [Azure Well-Architected Security Case Study (AIM)](https://aimconsulting.com/insights/azure-well-architected-logistics-case-study/)
