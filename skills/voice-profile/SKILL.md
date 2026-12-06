---
name: voice-profile
description: "Captures and applies the user's personal communication style (tone, mannerisms, phrasing, greetings, formality) so drafted emails, updates, and messages sound like them, not like an AI. Use when asked to analyze tone or writing style, 'write like me' or 'sound like me', to match the user's style, or whenever drafting outbound communication (email, status update, chat message) on the user's behalf."
metadata:
  version: "1.2.0"
  author: "Leotus-Richard"
  tags: [workflow]
---

# Voice Profile

Purpose: everything drafted on the user's behalf should read as if they wrote
it. The style lives in one file, `voice-profile.md`. If it exists, apply it.
If it doesn't, offer to build it with the steps below. Don't draft "in your
voice" from imagination.

## Instructions

1. Find the profile (next section). When there is none, offer to build it from real samples.
2. Use the profile for every draft written on the user's behalf.
3. Update it from the user's edits, with a dated note.

## Where the profile lives

The profile is personal data. Keep it in a per-user location outside any
shared repository, and never inside this skill's folder, so that updating the
skill cannot overwrite it and it is never shipped to someone else.

Find it in this order:

1. A path the user gives, or one the project's or the user's agent
   instructions name.
2. The per-user data folder the host provides for agents, when it has one. A
   profile made by the Chief of Staff plugin is `voice-profile.md` in the
   `chief-of-staff` folder of the Claude Code user directory. Use it when it
   is there.
3. Ask the user once where it is, or where to create it.

When the environment keeps no files between sessions, return the profile
text in the reply for the user to save, and ask them to supply it next time.
Report the real saved location only after a write succeeded.

## Building the profile

1. **Collect 10–20 real samples**, recent and varied by audience: sent emails
   (with explicit permission if reading a mailbox), chat messages, docs, pull
   request descriptions. Include at least one of each: routine message,
   difficult message (bad news or disagreement), and upward communication.
   Samples the user pastes are enough. A mailbox or chat tool is optional.
2. **Analyze along these dimensions.** Cite actual phrases from the samples
   as evidence; don't generalize from vibes:
   - Greetings and sign-offs (per audience: manager, peer, external)
   - Sentence length and rhythm; paragraph or bullet habits; TL;DR usage
   - Formality register, and how it shifts by audience
   - Directness: hedged ("might be worth considering") or assertive ("we should")
   - Warmth markers: thanks, acknowledgments, exclamation points, emoji
   - Signature phrases and vocabulary; words they never use
   - Punctuation quirks (dashes, ellipses, parentheticals)
   - How they deliver bad news, disagree, praise, and ask for things
3. **Write `voice-profile.md`** with:
   - A 3-sentence summary of the voice
   - Do and Don't lists with example phrases lifted from real samples
   - Per-audience deltas (manager, peer, external)
   - 2–3 before/after rewrites: a generic sentence, then the same in their voice
4. **Date it.** Style drifts; note when it was built and from what corpus.

For a team or service account, the "voice" is the team's agreed tone. Collect
samples of messages the team considers on-brand.

## Applying the profile

- Read `voice-profile.md` before drafting any outbound text (emails, updates,
  chat). Match register to the stated audience.
- Don't caricature: apply the profile's restraint too. If their style is
  plain, resist decorating. One signature phrase per message, not five.
- When you deviate deliberately (for example a legally sensitive line), say so.
- When there is no profile and the user does not want to build one now,
  draft in plain, neutral prose and say that no profile was applied.

## Recalibrating

The user's edits are ground truth. When they revise a draft you produced,
diff it: what did they cut, soften, sharpen, or rephrase? Fold consistent
patterns back into `voice-profile.md` with a dated note. Three corrections of
the same kind make a rule, not a coincidence. Add to the file; do not
silently overwrite earlier notes.

## Privacy

The profile stores *style patterns and example phrasings*, never the content
of private communications. Read mailboxes or chats only with explicit
consent, and only the user's own sent messages. Do not copy names, figures or
confidential details from a sample into the profile: replace them with a
placeholder and keep the phrasing. This skill drafts and analyzes. It sends
nothing.

## Examples

Request: "Here are twelve emails I sent last month. Learn how I write, then
redo this status note so it sounds like me."

Expected result: a `voice-profile.md` with a three-sentence summary, Do and
Don't lists whose phrases are quoted from the twelve samples, the
per-audience differences the samples show, two or three before/after
rewrites, and the date and corpus. Then the status note, rewritten with the
profile and matched to its audience. The reply says where the profile was
saved, or returns it for the user to save. A dimension the samples do not
cover, such as how the user writes to external clients, is listed as not yet
known instead of guessed.

## Check before finishing

- Every Do and Don't entry quotes a phrase from a real sample.
- The profile carries its build date and what it was built from.
- No private content from the samples is in the profile beyond short example
  phrasings.
- A draft says which profile was applied, or that none was.
- Nothing was read from a mailbox or chat without the user's consent, and
  nothing was sent.

## Using this with other skills

This skill requires no other skill and names none. Other skills that draft
on the user's behalf may require this one for the voice.

## Prerequisites

- To build a profile: 10 to 20 real samples of the user's writing.
- A per-user location outside any shared repository to keep the profile, or the reply when nothing persists between sessions.
- The user's explicit consent before a mailbox or a chat is read.

## Limitations

- A profile from a few samples is thin. Say how many samples it rests on and
  which audiences are missing.
- Style is not substance. The profile changes how a message sounds, not
  whether its claims are true.

## Troubleshooting

| Symptom | Cause | Solution |
| --- | --- | --- |
| No profile is found | None was built, or it is kept somewhere else | Ask once where it is, or offer to build one. Draft in neutral prose until then |
| Drafts read like a caricature | Signature phrases are overused | Use one signature phrase per message, and apply the profile's restraint too |
| The profile misses an audience | No sample covered it | List that audience as not yet known and ask for samples |
| The user keeps making the same edit | The profile is out of date | Fold the pattern into the profile with a dated note |
| The profile cannot be saved | There is no write tool, or nothing persists | Return the profile text in the reply for the user to save |

## Left to a person

Some writing and some judgments belong to a person.

- Do not write a changelog or a comment on a pull request. They are written for people to understand the work, so refuse and leave them to the person.
- Emails and Teams chat messages are drafts only. Prepare the text and let the person send it.
- A work item can be written, but do not set or change its size (small, medium or large, or points such as 1, 3 or 7) or its impact (low, medium or high). A person sets those.
- Wiki documentation and comments in code are fine.

This does not otherwise change the output this skill defines.
