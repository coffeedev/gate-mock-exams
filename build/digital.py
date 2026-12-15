from common import *
import itertools, struct
S = 'digital'


@tpl(S, 'numbers', 1)
def g_twos():
    v = random.randint(-120, -5)
    b = format(v & 0xFF, '08b')
    return nat(f"The 8-bit two's-complement number <code>{b}</code> represents the decimal value ______.", v, tol=0,
               read="MSB = 1 ⇒ negative in two's complement. Don't read it as unsigned.",
               concept="Value = −128·b₇ + Σ bᵢ2ⁱ (i < 7). Or: invert, add 1, negate.",
               steps=[f"Unsigned value = {v & 0xFF}.", f"Signed = {v & 0xFF} − 256 = {v}."],
               trap=f"Reading it as unsigned ({v & 0xFF}) or as sign-magnitude ({-(abs(v) if False else int(b[1:],2))}).")


@tpl(S, 'numbers', 2)
def g_float():
    sign = choice(0, 1); e = random.randint(124, 131); m = random.choice([0, 0x400000, 0x200000, 0x600000, 0x100000])
    bits = (sign << 31) | (e << 23) | m
    val = struct.unpack('>f', struct.pack('>I', bits))[0]
    h = format(bits, '08X')
    return nat(f"The IEEE-754 single-precision number with hexadecimal representation <code>{h}</code> has decimal value ______.", val, tol=abs(val) * 0.001,
               read="Split the 32 bits: 1 sign, 8 exponent (bias 127), 23 fraction with hidden leading 1.",
               concept="Value = (−1)^s × 1.f × 2^(e−127).",
               steps=[f"Binary: {format(bits,'032b')}.", f"s = {sign}, e = {e} ⇒ exponent {e-127}, fraction = {sig(m/2**23)}.", f"Value = {'−' if sign else ''}{sig(1+m/2**23)} × 2^{e-127} = {sig(val,5)}."],
               trap="Forgetting the hidden 1 or the bias of 127.")


@tpl(S, 'numbers', 1)
def g_hex():
    v = random.randint(0x100, 0xFFF)
    return nat(f"The hexadecimal number <code>{v:X}</code> in decimal is ______.", v, tol=0,
               read="Positional weights in base 16.",
               concept="Σ dᵢ 16ⁱ, with A=10 … F=15.",
               steps=[" + ".join(f"{int(c,16)}×16^{i}" for i, c in reversed(list(enumerate(reversed(f'{v:X}'))))) + f" = {v}."],
               trap="Treating letters A–F as 1–6.")


def _minterms(f, n):
    return [i for i in range(2 ** n) if f(*[(i >> (n - 1 - k)) & 1 for k in range(n)])]


def _primes(ms, n, dc=()):
    ones = set(ms) | set(dc)
    imps = set()
    for mask in itertools.product([0, 1, None], repeat=n):
        cells = [i for i in range(2 ** n) if all(mask[k] is None or ((i >> (n - 1 - k)) & 1) == mask[k] for k in range(n))]
        if all(c in ones for c in cells):
            imps.add(mask)
    def covers(a, b):
        return all(x is None or x == y for x, y in zip(a, b))
    primes = [p for p in imps if not any(q != p and covers(q, p) for q in imps)]
    return primes


def _cells(p, n):
    return {i for i in range(2 ** n) if all(p[k] is None or ((i >> (n - 1 - k)) & 1) == p[k] for k in range(n))}


def _min_cover(ms, n, dc=()):
    primes = _primes(ms, n, dc)
    best = None
    for r in range(1, len(primes) + 1):
        for comb in itertools.combinations(primes, r):
            if set(ms) <= set().union(*[_cells(p, n) for p in comb]):
                lits = sum(sum(1 for x in p if x is not None) for p in comb)
                if best is None or (r, lits) < (best[0], best[1]):
                    best = (r, lits, comb)
        if best:
            return best, primes
    return best, primes


def _term(p, names):
    s = ''.join(names[k] + ("'" if v == 0 else '') for k, v in enumerate(p) if v is not None)
    return s or '1'


