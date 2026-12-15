from common import *
import heapq
S = 'comm'


def H(ps):
    return -sum(p * math.log2(p) for p in ps if p > 0)


@tpl(S, 'analog', 1)
def k_am_power():
    Pc = choice(100, 200, 500, 1000); mu = choice(0.5, 0.6, 0.8, 1.0)
    ask = choice('Pt', 'eta')
    Pt = Pc * (1 + mu * mu / 2); eta = mu * mu / (2 + mu * mu) * 100
    if ask == 'Pt':
        return nat(f"An AM transmitter radiates an unmodulated carrier power of {Pc} W. With modulation index {mu} (single tone), the total transmitted power (in W) is ______.", Pt, tol=Pt * 0.005,
                   read="Total power = carrier + two sidebands. Modulation index is for a single tone.",
                   concept="P_t = P_c(1 + μ²/2).",
                   steps=[f"P_t = {Pc}(1 + {mu}²/2) = {sig(Pt,4)} W."], trap="Using μ instead of μ².")
    return nat(f"The power efficiency (sideband power / total power, in %) of single-tone AM with modulation index {mu} is ______ (rounded to two decimals).", eta, tol=0.05,
               read="Efficiency counts only the useful (sideband) power.",
               concept="η = μ²/(2 + μ²). Maximum 33.3% at μ = 1.",
               steps=[f"η = {mu}²/(2 + {mu}²) = {sig(eta,4)} %."], trap="Dividing by P_c instead of P_t.")


@tpl(S, 'analog', 1)
def k_carson():
    kf = choice(5, 10, 15); Am = choice(1, 2, 3); fm = choice(2, 5, 10, 15)  # kHz/V, V, kHz
    df = kf * Am
    BW = 2 * (df + fm)
    return nat(f"A tone of amplitude {Am} V and frequency {fm} kHz frequency-modulates a carrier with frequency sensitivity {kf} kHz/V. By Carson's rule, the bandwidth (in kHz) is ______.", BW, tol=0,
               read="Find the peak deviation Δf from k_f·A_m, then apply Carson's rule.",
               concept="Δf = k_f A_m; β = Δf/f_m; B ≈ 2(Δf + f_m) = 2f_m(β + 1).",
               steps=[f"Δf = {kf}×{Am} = {df} kHz.", f"B = 2({df} + {fm}) = {BW} kHz."], trap="Forgetting the factor 2.")


@tpl(S, 'analog', 2)
def k_superhet():
    fs = choice(600, 800, 1000, 1200); fif = 455
    ask = choice('lo', 'image')
    flo = fs + fif; fim = fs + 2 * fif
    val = flo if ask == 'lo' else fim
    w = 'local-oscillator frequency' if ask == 'lo' else 'image frequency'
    return nat(f"A superheterodyne AM receiver with IF 455 kHz is tuned to a {fs} kHz station; the local oscillator runs above the signal frequency. The {w} (in kHz) is ______.", val, tol=0,
               read="High-side injection: f_LO = f_s + f_IF. The image is on the other side of the LO, IF away.",
               concept="f_image = f_s + 2f_IF (for f_LO > f_s). An RF pre-selector must reject it.",
               steps=[f"f_LO = {fs} + 455 = {flo} kHz.", f"f_image = {fs} + 910 = {fim} kHz.", f"Answer: {val} kHz."], trap="Giving f_s − f_IF.")


@tpl(S, 'analog', 1)
def k_fm_beta():
    df = choice(25, 50, 75); fm = choice(5, 10, 15)
    return nat(f"An FM signal has peak frequency deviation {df} kHz for a {fm} kHz modulating tone. The modulation index β is ______.", df / fm, tol=0.01,
               read="Modulation index for FM = deviation/modulating frequency.",
               concept="β = Δf/f_m (dimensionless). β ≪ 1 ⇒ narrowband FM.",
               steps=[f"β = {df}/{fm} = {sig(df/fm,4)}."], trap="")


@tpl(S, 'info', 1)
def k_entropy():
    ps = choice([0.5, 0.25, 0.125, 0.125], [0.5, 0.25, 0.25], [0.4, 0.3, 0.2, 0.1], [0.25] * 4, [0.5, 0.5], [0.7, 0.2, 0.1])
    val = H(ps)
    return nat(f"A discrete memoryless source emits symbols with probabilities {{{', '.join(map(str, ps))}}}. Its entropy (in bits/symbol) is ______ (rounded to three decimals).", val, tol=0.002,
               read="Plug probabilities into the entropy formula. Base-2 logs give bits.",
               concept="H = −Σ pᵢ log₂ pᵢ. Maximum log₂M for equiprobable symbols.",
               steps=[" + ".join(f"{p}·log₂(1/{p})" for p in ps) + f" = {sig(val,4)} bits."], trap="Using natural log (gives nats).")


