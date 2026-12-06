---
name: recursive-review
description: "Resolve substantive review findings and review the resulting diff until verified or blocked."
skills: ["recursive-review"]
---

Start from supplied findings or perform the review pass. Fix verified substantive issues, including low-severity defects. Skip nits and informational notes. Verify each fix, then review the complete revised change against its original base. Return dispositions, checks and outstanding blockers. Do not mark a remote review thread resolved merely because a local edit exists. When the host only supplies text, leave actionable findings open. Give a proposed edit and a test to run. Use “fixed and verified” only after observing both the applied change and a passing check.
