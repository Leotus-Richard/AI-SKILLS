---
name: math-in-markdown
description: "Format mathematical expressions for the chosen Markdown/chat renderer while preserving formula semantics. Use for inline/display math and literal LaTeX examples; not full TeX documents, package compilation or a guarantee of every host's rendering support."
metadata:
  version: "3.1.0"
  author: "Leotus-Richard"
  tags: [design-and-formatting]
---

# LaTeX Response Formatting

## Prerequisites

- The output destination and its math renderer, when known.
- The expression to format.
- Nothing to install. Full TeX compilation is outside this skill.

## Instructions

1. Identify the actual output destination. When a specific renderer's conventions matter, such as KaTeX in the GitHub Copilot app, check that renderer's documentation.
2. Follow the active host/user's delimiter rules. For this toolkit's default chat output use `\( ... \)` inline and `\[ ... \]` for display math, with display delimiters on their own lines. Do not assume Copilot, GitHub and every app/CLI use identical math rendering.
3. Preserve the expression's meaning, symbols, units and signs. Convert formatting only; do not silently simplify, correct numerical claims or alter code, citations, identifiers or shell/currency strings.
4. Keep renderable math outside ordinary code fences/inline code. Use code formatting only for literal source examples. Separate adjacent inline expressions and use `\text{...}` for prose within an expression.
5. Use only the target renderer's supported subset. Package imports, preambles and full TeX compilation are not part of this response-formatting skill. If unsupported syntax or destination ambiguity materially affects output, state the limitation or ask rather than asserting rendering success.
6. Check the written delimiters and source text. Claim an actual render check only if performed on the intended host. When editing a local work artifact, preserve its existing approved format unless the user requests conversion.

## Default output

The requested content with correctly scoped math formatting and unchanged semantics. No persistent app preference, automatic publication or invented compatibility claims.

## Examples

Request: "Give me the quadratic formula inline and the Gaussian integral as a display equation." The reply goes to this toolkit's default chat output.

Expected result: the first is written inline as `\( x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a} \)`. The second is display math, with `\[` and `\]` each on its own line around `\int_{-\infty}^{\infty} e^{-x^2} \, dx = \sqrt{\pi}`. In the reply neither sits inside a code fence; they are shown as code here only because this is a literal source example. Symbols and signs are unchanged, and the reply does not say the math rendered unless that was checked on the host.

## Troubleshooting

| Symptom | Cause | Solution |
| --- | --- | --- |
| Math shows as raw source | The delimiters do not match the destination's renderer | Use the delimiters the host or the user specifies |
| A command does not render | The renderer supports a subset of LaTeX | Use the supported subset, or state the limitation |
| Currency or shell text turned into math | A dollar sign was read as a delimiter | Leave currency, shell and code strings as they are |
| The math sits in a code block and is not rendered | It was fenced as code | Keep renderable math outside code fences and inline code |

## Reference and provenance

This hub was written for Engineering Toolkit v1.3 as a portable adaptation of a LaTeX formatting skill bundled with the GitHub Copilot app. That original is not redistributed here. The repository owner contributed this hub under Apache-2.0; see `LICENSE.txt`.

## Left to a person

Some writing and some judgments belong to a person.

- Do not write a changelog or a comment on a pull request. They are written for people to understand the work, so refuse and leave them to the person.
- Emails and Teams chat messages are drafts only. Prepare the text and let the person send it.
- A work item can be written, but do not set or change its size (small, medium or large, or points such as 1, 3 or 7) or its impact (low, medium or high). A person sets those.
- Wiki documentation and comments in code are fine.

This does not otherwise change the output this skill defines.
