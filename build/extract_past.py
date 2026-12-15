"""Extract past GATE EC questions as cropped images + official keys.
usage: python3 -I extract_past.py <pdf> <year> <outdir>
Writes <outdir>/img/<id>.png and prints JSON list to <outdir>/<year>.json
"""
import pdfplumber, re, sys, json, os
from PIL import Image, ImageOps

pdf_path, year, outdir = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(outdir + '/img', exist_ok=True)
RES = 120
HDR = re.compile(r'(GATE 20\d\d|Electronics and Communication|Organi[sz]ing Institute|General Ap+titude|^EC\b|^GA\b|Page \d|\d+\s*/\s*\d+$|END OF|Copyright)', re.I)
SECTION_LINE = re.compile(r'carry\s+(one|two)\s+mark', re.I)
NUM = r'[-‐−]?\d*\.?\d+'

def lines_of(page):
    ws = page.extract_words(keep_blank_chars=False, use_text_flow=False)
    rows = []
    for w in sorted(ws, key=lambda w: (round(w['top']), w['x0'])):
        if rows and abs(rows[-1]['top'] - w['top']) < 3:
            rows[-1]['text'] += ' ' + w['text']; rows[-1]['bottom'] = max(rows[-1]['bottom'], w['bottom']); rows[-1]['words'].append(w)
        else:
            rows.append({'top': w['top'], 'bottom': w['bottom'], 'text': w['text'], 'words': [w]})
    return rows

pdf = pdfplumber.open(pdf_path)
pages = []
for i, p in enumerate(pdf.pages):
    L = lines_of(p)
    x0, y0, x1, y1 = p.bbox
    is_key = any(re.search(r'Key', l['text']) and re.search(r'Q\.\s*No', l['text']) for l in L) or \
        sum(1 for l in L if re.match(r'^\s*\d+\s+(\d+\s+)?(MCQ|MSQ|NAT)\s', l['text'])) > 8
    # content bounds
    body = [l for l in L if not (HDR.search(l['text']) and (l['top'] < y0 + 0.12 * (y1 - y0) or l['top'] > y0 + 0.88 * (y1 - y0)))]
    ctop = body[0]['top'] - 4 if body else y0
    cbot = body[-1]['bottom'] + 4 if body else y1
    endp = [l['top'] for l in L if 'END OF' in l['text']]
    if endp: cbot = min(cbot, endp[0] - 4)
    pages.append({'p': p, 'lines': L, 'is_key': is_key, 'ctop': ctop, 'cbot': cbot, 'bbox': p.bbox, 'text': '\n'.join(l['text'] for l in L)})

# ---- markers in order
markers = []  # (page, top, n)
expected = 1
for pi, pg in enumerate(pages):
    if pg['is_key']:
        expected = 1; continue
    ws = pg['p'].extract_words()
    for w in sorted(ws, key=lambda w: (w['top'], w['x0'])):
        m = re.fullmatch(r'Q\.\s?(\d+)', w['text'])
        if not m or w['x0'] > 115: continue
        right = sorted([v for v in ws if abs(v['top'] - w['top']) < 3 and v['x0'] > w['x0']], key=lambda v: v['x0'])
        if right and right[0]['text'][0] in '–-': continue
        if any(abs(v['top'] - w['top']) < 3 and v['x0'] < w['x0'] - 1 for v in ws): continue
        n = int(m.group(1))
        if n == 1 and expected != 1:
            expected = 1
        if n >= expected and n <= expected + 4:
            markers.append({'page': pi, 'top': w['top'], 'n': n, 'gap': n != expected}); expected = n + 1

# split into section runs (restart at 1)
runs = []
for mk in markers:
    if mk['n'] == 1: runs.append([])
    runs[-1].append(mk)

# ---- keys
rows = []
for pg in pages:
    if not pg['is_key']: continue
    for l in pg['lines']:
        t = l['text'].replace('‐', '-').replace('−', '-')
        m = re.match(r'^\s*(\d+)\s+(?:\d+\s+)?(MCQ|MSQ|NAT)\s+(GA|EC(?:-\d)?)\s+(.+?)\s+([12])\s*$', t)
        if m: rows.append({'n': int(m.group(1)), 'type': m.group(2), 'sec': m.group(3), 'key': m.group(4).strip(), 'marks': int(m.group(5))})

