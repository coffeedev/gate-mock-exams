from common import *
S = 'em'
c0 = 3e8; eta0 = 120 * math.pi


@tpl(S, 'waves', 1)
def e_skin():
    f = choice(1e6, 10e6, 100e6, 1e9); sigma = 5.8e7
    d = 1 / math.sqrt(math.pi * f * 4e-7 * math.pi * sigma)
    return nat(f"The skin depth (in μm) of copper (σ = 5.8×10⁷ S/m, μ = μ₀) at {sig(f/1e6)} MHz is ______ (rounded to two decimals).", d * 1e6, tol=d * 1e6 * 0.01,
               read="Good conductor ⇒ standard skin-depth formula.",
               concept="δ = 1/√(πfμσ). Fields decay as e^{−z/δ}.",
               steps=[f"δ = 1/√(π×{sig(f)}×4π×10⁻⁷×5.8×10⁷) = {sig(d*1e6,4)} μm."], trap="Using ω instead of f inside the root without the factor 2.")


@tpl(S, 'waves', 1)
def e_vp():
    er = choice(4, 9, 2.25, 16); f = choice(100, 300, 1000)  # MHz
    vp = c0 / math.sqrt(er); lam = vp / (f * 1e6)
    ask = choice('vp', 'lam')
    if ask == 'vp':
        return nat(f"A uniform plane wave travels in a lossless non-magnetic dielectric with $\\varepsilon_r={er}$. Its phase velocity (in units of $10^8$ m/s) is ______.", vp / 1e8, tol=0.01,
                   read="Non-magnetic ⇒ μ_r = 1; only ε_r slows the wave.",
                   concept="v_p = c/√(μ_rε_r).", steps=[f"v_p = 3×10⁸/√{er} = {sig(vp/1e8,4)}×10⁸ m/s."], trap="Dividing by ε_r instead of √ε_r.")
    return nat(f"A {f} MHz plane wave travels in a lossless non-magnetic dielectric with $\\varepsilon_r={er}$. Its wavelength (in m) is ______ (rounded to three decimals).", lam, tol=lam * 0.01,
               read="Find velocity in the medium first, then λ = v/f.",
               concept="λ = c/(f√ε_r).", steps=[f"λ = 3×10⁸/({f}×10⁶×{sig(math.sqrt(er))}) = {sig(lam,4)} m."], trap="Using free-space wavelength.")


@tpl(S, 'waves', 1)
def e_gamma_dielectric():
    er = choice(4, 9, 2.25, 16)
    n = math.sqrt(er)
    G = (1 - n) / (1 + n)
    ask = choice('G', 'T')
    if ask == 'G':
        return nat(f"A plane wave in air is normally incident on a lossless non-magnetic dielectric with $\\varepsilon_r={er}$. The reflection coefficient of the electric field is ______ (rounded to three decimals).", G, tol=0.002,
                   read="Normal incidence ⇒ Γ from the intrinsic impedances. Sign matters.",
                   concept="Γ = (η₂ − η₁)/(η₂ + η₁), η = η₀/√ε_r.",
                   steps=[f"η₂/η₁ = 1/√{er} = {sig(1/n,4)}.", f"Γ = ({sig(1/n,4)} − 1)/({sig(1/n,4)} + 1) = {sig(G,4)}."], trap="Getting the sign wrong: going to a denser medium gives negative Γ.")
    R = G * G
    return nat(f"A plane wave in air is normally incident on a lossless non-magnetic dielectric with $\\varepsilon_r={er}$. The fraction of incident power transmitted is ______ (rounded to three decimals).", 1 - R, tol=0.002,
               read="Power fraction ⇒ use |Γ|², then 1 − |Γ|².",
               concept="T_power = 1 − |Γ|² (lossless interface).",
               steps=[f"Γ = {sig(G,4)}.", f"Transmitted = 1 − {sig(R,4)} = {sig(1-R,4)}."], trap="Using |τ|² directly (needs impedance ratio correction).")


@tpl(S, 'tline', 1)
def e_vswr():
    G = choice(0.2, 0.25, 0.5, 1 / 3, 0.1)
    s = (1 + G) / (1 - G)
    return nat(f"A transmission line has reflection coefficient magnitude {sig(G,3)} at the load. The VSWR is ______ (rounded to two decimals).", s, tol=0.01,
               read="Direct conversion between |Γ| and VSWR.",
               concept="VSWR = (1 + |Γ|)/(1 − |Γ|).",
               steps=[f"VSWR = (1 + {sig(G,3)})/(1 − {sig(G,3)}) = {sig(s,4)}."], trap="")


