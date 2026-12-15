from common import *
S = 'analog'


@tpl(S, 'diode', 1)
def a_rectifier():
    Vm = choice(10, 12, 20, 15); kind = choice('half', 'full')
    val = Vm / math.pi if kind == 'half' else 2 * Vm / math.pi
    return nat(f"An ideal {kind}-wave rectifier is fed with a sinusoid of peak {Vm} V and drives a resistive load. The average (DC) load voltage (in V) is ______ (rounded to two decimals).", val, tol=0.02,
               read="'Ideal' ⇒ no diode drop. Decide half-wave or full-wave — the DC value doubles for full-wave.",
               concept="Half-wave: V_dc = V_m/π. Full-wave: V_dc = 2V_m/π.",
               steps=[f"V_dc = {'' if kind=='half' else '2·'}{Vm}/π = {sig(val,4)} V."],
               trap="Using rms (V_m/√2) instead of average.")


@tpl(S, 'diode', 1)
def a_clamper():
    Vm = choice(5, 10, 8); Vb = choice(0, 2, 3)
    # positive clamper with ideal diode (diode pointing up from output to ground?) -> output min = Vb? Keep generic: negative peak clamped to +Vb
    vmax = 2 * Vm + Vb
    return nat(f"A sinusoid of peak {Vm} V drives an ideal clamper (series capacitor, shunt ideal diode with a {Vb} V reference battery) that clamps the negative peak of the output to +{Vb} V. The positive peak of the output (in V) is ______.", vmax, tol=0,
               read="A clamper shifts the waveform without changing its peak-to-peak value. Find the shift from the clamped level.",
               concept="Output p-p = input p-p = 2V_m. If the minimum is clamped to V_b, the maximum is V_b + 2V_m.",
               steps=[f"Peak-to-peak = 2×{Vm} = {2*Vm} V.", f"Max = {Vb} + {2*Vm} = {vmax} V."],
               trap="Confusing a clamper (DC shift) with a clipper (cuts off the waveform).")


@tpl(S, 'diode', 2)
def a_ripple():
    Vm = choice(12, 15, 20); f = 50; RL = choice(500, 1000, 2000); C = choice(470, 1000, 220)
    kind = choice('half', 'full')
    fr = f if kind == 'half' else 2 * f
    Vr = Vm / (fr * RL * C * 1e-6)
    return nat(f"A {kind}-wave rectifier with a {C} μF capacitor filter feeds a {RL} Ω load from a {f} Hz supply of peak {Vm} V (ideal diodes). The approximate peak-to-peak ripple voltage (in V) is ______ (rounded to two decimals).", Vr, tol=Vr * 0.02,
               read="Capacitor-filter ripple depends on how long the capacitor discharges between peaks: period of the ripple, not of the mains.",
               concept="V_r ≈ V_m / (f_r R C), f_r = f (half-wave) or 2f (full-wave).",
               steps=[f"f_r = {fr} Hz.", f"V_r = {Vm}/({fr}·{RL}·{C}×10⁻⁶) = {sig(Vr,4)} V."],
               trap="Using 50 Hz for a full-wave rectifier (the ripple frequency is 100 Hz).")


@tpl(S, 'amp', 2)
def a_ce_gain():
    IC = choice(1, 2, 0.5); RC = choice(2, 4, 5, 10); beta = choice(100, 150, 200); RL = choice(0, 4, 10)
    gm = IC / 25.0  # S (mA/mV)
    Reff = RC if RL == 0 else par(RC, RL)
    Av = gm * 1000 * Reff  # mS*kΩ = unitless
    ld = "no load" if RL == 0 else f"a {RL} kΩ load"
    return nat(f"A common-emitter amplifier (emitter fully bypassed) has $I_C={IC}$ mA, $R_C={RC}$ kΩ, β = {beta} and {ld}. Take $V_T=25$ mV and neglect $r_o$. The magnitude of the small-signal voltage gain is ______ (rounded to one decimal).", Av, tol=Av * 0.01,
               read="Bypassed emitter ⇒ gain = g_m × (total collector load). β is a distractor for the gain magnitude.",
               concept="g_m = I_C/V_T; |A_v| = g_m (R_C ∥ R_L).",
               steps=[f"g_m = {IC}/25 mA/mV = {sig(gm*1000,4)} mS.", f"R_C ∥ R_L = {sig(Reff,4)} kΩ.", f"|A_v| = {sig(gm*1000,4)} mS × {sig(Reff,4)} kΩ = {sig(Av,4)}."],
               trap="Including β in the gain — β matters for input resistance r_π = β/g_m, not for A_v.")