slots = []
for run in runs:
    for k, mk in enumerate(run):
        nxt = run[k + 1] if k + 1 < len(run) else None
        if k > 0:
            for missing in range(run[k-1]['n'] + 1, mk['n']):
                slots.append((None, None, run))
        slots.append((mk, nxt, run))
print(year, 'markers', len(markers), 'runs', [len(r) for r in runs], 'keys', len(rows), file=sys.stderr)

def crop(pi, top, bot):
    pg = pages[pi]; x0, y0, x1, y1 = pg['bbox']
    top = max(top, y0); bot = min(bot, y1)
    if bot - top < 8: return None
    # stop at section-instruction lines inside region
    for l in pg['lines']:
        if top + 10 < l['top'] < bot and SECTION_LINE.search(l['text']):
            bot = l['top'] - 3
    im = pg['p'].crop((x0, top, x1, bot)).to_image(resolution=RES).original.convert('L')
    inv = ImageOps.invert(im)
    bb = inv.point(lambda v: 255 if v > 40 else 0).getbbox()
    if not bb: return None
    im = im.crop((max(bb[0] - 8, 0), max(bb[1] - 6, 0), min(bb[2] + 8, im.width), min(bb[3] + 6, im.height)))
    return im

out = []
total_rows = len(rows)
if total_rows != len(slots):
    print('WARNING count mismatch', total_rows, len(slots), file=sys.stderr)
ri = 0
for si, (mk, nxt, run) in enumerate(slots):
    if mk is None:
        out.append({'slot': si, 'n': None, 'pieces': [], 'text': ''}); continue
    # find key row: align sequentially, but account for missing markers (gaps)
    pieces = []
    if nxt and nxt['page'] == mk['page']:
        pieces.append(crop(mk['page'], mk['top'] - 4, nxt['top'] - 4))
    else:
        pieces.append(crop(mk['page'], mk['top'] - 4, pages[mk['page']]['cbot']))
        last = nxt['page'] if nxt else mk['page'] + 1
        if nxt and nxt['gap']: last = mk['page']  # missing questions between: don't span
        for pi in range(mk['page'] + 1, min(last, mk['page'] + 2) + 1):
            if pi >= len(pages) or pages[pi]['is_key']: break
            if nxt and pi == nxt['page']:
                if nxt['top'] - pages[pi]['ctop'] > 25: pieces.append(crop(pi, pages[pi]['ctop'], nxt['top'] - 4))
                break
            elif not nxt:
                # last question of section: include next page only if it has no markers and is not a new section
                if any(m['page'] == pi for m in markers): break
                pieces.append(crop(pi, pages[pi]['ctop'], pages[pi]['cbot']))
            else:
                pieces.append(crop(pi, pages[pi]['ctop'], pages[pi]['cbot']))
    pieces = [p for p in pieces if p is not None]
    out.append({'slot': si, 'n': mk['n'], 'gap': mk['gap'], 'page': mk['page'] + 1, 'pieces': pieces,
                'text': None})

# text for classification
for o, (mk, nxt, run) in zip(out, slots):
    if mk is None: continue
    pg = pages[mk['page']]
    txt = []
    for pi in range(mk['page'], (nxt['page'] if nxt else mk['page']) + 1):
        for l in pages[pi]['lines']:
            if pi == mk['page'] and l['top'] < mk['top'] - 2: continue
            if nxt and pi == nxt['page'] and l['top'] >= nxt['top'] - 2: continue
            txt.append(l['text'])
    o['text'] = ' '.join(txt)[:1500]

json.dump({'rows': rows, 'slots': [{k: v for k, v in o.items() if k != 'pieces'} for o in out]}, open(f'{outdir}/{year}.raw.json', 'w'), indent=0, ensure_ascii=False)
# save images
for o in out:
    if not o['pieces']: continue
    W = max(p.width for p in o['pieces']); H = sum(p.height for p in o['pieces']) + 10 * (len(o['pieces']) - 1)
    c = Image.new('L', (W, H), 255); y = 0
    for p in o['pieces']: c.paste(p, (0, y)); y += p.height + 10
    c = c.quantize(colors=8, dither=Image.Dither.NONE)
    c.save(f"{outdir}/img/{year}-{o['slot']:03d}.png", optimize=False, bits=4)
