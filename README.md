<p align="center"><img alt="Wazifa" src="assets/readme-hero.png" width="100%"></p>

<p align="center">
<a href="https://github.com/itsmahmoodfathi/wazifa/releases/latest"><img alt="Latest release" src="https://img.shields.io/github/v/release/itsmahmoodfathi/wazifa?label=release"></a>
<a href="https://github.com/itsmahmoodfathi/wazifa/actions/workflows/validate.yml"><img alt="Tests on Windows and Linux" src="https://img.shields.io/github/actions/workflow/status/itsmahmoodfathi/wazifa/validate.yml?branch=main&label=Windows%20%C2%B7%20Linux"></a>
<a href="LICENSE"><img alt="MIT licence" src="https://img.shields.io/badge/licence-MIT-blue"></a>
</p>

<p align="center"><a href="#install"><b>Install</b></a> · <a href="#what-you-can-say">What you can say</a> · <a href="#something-not-working">Help</a> · <a href="README.ar.md"><b>بالعربي</b></a></p>

# Wazifa

**Find the right job in Egypt and the Gulf, with a CV made for each one.** Wazifa (وظيفة, "job") reads the job post, tells you honestly if it fits, builds an ATS-safe CV in English or Arabic, writes the message, prepares you for the interview and tracks everything. It never applies, sends or pays: **you press Apply.**

<p align="center"><img alt="Wazifa demo" src="assets/readme-demo.gif" width="100%"></p>
<p align="center"><sub>A run on the fictional sample in <a href="examples/sample-workspace">examples/sample-workspace</a>.</sub></p>

## Install

Pick your AI tool. The Claude app is the easiest: no terminal, and it works on the free plan too.

<img alt="Four steps in the Claude app: Plugins, Add. Add marketplace and paste itsmahmoodfathi/plugins. Press Add next to wazifa. Open a new chat and say: set up my job search" src="assets/readme-install.png" width="100%">

<details open>
<summary><b>Claude app or claude.ai</b></summary>

1. Open **Plugins** in the sidebar, then **Add**, then **Add marketplace**. (Some work accounts still show **Customize** first, with **Plugins** inside it.)
2. Paste `itsmahmoodfathi/plugins` and confirm.
3. Press **Add** next to **wazifa**.
4. Open a new chat and say **"set up my job search"**.

In a normal chat you upload files and get files back. To let Claude work in a folder on your computer, use the **Code** tab of the desktop app (paid plans).

