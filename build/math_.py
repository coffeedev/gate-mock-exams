from common import *
S = 'math'

# ---------------- Linear algebra ----------------
@tpl(S, 'linalg', 1)
def m_eig_sum():
    a, d, f = random.sample(range(-4, 9), 3)
    b, c, e = [random.randint(-5, 7) for _ in range(3)]
    det = a * d * f
    ask = choice('sum', 'product')
    val = a + d + f if ask == 'sum' else det
    return nat(f"The matrix $A=\\begin{{bmatrix}}{a}&{b}&{c}\\\\0&{d}&{e}\\\\0&0&{f}\\end{{bmatrix}}$. The {ask} of the eigenvalues of $A$ is ______.",
               val,
               read=f"The matrix is upper-triangular (everything below the diagonal is zero). The question asks only for the {ask}, not each eigenvalue — that is a hint a shortcut exists.",
               concept="For a triangular matrix the eigenvalues are the diagonal entries. In general, sum of eigenvalues = trace, product of eigenvalues = determinant.",
               steps=[f"Eigenvalues = diagonal entries = {a}, {d}, {f}.",
                      f"{ask.capitalize()} = {val}."],
               trap="Do not expand the characteristic polynomial; the off-diagonal entries are irrelevant here.")


@tpl(S, 'linalg', 1)
def m_rank():
    r1 = [random.randint(1, 4) for _ in range(4)]
    r2 = [random.randint(-3, 3) for _ in range(4)]
    while r2 == [0, 0, 0, 0] or all(x * r1[0] == y * r2[0] for x, y in zip(r2, r1)):
        r2 = [random.randint(-3, 3) for _ in range(4)]
    p, q = random.randint(1, 3), random.randint(-2, 2) or 1
    r3 = [p * x + q * y for x, y in zip(r1, r2)]
    rows = [r1, r2, r3]
    M = '\\\\'.join('&'.join(map(str, r)) for r in rows)
    return nat(f"The rank of the matrix $\\begin{{bmatrix}}{M}\\end{{bmatrix}}$ is ______.", 2, tol=0,
               read="A 3×4 matrix can have rank at most 3. Look for a row that is a combination of the others before doing elimination.",
               concept="Rank = number of linearly independent rows (= independent columns) = number of non-zero rows after row reduction.",
               steps=[f"Row 3 = {p}·Row 1 + ({q})·Row 2, so it adds nothing new.",
                      "Rows 1 and 2 are not multiples of each other, so they are independent.",
                      "Rank = 2."],
               trap="Rank is not the number of rows. Always test whether one row is a combination of others.")


