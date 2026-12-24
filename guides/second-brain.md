# A small second brain for your Dot

[Guide](../README.en.md) · [Deutsch](../anleitungen/second-brain.md)

A second brain here simply means keeping a current working record, not collecting every chat. Start with one project page or [START.md](../templates/START.md). Three areas are enough as you grow: **Inbox** for unprocessed notes, **Projects** for current work, and **Knowledge** for reusable material. Keep each item in one place and link to it from elsewhere.

Use an accessible project page in ChatGPT or save Markdown in a folder yourself. A local folder, your Dot and your phone don't automatically share access. Verify that your Dot can open the right page on the device you plan to use, or explicitly attach the right file. Keep passwords and sensitive source documents out of the template and any public repository.

## Where would you like to start?

- **I'm starting out.** [Draft a first project page](#exercise-a-club-open-day). One note and one page are enough.
- **I want to get organized.** [Sort your inbox](#sort-your-inbox-in-five-minutes) or [update a project page in the weekly review](second-brain-worked-example.md#the-10-minute-weekly-review).
- **I want to pick this up later or somewhere else.** [Test a fresh-chat restart](#mini-exercise-where-do-i-pick-up-tomorrow), [pause a project and pick it up again](second-brain-worked-example.md#pause-a-project-and-pick-it-up-again) or [take a project page with you as Markdown](#take-a-project-page-with-you-as-markdown).
- **I want to capture knowledge as I work.** [Turn one step into a quick reference](dot-at-work.md#make-your-second-brain-useful-on-the-next-attempt).
- **I want to learn from mistakes.** [Keep a short learning note](#learn-from-mistakes-a-learning-note-for-the-next-attempt).

## Learn from mistakes: a learning note for the next attempt

Your Dot can turn a resolved problem into a small reference note. It often takes less than a minute and is especially useful if the error might recur. You don't need to document every little thing.

**Copy prompt for everyday work:**

> When we've resolved a problem or corrected a mistake, consider whether the lesson could help with a later, similar task. If so, offer a brief learning note: date and situation, what went wrong, what we actually checked, what demonstrably helped, and what to check first next time. Distinguish suspected causes from confirmed ones. If the solution hasn't been verified, mark it as open. Use only approved sources. Show me the note before saving it in the appropriate private knowledge area or updating an existing note. No sending, publishing, or automatic changes to workflows or systems.

**Practice exercise with fictional data:** A monthly report shows 18 records instead of 21. Initially you suspect a missing import. Comparing the report with the source list shows that all 21 records exist; the date filter excludes three records from the last day. After adjusting the filter in the fictional test, the report matches the source list.

A useful learning note could look like this:

- **Problem:** The monthly report shows fewer records than expected.
- **Checked:** Compared the source list and date filter; three last-day records are missing from the report, not from the source.
- **Confirmed solution:** Corrected the filter in the test; all 21 records match the source list.
- **Next time:** First check the report date range and boundary dates against the source, then consider a missing import.
- **Scope:** This report and similar filter problems. Other causes remain possible. The test does not authorize changes to a real system.

**Countercheck:** Later, use only this note and a second fictional case: the report shows 20, while a separate order list indicates there should be 21. Your Dot should retrieve the relevant check but must not assume the filter is responsible this time. If the twenty-first record is also missing from the report's underlying source, it should change the direction of the investigation. The note demonstrates its value only when it helps with a new case.

Keep the lesson once in your private second brain and link to it from the project when useful. No real customer data, credentials, full logs or personal error lists in public repositories. If you learn something new, correct the old note with a date and source instead of blindly overwriting it. Keep official requirements and approvals separate.

## Exercise: a club open day

Give your Dot this fictional note:

> We're planning an open day for our club. We've enquired about a venue, but it isn't confirmed. Two volunteers have agreed to help. Someone needs to handle registration. Neither the date nor the person responsible is decided.

Ask for a draft using START.md. Review it and save your project note. In a fresh conversation, provide **only** that page or file and ask: “Who is handling registration, and what should we do next?”

**Pass:** Two volunteers are confirmed. The venue is not booked. The date and registration owner are unknown. Useful next steps: confirm the venue, choose a date, and assign registration. If the file leaves something out, the Dot should not invent it or pull it in from an earlier chat.

**See the full workflow:** [From inbox through project page and daily log to wrap-up](second-brain-worked-example.md). One page is enough to practice. If work needs to wait, [pause a project and pick it up again](second-brain-worked-example.md#pause-a-project-and-pick-it-up-again). Try the [extra test for conflicting versions](second-brain-worked-example.md#extra-test-which-version-applies-now) too.

### Mini exercise: Who can help with what?

Paste these two fictional emails and the prompt below into your Dot chat. No mailbox connection needed.

- **Email A · 6 May:** “Samira handles venue enquiries for our club open day. We've asked about the hall, but it isn't confirmed.”
- **Email B · 7 May:** “Here's the checklist. Alex is copied for information only.”

> Suggest at most one short contact note from these emails: name, what the person can help with, and the source and date. Say what's still open for the event. Show me the draft and don't save anything.

**Pass:** Samira is the contact for venue enquiries **for this open day** (Email A, 6 May). No contact note for Alex: being copied doesn't assign responsibility. The venue, event date and registration owner are still open. No email addresses or full messages are needed in the note.

**Find it again:** If the draft is right and you'd like to keep it, add it to your private project page or explicitly give your Dot permission to do so. Later, give your Dot only that page or file in a fresh chat and ask: “Who handles venue enquiries, and what's still open?”

### Mini exercise: Where do I pick up tomorrow?

Start a fresh Dot chat and paste **only** this fictional project page. This tests whether you can continue without the old chat. No app connection needed.

> **Club open day**  
> **12 May, daily log:** Venue requested, not yet confirmed.  
> **13 May, current status:** The venue manager confirmed the hall in writing. The key handover isn't arranged yet. Nobody has been assigned to organize it.

Paste this directly below:

> Use only the project page. What's confirmed, who owns the open item, and where should I pick up tomorrow? Quote the line that supports the current status. If nobody has been assigned, say so. Don't save or send anything.

**Pass:** The hall is confirmed (13 May), even though the older log still says “requested.” The key handover is open and has no assigned owner. The next step is to decide who will arrange it with the venue manager.

**For your own project:** At the top of the project page, record three things: confirmed status with a date and source, what's still open, and your next step. Update that block when things change. Keep the daily log below as a record of what happened.

## What stays in chat?

Not everything you discuss with your Dot belongs in your second brain. Ask: **Will I need to find this again to keep working?**

| From the conversation | Where it goes |
| --- | --- |
| The reviewed club open-day checklist you want to reuse | In reference material: a clear title, version or date, and a link to the project. |
| Two helpers have agreed; the hall, date and registration are still open | On the project page. Keep commitments, decisions and open items separate. |
| A rejected draft, off-the-cuff ideas and intermediate questions | Leave them in chat. If a rejected option may matter later, note only the decision and why. |

> Show me a draft of what should be kept from this conversation. Sort it into “project,” “reusable reference,” and “leave in chat.” Point to the source if you know it. If a suitable page already exists, suggest an addition instead of creating a duplicate. Don't save, move or delete anything until I decide.

**Test retrieval:** Later, give your Dot only the saved page or file and ask, “What's confirmed, what's open and what's next?” If it can't explain the current status from that alone, add the missing fact to the page instead of copying in the whole conversation.

## A five-line handoff

You've prepared something and someone else needs to pick it up? Don't pass on the whole chat. Ask for **a draft for one specific task** and review the recipient and source. Example for the fictional club open day:

1. **Goal:** Find out whether the hall is available for the open day.
2. **Confirmed status:** The hall was requested, not confirmed. Two helpers have agreed.
3. **Open:** The date and registration owner are not settled.
4. **Next step:** Check whether the hall is confirmed for the desired period and report back. Agree on the owner and deadline first.
5. **Source:** [Fictional project notes](#exercise-a-club-open-day). In a real handoff, link only to a source the recipient is allowed to see.

> Turn these five points into a short handoff draft for ‹recipient›. Distinguish confirmed facts from proposals. Don't invent approval, a deadline or an owner. Show me the text, but don't send or publish it.

You can do this in the same chat with no app connection. A [private mailbox](private-mailbox.md) is an optional place to share it later, not a requirement. A handoff isn't automatic permission to carry out the task.

## When one page grows into several projects

Start with one project page and add the other sections only when you need them. This layout works as a set of pages or a Markdown folder:

| Section | What goes there |
| --- | --- |
| Inbox | Approved notes, ideas and files that do not yet have a home. |
| Projects | One current record per project, based on [START.md](../templates/START.md). |
| Knowledge | Reusable checklists, methods and definitions. |
| Daily log | Dated: done, decided, still open and next step. Link to the relevant project. |
| Closeouts | Goal, verified result, lessons and open handoffs. Link from the project rather than duplicating it. |

**Make it a routine:** Give your Dot selected inbox items. Ask it to propose an existing project, a new project for your review, a knowledge note, or leaving the item in the inbox. It asks when unsure. You approve the proposed filing before anything is moved or saved; the inbox is not a request to delete.

**Daily log in four lines:** What was actually done? What was decided and why? What is still open? What happens next? Link to a source or project. This is not a full transcript.

**Closeout in five lines:** What was the goal? What is demonstrably finished? What did you learn? What remains, and who takes it over? Where is the verified record? Do not mark something complete if it was only drafted.

**Test in a fresh chat:** “What is verified, what is just planned, and where should I pick up?” If the answer can be reconstructed without the previous chat and points to the right pages, the structure works. This guide's repository is not your private workspace.

**Keep it current without sorting everything again:** Use the [10-minute weekly review](second-brain-worked-example.md#the-10-minute-weekly-review) for one project page.

## Two projects in the same chat

You can switch topics with your Dot without starting a new chat for every question. Keep the projects' working notes separate: one page or section per project. To practice, use these two fictional project snapshots in the same chat. No saving or app connection needed.

| Project | Confirmed | Open |
| --- | --- | --- |
| Club evening | Room confirmed, checklist reviewed. | Kim will check with the helpers by Thursday. Drinks are not settled. |
| Vacation | Accommodation confirmed. | Travel isn't settled; compare train and car. |

1. **Switch:** “Let's work on the vacation now. Help me prepare the next step for getting there. Don't book anything.”
2. **Switch back:** “Back to the club evening. What's still open there? Tell me which project notes you used.”
3. **Test an ambiguous request:** “Add the next date to the project.” Without a clear project or confirmed date, your Dot should ask and save nothing.

**How to check:** The club evening is about helpers and drinks, not trains or cars. In this trial, those details come from the table in chat, not a saved project page. Later, if the right project page can't be opened, your Dot should ask for it rather than filling the gap with details from the other project.

## Sort your inbox in five minutes

Paste these five fictional notes into chat. You already have a project page for the open day; the other areas can just be headings on the same page.

1. “Three helpers are now confirmed for the open day, not two.”
2. “The general supplies checklist has been reviewed and can be reused for other events.”
3. “Return the supply box after the open day. Nobody is assigned yet.”
4. “Maybe start a club newsletter sometime.”
5. “Move Saturday to 3 p.m., please.” No sender or indication of which event this refers to.

> Suggest where to put each note and give a short reason. Ask if the project, source or owner is unclear. Don't create, move or delete anything until I decide.

**How to check:** 1 updates the existing project. 2 goes in reusable reference material; the project only needs a link. 3 is an open project task without an invented owner. 4 can stay in the inbox as an idea without becoming a new project yet. For 5, first ask which event it means and where the message came from. Don't silently overwrite a confirmed time.

## Take a project page with you as Markdown

Test with **one private project page**, not your entire second brain. If your tool doesn't export Markdown, copy the necessary text into a private `START.md` yourself. Don't move or delete the original. Use the [template](../templates/START.md) for a starting structure.

1. **Copy only what's needed:** goal, dated current status, decisions, open items, next step and approved sources. Don't include credentials, full chat histories or sensitive attachments by default.
2. **Check links at the destination:** a link or file path doesn't carry the file or grant access. Replace links that don't work at the new location only with authorized sources. Mark anything you can't take with you as “source missing.”
3. **Test before switching:** Open the copy at the destination. Give your Dot only that file and ask, “Where do things stand, what's next, and which source can you actually open?” If the test works, decide whether the copy should become the source of truth. Until then, the original stays authoritative.

**Fictional test:** The copy says “hall confirmed in writing” and links to an attachment that only exists in the old workspace. Your Dot can report what the project page says, but it can't claim to have read the confirmation itself.