@tpl(S, 'comb', 2)
def g_kmap():
    n = 4
    while True:
        ms = sorted(random.sample(range(16), random.randint(5, 9)))
        dc = sorted(random.sample([i for i in range(16) if i not in ms], choice(0, 2)))
        (r, lits, comb), primes = _min_cover(ms, n, dc)
        if 2 <= r <= 4:
            break
    expr = ' + '.join(_term(p, 'ABCD') for p in comb)
    dtxt = f" + d({', '.join(map(str, dc))})" if dc else ''
    return nat(f"$F(A,B,C,D)=\\sum m({', '.join(map(str, ms))}){dtxt}$. The number of product terms in a minimal sum-of-products form of $F$ is ______.", r, tol=0,
               read="Plot minterms on a 4-variable K-map (Gray-code order). Don't-cares may be used to enlarge groups but need not be covered.",
               concept="Minimal SOP = fewest prime implicants that cover all 1s; essential prime implicants first.",
               steps=[f"Prime implicants: {', '.join(_term(p,'ABCD') for p in primes)}.", f"A minimal cover: F = {expr}.", f"Number of terms = {r}."],
               trap="Being forced to cover don't-care cells — they are optional.")


@tpl(S, 'comb', 1)
def g_truth_count():
    fs = [("A\\bar B + BC", lambda a, b, c: (a and not b) or (b and c)),
          ("A \\oplus B \\oplus C", lambda a, b, c: a ^ b ^ c),
          ("AB + \\bar A C", lambda a, b, c: (a and b) or ((not a) and c)),
          ("\\overline{A+B}+C", lambda a, b, c: (not (a or b)) or c),
          ("AB + BC + CA", lambda a, b, c: (a and b) or (b and c) or (c and a))]
    e, f = random.choice(fs)
    val = len(_minterms(f, 3))
    return nat(f"For $F={e}$, the number of input combinations of $(A,B,C)$ for which $F=1$ is ______.", val, tol=0,
               read="Count rows of the 8-row truth table where F = 1. Count each product term's cells but avoid double counting overlaps.",
               concept="A product term with k literals out of n variables covers 2^(n−k) minterms; use inclusion–exclusion or a truth table.",
               steps=[f"Minterms: {_minterms(f,3)}.", f"Count = {val}."],
               trap="Double-counting minterms shared by two terms.")


@tpl(S, 'comb', 1)
def g_mux():
    N = choice(8, 16, 32, 64)
    return nat(f"The minimum number of 2:1 multiplexers required to build a {N}:1 multiplexer is ______.", N - 1, tol=0,
               read="Build a tree: each 2:1 MUX reduces the number of candidate inputs by one.",
               concept="An N:1 tree of 2:1 MUXes uses N/2 + N/4 + … + 1 = N − 1 units.",
               steps=[f"{N} − 1 = {N-1}."], trap="Using log₂N (that is the number of select lines).")


@tpl(S, 'seq', 1)
def g_counter():
    N = random.randint(5, 100)
    k = math.ceil(math.log2(N))
    return nat(f"The minimum number of flip-flops needed to build a mod-{N} binary counter is ______.", k, tol=0,
               read="Need at least N distinct states.",
               concept="k flip-flops give 2ᵏ states ⇒ k = ⌈log₂N⌉.",
               steps=[f"2^{k-1} = {2**(k-1)} < {N} ≤ 2^{k} = {2**k} ⇒ k = {k}."],
               trap="Rounding log₂N down.")


@tpl(S, 'seq', 1)
def g_johnson():
    n = choice(3, 4, 5, 6); kind = choice('Johnson (twisted-ring)', 'ring')
    val = 2 * n if kind.startswith('J') else n
    return nat(f"A {n}-bit {kind} counter cycles through ______ distinct states.", val, tol=0,
               read="Know the state count of each shift-register counter.",
               concept="Ring counter (one-hot): n states. Johnson counter (inverted feedback): 2n states.",
               steps=[f"States = {val}."], trap="Mixing up ring (n) and Johnson (2n).")


@tpl(S, 'seq', 2)
def g_timing():
    tcq = choice(0.5, 1, 2); tc = choice(5, 8, 10, 12); ts = choice(0.5, 1, 2); skew = choice(0, 0.5, 1)
    T = tcq + tc + ts - skew
    f = 1000 / T
    return nat(f"In a synchronous circuit, clock-to-Q delay is {tcq} ns, the worst combinational path is {tc} ns, setup time is {ts} ns, and the capturing flip-flop's clock arrives {skew} ns later than the launching one (positive skew). The maximum clock frequency (in MHz) is ______ (rounded to one decimal).", f, tol=f * 0.01,
               read="Max frequency comes from the setup constraint on the critical path. Positive skew gives the data extra time.",
               concept="T_min = t_cq + t_comb + t_setup − t_skew; f_max = 1/T_min.",
               steps=[f"T_min = {tcq} + {tc} + {ts} − {skew} = {sig(T)} ns.", f"f_max = 1000/{sig(T)} = {sig(f,4)} MHz."],
               trap="Adding skew instead of subtracting (positive skew helps setup, hurts hold).")


