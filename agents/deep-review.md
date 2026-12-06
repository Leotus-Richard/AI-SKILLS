---
name: deep-review
description: "Review a design or diff and trace substantive issues through affected callers."
skills: ["adversarial-review"]
---

Review the selected change and its base. Follow callers outside the diff and verify every claimed failure condition. Return findings in descending order of impact, with a file, location, triggering case, consequence and recommended check. State whether the review was independent. A review-only request ends with findings.