@tpl(S, 'amp', 2)
def a_degenerated():
    RC = choice(4, 5, 10); RE = choice(0.5, 1, 2); IC = choice(1, 2)
    re = 25 / IC / 1000  # kΩ
    Av = RC / (re + RE)
    return nat(f"A CE amplifier has $R_C={RC}$ kΩ and an unbypassed emitter resistor $R_E={RE}$ kΩ, with $I_C={IC}$ mA, $V_T=25$ mV and large β. The magnitude of its voltage gain is ______ (rounded to two decimals).", Av, tol=Av * 0.01,
               read="Unbypassed R_E ⇒ emitter degeneration: gain ≈ R_C/(r_e + R_E).",
               concept="|A_v| = R_C/(r_e + R_E), r_e = V_T/I_E ≈ 1/g_m. Degeneration trades gain for linearity and stability.",
               steps=[f"r_e = 25 mV/{IC} mA = {sig(re*1000)} Ω.", f"|A_v| = {RC}k/({sig(re*1000)} + {RE*1000:g}) Ω = {sig(Av,4)}."],
               trap="Ignoring r_e when R_E is small — here it changes the answer noticeably.")


@tpl(S, 'amp', 1)
def a_mos_gm():
    k = choice(2, 4, 1); ID = choice(0.5, 1, 2)
    gm = math.sqrt(2 * k * ID)
    return nat(f"A MOSFET in saturation has $\\mu_nC_{{ox}}W/L={k}$ mA/V² and $I_D={ID}$ mA. Its transconductance $g_m$ (in mA/V) is ______ (rounded to two decimals).", gm, tol=0.02,
               read="Only k and I_D are given, so use the g_m form that needs only those.",
               concept="g_m = k·V_ov = 2I_D/V_ov = √(2kI_D).",
               steps=[f"g_m = √(2·{k}·{ID}) = {sig(gm,4)} mA/V."],
               trap="Using the BJT formula I/V_T for a MOSFET.")


@tpl(S, 'amp', 2)
def a_miller():
    Av = choice(50, 100, 99); Cf = choice(1, 2, 5); Rs = choice(1, 10, 2)  # pF, kΩ
    Cin = Cf * (1 + Av)
    fH = 1 / (2 * math.pi * Rs * 1e3 * Cin * 1e-12) / 1e6
    return nat(f"An inverting amplifier of gain −{Av} has a {Cf} pF capacitor between its input and output, and is driven from a {Rs} kΩ source. Using the Miller approximation, the upper 3-dB frequency (in MHz) is ______ (rounded to two decimals).", fH, tol=fH * 0.01,
               read="A feedback capacitor across an inverting gain stage ⇒ Miller multiplication at the input.",
               concept="C_in = C_f(1 + |A|). Pole at f = 1/(2πR_s C_in).",
               steps=[f"C_in = {Cf}(1 + {Av}) = {sig(Cin)} pF.", f"f_H = 1/(2π·{Rs}k·{sig(Cin)}p) = {sig(fH,4)} MHz."],
               trap="Using C_f directly without Miller multiplication.")


@tpl(S, 'amp', 1)
def a_mirror():
    Iref = choice(100, 200, 50); r = choice(2, 3, 4, 0.5)
    val = Iref * r
    return nat(f"In a MOSFET current mirror with all devices in saturation (ignore channel-length modulation), the reference device has $W/L=10$ and carries {Iref} μA. The output device has $W/L={sig(10*r)}$. The output current (in μA) is ______.", val, tol=0,
               read="Same V_GS on both transistors ⇒ current scales with aspect ratio.",
               concept="I_out/I_ref = (W/L)_out / (W/L)_ref.",
               steps=[f"I_out = {Iref} × {sig(10*r)}/10 = {sig(val)} μA."],
               trap="Inverting the ratio.")