@tpl(S, 'linalg', 2)
def m_eig_2x2():
    l1, l2 = random.sample([-3, -2, -1, 1, 2, 3, 4, 5, 6], 2)
    # build A = P diag P^-1 with integer P of det 1
    P = [[1, 1], [random.randint(0, 2), random.randint(0, 2) + 1]]
    det = P[0][0] * P[1][1] - P[0][1] * P[1][0]
    if det == 0:
        P = [[1, 1], [0, 1]]; det = 1
    Pi = [[P[1][1] / det, -P[0][1] / det], [-P[1][0] / det, P[0][0] / det]]
    D = [[l1, 0], [0, l2]]
    A = [[sum(P[i][k] * D[k][k] * Pi[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
    if any(abs(x - round(x)) > 1e-9 for r in A for x in r):
        return m_eig_2x2()
    A = [[int(round(x)) for x in r] for r in A]
    k = choice(2, 3)
    val = max(l1 ** k, l2 ** k)
    return nat(f"For $A=\\begin{{bmatrix}}{A[0][0]}&{A[0][1]}\\\\{A[1][0]}&{A[1][1]}\\end{{bmatrix}}$, the largest eigenvalue of $A^{k}$ is ______.", val, tol=0,
               read=f"You are asked about $A^{k}$, not $A$. Find the eigenvalues of $A$ first, then use the power property — never multiply the matrix out.",
               concept="If λ is an eigenvalue of A, then λᵏ is an eigenvalue of Aᵏ (same eigenvector). For 2×2: λ² − (trace)λ + det = 0.",
               steps=[f"trace = {A[0][0]+A[1][1]}, det = {A[0][0]*A[1][1]-A[0][1]*A[1][0]}.",
                      f"λ² − ({A[0][0]+A[1][1]})λ + ({A[0][0]*A[1][1]-A[0][1]*A[1][0]}) = 0 ⇒ λ = {l1}, {l2}.",
                      f"Eigenvalues of A^{k}: {l1**k}, {l2**k}. Largest = {val}."],
               trap=f"The largest eigenvalue of A^{k} is not always (largest eigenvalue of A)^{k}: a negative eigenvalue can dominate after squaring.")


@tpl(S, 'linalg', 2)
def m_lin_sys():
    a, b = random.randint(1, 4), random.randint(1, 4)
    c = random.randint(2, 5)
    # x + a y + z = 1; 2x + b y + 2z = 3; x + y + k z = c  -> choose structure where k gives no solution
    # Use: rows r1=(1,2,3 | 6), r2=(2,5,7|?), r3=(1,3,k|?) ; det=0 when k=k0
    r1 = [1, a, 2]; r2 = [2, 2 * a + 1, 5]
    # r3 = r1 + r2 for coefficients except third: (3, 3a+1, k)
    k0 = 7
    rhs1, rhs2 = random.randint(1, 5), random.randint(1, 5)
    rhs3 = rhs1 + rhs2 + c
    return nat(f"Consider the system $x+{a}y+2z={rhs1}$, $2x+{2*a+1}y+5z={rhs2}$, $3x+{3*a+1}y+kz={rhs3}$. The value of $k$ for which the system has <b>no solution</b> is ______.", k0, tol=0,
               read="'No solution' means the coefficient matrix is singular (rank drops) while the augmented matrix keeps a higher rank. First find k that makes the determinant zero, then confirm the right-hand side is inconsistent.",
               concept="Rouché–Capelli: unique solution if rank(A)=rank[A|b]=n; infinitely many if rank(A)=rank[A|b]<n; none if rank(A)<rank[A|b].",
               steps=["Notice row1 + row2 = (3, " + str(3 * a + 1) + ", 7): it matches row 3's first two coefficients.",
                      "So rows become dependent exactly when k = 7.",
                      f"Then RHS: row1+row2 gives {rhs1+rhs2}, but row 3 has {rhs3} ≠ {rhs1+rhs2} ⇒ inconsistent ⇒ no solution.",
                      "k = 7."],
               trap="det = 0 alone does not mean 'no solution' — it could also be infinitely many. Always check the RHS.")


fixed(S, 'linalg', 1, 'msq', "Let $A$ be a real $n\\times n$ matrix. Which of the following statements are ALWAYS true?",
      ["If $A$ is symmetric, all its eigenvalues are real.",
       "If $A$ is singular, 0 is an eigenvalue of $A$.",
       "$A$ and $A^T$ have the same eigenvalues.",
       "If all eigenvalues of $A$ are distinct, then $A$ is symmetric."], 'ABC',
      read="An MSQ: judge each statement independently. 'ALWAYS' means one counter-example kills a statement.",
      concept="Real symmetric ⇒ real eigenvalues. det(A)=product of eigenvalues, so singular ⇔ some λ=0. det(A−λI)=det(Aᵀ−λI). Distinct eigenvalues guarantee diagonalisability, not symmetry.",
      steps=["(A) True: spectral theorem.", "(B) True: det A = Πλᵢ = 0 ⇒ some λᵢ = 0.",
             "(C) True: same characteristic polynomial.", "(D) False: [[1,1],[0,2]] has distinct eigenvalues 1, 2 but is not symmetric."],
      trap="Confusing 'diagonalisable' with 'symmetric'.")

fixed(S, 'linalg', 1, 'mcq', "If $\\{v_1, v_2, v_3\\}$ is a basis of $\\mathbb{R}^3$, which set is also guaranteed to be a basis?",
      ["$\\{v_1+v_2,\\ v_2+v_3,\\ v_3+v_1\\}$", "$\\{v_1-v_2,\\ v_2-v_3,\\ v_3-v_1\\}$", "$\\{v_1,\\ v_1+v_2,\\ 2v_1+v_2\\}$", "$\\{v_1+v_2,\\ v_2,\\ v_1\\}$"], 'A',
      read="A basis of R³ needs exactly 3 linearly independent vectors. Test each set for a hidden linear relation.",
      concept="Write new vectors as columns of coefficients w.r.t. the old basis; the set is a basis iff that coefficient matrix is non-singular.",
      steps=["(A) coefficient matrix [[1,0,1],[1,1,0],[0,1,1]] has det = 2 ≠ 0 ⇒ basis.",
             "(B) sum of the three vectors = 0 ⇒ dependent.", "(C) 2v₁+v₂ = v₁ + (v₁+v₂) ⇒ dependent.",
             "(D) v₁+v₂ = v₁ + v₂ ⇒ dependent."],
      trap="Option (B) looks symmetric like (A) but its vectors sum to zero.")

# ---------------- Calculus ----------------
@tpl(S, 'calculus', 1)
def m_limit():
    a = random.randint(2, 6)
    val = a * a / 2
    return nat(f"$\\displaystyle\\lim_{{x\\to 0}} \\frac{{1-\\cos({a}x)}}{{x^2}}$ = ______.", val,
               read="Substituting x = 0 gives 0/0, an indeterminate form — so use a series or L'Hôpital.",
               concept="cos θ ≈ 1 − θ²/2 for small θ, hence (1 − cos kx)/x² → k²/2.",
               steps=[f"1 − cos({a}x) ≈ ({a}x)²/2 = {a*a}x²/2.", f"Divide by x²: limit = {a*a}/2 = {sig(val)}."],
               trap="Forgetting to square the coefficient (answer a/2 instead of a²/2).")


@tpl(S, 'calculus', 2)
def m_improper():
    a = random.randint(2, 5); n = choice(1, 2)
    val = math.factorial(n) / a ** (n + 1)
    xs = 'x' if n == 1 else 'x^2'
    return nat(f"The value of $\\displaystyle\\int_0^{{\\infty}} {xs}\\,e^{{-{a}x}}\\,dx$ is ______ (rounded to three decimals).", val, tol=0.002,
               read="Improper integral of a polynomial times a decaying exponential — this is a Gamma-function pattern; no need for repeated integration by parts.",
               concept="∫₀^∞ xⁿ e^{−ax} dx = n!/aⁿ⁺¹ (Gamma function Γ(n+1)=n!).",
               steps=[f"n = {n}, a = {a}.", f"Value = {n}!/{a}^{n+1} = {math.factorial(n)}/{a**(n+1)} = {sig(val,4)}."],
               trap="Using aⁿ instead of aⁿ⁺¹ in the denominator.")


@tpl(S, 'calculus', 2)
def m_maxmin():
    a = random.randint(1, 4)
    # f = x^3 - 3a^2 x + c ; local min at x=a: f = -2a^3 + c
    c = random.randint(0, 20)
    val = -2 * a ** 3 + c
    return nat(f"The local minimum value of $f(x)=x^3-{3*a*a}x+{c}$ is ______.", val, tol=0,
               read="'Local minimum value' asks for f at the minimum point, not the x-coordinate.",
               concept="Set f'(x)=0 for critical points; f''(x)>0 marks a local minimum.",
               steps=[f"f'(x) = 3x² − {3*a*a} = 0 ⇒ x = ±{a}.", f"f''(x) = 6x > 0 at x = {a} ⇒ local minimum there.",
                      f"f({a}) = {a**3} − {3*a**3} + {c} = {val}."],
               trap="Reporting x = a (the location) instead of f(a) (the value).")


@tpl(S, 'calculus', 2)
def m_double_int():
    a = random.randint(1, 3); b = random.randint(1, 3)
    # ∫0^a ∫0^x  b*x*y dy dx = b * ∫ x * x^2/2 dx = b a^4/8
    val = b * a ** 4 / 8
    return nat(f"Evaluate $\\displaystyle\\int_{{0}}^{{{a}}}\\int_{{0}}^{{x}} {b if b>1 else ''}xy\\,dy\\,dx$.", val,
               read="Inner limits depend on x, so integrate y first (treat x as constant), then x.",
               concept="Iterated integrals: work from the inside out; the region is the triangle 0 ≤ y ≤ x ≤ " + str(a) + ".",
               steps=[f"Inner: ∫₀ˣ {b}xy dy = {b}x·x²/2 = {sig(b/2)}x³.", f"Outer: ∫₀^{a} {sig(b/2)}x³ dx = {sig(b/2)}·{a}⁴/4 = {sig(val,5)}."],
               trap="Swapping the order of integration without changing the limits.")


@tpl(S, 'calculus', 1)
def m_taylor():
    a = random.randint(2, 4); n = choice(2, 3)
    val = a ** n / math.factorial(n)
    return nat(f"The coefficient of $x^{n}$ in the Taylor series of $e^{{{a}x}}$ about $x=0$ is ______ (up to two decimals).", val, tol=0.01,
               read="Only one coefficient is needed. Use the known series of eᵘ with u = " + str(a) + "x.",
               concept="eᵘ = Σ uⁿ/n!. Substituting u = ax gives coefficient aⁿ/n! for xⁿ.",
               steps=[f"Coefficient = {a}^{n}/{n}! = {a**n}/{math.factorial(n)} = {sig(val,4)}."],
               trap="Forgetting the factorial in the denominator.")


fixed(S, 'calculus', 1, 'mcq', "By the Mean Value Theorem for $f(x)=x^2$ on $[1,3]$, the point $c$ where $f'(c)$ equals the average slope is",
      ["2", "√5", "1.5", "2.5"], 'A',
      read="MVT: f'(c) = [f(b) − f(a)]/(b − a). Compute the chord slope, then solve for c.",
      concept="Lagrange MVT: a differentiable function attains its average rate of change at some interior point.",
      steps=["Average slope = (9 − 1)/(3 − 1) = 4.", "f'(c) = 2c = 4 ⇒ c = 2."],
      trap="Using √(ab) (geometric mean) — that is the point for f = 1/x, not x².")

# ---------------- Differential equations ----------------
@tpl(S, 'diffeq', 2)
def m_ode_ivp():
    r1, r2 = random.sample([-3, -2, -1, 1, 2], 2)
    p, q = -(r1 + r2), r1 * r2
    y0 = random.randint(1, 3); yp0 = random.randint(-2, 3)
    # y = A e^{r1 x} + B e^{r2 x}; A+B=y0; r1 A + r2 B = yp0
    B = (yp0 - r1 * y0) / (r2 - r1); A = y0 - B
    x1 = 1 if max(r1, r2) <= 1 else 0.5
    val = A * math.exp(r1 * x1) + B * math.exp(r2 * x1)
    def t(c):
        return f"{c:+d}" if c else ''
    eq = "y''" + (f" {'+' if p>0 else '-'} {abs(p) if abs(p)!=1 else ''}y'" if p else '') + (f" {'+' if q>0 else '-'} {abs(q)}y" if q else '') + " = 0"
    return nat(f"Solve ${eq}$ with $y(0)={y0}$, $y'(0)={yp0}$. The value of $y({x1})$ is ______ (rounded to two decimals).", val, tol=max(abs(val) * 0.01, 0.02),
               read="Linear, constant-coefficient, homogeneous ODE with two initial conditions: characteristic equation → general solution → constants.",
               concept="For ay'' + by' + cy = 0, try y = e^{mx}: am² + bm + c = 0. Distinct real roots m₁, m₂ ⇒ y = A e^{m₁x} + B e^{m₂x}.",
               steps=[f"m² {'+' if p>=0 else '−'} {abs(p)}m {'+' if q>=0 else '−'} {abs(q)} = 0 ⇒ m = {r1}, {r2}.",
                      f"A + B = {y0}; {r1}A + {r2}B = {yp0} ⇒ A = {sig(A)}, B = {sig(B)}.",
                      f"y({x1}) = {sig(A)}e^{{{sig(r1*x1)}}} + {sig(B)}e^{{{sig(r2*x1)}}} = {sig(val,4)}."],
               trap="Mixing up the sign of the roots: roots of m² − 3m + 2 are +1, +2 (not −1, −2).")


@tpl(S, 'diffeq', 1)
def m_ode_nature():
    a = random.randint(1, 6)
    kind = choice('under', 'crit', 'over')
    if kind == 'under':
        b = a * a // 4 + random.randint(1, 5)
    elif kind == 'crit':
        a = 2 * random.randint(1, 3); b = a * a // 4
    else:
        a = random.randint(3, 6); b = random.randint(1, (a * a - 1) // 4)
    disc = a * a - 4 * b
    ans = {True: 'decaying oscillations (complex roots)'}
    if disc < 0:
        c = 'decaying oscillations — roots are complex with negative real part'
    elif disc == 0:
        c = 'non-oscillatory, repeated real root (critically damped)'
    else:
        c = 'non-oscillatory, two distinct negative real roots (overdamped)'
    opts = ['decaying oscillations — roots are complex with negative real part',
            'non-oscillatory, repeated real root (critically damped)',
            'non-oscillatory, two distinct negative real roots (overdamped)',
            'growing oscillations — roots are complex with positive real part']
    return mcq(f"The homogeneous solution of $y''+{a}y'+{b}y=0$ is best described as", c, [o for o in opts if o != c],
               read="You only need the nature of the roots, so compute the discriminant — don't solve fully.",
               concept="m² + am + b = 0. Discriminant a² − 4b: < 0 complex (oscillatory), = 0 repeated, > 0 distinct real. Positive a, b ⇒ roots in left half-plane.",
               steps=[f"Discriminant = {a}² − 4·{b} = {disc}.", f"⇒ {c}."],
               trap="Sign of the y' coefficient decides growth vs. decay; here it is positive, so solutions decay.")


@tpl(S, 'diffeq', 2)
def m_euler_cauchy():
    m1, m2 = random.sample([-2, -1, 1, 2, 3], 2)
    # x^2 y'' + a x y' + b y = 0 ; m(m-1)+a m + b = 0 => m^2 + (a-1)m + b
    a = 1 - (m1 + m2); b = m1 * m2
    c = f"$y = c_1x^{{{m1}}} + c_2x^{{{m2}}}$"
    d = [f"$y = c_1e^{{{m1}x}} + c_2e^{{{m2}x}}$", f"$y = c_1x^{{{-m1}}} + c_2x^{{{-m2}}}$", f"$y = (c_1 + c_2\\ln x)x^{{{m1}}}$"]
    return mcq(f"The general solution of the Euler–Cauchy equation $x^2y''{'+' if a>=0 else '-'}{abs(a) if abs(a)!=1 else ''}xy'{'+' if b>=0 else '-'}{abs(b)}y=0$ ($x>0$) is", c, d,
               read="Coefficients are xⁿ times the n-th derivative — that is the Euler–Cauchy signature. Try y = xᵐ, not eᵐˣ.",
               concept="For x²y'' + axy' + by = 0, substitute y = xᵐ: m(m−1) + am + b = 0.",
               steps=[f"m(m−1) + ({a})m + ({b}) = m² + ({a-1})m + ({b}) = 0.", f"Roots m = {m1}, {m2}.", f"y = c₁x^{m1} + c₂x^{m2}."],
               trap="Writing m² + am + b (forgetting the −m from m(m−1)).")


fixed(S, 'diffeq', 1, 'mcq', "Using separation of variables $u(x,t)=X(x)T(t)$ on the heat equation $u_t = c^2 u_{xx}$ gives",
      ["$X''-kX=0$ and $T'-c^2kT=0$", "$X'-kX=0$ and $T''-c^2kT=0$", "$X''+T'=0$", "$X''-kX=0$ and $T''-c^2kT=0$"], 'A',
      read="Substitute XT into the PDE and divide by c²XT so each side depends on one variable only.",
      concept="Separation of variables: X T' = c² X'' T ⇒ T'/(c²T) = X''/X = k (constant).",
      steps=["T'/(c²T) = X''/X = k.", "⇒ X'' − kX = 0 (2nd order in x), T' − c²kT = 0 (1st order in t)."],
      trap="The time equation is first-order because u_t is a first derivative.")

# ---------------- Vector analysis ----------------
@tpl(S, 'vector', 1)
def m_div():
    a, b, c = random.randint(1, 4), random.randint(1, 4), random.randint(1, 4)
    x, y, z = random.randint(-2, 2), random.randint(-2, 2), random.randint(1, 3)
    # F = a x^2 y i + b y z j + c x z^2 k ; div = 2a x y + b z + 2 c x z
    val = 2 * a * x * y + b * z + 2 * c * x * z
    return nat(f"For $\\vec F = {coef(a,"x^2y")}\\,\\hat i + {coef(b,"yz")}\\,\\hat j + {coef(c,"xz^2")}\\,\\hat k$, the divergence at $({x},{y},{z})$ is ______.", val, tol=0,
               read="Divergence is a scalar: differentiate each component only with respect to its own coordinate.",
               concept="∇·F = ∂Fx/∂x + ∂Fy/∂y + ∂Fz/∂z.",
               steps=[f"∂/∂x({a}x²y) = {2*a}xy; ∂/∂y({b}yz) = {b}z; ∂/∂z({c}xz²) = {2*c}xz.",
                      f"At ({x},{y},{z}): {2*a*x*y} + {b*z} + {2*c*x*z} = {val}."],
               trap="Differentiating a component with respect to the wrong variable (that's part of curl, not divergence).")


@tpl(S, 'vector', 2)
def m_green():
    r = random.randint(1, 4); k = random.randint(1, 3)
    val = 2 * k * math.pi * r * r
    return nat(f"The line integral $\\oint_C ({k}x\\,dy - {k}y\\,dx)$ taken counter-clockwise around the circle $x^2+y^2={r*r}$ is ______ (rounded to two decimals).", val, tol=0.1,
               read="A closed-curve line integral in the plane: Green's theorem turns it into an area integral, which is easy for a circle.",
               concept="Green: ∮(P dx + Q dy) = ∬(∂Q/∂x − ∂P/∂y) dA.",
               steps=[f"P = −{k}y, Q = {k}x ⇒ ∂Q/∂x − ∂P/∂y = {k} + {k} = {2*k}.",
                      f"Area = π·{r}² ⇒ integral = {2*k}·π·{r*r} = {sig(val,4)}."],
               trap="Using the radius squared incorrectly: x² + y² = " + str(r * r) + " means radius " + str(r) + ".")


@tpl(S, 'vector', 2)
def m_grad_dir():
    a, b = random.randint(1, 3), random.randint(1, 3)
    x, y = random.randint(1, 2), random.randint(1, 2)
    # phi = a x^2 + b x y ; grad = (2a x + b y, b x)
    g = (2 * a * x + b * y, b * x)
    val = math.hypot(*g)
    return nat(f"The maximum rate of change of $\\phi = {coef(a,"x^2")} + {coef(b,"xy")}$ at the point $({x},{y})$ is ______ (rounded to two decimals).", val, tol=0.02,
               read="'Maximum rate of change' of a scalar field = magnitude of its gradient at that point.",
               concept="The directional derivative is ∇φ·û, largest when û ∥ ∇φ, giving |∇φ|.",
               steps=[f"∇φ = ({2*a}x + {b}y, {b}x) = ({g[0]}, {g[1]}) at ({x},{y}).", f"|∇φ| = √({g[0]}² + {g[1]}²) = {sig(val,4)}."],
               trap="Giving the gradient vector instead of its magnitude.")


fixed(S, 'vector', 1, 'msq', "Which of the following are identically zero for any sufficiently smooth scalar field $\\phi$ and vector field $\\vec A$?",
      ["$\\nabla\\times(\\nabla\\phi)$", "$\\nabla\\cdot(\\nabla\\times\\vec A)$", "$\\nabla\\cdot(\\nabla\\phi)$", "$\\nabla\\times(\\nabla\\times\\vec A)$"], 'AB',
      read="Check each expression: which vector identities always vanish?",
      concept="Curl of a gradient = 0 and divergence of a curl = 0 (mixed partial derivatives cancel). ∇·∇φ = ∇²φ (Laplacian) is generally non-zero.",
      steps=["(A) 0 always.", "(B) 0 always.", "(C) ∇²φ — zero only for harmonic φ.", "(D) ∇(∇·A) − ∇²A — generally non-zero."],
      trap="∇·∇φ looks similar but it is the Laplacian.")

fixed(S, 'vector', 2, 'nat', "Using Gauss's divergence theorem, the outward flux of $\\vec F = x\\,\\hat i + y\\,\\hat j + z\\,\\hat k$ through the surface of a sphere of radius 2 centred at the origin is ______ (rounded to one decimal).",
      ans=100.53, tol=0.3,
      read="Flux through a closed surface ⇒ divergence theorem: integrate ∇·F over the enclosed volume.",
      concept="∯F·dS = ∭(∇·F) dV.",
      steps=["∇·F = 1 + 1 + 1 = 3.", "Volume = (4/3)π(2)³ = 32π/3.", "Flux = 3 × 32π/3 = 32π ≈ 100.53."],
      trap="Using surface area 4πr² instead of volume.")

# ---------------- Complex analysis ----------------
@tpl(S, 'complex', 1)
def m_residue():
    a, b = random.sample([-3, -2, -1, 1, 2, 3, 4], 2)
    val = 1 / (a - b)
    return nat(f"The residue of $f(z)=\\dfrac{{1}}{{(z{-a:+d})(z{-b:+d})}}$ at $z={a}$ is ______ (rounded to two decimals).", val, tol=0.01,
               read="z = " + str(a) + " is a simple pole (first-order factor). Cover-up rule applies directly.",
               concept="Residue at a simple pole z₀: lim_{z→z₀} (z − z₀) f(z).",
               steps=[f"Res = 1/({a} − ({b})) = 1/{a-b} = {sig(val,3)}."],
               trap="Sign error: evaluate the remaining factor at the pole, (a − b), not (b − a).")


@tpl(S, 'complex', 2)
def m_cauchy():
    a = random.randint(1, 3); r = choice(1, 2, 4)
    inside = a < r
    c = "$2\\pi i\\,e^{%d}$" % a if inside else "$0$"
    d = ["$2\\pi i\\,e^{%d}$" % a, "$0$", "$\\pi i\\,e^{%d}$" % a, "$2\\pi i$", "$e^{%d}$" % a]
    d = [x for x in d if x != c]
    return mcq(f"The value of $\\displaystyle\\oint_{{|z|={r}}} \\frac{{e^z}}{{z-{a}}}\\,dz$ (counter-clockwise) is", c, d[:3],
               read="First decide whether the singularity z = " + str(a) + " lies inside the contour |z| = " + str(r) + ". That single check decides everything.",
               concept="Cauchy integral formula: ∮ f(z)/(z−a) dz = 2πi f(a) if a is inside C; 0 if f/(z−a) is analytic inside C (Cauchy's theorem).",
               steps=[f"|{a}| {'<' if inside else '>'} {r} ⇒ the pole is {'inside' if inside else 'outside'}.",
                      f"Integral = {'2πi·e^' + str(a) if inside else '0 by Cauchy’s theorem'}."],
               trap="Applying the formula without checking whether the pole lies inside the contour.")


@tpl(S, 'complex', 1)
def m_analytic():
    a = random.randint(2, 6)
    # u = x^2 - y^2 + a x ; harmonic conjugate v = 2xy + a y
    c = f"$2xy + {a}y$"
    return mcq(f"If $f(z)=u+iv$ is analytic with $u = x^2 - y^2 + {a}x$, then (up to a constant) $v$ =", c,
               [f"$2xy - {a}y$", f"$x^2 + y^2 + {a}y$", f"$-2xy + {a}x$"],
               read="Given u, find v: use the Cauchy–Riemann equations.",
               concept="CR: u_x = v_y and u_y = −v_x.",
               steps=[f"v_y = u_x = 2x + {a} ⇒ v = 2xy + {a}y + g(x).", "v_x = 2y + g'(x) = −u_y = 2y ⇒ g' = 0.", f"v = 2xy + {a}y."],
               trap="Sign in u_y = −v_x.")


fixed(S, 'complex', 2, 'mcq', "The Laurent series of $f(z)=\\dfrac{1}{z(z-1)}$ valid in $|z|>1$ is",
      ["$\\dfrac{1}{z^2}+\\dfrac{1}{z^3}+\\dfrac{1}{z^4}+\\cdots$", "$-\\dfrac1z-1-z-z^2-\\cdots$", "$\\dfrac1z+1+z+\\cdots$", "$-\\dfrac{1}{z^2}-\\dfrac{1}{z^3}-\\cdots$"], 'A',
      read="Region |z| > 1 means |1/z| < 1, so expand in powers of 1/z.",
      concept="For |z|>1: 1/(z−1) = (1/z)·1/(1 − 1/z) = Σ 1/z^{n+1}.",
      steps=["1/(z−1) = 1/z + 1/z² + 1/z³ + …", "Multiply by 1/z: 1/z² + 1/z³ + …"],
      trap="Option B is the expansion for 0 < |z| < 1.")

# ---------------- Probability ----------------
@tpl(S, 'prob', 1)
def m_dice():
    s = random.randint(3, 11)
    ways = sum(1 for i in range(1, 7) for j in range(1, 7) if i + j == s)
    val = ways / 36
    return nat(f"Two fair dice are thrown. The probability that the sum is {s} is ______ (rounded to three decimals).", val, tol=0.002,
               read="Equally likely outcomes: count favourable pairs out of 36 ordered pairs.",
               concept="Classical probability = favourable / total for equally likely outcomes. Ordered pairs (i, j) matter: (1,2) and (2,1) are different.",
               steps=[f"Pairs with sum {s}: {', '.join(f'({i},{s-i})' for i in range(1,7) if 1<=s-i<=6)} → {ways} pairs.", f"P = {ways}/36 = {sig(val,3)}."],
               trap="Counting unordered pairs (e.g. treating (1,2) and (2,1) as one).")


@tpl(S, 'prob', 1)
def m_poisson():
    lam = choice(1, 2, 3, 0.5, 1.5)
    k = choice(0, 1, 2)
    val = math.exp(-lam) * lam ** k / math.factorial(k)
    return nat(f"Calls arrive at an exchange as a Poisson process with mean {sig(lam)} per minute. The probability of exactly {k} call{'s' if k!=1 else ''} in a given minute is ______ (rounded to three decimals).", val, tol=0.002,
               read="Count of random arrivals in a fixed interval with a known mean ⇒ Poisson.",
               concept="P(X=k) = e^{−λ} λᵏ / k!.",
               steps=[f"λ = {sig(lam)}, k = {k}.", f"P = e^{{-{sig(lam)}}}·{sig(lam)}^{k}/{k}! = {sig(val,4)}."],
               trap="Forgetting the k! in the denominator.")


@tpl(S, 'prob', 2)
def m_bayes():
    p = choice(0.01, 0.02, 0.05, 0.1); se = choice(0.9, 0.95, 0.99); fp = choice(0.05, 0.1, 0.02)
    val = se * p / (se * p + fp * (1 - p))
    return nat(f"A chip-testing machine flags a defective chip with probability {se}, but also wrongly flags a good chip with probability {fp}. If {sig(p*100)}% of chips are defective, the probability that a flagged chip is actually defective is ______ (rounded to three decimals).", val, tol=0.003,
               read="You are given P(flag | defective) but asked for P(defective | flag) — the conditioning is reversed ⇒ Bayes' theorem.",
               concept="P(D|F) = P(F|D)P(D) / [P(F|D)P(D) + P(F|G)P(G)].",
               steps=[f"Numerator = {se}×{p} = {sig(se*p,4)}.", f"Denominator = {sig(se*p,4)} + {fp}×{sig(1-p)} = {sig(se*p+fp*(1-p),4)}.", f"P = {sig(val,4)}."],
               trap="Answering with the test accuracy " + str(se) + ": base rate matters a lot when defects are rare.")


@tpl(S, 'prob', 2)
def m_exponential():
    mean = choice(2, 4, 5, 10); t = choice(1, 2, 3); s = choice(1, 2)
    val = math.exp(-t / mean)
    return nat(f"The lifetime of a component is exponentially distributed with mean {mean} years. Given it has already worked for {s} year{'s' if s>1 else ''}, the probability it works for at least {t} more year{'s' if t>1 else ''} is ______ (rounded to three decimals).", val, tol=0.003,
               read="'Given it has already worked…' — the exponential distribution is memoryless, so the past is irrelevant.",
               concept="P(X > s + t | X > s) = P(X > t) = e^{−t/mean}.",
               steps=[f"λ = 1/{mean}.", f"P = e^{{-{t}/{mean}}} = {sig(val,4)}."],
               trap="Computing e^{−(s+t)/mean} — the memoryless property removes s.")


@tpl(S, 'prob', 2)
def m_binomial():
    n = choice(4, 5, 6); p = choice(0.1, 0.2, 0.3)
    val = 1 - (1 - p) ** n
    return nat(f"Each of {n} independent bits is received in error with probability {p}. The probability that at least one bit is in error is ______ (rounded to three decimals).", val, tol=0.003,
               read="'At least one' ⇒ use the complement 'none'.",
               concept="Binomial: P(X=0) = (1−p)ⁿ, so P(X ≥ 1) = 1 − (1−p)ⁿ.",
               steps=[f"P(no error) = {sig(1-p)}^{n} = {sig((1-p)**n,4)}.", f"P(at least one) = {sig(val,4)}."],
               trap="Adding n·p — that overcounts overlapping events.")


@tpl(S, 'prob', 1)
def m_stats():
    data = sorted(random.sample(range(2, 20), 5))
    mean = sum(data) / 5
    med = data[2]
    ask = choice('mean', 'median')
    val = mean if ask == 'mean' else med
    return nat(f"For the data set {{{', '.join(map(str, random.sample(data, 5)))}}}, the {ask} is ______.", val, tol=0.01,
               read="Data is not sorted — sort it before reading the median.",
               concept="Mean = Σx/n; median = middle value of the sorted list (odd n).",
               steps=[f"Sorted: {data}.", f"Mean = {sum(data)}/5 = {sig(mean)}; median = {med}.", f"Answer: {sig(val)}."],
               trap="Taking the middle value of the unsorted list as the median.")


@tpl(S, 'prob', 2)
def m_regression():
    xs = [1, 2, 3, 4, 5]
    m = choice(1, 2, 3); c = random.randint(0, 4)
    noise = [0, 1, -1, 1, -1]
    ys = [m * x + c + e for x, e in zip(xs, noise)]
    n = 5; sx = sum(xs); sy = sum(ys); sxy = sum(x * y for x, y in zip(xs, ys)); sxx = sum(x * x for x in xs)
    b = (n * sxy - sx * sy) / (n * sxx - sx * sx)
    return nat(f"For the paired data $x$ = (1, 2, 3, 4, 5) and $y$ = ({', '.join(map(str, ys))}), the slope of the least-squares regression line of $y$ on $x$ is ______ (rounded to two decimals).", b, tol=0.01,
               read="'Regression of y on x' ⇒ slope b = Cov(x,y)/Var(x).",
               concept="b = [nΣxy − ΣxΣy] / [nΣx² − (Σx)²].",
               steps=[f"Σx = {sx}, Σy = {sy}, Σxy = {sxy}, Σx² = {sxx}.", f"b = (5·{sxy} − {sx}·{sy}) / (5·{sxx} − {sx}²) = {sig(b,4)}."],
               trap="Swapping roles of x and y (that gives the x-on-y line).")


fixed(S, 'prob', 1, 'mcq', "If $X$ and $Y$ are independent random variables with variances 4 and 9, the standard deviation of $2X - Y$ is",
      ["5", "√7", "1", "√25 − 9"], 'A',
      read="Variance of a combination of independent variables — square the coefficients, and note that minus signs do not reduce variance.",
      concept="Var(aX + bY) = a²Var X + b²Var Y for independent X, Y.",
      steps=["Var = 4·4 + 1·9 = 25.", "SD = 5."],
      trap="Subtracting variances because of the minus sign.")

fixed(S, 'prob', 2, 'nat', "A box has 4 red and 6 blue balls. Three are drawn without replacement. The probability that exactly two are red is ______ (rounded to two decimals).",
      ans=0.3, tol=0.005,
      read="'Without replacement' ⇒ hypergeometric counting with combinations.",
      concept="P = C(4,2)·C(6,1)/C(10,3).",
      steps=["C(4,2)=6, C(6,1)=6, C(10,3)=120.", "P = 36/120 = 0.30."],
      trap="Using the binomial formula (that assumes replacement).")
