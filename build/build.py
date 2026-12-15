import sys, json, random, math, re, os, copy
sys.path.insert(0, os.path.dirname(__file__))
from common import REG, FIXED, sig, mcq_num
import math_, net, ss, dev, analog, digital, control, comm, em, ga
from topics import TOPICS, SEC_ORDER

OUT = sys.argv[1]
PAST = sys.argv[2]
os.makedirs(OUT, exist_ok=True)


def gen(name, seed):
    random.seed(seed)
    t = REG[name]
    q = t['fn']()
    q.update(sec=t['sec'], topic=t['topic'], marks=t['marks'], tpl=name)
    return q


def check(q):
    assert q['type'] in ('mcq', 'msq', 'nat'), q
    if q['type'] in ('mcq', 'msq'):
        assert len(q['opts']) == 4 and len(set(q['opts'])) == 4, (q.get('tpl'), q['opts'])
        assert q['ans'] and all(c in 'ABCD' for c in q['ans'])
        if q['type'] == 'mcq':
            assert len(q['ans']) == 1
    else:
        assert isinstance(q['ans'], (int, float)) and math.isfinite(q['ans']), q
    assert q['sec'] in TOPICS and q['topic'] in TOPICS[q['sec']]['topics'], (q['sec'], q['topic'])


# ---------- practice bank ----------
bank = []
seen = set()
for name in sorted(REG):
    made = 0
    for k in range(40):
        q = gen(name, f"bank-{name}-{k}")
        if q['q'] in seen:
            continue
        seen.add(q['q']); check(q)
        q['id'] = f"o-{name}-{made}"
        q['src'] = 'Original'
        bank.append(q); made += 1
        if made >= 6:
            break
for i, f in enumerate(FIXED):
    q = dict(f)
    if q['type'] == 'nat':
        q['ans'] = float(q['ans'])
        if q['tol'] is None:
            q['tol'] = 0
    q['id'] = f"f-{q['sec']}-{i}"; q['src'] = 'Original'
    check(q); bank.append(q)

# ---------- mocks ----------
PLAN = {'ga': (5, 5), 'math': (3, 5), 'net': (3, 3), 'ss': (2, 4), 'dev': (2, 3), 'analog': (2, 4),
        'digital': (3, 3), 'control': (2, 3), 'comm': (4, 3), 'em': (4, 2)}
assert sum(a for a, b in PLAN.values()) == 30 and sum(b for a, b in PLAN.values()) == 35
assert sum(a + 2 * b for a, b in PLAN.values()) == 100

tpl_use = {n: 0 for n in REG}
fix_use = {i: 0 for i in range(len(FIXED))}


def to_mcq(q, rnd):
    """convert NAT question to MCQ using numeric distractors"""
    v = q['ans']
    fac = [0.5, 2, 1.5, 0.75, 1.25, 4, 0.25]
    rnd.shuffle(fac)
    wr = [v * f for f in fac] + [-v, v + 1, v - 1]
    unit = ''
    random.seed(rnd.random())
    m = mcq_num(q['q'].replace('______', '').replace(' is .', ' is').replace('  ', ' ').rstrip(), v, wr)
    q2 = dict(q); q2.update(type='mcq', q=re.sub(r'\s*\((rounded|up to)[^)]*\)', '', m['q']).rstrip(' .') + ':', opts=m['opts'], ans=m['ans'])
    q2.pop('tol', None)
    return q2


