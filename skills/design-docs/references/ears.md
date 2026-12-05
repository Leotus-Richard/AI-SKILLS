# From confirmed decisions to testable requirements

Use EARS (Easy Approach to Requirements Syntax) when the requester wants explicit requirements. Give each requirement a unique `REQ-<digits>` identifier. Give it one acceptance criterion with an observable result. Keep unresolved choices in the spec's open questions.

| Form | Requirement statement |
| --- | --- |
| Ubiquitous | The system shall respond. |
| Event | When an event occurs, the system shall respond. |
| State | While a condition holds, the system shall respond. |
| Option | Where an option is enabled, the system shall respond. |
| Unwanted behavior | If a failure occurs, then the system shall respond. |
| Combined | While a condition holds, when an event occurs, the system shall respond. |

## Check a product spec

Use the two headings and table columns in the example below. With Python 3 available, run `python3 scripts/lint_ears.py path/to/spec.md` from the skill directory. It checks requirement syntax, unique IDs and one-to-one mapping. Reviewers still judge whether the criterion measures the intended behavior. The checker returns JSON and exits with status 1 for findings or 2 for unreadable input.

## Worked handoff

The requester confirmed one retry ten minutes after an invoice failure and manual review after a second failure. The product spec records those two outcomes.

### Requirements

| ID | Requirement |
| --- | --- |
| REQ-01 | When an invoice first fails, the billing service shall schedule one retry in ten minutes. |
| REQ-02 | If the retry fails, then the billing service shall route the invoice to manual review. |

### Acceptance criteria

| ID | Acceptance criterion |
| --- | --- |
| REQ-01 | With a test clock at 09:00, the first failure creates exactly one retry due at 09:10. |
| REQ-02 | When that retry fails, the invoice appears in the manual-review queue with no pending retry. |

The technical design references those IDs when describing timer ownership, duplicate delivery, and the transition to manual review. Keep storage and queue choices open until there is evidence for a design decision. A reviewer should be able to follow each agreed behavior into its test.
