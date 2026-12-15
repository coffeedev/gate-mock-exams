from common import *
S = 'net'

@tpl(S, 'circuit', 1)
def n_thevenin():
    Vs = choice(10, 12, 20, 24); R1 = choice(2, 4, 6, 10); R2 = choice(3, 4, 6, 12); R3 = choice(1, 2, 5)
    Vth = Vs * R2 / (R1 + R2); Rth = par(R1, R2) + R3
    ask = choice('V', 'R')
    if ask == 'V':
        return nat(f"A {Vs} V source in series with {R1} kΩ feeds node X; a {R2} kΩ resistor connects X to ground, and a {R3} kΩ resistor connects X to terminal A (B is ground). The Thevenin voltage across A–B (in V) is ______.", Vth, tol=0.02 * Vth,
                   read="Thevenin voltage = open-circuit voltage at A–B. With A open, no current flows in the " + str(R3) + " kΩ resistor, so V_AB = V_X.",
                   concept="V_th = V_oc. Series resistor carrying zero current has zero drop.",
                   steps=[f"V_X = {Vs}·{R2}/({R1}+{R2}) = {sig(Vth)} V (voltage divider).", f"V_th = {sig(Vth)} V."],
                   trap="Including the open-circuited " + str(R3) + " kΩ resistor in the divider.")
    return nat(f"A {Vs} V source in series with {R1} kΩ feeds node X; a {R2} kΩ resistor connects X to ground, and a {R3} kΩ resistor connects X to terminal A (B is ground). The Thevenin resistance seen at A–B (in kΩ) is ______.", Rth, tol=0.01 * Rth,
               read="Thevenin resistance: deactivate independent sources (voltage source → short) and look into A–B.",
               concept="R_th = resistance seen from the terminals with independent sources killed.",
               steps=[f"With source shorted, {R1} kΩ ∥ {R2} kΩ = {sig(par(R1,R2))} kΩ.", f"Add {R3} kΩ in series: R_th = {sig(Rth)} kΩ."],
               trap="Treating the voltage source as an open circuit instead of a short.")


@tpl(S, 'ac', 1)
def n_maxpower():
    V = choice(10, 12, 20, 30); R = choice(2, 4, 5, 10, 50)
    val = V * V / (4 * R)
    return nat(f"A DC source of {V} V with internal resistance {R} Ω supplies a variable resistive load. The maximum power delivered to the load (in W) is ______.", val,
               read="'Maximum power' to a variable resistive load ⇒ R_L = R_s.",
               concept="P_max = V²/(4R_s) when R_L = R_s (efficiency is then only 50%).",
               steps=[f"R_L = {R} Ω.", f"P_max = {V}²/(4·{R}) = {sig(val)} W."],
               trap="Using V²/R (that assumes the whole source voltage appears across the load).")


@tpl(S, 'transient', 1)
def n_rc():
    R = choice(1, 2, 5, 10); C = choice(1, 2, 4, 10); V = choice(5, 10, 12)
    tau = R * C  # kΩ·μF = ms
    t = choice(tau, 2 * tau, tau / 2)
    val = V * (1 - math.exp(-t / tau))
    return nat(f"An uncharged {C} μF capacitor is connected at $t=0$ to a {V} V source through {R} kΩ. The capacitor voltage at $t={sig(t)}$ ms (in V) is ______ (rounded to two decimals).", val, tol=0.02,
               read="Charging from zero towards V with a single time constant. Compute τ in matching units first.",
               concept="v_C(t) = V(1 − e^{−t/τ}), τ = RC. kΩ × μF = ms.",
               steps=[f"τ = {R} kΩ × {C} μF = {tau} ms.", f"v = {V}(1 − e^{{-{sig(t)}/{tau}}}) = {sig(val,4)} V."],
               trap="Unit slip: kΩ·μF is milliseconds, not seconds.")


@tpl(S, 'transient', 2)
def n_rl_switch():
    V = choice(10, 12, 20); R1 = choice(2, 4, 5); R2 = choice(2, 4, 6, 10); L = choice(1, 2, 4)
    # Before t=0: switch closed shorting R2? Let: source V, series R1, inductor L, steady state through R1 only (R2 shorted). At t=0 switch opens adding R2 in series.
    i0 = V / R1; iinf = V / (R1 + R2); tau = L / (R1 + R2)
    t = choice(0.5, 1) * tau
    val = iinf + (i0 - iinf) * math.exp(-t / tau)
    return nat(f"A {V} V DC source drives a series circuit of {R1} Ω, {R2} Ω and a {L} H inductor. For a long time a switch has shorted the {R2} Ω resistor; it opens at $t=0$. The inductor current at $t={sig(t,3)}$ s (in A) is ______ (rounded to two decimals).", val, tol=0.02,
               read="Three things to read off: i(0⁻) from the old steady state, i(∞) from the new steady state, and τ = L/R of the new circuit.",
               concept="First-order response: i(t) = i(∞) + [i(0) − i(∞)]e^{−t/τ}; inductor current cannot jump.",
               steps=[f"i(0⁻) = {V}/{R1} = {sig(i0)} A = i(0⁺).", f"i(∞) = {V}/({R1}+{R2}) = {sig(iinf)} A.", f"τ = {L}/{R1+R2} = {sig(tau)} s.",
                      f"i({sig(t)}) = {sig(iinf)} + ({sig(i0)} − {sig(iinf)})e^{{-{sig(t/tau)}}} = {sig(val,4)} A."],
               trap="Using the old circuit's resistance for τ — after switching, R = " + str(R1 + R2) + " Ω.")


