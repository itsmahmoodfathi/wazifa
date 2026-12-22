#!/usr/bin/env python3
"""ATS check for a CV in English or Arabic (.pdf, .docx, .md or .txt).

Checks what most applicant tracking systems and recruiter searches trip on:
text that can be read, contact details in the body, standard section headings, layout risks (tables, text boxes,
images, columns, header-only contact), date formats, length, odd characters, and coverage of the job's keywords.

Usage:
  python3 ats_check.py "Nour Hassan CV.pdf" --keywords keywords.txt
  python3 ats_check.py cv.docx cv.pdf --keywords "Power BI, SQL, stakeholder management" --min-coverage 75 --out ats-report.md
keywords: a file with one phrase per line, or a comma-separated list. Lines starting with # are ignored.
Exit code 1 when any check FAILS, so it can run in a loop until clean.
Word and text files need only Python. A PDF needs one free reader: "pip install pdfplumber" (or pypdf, or the
pdftotext tool). Without one, the PDF row says NOT CHECKED and the other files are still checked. MIT licence.
"""
import argparse
import re
import shutil
import subprocess
import sys
import unicodedata
import zipfile
from pathlib import Path
from xml.etree import ElementTree

TASHKEEL = re.compile('[' + chr(0x64B) + '-' + chr(0x652) + chr(0x670) + chr(0x640) + ']')
BIDI = re.compile('[' + chr(0x200E) + chr(0x200F) + chr(0x202A) + '-' + chr(0x202E) + chr(0x2066) + '-' + chr(0x2069) + ']')
ARABIC = re.compile('[\u0600-\u06ff\ufb50-\ufdff\ufe70-\ufefc]')
SHAPES = re.compile('[\ufb50-\ufdff\ufe70-\ufefc]+')
LTR_RUN = re.compile('[A-Za-z0-9](?:[^\u0600-\u060b\u060d-\u06ff\ufb50-\ufdff\ufe70-\ufefc]*[A-Za-z0-9])?')
LOOKALIKE = str.maketrans({0x06BE: 'ه', 0x06C1: 'ه', 0x06CC: 'ي', 0x06A9: 'ك'})  # Persian and Urdu twins that PDFs use
EMAIL = re.compile(r'[\w.+-]+@[\w-]+\.[\w.-]+')
PHONE = re.compile(r'(\+\d{1,3}[\s-]?)?\(?\d{2,4}\)?[\s-]?\d{3,4}[\s-]?\d{3,4}')
HEADINGS = {
    'experience': ['experience', 'work experience', 'professional experience', 'employment history', 'career history',
                   'الخبرات', 'الخبرة', 'الخبرة العملية', 'الخبرات العملية', 'الخبرات المهنية'],
    'education': ['education', 'academic background', 'education and training', 'التعليم', 'المؤهلات', 'المؤهل الدراسي', 'المؤهلات العلمية'],
    'skills': ['skills', 'core skills', 'technical skills', 'key skills', 'competencies', 'المهارات', 'المهارات الأساسية', 'المهارات التقنية'],
    'summary': ['summary', 'profile', 'professional summary', 'about', 'الملخص', 'نبذة', 'الملخص المهني', 'نبذة عني'],
}
MONTH = r'(jan|feb|mar|apr|may|jun|jul|aug|sep|sept|oct|nov|dec)[a-z]*\.?'
DATE_STYLES = {
    'Mon YYYY': re.compile(rf'\b{MONTH}\s+\d{{4}}\b', re.I),
    'MM/YYYY': re.compile(r'\b(0?[1-9]|1[0-2])[/.-](19|20)\d{2}\b'),
    'YYYY only': re.compile(r'(?<![/\d.-])\b(19|20)\d{2}\s*[-–]\s*((19|20)\d{2}|present|current|now)\b', re.I),
}


def norm(text):
    text = TASHKEEL.sub('', BIDI.sub('', text.lower()))
    text = re.sub('[إأآٱ]', 'ا', text).replace('ة', 'ه').replace('ى', 'ي')
    text = text.translate(LOOKALIKE)
    text = text.replace(' ', ' ')
    return re.sub(r'\s+', ' ', text)


def logical(line):
    """A PDF line as drawn from left to right, back to reading order when it has Arabic."""
    if not ARABIC.search(line):
        return line
    return LTR_RUN.sub(lambda m: m.group(0)[::-1], line[::-1])