@tpl(S, 'amp', 2)
def a_diffamp():
    Ad = choice(100, 200, 500); cmrr_db = choice(60, 80, 40)
    Acm = Ad / 10 ** (cmrr_db / 20)
    vd = choice(1, 2); vcm = choice(1, 2)  # mV, V
    vo = Ad * vd * 1e-3 + Acm * vcm
    return nat(f"A differential amplifier has differential gain {Ad} and CMRR of {cmrr_db} dB. Inputs are $v_1 = {vcm} + {vd/2}\\times10^{{-3}}$ V and $v_2 = {vcm} - {vd/2}\\times10^{{-3}}$ V. The output magnitude (in V), assuming the two components add, is ______ (rounded to three decimals).", vo, tol=vo * 0.01,
               read="Split inputs into differential part v_d = v₁ − v₂ and common-mode part v_cm = (v₁ + v₂)/2.",
               concept="v_o = A_d v_d + A_cm v_cm, with CMRR = A_d/A_cm.",
               steps=[f"v_d = {vd} mV, v_cm = {vcm} V.", f"A_cm = {Ad}/10^{{{cmrr_db}/20}} = {sig(Acm,4)}.", f"v_o = {Ad}×{vd}m + {sig(Acm,4)}×{vcm} = {sig(vo,4)} V."],
               trap="Using CMRR in dB directly as a ratio.")


@tpl(S, 'opamp', 1)
def a_inverting():
    Rf = choice(10, 47, 100, 22); R1 = choice(1, 2, 10, 4.7); vin = choice(0.1, 0.2, -0.5, 0.05)
    kind = choice('inv', 'non')
    if kind == 'inv':
        val = -Rf / R1 * vin
        ct = f"inverting amplifier with $R_f={Rf}$ kΩ and $R_1={R1}$ kΩ"
        st = [f"v_o = −(R_f/R₁)v_in = −({Rf}/{R1})({vin}) = {sig(val,4)} V."]
    else:
        val = (1 + Rf / R1) * vin
        ct = f"non-inverting amplifier with $R_f={Rf}$ kΩ and $R_1={R1}$ kΩ"
        st = [f"v_o = (1 + R_f/R₁)v_in = (1 + {Rf}/{R1})({vin}) = {sig(val,4)} V."]
    return nat(f"An ideal op-amp is used as {'an' if kind == 'inv' else 'a'} {ct}. For $v_{{in}}={vin}$ V the output (in V) is ______ (rounded to two decimals).", val, tol=max(abs(val) * 0.01, 0.01),
               read="Identify the configuration first; signs and the '+1' differ.",
               concept="Ideal op-amp: virtual short (v₊ = v₋) and zero input current.",
               steps=st, trap="Missing the '1 +' of the non-inverting gain or the minus sign of the inverting gain.")


@tpl(S, 'opamp', 2)
def a_summer():
    R1, R2, Rf = choice(10, 20), choice(10, 5), choice(20, 10, 40)
    v1, v2 = choice(1, 0.5, 2), choice(-1, 0.5, 1.5)
    val = -(Rf / R1 * v1 + Rf / R2 * v2)
    return nat(f"An ideal inverting summer has inputs $v_1={v1}$ V through {R1} kΩ and $v_2={v2}$ V through {R2} kΩ, with feedback resistor {Rf} kΩ. The output voltage (in V) is ______.", val, tol=0.01,
               read="Virtual ground at the inverting node ⇒ input currents add and all flow through R_f.",
               concept="v_o = −R_f(v₁/R₁ + v₂/R₂).",
               steps=[f"v_o = −{Rf}({v1}/{R1} + {v2}/{R2}) = {sig(val,4)} V."],
               trap="Sign errors when one input is negative.")


@tpl(S, 'opamp', 2)
def a_schmitt():
    Vsat = choice(10, 12, 15); R1 = choice(10, 20); R2 = choice(10, 40, 30)
    VT = Vsat * R1 / (R1 + R2)
    val = 2 * VT
    return nat(f"An inverting Schmitt trigger uses an op-amp with output saturating at ±{Vsat} V. Positive feedback is through $R_2={R2}$ kΩ from output to the non-inverting input, which is connected to ground through $R_1={R1}$ kΩ. The hysteresis width (in V) is ______ (rounded to two decimals).", val, tol=0.02,
               read="Hysteresis width = upper threshold − lower threshold. Thresholds come from the divider at the + input.",
               concept="V_T± = ±V_sat·R₁/(R₁ + R₂); width = 2V_sat R₁/(R₁ + R₂).",
               steps=[f"V_T = {Vsat}·{R1}/({R1}+{R2}) = {sig(VT,4)} V.", f"Width = 2×{sig(VT,4)} = {sig(val,4)} V."],
               trap="Swapping R₁ and R₂ in the divider.")


