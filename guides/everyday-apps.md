# Email, calendars and Teams with your Dot

[Start map](../START-HERE.en.md) · [Deutsch](../anleitungen/apps-im-alltag.md)

**No connection needed to get started.** Try the examples below directly in chat. You decide if and when to grant access to email or calendars. If you choose to connect an app later, select the provider and the right account in Settings. Available apps, calendars and actions depend on your plan, workspace, device and permissions. [Connect accounts](https://help.openai.com/en/articles/20001494-connecting-and-managing-app-accounts-in-chatgpt) · [App permissions](https://help.openai.com/en/articles/20001495-managing-app-permissions-in-chatgpt)

## Read a calendar

**Try it without connecting anything:** Paste this fictional example directly into chat:

> Here are two sample events for tomorrow: 9 a.m. running group, 2:30 p.m. club planning. Give me a brief overview of the day. Use only these details and say you didn't check a real calendar.

**Optional: test your own calendar.**

If offered, connect the app for the calendar system you actually use. Choose the correct account and start with a single calendar that contains an event you can check yourself.

**1. Connected doesn't mean checked.** A connected account doesn't tell you which calendars your Dot can actually read.

**2. Read once on request.** Copy this and replace ‹name› with the name of your calendar:

> Read calendar ‹name› and tell me what's scheduled tomorrow between 8 a.m. and 6 p.m. in my time zone. Give me the times and tell me which calendar you actually read. If you can't access it or can only see part of it, say so. Don't change or send anything.

Verify one event against your calendar. A successful read doesn't prove your Dot can see all shared calendars, edit events or send invitations.

**3. Schedule a routine only if you need one.** For a short trial, try:

> At 5 p.m. in my time zone on the next three weekdays, check calendar ‹name› for events the following day. Give me a brief preview without changing anything or contacting anyone. If you can't read the calendar, say so instead of saying “no events.” Stop after the third check.

Ask your Dot to confirm the time, time zone and end of the trial. If your account or calendar doesn't support scheduled checks, stick with asking on demand. [More on tasks, routines and access gaps](tasks-and-routines.md).

## Draft and send email

**Try it without connecting anything:** Paste this fictional example directly into chat:

> Sample email: “Can you prepare the checklist by Friday?” Draft a short reply with paragraph breaks: I'll bring the checklist on Friday. Show me only the text. Don't access a mailbox or send anything.

You can stop at the draft. **Optional: test mailbox access.** If you've deliberately connected your own mailbox, send yourself a harmless email with the subject “Dot test: club evening” and the message from the example. No attachments or real client data. Then follow the steps below.

### 1. Find it: verify the mailbox

> Search my ‹account› mailbox for the test email “Dot test: club evening” from ‹date›. Tell me the mailbox, sender, subject and received time, with a link if you have one. If you find nothing, tell me where you searched. Don't change or send anything.

Open the email yourself and compare it with the answer. “No match in the mailbox I checked” is not the same as “I couldn't read the mailbox.”

### 2. Draft it: don't send yet

> Draft a short reply: I'll bring the checklist on Friday. Show me To, CC, the subject and the full message with paragraph breaks. For this trial, don't save anything to my mailbox and don't send it.

Check To and CC in particular: for this test, only your own address should be in **To**. Leave CC and BCC empty. Text in chat isn't a saved Outlook or Gmail draft. If you want a draft in your mailbox, ask for that explicitly and verify where it was saved. Then check the paragraph breaks there.

### 3. Send deliberately: optional and only to yourself

If you're happy with the preview and want to test sending, approve that exact draft and recipient:

> Send exactly the draft you showed me, once, to my own test address ‹my address›. No CC, BCC or attachments. If you can't send it or aren't sure it went through, tell me. Don't retry automatically.

If sending isn't available or you don't want to approve it, you can copy and send the draft yourself. Check **Sent**, and for this self-test check the receiving inbox too. A saved copy in Sent doesn't prove delivery. If the sending status is unclear, check the mailbox before trying again.

**For later:** If you want to try an email routine, start with a short read-only summary or a draft. Connecting a mailbox isn't an instruction to send or approval for future messages.

## Teams as a next step

Reading and replying need separate tests. If Teams is available, choose one authorized chat or channel and ask your Dot to find a known test message with a link. That doesn't show that it covers all chats or can send for you. Ask for a draft first. A detailed Teams workflow will follow.

A [private GitHub mailbox](private-mailbox.md) is another option: two people use their respective Dots to help read, draft and review. It is not an official bot-to-bot channel, or a way to contact Marcel.
