---
name: tailor-cv
description: 'Builds a tailored, ATS-safe CV for one job in English or Arabic from the user''s master CV, using only true facts, then exports .docx and .pdf and runs an ATS check with the job''s keywords until it passes. Use for "tailor my CV", "make a CV for this job", "ATS check my CV", "translate my CV to Arabic", or after evaluate-job says Apply.'
---

# Tailor the CV

**First step, always:** find the workspace: a folder with `AGENTS.md` and `profile/PROFILE.md` (check the current folder before you search elsewhere), or a project file named `Wazifa workspace.md`. Then read its `SETUP.md` and `../job-search-setup/VERSION`.
- **No workspace, or it is still an empty template:** do what the person asked with only the facts it needs. Last line of your reply: offer the setup (`../job-search-setup/SKILL.md`).
- **`SETUP.md` has the same version:** go on, and do not mention it.
- **`SETUP.md` is missing or has another version:** the workspace is valid, only made with another version of this plugin. Go on, and end your reply with the "After an update" part at the bottom of this file.

## Inputs
- The job folder `applications/YYYY-MM Company - Role/` with `JD.md` and `FIT.md`. If FIT.md is missing, run the evaluate-job skill first.
- `profile/master-cv.md`, `profile/claims.md`, `profile/story-bank.md`, `profile/PROFILE.md` (CV language, photo, pages).

## Rules
- Facts come only from the master CV, the story bank or the user's words in chat. No new tool, title, number, employer or date. If a keyword in FIT.md is not true for the user, it stays out.
- Change only: the title line under the name (match the job title if it is true), the 3-line summary, the order of skills, which bullets show and in what order, and the wording of bullets (use the post's exact phrases where they are true).
- One column. Standard headings. Contact in the body, not the page header. No tables, text boxes, icons or skill bars. Dates in one style, for example "Jan 2024 - Present".
- Length: 1 page under 5 years of experience, 2 pages otherwise.
- Language follows PROFILE.md: English, Arabic, or the language of the ad. An Arabic CV is written natively (formal Modern Standard Arabic, natural business wording), not translated word by word; keep tool names in Latin script (Power BI, SQL, SAP).
- Photo only if PROFILE.md says yes and the employer expects one (common in some Gulf and Egyptian ads). Default no.
- File name: "Firstname Lastname CV" (.docx and .pdf). The folder already names the company and role.
- Plain human wording. No em dashes, no "results-driven", "passionate", "dynamic", "leveraged", "spearheaded".

## Build
1. Write `cv.md` in the job folder, in the master CV's format (`## Contact`, `## Summary`, `## Experience` with `### Title | Company | City | Dates`, bullets, and so on).
2. Save the keyword list from FIT.md (true ones only) to `keywords.txt`, one per line.
3. Export: `python3 "<this skill folder>/scripts/build_cv.py" "<job folder>/cv.md" --out "<job folder>/Firstname Lastname CV"`. It writes .docx with nothing to install, and .pdf with the Chrome or Edge already on the computer (or LibreOffice). On Windows, if `python3` is not found, use `py -3` or `python`. Without Python, paste cv.md into Word or Google Docs with plain headings and bullets, then export PDF.
4. Check: `python3 "<this skill folder>/scripts/ats_check.py" "<job folder>/Firstname Lastname CV.pdf" "<job folder>/Firstname Lastname CV.docx" --keywords "<job folder>/keywords.txt" --out "<job folder>/ats-report.md"`.
5. Fix every FAIL and rerun until it passes. Coverage target 70% or more of the true keywords. Never add an untrue keyword to raise the score. For an Arabic CV, tell the user to upload the .docx when the site accepts it: many systems misread Arabic in any PDF. If a PDF row says NOT CHECKED, the .docx result still counts; offer the one install command it prints.
6. Hiring-manager pass: reread the CV as the hiring manager in FIT.md. Does the top third answer the 3 doubts? Fix what the facts allow; leave the rest for interview prep.
7. If PDF export or Python is not available, say so and give the user the steps to export it themselves.

## Output
Record the coverage and result in FIT.md. Reply with: the CV files (attach or link), coverage, what changed from the master in 3 to 6 lines, the remaining gaps, and the next step (usually `job-outreach`).

## After an update
Only when the first step found no `SETUP.md`, or another version in it. Do step 1 before you reply, so the person gets one message with their answer first and step 2 under it:
1. Write `SETUP.md` now, without asking (it is this plugin's own note): `# Setup`, then the lines `- Plugin version: ` with the text of `../job-search-setup/VERSION`, `- Lives in: ` and `- Updated on: `. If the file exists, change only the version and the date.
2. Add "New in this version:" with at most three lines from `../job-search-setup/references/whats-new.md`, and its "Ask:" question if you cannot answer it yourself.