@tpl(S, 'tline', 2)
def e_load_gamma():
    Z0 = choice(50, 75); R = choice(25, 100, 50, 150); X = choice(0, 25, 50, -50)
    ZL = complex(R, X)
    G = abs((ZL - Z0) / (ZL + Z0))
    s = (1 + G) / (1 - G)
    ask = choice('G', 'S')
    val = G if ask == 'G' else s
    zt = f"{R}" + (f" + j{X}" if X > 0 else (f" − j{-X}" if X < 0 else ''))
    return nat(f"A {Z0} Ω lossless line is terminated in $Z_L = {zt}\\ \\Omega$. The {'magnitude of the load reflection coefficient' if ask=='G' else 'VSWR on the line'} is ______ (rounded to three decimals).", val, tol=val * 0.01,
               read="Complex load: compute Γ as a complex ratio, then take its magnitude.",
               concept="Γ_L = (Z_L − Z₀)/(Z_L + Z₀); VSWR = (1+|Γ|)/(1−|Γ|).",
               steps=[f"Γ = ({zt} − {Z0})/({zt} + {Z0}).", f"|Γ| = |{sig((ZL-Z0).real)} + j{sig((ZL-Z0).imag)}|/|{sig((ZL+Z0).real)} + j{sig((ZL+Z0).imag)}| = {sig(G,4)}.", f"Answer: {sig(val,4)}."],
               trap="Taking magnitudes of numerator and denominator before subtracting.")


@tpl(S, 'tline', 1)
def e_quarter():
    Z0 = choice(50, 75); ZL = choice(100, 200, 25, 300)
    val = math.sqrt(Z0 * ZL)
    return nat(f"A {ZL} Ω resistive load is to be matched to a {Z0} Ω line with a quarter-wave transformer. Its characteristic impedance (in Ω) is ______ (rounded to two decimals).", val, tol=0.05,
               read="Quarter-wave transformer: Z_in = Z_T²/Z_L must equal Z₀.",
               concept="Z_T = √(Z₀Z_L).", steps=[f"Z_T = √({Z0}×{ZL}) = {sig(val,4)} Ω."], trap="Using the arithmetic mean.")


@tpl(S, 'tline', 2)
def e_stub():
    Z0 = choice(50, 75, 100); frac = choice(1 / 8, 1 / 6, 3 / 8, 1 / 12)
    kind = choice('short', 'open')
    bl = 2 * math.pi * frac
    X = Z0 * math.tan(bl) if kind == 'short' else -Z0 / math.tan(bl)
    fr = {1 / 8: 'λ/8', 1 / 6: 'λ/6', 3 / 8: '3λ/8', 1 / 12: 'λ/12'}[frac]
    return nat(f"A lossless {Z0} Ω line of length {fr} is {kind}-circuited at the far end. Its input impedance is $jX$; the value of $X$ (in Ω) is ______ (rounded to two decimals).", X, tol=max(abs(X) * 0.01, 0.05),
               read="Short-circuited line ⇒ jZ₀tan βl; open-circuited ⇒ −jZ₀cot βl. βl = 2π·(l/λ).",
               concept="Z_in = Z₀(Z_L + jZ₀ tan βl)/(Z₀ + jZ_L tan βl).",
               steps=[f"βl = 2π×{sig(frac,4)} = {sig(math.degrees(bl))}°.", f"X = {'Z₀ tan βl' if kind=='short' else '−Z₀ cot βl'} = {sig(X,4)} Ω."], trap="Using degrees/radians inconsistently.")


@tpl(S, 'waveguide', 1)
def e_cutoff():
    a = choice(2.286, 2, 3, 4)  # cm
    fc = c0 / (2 * a * 1e-2) / 1e9
    return nat(f"An air-filled rectangular waveguide has broad dimension $a={a}$ cm. The cutoff frequency of the TE₁₀ mode (in GHz) is ______ (rounded to two decimals).", fc, tol=fc * 0.01,
               read="TE₁₀ depends only on the broad dimension a.",
               concept="f_c,mn = (c/2)√((m/a)² + (n/b)²) ⇒ TE₁₀: c/(2a).",
               steps=[f"f_c = 3×10⁸/(2×{a}×10⁻²) = {sig(fc,4)} GHz."], trap="Using b or forgetting to convert cm to m.")