@tpl(S, 'info', 2)
def k_bsc():
    p = choice(0.1, 0.2, 0.05, 0.25, 0.3)
    C = 1 - H([p, 1 - p])
    return nat(f"The capacity of a binary symmetric channel with crossover probability {p} (in bits/channel use) is ______ (rounded to three decimals).", C, tol=0.002,
               read="BSC ⇒ capacity formula with the binary entropy function.",
               concept="C = 1 − H_b(p), H_b(p) = −p log₂p − (1−p)log₂(1−p). Achieved with equiprobable inputs.",
               steps=[f"H_b({p}) = {sig(H([p,1-p]),4)}.", f"C = {sig(C,4)}."], trap="Using 1 − p.")


def huffman_len(ps):
    h = [(p, i, [i]) for i, p in enumerate(ps)]
    heapq.heapify(h)
    L = [0] * len(ps); c = len(ps)
    while len(h) > 1:
        a = heapq.heappop(h); b = heapq.heappop(h)
        for i in a[2] + b[2]:
            L[i] += 1
        heapq.heappush(h, (a[0] + b[0], c, a[2] + b[2])); c += 1
    return L


@tpl(S, 'info', 2)
def k_huffman():
    ps = choice([0.4, 0.2, 0.2, 0.1, 0.1], [0.5, 0.2, 0.15, 0.1, 0.05], [0.3, 0.25, 0.2, 0.15, 0.1], [0.45, 0.25, 0.15, 0.1, 0.05])
    L = huffman_len(ps)
    avg = sum(p * l for p, l in zip(ps, L))
    return nat(f"A source has symbol probabilities {{{', '.join(map(str, ps))}}}. The average codeword length (bits/symbol) of a binary Huffman code is ______ (rounded to two decimals).", avg, tol=0.01,
               read="Build the Huffman tree by repeatedly merging the two smallest probabilities; then average the codeword lengths.",
               concept="Huffman gives the optimal prefix code: H ≤ L̄ < H + 1.",
               steps=[f"Codeword lengths: {L}.", f"L̄ = " + " + ".join(f"{p}×{l}" for p, l in zip(ps, L)) + f" = {sig(avg,4)}.", f"(Entropy = {sig(H(ps),4)} bits.)"],
               trap="Different tie-breaking can change individual lengths but not the average length.")


@tpl(S, 'digital', 1)
def k_pcm():
    fm = choice(4, 3.4, 5, 15); n = choice(7, 8, 10, 12); os_ = choice(1, 1.25)
    fs = 2 * fm * os_
    Rb = n * fs
    return nat(f"A signal band-limited to {fm} kHz is sampled at {sig(os_)}× the Nyquist rate and each sample is encoded with {n} bits (PCM). The bit rate (in kbps) is ______.", Rb, tol=Rb * 0.005,
               read="Bit rate = bits per sample × samples per second; sampling is " + sig(os_) + "× Nyquist.",
               concept="R_b = n·f_s, f_s ≥ 2f_m.",
               steps=[f"f_s = {sig(os_)}×2×{fm} = {sig(fs)} kHz.", f"R_b = {n}×{sig(fs)} = {sig(Rb)} kbps."], trap="Forgetting the oversampling factor.")


@tpl(S, 'digital', 2)
def k_psk_bw():
    Rb = choice(9600, 19200, 64000, 48000); M = choice(2, 4, 8, 16); a = choice(0, 0.25, 0.5, 1)
    Rs = Rb / math.log2(M); B = Rs * (1 + a)
    return nat(f"Data at {Rb} bps is sent using {M}-PSK with raised-cosine pulses of roll-off {a}. The transmission (passband) bandwidth (in Hz) is ______.", B, tol=B * 0.005,
               read="Convert bit rate to symbol rate first; passband bandwidth is twice the baseband bandwidth.",
               concept="R_s = R_b/log₂M; passband B = R_s(1 + α).",
               steps=[f"R_s = {Rb}/{int(math.log2(M))} = {sig(Rs)} baud.", f"B = {sig(Rs)}(1 + {a}) = {sig(B)} Hz."], trap="Using R_b instead of R_s.")


