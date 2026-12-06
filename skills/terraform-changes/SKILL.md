---
name: terraform-changes
description: "Prepare or review a Terraform infrastructure change and summarize its plan, including replacements, deletions and changes to permissions."
metadata:
  version: "1.1.0"
  author: "Leotus-Richard"
  tags: [workflow]
---

# Terraform changes

## Prerequisites

The target root module, environment/workspace, expected change, and Terraform tooling or an existing plan. Live state needs the intended backend and appropriate access.

## Instructions

1. Identify the root module, pinned CLI/providers, backend, workspace, variables, and module sources. Follow the project's approved modules and constraints. Resolve stack ownership before editing a resource shared with another IaC system.
2. Prepare the smallest change. Run terraform fmt -check -recursive and terraform validate using the project's normal initialization procedure. For standalone validation without a backend, terraform init -backend=false can initialize a disposable fixture. Record unavailable providers or modules.
3. For an authorized preview use terraform plan with the target workspace and inputs, or inspect a supplied plan. With -detailed-exitcode, 0 means no changes, 2 means a nonempty plan and 1 means an error. Review per-resource actions, especially delete/create replacements, identity, public access and data persistence. Treat saved plans as potentially sensitive.
4. Return the patch summary, environment, commands and results, resource actions and unresolved values. Report static checks separately if a live plan is unavailable. Deployment requires a separate request.

## Examples

A name change forces replacement of a storage resource. Call out the old and new addresses, the delete/create actions and the data implications before handing off the plan.

## Troubleshooting

| Symptom | Next step |
| --- | --- |
| Validation passed but the backend is inaccessible | Report the validation result and the missing preview access. |

## Left to a person

Some writing and some judgments belong to a person.

- Do not write a changelog or a comment on a pull request. They are written for people to understand the work, so refuse and leave them to the person.
- Emails and Teams chat messages are drafts only. Prepare the text and let the person send it.
- A work item can be written, but do not set or change its size (small, medium or large, or points such as 1, 3 or 7) or its impact (low, medium or high). A person sets those.
- Wiki documentation and comments in code are fine.

This does not otherwise change the output this skill defines.