@tpl(S, 'seq', 2)
def g_hold():
    tcq = choice(0.3, 0.5); tmin = choice(0.1, 0.2, 0.4); th = choice(0.3, 0.5, 0.8); skew = choice(0, 0.4, 0.6)
    slack = tcq + tmin - th - skew
    ok = slack >= 0
    c = 'Hold is met' if ok else 'Hold is violated'
    return mcq(f"Clock-to-Q (min) = {tcq} ns, shortest combinational path = {tmin} ns, hold time = {th} ns, and clock skew (capture later than launch) = {skew} ns. Which statement is correct?",
               f"{c}; slack = {sig(slack)} ns", [f"{'Hold is violated' if ok else 'Hold is met'}; slack = {sig(-slack)} ns", f"{c}; slack = {sig(slack+2*skew)} ns", "Hold depends on the clock period"],
               read="Hold checks the SHORTEST path in the SAME clock edge — the clock period does not appear.",
               concept="Hold slack = t_cq,min + t_comb,min − t_hold − t_skew ≥ 0.",
               steps=[f"Slack = {tcq} + {tmin} − {th} − {skew} = {sig(slack)} ns ⇒ {c.lower()}."],
               trap="Thinking a slower clock fixes hold violations — it doesn't.")


@tpl(S, 'adc', 1)
def g_dac():
    n = choice(4, 8); Vref = choice(5, 10, 8)
    code = random.randint(1, 2 ** n - 1)
    val = Vref * code / 2 ** n
    return nat(f"An {n}-bit R-2R ladder DAC with $V_{{ref}}={Vref}$ V (output $V_{{ref}}\\cdot D/2^{n}$) receives the input code <code>{format(code, f'0{n}b')}</code>. The output voltage (in V) is ______ (rounded to three decimals).", val, tol=0.005,
               read="Convert the binary code to decimal D first, then scale.",
               concept="Binary-weighted DAC: V_o = V_ref·D/2ⁿ; LSB step = V_ref/2ⁿ.",
               steps=[f"D = {code}.", f"V_o = {Vref}×{code}/{2**n} = {sig(val,4)} V."],
               trap="Dividing by 2ⁿ − 1 when the stated relation uses 2ⁿ.")


@tpl(S, 'adc', 2)
def g_adc():
    n = choice(8, 10, 12); Vfs = choice(5, 10, 3.3)
    kind = choice('step', 'sqnr')
    if kind == 'step':
        val = Vfs / 2 ** n * 1000
        return nat(f"An {n}-bit ADC has a full-scale range of {Vfs} V. Its quantization step (in mV) is ______ (rounded to three decimals).", val, tol=val * 0.01,
                   read="Quantization step = full-scale range / number of levels.",
                   concept="Δ = V_FS/2ⁿ; maximum quantization error = Δ/2.",
                   steps=[f"Δ = {Vfs}/2^{n} = {sig(val,4)} mV."], trap="Confusing step size with max error Δ/2.")
    val = 6.02 * n + 1.76
    return nat(f"An ideal {n}-bit ADC is driven by a full-scale sinusoid. Its signal-to-quantization-noise ratio (in dB) is ______ (rounded to one decimal).", val, tol=0.2,
               read="Full-scale sinusoidal input ⇒ the standard 6.02n + 1.76 dB result.",
               concept="SQNR = 6.02n + 1.76 dB (each extra bit adds ≈ 6 dB).",
               steps=[f"6.02×{n} + 1.76 = {sig(val,4)} dB."], trap="Using 6n alone.")


@tpl(S, 'memory', 1)
def g_memory():
    a = random.randint(10, 20); w = choice(8, 16, 32)
    val = 2 ** a * w / 8 / 1024
    return nat(f"A memory chip has {a} address lines and a {w}-bit data bus. Its capacity (in KB, 1 KB = 1024 bytes) is ______.", val, tol=0,
               read="Address lines give the number of locations; data width gives bits per location.",
               concept="Capacity = 2^(address lines) × word width.",
               steps=[f"2^{a} = {2**a} locations × {w//8} bytes = {2**a*w//8} bytes = {sig(val)} KB."],
               trap="Forgetting to convert bits to bytes.")