@tpl(S, 'waveguide', 2)
def e_guide_v():
    a = choice(2, 2.5, 3); f = choice(8, 10, 12)
    fc = c0 / (2 * a * 1e-2) / 1e9
    if f <= fc * 1.05:
        f = round(fc * 1.6)
    r = math.sqrt(1 - (fc / f) ** 2)
    ask = choice('vg', 'vp')
    val = c0 * r / 1e8 if ask == 'vg' else c0 / r / 1e8
    return nat(f"An air-filled rectangular waveguide with $a={a}$ cm carries the TE₁₀ mode at {f} GHz. The {'group' if ask=='vg' else 'phase'} velocity (in units of $10^8$ m/s) is ______ (rounded to two decimals).", val, tol=val * 0.01,
               read="Find f_c, then the factor √(1 − (f_c/f)²).",
               concept="v_g = c√(1 − (f_c/f)²) < c; v_p = c/√(1 − (f_c/f)²) > c; v_p·v_g = c².",
               steps=[f"f_c = {sig(fc,4)} GHz.", f"√(1 − ({sig(fc,4)}/{f})²) = {sig(r,4)}.", f"Answer = {sig(val,4)}×10⁸ m/s."], trap="Swapping group and phase velocity.")


@tpl(S, 'maxwell', 2)
def e_poynting():
    E0 = choice(10, 20, 100, 50); er = choice(1, 4, 9)
    eta = eta0 / math.sqrt(er)
    S_ = E0 * E0 / (2 * eta)
    return nat(f"A uniform plane wave with electric-field amplitude {E0} V/m travels in a lossless non-magnetic medium with $\\varepsilon_r={er}$. The time-average power density (in W/m²) is ______ (rounded to three decimals).", S_, tol=S_ * 0.01,
               read="Time-average Poynting vector with peak amplitude ⇒ factor ½.",
               concept="⟨S⟩ = E₀²/(2η), η = 120π/√ε_r Ω.",
               steps=[f"η = {sig(eta,4)} Ω.", f"⟨S⟩ = {E0}²/(2×{sig(eta,4)}) = {sig(S_,4)} W/m²."], trap="Missing the ½ (E₀ is the peak, not rms).")


@tpl(S, 'waves', 2)
def e_brewster():
    er = choice(3, 4, 9, 2.25)
    th = math.degrees(math.atan(math.sqrt(er)))
    return nat(f"For a parallel-polarised wave going from air into a non-magnetic dielectric with $\\varepsilon_r={er}$, the Brewster angle (in degrees) is ______ (rounded to two decimals).", th, tol=0.1,
               read="Brewster angle exists for parallel (TM) polarisation; total transmission.",
               concept="tan θ_B = √(ε₂/ε₁).",
               steps=[f"θ_B = tan⁻¹(√{er}) = {sig(th,4)}°."], trap="Using sin instead of tan (that's the critical angle relation).")


@tpl(S, 'antenna', 2)
def e_dipole():
    r = choice(0.01, 0.02, 0.05, 0.1)
    R = 80 * math.pi ** 2 * r * r
    return nat(f"A Hertzian (short) dipole has length {r}λ with uniform current. Its radiation resistance (in Ω) is ______ (rounded to three decimals).", R, tol=R * 0.01,
               read="Short dipole with uniform current ⇒ standard formula. (A triangular current distribution would give ¼ of this.)",
               concept="R_rad = 80π²(dl/λ)².",
               steps=[f"R = 80π²×{r}² = {sig(R,4)} Ω."], trap="")


@tpl(S, 'antenna', 1)
def e_endfire():
    d = choice(0.25, 0.5, 0.125)
    beta = -360 * d
    return nat(f"A linear array of isotropic elements with spacing {d}λ is to radiate an end-fire beam along the array axis (θ = 0°). The progressive phase shift between elements (in degrees) is ______.", beta, tol=0.5,
               read="End-fire along θ = 0 ⇒ the array factor phase ψ = kd cos θ + β must be zero at θ = 0.",
               concept="ψ = kd cosθ + β = 0 at θ = 0 ⇒ β = −kd.",
               steps=[f"kd = 360°×{d} = {sig(360*d)}°.", f"β = −{sig(360*d)}°."], trap="Using β = 0 (that gives broadside).")


