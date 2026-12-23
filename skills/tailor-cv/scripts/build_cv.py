#!/usr/bin/env python3
"""Build an ATS-safe CV (.docx and .pdf) from a CV written in Markdown. Nothing to install: Python only,
plus the Chrome or Edge already on the computer (or LibreOffice) for the PDF.

Input format (the same as profile/master-cv.md):
  ## Contact            lines "- Name: ...", "- Email: ...", "- Phone: ...", "- City, Country: ...", "- LinkedIn: ..."
  ## Summary            plain paragraph
  ## Experience         "### Title | Company | City | Mon YYYY - Present" then "- bullet" lines
  ## Any other section  "###" sub-items, bullets and paragraphs
Arabic CVs: write the same structure with Arabic text; the document switches to right-to-left when most section headings or most text is Arabic.
A "### ..." item that contains "(hidden)" is skipped. HTML comments are ignored.

Usage: python3 build_cv.py cv.md --out "Firstname Lastname CV" [--font Arial] [--size 10.5] [--no-pdf]
MIT licence.
"""
import argparse
import html
import os
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape, quoteattr

ARABIC = re.compile('[\u0600-\u06ff\u0750-\u077f\ufb50-\ufdff\ufe70-\ufeff]')
CONTACT_HEADINGS = {'contact', 'contact details', 'بيانات التواصل', 'التواصل', 'معلومات الاتصال'}
SKILL_HEADINGS = {'skills', 'المهارات'}
LRE, POP = chr(0x202A), chr(0x202C)  # keep a phone, email or link left-to-right inside an Arabic line
EMPTY_VALUE = re.compile(r'^\s*-?\s*[^:]{0,40}:\s*$')
W = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'


def is_arabic_text(text):
    """Arabic section headings decide it: a CV full of English tool names is still an Arabic CV."""
    heads = [h for h in re.findall(r'^##? (?!#)(.+)$', text, re.M) if h.strip().lower() not in CONTACT_HEADINGS]
    if heads and sum(1 for h in heads if ARABIC.search(h)) * 2 > len(heads):
        return True
    letters = re.findall('[A-Za-z\u0600-\u06ff]', text)
    return bool(letters) and sum(1 for c in letters if ARABIC.match(c)) / len(letters) > 0.5


# ---------- Markdown to a list of blocks: (kind, [(text, bold), ...])

def parse(md):
    md = re.sub(r'<!--.*?-->', '', md, flags=re.S)
    sections, current = [], None
    for raw in md.splitlines():
        line = raw.rstrip()
        if line.startswith('# '):
            continue  # document title, not printed
        if line.startswith('## '):
            current = {'title': line[3:].strip(), 'items': []}
            sections.append(current)
        elif current is not None and line.strip():
            current['items'].append(line)
    return sections


def contact_block(items):
    fields = {}
    for line in items:
        m = re.match(r'^\s*-\s*([^:]+):\s*(.+)$', line)
        if m and m.group(2).strip():
            key = re.sub(r'\s*\(.*\)', '', m.group(1)).strip().lower()
            fields[key] = m.group(2).strip()
    name = fields.pop('name', '') or fields.pop('الاسم', '')
    order = ['city, country', 'المدينة', 'phone', 'الهاتف', 'email', 'البريد', 'البريد الإلكتروني',
             'linkedin', 'portfolio or github', 'portfolio', 'github']
    rest = [fields.pop(k) for k in order if k in fields]
    return name, rest + list(fields.values())


def inline(text):
    """**bold** inside a line becomes a bold run."""
    return [(p[2:-2], True) if p.startswith('**') and p.endswith('**') and len(p) > 4 else (p, False)
            for p in re.split(r'(\*\*[^*]+\*\*)', text) if p]


def role_runs(line, rtl):
    parts = [x.strip() for x in line.split('|') if x.strip()]
    runs = [(parts[0], True)] if parts else []
    if len(parts) > 1:
        runs.append((('، ' if rtl else ', ') + ' | '.join(parts[1:]), False))
    return runs


