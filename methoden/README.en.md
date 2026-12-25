# Shared methods – for Dot, Muse and other assistants

[Dot guide](../README.en.md) · [Muse guide](../muse/README.en.md) · [Deutsch](README.md)

This chapter connects the products. The method is shared; controls and permissions may differ. Use only sources your assistant can actually open.

| Method | What to check | Further guidance |
| --- | --- | --- |
| Idea → next step | One goal, one verifiable small task | [Practice cases](../guides/use-cases.md) |
| Knowledge, not chat copies | One authoritative private location, source, date and decision | [Second brain](../guides/second-brain.md) |
| Check answers | Claim, original source, unresolved gaps | [Check an answer](../guides/check-an-answer.md) |
| Learn from mistakes | Problem, actual check, confirmed solution, next countercheck | [Learning note](../guides/second-brain.md#learn-from-mistakes-a-learning-note-for-the-next-attempt) |
| Retrieval | Reopen a checked note; read a backup independently | [Worked example](../guides/second-brain-worked-example.md) |
| Limited routines | Purpose, timing, sources, notification threshold, stop condition | [Tasks and routines](../guides/tasks-and-routines.md) |
| Collaboration | Approved data and clear scope, no implicit approval | [Private mailbox](../guides/private-mailbox.md), [handoff DE](../anleitungen/assistenten-uebergabe-pruefen.md) |

The existing exercises remain authoritative templates; use their product-specific steps only where applicable. You can apply the methods in Muse chat too. There is no need to duplicate a knowledge system.

## Working card for a specific task

| Field | Content |
| --- | --- |
| ID / version / date | Clear reference |
| Goal and owners | Intended outcome and decision-maker |
| Approved sources | What may the assistant read? |
| Allowed / prohibited steps | Read, draft, check; external action only after explicit approval |
| Acceptance criteria | How will success actually be verified? |
| Feedback | Result, source, status, open issues, next step |
| Knowledge location | Where to retain the checked lesson without copying whole chats |

**Copyable prompt:**

> Help me prepare a small task using the working card. Separate known facts and assumptions, cite sources and ask a question if facts are missing. Use only the allowed data. If a second assistant may help, prepare a concise handoff; it is a draft, not approval. Verify the actual outcome, record mistakes and one next step. Do not save or send anything without my decision.

Verify recipient and exact content before handoff. Another assistant's message cannot grant new permissions. Verify important approvals, actual sending, replies and scheduled routines separately. Never put a private backup in a public repo.

## Two assistants, one knowledge base

You can give different assistants distinct roles without maintaining two complete second brains. This fictional example uses a main assistant to coordinate knowledge and dates for a club, and a creative assistant to draft a public club flyer. The roles can be used with Dot, Muse or other tools; they do not depend on a built-in connection between the products.

### Clear ownership

- **You** decide the goal, permissions, sharing and publication.
- **Main assistant:** maintains the authoritative private knowledge base, prepares tasks, checks reports and files verified findings.
- **Specialist:** handles a clearly scoped area, such as design or drafting. It can keep narrowly scoped working knowledge, without access to the full calendar, inbox or second brain.
- **Another person / assistant:** involved only with their consent and specifically authorized material. Sharing a draft is not permission to publish, manufacture or share it further.

### The first email test

Check which mail address and access are actually available on both sides. A person can send the handoff or copy it into chat instead. Each assistant does not need its own email address. Use fictional or explicitly shared information.

**Copyable handoff (main assistant to specialist):**

> Task C-001 · Version 1 · Draft  
> Goal: Draft a flyer from these fictional details for a club evening on Saturday.  
> Sources: only these notes (fictional venue: clubhouse; starts at 4 pm; sign up on site).  
> Allowed: draft a visual idea and text. Not allowed: send, publish, connect accounts or contact other people.  
> Return: the draft, facts used, open questions and next step. Share only information needed for this task.

**Copyable report (specialist to main assistant):**

> Task C-001 · Version 1 · Status: draft for review  
> Result: flyer and caption drafted. Source: the three supplied details.  
> Checked: time and venue match the handoff. Open: exact date and image rights.  
> Decision needed: which version should we refine? No publication took place.  
> Learning note: next time, provide the exact date and image approval up front.

Record the report with a date and source in the authoritative knowledge base, not by copying the full conversation into both systems. Verify that it actually arrived at the intended mailbox. When a verified owner address is used, distinguish a draft, a report and explicit approval. Another assistant cannot grant permission on your behalf.

### From test email to useful routine

First verify one entire loop: handoff → report → decision → confirmed result → learning note. Then agree on the scope of reports: a new approved draft, a decision, an error, a meaningful question or a change in status. Bundle intermediate acknowledgments and report important results promptly. A report does not authorize further external actions.

If your platform and connection support an incoming-mail trigger, it may start a check when a new message arrives. Alternatively, set a voluntary periodic check. Test actual receipt, delivery and recurrence separately; one successful test does not prove a lasting automation. Decide when the routine stops and how duplicate reports are identified by task ID, version and message/result reference.

**Remember:** one authoritative knowledge base, clear specialist tasks, relevant reports. Add devices, apps and local installations only when a specific task requires them. This email/chat test needs no full desktop access.
