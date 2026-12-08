---
name: event-prep
description: "Prepare a webinar, meetup, or customer event with an event brief, registration page or RSVP specification, and invitation and reminder drafts. Use for event launch prep and optionally carry out expressly requested calendar or page publishing actions when supported."
metadata:
  version: "1.0.0"
  author: "Leotus-Richard"
  tags: [workflow]
---

# Event Prep

## Prerequisites

An event purpose, audience, and confirmed or proposed date and time zone. Collect the location or joining details and capacity if known. Calendar and publishing tools are optional.

## Instructions

1. Build an event brief with audience, purpose, owner, schedule, date and time zone, venue or joining instructions, and open decisions. Keep proposed details marked until confirmed. Check that the stated duration matches the agenda.
2. Draft the registration page and RSVP flow. Specify the minimum attendee fields, registration confirmation, capacity or waitlist behavior, and how cancellations or changed details are handled. Use the same attendee-facing details across the page, invite, and reminders.
3. Deliver the brief, registration materials, invitation draft and reminder draft. For a requested calendar action or deployment, use the indicated event, calendar, account and visibility. Preview where the request leaves a consequential field unresolved. Keep calendar invitations and announcement email text ready for the person who will send them.
4. When asked to publish, use a supported destination, confirm the result and test a registration only with a labeled test record if permitted. Track the resulting event or page ID for updates. After a partial failure, check what exists before retrying. Return the drafts and missing capability if publication or RSVP handling is unavailable.

## Examples

For a 45-minute webinar in America/Los_Angeles, the brief and invite show the same time, registration requirements, agenda and joining instructions. An unresolved capacity limit is flagged in the RSVP spec. The handoff identifies prerequisites for publication.

## Troubleshooting

| Symptom | Cause | Solution |
| --- | --- | --- |
| The calendar time and event page differ | A clock time was converted without its source time zone | Resolve against the chosen time zone and update every artifact |
| Registration exceeds capacity | The fallback case was omitted | Specify waitlist and confirmation behavior and verify the limit |
| A publish request timed out | The provider may have created the record | Look up the event or page before retrying and report the confirmed state |

## Left to a person

Some writing and some judgments belong to a person.

- Do not write a changelog or a comment on a pull request. They are written for people to understand the work, so refuse and leave them to the person.
- Emails and Teams chat messages are drafts only. Prepare the text and let the person send it.
- A work item can be written, but do not set or change its size (small, medium or large, or points such as 1, 3 or 7) or its impact (low, medium or high). A person sets those.
- Wiki documentation and comments in code are fine.

This does not otherwise change the output this skill defines.