def read_pdf(path):
    info = {'pages': None, 'images': 0}
    try:
        import pdfplumber
        with pdfplumber.open(path) as pdf:
            info['pages'] = len(pdf.pages)
            info['images'] = sum(len(p.images) for p in pdf.pages)
            text = '\n'.join((p.extract_text() or '') for p in pdf.pages)
        text = '\n'.join(logical(line) for line in text.splitlines())
    except ImportError:
        if shutil.which('pdftotext'):
            text = subprocess.run(['pdftotext', path, '-'], capture_output=True, encoding='utf-8', errors='replace').stdout
        else:
            try:
                from pypdf import PdfReader
            except ImportError:
                return None, info
            r = PdfReader(path)
            info['pages'] = len(r.pages)
            text = '\n'.join((p.extract_text() or '') for p in r.pages)
    # PDFs store Arabic as joined letter shapes: turn them back into plain letters
    text = SHAPES.sub(lambda m: unicodedata.normalize('NFKC', m.group(0)), text)
    return BIDI.sub(' ', text), info


def read_docx(path):
    """Read a Word file with Python only: body text, header and footer text, layout risks."""
    w = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
    marks = {w + 'tab': '\t', w + 'br': '\n'}

    def lines(xml):
        return [''.join(marks.get(e.tag) or e.text or '' for e in p.iter() if e.tag == w + 't' or e.tag in marks)
                for p in ElementTree.fromstring(xml).iter(w + 'p')]

    with zipfile.ZipFile(path) as z:
        raw = z.read('word/document.xml')
        header = [x for n in z.namelist() if re.match(r'word/(header|footer)\d*\.xml$', n) for x in lines(z.read(n)) if x.strip()]
    xml = raw.decode('utf-8', 'ignore')
    cols = [int(n) for n in re.findall(r'<w:cols[^>]*w:num="(\d+)"', xml)]
    info = {
        'tables': len(re.findall(r'<w:tbl[ >]', xml)),
        'textboxes': xml.count('<w:txbxContent'),
        'images': xml.count('<w:drawing') + xml.count('<w:pict'),
        'columns': max(cols) if cols else 1,
        'header_text': '\n'.join(header),
    }
    return BIDI.sub(' ', '\n'.join(lines(raw))), info


def read_any(path):
    ext = Path(path).suffix.lower()
    if ext == '.pdf':
        return read_pdf(path)
    if ext == '.docx':
        return read_docx(path)
    return Path(path).read_text(encoding='utf-8-sig'), {}


def load_keywords(arg):
    if not arg:
        return []
    p = Path(arg)
    raw = p.read_text(encoding='utf-8-sig').splitlines() if p.is_file() else arg.split(',')
    out = []
    for k in raw:
        k = re.sub(r'^\s*[-*\d.)]+\s*', '', k).strip()
        if k and not k.startswith('#'):
            out.append(k)
    return out


def has_phrase(haystack, phrase):
    n = norm(phrase)
    # some PDF readers return the joined letter lam-alef the wrong way round
    return any(re.search(r'(?<![\w])' + re.escape(x) + r'(?:s|es|d|ed|ing)?(?![\w])', haystack) for x in {n, n.replace('لا', 'ال')})