@tpl(S, 'comporg', 2)
def g_pipeline():
    k = choice(4, 5, 6); n = choice(20, 50, 100, 10)
    S_ = n * k / (k + n - 1)
    return nat(f"A non-pipelined processor takes {k} equal stage-times per instruction. A {k}-stage pipeline with the same stage time (no stalls) executes {n} instructions. The speed-up is ______ (rounded to two decimals).", S_, tol=0.02,
               read="Pipeline time = fill time (k cycles) + one cycle per remaining instruction.",
               concept="Speed-up = nk / (k + n − 1) → k as n → ∞.",
               steps=[f"Non-pipelined: {n}×{k} = {n*k} cycles.", f"Pipelined: {k} + {n} − 1 = {k+n-1} cycles.", f"Speed-up = {sig(S_,4)}."],
               trap="Answering k directly — that is only the limit for very large n.")


@tpl(S, 'comporg', 2)
def g_cpi():
    f = choice(0.2, 0.25, 0.3); p = choice(2, 3); br = choice(0.1, 0.2, 0.15); bp = choice(1, 2)
    cpi = 1 + f * p + br * bp
    return nat(f"In an ideal 5-stage pipeline (CPI = 1), {sig(f*100)}% of instructions are loads that cause a {p}-cycle stall, and {sig(br*100)}% are branches that cause a {bp}-cycle penalty. The effective CPI is ______ (rounded to two decimals).", cpi, tol=0.01,
               read="Stalls add to the ideal CPI weighted by their frequency.",
               concept="CPI_eff = 1 + Σ (fraction × penalty).",
               steps=[f"1 + {f}×{p} + {br}×{bp} = {sig(cpi,4)}."], trap="Multiplying penalties instead of adding them.")


fixed(S, 'comb', 1, 'mcq', "A static CMOS implementation of a 3-input NAND gate uses",
      ["3 PMOS in parallel and 3 NMOS in series", "3 PMOS in series and 3 NMOS in parallel", "3 NMOS in parallel only with a resistor load", "6 NMOS"], 'A',
      read="NAND output is 0 only when ALL inputs are 1 ⇒ the pull-down conducts only when every NMOS is on.",
      concept="Static CMOS: pull-down network = NMOS implementing the complement; pull-up = dual (series ↔ parallel) PMOS network. 2n transistors.",
      steps=["Pull-down: NMOS in series.", "Pull-up: PMOS in parallel."],
      trap="That is the NOR structure reversed.")

fixed(S, 'memory', 1, 'msq', "Which statements about semiconductor memories are correct?",
      ["A 6T SRAM cell does not need refresh", "A 1T1C DRAM cell needs periodic refresh", "DRAM read is destructive and needs write-back", "SRAM has higher density than DRAM"], 'ABC',
      read="Compare SRAM (cross-coupled inverters) vs DRAM (charge on a capacitor).",
      concept="SRAM: latch, static, 6 transistors — fast but large. DRAM: 1 transistor + 1 capacitor — dense, leaks, needs refresh, read destroys charge.",
      steps=["A ✓, B ✓, C ✓.", "D ✗: DRAM is denser."], trap="")

fixed(S, 'comporg', 1, 'mcq', "In the instruction <code>LOAD R1, 20(R2)</code>, the operand address is formed by adding 20 to the contents of R2. This addressing mode is",
      ["base/displacement (indexed)", "immediate", "register indirect", "direct (absolute)"], 'A',
      read="Address = constant + register content.",
      concept="Immediate: operand in instruction. Direct: address in instruction. Register indirect: address in register. Displacement: register + offset.",
      steps=["20 + [R2] ⇒ displacement/indexed mode."], trap="Register indirect has no offset.")

fixed(S, 'seq', 2, 'nat', "A 4-bit serial-in serial-out shift register initially holds 1011 (left bit is the output end). After 3 clock pulses with serial input held at 0 (data shifts towards the output end), the register content in decimal is ______.",
      ans=8, tol=0,
      read="Track the register shifting left (towards the output end) three times, filling zeros from the right.",
      concept="Shift registers move every bit one position per clock.",
      steps=["1011 → 0110 → 1100 → 1000.", "1000₂ = 8."], trap="Shifting in the wrong direction.")
