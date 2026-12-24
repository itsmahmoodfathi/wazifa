---
name: track-applications
description: 'Keeps the job search tracker current and runs the weekly review: logs applications after the user submits, sets follow-up dates in working days for the employer''s country, lists what is due, closes stale applications and reports the funnel (found, applied, interviews, offers). Use for "I applied", "log this application", "what''s due", "follow-ups", "weekly job search review", or "update my tracker".'
---

# Track applications

**First step, always:** find the workspace: a folder with `AGENTS.md` and `profile/PROFILE.md` (check the current folder before you search elsewhere), or a project file named `Wazifa workspace.md`. Then read its `SETUP.md` and `../job-search-setup/VERSION`.
- **No workspace, or it is still an empty template:** do what the person asked with only the facts it needs. Last line of your reply: offer the setup (`../job-search-setup/SKILL.md`).
- **`SETUP.md` has the same version:** go on, and do not mention it.
- **`SETUP.md` is missing or has another version:** the workspace is valid, only made with another version of this plugin. Go on, and end your reply with the "After an update" part at the bottom of this file.

The tracker is `applications/TRACKER.md` in the workspace. One row per application. Keep the job folder link in the last column.

## Log an application
Only after the user says they submitted it:
1. Set status `Applied`, the date, and the next step "Follow up" with the date 7 working days later. Working days follow the employer's country: Egypt and Saudi Arabia Sunday to Thursday; UAE Monday to Friday; others as stated. Skip public holidays you know of (Eid al-Fitr, Eid al-Adha and national days move every year; check the dates).
2. Add a line to the job folder's FIT.md: applied on, through which channel, with which CV file.

## Daily or on request: what is due
List, oldest first: follow-ups due today or overdue (with the follow-up draft from NOTE.md), interviews in the next 7 days, offers waiting for an answer.

## Weekly review
1. Funnel for the week and in total: Found, Evaluated, Applied, Interview, Offer, Rejected.
2. Close stale rows: Applied with no reply after 2 follow-ups and 30 days becomes `Closed`.
3. Patterns: which sources, titles and CV versions get replies. One recommendation for next week (for example "more referrals, fewer cold applications" or "add Bayt for Riyadh roles").
4. Next week's plan in 3 to 5 numbered steps.

Never mark an application as sent or an interview as booked unless the user said so.

## After an update
Only when the first step found no `SETUP.md`, or another version in it. Do step 1 before you reply, so the person gets one message with their answer first and step 2 under it:
1. Write `SETUP.md` now, without asking (it is this plugin's own note): `# Setup`, then the lines `- Plugin version: ` with the text of `../job-search-setup/VERSION`, `- Lives in: ` and `- Updated on: `. If the file exists, change only the version and the date.
2. Add "New in this version:" with at most three lines from `../job-search-setup/references/whats-new.md`, and its "Ask:" question if you cannot answer it yourself.
