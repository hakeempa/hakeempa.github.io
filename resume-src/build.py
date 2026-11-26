"""Build the three résumé PDFs in ../assets from one template.

Usage:  python resume-src/build.py
Edit the content in resumes.py, then run this. It writes an HTML file per résumé
next to this script and prints each to PDF with headless Chrome or Edge.
"""
import html
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from resumes import COMMON, RESUMES  # noqa: E402

ASSETS = os.path.join(HERE, '..', 'assets')

BROWSERS = [
    r'C:\Program Files\Google\Chrome\Application\chrome.exe',
    r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe',
    'google-chrome', 'chromium', 'msedge',
]

CSS = """
@page { size: A4; margin: 14mm 15mm 14mm 15mm; }
* { box-sizing: border-box; margin: 0; padding: 0; }
body { font-family: Arial, Helvetica, sans-serif; font-size: 10pt; line-height: 1.28; color: #1b1b1b; }
h1 { font-size: 22pt; color: #1F3A5F; letter-spacing: 0.01em; line-height: 1.1; }
.headline { margin-top: 3pt; font-size: 11pt; font-weight: 700; }
.focus { margin-top: 1pt; font-size: 10pt; color: #1F3A5F; }
.contact { margin-top: 4pt; font-size: 9.5pt; }
.contact a { color: inherit; text-decoration: none; }
h2 { margin-top: 9pt; padding-bottom: 2pt; border-bottom: 1px solid #1F3A5F; color: #1F3A5F; font-size: 10.5pt; letter-spacing: 0.03em; text-transform: uppercase; break-after: avoid; }
p.summary { margin-top: 5pt; }
ul { margin-top: 4pt; padding-left: 13pt; }
li { margin-top: 1pt; }
.skills li b { font-weight: 700; }
.job, .proj { margin-top: 6pt; break-inside: avoid; }
.row { display: flex; justify-content: space-between; gap: 12pt; }
.title { font-weight: 700; }
.meta { font-style: italic; }
.right { white-space: nowrap; }
.langs { margin-top: 4pt; }
"""


def e(text):
    return html.escape(text, quote=False)


def bullets(items):
    return '<ul>' + ''.join(f'<li>{e(i)}</li>' for i in items) + '</ul>'


def render(r):
    c = COMMON
    out = [f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{e(c["name"])} | {e(r["focus"])}</title><style>{CSS}</style></head><body>']
    out.append(f'<h1>{e(c["name"])}</h1>')
    out.append(f'<p class="headline">{e(c["headline"])}</p>')
    out.append(f'<p class="focus">{e(r["focus"])}</p>')
    out.append(f'<p class="contact">{e(r.get("location", c["location"]))} | {e(c["phone"])} | {e(c["email"])} | {e(" | ".join(c["links"]))}</p>')

    out.append('<h2>Professional Summary</h2>')
    out.append(f'<p class="summary">{e(r["summary"])}</p>')

    out.append(f'<h2>{e(r.get("skills_title", "Skills"))}</h2><ul class="skills">')
    for label, items in r['skills']:
        out.append(f'<li><b>{e(label)}:</b> {e(items)}</li>')
    out.append('</ul>')

    out.append('<h2>Professional Experience</h2>')
    for job in r['experience']:
        out.append('<div class="job">')
        out.append(f'<div class="row"><span class="title">{e(job["title"])}</span><span class="right">{e(job["dates"])}</span></div>')
        out.append(f'<div class="meta">{e(job["org"])}</div>')
        if job.get('bullets'):
            out.append(bullets(job['bullets']))
        out.append('</div>')

    out.append('<h2>Projects</h2>')
    for p in r['projects']:
        out.append('<div class="proj">')
        right = f'<span class="right">{e(p["site"])}</span>' if p.get('site') else ''
        out.append(f'<div class="row"><span class="title">{e(p["name"])}</span>{right}</div>')
        out.append(f'<div class="meta">{e(p["meta"])}</div>')
        out.append(bullets(p['bullets']))
        out.append('</div>')

    out.append('<h2>Education</h2>')
    out.append(bullets(c['education']))
    out.append('<h2>Certifications</h2>')
    out.append(bullets(c['certifications']))
    out.append('<h2>Awards and Leadership</h2>')
    out.append(bullets(c['awards']))
    out.append('<h2>Languages</h2>')
    out.append(f'<p class="langs">{e(c["languages"])}</p>')
    out.append('</body></html>')
    return '\n'.join(out)


def find_browser():
    for b in BROWSERS:
        if os.path.isfile(b) or shutil.which(b):
            return b
    sys.exit('No Chrome or Edge found to print the PDFs.')


def main():
    browser = find_browser()
    for r in RESUMES:
        page = os.path.join(HERE, r['file'] + '.html')
        with open(page, 'w', encoding='utf-8', newline='\n') as f:
            f.write(render(r))
        pdf = os.path.abspath(os.path.join(ASSETS, r['file'] + '.pdf'))
        url = 'file:///' + page.replace('\\', '/')
        subprocess.run([browser, '--headless=new', '--disable-gpu', '--no-pdf-header-footer',
                        f'--print-to-pdf={pdf}', url], check=True,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print('wrote', os.path.relpath(pdf))


if __name__ == '__main__':
    main()
