from common import *
S = 'control'


@tpl(S, 'transient', 1)
def c_ess():
    K = choice(5, 10, 20, 4); a, b = choice(1, 2, 4), choice(2, 5, 10)
    typ = choice(0, 1)
    inp = 'step' if typ == 0 else 'ramp'
    if typ == 0:
        G = f"\\dfrac{{{K}}}{{(s+{a})(s+{b})}}"; Kp = K / (a * b); val = 1 / (1 + Kp)
        st = [f"Type 0 ⇒ K_p = G(0) = {K}/({a}·{b}) = {sig(Kp,4)}.", f"e_ss = 1/(1 + K_p) = {sig(val,4)}."]
    else:
        G = f"\\dfrac{{{K}}}{{s(s+{a})(s+{b})}}"; Kv = K / (a * b); val = 1 / Kv
        st = [f"Type 1 ⇒ K_v = lim sG(s) = {K}/({a}·{b}) = {sig(Kv,4)}.", f"e_ss = 1/K_v = {sig(val,4)}."]
    return nat(f"A unity-feedback system has open-loop $G(s)={G}$. The steady-state error for a unit {inp} input is ______ (rounded to three decimals).", val, tol=max(val * 0.01, 0.001),
               read="Count integrators (poles at s = 0) in G(s) to get the system type; that tells which error constant matters.",
               concept="Step: e = 1/(1+K_p); ramp: e = 1/K_v with K_v = lim_{s→0} sG(s). (Assumes the closed loop is stable.)",
               steps=st, trap="Using 1/(1+K) for a ramp input.")


@tpl(S, 'transient', 1)
def c_overshoot():
    z = choice(0.2, 0.3, 0.4, 0.5, 0.6, 0.7)
    Mp = math.exp(-z * math.pi / math.sqrt(1 - z * z)) * 100
    return nat(f"A standard second-order system has damping ratio ζ = {z}. Its percentage peak overshoot for a step input is ______ (rounded to one decimal).", Mp, tol=0.3,
               read="Overshoot depends only on ζ — ωₙ is not needed.",
               concept="M_p = exp(−ζπ/√(1−ζ²)) × 100%.",
               steps=[f"ζπ/√(1−ζ²) = {sig(z*math.pi/math.sqrt(1-z*z),4)}.", f"M_p = e^(−{sig(z*math.pi/math.sqrt(1-z*z),4)}) = {sig(Mp,4)} %."],
               trap="Using ζ in degrees or forgetting the square root.")


@tpl(S, 'transient', 2)
def c_second_order():
    a = choice(2, 4, 6, 8); K = choice(16, 25, 36, 64, 100)
    wn = math.sqrt(K); z = a / (2 * wn)
    if z >= 1:
        return c_second_order()
    ask = choice('tp', 'ts', 'z')
    wd = wn * math.sqrt(1 - z * z)
    val = {'tp': math.pi / wd, 'ts': 4 / (z * wn), 'z': z}[ask]
    word = {'tp': 'peak time (in s)', 'ts': '2% settling time (in s, use 4/ζωₙ)', 'z': 'damping ratio'}[ask]
    return nat(f"A unity-feedback system has $G(s)=\\dfrac{{{K}}}{{s(s+{a})}}$. The closed-loop {word} is ______ (rounded to three decimals).", val, tol=val * 0.01,
               read="Form the closed-loop transfer function and match it to ωₙ²/(s² + 2ζωₙs + ωₙ²).",
               concept="T(s) = K/(s² + as + K) ⇒ ωₙ = √K, 2ζωₙ = a. t_p = π/ω_d, ω_d = ωₙ√(1−ζ²); t_s ≈ 4/(ζωₙ).",
               steps=[f"ωₙ = √{K} = {sig(wn)} rad/s; ζ = {a}/(2·{sig(wn)}) = {sig(z,4)}.", f"ω_d = {sig(wd,4)} rad/s.", f"Answer = {sig(val,4)}."],
               trap="Reading ζ and ωₙ from the OPEN-loop G(s) instead of the closed loop.")


@tpl(S, 'stability', 1)
def c_routh():
    a, b = choice(2, 3, 4, 5), choice(2, 3, 5, 6)
    val = a * b
    return nat(f"The characteristic equation of a closed-loop system is $s^3+{a}s^2+{b}s+K=0$. The maximum value of $K$ for stability is ______ (system is stable for $0<K<K_{{max}}$).", val, tol=0,
               read="Third-order polynomial with a parameter ⇒ Routh array; only the s¹ row gives a non-trivial condition.",
               concept="For s³ + a₂s² + a₁s + a₀: stable iff all coefficients > 0 and a₂a₁ > a₀.",
               steps=[f"s¹ row: ({a}·{b} − K)/{a} > 0 ⇒ K < {val}.", f"s⁰ row: K > 0.", f"K_max = {val}."],
               trap="Forgetting that at K = K_max the system is marginally stable (sustained oscillation).")