@tpl(S, 'transient', 1)
def n_resonance():
    L = choice(1, 2, 4, 10); C = choice(1, 10, 100, 25)  # mH, nF
    f0 = 1 / (2 * math.pi * math.sqrt(L * 1e-3 * C * 1e-9))
    return nat(f"A series RLC circuit has $L={L}$ mH and $C={C}$ nF. Its resonant frequency (in kHz) is ______ (rounded to one decimal).", f0 / 1e3, tol=f0 / 1e3 * 0.01,
               read="R is not given and is not needed: resonant frequency depends only on L and C.",
               concept="f₀ = 1/(2π√(LC)); at resonance X_L = X_C and the impedance is purely R.",
               steps=[f"LC = {L}×10⁻³ × {C}×10⁻⁹ = {sig(L*C*1e-12)} s².", f"f₀ = 1/(2π√LC) = {sig(f0/1e3,4)} kHz."],
               trap="Forgetting the 2π (ω₀ vs f₀).")


@tpl(S, 'transient', 2)
def n_q_bw():
    R = choice(5, 10, 20); L = choice(10, 20, 50); C = choice(10, 50, 100)  # Ω, mH, nF
    w0 = 1 / math.sqrt(L * 1e-3 * C * 1e-9)
    Q = w0 * L * 1e-3 / R
    bw = R / (L * 1e-3) / (2 * math.pi)
    ask = choice('Q', 'BW')
    if ask == 'Q':
        return nat(f"A series RLC circuit has $R={R}\\,\\Omega$, $L={L}$ mH, $C={C}$ nF. Its quality factor is ______ (rounded to one decimal).", Q, tol=Q * 0.01,
                   read="Series RLC quality factor — use the series formula (not the parallel one).",
                   concept="Q_series = ω₀L/R = (1/R)√(L/C).",
                   steps=[f"√(L/C) = √({L}e−3/{C}e−9) = {sig(math.sqrt(L*1e-3/(C*1e-9)),4)} Ω.", f"Q = {sig(math.sqrt(L*1e-3/(C*1e-9)),4)}/{R} = {sig(Q,4)}."],
                   trap="Using R√(C/L), which is Q for a parallel RLC.")
    return nat(f"A series RLC circuit has $R={R}\\,\\Omega$, $L={L}$ mH, $C={C}$ nF. Its 3-dB bandwidth (in Hz) is ______ (rounded to the nearest integer).", bw, tol=bw * 0.01,
               read="Bandwidth of a series RLC depends only on R and L — C is a distractor here.",
               concept="Series RLC: BW = R/L rad/s = R/(2πL) Hz = f₀/Q.",
               steps=[f"BW = {R}/(2π·{L}×10⁻³) = {sig(bw,4)} Hz."],
               trap="Reporting R/L (rad/s) when Hz is asked.")


@tpl(S, 'circuit', 1)
def n_star_delta():
    a, b, c = choice((3, 3, 3), (6, 6, 6), (2, 3, 5), (10, 20, 30), (4, 6, 10))
    s = a + b + c
    val = a * b / s
    return nat(f"A delta network has resistances $R_{{AB}}={a}\\,\\Omega$, $R_{{BC}}={c}\\,\\Omega$, $R_{{CA}}={b}\\,\\Omega$. In the equivalent star, the resistance connected to node A (in Ω) is ______ (rounded to two decimals).", val, tol=0.01,
               read="Delta → star: the star arm at a node uses the two delta resistors touching that node.",
               concept="R_A = R_AB·R_CA / (R_AB + R_BC + R_CA).",
               steps=[f"R_A = {a}·{b}/({a}+{b}+{c}) = {sig(val,4)} Ω."],
               trap="Using the resistor opposite to node A (R_BC) in the numerator.")