mocks = []
for mi in range(10):
    rnd = random.Random(f"mock-{mi}")
    qs = []
    for sec in SEC_ORDER:
        n1, n2 = PLAN[sec]
        used = set()
        for marks, n in ((1, n1), (2, n2)):
            # fixed share
            fpool = [i for i, f in enumerate(FIXED) if f['sec'] == sec and f['marks'] == marks and fix_use[i] < (3 if sec == 'ga' else 2)]
            nfix = min(len(fpool), (n + 1) // 2 if sec == 'ga' else max(1, n // 3))
            tpool = [nm for nm, t in REG.items() if t['sec'] == sec and t['marks'] == marks]
            if sec == 'ga':
                nfix = min(len(fpool), 3 if marks == 1 else 2)
            picks = []
            fpool.sort(key=lambda i: (fix_use[i], rnd.random()))
            for i in fpool[:nfix]:
                fix_use[i] += 1
                q = dict(FIXED[i]); q['id'] = f"m{mi+1}-f{i}"
                if q['type'] == 'nat' and q['tol'] is None:
                    q['tol'] = 0
                picks.append(q)
            # avoid same topic twice when possible
            tpool.sort(key=lambda nm: (tpl_use[nm], rnd.random()))
            topics_here = {p['topic'] for p in picks}
            cand = [nm for nm in tpool if nm not in used]
            while len(picks) < n:
                if not cand:
                    cand = [nm for nm, t in REG.items() if t['sec'] == sec and nm not in used]
                    cand.sort(key=lambda nm: (tpl_use[nm], rnd.random()))
                    if not cand:
                        break
                mu = min(tpl_use[x] for x in cand)
                pref = [nm for nm in cand if REG[nm]['topic'] not in topics_here and tpl_use[nm] <= mu + 1] or cand
                nm = pref[0]; cand.remove(nm); used.add(nm); tpl_use[nm] += 1
                q = gen(nm, f"mock-{mi}-{nm}-{tpl_use[nm]}")
                q['marks'] = marks
                q['id'] = f"m{mi+1}-{nm}"
                topics_here.add(q['topic'])
                picks.append(q)
            assert len(picks) == n, (mi, sec, marks, len(picks))
            qs += picks
    # type balancing: target ~ 35% NAT (subject) by converting some NAT to MCQ
    for q in qs:
        q.setdefault('src', 'Original')
    nat_idx = [i for i, q in enumerate(qs) if q['type'] == 'nat']
    target_nat = 22
    rnd.shuffle(nat_idx)
    for i in nat_idx[:max(0, len(nat_idx) - target_nat)]:
        qs[i] = to_mcq(qs[i], rnd)
    # order: GA first (1-mark then 2-mark), then subject: 1-mark then 2-mark (like GATE)
    ga_q = [q for q in qs if q['sec'] == 'ga']
    sub = [q for q in qs if q['sec'] != 'ga']
    ga_q.sort(key=lambda q: q['marks'])
    sub.sort(key=lambda q: (q['marks'], {'mcq': 0, 'msq': 1, 'nat': 2}[q['type']]))
    qs = ga_q + sub
    for q in qs:
        check(q)
    assert len(qs) == 65 and sum(q['marks'] for q in qs) == 100
    mocks.append({'id': f"mock{mi+1}", 'title': f"Full mock {mi+1}", 'questions': qs})

# ---------- past papers ----------
def _score(t, kws):
    sc = 0
    for k in kws:
        k = k.lower()
        pat = r'(?<![a-z])' + re.escape(k) + (r'' if k.endswith(('-', ' ')) or len(k) > 7 else r'(?![a-z])')
        sc += len(re.findall(pat, t)) * (2 if len(k) > 6 else 1)
    return sc


def classify(text, sec_hint):
    t = re.sub(r'\b([A-Z]) (?=[a-z])', r'\1', text).lower()
    secs = ['ga'] if sec_hint == 'ga' else SEC_ORDER[1:]
    best = (None, None, 0)
    for sec in secs:
        for tk, tv in TOPICS[sec]['topics'].items():
            s = _score(t, tv['kw'])
            if s > best[2]:
                best = (sec, tk, s)
    if not best[0]:
        return ('ga', 'reasoning') if sec_hint == 'ga' else ('mixed', 'mixed')
    return best[:2]


def parse_key(key, typ):
    key = key.replace('‐', '-').replace('−', '-').strip()
    if key.upper() == 'MTA':
        return {'dropped': True}
    if typ == 'NAT':
        rngs = []
        for part in re.split(r'\s*(?:;|OR)\s*', key):
            m = re.match(r'(-?[\d.]+)\s*(?:to|:)\s*(-?[\d.]+)', part)
            if m:
                a, b = float(m.group(1)), float(m.group(2))
                rngs.append([min(a, b), max(a, b)])
        assert rngs, key
        return {'ranges': rngs}
    alts = [re.sub(r'[^A-D]', '', a) for a in re.split(r'\s+OR\s+', key)]
    if typ == 'MCQ':
        return {'accept': sorted(set(''.join(alts)))} if len(alts) == 1 else {'accept': sorted(set(''.join(alts)))}
    return {'accept_sets': [''.join(sorted(a)) for a in alts]}


LAB = {}
_M = {'L': 'linalg', 'C': 'calculus', 'D': 'diffeq', 'V': 'vector', 'X': 'complex', 'P': 'prob'}
_S = {'n': ('net', {'c': 'circuit', 'a': 'ac', 't': 'transient', '2': 'twoport'}), 's': ('ss', {'l': 'lti', 'c': 'ct', 'd': 'dt'}),
      'd': ('dev', {'b': 'bands', 't': 'transport', 'p': 'pn', 'j': 'bjt', 'm': 'mos', 'o': 'opto'}),
      'a': ('analog', {'d': 'diode', 'a': 'amp', 'o': 'opamp'}),
      'g': ('digital', {'n': 'numbers', 'c': 'comb', 's': 'seq', 'a': 'adc', 'm': 'memory', 'o': 'comporg'}),
      'c': ('control', {'b': 'basics', 't': 'transient', 's': 'stability', 'r': 'rootlocus', 'f': 'freq', 'x': 'statespace'}),
      'k': ('comm', {'r': 'random', 'a': 'analog', 'i': 'info', 'd': 'digital'}),
      'e': ('em', {'m': 'maxwell', 'w': 'waves', 't': 'tline', 'g': 'waveguide', 'a': 'antenna', 'f': 'fiber'})}
for line in open(os.path.join(os.path.dirname(__file__), 'labels.txt')):
    parts = line.split()
    if not parts: continue
    pre = parts[0]
    for tok in parts[1:]:
        m = re.match(r'(\d+)(\w+)', tok); n, code = int(m.group(1)), m.group(2)
        LAB[f"{pre}q{n}"] = ('ga', {'v': 'verbal', 'q': 'quant', 'r': 'reasoning'}[code[1]]) if code[0] == 'G' else ('math', _M[code]) if code in _M else (_S[code[0]][0], _S[code[0]][1][code[1]])
past = []
for y in ['2016', '2018', '2022', '2023', '2024']:
    raw = json.load(open(f"{PAST}/{y}.raw.json"))
    rows, slots = raw['rows'], raw['slots']
    assert len(rows) == len(slots), y
    sets = 3 if y == '2016' else 1
    per = len(rows) // sets
    for i, (r, s) in enumerate(zip(rows, slots)):
        if s['n'] is None:
            continue
        img = f"{y}-{i:03d}.png"
        if not os.path.exists(f"{PAST}/img/{img}"):
            continue
        setno = i // per + 1
        qno = i % per + 1
        sec, topic = classify(s['text'] or '', 'ga' if r['sec'] == 'GA' else 'ec')
        pid = f"p{y}s{setno}q{qno}"
        if True:
            assert pid in LAB, pid
            sec, topic = LAB[pid]
        k = parse_key(r['key'], r['type'])
        if r['type'] == 'MCQ' and 'accept' in k and len(k['accept']) > 1:
            pass
        src = f"GATE EC {y}" + (f" (Set {setno})" if sets > 1 else '')
        past.append({'id': f"p{y}s{setno}q{qno}", 'src': src, 'year': int(y), 'set': setno, 'qno': qno,
                     'sec': sec, 'topic': topic, 'type': r['type'].lower(), 'marks': r['marks'], 'img': 'img/' + img,
                     'key': k, 'keytext': r['key'], 'paperq': s['n'], 'kw': (s['text'] or '')[:300]})

json.dump({'topics': TOPICS, 'order': SEC_ORDER}, open(f"{OUT}/topics.json", 'w'), ensure_ascii=False, separators=(',', ':'))
json.dump(bank, open(f"{OUT}/bank.json", 'w'), ensure_ascii=False, separators=(',', ':'))
json.dump(mocks, open(f"{OUT}/mocks.json", 'w'), ensure_ascii=False, separators=(',', ':'))
json.dump(past, open(f"{OUT}/past.json", 'w'), ensure_ascii=False, separators=(',', ':'))

from collections import Counter
print('bank', len(bank), Counter(q['sec'] for q in bank))
print('past', len(past), Counter(q['sec'] for q in past), 'dropped', sum(1 for p in past if p['key'].get('dropped')))
print('mock types', [Counter(q['type'] for q in m['questions']) for m in mocks][:3])
print('max tpl', sorted(tpl_use.items(), key=lambda x:-x[1])[:6])
print('tpl use', sorted(Counter(tpl_use.values()).items()), 'fixed use', sorted(Counter(fix_use.values()).items()))
