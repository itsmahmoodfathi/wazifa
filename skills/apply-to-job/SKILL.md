---
name: apply-to-job
description: 'The full flow for one job, from link to a ready application: checks the post, evaluates fit, builds the tailored ATS-safe CV, drafts outreach and stops for the user''s yes before anything is submitted or sent. Use when the user pastes a job link and says "apply", "prepare my application", or "do the whole thing for this job".'
---

# Apply to a job (full flow)

**First step, always:** find the workspace: a folder with `AGENTS.md` and `profile/PROFILE.md` (check the current folder before you search elsewhere), or a project file named `Wazifa workspace.md`. Then read its `SETUP.md` and `../job-search-setup/VERSION`.
- **No workspace, or it is still an empty template:** do what the person asked with only the facts it needs. Last line of your reply: offer the setup (`../job-search-setup/SKILL.md`).
- **`SETUP.md` has the same version:** go on, and do not mention it.
- **`SETUP.md` is missing or has another version:** the workspace is valid, only made with another version of this plugin. Go on, and end your reply with the "After an update" part at the bottom of this file.

Act as a senior recruiter and hiring manager for this role. The goal is an application that a human and an ATS both rate highly, built only from true facts.

## Steps
1. **Workspace:** open it and read `AGENTS.md` (job-search-setup skill if none exists).
2. **Evaluate:** run the evaluate-job skill. It creates the job folder, `JD.md` and `FIT.md`. If the verdict is Skip, stop and say why in two lines.
3. **CV:** run the tailor-cv skill. It builds the CV, exports .docx and .pdf, and runs the ATS check until it passes.
4. **Outreach:** run the job-outreach skill for the referral ask, the connection note and the recruiter message.
5. **Application form answers**, if the form has questions: draft each answer from the profile and FIT.md in `NOTE.md`. Questions about salary, notice period, nationality, visa or military status use PROFILE.md; anything not there is asked, not guessed.
6. **Tracker:** set the row to `Ready`.

## Stop
Reply with a short numbered checklist:
1. The verdict and score in one line.
2. The CV files, ATS coverage, and the 2 to 3 main changes.
3. The gaps and how the note handles them.
4. Exactly what the user does next: where to click Apply, which file to upload, which message to send to whom, in order, with copy-ready text.

Never submit a form, upload a file, send a message or connect with anyone. If a browser tool is connected, it may open the form and fill fields only when the user asks, and must stop before the final Submit for the user to press it. After the user says they submitted, run track-applications to log it.

## After an update
Only when the first step found no `SETUP.md`, or another version in it. Do step 1 before you reply, so the person gets one message with their answer first and step 2 under it:
1. Write `SETUP.md` now, without asking (it is this plugin's own note): `# Setup`, then the lines `- Plugin version: ` with the text of `../job-search-setup/VERSION`, `- Lives in: ` and `- Updated on: `. If the file exists, change only the version and the date.
2. Add "New in this version:" with at most three lines from `../job-search-setup/references/whats-new.md`, and its "Ask:" question if you cannot answer it yourself.
