# Source

Adapted from `agent-library/.agents/skills/ci-failure-triage/` in the user-supplied archive `agent-skills-library.zip`, SHA-256 `78ad310c7cd24f4a578285fd2bf2b64d315014975a236f1836cd84b437b3a712`. The supplied version 1.0.0 declares Apache-2.0. The archive supplies the JSON schema. The local operating instructions and example were rewritten for a portable evidence-to-report workflow. The source refers to a failure-pattern reference it does not include. The local instructions define the example classes directly.

The local extractor replaces the archive helper’s full-file read and raw matched lines with bounded head/tail reads and fixed diagnostic classes. No message text is emitted.

The bundled license is Apache-2.0. Model performance has not been measured.

Provider-specific evidence paths follow the official [GitHub Actions workflow log guide](https://docs.github.com/en/actions/how-tos/monitor-workflows/use-workflow-run-logs), [GitLab job log guide](https://docs.gitlab.com/ci/jobs/job_logs/), and [Azure Pipelines log guide](https://learn.microsoft.com/en-us/azure/devops/pipelines/troubleshooting/review-logs?view=azure-devops). The scoped keys and offline queue fallback are local additions.