@tpl(S, 'opamp', 2)
def a_wien():
    R = choice(1, 10, 2.2, 4.7); C = choice(10, 1, 100)  # kΩ, nF
    f = 1 / (2 * math.pi * R * 1e3 * C * 1e-9)
    return nat(f"A Wien-bridge oscillator uses equal $R={R}$ kΩ and $C={C}$ nF in its frequency-selective network. The oscillation frequency (in kHz) is ______ (rounded to two decimals); (minimum amplifier gain is 3).", f / 1e3, tol=f / 1e3 * 0.01,
               read="Two things are asked implicitly about Wien oscillators: frequency and required gain. Here only frequency.",
               concept="Wien bridge: f₀ = 1/(2πRC), feedback factor 1/3 at f₀ ⇒ needs gain 3 (Barkhausen).",
               steps=[f"f₀ = 1/(2π·{R}k·{C}n) = {sig(f/1e3,4)} kHz."],
               trap="Using 1/(2π√6 RC) — that is the RC phase-shift oscillator.")


@tpl(S, 'opamp', 2)
def a_phase_margin():
    A0 = 1e5; fp1 = choice(10, 20)  # Hz
    beta = choice(0.1, 0.2, 0.5)
    fp2 = choice(1e6, 2e6, 4e6)
    # unity loop gain crossover approx: A0*beta*fp1 = GBW*beta
    fc = A0 * beta * fp1
    pm = 180 - 90 - math.degrees(math.atan(fc / fp2))
    return nat(f"An op-amp has DC gain {sig(A0)} with poles at {fp1} Hz and {sig(fp2/1e6)} MHz. It is used with a frequency-independent feedback factor β = {beta}. Assuming the loop-gain crossover is set by the dominant pole, the phase margin (in degrees) is ______ (rounded to one decimal).", pm, tol=0.5,
               read="Phase margin = 180° + ∠(loop gain) at the frequency where |loop gain| = 1. Find that frequency first.",
               concept="With a dominant pole, |Aβ| = 1 at f_c ≈ A₀β f_p1 (gain-bandwidth × β). Each pole well below f_c contributes ≈ −90°.",
               steps=[f"f_c = {sig(A0)}×{beta}×{fp1} = {sig(fc)} Hz.", f"Phase = −90° − tan⁻¹({sig(fc)}/{sig(fp2)}) = −{sig(90+math.degrees(math.atan(fc/fp2)),4)}°.", f"PM = {sig(pm,4)}°."],
               trap="Feedback β = 1 (unity-gain buffer) is the worst case for stability — larger β means higher crossover and lower PM.")


fixed(S, 'opamp', 1, 'mcq', "An ideal op-amp integrator with $R=10$ kΩ, $C=0.1$ μF has a 1 V DC step applied at its input at $t=0$ (capacitor initially uncharged). The output after 1 ms is",
      ["−1 V", "+1 V", "−10 V", "−0.1 V"], 'A',
      read="Inverting integrator: v_o = −(1/RC)∫v_in dt. Compute RC first.",
      concept="Constant input ⇒ linear ramp with slope −V_in/RC.",
      steps=["RC = 10k × 0.1μ = 1 ms.", "v_o = −(1/1 ms)(1 V)(1 ms) = −1 V."],
      trap="Forgetting the inverting sign.")

fixed(S, 'opamp', 1, 'msq', "Dominant-pole (Miller) compensation of a two-stage op-amp",
      ["moves one pole to a much lower frequency", "splits the two poles apart (pole splitting)", "increases the phase margin", "increases the open-loop gain-bandwidth product"], 'ABC',
      read="Recall what the Miller capacitor does to the two dominant poles.",
      concept="Miller compensation lowers the first pole (via Miller multiplication) and pushes the second pole higher ⇒ better phase margin, at the cost of bandwidth.",
      steps=["A ✓, B ✓, C ✓.", "D ✗: GBW is set by g_m1/C_c and usually reduces compared with the uncompensated case."],
      trap="Assuming compensation improves speed — it improves stability.")
