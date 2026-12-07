---
name: weekly-report
description: Short bullet list of last week's work, built from your Claude Code sessions and git commits, including analysis and research that closed no ticket.
disable-model-invocation: true
---

Paths below that start with `scripts/` are inside this skill's folder.

Range: the previous Monday to Sunday, unless the args name another. UNTIL is exclusive (the Monday after).

1. Gather the raw activity:

   ```sh
   python3 -I scripts/activity.py SINCE UNTIL
   ```

   It prints every Claude Code session in the range with your prompts, then your git commits per repo touched.

2. Turn it into **outcomes**, one bullet each. A session counts even with no commit: an analysis, an investigation, a research question, a prototype, a code review, a data export. The prompts tell you what it was about; read a referenced file or issue only when the prompts leave the outcome unclear.

   Scope: everything, unless the args or the user's instructions narrow it (e.g. "work only", or a folder such as `~/work/`). Leave out-of-scope sessions and repos out entirely.

3. Print the report, and only the report:

   - One bullet per piece of work, at most 12 words, past tense, leading with the verb.
   - Merge a ticket's commits and sessions into one bullet; end it with the issue or PR/MR number when there is one (`#583`, `!373`).
   - Order by day; no headers, dates or commentary.

   ```
   - Fixed new customers landing on the wrong dashboard after sign-up (#583)
   - Reported background job failures to Sentry as Issues (#450)
   - Exported the legacy orders database and prototyped its import
   - Reviewed feedback on the notification-service PR (#373)
   ```

Done when every in-scope session and commit group maps to a bullet.
