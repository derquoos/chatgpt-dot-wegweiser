# Fleet and logistics · Practical exercises for your Dot

[Work overview](../workplace.md) · [Deutsch](../../anleitungen/beruf/fuhrpark.md)

Start with **one** exercise (5–10 minutes). All inputs are fictional. Copy the block into your Dot; no apps, documents or actual company data needed. Check the answer against the example; then explain how your workflow differs without disclosing confidential details.

**Boundaries:** No dispatch, driving, safety or driving-time approval; no device use while driving. Responsible expert reviews.

## 1. Route status

Copy prompt:

> Fictional example: T1: 8 confirmed stops, 7 done; T2: 5 planned, no update.
>
> Separate confirmed values from missing status, provide questions. Use only this input. Separate evidence, assumption and unknown. Save, send and change nothing.

**Check:** T1 7/8; T2 unknown, not automatically failed.

## 2. Fuel figures

Copy prompt:

> Fictional example: 300 km, 90 litres; following day 250 km, fuel missing.
>
> Calculate confirmed daily litres per 100 km. Use only this input. Separate evidence, assumption and unknown. Save, send and change nothing.

**Check:** 30 l/100 km; no average from incomplete records.

## 3. Vehicle handover

Copy prompt:

> Fictional example: A workshop requested, not confirmed; B update missing.
>
> Draft handover and questions, no dispatch decision. Use only this input. Separate evidence, assumption and unknown. Save, send and change nothing.

**Check:** No appointment confirmed; B not automatically available.

## 4. Two-dimensional capacity

Copy prompt:

> Fictional example: Route A 16/20 positions and 1,800/2,000 kg; B 12/24 and 1,100/1,800 kg; reload time unknown.
>
> Calculate space and weight reserve separately, identify constraints and questions. Use only this input. Separate evidence, assumption and unknown. Save, send and change nothing.

**Check:** A 4 places/200 kg; B 12/700 kg; no loading or safety approval.

## 5. Link returns to routes

Copy prompt:

> Fictional example: R1 planned X; R2 route missing; R3 route Y, driver assignment missing.
>
> Draft handover; separate confirmed details and missing assignments. Use only this input. Separate evidence, assumption and unknown. Save, send and change nothing.

**Check:** 2/3 routes assigned, 1 missing; no driver invented or assigned.

## 6. Different time definitions

Copy prompt:

> Fictional example: Monday plan 06:00, reported departure 06:25; time clock 05:45; break unknown.
>
> Describe variance and different definitions. Use only this input. Separate evidence, assumption and unknown. Save, send and change nothing.

**Check:** +25 min vs plan; no personal performance, working-time or legal compliance assessment.

## 7. Avoid double-counting stops

Copy prompt:

> Fictional example: Same-day route: accounts A and B same address in one confirmed stop; C another address, separate stop.
>
> Separate accounts from confirmed stops. What if consolidation is unknown? Use only this input. Separate evidence, assumption and unknown. Save, send and change nothing.

**Check:** 3 accounts, 2 stops; identical address alone would not prove consolidation.

## 8. Draft a handling path for delivery delays

Copy prompt:

> Fictional example: Sample rule report confirmed delays; notify recipient only with dispatcher approval. ETA 11:10 estimated; scheduled arrival 10:30; no driver update.
>
> Draft decision tree: evidence, checks, handover; internal question only, no external notification. Use only this input. Separate evidence, assumption and unknown. Save, send and change nothing.

**Check:** 40-minute estimated variance, not confirmed delay; no customer/driver action or driving instruction.

*Public inspiration for the workflow pattern (exercise and inputs invented; not a feature guarantee):* [OpenAI Academy](https://openai.com/academy/operations/).

## From trial to routine

If the check passes, ask your Dot: ‘Which recurring task of mine fits this? Let's agree on one draft using approved data and a quality check.’ Verify account, workspace, actual access and organizational approval. If the source or access is unknown, stop rather than guess. Start read-only; a repo guide does not authorize actions or monitoring.

If requested, keep only the reviewed working pattern in your private second brain: goal · input/source · output format · boundaries · check · next step. Review the draft first.

[Return to work overview](../workplace.md) · [Personal weekly check](../../templates/weekly-check.md)