@tpl(S, 'stability', 2)
def c_gain_margin():
    a, b = random.sample([1, 2, 3, 4, 5], 2)
    K = choice(1, 2, 3)
    Kc = a * b * (a + b)
    wpc = math.sqrt(a * b)
    GM = 20 * math.log10(Kc / (K * a * b))
    ask = choice('wpc', 'gm')
    val = wpc if ask == 'wpc' else GM
    w = 'phase-crossover frequency (in rad/s)' if ask == 'wpc' else 'gain margin (in dB)'
    return nat(f"For the loop transfer function $L(s)=\\dfrac{{{K * a * b}}}{{s(s+{a})(s+{b})}}$, the {w} is ______ (rounded to two decimals).", val, tol=max(abs(val) * 0.01, 0.02),
               read="Phase crossover: where ∠L(jω) = −180°. Gain margin: 1/|L| there.",
               concept="∠L = −90° − tan⁻¹(ω/a) − tan⁻¹(ω/b) = −180° ⇒ ω² = ab. GM = 1/|L(jω_pc)|.",
               steps=[f"ω_pc = √({a}·{b}) = {sig(wpc,4)} rad/s.", f"|L(jω_pc)| = {K*a*b}/(ω·√(ω²+{a*a})·√(ω²+{b*b})) = {sig(K*a*b/Kc,4)}.", f"GM = 20log₁₀(1/{sig(K*a*b/Kc,4)}) = {sig(GM,4)} dB.", f"Answer: {sig(val,4)}."],
               trap="Confusing phase-crossover (∠ = −180°) with gain-crossover (|L| = 1).")


@tpl(S, 'rootlocus', 2)
def c_centroid():
    p = sorted(random.sample([0, -1, -2, -3, -4, -5, -6], 3))
    z = choice(None, -8, -10)
    P = len(p); Z = 0 if z is None else 1
    cen = (sum(p) - (0 if z is None else z)) / (P - Z)
    zs = '' if z is None else f"(s+{-z})"
    den = ''.join('s' if x == 0 else f"(s+{-x})" for x in p)
    ang = ', '.join(f"{int(180*(2*k+1)/(P-Z))}°" for k in range(P - Z))
    return nat(f"For $G(s)H(s)=\\dfrac{{K{zs}}}{{{den}}}$, the root-locus asymptotes meet the real axis at σ = ______ (rounded to two decimals).", cen, tol=0.01,
               read="Asymptote centroid needs only pole and zero locations.",
               concept="σ_a = (Σ poles − Σ zeros)/(P − Z); angles = (2k+1)180°/(P − Z).",
               steps=[f"Σpoles = {sum(p)}, Σzeros = {0 if z is None else z}.", f"σ_a = ({sum(p)} − ({0 if z is None else z}))/({P} − {Z}) = {sig(cen,4)}.", f"Asymptote angles: {ang}."],
               trap="Sign errors: a pole at s = −2 contributes −2.")


@tpl(S, 'statespace', 2)
def c_state():
    l1, l2 = random.sample([-1, -2, -3, -4, -5], 2)
    a0 = l1 * l2; a1 = -(l1 + l2)
    A = f"\\begin{{bmatrix}}0&1\\\\{-a0}&{-a1}\\end{{bmatrix}}"
    ask = choice('tf0', 'eig')
    if ask == 'tf0':
        val = 1 / a0
        return nat(f"A system has $\\dot x = Ax + Bu$, $y=Cx$ with $A={A}$, $B=\\begin{{bmatrix}}0\\\\1\\end{{bmatrix}}$, $C=\\begin{{bmatrix}}1&0\\end{{bmatrix}}$. The DC gain $Y(0)/U(0)$ is ______ (rounded to three decimals).", val, tol=0.002,
                   read="Controllable canonical form: the last row of A holds the negated characteristic coefficients.",
                   concept="G(s) = C(sI − A)⁻¹B; for this form G(s) = 1/(s² + a₁s + a₀). DC gain = 1/a₀.",
                   steps=[f"G(s) = 1/(s² + {a1}s + {a0}).", f"G(0) = 1/{a0} = {sig(val,4)}."], trap="Using −A instead of A in (sI − A).")
    val = min(l1, l2)
    return nat(f"For $\\dot x = Ax$ with $A={A}$, the eigenvalue of $A$ with the larger magnitude is ______.", val, tol=0,
               read="Eigenvalues of A are the system poles.",
               concept="det(sI − A) = s² + a₁s + a₀ for this companion form.",
               steps=[f"s² + {a1}s + {a0} = (s − ({l1}))(s − ({l2})).", f"Eigenvalues {l1}, {l2}; larger magnitude: {val}."], trap="Sign error when reading the companion matrix.")


