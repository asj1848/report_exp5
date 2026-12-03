"""summary / hw_all / hw_summary / hw_questions .html, questions.txt(객관식, mcq.py) -> PDF.

사용법: python3 build.py <Pretendard woff2 폴더> <출력 폴더>
(폰트: npm i pretendard → node_modules/pretendard/dist/web/static/woff2)
"""
import re
import subprocess
import sys
from pathlib import Path

import figs
import mcq

here = Path(__file__).parent
fontdir, out = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
css = (here / 'style.css').read_text().replace('FONTDIR', fontdir.as_uri())

JS = """
const {chromium} = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage();
  for (const [src, dst] of JSON.parse(process.argv[1])) {
    await p.goto('file://' + src);
    await p.evaluate(() => document.fonts.ready);
    await p.pdf({path: dst, format: 'A4', printBackground: true, preferCSSPageSize: true,
      displayHeaderFooter: true, headerTemplate: '<span></span>',
      footerTemplate: '<div style="width:100%;text-align:center;font-size:7pt;color:#9ca3af"><span class="pageNumber"></span> / <span class="totalPages"></span></div>'});
  }
  await b.close();
})();
"""

EQ = ('<svg class="eq" viewBox="0 0 20 12"><path d="M1,4 H18 L13.5,.8 M19,8 H2 L6.5,11.2" fill="none" '
      'stroke="currentColor" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/></svg>')

jobs = []
DOCS = (('summary', '예비보고서 발표 요약본.pdf'), ('questions', '예비보고서 발표 예상문제.pdf'),
        ('hw_all', '실험1~5 과제 모음.pdf'), ('hw_summary', '과제 요약본.pdf'), ('hw_questions', '과제 예상문제.pdf'), ('odap', '오답노트.pdf'),
        ('cram', '시험 직전 1장 요약.pdf'))
for name, pdf in DOCS:
    src = mcq.render(here / 'questions.txt') if name == 'questions' else (here / f'{name}.html').read_text()
    html = src.replace('{{css}}', css)
    html = re.sub(r'\{\{fig:(\w+)\}\}', lambda m: figs.render(m.group(1)), html)
    html = html.replace('⇌', EQ)
    tmp = out / f'_{name}.html'
    tmp.write_text(html)
    jobs.append([str(tmp), str(out / pdf)])

import json
subprocess.run(['node', '-e', JS, '--', json.dumps(jobs)], check=True)
for tmp, _ in jobs:
    Path(tmp).unlink()
