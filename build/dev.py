from common import *
S = 'dev'
q_e = 1.6e-19


@tpl(S, 'bands', 1)
def d_minority():
    ni = 1.5e10; ND = choice(1e15, 1e16, 2e16, 5e15)
    p = ni * ni / ND
    return nat(f"Silicon at 300 K ($n_i = 1.5\\times10^{{10}}$ cm⁻³) is doped with $N_D = {sig(ND/10**int(math.log10(ND)))}\\times10^{{{int(math.log10(ND))}}}$ cm⁻³ donors. The equilibrium hole concentration (in units of $10^4$ cm⁻³) is ______ (rounded to two decimals).", p / 1e4, tol=p / 1e4 * 0.01,
               read="n-type with full ionisation: n ≈ N_D. Holes are minority carriers — use the mass-action law.",
               concept="Mass-action law: n·p = nᵢ² in equilibrium.",
               steps=[f"n ≈ {sig(ND)} cm⁻³.", f"p = nᵢ²/n = (2.25×10²⁰)/{sig(ND)} = {sig(p,4)} cm⁻³ = {sig(p/1e4,4)} × 10⁴."],
               trap="Answering in the wrong unit scale — the blank is in units of 10⁴ cm⁻³.")


@tpl(S, 'bands', 1)
def d_wavelength():
    Eg = choice(1.12, 1.42, 0.66, 2.26, 1.9)
    lam = 1.24 / Eg
    return nat(f"A semiconductor has a band gap of {Eg} eV. The longest wavelength of light (in μm) it can absorb by band-to-band transitions is ______ (rounded to two decimals).", lam, tol=0.01,
               read="'Longest wavelength' ⇔ smallest photon energy that still bridges the gap, i.e. E_photon = E_g.",
               concept="λ(μm) = 1.24 / E(eV).",
               steps=[f"λ = 1.24/{Eg} = {sig(lam,4)} μm."],
               trap="Inverting the relation (λ ∝ 1/E, so a larger gap means a SHORTER cut-off wavelength).")


@tpl(S, 'transport', 1)
def d_resistivity():
    N = choice(1e15, 1e16, 5e15); mu = choice(1350, 1200, 480, 400)
    typ = 'donor' if mu > 600 else 'acceptor'
    rho = 1 / (q_e * N * mu)
    return nat(f"Silicon doped with {sig(N/10**int(math.log10(N)))}×10^{int(math.log10(N))} cm⁻³ {typ}s has majority-carrier mobility {mu} cm²/V·s. Its resistivity (in Ω·cm) is ______ (rounded to two decimals).", rho, tol=rho * 0.01,
               read="Extrinsic semiconductor: minority carriers contribute negligibly to conductivity.",
               concept="σ = q(nμₙ + pμₚ) ≈ qNμ for the majority carrier; ρ = 1/σ.",
               steps=[f"σ = 1.6×10⁻¹⁹ × {sig(N)} × {mu} = {sig(q_e*N*mu,4)} S/cm.", f"ρ = {sig(rho,4)} Ω·cm."],
               trap="Using cm and m inconsistently — keep everything in cm units.")


@tpl(S, 'transport', 2)
def d_diffusion():
    D = choice(10, 25, 35); dn = choice(1e15, 1e16, 5e15); W = choice(1, 2, 5)  # μm
    J = q_e * D * dn / (W * 1e-4)
    return nat(f"In a p-type region the electron concentration falls linearly from {sig(dn/10**int(math.log10(dn)))}×10^{int(math.log10(dn))} cm⁻³ to zero over {W} μm. With $D_n = {D}$ cm²/s, the magnitude of the electron diffusion current density (in A/cm²) is ______ (rounded to two decimals).", J, tol=J * 0.01,
               read="Linear profile ⇒ constant gradient. Convert μm to cm.",
               concept="J_n,diff = q Dₙ dn/dx.",
               steps=[f"dn/dx = {sig(dn)}/({W}×10⁻⁴ cm) = {sig(dn/(W*1e-4))} cm⁻⁴.", f"J = 1.6×10⁻¹⁹ × {D} × {sig(dn/(W*1e-4))} = {sig(J,4)} A/cm²."],
               trap="Forgetting 1 μm = 10⁻⁴ cm.")