def blocks(md, rtl):
    out = []
    for section in parse(md):
        title = section['title']
        if title.lower() in CONTACT_HEADINGS:
            name, rest = contact_block(section['items'])
            if name:
                out.append(('name', [(name, True)]))
            if rest:
                shown = [f if not rtl or ARABIC.search(f) else LRE + f + POP for f in rest]
                out.append(('contact', [(' | '.join(shown), False)]))
            continue
        body, skip = [], False
        for item in section['items']:
            if EMPTY_VALUE.match(item) or item.strip() == '-':
                continue
            if item.startswith('### '):
                skip = '(hidden)' in item.lower()
                runs = role_runs(item[4:], rtl)
                if runs and not skip:
                    body.append(('role', runs))
            elif skip:
                continue
            elif re.match(r'^\s*[-*]\s+', item):
                text = re.sub(r'^\s*[-*]\s+', '', item)
                m = re.match(r'^([^:]{2,30}):\s+(.+)$', text)
                if m and title.lower() in SKILL_HEADINGS:
                    body.append(('bullet', [(m.group(1) + ': ', True)] + inline(m.group(2))))
                else:
                    body.append(('bullet', inline(text)))
            else:
                body.append(('text', inline(item.strip())))
        if body:
            out.append(('heading', [(title if rtl else title.upper(), True)]))
            out += body
    return out


# ---------- .docx (plain WordprocessingML, one column, real heading styles)

# kind: size change, space before, space after, paragraph style
STYLE = {'name': (8, 0, 2, 'Title'), 'contact': (0, 0, 6, None), 'heading': (1.5, 8, 3, 'Heading1'),
         'role': (0, 5, 1, 'Heading2'), 'bullet': (0, 0, 1, None), 'text': (0, 0, 2, None)}


def docx_paragraph(kind, runs, font, size, rtl):
    extra, before, after, style = STYLE[kind]
    # the order of these elements is fixed by the Word format
    ppr = f'<w:pStyle w:val="{style}"/>' if style else ''
    if kind in ('heading', 'role'):
        ppr += '<w:keepNext/>'
    if kind == 'heading':
        ppr += '<w:pBdr><w:bottom w:val="single" w:sz="6" w:space="1" w:color="808080"/></w:pBdr>'
    if rtl:
        ppr += '<w:bidi/>'
    ppr += f'<w:spacing w:before="{before * 20}" w:after="{after * 20}"/>'
    if kind == 'bullet':
        ppr += '<w:ind w:left="284" w:hanging="128"/>'
        runs = [('- ', False)] + runs
    half = int((size + extra) * 2)
    fonts = ''.join(f' w:{a}={quoteattr(font)}' for a in ('ascii', 'hAnsi', 'eastAsia', 'cs'))
    xml = ''
    for text, bold in runs:
        rpr = f'<w:rFonts{fonts}/>'
        rpr += '<w:b/><w:bCs/>' if bold else '<w:b w:val="0"/><w:bCs w:val="0"/>'
        rpr += f'<w:sz w:val="{half}"/><w:szCs w:val="{half}"/>'
        if rtl and ARABIC.search(text):
            rpr += '<w:rtl/>'
        xml += f'<w:r><w:rPr>{rpr}</w:rPr><w:t xml:space="preserve">{escape(text)}</w:t></w:r>'
    return f'<w:p><w:pPr>{ppr}</w:pPr>{xml}</w:p>'


