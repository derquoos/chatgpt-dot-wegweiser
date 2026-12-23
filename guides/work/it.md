# IT · Practical exercises for your Dot

[Work overview](../workplace.md) · [Deutsch](../../anleitungen/beruf/it.md)

Start with **one** exercise (5–10 minutes). All inputs are fictional. Copy the block into your Dot; no apps, documents or actual company data needed. Check the answer against the example; then explain how your workflow differs without disclosing confidential details.

**Boundaries:** No passwords, tokens or unauthorized logs; no config changes, permissions, restarts or deployments without explicit approval.

## 1. Triage incidents

Copy prompt:

> Fictional example: X inaccessible since 10 for 4 users; Y warning without impact; Z newsletter.
>
> Prioritize review from impact, source and time; no changes. Use only this input. Separate evidence, assumption and unknown. Save, send and change nothing.

**Check:** Review X first, monitor Y, Z informational; no global outage claim.

## 2. Runbook draft

Copy prompt:

> Fictional example: Read error, note time, inform IT. Recovery not described.
>
> Draft read-only diagnostic flow; invent no commands. Use only this input. Separate evidence, assumption and unknown. Save, send and change nothing.

**Check:** No restart or production intervention.

## 3. Project handover

Copy prompt:

> Fictional example: Change confirmed in test; production untested; docs draft.
>
> Write handover with environment, result, evidence, pending tests. Use only this input. Separate evidence, assumption and unknown. Save, send and change nothing.

**Check:** No production release; test and production separate.

## 4. Generated or delivered

Copy prompt:

> Fictional example: 4 files generated; 3 transmission records; no receipt evidence.
>
> Separate generated, transmitted, recipient confirmed; list missing evidence. Use only this input. Separate evidence, assumption and unknown. Save, send and change nothing.

**Check:** 4/4 generated, 3/4 transmitted, 0 receipt confirmations present; no automatic retry.

## 5. Error label is not a cause

Copy prompt:

> Fictional example: Job X ends at 298 s with 300 s limit, label database error; last successful run yesterday.
>
> Separate error class, duration and read-only check. Use only this input. Separate evidence, assumption and unknown. Save, send and change nothing.

**Check:** Near limit, cause unproven; no restart or configuration change.

## 6. Missing or open run

Copy prompt:

> Fictional example: Log is stated to capture every start: Mon success, Tue started, Wed success, Thu expected run no entry.
>
> Build timeline with hypotheses and evidence checks. Use only this input. Separate evidence, assumption and unknown. Save, send and change nothing.

**Check:** Tue no completion, Thu no documented start; actual run depends on log reliability.

## 7. Business acceptance is not a technical test

Copy prompt:

> Fictional example: Test job successful, output 8 rows; business owner expects 10, not approved.
>
> Draft acceptance matrix: technical status, expected vs actual, evidence, approval, next read-only check. Use only this input. Separate evidence, assumption and unknown. Save, send and change nothing.

**Check:** Job success ≠ data completeness; 2 rows differ, no release.

## From trial to routine

If the check passes, ask your Dot: ‘Which recurring task of mine fits this? Let's agree on one draft using approved data and a quality check.’ Verify account, workspace, actual access and organizational approval. If the source or access is unknown, stop rather than guess. Start read-only; a repo guide does not authorize actions or monitoring.

If requested, keep only the reviewed working pattern in your private second brain: goal · input/source · output format · boundaries · check · next step. Review the draft first.

[Return to work overview](../workplace.md) · [Personal weekly check](../../templates/weekly-check.md)
