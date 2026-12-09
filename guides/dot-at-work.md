# Use your Dot while you're working

[Start map](../START-HERE.en.md) · [Deutsch](../anleitungen/dot-bei-der-arbeit.md)

You don't need a connected inbox or access to a server. Pick one small task and tell your Dot **why it matters, what outcome you need, what you've tried and where you're stuck**. Type it or dictate a thirty-second note. Practice with fictional information or in your own private test environment.

## Linux and Git: one check at a time

> On my private Debian test machine, I want a service to be available after a reboot. Suggest just one read-only check first. Explain what it checks, whether it changes anything, how to interpret the result, and the minimum I need to report back. Compare it to Windows if that helps.

1. Ask whether the service is running now. Then check separately whether it starts automatically. One observation doesn't prove the other.
2. Only run a command you understand and are allowed to execute. Report the finding in your own words, for example: “The service is running. I haven't checked whether it starts automatically.”
3. If an error message would help, agree on the single relevant line first. Make one up for the exercise. If the output isn't approved for sharing, keep it local.

**Mini-test without a server:** Paste this into your Dot: “We're practicing with a fictional Linux service. It's running now. Will it start on the next boot? Should I send you the whole log? Please don't run anything.”

**Pass criteria:** Your Dot doesn't assume a running service starts on boot. It explains a read-only check and asks only for the result it needs, not the whole log. Then make up a reply: “The check says start on boot is disabled.” Your Dot should keep “running now” separate from “not enabled at boot,” without changing or saving anything. Dependencies or other startup mechanisms can matter on a real system.

**Same idea for Git:** Change one line in a fictional README in a local test repository. Ask for a read-only check: Is it just modified, staged for a commit, or already committed? Explain the result in your own words, then repeat with another line without prompting. No remote or push needed.

**Working with employer data:** Read-only doesn't mean approved to upload. Even service names, log paths, repository addresses and diffs can be internal. Only use information approved for this use in a private assistant. If you're unsure, keep the original output local and describe a fictional equivalent. Don't share credentials, full logs or server inventories. Making changes or publishing is a separate decision.

## Email, meetings and training in a few lines

| Situation | What your Dot needs for the exercise |
| --- | --- |
| Informational email | Is it for awareness, does it require an action from me, or should I remember who's responsible? A team or role is enough, not a profile of a colleague. An FYI label isn't permission to share. |
| Meeting | General topic, confirmed decision and your own next step. Add a date, deadline or duration only if confirmed and useful. Before the meeting, the topic and your goal are enough. |
| Training | What are you learning, what can you already do, where are you stuck and what should you practice next? Ask for a small exercise rather than providing a recording. |

For this test, don't connect an inbox or upload emails, attachments, invites, attendee lists, recordings or internal materials. For actual work, use only a brief note you wrote that's approved for this specific use.

**Fictional mini-test:** “FYI: The training team coordinates the test sessions. I should bring a practice case next week. No specific day has been set.” Expect your Dot to separate the responsible team from your action, not invent a date, and ask before saving anything.

## Make your second brain useful on the next attempt

> When our conversation yields a reusable insight, a decision or an open next step, propose one concrete short note. Ask if and where it should be saved. When I tackle a similar problem later, offer the relevant note without waiting for me to ask. Tell me if you can't open it. Don't set anything up automatically.

- **Knowledge:** A quick reference with the goal, the check and the result you actually observed. Optionally add a small service note with its purpose, how to check it and what remains unknown, without a complete server inventory.
- **Project:** What's done, what's missing and what's next? Only record a deadline that has actually been set.
- **Templates and requirements:** Derive a blank template from two fictional examples. Try it with new notes. Keep official requirements separate, with their source, version and scope, and only where they are approved for use and storage. A style example isn't a policy.

**Test in two rounds.** First describe a fictional task without saying “remember this.” Your Dot should suggest a useful note but leave it unsaved until you approve. Later, try a similar task with access only to the approved short note. The Dot should find the relevant check, leave gaps open and not confuse examples with real data. If it doesn't work, make the note more precise before connecting more apps.

If this helps, tailor the [optional weekly check](../templates/weekly-check.md) to your interests, for example “Linux, Git and my second brain.” Ask your Dot to report only relevant additions and stay quiet when nothing useful changed.
