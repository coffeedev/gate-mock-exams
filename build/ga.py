from common import *
S = 'ga'

def numq(q, val, wrongs, unit='', **kw):
    return mcq_num(q, val, wrongs, unit, **kw)


@tpl(S, 'quant', 1)
def ga_percent():
    x, y = choice(10, 20, 25, 30), choice(10, 20, 25)
    net = (1 + x / 100) * (1 - y / 100) * 100 - 100
    c = f"{'increase' if net>0 else 'decrease'} of {sig(abs(net))}%" if net != 0 else 'no change'
    ds = [f"{'increase' if x-y>0 else 'decrease'} of {abs(x-y)}%" if x != y else 'no change', f"{'decrease' if net>0 else 'increase'} of {sig(abs(net))}%", f"decrease of {sig(x*y/100)}%"]
    return mcq(f"The price of an item is raised by {x}% and then the new price is reduced by {y}%. The net effect on the original price is", c, ds,
               read="Successive percentage changes multiply; they do not add.",
               concept="Net factor = (1 + x/100)(1 − y/100).",
               steps=[f"(1.{x:02d})(1 − {y/100}) = {sig((1+x/100)*(1-y/100),4)} ⇒ {c}."], trap="Simply computing x − y.")


@tpl(S, 'quant', 1)
def ga_work():
    a, b = random.sample([6, 8, 10, 12, 15, 20, 24, 30], 2)
    t = a * b / (a + b)
    return numq(f"P can finish a job in {a} days and Q in {b} days. Working together, they finish it in", t, [(a + b) / 2, abs(a - b), a * b / abs(a - b) if a != b else 1], ' days',
                read="Add work RATES, not times.",
                concept="Rate = 1/time; combined time = 1/(1/a + 1/b).",
                steps=[f"1/{a} + 1/{b} = {a+b}/{a*b}.", f"Time = {a*b}/{a+b} = {sig(t)} days."], trap="Averaging the two times.")


@tpl(S, 'quant', 2)
def ga_mixture():
    a1, b1 = choice((2, 3), (1, 4), (3, 5)); a2, b2 = choice((3, 7), (1, 1), (2, 1))
    # equal masses
    g = a1 / (a1 + b1) + a2 / (a2 + b2); c_ = b1 / (a1 + b1) + b2 / (a2 + b2)
    from fractions import Fraction as F
    r = F(a1, a1 + b1) + F(a2, a2 + b2); s = F(b1, a1 + b1) + F(b2, a2 + b2)
    ratio = r / s
    c = f"{ratio.numerator}:{ratio.denominator}"
    wr = [f"{a1+a2}:{b1+b2}", f"{ratio.denominator}:{ratio.numerator}", f"{a1*a2}:{b1*b2}"]
    return mcq(f"Alloy X has gold and copper in the ratio {a1}:{b1} and alloy Y in the ratio {a2}:{b2} (by mass). Equal masses of X and Y are melted together. The ratio of gold to copper in the new alloy is", c, [w for w in wr if w != c] + ['1:1'],
               read="Equal MASSES (not equal parts of the ratio) — convert each ratio to a fraction of the total first.",
               concept="Gold fraction in X = a/(a+b). With equal masses, add fractions.",
               steps=[f"Gold: {a1}/{a1+b1} + {a2}/{a2+b2} = {r}.", f"Copper: {b1}/{a1+b1} + {b2}/{a2+b2} = {s}.", f"Ratio = {c}."], trap="Adding the ratio terms directly.")


@tpl(S, 'quant', 2)
def ga_ci():
    P = choice(10000, 20000, 50000); r = choice(5, 10, 20); n = choice(2, 3)
    A = P * (1 + r / 100) ** n
    CI = A - P; SI = P * r * n / 100
    return numq(f"The difference between compound interest (compounded annually) and simple interest on ₹{P} at {r}% per annum for {n} years is (in ₹)", CI - SI, [CI, SI, P * (r / 100) ** 2], '',
                read="Compute CI and SI separately, then subtract.",
                concept="CI = P[(1 + r)ⁿ − 1]; SI = Prn.",
                steps=[f"CI = {sig(CI,6)}.", f"SI = {sig(SI,6)}.", f"Difference = {sig(CI-SI,6)}."], trap="Using P(r/100)² for 3 years (that formula is for 2 years only).")


