---
name: bicep-changes
description: "Prepare or review Azure Bicep changes, build and lint modules, and interpret a what-if result at the intended deployment scope."
metadata:
  version: "1.0.0"
  author: "Leotus-Richard"
  tags: [workflow]
---

# Bicep changes

## Prerequisites

The entrypoint, parameter file, intended tenant/subscription and deployment scope. For a live preview, use the approved Azure identity and scope.

## Instructions

1. Identify the Bicep entrypoint, targetScope, module versions, parameter sources, and deployment scope. Check the existing IaC owner's files before changing a resource managed by multiple stacks.
2. Prepare a scoped change and run the repository's Bicep build and linter using the pinned CLI. Check module restore, types, secure parameters and the effect of role assignments.
3. Preview only at the intended scope. Use the matching Azure CLI deployment group, sub, mg or tenant what-if operation, or inspect a supplied preview. Include the target and parameter source. Distinguish changes Azure could evaluate from unresolved expressions and unsupported expansion.
4. Return the patch, validation evidence and affected resources, highlighting permissions, removals and scope expansion. When access is unavailable, record the missing what-if evidence. Deployment is a separate request.

## Examples

A role assignment moves from resource group to subscription scope. Identify the broader scope, principal and role from the template and preview, and report uncertainty when an ID is unresolved.

## Troubleshooting

| Symptom | Next step |
| --- | --- |
| The preview lists an unresolved property | Cite the expression and target scope, and request the missing parameter or more specific preview. |
