from common import *
S = 'ss'

@tpl(S, 'ct', 1)
def s_power():
    A, B = choice(2, 3, 4, 6), choice(1, 2, 4, 8)
    f1, f2 = random.sample([50, 100, 200, 300], 2)
    val = A * A / 2 + B * B / 2
    return nat(f"The average power of $x(t)={A}\\cos(2\\pi\\,{f1}t)+{B}\\sin(2\\pi\\,{f2}t)$ is ______.", val,
               read="Two sinusoids at different frequencies are orthogonal — their powers simply add.",
               concept="Power of A cos(ωt+φ) = A²/2. Cross terms between different frequencies average to zero (Parseval for Fourier series).",
               steps=[f"P = {A}²/2 + {B}²/2 = {sig(A*A/2)} + {sig(B*B/2)} = {sig(val)}."],
               trap="Adding amplitudes first, (A+B)²/2 — only valid if the frequencies were equal and in phase.")


@tpl(S, 'ct', 1)
def s_nyquist():
    f1, f2 = random.sample([1, 2, 3, 4, 5], 2)
    kind = choice('prod', 'sq')
    if kind == 'prod':
        fmax = f1 + f2
        q = f"$x(t)=\\cos(2\\pi\\,{f1}000t)\\,\\cos(2\\pi\\,{f2}000t)$"
        st = [f"Product of cosines = ½[cos 2π({f1+f2})k t + cos 2π({abs(f1-f2)})k t].", f"Highest frequency = {fmax} kHz."]
    else:
        fmax = 2 * f1
        q = f"$x(t)=\\cos^2(2\\pi\\,{f1}000t)$"
        st = [f"cos²θ = (1 + cos 2θ)/2 ⇒ component at {2*f1} kHz.", f"Highest frequency = {fmax} kHz."]
    val = 2 * fmax
    return nat(f"The Nyquist sampling rate (in kHz) for {q} is ______.", val, tol=0,
               read="Before applying 2·f_max, expand the signal into a sum of sinusoids: products and powers create new frequencies.",
               concept="Nyquist rate = 2 × highest frequency present. Multiplication in time = convolution in frequency (sum/difference frequencies).",
               steps=st + [f"Nyquist rate = 2 × {fmax} = {val} kHz."],
               trap="Using the frequencies as written in the formula instead of the frequencies actually present after expansion.")