@tpl(S, 'transport', 1)
def d_einstein():
    mu = choice(1350, 480, 8500, 400)
    D = mu * 0.0259
    return nat(f"At 300 K ($kT/q = 25.9$ mV), a carrier with mobility {mu} cm²/V·s has diffusion coefficient (in cm²/s) ______ (rounded to one decimal).", D, tol=D * 0.01,
               read="Mobility given, diffusivity asked ⇒ Einstein relation.",
               concept="D/μ = kT/q.",
               steps=[f"D = {mu} × 0.0259 = {sig(D,4)} cm²/s."],
               trap="Using 26 V instead of 0.026 V.")


@tpl(S, 'pn', 2)
def d_vbi():
    NA = choice(1e16, 1e17, 1e18); ND = choice(1e15, 1e16, 1e17); ni = 1.5e10
    V = 0.0259 * math.log(NA * ND / ni ** 2)
    return nat(f"A silicon p-n junction has $N_A=10^{{{int(math.log10(NA))}}}$ cm⁻³ and $N_D=10^{{{int(math.log10(ND))}}}$ cm⁻³, $n_i=1.5\\times10^{{10}}$ cm⁻³, $kT/q=0.0259$ V. The built-in potential (in V) is ______ (rounded to two decimals).", V, tol=0.01,
               read="Equilibrium junction, both dopings given ⇒ built-in potential formula.",
               concept="V_bi = (kT/q) ln(N_A N_D / nᵢ²).",
               steps=[f"N_A N_D / nᵢ² = {sig(NA*ND/ni**2,4)}.", f"ln(…) = {sig(math.log(NA*ND/ni**2),4)}.", f"V_bi = {sig(V,4)} V."],
               trap="Using log₁₀ instead of ln.")


@tpl(S, 'pn', 2)
def d_capacitance():
    Vbi = choice(0.7, 0.8, 0.75); C0 = choice(10, 20, 40); VR = choice(2, 5, 8)
    C = C0 * math.sqrt(Vbi / (Vbi + VR))
    return nat(f"An abrupt p-n junction has $V_{{bi}}={Vbi}$ V and zero-bias depletion capacitance {C0} pF. At a reverse bias of {VR} V its depletion capacitance (in pF) is ______ (rounded to two decimals).", C, tol=C * 0.01,
               read="Abrupt junction: depletion width ∝ √(V_bi + V_R) and C ∝ 1/W.",
               concept="C_j = C_j0 / √(1 + V_R/V_bi) for an abrupt junction (exponent ½).",
               steps=[f"C = {C0}·√({Vbi}/({Vbi}+{VR})) = {sig(C,4)} pF."],
               trap="Forgetting V_bi and scaling with V_R alone.")


@tpl(S, 'pn', 1)
def d_diode_ratio():
    dv = choice(60, 120, 18, 36)
    r = math.exp(dv / 25.9)
    return nat(f"A forward-biased ideal diode ($V \\gg V_T$, $V_T=25.9$ mV) has its voltage increased by {dv} mV. The current increases by a factor of ______ (rounded to two decimals).", r, tol=r * 0.01,
               read="Ratio of currents ⇒ I_s cancels. Only the voltage difference matters.",
               concept="I ≈ I_s e^{V/V_T} ⇒ I₂/I₁ = e^{ΔV/V_T}. Rule of thumb: ×10 per ~60 mV.",
               steps=[f"I₂/I₁ = e^{{{dv}/25.9}} = {sig(r,4)}."],
               trap="Using a linear ratio of voltages.")