def write_docx(path, items, font, size, rtl):
    body = ''.join(docx_paragraph(k, r, font, size, rtl) for k, r in items)
    name = next((r[0][0] for k, r in items if k == 'name'), 'CV')
    head = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
    rel = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'
    pkg = 'http://schemas.openxmlformats.org/package/2006'
    ct = 'application/vnd.openxmlformats-officedocument.wordprocessingml'
    styles = ''
    for sid, label, level in (('Title', 'Title', ''), ('Heading1', 'heading 1', '0'), ('Heading2', 'heading 2', '1')):
        outline = f'<w:pPr><w:outlineLvl w:val="{level}"/></w:pPr>' if level else ''
        styles += (f'<w:style w:type="paragraph" w:styleId="{sid}"><w:name w:val="{label}"/>'
                   f'<w:basedOn w:val="Normal"/><w:qFormat/>{outline}</w:style>')
    files = {
        '[Content_Types].xml':
            f'<Types xmlns="{pkg}/content-types">'
            '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
            '<Default Extension="xml" ContentType="application/xml"/>'
            f'<Override PartName="/word/document.xml" ContentType="{ct}.document.main+xml"/>'
            f'<Override PartName="/word/styles.xml" ContentType="{ct}.styles+xml"/>'
            '<Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/></Types>',
        '_rels/.rels':
            f'<Relationships xmlns="{pkg}/relationships">'
            f'<Relationship Id="rId1" Type="{rel}/officeDocument" Target="word/document.xml"/>'
            f'<Relationship Id="rId2" Type="{pkg}/relationships/metadata/core-properties" Target="docProps/core.xml"/></Relationships>',
        'word/_rels/document.xml.rels':
            f'<Relationships xmlns="{pkg}/relationships"><Relationship Id="rId1" Type="{rel}/styles" Target="styles.xml"/></Relationships>',
        'word/styles.xml':
            f'<w:styles xmlns:w="{W}"><w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/>'
            f'<w:qFormat/></w:style>{styles}</w:styles>',
        'docProps/core.xml':
            f'<cp:coreProperties xmlns:cp="{pkg}/metadata/core-properties" xmlns:dc="http://purl.org/dc/elements/1.1/">'
            f'<dc:title>{escape(name)} CV</dc:title><dc:creator>{escape(name)}</dc:creator></cp:coreProperties>',
        # A4, margins 1.8 cm top and bottom, 2 cm at the sides
        'word/document.xml':
            f'<w:document xmlns:w="{W}"><w:body>{body}<w:sectPr><w:pgSz w:w="11906" w:h="16838"/>'
            '<w:pgMar w:top="1021" w:right="1134" w:bottom="1021" w:left="1134" w:header="567" w:footer="567" w:gutter="0"/>'
            f'<w:cols w:space="708"/>{"<w:bidi/>" if rtl else ""}</w:sectPr></w:body></w:document>',
    }
    with zipfile.ZipFile(path, 'w', zipfile.ZIP_DEFLATED) as z:
        for part, xml in files.items():
            z.writestr(part, head + xml)


# ---------- .pdf (the same blocks as HTML, printed by a browser that is already installed)

def find_browser():
    for name in ('google-chrome', 'google-chrome-stable', 'chromium', 'chromium-browser', 'microsoft-edge', 'chrome', 'msedge'):
        if shutil.which(name):
            return shutil.which(name)
    spots = [f'/Applications/{a}.app/Contents/MacOS/{a}' for a in ('Google Chrome', 'Microsoft Edge', 'Chromium', 'Brave Browser')]
    for key in ('PROGRAMFILES', 'PROGRAMFILES(X86)', 'LOCALAPPDATA'):
        if os.environ.get(key):
            spots.append(os.path.join(os.environ[key], 'Google', 'Chrome', 'Application', 'chrome.exe'))
            spots.append(os.path.join(os.environ[key], 'Microsoft', 'Edge', 'Application', 'msedge.exe'))
    return next((s for s in spots if os.path.isfile(s)), None)


