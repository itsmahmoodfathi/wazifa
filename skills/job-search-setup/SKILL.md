---
name: job-search-setup
description: 'Sets up a personal job search workspace (profile, master CV, claims, story bank, sources, tracker, rules file) from a CV, a LinkedIn export or a short interview. Asks with clickable choices where it should live (this computer, an AI project, both, or a private repository). Use for "set up my job search", "start", "import my CV", "change my setup", "move my job search", "جهزلي البحث عن شغل", the first use after installing or updating, or when another job search skill finds no workspace. Also updates the profile when the user''s situation changes.'
---

# Set up the job search workspace

The plugin holds the method. The user's data lives in their own workspace folder, never inside the plugin folder (plugin updates replace it).

## The first card
Ask these four together, with clickable choices if your tool has them, else as a short list with letters. In the person's own language and dialect. Leave out what you already know.

| Question | Options |
|---|---|
| Where should your job search live? | On this computer (Recommended when you work in a folder here) · In an AI project (Recommended in a normal chat) · Both · In a private online repository · Just try it now |
| What should I start from? | My CV (PDF or Word) · My LinkedIn profile PDF · A few questions, I have no CV yet |
| What do you need first? | Find jobs · Apply to one job I found · Prepare for an interview or an offer · Get my CV ready |
| Which language should we talk in? | العربية · English · Both |

Show at most 4 places, only the ones that work from where you are. `references/guided-setup.md` has the full steps: read it before you create anything. If you cannot open it, use this card and the steps in this file.

Two things every setup ends with, also without the guide:
- **`SETUP.md`** with the plugin version (from `VERSION` next to this file), where it lives, and the answers.
- **In an AI project, or from a normal chat: one file, `Wazifa workspace.md`,** as a download. It holds AGENTS.md, SETUP.md, sources.md, profile/ (PROFILE.md, master-cv.md, claims.md, story-bank.md) and applications/TRACKER.md, each part under a line `===== FILE: <path> =====`. Say where to add it (Claude: **Projects**, the project's files. ChatGPT: the project's **Sources**), and give a new one whenever something changes. Loose files in a chat's own storage are lost.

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
