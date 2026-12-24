# Changelog

## 0.3.0 (2026-12-24)
- Guided setup: choose with clickable options where it lives (your computer, an AI project on the web or phone, both, or a private online repository), and move it later. After an update it tells you what is new and asks only new questions.

## 0.2.1 (2026-12-23)
- Fixed: an Arabic CV with many English terms was laid out left to right.

## 0.2.0 (2026-12-22)
- Works in more AI tools: Claude app, Claude Code, Codex and ChatGPT desktop, Gemini CLI, Cursor and Copilot. New pages in English and Arabic with a demo and steps for each tool.
- `outreach` is now `job-outreach`, so tools that show only the name understand it. LinkedIn notes stay under 200 characters, the free limit.
- The CV builder needs no packages, and makes the PDF with the Chrome or Edge you already have. The ATS check reads Word files without packages.
- Fixed: the ATS check missed Arabic keywords in PDFs, for example "مؤشرات الأداء".
- Fixed: four skills had a broken description, so some tools skipped them.
- Setup creates the workspace with one script on Windows, Mac and Linux, and never overwrites your files.

## 0.1.1 (2026-12-15)
- Setup creates its own folder when not started in one, and ends by telling you which folder to open next time. README: install by link, chat-app zips.

## Renamed (2026-12-15)
- Plugin and repository renamed from mena-job-search to wazifa. Install with `/plugin install wazifa@itsmahmoodfathi`. The old GitHub link forwards here.

## 0.1.0 (2026-12-15)
- First version: 9 skills (job-search-setup, find-jobs, evaluate-job, tailor-cv, outreach, interview-and-offer, track-applications, apply-to-job, mena-market-guide).
- Market notes for Egypt, Saudi Arabia, the UAE, the wider Gulf and Levant; board list; red-flag list.
- Scripts: build_cv.py (Markdown to ATS-safe .docx and .pdf, English or Arabic right-to-left), ats_check.py (English and Arabic), package_skills.py.
- Fictional sample workspace (Nour Hassan, data analyst, Cairo).