@tpl(S, 'quant', 1)
def ga_series():
    a = random.randint(1, 5); d = random.randint(2, 6)
    kind = choice('sq', 'geo', 'diff')
    if kind == 'sq':
        s = [(a + i) ** 2 + 1 for i in range(5)]; nxt = (a + 5) ** 2 + 1; why = "n² + 1 with consecutive n"
    elif kind == 'geo':
        s = [a * d ** i for i in range(4)] + []; s = s[:5]; nxt = a * d ** 4; s = [a * d ** i for i in range(4)]; why = f"multiply by {d}"
    else:
        s = [a]
        for i in range(4):
            s.append(s[-1] + d + i)
        nxt = s[-1] + d + 4; why = f"differences increase by 1 ({d}, {d+1}, …)"
    return numq(f"The next term in the series {', '.join(map(str, s))}, … is", nxt, [nxt + 1, nxt - d, nxt + d],
                read="Look at differences or ratios between consecutive terms.",
                concept="Common patterns: constant difference, growing difference, constant ratio, squares/cubes ± k.",
                steps=[f"Pattern: {why}.", f"Next = {nxt}."], trap="")


@tpl(S, 'quant', 1)
def ga_clock():
    h = random.randint(1, 11); m = choice(10, 15, 20, 30, 40, 45)
    ang = abs(30 * h - 5.5 * m); ang = min(ang, 360 - ang)
    return numq(f"The smaller angle between the hour and minute hands of a clock at {h}:{m:02d} is", ang, [abs(30 * h - 6 * m) % 360, ang + 15, 360 - ang if ang != 180 else 90], '°',
                read="The hour hand also moves as minutes pass (0.5° per minute).",
                concept="θ = |30H − 5.5M|; take 360° − θ if > 180°.",
                steps=[f"|30×{h} − 5.5×{m}| = {sig(abs(30*h-5.5*m))}°.", f"Smaller angle = {sig(ang)}°."], trap="Ignoring the hour hand's movement.")


@tpl(S, 'quant', 2)
def ga_trains():
    l1, l2 = choice(100, 150, 200), choice(120, 180, 250); v1, v2 = choice(54, 72, 90), choice(36, 54, 18)
    kind = choice('opp', 'same')
    rel = v1 + v2 if kind == 'opp' else abs(v1 - v2)
    if rel == 0:
        rel = v1 + v2; kind = 'opp'
    t = (l1 + l2) / (rel * 5 / 18)
    return numq(f"Two trains of lengths {l1} m and {l2} m run on parallel tracks at {v1} km/h and {v2} km/h in {'opposite directions' if kind=='opp' else 'the same direction'}. The time taken to cross each other completely is", t,
                [(l1 + l2) / ((v1 + v2 if kind == 'same' else abs(v1 - v2) or 1) * 5 / 18), l1 / (rel * 5 / 18), (l1 + l2) / rel], ' s',
                read="Relative speed and total length; convert km/h to m/s.",
                concept="Opposite: add speeds; same direction: subtract. Distance = sum of lengths. 1 km/h = 5/18 m/s.",
                steps=[f"Relative speed = {rel} km/h = {sig(rel*5/18)} m/s.", f"t = {l1+l2}/{sig(rel*5/18)} = {sig(t)} s."], trap="Forgetting unit conversion.")