@tpl(S, 'fiber', 1)
def e_na():
    n1 = choice(1.48, 1.5, 1.46); n2 = round(n1 - choice(0.01, 0.02, 0.03), 3)
    NA = math.sqrt(n1 ** 2 - n2 ** 2)
    return nat(f"A step-index fibre has core index {n1} and cladding index {n2}. Its numerical aperture is ______ (rounded to three decimals).", NA, tol=0.002,
               read="NA depends on both indices, not their difference alone.",
               concept="NA = √(n₁² − n₂²) = sin θ_max (acceptance angle in air).",
               steps=[f"NA = √({n1}² − {n2}²) = {sig(NA,4)}."], trap="Using n₁ − n₂.")


fixed(S, 'maxwell', 1, 'mcq', "Which Maxwell equation, in integral form, states that the net magnetic flux through any closed surface is zero?",
      ["$\\oint \\vec B\\cdot d\\vec S = 0$", "$\\oint \\vec D\\cdot d\\vec S = Q_{enc}$", "$\\oint \\vec E\\cdot d\\vec l = -\\frac{d\\Phi_B}{dt}$", "$\\oint \\vec H\\cdot d\\vec l = I_{enc}+\\frac{d\\Psi_D}{dt}$"], 'A',
      read="Closed surface + magnetic flux ⇒ Gauss's law for magnetism.",
      concept="∇·B = 0: no magnetic monopoles.", steps=["Option A."], trap="")

fixed(S, 'maxwell', 1, 'msq', "At the interface between two perfect dielectrics with no free surface charge or current, which quantities are continuous?",
      ["Tangential $\\vec E$", "Normal $\\vec D$", "Tangential $\\vec H$", "Normal $\\vec E$"], 'ABC',
      read="Recall the four boundary conditions; 'no free charge/current' simplifies them.",
      concept="E_t1 = E_t2; D_n1 − D_n2 = ρ_s; H_t1 − H_t2 = J_s; B_n1 = B_n2.",
      steps=["A ✓, B ✓ (ρ_s = 0), C ✓ (J_s = 0).", "D ✗: normal E jumps by ε₂/ε₁ because D_n is continuous."], trap="")

fixed(S, 'waves', 1, 'mcq', "The wave $\\vec E = \\hat x\\cos(\\omega t-\\beta z) + \\hat y\\sin(\\omega t-\\beta z)$ is",
      ["circularly polarised", "linearly polarised", "elliptically polarised (not circular)", "unpolarised"], 'A',
      read="Compare amplitudes and phase difference of x and y components.",
      concept="Equal amplitudes with 90° phase difference ⇒ circular polarisation.",
      steps=["|E_x| = |E_y| = 1; sin = cos shifted by 90°.", "⇒ circular."], trap="")

fixed(S, 'tline', 2, 'mcq', "On a Smith chart normalised to $Z_0$, moving from the load towards the generator along a lossless line corresponds to",
      ["clockwise rotation on a circle of constant |Γ|", "anticlockwise rotation on a constant-|Γ| circle", "moving along a constant-resistance circle", "moving radially outward"], 'A',
      read="Lossless line ⇒ |Γ| unchanged; only its phase changes with position.",
      concept="Γ(d) = Γ_L e^{−j2βd}: phase decreases ⇒ clockwise ('wavelengths toward generator'). Half a wavelength = one full revolution.",
      steps=["Constant |Γ| circle, clockwise."], trap="")

fixed(S, 'tline', 2, 'mcq', "For a two-port network, $|S_{21}|^2$ represents",
      ["the power delivered to a matched load at port 2 relative to power incident at port 1", "the reflected power at port 1", "the input impedance at port 2", "the voltage gain under open-circuit conditions"], 'A',
      read="S-parameters are defined with matched terminations.",
      concept="S₂₁ = b₂/a₁ with a₂ = 0 (port 2 matched); |S₂₁|² = transducer power gain into a matched load.",
      steps=["Option A."], trap="S₁₁ is reflection, not S₂₁.")