@tpl(S, 'mos', 2)
def d_mosfet():
    k = choice(1, 2, 4)  # mA/V^2 (μnCox W/L)
    VT = choice(0.5, 0.7, 1); VGS = VT + choice(0.5, 1, 1.5); VDS = choice(0.2, 0.3, 3)
    Vov = VGS - VT
    if VDS >= Vov:
        I = 0.5 * k * Vov ** 2; reg = 'saturation'
        st = f"V_DS = {VDS} ≥ V_ov = {sig(Vov)} ⇒ saturation; I_D = ½·{k}·{sig(Vov)}² = {sig(I,4)} mA."
    else:
        I = k * (Vov * VDS - VDS ** 2 / 2); reg = 'triode'
        st = f"V_DS = {VDS} < V_ov = {sig(Vov)} ⇒ triode; I_D = {k}[{sig(Vov)}·{VDS} − {VDS}²/2] = {sig(I,4)} mA."
    return nat(f"An n-MOSFET has $\\mu_nC_{{ox}}W/L = {k}$ mA/V² and $V_T={VT}$ V. With $V_{{GS}}={sig(VGS)}$ V and $V_{{DS}}={VDS}$ V (ignore channel-length modulation), the drain current (in mA) is ______ (rounded to three decimals).", I, tol=max(I * 0.01, 0.002),
               read="First decide the region of operation by comparing V_DS with V_GS − V_T. The formula depends on it.",
               concept="Triode: I = k[(V_ov)V_DS − V_DS²/2]; saturation: I = ½k V_ov² (V_DS ≥ V_ov).",
               steps=[f"V_ov = {sig(VGS)} − {VT} = {sig(Vov)} V.", st],
               trap="Using the saturation formula without checking the region.")


@tpl(S, 'mos', 1)
def d_cox():
    tox = choice(2, 5, 10, 20)
    cox = 3.9 * 8.854e-14 / (tox * 1e-7)  # F/cm^2
    return nat(f"The gate oxide (SiO₂, $\\varepsilon_r=3.9$, $\\varepsilon_0=8.854\\times10^{{-14}}$ F/cm) of a MOS capacitor is {tox} nm thick. $C_{{ox}}$ (in fF/μm²) is ______ (rounded to two decimals).", cox * 1e15 / 1e8, tol=cox * 1e7 * 0.01,
               read="Parallel-plate capacitance per unit area. Unit conversion is the real work: F/cm² → fF/μm².",
               concept="C_ox = ε_ox / t_ox. 1 F/cm² = 10¹⁵ fF / 10⁸ μm² = 10⁷ fF/μm².",
               steps=[f"C_ox = 3.9×8.854×10⁻¹⁴ / ({tox}×10⁻⁷ cm) = {sig(cox,4)} F/cm².", f"= {sig(cox*1e7,4)} fF/μm²."],
               trap="nm → cm is 10⁻⁷, not 10⁻⁹.")


@tpl(S, 'opto', 2)
def d_solar():
    Voc = choice(0.6, 0.65, 0.7); Isc = choice(30, 35, 40); FF = choice(0.75, 0.8, 0.7); Pin = choice(100, 80)  # mA/cm^2? use mA, Pin mW for 1 cm^2
    eta = Voc * Isc * FF / Pin * 100
    return nat(f"A 1 cm² solar cell under {Pin} mW/cm² illumination has $V_{{oc}}={Voc}$ V, $I_{{sc}}={Isc}$ mA and fill factor {FF}. Its efficiency (in %) is ______ (rounded to one decimal).", eta, tol=0.2,
               read="Efficiency = maximum electrical output / optical input. The fill factor converts V_oc·I_sc to P_max.",
               concept="P_max = FF · V_oc · I_sc; η = P_max / P_in.",
               steps=[f"P_max = {FF} × {Voc} × {Isc} = {sig(FF*Voc*Isc,4)} mW.", f"η = {sig(FF*Voc*Isc,4)}/{Pin} = {sig(eta,4)} %."],
               trap="Forgetting the fill factor (V_oc and I_sc are never reached simultaneously).")