def check(path, keywords, min_cov):
    rows = []  # (level, check, detail)
    text, info = read_any(path)
    if text is None:
        return [('WARN', 'NOT CHECKED', 'no PDF reader on this computer. Run: python3 -m pip install pdfplumber, or check the .docx instead.')]
    t = norm(text)
    words = len(re.findall(r'\w+', text))

    if len(text.strip()) < 300:
        rows.append(('FAIL', 'Readable text', f'only {len(text.strip())} characters could be read; the file may be an image or scanned. Export from Word or Google Docs as PDF.'))
    else:
        rows.append(('PASS', 'Readable text', f'{words} words'))

    top = text[: max(400, len(text) // 6)]
    email_ok, phone_ok = EMAIL.search(top), PHONE.search(top)
    header = info.get('header_text', '')
    if email_ok and phone_ok:
        rows.append(('PASS', 'Contact in body', 'email and phone near the top'))
    elif header and (EMAIL.search(header) or PHONE.search(header)):
        rows.append(('FAIL', 'Contact in body', 'contact details are only in the page header or footer; many ATS skip headers. Move them into the body.'))
    else:
        missing = [n for n, ok in (('email', email_ok), ('phone', phone_ok)) if not ok]
        rows.append(('FAIL', 'Contact in body', f'missing near the top: {", ".join(missing)}'))

    lines = [norm(l).strip(' :') for l in text.splitlines() if l.strip()]
    found = {k for k, names in HEADINGS.items() if any(l in [norm(n) for n in names] for l in lines)}
    for k in ('experience', 'education', 'skills'):
        if k not in found:
            rows.append(('FAIL', f'Heading: {k}', f'no standard "{k}" heading found as its own line (for example: {", ".join(HEADINGS[k][:2])} / {HEADINGS[k][-1]})'))
    if {'experience', 'education', 'skills'} <= found:
        rows.append(('PASS', 'Standard headings', ', '.join(sorted(found))))

    if info.get('tables'):
        rows.append(('WARN', 'Tables', f'{info["tables"]} table(s). Some ATS read tables out of order; use plain lines.'))
    if info.get('textboxes'):
        rows.append(('FAIL', 'Text boxes', f'{info["textboxes"]} text box(es). Most ATS skip text in boxes.'))
    if info.get('columns', 1) > 1:
        rows.append(('FAIL', 'Columns', f'{info["columns"]}-column layout. Use one column.'))
    if info.get('images'):
        rows.append(('WARN', 'Images', f'{info["images"]} image(s) (photo, icons or logos). Text inside images is not read. A photo is fine only where the employer asks for one.'))
    if info.get('pages') and info['pages'] > 2:
        rows.append(('WARN', 'Length', f'{info["pages"]} pages. Two is the usual limit; one under five years of experience.'))

    month_near = re.compile(MONTH + r'\s*$', re.I)
    styles = []
    for name, rx in DATE_STYLES.items():
        hits = [m for m in rx.finditer(text) if name != 'YYYY only' or not month_near.search(text[max(0, m.start() - 6):m.start()])]
        if hits:
            styles.append(name)
    if len(styles) > 1:
        rows.append(('WARN', 'Date format', f'mixed date styles ({", ".join(styles)}). Pick one, for example "Jan 2024 - Present".'))
    elif styles:
        rows.append(('PASS', 'Date format', styles[0]))

    odd = sorted({c for c in text if 0xE000 <= ord(c) <= 0xF8FF or ord(c) in (0xFB01, 0xFB02)})
    pua = [c for c in odd if ord(c) not in (0xF0B7, 0xF0A7, 0xF076)]  # Symbol-font bullets are harmless
    if pua:
        rows.append(('WARN', 'Odd characters', f'icon-font or ligature characters found ({len(pua)} kinds); they can read as garbage in an ATS.'))
    if '—' in text:
        rows.append(('INFO', 'Em dashes', f'{text.count(chr(0x2014))} em dash(es). Recruiters increasingly read them as AI-written; consider commas or a hyphen.'))

    if keywords:
        hit = [k for k in keywords if has_phrase(t, k)]
        miss = [k for k in keywords if k not in hit]
        cov = round(100 * len(hit) / len(keywords))
        level = 'PASS' if cov >= min_cov else 'FAIL'
        rows.append((level, 'Keyword coverage', f'{cov}% ({len(hit)}/{len(keywords)}), target {min_cov}%'))
        if miss:
            rows.append(('INFO', 'Missing keywords', '; '.join(miss) + '. Add only the ones that are true for you, in the exact wording of the post.'))

    return rows


def main():
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, 'reconfigure'):  # Windows consoles cannot always print Arabic
            stream.reconfigure(encoding='utf-8', errors='replace')
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('files', nargs='+')
    ap.add_argument('--keywords', help='file with one phrase per line, or a comma-separated list')
    ap.add_argument('--min-coverage', type=int, default=70)
    ap.add_argument('--out', help='also write the report to this Markdown file')
    a = ap.parse_args()
    keywords = load_keywords(a.keywords)
    report, failed = [], False
    for f in a.files:
        rows = check(f, keywords, a.min_coverage)
        failed |= any(r[0] == 'FAIL' for r in rows)
        report.append(f'## ATS check: {Path(f).name}\n')
        report.append('| Result | Check | Detail |\n|---|---|---|')
        report += [f'| {lvl} | {name} | {detail} |' for lvl, name, detail in rows]
        report.append('')
    report.append('Overall: ' + ('FAIL, fix the FAIL rows and run again.' if failed else 'PASS. Read WARN rows and decide.'))
    out = '\n'.join(report)
    print(out)
    if a.out:
        Path(a.out).write_text(out + '\n', encoding='utf-8')
    sys.exit(1 if failed else 0)


if __name__ == '__main__':
    main()