@tpl(S, 'ac', 2)
def n_complex_power():
    Vr = choice(100, 200, 230); R = choice(3, 6, 8, 12); X = choice(4, 8, 6, 16)
    Z = complex(R, X); I = Vr / abs(Z)
    P = I * I * R; Qv = I * I * X; pf = R / abs(Z)
    ask = choice('P', 'Q', 'pf')
    val = {'P': P, 'Q': Qv, 'pf': pf}[ask]
    word = {'P': 'average (real) power in W', 'Q': 'reactive power in VAR', 'pf': 'power factor'}[ask]
    return nat(f"A load $Z = {R} + j{X}\\ \\Omega$ is connected to a {Vr} V (rms) sinusoidal supply. The {word} is ______ (rounded to two decimals).", val, tol=max(val * 0.01, 0.005),
               read="Phasor problem with rms values. Find |Z|, then the current, then the requested quantity.",
               concept="S = V I* ; P = I²R, Q = I²X, pf = cos θ = R/|Z| (lagging for inductive load).",
               steps=[f"|Z| = √({R}² + {X}²) = {sig(abs(Z),4)} Ω.", f"I = {Vr}/{sig(abs(Z),4)} = {sig(I,4)} A (rms).",
                      f"P = {sig(P,4)} W, Q = {sig(Qv,4)} VAR, pf = {sig(pf,3)} lagging.", f"Answer: {sig(val,4)}."],
               trap="Using peak instead of rms values (would differ by factor 2 in power).")


@tpl(S, 'ac', 2)
def n_ac_maxpower():
    Vs = choice(10, 20, 50); R = choice(5, 10, 25); X = choice(5, 10, 20)
    P = Vs * Vs / (4 * R)
    return nat(f"A source of {Vs} V (rms) has internal impedance $Z_s={R}+j{X}\\,\\Omega$. The maximum average power (in W) that can be delivered to a load whose resistance and reactance are both adjustable is ______.", P, tol=P * 0.01,
               read="Both R and X of the load are free ⇒ conjugate matching.",
               concept="Z_L = Z_s* cancels the reactance; P_max = |V|²/(4R_s).",
               steps=[f"Z_L = {R} − j{X} Ω.", f"Total impedance = {2*R} Ω, I = {Vs}/{2*R} A.", f"P = I²R_L = {Vs}²/(4·{R}) = {sig(P)} W."],
               trap="If only R_L were adjustable you would use R_L = |Z_s| instead — read which parts are variable.")


@tpl(S, 'circuit', 2)
def n_nodal():
    Vs = choice(10, 12, 20); Is = choice(1, 2, 3); R1 = choice(2, 4, 5); R2 = choice(4, 5, 10)
    VA = (Vs / R1 + Is) / (1 / R1 + 1 / R2)
    return nat(f"Node A connects to a {Vs} V source through {R1} Ω and to ground through {R2} Ω. A {Is} A current source injects current into node A from ground. The voltage at node A (in V) is ______ (rounded to two decimals).", VA, tol=0.02,
               read="One unknown node voltage ⇒ one KCL equation. Write currents leaving A = currents entering A.",
               concept="Nodal analysis: Σ(currents leaving node) = 0.",
               steps=[f"(V_A − {Vs})/{R1} + V_A/{R2} − {Is} = 0.", f"V_A(1/{R1} + 1/{R2}) = {Vs}/{R1} + {Is}.", f"V_A = {sig(VA,4)} V."],
               trap="Sign of the current source term: current injected INTO the node enters with the opposite sign to 'leaving' currents.")


@tpl(S, 'twoport', 2)
def n_tnetwork():
    a, b, c = choice(2, 4, 5), choice(3, 6, 10), choice(1, 4, 8)
    ask = choice('z11', 'z12', 'y11')
    z11, z22, z12 = a + c, b + c, c
    dz = z11 * z22 - z12 * z12
    y11 = z22 / dz
    val = {'z11': z11, 'z12': z12, 'y11': y11}[ask]
    return nat(f"A T-network has series arm {a} Ω at port 1, series arm {b} Ω at port 2, and a shunt arm of {c} Ω. The parameter ${ask[0]}_{{{ask[1:]}}}$ (in {'Ω' if ask[0]=='z' else 'S'}) is ______ (rounded to three decimals).", val, tol=max(abs(val) * 0.01, 0.001),
               read=f"Identify which port is driven and which is open/short: {'z-parameters use open circuits' if ask[0]=='z' else 'y-parameters use short circuits'}.",
               concept="T network: z₁₁ = Za + Zc, z₂₂ = Zb + Zc, z₁₂ = z₂₁ = Zc. y = z⁻¹, so y₁₁ = z₂₂/Δz.",
               steps=[f"z₁₁ = {z11}, z₂₂ = {z22}, z₁₂ = {z12}.", f"Δz = {z11}·{z22} − {z12}² = {dz}." if ask == 'y11' else "Read directly.", f"Answer: {sig(val,4)}."],
               trap="y₁₁ is NOT 1/z₁₁ — the inverse is a matrix inverse.")


