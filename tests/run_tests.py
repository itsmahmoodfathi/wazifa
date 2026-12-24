#!/usr/bin/env python3
"""Test the setup, CV and ATS scripts with the fictional sample, in English and Arabic. Any system.
Usage: python3 tests/run_tests.py      Needs: pip install pdfplumber (only to read the PDFs back)
"""
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CV = ROOT / "skills/tailor-cv/scripts"
JOB = next((ROOT / "examples/sample-workspace/applications").glob("*Example Telecom*"))
ARABIC = ROOT / "tests/cv-ar.md"
KEYWORDS_AR = "Power BI, SQL Server, تحليل البيانات, مؤشرات الأداء, لوحات المتابعة"


def py(script, *args, code=0):
    p = subprocess.run([sys.executable, str(script), *map(str, args)], capture_output=True, text=True, encoding="utf-8")
    assert p.returncode == code, f"{Path(script).name}: exit {p.returncode}, expected {code}\n{p.stdout}\n{p.stderr}"
    return p.stdout


def main():
    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)
        ws = tmp / "my wazifa"
        new = ROOT / "skills/job-search-setup/scripts/new_workspace.py"
        py(new, ws)
        for f in ("AGENTS.md", "CLAUDE.md", ".gemini/settings.json", "profile/PROFILE.md", "applications/TRACKER.md"):
            assert (ws / f).is_file(), f
        (ws / "profile/PROFILE.md").write_text("mine", encoding="utf-8")
        assert "(0 files added)" in py(new, ws)
        assert (ws / "profile/PROFILE.md").read_text(encoding="utf-8") == "mine", "setup overwrote a file"
        print("ok   workspace")

        # one packed file for AI projects, and back again
        wf = ROOT / "skills/job-search-setup/scripts/workspace_file.py"
        one, back = tmp / "Wazifa workspace.md", tmp / "على الكمبيوتر"
        (ws / "SETUP.md").write_text("- Plugin version: 0\n", encoding="utf-8")
        py(wf, "pack", ws, one, "AGENTS.md", "SETUP.md", "sources.md", "profile", "applications")
        py(wf, "pack", ws, one, "AGENTS.md", "SETUP.md", "sources.md", "profile", "applications")
        assert "(8 files added)" in py(wf, "unpack", one, back)
        assert (back / "profile/PROFILE.md").read_text(encoding="utf-8").strip() == "mine"
        (back / "SETUP.md").write_text("changed", encoding="utf-8")
        assert "kept yours, the packed one is different: SETUP.md" in py(wf, "unpack", one, back)
        assert (back / "SETUP.md").read_text(encoding="utf-8") == "changed", "unpack overwrote a file"
        (tmp / "bad.md").write_text("===== FILE: ../../evil.md =====\nx\n", encoding="utf-8")
        py(wf, "unpack", tmp / "bad.md", back, code=1)
        assert not (tmp.parent / "evil.md").exists(), "wrote outside the folder"
        print("ok   one packed file, both ways")

        for name, md, kw in (("Nour Hassan CV", JOB / "cv.md", JOB / "keywords.txt"), ("Arabic CV", ARABIC, KEYWORDS_AR)):
            out = tmp / name
            print("    ", py(CV / "build_cv.py", md, "--out", out).strip().replace("\n", " | "))
            files = [out.with_suffix(".docx")] + [p for p in [out.with_suffix(".pdf")] if p.exists()]
            py(CV / "ats_check.py", *files, "--keywords", kw, "--min-coverage", 100 if md == ARABIC else 70)
            print(f"ok   {name}: {len(files)} file(s) pass the ATS check")
        mixed = tmp / "mixed.md"  # an Arabic CV that is mostly English tool names
        mixed.write_text("## الملخص\nمحلل بيانات\n\n## المهارات\n- " + "Power BI, SQL Server, Python, " * 5, encoding="utf-8")
        py(CV / "build_cv.py", mixed, "--out", tmp / "Mixed", "--no-pdf")
        with zipfile.ZipFile(tmp / "Mixed.docx") as z:
            assert "<w:bidi/>" in z.read("word/document.xml").decode("utf-8"), "Arabic CV was laid out left to right"
        print("ok   Arabic CV with many English terms")
        if "--need-pdf" in sys.argv:
            assert (tmp / "Arabic CV.pdf").exists(), "no PDF was made"
        py(CV / "ats_check.py", JOB / "cv.md", "--keywords", "SAP, Oracle, payroll", code=1)
        print("ok   missing keywords fail")


if __name__ == "__main__":
    main()
