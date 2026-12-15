import math, random, cmath

REG = {}  # template registry: key -> dict(sec, topic, marks, fn)
FIXED = []  # fixed handwritten questions


def tpl(sec, topic, marks, typ=None):
    def deco(fn):
        REG[fn.__name__] = dict(sec=sec, topic=topic, marks=marks, fn=fn, name=fn.__name__)
        return fn
    return deco


def fixed(sec, topic, marks, typ, q, opts=None, ans=None, read='', concept='', steps=None, trap='', tol=None):
    FIXED.append(dict(sec=sec, topic=topic, marks=marks, type=typ, q=q, opts=opts, ans=ans, read=read,
                      concept=concept, steps=steps or [], trap=trap, tol=tol))


SUP = str.maketrans('-0123456789', '⁻⁰¹²³⁴⁵⁶⁷⁸⁹')


def coef(c, v):
    """coefficient c times variable string v, hiding 1"""
    return (v if c == 1 else ('-' + v if c == -1 else f"{c}{v}"))


def sig(x, n=3):
    """format number to n significant figures, trimming zeros"""
    if x != 0 and (abs(x) >= 1e6 or abs(x) < 1e-3):
        e = int(math.floor(math.log10(abs(x))))
        m = x / 10 ** e
        ms = f"{m:.{max(n-1,0)}f}".rstrip('0').rstrip('.')
        return (f"{ms}×10" if ms not in ('1', '-1') else ('10' if ms == '1' else '-10')) + str(e).translate(SUP)
    if isinstance(x, int) or (abs(x - round(x)) < 1e-9 and abs(x) < 1e7):
        return str(int(round(x)))
    if x == 0:
        return '0'
    d = n - int(math.floor(math.log10(abs(x)))) - 1
    d = max(d, 0)
    s = f"{x:.{d}f}"
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s


def mcq(q, correct, distractors, **kw):
    """correct, distractors: strings. Returns dict with opts shuffled and ans letter."""
    opts = [correct]
    for d in distractors:
        if d not in opts:
            opts.append(d)
    k = 1
    while len(opts) < 4:
        opts.append(f"None of these ({k})" if False else _pad(opts, k)); k += 1
    opts = opts[:4]
    random.shuffle(opts)
    return dict(type='mcq', q=q, opts=opts, ans='ABCD'[opts.index(correct)], **kw)


def _pad(opts, k):
    return f"none of the above" if k == 1 else f"cannot be determined" if k == 2 else f"zero"


def mcq_num(q, val, wrongs, unit='', **kw):
    """numeric MCQ: val + wrong numeric values; formatted with sig()"""
    c = sig(val) + unit
    ds = []
    for w in wrongs:
        s = sig(w) + unit
        if s != c and s not in ds:
            ds.append(s)
    # fill extra distractors if needed
    f = [1.5, 0.5, 2, 0.75, 1.25, -1]
    i = 0
    while len(ds) < 3:
        s = sig(val * f[i]) + unit if val != 0 else sig(f[i]) + unit
        if s != c and s not in ds:
            ds.append(s)
        i += 1
    return mcq(q, c, ds[:3], **kw)


def nat(q, val, tol=None, **kw):
    if tol is None:
        tol = max(abs(val) * 0.01, 0.01)
    return dict(type='nat', q=q, ans=round(val, 6), tol=round(tol, 6), **kw)


def msq(q, opts, correct_idx, **kw):
    """opts list, correct_idx list of indices (in given order). Shuffle."""
    order = list(range(len(opts)))
    random.shuffle(order)
    new = [opts[i] for i in order]
    ans = ''.join(sorted('ABCD'[order.index(i)] for i in correct_idx))
    return dict(type='msq', q=q, opts=new, ans=ans, **kw)


def choice(*a):
    return random.choice(a)


def par(a, b):
    return a * b / (a + b)


def eng(x, unit):
    """engineering format"""
    if x == 0:
        return '0 ' + unit
    pre = [(1e9, 'G'), (1e6, 'M'), (1e3, 'k'), (1, ''), (1e-3, 'm'), (1e-6, 'μ'), (1e-9, 'n'), (1e-12, 'p')]
    for f, p in pre:
        if abs(x) >= f * 0.9999:
            return sig(x / f) + ' ' + p + unit
    return sig(x / 1e-12) + ' p' + unit
