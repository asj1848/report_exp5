"""객관식 문제 원본(.txt) -> 예상문제 HTML.

원본 형식
  @title 제목 / @sub 부제 / @note 안내 문구 (맨 위)
  ## e1 | Ⅰ. 섹션 제목        섹션 (e1~e6 = 색)
  ### 소제목                  섹션 안 소제목
  Q!=: 문제                   ! = 중요(★), = = 보기 순서 고정
  | ㄱ. ...                   <보기> 상자 한 줄
  <...>                       문제에 그대로 붙일 HTML
  + 정답 / - 오답              선택지 (5개)
  > 해설
  **강조**                    밑줄 + 굵게
보기 순서를 고정하지 않은 문제는 정답 번호가 ①~⑤에 고르게 퍼지도록 배치한다.
"""
import random
import re

CIRC = '①②③④⑤'


def _fmt(s):
    return re.sub(r'\*\*(.+?)\*\*', r'<u><b>\1</b></u>', s)


def _plain(s):
    return re.sub(r'<[^>]+>', '', s)


def parse(text):
    meta, secs, cur, q = {}, [], None, None
    for raw in text.splitlines():
        line = raw.rstrip()
        if not line.strip() or line.startswith('//'):
            continue
        if line.startswith('@'):
            k, v = line[1:].split(' ', 1)
            meta[k] = v
        elif line.startswith('## '):
            key, title = line[3:].split('|', 1)
            cur = {'key': key.strip(), 'title': title.strip(), 'items': []}
            secs.append(cur)
        elif line.startswith('### '):
            cur['items'].append(('sub', line[4:].strip()))
        elif line.startswith('Q'):
            flags, body = line[1:].split(':', 1)
            q = {'star': '!' in flags, 'fixed': '=' in flags, 'text': body.strip(),
                 'box': [], 'html': [], 'opts': [], 'ans': None, 'exp': ''}
            cur['items'].append(('q', q))
        elif line[0] in '+-' and line[1] == ' ':
            if line[0] == '+':
                q['ans'] = len(q['opts'])
            q['opts'].append(line[2:].strip())
        elif line.startswith('| '):
            q['box'].append(line[2:].strip())
        elif line.startswith('<'):
            q['html'].append(line)
        elif line.startswith('> '):
            q['exp'] = line[2:].strip()
        else:
            raise ValueError(f'알 수 없는 줄: {line}')
    return meta, secs


def arrange(secs, seed=7):
    """정답 위치를 정한다. 고정 문제는 그대로, 나머지는 ①~⑤ 개수가 고르게."""
    rng = random.Random(seed)
    qs = [q for s in secs for t, q in s['items'] if t == 'q']
    for q in qs:
        assert len(q['opts']) == 5 and q['ans'] is not None, q['text']
    count = [0] * 5
    for q in qs:
        if q['fixed']:
            count[q['ans']] += 1
    prev = []
    for q in qs:
        if q['fixed']:
            prev.append(q['ans'])
            continue
        cands = sorted(range(5), key=lambda i: (count[i], rng.random()))
        pos = next((i for i in cands if prev[-2:] != [i, i]), cands[0])
        others = [o for i, o in enumerate(q['opts']) if i != q['ans']]
        rng.shuffle(others)
        others.insert(pos, q['opts'][q['ans']])
        q['opts'], q['ans'] = others, pos
        count[pos] += 1
        prev.append(pos)
    return qs, count


def _cols(opts):
    n = max(len(_plain(o)) for o in opts)
    return 5 if n <= 11 else 3 if n <= 19 else 2 if n <= 30 else 1


def render(path):
    meta, secs = parse(path.read_text())
    qs, count = arrange(secs)
    num = 0
    body, answers, keyrows = [], [], []
    for s in secs:
        first = num + 1
        part = []
        for t, it in s['items']:
            if t == 'sub':
                part.append(f'<p class="qsub"><span class="tag">{it}</span></p>')
                continue
            num += 1
            it['n'] = num
            star = '<span class="st">★</span> ' if it['star'] else ''
            box = ''
            if it['box']:
                box = '<div class="bogi"><span class="bl">보기</span>' + ''.join(
                    f'<span>{_fmt(b)}</span>' for b in it['box']) + '</div>'
            opts = ''.join(f'<span><i>{CIRC[i]}</i> {_fmt(o)}</span>' for i, o in enumerate(it['opts']))
            part.append(f'<div class="q"><div class="qt"><span class="n">{num}.</span> {star}{_fmt(it["text"])}</div>'
                        f'{box}{"".join(it["html"])}<div class="opts c{_cols(it["opts"])}">{opts}</div></div>')
            exp = f' <span class="ex">— {_fmt(it["exp"])}</span>' if it['exp'] else ''
            answers.append((s['key'], f'<div class="a"><span class="n">{num}</span> <b>{CIRC[it["ans"]]}</b> '
                                      f'{_fmt(it["opts"][it["ans"]])}{exp}</div>'))
        body.append(f'<div class="sec {s["key"]}"><h2>{s["title"]} ({first}~{num})</h2>{"".join(part)}</div>')

    cells = [f'<td><b>{q["n"]}</b> <span class="ck">{CIRC[q["ans"]]}</span></td>' for q in qs]
    for i in range(0, len(cells), 10):
        row = cells[i:i + 10] + ['<td></td>'] * (10 - len(cells[i:i + 10]))
        keyrows.append('<tr>' + ''.join(row) + '</tr>')

    ans_html, last = [], None
    for key, a in answers:
        if key != last:
            if last:
                ans_html.append('</div>')
            title = next(s['title'] for s in secs if s['key'] == key).split('—')[0].strip()
            ans_html.append(f'<div class="sec {key}"><h3 class="ah">{title}</h3>')
            last = key
        ans_html.append(a)
    ans_html.append('</div>')

    dist = ' · '.join(f'{CIRC[i]} {c}' for i, c in enumerate(count))
    return f'''<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8"><title>{meta["title"]}</title><style>{{{{css}}}}</style></head><body>
<h1>{meta["title"]} <span style="font-size:11pt;font-weight:600;color:#6b7280">{meta.get("sub", "")}</span></h1>
<div class="sub">총 {num}문항 · 전부 5지선다 객관식 · 정답표와 해설은 뒤쪽</div>
<div class="warn">{meta.get("note", "")}</div>
{"".join(body)}
<div class="ans">
<h1 style="font-size:17pt">정답과 해설</h1>
<table class="key">{"".join(keyrows)}</table>
<p class="small" style="margin-bottom:3mm">정답 분포: {dist}</p>
{"".join(ans_html)}
</div>
</body></html>'''
