"""New, unrun exact coefficient regression; no inputs or optical evaluation."""
from fractions import Fraction as F
from math import factorial

DEG = 4
ZERO = F(0)
ONE = F(1)


def check(label, found, expected):
    if found != expected:
        raise SystemExit(f"FAIL {label}: got {found!r}; expected {expected!r}")


def mul(a, b):
    return [sum((a[j] * b[k - j] for j in range(k + 1)), ZERO)
            for k in range(DEG + 1)]


def divide(numerator, denominator):
    if not denominator[0]:
        raise SystemExit("FAIL attempted division by a zero constant term")
    quotient = []
    for k in range(DEG + 1):
        cross = sum((denominator[j] * quotient[k - j]
                     for j in range(1, k + 1)), ZERO)
        quotient.append((numerator[k] - cross) / denominator[0])
    return quotient


def dd2(a):
    # Formal coefficients of A(2t) - 2 A(t) + A(0).
    return [(2**k - 2 + int(k == 0)) * a[k] for k in range(DEG + 1)]


def sinc_jet(z):
    return [F((-1)**(k // 2), factorial(k + 1)) * z**k
            if k % 2 == 0 else ZERO for k in range(DEG + 1)]


def phase_jet(z):
    real = [F((-1)**(k // 2), factorial(k)) * z**k
            if k % 2 == 0 else ZERO for k in range(DEG + 1)]
    imag = [F((-1)**((k + 1) // 2), factorial(k)) * z**k
            if k % 2 else ZERO for k in range(DEG + 1)]
    return real, imag


def airy_jet(kappa, alpha):
    # On t>=0, H'(t)=-alpha*sqrt(1-(t/kappa)^2). alpha is formal.
    root = [ONE, ZERO, -ONE / (2 * kappa**2), ZERO,
            -ONE / (8 * kappa**4)]
    check("positive derivative-factor branch", root[0], ONE)
    check("Airy derivative-factor square", mul(root, root),
          [ONE, ZERO, -ONE / kappa**2, ZERO, ZERO])
    h = [ONE] + [-alpha * root[k - 1] / k for k in range(1, DEG + 1)]
    check("Airy OTF cusp and absent real quadratic", h[1:3], [-alpha, ZERO])
    return h


def dot(u, v):
    return sum((x * y for x, y in zip(u, v)), ZERO)


def run():
    pitch, kappa, a, tau = F(7, 5), F(5), F(5, 4), F(1, 2)
    rays = [(ONE, ZERO), (ZERO, ONE), (F(3, 5), F(4, 5))]
    for center in [(ZERO, ZERO), (F(1, 7), F(-2, 9))]:
        for alpha in [ZERO, ONE, -ONE]:
            h = airy_jet(kappa, alpha)
            recovered_means, recovered_raw = [], []
            for e in rays:
                check("unit direction", dot(e, e), ONE)
                ec = dot(e, center)
                stretch_sq = (a * e[0])**2 + (e[1] / a)**2
                var_e = tau * stretch_sq
                raw_e = var_e + ec**2
                # Uniform unit circle: J0(t*|S^T e|).
                circle = [ONE, ZERO, -stretch_sq / 4, ZERO,
                          stretch_sq**2 / 64]
                phase_real, phase_imag = phase_jet(ec)
                source_re = mul(circle, phase_real)
                source_im = mul(circle, phase_imag)
                w = mul(sinc_jet(pitch * e[0] / 2),
                        sinc_jet(pitch * e[1] / 2))
                raw_re = mul(w, mul(h, source_re))
                raw_im = mul(w, mul(h, source_im))
                cut_re = divide(raw_re, w)
                cut_im = divide(raw_im, w)
                check("full known-factor roundtrip real",
                      divide(cut_re, h), source_re)
                check("full known-factor roundtrip imaginary",
                      divide(cut_im, h), source_im)
                check("cusp before second difference", cut_re[1], -alpha)
                check("constant and cusp cancelled", dd2(cut_re)[:2],
                      [ZERO, ZERO])
                check("second difference after aperture division",
                      dd2(cut_re)[2], -raw_e)
                check("omitted aperture gives its extra variance",
                      dd2(raw_re)[2], -raw_e - pitch**2 / 12)
                check("negative imaginary first slope", cut_im[1], -ec)
                check("positive imaginary cusp-centroid term",
                      cut_im[2], alpha * ec)
                recovered_means.append(-cut_im[1])
                recovered_raw.append(-dd2(cut_re)[2])

            m1, m2 = recovered_means[:2]
            check("recovered center", (m1, m2), center)
            n11, n22, ne = recovered_raw
            u, v = rays[2]
            n12 = (ne - u*u*n11 - v*v*n22) / (2*u*v)
            t11, t22, t12 = n11-m1*m1, n22-m2*m2, n12-m1*m2
            check("central tensor and mixed row",
                  (t11, t22, t12), (tau*a*a, tau/(a*a), ZERO))
            check("det-one normalization determinant",
                  t11*t22 - t12*t12, tau*tau)
            g = (a*a - 1) / (a*a + 1)
            check("trace-normalized spin",
                  (t11-t22)/(t11+t22), 2*g/(1+g*g))

    print("radial-near-dc v1: exact coefficient gates passed")
    print("scope: formal-series arithmetic only; no optical or finite-dose test")


if __name__ == "__main__":
    run()
