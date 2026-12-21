# Contributing

Most useful contributions:
1. **Market facts.** A correction or a new country note in `skills/mena-market-guide/references/`, with an official source link and the date you checked it.
2. **Boards.** A board that works well for a country or a career level, with who it is best for.
3. **Red flags.** A scam pattern you have seen, described so others can spot it.
4. **ATS checker.** A CV that the checker gets wrong (remove all personal data first).

Rules:
- Never include real personal data in an issue, example or pull request.
- Plain English, short sentences. Arabic examples welcome.
- Skills stay tool-neutral where possible, so they work in Claude, ChatGPT, Gemini and other assistants.

Run before a pull request:
```bash
python3 tools/privacy_check.py
python3 tools/check_repo.py     # needs: pip install pyyaml
python3 tests/run_tests.py      # needs: pip install pdfplumber
```
