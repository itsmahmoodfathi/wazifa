---
name: job-search-setup
description: 'Sets up a personal job search workspace (profile, master CV, claims, story bank, sources, tracker, rules file) from a CV, a LinkedIn export or a short interview. Asks with clickable choices where it should live (this computer, an AI project, both, or a private repository). Use for "set up my job search", "start", "import my CV", "change my setup", "move my job search", "جهزلي البحث عن شغل", the first use after installing or updating, or when another job search skill finds no workspace. Also updates the profile when the user''s situation changes.'
---

# Set up the job search workspace

The plugin holds the method. The user's data lives in their own workspace folder, never inside the plugin folder (plugin updates replace it).

## Start here
1. Look for a workspace: a folder that holds both `AGENTS.md` and `profile/PROFILE.md` (the current folder, then `./wazifa`, `~/wazifa`, `~/job-search`), or a project file named `Wazifa workspace.md`.
2. Follow `references/guided-setup.md`: the whole of it for a new user, step 5 after an update, step 6 to change or move the setup. It says what to ask, how to show clickable choices, and how to build the workspace in the place they choose.
3. A CV that is already attached or named answers "What should I start from?". Start reading it while the person answers the first card.

## Fill the profile
1. Use the source they chose in the setup: their current CV (PDF or DOCX), a LinkedIn profile PDF ("Save to PDF" on their profile) or data export, or a 10-minute interview.
2. From a CV or export: extract every role, date, degree, certificate, tool and number into `profile/master-cv.md`. Keep the user's own wording; do not upgrade titles or add numbers. List anything unclear as a question.
3. What files never hold (titles, markets, relocation, salary, notice period, military status, dealbreakers, CV language, photo) comes from card 2 and the text question of the guided setup. Do not ask it twice.
4. Write `profile/PROFILE.md` from the answers. Put salary lines only in PROFILE.md.
5. Seed `profile/claims.md` with every number found in the CV, each marked "source: user's CV, please confirm". Ask the user to confirm or strike them.
6. Seed `sources.md`: switch boards on or off for the user's markets using the mena-market-guide skill (`../mena-market-guide/references/boards.md`), and add 5 to 15 target companies if the user names any.
7. Fill the language and house-rules lines of `AGENTS.md`.

## Finish
Reply with:
1. What was created (one line per file).
2. The open questions, numbered, each answerable in one line.
3. Where the workspace lives and how to come back, in the words of the guided setup for the place they chose.
4. Next step: start what they said they need first. Otherwise: "Say `find jobs` to run the first search, or paste a job link to check one."

## Privacy
- Never upload the workspace to a public place. Recommend a private folder or a private repository.
- If the user later publishes a copy of this plugin or workspace, `profile/` and `applications/` must never be included.