def to_html(items, font, size, rtl):
    tags = {'name': 'h1', 'contact': 'p class="contact"', 'heading': 'h2', 'role': 'h3', 'bullet': 'p class="b"', 'text': 'p'}
    rows = []
    for kind, runs in items:
        text = '- ' if kind == 'bullet' else ''
        for t, bold in runs:
            text += f'<b>{html.escape(t)}</b>' if bold else html.escape(t)
        text = text.replace(LRE, '<bdi dir="ltr">').replace(POP, '</bdi>')
        rows.append(f'<{tags[kind]}>{text}</{tags[kind].split()[0]}>')
    css = (f'@page{{size:A4;margin:1.8cm 2cm}}body{{margin:0;font:{size}pt/1.25 "{font}",Arial,sans-serif;color:#000}}'
           f'h1,h2,h3,p{{margin:0;font-size:inherit;font-weight:400}}h1{{font-size:{size + 8}pt;margin-bottom:2pt}}'
           f'h2{{font-size:{size + 1.5}pt;margin:9pt 0 4pt;border-bottom:.75pt solid #808080;padding-bottom:1pt;break-after:avoid}}'
           'h3{margin:6pt 0 1pt;break-after:avoid}p{margin-bottom:2pt}.contact{margin-bottom:6pt}'
           '.b{margin-bottom:1.5pt;padding-inline-start:.45cm;text-indent:-.61em;break-inside:avoid}')
    lang, way = ('ar', 'rtl') if rtl else ('en', 'ltr')
    return f'<!doctype html><html lang="{lang}" dir="{way}"><meta charset="utf-8"><title>CV</title><style>{css}</style>' + '\n'.join(rows)


def write_pdf(docx, pdf, page):
    exe = find_browser()
    if exe:
        tmp = tempfile.mkdtemp()
        try:
            src = Path(tmp) / 'cv.html'
            src.write_text(page, encoding='utf-8')
            subprocess.run([exe, '--headless=new', '--disable-gpu', '--no-first-run', f'--user-data-dir={Path(tmp) / "profile"}',
                            '--no-pdf-header-footer', f'--print-to-pdf={pdf.resolve()}', src.as_uri()], capture_output=True, timeout=90)
        except (subprocess.TimeoutExpired, OSError):
            pass
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
        if pdf.is_file():
            return True
    soffice = shutil.which('soffice') or shutil.which('libreoffice')
    if soffice:
        subprocess.run([soffice, '--headless', '--convert-to', 'pdf', '--outdir', str(docx.parent), str(docx)], capture_output=True)
    return pdf.is_file()


def main():
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, 'reconfigure'):  # Windows consoles cannot always print Arabic
            stream.reconfigure(encoding='utf-8', errors='replace')
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('markdown')
    ap.add_argument('--out', required=True, help='output path without extension, e.g. "applications/2026-12 Acme - Analyst/Nour Hassan CV"')
    ap.add_argument('--font', default='Arial', help='an ATS-safe system font: Arial, Calibri, Cambria, Times New Roman')
    ap.add_argument('--size', type=float, default=10.5)
    ap.add_argument('--no-pdf', action='store_true')
    a = ap.parse_args()
    text = Path(a.markdown).read_text(encoding='utf-8-sig')
    rtl = is_arabic_text(text)
    items = blocks(text, rtl)
    if not items:
        sys.exit('no CV sections found: the file needs "## Contact", "## Experience" and so on (see profile/master-cv.md)')
    docx, pdf = Path(a.out + '.docx'), Path(a.out + '.pdf')
    docx.parent.mkdir(parents=True, exist_ok=True)
    write_docx(docx, items, a.font, a.size, rtl)
    print(f'docx: {docx}')
    if a.no_pdf:
        return
    if pdf.exists():
        pdf.unlink()  # never leave an older PDF next to a newer .docx
    if write_pdf(docx, pdf, to_html(items, a.font, a.size, rtl)):
        print(f'pdf: {pdf}')
    else:
        print('pdf: skipped, no Chrome, Edge or LibreOffice found. Open the .docx in Word or Google Docs and export it as PDF.')


if __name__ == '__main__':
    main()