@tpl(S, 'ct', 2)
def s_alias():
    fs = choice(8, 10, 12); f = random.choice([x for x in range(fs // 2 + 1, fs + 4) if x % (fs) != 0 and x != fs // 2 and 2 * x != fs])
    # reconstructed apparent freq
    fa = abs(f - fs * round(f / fs))
    return nat(f"A sinusoid of {f} kHz is sampled at {fs} kHz and reconstructed with an ideal low-pass filter of cutoff {fs//2} kHz. The frequency (in kHz) of the reconstructed sinusoid is ______.", fa, tol=0,
               read="The sinusoid is above f_s/2 — it will alias. Find which spectral replica falls inside the filter band.",
               concept="Sampling creates copies at |f − k f_s|. The reconstructed frequency is the one in [0, f_s/2].",
               steps=[f"Replicas: |{f} − k·{fs}| for k = 0, 1, 2 …", f"k = {round(f/fs)}: |{f} − {fs*round(f/fs)}| = {fa} kHz ≤ {fs//2} kHz.", f"Output = {fa} kHz."],
               trap="Assuming the output is still " + str(f) + " kHz — the filter only passes up to f_s/2.")


@tpl(S, 'dt', 1)
def s_conv_len():
    N, M = random.randint(3, 12), random.randint(3, 12)
    return nat(f"A sequence of length {N} is linearly convolved with a sequence of length {M}. The length of the result is ______.", N + M - 1, tol=0,
               read="Linear (not circular) convolution.",
               concept="Linear convolution of lengths N and M gives N + M − 1 samples.",
               steps=[f"{N} + {M} − 1 = {N+M-1}."],
               trap="For circular convolution via N-point DFT the length is max(N, M) — read 'linearly'.")


@tpl(S, 'dt', 2)
def s_conv_val():
    x = [random.randint(-2, 3) for _ in range(3)]; h = [random.randint(-2, 3) for _ in range(3)]
    n = random.randint(1, 3)
    y = [sum(x[k] * h[i - k] for k in range(3) if 0 <= i - k < 3) for i in range(5)]
    val = y[n]
    return nat(f"Let $x[n]=\\{{{', '.join(map(str,x))}\\}}$ and $h[n]=\\{{{', '.join(map(str,h))}\\}}$, both starting at $n=0$. For $y[n]=x[n]*h[n]$, the value $y[{n}]$ is ______.", val, tol=0,
               read=f"Only y[{n}] is needed — compute that single sum, not the whole convolution.",
               concept="y[n] = Σₖ x[k]·h[n−k].",
               steps=[" + ".join(f"x[{k}]h[{n-k}]" for k in range(3) if 0 <= n - k < 3) + " = " + " + ".join(f"({x[k]})({h[n-k]})" for k in range(3) if 0 <= n - k < 3) + f" = {val}."],
               trap="Pairing x[k] with h[k] (correlation) instead of h[n−k].")


@tpl(S, 'dt', 1)
def s_dft_dc():
    x = [random.randint(-3, 5) for _ in range(4)]
    k = choice(0, 2)
    val = sum(x) if k == 0 else x[0] - x[1] + x[2] - x[3]
    return nat(f"The 4-point DFT of $x[n]=\\{{{', '.join(map(str,x))}\\}}$ is $X[k]$. The value of $X[{k}]$ is ______.", val, tol=0,
               read=f"X[{k}] uses twiddle factors W₄^{{{k}n}} which are just ±1 here — no complex arithmetic needed.",
               concept="X[k] = Σ x[n] e^{−j2πkn/N}. X[0] = Σx[n]; for N=4, X[2] = Σx[n](−1)ⁿ.",
               steps=[f"X[{k}] = " + (" + ".join(map(str, x)) if k == 0 else f"{x[0]} − ({x[1]}) + {x[2]} − ({x[3]})") + f" = {val}."],
               trap="Dividing by N — the 1/N factor belongs to the inverse DFT.")


@tpl(S, 'dt', 2)
def s_inv_z():
    a, b = random.sample([0.5, -0.5, 0.25, 2, 1, -1, 3], 2)
    n = choice(2, 3)
    h = [sum(a ** k * b ** (m - k) for k in range(m + 1)) for m in range(n + 1)]
    val = h[n]
    return nat(f"A causal LTI system has $H(z)=\\dfrac{{1}}{{(1{"+" if a<0 else "-"}{sig(abs(a)) if abs(a)!=1 else ""}z^{{-1}})(1{"+" if b<0 else "-"}{sig(abs(b)) if abs(b)!=1 else ""}z^{{-1}})}}$. Its impulse response value $h[{n}]$ is ______ (rounded to three decimals).", val, tol=max(abs(val) * 0.01, 0.002),
               read="Causal ⇒ right-sided expansion in powers of z⁻¹. For a small n, multiplying out two geometric series is fastest.",
               concept="1/(1 − az⁻¹) ↔ aⁿu[n] (causal). Product of transforms = convolution of sequences.",
               steps=[f"h[n] = Σₖ₌₀ⁿ ({sig(a)})ᵏ({sig(b)})^(n−k).", f"h[{n}] = " + " + ".join(sig(a ** k * b ** (n - k), 4) for k in range(n + 1)) + f" = {sig(val,4)}."],
               trap="Using an anti-causal expansion — the word 'causal' fixes the ROC as |z| > max(|a|, |b|).")


@tpl(S, 'lti', 2)
def s_final_value():
    a, b = random.randint(1, 5), random.randint(1, 6)
    K = random.randint(1, 10)
    val = K / (a * b) * a  # H(s)=K/(s^2+ b s + a)?? simplify below
    # H(s) = K/((s+a)(s+b)); unit step final value = K/(ab)
    val = K / (a * b)
    return nat(f"A stable LTI system has $H(s)=\\dfrac{{{K}}}{{(s+{a})(s+{b})}}$. The steady-state value of its unit-step response is ______ (rounded to two decimals).", val, tol=0.01,
               read="Steady-state of a step response ⇒ final value theorem, valid because all poles are in the left half-plane.",
               concept="lim_{t→∞} y(t) = lim_{s→0} s·Y(s); for a step Y = H(s)/s, so y(∞) = H(0) (DC gain).",
               steps=[f"y(∞) = H(0) = {K}/({a}·{b}) = {sig(val,4)}."],
               trap="Applying the FVT to an unstable system — always check pole locations first.")


@tpl(S, 'lti', 1)
def s_group_delay():
    N = random.choice([5, 7, 9, 11, 15, 21])
    val = (N - 1) / 2
    return nat(f"A linear-phase FIR filter has a symmetric impulse response of length {N}. Its group delay (in samples) is ______.", val, tol=0,
               read="Symmetric impulse response ⇒ linear phase ⇒ constant group delay equal to the centre of symmetry.",
               concept="Linear phase θ(ω) = −αω ⇒ group delay τ_g = −dθ/dω = α = (N−1)/2.",
               steps=[f"(N − 1)/2 = ({N} − 1)/2 = {sig(val)}."],
               trap="Using N/2.")


@tpl(S, 'lti', 2)
def s_rc_response():
    RC = choice(1, 0.5, 2)  # ms
    w = choice(1000, 2000, 500)
    A = choice(5, 10)
    mag = A / math.sqrt(1 + (w * RC * 1e-3) ** 2)
    return nat(f"The input $x(t)={A}\\cos({w}t)$ is applied to an RC low-pass filter with $H(j\\omega)=\\dfrac{{1}}{{1+j\\omega RC}}$, $RC={RC}$ ms. The amplitude of the steady-state output is ______ (rounded to two decimals).", mag, tol=0.02,
               read="Sinusoid into an LTI system: the output is the same frequency, scaled by |H(jω)| at that frequency.",
               concept="Eigenfunction property: cos(ω₀t) → |H(jω₀)| cos(ω₀t + ∠H(jω₀)).",
               steps=[f"ωRC = {w}×{RC}×10⁻³ = {sig(w*RC*1e-3)}.", f"|H| = 1/√(1 + {sig((w*RC*1e-3)**2)}) = {sig(mag/A,4)}.", f"Amplitude = {A}×{sig(mag/A,4)} = {sig(mag,4)}."],
               trap="Forgetting to convert ms to s when computing ωRC.")


@tpl(S, 'ct', 2)
def s_energy():
    a = choice(1, 2, 4, 5); A = choice(1, 2, 3)
    val = A * A / (2 * a)
    return nat(f"The energy of $x(t)={A}e^{{-{a}t}}u(t)$ is ______ (rounded to three decimals).", val, tol=0.002,
               read="Decaying one-sided exponential: an energy signal. Square, then integrate from 0 to ∞.",
               concept="E = ∫|x(t)|² dt = A²∫₀^∞ e^{−2at} dt = A²/(2a). (Same result via Parseval in frequency.)",
               steps=[f"E = {A}²/(2·{a}) = {sig(val,4)}."],
               trap="Forgetting the factor 2 in the exponent after squaring.")


fixed(S, 'lti', 1, 'msq', "Which of the following systems are linear AND time-invariant? ($x$ input, $y$ output)",
      ["$y(t)=x(t-2)$", "$y(t)=t\\,x(t)$", "$y(t)=\\int_{-\\infty}^{t}x(\\tau)d\\tau$", "$y(t)=x(2t)$"], 'AC',
      read="Check two properties separately for each option. Time-invariance: does a shift of the input simply shift the output?",
      concept="Explicit 't' multiplying the input, or time-scaling of the argument, breaks time invariance.",
      steps=["(A) delay: LTI.", "(B) linear, but time-varying (coefficient t).", "(C) integrator: LTI.", "(D) compression x(2t): linear but time-varying."],
      trap="x(2t) looks innocent but a shifted input x(t−t₀) gives x(2t−t₀), not y(t−t₀) = x(2t−2t₀).")

fixed(S, 'lti', 1, 'mcq', "A discrete-time LTI system has $h[n]=(0.9)^n u[n] + 2^n u[-n-1]$. The system is",
      ["stable but non-causal", "causal and stable", "causal but unstable", "non-causal and unstable"], 'A',
      read="Check causality (h[n]=0 for n<0?) and BIBO stability (Σ|h[n]| < ∞?) separately.",
      concept="BIBO stable ⇔ Σ|h[n]| finite. Left-sided term 2ⁿu[−n−1] decays as n → −∞.",
      steps=["2ⁿ for n ≤ −1 is non-zero ⇒ non-causal.", "Σ0.9ⁿ = 10, Σ_{n≤−1} 2ⁿ = 1 ⇒ finite ⇒ stable."],
      trap="Seeing 2ⁿ and assuming instability — it is defined only for negative n where it decays.")

fixed(S, 'dt', 2, 'mcq', "An FIR filter designed by the windowing method uses a rectangular window. Replacing it with a Hamming window of the same length will",
      ["reduce the stop-band ripple but widen the transition band", "reduce both ripple and transition width",
       "widen the ripple but narrow the transition band", "not change the frequency response"], 'A',
      read="Trade-off question: windows differ in main-lobe width vs side-lobe level.",
      concept="Tapered windows (Hamming, Hann) have lower side lobes (less ripple, better attenuation) but a wider main lobe (wider transition band).",
      steps=["Hamming side-lobe ≈ −41 dB vs −13 dB for rectangular ⇒ less ripple.", "Main lobe ≈ 8π/N vs 4π/N ⇒ wider transition."],
      trap="Expecting a free improvement — for fixed length you trade transition width for ripple.")

fixed(S, 'dt', 2, 'mcq', "Using the bilinear transform $s=\\frac{2}{T}\\frac{1-z^{-1}}{1+z^{-1}}$, the analog frequency $\\Omega$ and digital frequency $\\omega$ are related by",
      ["$\\Omega = \\frac{2}{T}\\tan(\\omega/2)$", "$\\Omega = \\omega/T$", "$\\Omega = \\frac{2}{T}\\sin(\\omega/2)$", "$\\omega = \\Omega T$"], 'A',
      read="Substitute z = e^{jω} in the transform and simplify.",
      concept="Bilinear transform maps the whole jΩ axis onto the unit circle once — causing frequency warping; it avoids aliasing (unlike impulse invariance).",
      steps=["(1 − e^{−jω})/(1 + e^{−jω}) = j tan(ω/2).", "⇒ Ω = (2/T) tan(ω/2)."],
      trap="Ω = ω/T is the impulse-invariance (linear) mapping.")