@tpl(S, 'quant', 2)
def ga_divisible():
    N = choice(100, 200, 500, 1000); a, b = choice((2, 3), (3, 5), (4, 6), (5, 7))
    l = a * b // math.gcd(a, b)
    v = N // a + N // b - N // l
    return numq(f"How many integers from 1 to {N} (inclusive) are divisible by {a} or {b}?", v, [N // a + N // b, N - v, v - N // l + 1],
                read="'Or' ⇒ inclusion–exclusion; subtract those divisible by both (the LCM).",
                concept="|A ∪ B| = |A| + |B| − |A ∩ B|.",
                steps=[f"⌊{N}/{a}⌋ = {N//a}, ⌊{N}/{b}⌋ = {N//b}, ⌊{N}/{l}⌋ = {N//l}.", f"{N//a} + {N//b} − {N//l} = {v}."], trap="Subtracting multiples of a·b instead of the LCM.")


@tpl(S, 'quant', 2)
def ga_prob_coins():
    n = choice(3, 4, 5); k = choice(2, 3)
    val = sum(math.comb(n, i) for i in range(k, n + 1)) / 2 ** n
    from fractions import Fraction as F
    fr = F(sum(math.comb(n, i) for i in range(k, n + 1)), 2 ** n)
    c = f"{fr.numerator}/{fr.denominator}"
    wr = [F(math.comb(n, k), 2 ** n), 1 - fr, F(k, n)]
    return mcq(f"{n} fair coins are tossed. The probability of getting at least {k} heads is", c, [f"{w.numerator}/{w.denominator}" for w in wr if w != fr],
               read="'At least' ⇒ sum over k, k+1, …, n.",
               concept="P(X = i) = C(n,i)/2ⁿ for fair coins.",
               steps=[" + ".join(f"C({n},{i})" for i in range(k, n + 1)) + f" = {sum(math.comb(n,i) for i in range(k,n+1))}.", f"P = {c}."], trap="Counting exactly k.")


@tpl(S, 'quant', 1)
def ga_avg():
    n = choice(5, 8, 10); avg = choice(20, 25, 40); new = choice(31, 47, 58, 14)
    na = (n * avg + new) / (n + 1)
    return numq(f"The average of {n} numbers is {avg}. When one more number, {new}, is included, the new average is", na, [(avg + new) / 2, avg + (new - avg) / n, avg + 1],
                read="Work with totals, not averages.",
                concept="New average = (old total + new value)/(n + 1).",
                steps=[f"Total = {n*avg}; new total = {n*avg+new}.", f"Average = {n*avg+new}/{n+1} = {sig(na)}."], trap="Averaging the old average with the new number.")


@tpl(S, 'quant', 2)
def ga_age():
    a, f = choice((10, 40), (8, 38), (12, 42), (5, 35)); y = choice(5, 10)
    # a years ago ratio...
    from fractions import Fraction as F
    r1 = F(a, f); r2 = F(a + 2 * y, f + 2 * y)
    val = f - a
    return numq(f"{y} years ago, the ratio of a son's age to his father's age was {r1.numerator}:{r1.denominator}. {y} years from now it will be {r2.numerator}:{r2.denominator}. How old was the father when the son was born?", val, [f, f + y, val + y], ' years',
                read="Let the ages y years ago be kx and kz; set up the second ratio equation. Age difference never changes.",
                concept="Two ratios, one unknown multiplier.",
                steps=[f"Ages {y} years ago: {a} and {f} (check: {a}:{f} = {r1}, {a+2*y}:{f+2*y} = {r2}).", f"Difference = {val} years."], trap="Answering the father's present age.")


# ---- verbal & reasoning (fixed, original items)
V = [
 (1, "Choose the word that best fills the blank: The committee's decision was ______; no one could find any fault in it.", ["unimpeachable", "unreachable", "impeccant", "unpreachable"], 'A', "‘Unimpeachable’ = beyond doubt or reproach. The clue is ‘no one could find any fault’.", "Look for the clue phrase that defines the blank."),
 (1, "Select the grammatically correct sentence.", ["Neither the manager nor the engineers were present.", "Neither the manager nor the engineers was present.", "Neither the manager or the engineers were present.", "Neither of the manager nor the engineers were present."], 'A', "With neither…nor, the verb agrees with the nearer subject (‘engineers’ ⇒ were), and ‘neither’ pairs with ‘nor’.", "Proximity rule for correlative conjunctions."),
 (1, "Pen : Writer :: Scalpel : ______", ["Surgeon", "Hospital", "Patient", "Knife"], 'A', "Tool : user. A scalpel is the tool used by a surgeon.", "Identify the relationship before looking at the options."),
 (1, "Choose the option closest in meaning to ‘ephemeral’.", ["short-lived", "eternal", "ethereal", "emphatic"], 'A', "Ephemeral = lasting a very short time.", "‘Ethereal’ is a sound-alike distractor."),
 (1, "Fill in the blank: She insisted ______ paying for the dinner.", ["on", "for", "at", "to"], 'A', "‘Insist on’ is the fixed preposition.", "Prepositions with verbs must be memorised as collocations."),
 (1, "Identify the word that is the odd one out.", ["Transistor", "Capacitor", "Resistor", "Multimeter"], 'D', "Transistor, capacitor and resistor are circuit components; a multimeter is a measuring instrument.", "Group by function."),
 (1, "Choose the correct spelling.", ["Accommodate", "Acommodate", "Accomodate", "Acomodate"], 'A', "Double ‘c’ and double ‘m’.", ""),
 (1, "The opposite of ‘frugal’ is", ["extravagant", "thrifty", "prudent", "economical"], 'A', "Frugal = careful with money; opposite = extravagant.", "Three options are synonyms of the word — eliminate them."),
 (1, "Fill in the blanks: The ______ of the new policy will be felt only after it has been ______ for a year.", ["effect — implemented", "affect — implemented", "effect — imposed upon", "affect — impressed"], 'A', "‘Effect’ is the noun (result); ‘affect’ is usually a verb.", "Check the part of speech each blank needs."),
 (1, "Choose the sentence with correct usage of the article.", ["He is an honest man.", "He is a honest man.", "He is the honest man of a town.", "He is honest a man."], 'A', "‘Honest’ starts with a vowel SOUND (silent h) ⇒ ‘an’.", "Articles follow sound, not spelling."),
 (1, "‘To burn the midnight oil’ means", ["to work late into the night", "to waste resources", "to start a fire", "to be very angry"], 'A', "Idiom: study or work late.", ""),
 (1, "Select the word that best completes the analogy — Bird : Flock :: Fish : ______", ["School", "Herd", "Pack", "Swarm"], 'A', "Collective nouns: a flock of birds, a school of fish.", ""),
 (2, "Statement: ‘All sensors in the lab are calibrated. Some calibrated devices are expensive.’ Which conclusion follows with certainty?", ["None of the given conclusions follows with certainty", "Some sensors are expensive", "All expensive devices are sensors", "No sensor is expensive"], 'A', "Sensors ⊂ calibrated; ‘some calibrated are expensive’ may or may not include sensors. So neither ‘some sensors are expensive’ nor ‘no sensor is expensive’ is certain.", "Draw Venn diagrams; ‘some’ in the second premise doesn’t tell you WHICH calibrated devices."),
 (2, "Passage: ‘Remote work increased the company's productivity metrics, but collaboration surveys showed a decline in cross-team interaction. Management is considering a hybrid model.’ Which inference is best supported?", ["Management is trying to balance productivity with collaboration", "Remote work reduced productivity", "Cross-team interaction is irrelevant to the company", "The hybrid model has already succeeded"], 'A', "The passage mentions a gain (productivity) and a loss (collaboration); a hybrid model aims to balance them.", "Pick the inference that uses BOTH facts and adds nothing unstated."),
 (2, "Arrange the sentences into a coherent paragraph.<br>P: As a result, the design was revised twice.<br>Q: The first prototype overheated during testing.<br>R: The final version passed all thermal tests.<br>S: Engineers traced the problem to a poorly placed regulator.", ["QSPR", "QPSR", "SQPR", "QSRP"], 'A', "Problem (Q) → cause found (S) → consequence (P) → outcome (R).", "Find the opening sentence (introduces the topic) and the closing one (resolution); connectors like ‘As a result’ must follow a cause."),
 (2, "Five friends A, B, C, D, E sit in a row facing north. C is in the middle. A is to the immediate right of C. E is at the left end. B is not next to E. Who sits second from the left?", ["D", "B", "A", "C"], 'A', "Positions 1–5 from left: E=1, C=3, A=4. B not next to E ⇒ B≠2 ⇒ B=5, D=2.", "Fix the certain positions first, then apply negative constraints."),
 (2, "In a code language, ‘SIGNAL’ is written as ‘TJHOBM’. How is ‘FILTER’ written?", ["GJMUFS", "GJMUES", "EHKSDQ", "GIMUFS"], 'A', "Each letter is shifted forward by one: F→G, I→J, L→M, T→U, E→F, R→S.", "Compare letter positions one by one."),
 (2, "If ‘no engineer is lazy’ and ‘some managers are engineers’, which must be true?", ["Some managers are not lazy", "No manager is lazy", "All managers are engineers", "Some engineers are lazy"], 'A', "The managers who are engineers are not lazy ⇒ some managers are not lazy.", "Only conclusions forced by every possible Venn diagram are valid."),
 (2, "A cube painted on all faces is cut into 64 identical smaller cubes. How many small cubes have exactly two faces painted?", ["24", "8", "16", "32"], 'A', "4×4×4 cube: edge cubes (excluding corners) = 12 edges × (4 − 2) = 24.", "Corners: 3 faces (8); edges: 2 faces; faces: 1 face; interior: 0."),
 (2, "A, B and C are siblings. D is the father of A. E is D's mother. How is C related to E?", ["Grandchild", "Child", "Niece/nephew", "Sibling"], 'A', "C is a child of D (sibling of A), and E is D's mother ⇒ C is E's grandchild.", "Draw a family tree."),
 (1, "The sentence ‘The data ______ collected over three months’ is correctly completed by", ["were", "was being", "is been", "have"], 'A', "‘Data’ is formally plural (datum = singular); ‘were collected’ is the standard formal usage.", "In formal technical English, data takes a plural verb."),
 (1, "Which word is closest in meaning to ‘mitigate’?", ["alleviate", "aggravate", "migrate", "imitate"], 'A', "Mitigate = make less severe.", "‘Aggravate’ is the opposite."),
 (2, "Statement: ‘Should all school examinations be conducted online?’ Arguments: (I) Yes, it saves paper. (II) No, many students lack reliable internet access. Which argument(s) is/are strong?", ["Both I and II", "Only I", "Only II", "Neither"], 'A', "Both arguments are directly relevant to the question and present a real consequence.", "A strong argument is relevant and significant, not trivial or emotional."),
 (1, "Select the correctly punctuated sentence.", ["Its time to check whether the device has lost its charge.", "It's time to check whether the device has lost it's charge.", "It's time to check whether the device has lost its charge.", "Its' time to check whether the device has lost its charge."], 'C', "‘It's’ = it is; ‘its’ = possessive.", ""),
 (2, "The bar chart of a firm's sales (₹ crore) shows: 2021 – 40, 2022 – 50, 2023 – 45, 2024 – 60. In which year was the percentage growth over the previous year the highest?", ["2024", "2022", "2023", "2021"], 'A', "2022: +25%; 2023: −10%; 2024: +33.3% ⇒ 2024.", "Percentage growth = change / previous value."),
 (1, "Choose the meaning of ‘a red herring’.", ["something that misleads or distracts", "a rare opportunity", "a dangerous situation", "an obvious clue"], 'A', "A red herring diverts attention from the real issue.", ""),
 (2, "A square of side 10 cm has a circle inscribed in it. The area (cm²) of the region inside the square but outside the circle is closest to", ["21.5", "78.5", "31.4", "50"], 'A', "100 − π·5² = 100 − 78.54 = 21.46.", "Inscribed circle: diameter = side."),
 (2, "Four identical taps fill a tank in 6 hours. How long will 6 such taps take?", ["4 hours", "9 hours", "3 hours", "5 hours"], 'A', "Total work = 24 tap-hours; 24/6 = 4 h.", "Inverse proportion."),
]


def _load_verbal():
    for i, (m, q, opts, ans, expl, tip) in enumerate(V):
        topic = 'verbal' if ('word' in q.lower() or 'sentence' in q.lower() or 'spelling' in q.lower() or 'meaning' in q.lower() or 'blank' in q.lower() or 'opposite' in q.lower() or ' : ' in q or '::' in q or 'punctuated' in q) and 'Arrange' not in q else 'reasoning'
        if 'Arrange' in q:
            topic = 'verbal'
        fixed(S, topic, m, 'mcq', q, opts, ans, read=tip or "Read every option against the exact wording of the question.", concept=expl, steps=[expl], trap="")

_load_verbal()