Your screen has no Add marketplace? Download `wazifa-plugin.zip` from the [latest release](https://github.com/itsmahmoodfathi/wazifa/releases/latest) and choose **Upload plugin**.

</details>

<details>
<summary><b>Claude Code (terminal, desktop or web)</b></summary>

Paste this into Claude Code and it installs itself:
```
Install the plugin from https://github.com/itsmahmoodfathi/wazifa
```
Or type the two commands:
```
/plugin marketplace add itsmahmoodfathi/plugins
/plugin install wazifa@itsmahmoodfathi
```
Then open a new session and say **"set up my job search"**.

**On the web (claude.ai/code):** a new cloud session does not keep a plugin you installed inside another one. Add it once to your account instead: open [claude.ai/customize/plugins](https://claude.ai/customize/plugins), add the marketplace `itsmahmoodfathi/plugins`, add **wazifa**, then start a new session.

</details>

<details>
<summary><b>Codex and the ChatGPT desktop app</b></summary>

In a terminal:
```
codex plugin marketplace add itsmahmoodfathi/plugins
codex plugin add wazifa@itsmahmoodfathi
```
Then start a new session and say **"set up my job search"**.

</details>

<details>
<summary><b>Gemini CLI</b></summary>

```
gemini extensions install https://github.com/itsmahmoodfathi/wazifa
```
Then start `gemini` and say **"set up my job search"**.

</details>

<details>
<summary><b>GitHub Copilot CLI</b></summary>

```
copilot plugin marketplace add itsmahmoodfathi/plugins
copilot plugin install wazifa@itsmahmoodfathi
```

</details>

<details>
<summary><b>Cursor and other AI agents</b></summary>

With [Node.js](https://nodejs.org) installed, run this in your folder and pick your tool from the list:
```
npx skills@latest add itsmahmoodfathi/wazifa
```

</details>

<details>
<summary><b>ChatGPT on the web, Gemini app, or any other chat</b></summary>

You get the method, without the automatic install.

1. Download the skill zips you want from the [latest release](https://github.com/itsmahmoodfathi/wazifa/releases/latest).
2. **ChatGPT:** unzip them, create a Project, and add the `SKILL.md` files to it, plus `guided-setup.md` from the setup zip. **Gemini app** (personal account, on a computer): open **Skills**, **Create**, **Upload** and choose a zip as it is.
3. Say: **"Follow the SKILL.md that fits my request. Set up my job search."**

On ChatGPT Business, Enterprise and Edu you can upload each zip as a skill instead: **Plugins**, **Skills**, **Add**, **Upload from your computer**.

</details>

## First time using Claude Code?

You do not need to know the terminal, and you do not need to create any folder first.

1. Install the [Claude app](https://claude.com/download) for Windows or Mac and sign in with a paid Claude plan.
2. **Windows only:** install [Git for Windows](https://git-scm.com/download/win), keep every default answer, then restart the Claude app.
3. Open the **Code** tab and choose any folder, for example Documents.
4. Paste the install line, answer **yes** when it asks to run a command, and open a new session when it says it is done.
5. Say **"set up my job search"**. It shows a few choices, sets everything up, and tells you how to come back next time.

## Choose where it lives

The first time, say **"set up my job search"** and pick what suits you. You can change it later: say **"change my setup"**.

| Your choice | Good for | What happens |
|---|---|---|
| **On my computer** | Most people with a laptop | It creates a folder and works in it |
| **In an AI project** | Web and phone | It gives you one file to add to a Claude or ChatGPT project |
| **Both** | Laptop at home, phone outside | The folder is the main copy, and the project gets the file |
| **In a private online repository** | People who already use GitHub | It saves the files there, after your yes |
| **Just try it** | A quick look | Nothing is saved |

Your files hold your CV and salary wishes, so keep the project or repository private.

## What you can say

Talk normally, in English or Arabic. These are examples, not commands.

| Say | You get | Skill |
|---|---|---|
| "set up my job search" | your private workspace, from your CV or a 10-minute interview | [`job-search-setup`](skills/job-search-setup/SKILL.md) |
| "find jobs" | a ranked shortlist from Wuzzuf, Bayt, LinkedIn and more, without duplicates, closed posts and scams | [`find-jobs`](skills/find-jobs/SKILL.md) |
| "is this job a good fit?" | a score from 1 to 5, with proof from your CV for each requirement | [`evaluate-job`](skills/evaluate-job/SKILL.md) |
| "tailor my CV for this job" | a .docx and .pdf in English or Arabic, checked for ATS, true facts only | [`tailor-cv`](skills/tailor-cv/SKILL.md) |
| "write a message to the recruiter" | a referral ask, a LinkedIn note, a WhatsApp message or a cover letter | [`job-outreach`](skills/job-outreach/SKILL.md) |
| "prepare me for the interview" | likely questions with your own stories, a mock interview, salary talk | [`interview-and-offer`](skills/interview-and-offer/SKILL.md) |
| "what is due this week?" | your tracker, follow-up dates and a weekly review | [`track-applications`](skills/track-applications/SKILL.md) |
| "apply to this job" | all the steps for one job, stopping for your yes | [`apply-to-job`](skills/apply-to-job/SKILL.md) |
| "is this offer a scam?" | country facts, visas, quotas and warning signs, with sources | [`mena-market-guide`](skills/mena-market-guide/SKILL.md) |

## Made for this market

- **Local boards:** Wuzzuf, Forasna, Bayt, NaukriGulf, GulfTalent, LinkedIn and company career pages, in English and Arabic.
- **Local filters:** nationality quotas, professional licences, military status, relocation and visas.
- **Local money:** net or gross EGP, insurance, bonus months, and Gulf packages with housing, transport, tickets and end of service.
- **Scam checks:** visa fees, deposits, WhatsApp-only offers and unlicensed agents.
- **Arabic CVs that work:** right to left, with numbers and emails still readable.
- **Any profession:** accounting, sales, HR, engineering, operations, data, marketing and more.

Looking for tech jobs worldwide? [career-ops](https://github.com/career-ops-hq/career-ops) is a much bigger project and a great choice. Wazifa is small on purpose and knows this region.

## Honest limits

- It reads job boards the way you do. It does not mass-scrape, log in for you or get around limits, so some boards need your browser or a pasted job post.
- Country notes are a starting point, not legal or immigration advice. The skills check dates and sources, and you should too.
- An ATS check is an estimate. A person reads your CV in the end.

## Your data

Your CV, salary and applications stay in your own workspace folder, never in this repository. Keep that folder private. The plugin sends nothing by itself; the AI tool you use has its own privacy terms.

The CV builder needs Python 3 only, and uses the Chrome or Edge you already have for the PDF. No Python? The AI gives you the text and the steps for Word or Google Docs.

## Something not working?

| You see | Do this |
|---|---|
| The skill does not start | Open a **new** session or chat. In Claude Code you can also type `/reload-plugins`. |
| `git` is not found, or cloning fails, on Windows | Install [Git for Windows](https://git-scm.com/download/win), restart the app and install again. |
| "Host key verification failed" | Tell your AI: "install it over HTTPS, the steps are in the README". |
| `python3` is not found | Windows: install Python from the Microsoft Store. Mac: run `xcode-select --install`. Or tell your AI, and it helps you. |
| Something else | [Tell me here](https://github.com/itsmahmoodfathi/wazifa/issues/new/choose) which AI tool and system you use, and what you saw. |

## Update

| Tool | How |
|---|---|
| Claude app | **Plugins**, then update the plugin |
| Claude Code | `claude plugin marketplace update itsmahmoodfathi`, then `claude plugin update wazifa@itsmahmoodfathi` |
| Codex | `codex plugin marketplace upgrade`, then the `codex plugin add` line again |
| Gemini CLI | `gemini extensions update wazifa` |
| Copilot CLI | `copilot plugin update wazifa@itsmahmoodfathi` |
| Others | `npx skills@latest update` |

The first time you use it after an update, it tells you what is new and asks only what it does not know yet. It never overwrites your files.

What changed: [CHANGELOG.md](CHANGELOG.md).

## For AI assistants

If a user gives you this link with any word like "install it", "get it", "نزّلها" or "ثبّتها", they want the plugin installed in the tool you are running in. Cloning or downloading the repository is not enough. Run the lines for your tool, in a shell:

| You are | Run |
|---|---|
| Claude Code | `claude plugin marketplace add itsmahmoodfathi/plugins` then `claude plugin install wazifa@itsmahmoodfathi` |
| Codex | `codex plugin marketplace add itsmahmoodfathi/plugins` then `codex plugin add wazifa@itsmahmoodfathi` |
| Gemini CLI | `gemini extensions install https://github.com/itsmahmoodfathi/wazifa` |
| Copilot CLI | `copilot plugin marketplace add itsmahmoodfathi/plugins` then `copilot plugin install wazifa@itsmahmoodfathi` |
| Any other agent | `npx skills@latest add itsmahmoodfathi/wazifa` |

- If the marketplace is already there, update it first, then install.
- If cloning fails with "Host key verification failed", use HTTPS for that run only: put `GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=url.https://github.com/.insteadOf GIT_CONFIG_VALUE_0=git@github.com:` in front of each command. Do not change the user's git or SSH settings.
- Then tell the user to open a new session, and to say "set up my job search".
- Never ask for a password or token. This repository is public.

## Contributing and licence

Ideas and fixes are welcome, see [CONTRIBUTING.md](CONTRIBUTING.md). Free under the [MIT licence](LICENSE). More free plugins: [itsmahmoodfathi/plugins](https://github.com/itsmahmoodfathi/plugins).
