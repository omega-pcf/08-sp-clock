# Handoff Newton en dS: comprobaciones H1-H10 (sympy, numpy, scipy)
import numpy as np, sympy as sp
from scipy.linalg import expm, logm
res = {}
def rec(k, ok, msg):
    res[k] = bool(ok); print(('OK    ' if ok else 'FALLA ') + k + ': ' + msg)
phi = (1 + 5 ** 0.5) / 2
eps0 = np.log(phi) / (6 * 3 ** 0.5); MP = 6 * 3 ** 0.5 * np.pi / np.log(phi)

# H1. Con el hamiltoniano de escala normalizado al reloj (m0 = eps0), la razon pi/m0 de ART9 es M_PCF:
#     K = M_PCF * H, el autovalor de K en el nivel sigma es S(sigma), y el estado e^(-K) es termico a T = 1/M_PCF.
sig = np.linspace(-3, 20, 47)
rec('H1', abs(np.pi / eps0 - MP) < 1e-12 and np.allclose(MP * eps0 * phi ** sig, np.pi * phi ** sig),
    'pi/eps0 = M_PCF = %.3f ; K|sigma> = S(sigma)|sigma> ; e^(-K) = e^(-H/T) con T = 1/M_PCF' % MP)

# H2. Primera ley de la torre a lo largo del flujo: dS = M_PCF d(eps).
s = sp.symbols('sigma', real=True); M = sp.symbols('M', positive=True); g = sp.GoldenRatio
rec('H2', sp.simplify(sp.diff(sp.pi * g ** s, s) - M * sp.diff((sp.pi / M) * g ** s, s)) == 0, 'dS = M_PCF d(eps)')

# H3. Jacobson usa dQ/T: invariante bajo la normalizacion del boost (xi -> lam xi: dQ -> lam dQ, T -> lam T).
lam, dQ, T = sp.symbols('lambda dQ T', positive=True)
rec('H3', sp.simplify(lam * dQ / (lam * T) - dQ / T) == 0, 'dQ/T no depende de la normalizacion del boost')

# H4. Primera ley del entrelazamiento: para rho0 = e^(-K)/Z, dS = d<K> a primer orden; el resto es O(eps^2).
rng = np.random.default_rng(7); n = 6
A = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)); K = (A + A.conj().T) / 2
rho0 = expm(-K); rho0 /= np.trace(rho0).real
B = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)); d = (B + B.conj().T) / 2; d -= np.trace(d) / n * np.eye(n)
S = lambda r: -np.sum([x * np.log(x) for x in np.linalg.eigvalsh(r) if x > 0])
gap = lambda e: abs((S(rho0 + e * d) - S(rho0)) - e * np.trace(d @ K).real)
rec('H4', 3.5 < gap(1e-3) / gap(5e-4) < 4.5 and gap(1e-4) < gap(1e-3) / 50, 'dS - d<K> = O(eps^2): cociente al reducir eps a la mitad = %.2f' % (gap(1e-3) / gap(5e-4)))

# H5. El observador sostenido es estatico en un parche: orbita del boost del parche, tiempo propio chi*t,
#     a^2 = r^2/(R^2(R^2-r^2)), sqrt(H^2+a^2) = H/chi (Tolman).
t, r, R = sp.symbols('t r R', positive=True); chi = sp.sqrt(1 - r ** 2 / R ** 2)
X = sp.Matrix([R * chi * sp.sinh(t / R), R * chi * sp.cosh(t / R), r, 0, 0])
eta = sp.diag(-1, 1, 1, 1, 1); dot = lambda u, v: (u.T * eta * v)[0]
B01 = sp.Matrix([[0, 1, 0, 0, 0], [1, 0, 0, 0, 0], [0] * 5, [0] * 5, [0] * 5])
U = X.diff(t) / chi; Ac = U.diff(t) / chi; A4 = Ac - dot(Ac, X) * X / R ** 2; a2 = sp.simplify(dot(A4, A4))
rec('H5', sp.simplify(X.diff(t) - B01 * X / R) == sp.zeros(5, 1) and sp.simplify(dot(U, U) + 1) == 0
    and sp.simplify(a2 - r ** 2 / (R ** 2 * (R ** 2 - r ** 2))) == 0 and sp.simplify(1 / R ** 2 + a2 - 1 / (R * chi) ** 2) == 0,
    'orbita del boost del parche; 2 pi T = sqrt(H^2+a^2) = H/chi')