@tpl(S, 'bjt', 1)
def d_bjt_beta():
    a = choice(0.98, 0.99, 0.995, 0.95)
    b = a / (1 - a)
    return nat(f"A BJT has common-base current gain $\\alpha={a}$. Its common-emitter current gain $\\beta$ is ______ (rounded to one decimal).", b, tol=b * 0.01,
               read="Convert between α and β.",
               concept="β = α/(1 − α), since I_C = αI_E and I_E = I_B + I_C.",
               steps=[f"β = {a}/(1 − {a}) = {sig(b,4)}."],
               trap="Small changes in α change β a lot — keep enough decimal places.")


fixed(S, 'bands', 1, 'msq', "Which of the following statements are correct?",
      ["GaAs is a direct band-gap semiconductor", "Silicon is an indirect band-gap semiconductor",
       "Indirect band-gap materials are preferred for efficient LEDs", "Radiative recombination in indirect materials needs a phonon"], 'ABD',
      read="Recall which materials are direct/indirect and what that means for light emission.",
      concept="In direct band gap materials the CB minimum and VB maximum are at the same k, so photon emission conserves momentum without a phonon ⇒ efficient LEDs/lasers.",
      steps=["A ✓, B ✓.", "C ✗: LEDs use direct-gap materials (GaAs, GaN, InP).", "D ✓: momentum must be supplied by a phonon."],
      trap="Silicon is used for photodiodes and solar cells (absorption is fine) but is a poor light emitter.")

fixed(S, 'mos', 1, 'mcq', "Under ideal constant-field (Dennard) scaling of a MOSFET by a factor $\\kappa>1$, the power density",
      ["remains constant", "increases by $\\kappa$", "decreases by $\\kappa^2$", "increases by $\\kappa^2$"], 'A',
      read="Constant-field scaling: all dimensions and voltages divided by κ, doping multiplied by κ.",
      concept="Current ↓κ, voltage ↓κ ⇒ power per device ↓κ²; area ↓κ² ⇒ power density unchanged. Delay ↓κ.",
      steps=["P/device ∝ VI ∝ 1/κ².", "Area ∝ 1/κ².", "Power density constant."],
      trap="Constant-VOLTAGE scaling (not constant-field) makes power density rise as κ³.")

fixed(S, 'mos', 2, 'mcq', "For an ideal MOS capacitor on p-type silicon, the high-frequency C–V curve shows minimum capacitance in",
      ["strong inversion", "accumulation", "flat-band", "it is constant for all biases"], 'A',
      read="Think about where the depletion layer is widest and whether inversion charge can follow a high-frequency signal.",
      concept="p-substrate: negative gate → accumulation (C = C_ox); positive → depletion (C falls); strong inversion at HF: inversion charge can't respond, depletion width is maximum ⇒ C = C_min.",
      steps=["C = C_ox in series with C_dep; C_dep is smallest at maximum depletion width, reached at threshold and held in HF inversion."],
      trap="In the LOW-frequency curve the capacitance returns to C_ox in strong inversion.")

fixed(S, 'pn', 1, 'mcq', "The breakdown mechanism in a Zener diode with breakdown voltage about 3 V is predominantly",
      ["tunnelling (Zener breakdown) with a negative temperature coefficient", "avalanche multiplication with a positive temperature coefficient",
       "thermal runaway", "punch-through"], 'A',
      read="Low breakdown voltage ⇒ heavily doped, very thin junction.",
      concept="< ~5 V: Zener (tunnelling) breakdown, TC negative. > ~7 V: avalanche, TC positive. Around 5–6 V the two cancel.",
      steps=["3 V ⇒ tunnelling dominates ⇒ negative TC."],
      trap="Calling every reverse-breakdown diode 'avalanche'.")