fixed(S, 'twoport', 1, 'msq', "For a linear passive two-port network built only from resistors, which statements are correct?",
      ["$z_{12}=z_{21}$", "$y_{12}=y_{21}$", "$AD-BC=1$", "$h_{12}=h_{21}$"], 'ABC',
      read="Passive RLC network ⇒ reciprocal. Recall how reciprocity appears in each parameter set.",
      concept="Reciprocity: z₁₂ = z₂₁, y₁₂ = y₂₁, AD − BC = 1, h₁₂ = −h₂₁.",
      steps=["A, B, C hold for reciprocal networks.", "For h-parameters the condition is h₁₂ = −h₂₁, so D is false."],
      trap="Forgetting the minus sign in the h-parameter reciprocity condition.")

fixed(S, 'circuit', 1, 'mcq', "In a network containing a dependent source, the Thevenin resistance is found by",
      ["killing only independent sources and applying a test source at the terminals",
       "killing all sources including dependent ones", "dividing short-circuit voltage by open-circuit current", "it cannot be found"], 'A',
      read="Dependent sources depend on circuit variables, so they must stay active.",
      concept="With dependent sources, R_th = V_test/I_test (or V_oc/I_sc). Never kill a dependent source.",
      steps=["Keep dependent sources; deactivate independent ones; apply V_test, compute I_test."],
      trap="Killing the dependent source gives a wrong R_th; R_th can even be negative with dependent sources.")

fixed(S, 'circuit', 2, 'nat', "In a linear reciprocal network, a 10 V source at port 1 produces a short-circuit current of 2 A at port 2. If the 10 V source is moved to port 2, the short-circuit current at port 1 (in A) is ______.",
      ans=2, tol=0,
      read="Source and ammeter swap positions in a reciprocal network — the reciprocity theorem applies directly.",
      concept="Reciprocity: the ratio of response to excitation is unchanged when excitation and response positions are interchanged (for V-source ↔ short-circuit current).",
      steps=["Transfer ratio I/V = 2/10 is preserved.", "Current = 2 A."],
      trap="Assuming the network must be symmetric — reciprocity does not need symmetry.")


@tpl(S, 'circuit', 1)
def n_req():
    a, b, c, d = choice(2, 3, 6), choice(3, 6, 12), choice(4, 8), choice(1, 2, 5)
    val = par(par(a, b) + c, d * 4) if False else par(a, b) + par(c, c) + d
    return nat(f"Resistors {a} Ω and {b} Ω are in parallel; this combination is in series with two {c} Ω resistors that are in parallel with each other, and with a further {d} Ω resistor. The equivalent resistance (in Ω) is ______ (rounded to two decimals).", val, tol=0.01,
               read="Reduce step by step: each parallel group first, then add the series pieces.",
               concept="Series: R = ΣRᵢ. Parallel: 1/R = Σ1/Rᵢ; two equal resistors in parallel give R/2.",
               steps=[f"{a} ∥ {b} = {sig(par(a,b),4)} Ω.", f"{c} ∥ {c} = {sig(c/2)} Ω.", f"Total = {sig(par(a,b),4)} + {sig(c/2)} + {d} = {sig(val,4)} Ω."],
               trap="Adding parallel resistors directly.")


@tpl(S, 'ac', 1)
def n_phasor_sum():
    A, B = choice(3, 5, 6, 8), choice(4, 12, 8, 6)
    val = math.hypot(A, B)
    return nat(f"Two series-connected elements carry the same current; the voltage across one is ${A}\\sin(\\omega t)$ V and across the other is ${B}\\cos(\\omega t)$ V. The amplitude of the total voltage (in V) is ______ (rounded to two decimals).", val, tol=0.02,
               read="Sine and cosine of the same frequency are 90° apart — add them as phasors, not as numbers.",
               concept="A sin ωt + B cos ωt = √(A² + B²) sin(ωt + tan⁻¹(B/A)).",
               steps=[f"√({A}² + {B}²) = {sig(val,4)} V."], trap=f"Adding amplitudes ({A + B} V).")


@tpl(S, 'transient', 1)
def n_energy():
    L = choice(2, 5, 10, 20); I = choice(1, 2, 3, 0.5)
    val = 0.5 * L * 1e-3 * I * I * 1e3
    return nat(f"A {L} mH inductor carries a steady current of {I} A. The energy stored in it (in mJ) is ______ (rounded to two decimals).", val, tol=0.01,
               read="Energy in an inductor depends on current, not voltage (a steady current means zero voltage across an ideal inductor).",
               concept="W = ½LI² (inductor), ½CV² (capacitor).",
               steps=[f"W = ½ × {L}×10⁻³ × {I}² = {sig(val/1e3,4)} J = {sig(val,4)} mJ."], trap="Forgetting the ½.")
