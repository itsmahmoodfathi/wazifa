---
name: job-search-setup
description: 'Sets up a personal job search workspace (profile, master CV, claims, story bank, sources, tracker, rules file) from a CV, a LinkedIn export or a short interview. Use for "set up my job search", "start", "import my CV", or when another job search skill finds no workspace. Also updates the profile when the user''s situation changes.'
---

# Set up the job search workspace

The plugin holds the method. The user's data lives in their own workspace folder, never inside the plugin folder (plugin updates replace it).

## Find or create the workspace
1. Look for a folder that holds both `AGENTS.md` and `profile/PROFILE.md`: first the current folder, then `./wazifa`, then `~/wazifa`, then `~/job-search`. If found, read `AGENTS.md` and stop here unless the user wants to update the profile.
2. If none, create it yourself without asking: the current folder only if it is empty or the user said "here", otherwise `~/wazifa` (if the user named another place, use that). Tell the user the path in one line; they can move it later. In a chat without file access (for example a Claude or ChatGPT project), use the project's files instead: create the same files as project knowledge or as downloadable files, and tell the user to add them to the project.
3. Create the files with `python3 "<this skill folder>/scripts/new_workspace.py" "<folder>"` (on Windows, if `python3` is not found, use `py -3` or `python`). It works on every system, never overwrites a file and prints the folder. Without Python, copy every file from this skill's `templates/` folder yourself, keeping the structure.
4. Do all of this before the first question, so the user sees a real folder in the first minute. Never ask a first-time user to create, name or move a folder.

## Fill the profile
1. Ask for the fastest source the user has, in this order: their current CV (PDF or DOCX), a LinkedIn profile PDF ("Save to PDF" on their profile) or data export, or a 10-minute interview.
2. From a CV or export: extract every role, date, degree, certificate, tool and number into `profile/master-cv.md`. Keep the user's own wording; do not upgrade titles or add numbers. List anything unclear as a question.
3. Interview for what files never hold, in one message with numbered questions: target titles, markets and cities in order, relocation, minimum salary (net or gross, currency), notice period, military status if relevant, dealbreakers, CV language and photo preference.
4. Write `profile/PROFILE.md` from the answers. Put salary lines only in PROFILE.md.
5. Seed `profile/claims.md` with every number found in the CV, each marked "source: user's CV, please confirm". Ask the user to confirm or strike them.
6. Seed `sources.md`: switch boards on or off for the user's markets using the mena-market-guide skill (`../mena-market-guide/references/boards.md`), and add 5 to 15 target companies if the user names any.
7. Fill the language and house-rules lines of `AGENTS.md`.

## Finish
Reply with:
1. What was created (one line per file).
2. The open questions, numbered, each answerable in one line.
3. Where the workspace lives and how to come back: "Next time, open this folder in your AI tool: `<folder>`" (a desktop app: choose the folder when you start a session; a terminal: `cd "<folder>"`, then `claude`, `codex` or `gemini`).
4. Next step: "Say `find jobs` to run the first search, or paste a job link to check one."

## Privacy
- Never upload the workspace to a public place. Recommend a private folder or a private repository.
- If the user later publishes a copy of this plugin or workspace, `profile/` and `applications/` must never be included.