@tpl(S, 'digital', 2)
def k_matched():
    A = choice(1, 2, 3); T = choice(1, 2, 0.5); N0 = choice(1e-3, 2e-3, 1e-4)  # mV? use V, ms
    E = A * A * T * 1e-3
    snr = 2 * E / N0
    return nat(f"A rectangular pulse of amplitude {A} V and duration {T} ms is received in white Gaussian noise of two-sided PSD $N_0/2$ with $N_0={sig(N0)}$ W/Hz. The maximum output SNR of a matched filter is ______ (rounded to one decimal).", snr, tol=snr * 0.01,
               read="Matched filter peak SNR depends only on pulse energy and N₀, not on pulse shape.",
               concept="SNR_max = 2E/N₀ (with two-sided PSD N₀/2).",
               steps=[f"E = {A}²×{T}×10⁻³ = {sig(E)} J.", f"SNR = 2×{sig(E)}/{sig(N0)} = {sig(snr,4)}."], trap="Using E/N₀ (one-sided convention mix-up).")


@tpl(S, 'random', 2)
def k_rc_noise():
    N0 = choice(1e-8, 2e-8, 4e-9); R = choice(1, 10, 2); C = choice(1, 10, 0.1)  # kΩ, nF
    RC = R * 1e3 * C * 1e-9
    P = N0 / 2 / (2 * RC)
    return nat(f"White noise with two-sided PSD $N_0/2$, $N_0={sig(N0)}$ W/Hz, is passed through an RC low-pass filter with $R={R}$ kΩ, $C={C}$ nF. The output noise power (in mW) is ______ (rounded to three decimals).", P * 1e3, tol=P * 1e3 * 0.01,
               read="Output PSD = input PSD × |H(f)|². Integrate over all frequencies, or use the noise-equivalent bandwidth.",
               concept="For RC LPF: ∫|H(f)|²df over −∞..∞ = 1/(2RC). Output power = (N₀/2)·1/(2RC) = N₀/(4RC).",
               steps=[f"RC = {sig(RC)} s.", f"P = {sig(N0)}/(4×{sig(RC)}) = {sig(P,4)} W = {sig(P*1e3,4)} mW."], trap="Using the 3-dB bandwidth instead of noise-equivalent bandwidth (π/2 factor).")


@tpl(S, 'random', 1)
def k_white_lpf():
    N0 = choice(1e-9, 2e-10, 4e-9); B = choice(1, 5, 10)  # kHz? MHz
    P = N0 * B * 1e6
    return nat(f"White noise with two-sided PSD $N_0/2$ ($N_0={sig(N0)}$ W/Hz) passes through an ideal low-pass filter of bandwidth {B} MHz and unit gain. The output noise power (in mW) is ______ (rounded to three decimals).", P * 1e3, tol=P * 1e3 * 0.01,
               read="Two-sided PSD over −B..B.",
               concept="P = (N₀/2)(2B) = N₀B.",
               steps=[f"P = {sig(N0)}×{B}×10⁶ = {sig(P,4)} W."], trap="Using only the positive frequencies with the two-sided PSD (gives half).")


@tpl(S, 'random', 1)
def k_autocorr():
    A = choice(2, 4, 6, 10)
    return nat(f"For the random-phase sinusoid $X(t)={A}\\cos(2\\pi f_c t+\\Theta)$, $\\Theta$ uniform on $[0,2\\pi)$, the autocorrelation at $\\tau=0$, $R_X(0)$, is ______.", A * A / 2, tol=0,
               read="R_X(0) equals the average power.",
               concept="R_X(τ) = (A²/2)cos(2πf_cτ); R_X(0) = A²/2.",
               steps=[f"R_X(0) = {A}²/2 = {sig(A*A/2)}."], trap="Answering A².")


@tpl(S, 'digital', 1)
def k_hamming():
    k = choice(4, 11, 26, 8, 16)
    r = 1
    while 2 ** r < k + r + 1:
        r += 1
    return nat(f"The minimum number of parity bits needed for a single-error-correcting Hamming code with {k} data bits is ______.", r, tol=0,
               read="The syndrome must identify every possible single-bit error position plus 'no error'.",
               concept="2ʳ ≥ k + r + 1.",
               steps=[f"r = {r}: 2^{r} = {2**r} ≥ {k} + {r} + 1 = {k+r+1} (and r − 1 fails)."], trap="Using 2ʳ ≥ k.")


def crc(data, gen):
    d = list(map(int, data)) + [0] * (len(gen) - 1); g = list(map(int, gen))
    for i in range(len(data)):
        if d[i]:
            for j in range(len(g)):
                d[i + j] ^= g[j]
    return ''.join(map(str, d[-(len(gen) - 1):]))