@tpl(S, 'freq', 2)
def c_lead():
    alpha = choice(0.1, 0.2, 0.25, 0.5)
    phi = math.degrees(math.asin((1 - alpha) / (1 + alpha)))
    T = choice(0.1, 0.5, 1)
    wm = 1 / (T * math.sqrt(alpha))
    ask = choice('phi', 'wm')
    val = phi if ask == 'phi' else wm
    w = 'maximum phase lead (in degrees)' if ask == 'phi' else 'frequency of maximum phase lead (in rad/s)'
    return nat(f"A lead compensator $C(s)=\\dfrac{{1+{T}s}}{{1+{sig(alpha*T)}s}}$. Its {w} is ______ (rounded to two decimals).", val, tol=val * 0.01,
               read="Write it as (1 + Ts)/(1 + αTs) and identify α < 1.",
               concept="φ_max = sin⁻¹[(1−α)/(1+α)] at ω_m = 1/(T√α) (geometric mean of the corner frequencies).",
               steps=[f"T = {T}, α = {alpha}.", f"φ_max = sin⁻¹({sig((1-alpha)/(1+alpha),4)}) = {sig(phi,4)}°; ω_m = {sig(wm,4)} rad/s."], trap="Using the arithmetic mean of corner frequencies.")


@tpl(S, 'basics', 1)
def c_cl_gain():
    G = choice(10, 100, 50, 1000); H = choice(0.1, 0.01, 0.05)
    T = G / (1 + G * H)
    return nat(f"A negative-feedback system has forward gain $G={G}$ and feedback gain $H={H}$. The closed-loop gain is ______ (rounded to two decimals).", T, tol=T * 0.01,
               read="Negative feedback ⇒ plus sign in the denominator.",
               concept="T = G/(1 + GH); if GH ≫ 1, T ≈ 1/H (insensitive to G).",
               steps=[f"T = {G}/(1 + {sig(G*H)}) = {sig(T,4)}."], trap="Using 1 − GH (positive feedback).")


@tpl(S, 'freq', 1)
def c_bode_slope():
    nz = choice(0, 1); npl = choice(2, 3); ni = choice(0, 1)
    slope = 20 * (nz - npl - ni)
    return nat(f"A minimum-phase transfer function has {ni} pole{'s' if ni!=1 else ''} at the origin, {npl} real LHP poles and {nz} real LHP zero{'s' if nz!=1 else ''}. At frequencies far above all corner frequencies, the Bode magnitude slope (in dB/decade) is ______.", slope, tol=0,
               read="Every pole adds −20 dB/dec after its corner; every zero adds +20 dB/dec.",
               concept="High-frequency slope = 20 × (#zeros − #poles) dB/dec.",
               steps=[f"20 × ({nz} − {npl+ni}) = {slope} dB/dec."], trap="Forgetting the pole at the origin.")


fixed(S, 'basics', 2, 'mcq', "A signal-flow graph has one forward path of gain $G_1G_2G_3$ and three loops $L_1=-G_1H_1$, $L_2=-G_2H_2$, $L_3=-G_2G_3H_3$. Loops $L_1$ and $L_3$ do not touch each other; all loops touch the forward path. By Mason's rule, the transfer function is",
      ["$\\dfrac{G_1G_2G_3}{1+G_1H_1+G_2H_2+G_2G_3H_3+G_1H_1G_2G_3H_3}$", "$\\dfrac{G_1G_2G_3}{1+G_1H_1+G_2H_2+G_2G_3H_3}$",
       "$\\dfrac{G_1G_2G_3}{1-G_1H_1-G_2H_2-G_2G_3H_3}$", "$\\dfrac{G_1G_2G_3(1+G_2H_2)}{1+G_1H_1+G_2H_2+G_2G_3H_3}$"], 'A',
      read="List loops, then pairs of non-touching loops. Δ_k = 1 because every loop touches the forward path.",
      concept="T = Σ P_kΔ_k / Δ; Δ = 1 − ΣL + Σ(non-touching pairs) − …",
      steps=["Δ = 1 − (L₁+L₂+L₃) + L₁L₃.", "L₁L₃ = (+)G₁H₁G₂G₃H₃.", "Δ₁ = 1."],
      trap="Forgetting the non-touching loop pair term.")

fixed(S, 'basics', 1, 'msq', "In a PID controller, which statements are correct?",
      ["Integral action removes steady-state error to a step for a type-0 plant", "Derivative action adds phase lead and improves damping",
       "Derivative action amplifies high-frequency noise", "Proportional action alone always gives zero steady-state error"], 'ABC',
      read="Judge each term's effect.",
      concept="I adds a pole at origin (raises type). D adds a zero (phase lead) but gain rises with frequency. P alone leaves finite error for type-0 plants.",
      steps=["A ✓, B ✓, C ✓.", "D ✗."], trap="")

fixed(S, 'stability', 2, 'mcq', "The Nyquist plot of an open-loop transfer function with one pole in the right half-plane encircles the −1 point once counter-clockwise. The closed-loop system has",
      ["no right-half-plane poles (stable)", "one right-half-plane pole", "two right-half-plane poles", "insufficient information"], 'A',
      read="Use N = Z − P with counter-clockwise encirclements counted as negative N (for clockwise-positive convention).",
      concept="Nyquist: Z = N + P (N = clockwise encirclements of −1). Z = closed-loop RHP poles.",
      steps=["P = 1, N = −1 (one CCW).", "Z = −1 + 1 = 0 ⇒ stable."],
      trap="Sign convention of encirclement direction.")