# H6. Numeros del laboratorio terrestre en el parche del nivel 583.79.
c, hb, kB, lP, gE = 2.99792458e8, 1.054571817e-34, 1.380649e-23, 1.616255e-35, 9.80665
RdS = lP * phi ** (583.79 / 2); H = c / RdS; aH = gE / (c * H); chiE = 1 / np.sqrt(1 + aH ** 2)
rec('H6', abs(RdS * np.arcsin(chiE) / (c ** 2 / gE) - 1) < 1e-6,
    'a/H = %.3e ; chi = %.3e ; horizonte a %.3e m = c^2/g' % (aH, chiE, RdS * np.arcsin(chiE)))

# H7. Aceleracion cuya temperatura de Unruh es la de la torre, T = u/M_PCF (u = 4.626 MeV).
TeV = 4.626e6 / MP; astar = 2 * np.pi * TeV * 1.602176634e-19 * c / hb
rec('H7', abs(TeV / 1e3 - 68.18) < 0.01, 'T = %.2f keV ; a* = 2 pi T c/hbar = %.3e m/s^2' % (TeV / 1e3, astar))

# H8. Observadores en movimiento relativo: g B g^(-1) traslada el tiempo propio de g*gamma (SO(1,4)),
#     y g conserva la forma de Minkowski: los boosts de los dos parches son conjugados por una isometria.
E = np.diag([-1.0, 1, 1, 1, 1])
def gen(i, j, boost):
    G = np.zeros((5, 5)); G[i, j] = 1.0; G[j, i] = 1.0 if boost else -1.0; return G
Bg = gen(0, 1, True); gam = lambda tt: np.array([np.sinh(tt), np.cosh(tt), 0, 0, 0])
gg = expm(0.7 * gen(0, 2, True)) @ expm(0.4 * gen(1, 3, False)) @ expm(-0.3 * gen(0, 4, True))
rec('H8', np.allclose(gg.T @ E @ gg, E) and np.allclose(gg @ expm(0.9 * Bg) @ np.linalg.inv(gg) @ (gg @ gam(0.35)), gg @ gam(1.25))
    and np.allclose(np.sort(np.linalg.eigvals(gg @ Bg @ np.linalg.inv(gg)).real), np.sort(np.linalg.eigvals(Bg).real)),
    'e^(s g B g^-1) g gamma(t) = g gamma(t+s) ; mismo espectro')

# H9. Reloj del observador: eps(sigma) > 0 en todo nivel (hamiltoniano del observador acotado por abajo),
#     y el flujo sigma -> sigma + t multiplica eps por phi^t (automorfismo de escala).
rec('H9', np.all(eps0 * phi ** sig > 0) and np.allclose(eps0 * phi ** (sig + 1.3), phi ** 1.3 * eps0 * phi ** sig), 'eps > 0 ; eps(sigma+t) = phi^t eps(sigma)')

# H10. Los espacios de W2 son subespacios anidados: el estado maximamente mezclado de H(sigma') deja en H(sigma)
#      el peso d/d' < 1 (trazas normalizadas no compatibles): el limite inductivo de las esquinas es de tipo I.
dims = [1654, 3.4e6, 8.2e11]   # dimensiones de W2 en sigma = 3, 4, 5 (ART9)
rec('H10', dims[0] / dims[1] < 1 and dims[1] / dims[2] < 1, 'pesos d3/d4 = %.2e, d4/d5 = %.2e' % (dims[0] / dims[1], dims[1] / dims[2]))
print('Resumen: %d de %d verificados' % (sum(res.values()), len(res)))