@tpl(S, 'digital', 2)
def k_crc():
    gen = choice('1011', '1101', '10011')
    data = ''.join(random.choice('01') for _ in range(6)); data = '1' + data[1:]
    c = crc(data, gen)
    wr = set()
    while len(wr) < 3:
        w = ''.join(random.choice('01') for _ in range(len(c)))
        if w != c:
            wr.add(w)
    return mcq(f"A CRC uses generator polynomial bits <code>{gen}</code>. For the data word <code>{data}</code>, the CRC bits appended to the message are", f"<code>{c}</code>", [f"<code>{w}</code>" for w in wr],
               read="Append (degree of generator) zeros to the data and do modulo-2 (XOR) long division.",
               concept="Transmitted word = data·xʳ + remainder; it is then divisible by G(x).",
               steps=[f"Divide {data}{'0'*(len(gen)-1)} by {gen} with XOR.", f"Remainder = {c}."], trap="Using ordinary subtraction with borrows.")


@tpl(S, 'digital', 2)
def k_delta():
    d = choice(0.1, 0.05, 0.2); fs = choice(32, 64, 40); fm = choice(1, 2, 0.5)  # V, kHz, kHz
    Amax = d * fs / (2 * math.pi * fm)
    return nat(f"A delta modulator has step size {d} V and sampling rate {fs} kHz. For a {fm} kHz sinusoidal input, the maximum amplitude (in V) that avoids slope overload is ______ (rounded to three decimals).", Amax, tol=Amax * 0.01,
               read="Slope overload: the staircase's max slope δ·f_s must exceed the signal's max slope 2πf_mA.",
               concept="A_max = δf_s/(2πf_m).",
               steps=[f"A_max = {d}×{fs}k/(2π×{fm}k) = {sig(Amax,4)} V."], trap="Forgetting 2π.")


fixed(S, 'digital', 1, 'mcq', "For equally likely binary symbols in AWGN, the MAP detector",
      ["reduces to the ML detector", "always outperforms the ML detector", "requires knowledge of the noise PSD only", "is the same as a threshold at zero for any signal set"], 'A',
      read="MAP maximises P(s|r) ∝ p(r|s)P(s). What happens when P(s) is equal for all symbols?",
      concept="Equal priors ⇒ MAP = ML (maximise likelihood p(r|s)). Unequal priors shift the threshold towards the less likely symbol.",
      steps=["P(s) constant ⇒ drop it ⇒ ML."], trap="")

fixed(S, 'digital', 2, 'msq', "Which of the following are correct for coherent detection in AWGN at the same $E_b/N_0$?",
      ["BPSK and QPSK have the same bit error probability", "Coherent BFSK (orthogonal) needs 3 dB more $E_b/N_0$ than BPSK for the same BER",
       "16-QAM is more bandwidth-efficient than QPSK", "Non-coherent detection always gives lower BER than coherent"], 'ABC',
      read="Compare modulation schemes on power and bandwidth efficiency.",
      concept="BPSK: P_b = Q(√(2E_b/N₀)); QPSK with Gray coding: same. Orthogonal BFSK: Q(√(E_b/N₀)) ⇒ 3 dB worse. Higher-order QAM packs more bits per symbol.",
      steps=["A ✓, B ✓, C ✓.", "D ✗: non-coherent is worse."], trap="")

fixed(S, 'random', 2, 'mcq', "A WSS process with PSD $S_X(f)$ is passed through an LTI filter $H(f)$. The output PSD is",
      ["$|H(f)|^2S_X(f)$", "$H(f)S_X(f)$", "$|H(f)|S_X(f)$", "$H^2(f)S_X(f)$"], 'A',
      read="Power quantities scale with the squared magnitude of the transfer function.",
      concept="S_Y(f) = |H(f)|² S_X(f); R_Y = h * h̃ * R_X.",
      steps=["Standard result."], trap="H²(f) is wrong when H is complex.")

fixed(S, 'info', 1, 'mcq', "By the Shannon–Hartley theorem, a channel of bandwidth 3 kHz with SNR of 1023 (linear) has capacity",
      ["30 kbps", "3 kbps", "10.23 kbps", "3069 kbps"], 'A',
      read="Use C = B log₂(1 + SNR) with linear SNR.",
      concept="C = B log₂(1 + S/N).",
      steps=["log₂(1024) = 10.", "C = 3k × 10 = 30 kbps."], trap="Using SNR in dB inside the log.")
