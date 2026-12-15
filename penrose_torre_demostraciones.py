#!/usr/bin/env python3
"""
The lifetime of a superposition as the clock of a level: Penrose's criteria for state reduction
on the golden tower — script de reproducibilidad del paper (penrose_clock_level.tex)
==============================================================================================

Ejecutar:  python3 penrose_torre_demostraciones.py        (≈ 30 s; semillas fijas)
Requiere:  numpy, scipy, sympy

Cada resultado tiene un identificador, que el paper cita, y uno de tres estados:
  verificado  — una condición numérica o simbólica se comprobó;
  FALLA       — la condición no se cumplió;
  registrado  — lectura o literatura: se registra, no se comprueba con código.

Niveles (los del paper): [P] demostrado; [N] numérico; [L] literatura; [R] lectura.
En las etiquetas de abajo, [S] es una demostración comprobada simbólicamente con sympy: en el paper es [P].

Dónde está cada resultado en el paper
  §2 Background                      I.1a–I.1c, I.2, I.3, I.4a–b, I.6
  §3.2 Energía de dos colocaciones   I.4, R1.5, C3
  §4.1 Proposición 1                 I.1, I.2, E1, E2, E3, E4, E7
  §4.2 Proposición 2                 I.3, C2, R1.1, E8
  §4.3 Proposiciones 3 y 6           R1.4, R2.1, R2.2, R1.5, E5
  §4.4 Proposición 4                 R3.5, V3, V3b, D6
  §4.5 Proposición 5, confinamiento  R6.1, R6.2, R6.3, PG4, PG5
  §4.6 Proposiciones 6–8             R3.1–R3.4, B1, V1, V2, PG1–PG3, U1–U5, D5
  §4.7 Sin calentamiento             R3.6
  §4.8 Proposiciones 9–10            H1, H2, H3, D7
  §4.9–4.10 Tabla 1 y contraste      R5.1, R5.2, R6.4, R8.1, R8.2, D3, N1
  §5.3 Abiertos                      D1, D2, D4, E6
  (C4 es lectura registrada; C5 se retiró.)

Fuentes
  Penrose 1996 (GRG 28, 581); 2014 (Found. Phys. 44, 557 y 873); 2026 (J. Phys. Conf. Ser. 3189, 012003);
  The Road to Reality (2004); Fashion, Faith, and Fantasy (2016); Diósi 1987, 1989; Donadi et al. 2021;
  Mandelstam–Tamm 1945; Margolus–Levitin 1998; Braunstein–Caves 1994; Kiely et al., PRA 113, 022403 (2026);
  Page, PRL 71, 1291 (1993); Narnhofer–Peter–Thirring 1996; Deser–Levin 1997; Tolman–Ehrenfest 1930; Birrell–Davies 1982; Pikovski et al. 2015; Giacomini–Brukner 2022; Kovachy et al. 2015;
  Joos–Zeh 1985 y MAQRO (arXiv:1201.4756, ec. 4); Krátký–Read, Philosophy of Physics 2(1) (2024);
  Almheiri et al. 2013; Hawking 1988, 2005; DESI DR2 (2025); CW6 y el artículo de de Sitter (art. 9).
"""
import warnings
import numpy as np
import sympy as sp
from scipy import integrate
from scipy.special import zeta

warnings.filterwarnings("ignore")
RESULTS = []          # (id, etiqueta, enunciado, estado)


def record(rid, tag, statement, ok=None):
    """ok=True/False: comprobado por código. ok=None: lectura o literatura, registrada sin comprobación."""
    state = "registrado" if ok is None else ("verificado" if ok else "FALLA")
    RESULTS.append((rid, tag, statement, state))
    print(f"  [{tag}] {rid}: {statement}  ->  {'registrado (lectura o literatura)' if ok is None else ('OK' if ok else 'FALLA')}")


def section(title):
    print("\n" + "=" * 100 + "\n" + title + "\n" + "=" * 100)


# ----------------------------------------------------------------------------------------------
# Constantes
# ----------------------------------------------------------------------------------------------
phi = (1 + 5 ** 0.5) / 2
eps0 = np.log(phi) / (6 * np.sqrt(3))
M_PCF = 6 * np.sqrt(3) * np.pi / np.log(phi)
S = lambda s: np.pi * phi ** s
eps = lambda s: eps0 * phi ** s
tau = lambda s: M_PCF * phi ** (-s)
s_sat = -np.log(2) / np.log(phi)                          # saturación de la ley de área, z = 1/2

hbar, cl, Gn, kB = 1.054571817e-34, 2.99792458e8, 6.67430e-11, 1.380649e-23
eV = 1.602176634e-19
lP = np.sqrt(hbar * Gn / cl ** 3)
mP = np.sqrt(hbar * cl / Gn)
u_eV = 4.626e6                                            # unidad de masa u del art. 9
M_eV = 313.84e6                                           # M = M_PCF u
E_bit_u = u_eV / M_PCF * eV                               # energía por bit leída en u (J)


def EG_sphere(lam, G=1.0, m=1.0, R=1.0):
    """E_G de una esfera uniforme desplazada d = 2 R lam (fórmula cerrada)."""
    lam = np.asarray(lam, float)
    inner = 2 * lam ** 2 - 1.5 * lam ** 3 + 0.2 * lam ** 5
    outer = 1.2 - 0.5 / np.maximum(lam, 1e-300)
    return G * m ** 2 / R * np.where(lam <= 1, inner, outer)


def zlev(z):
    """Nivel de un radio z (en ℓ) por la ley de área 2π z² = π φ^σ."""
    return np.log(2 * z * z) / np.log(phi)


# ==============================================================================================
section("PARTE I. LAS SLIDES DE PENROSE")
# ==============================================================================================

print("\nI.1  'Two ways, almost the same answer': Newton (gravedad en el hamiltoniano) y Einstein (marco que cae)")
z, t, g, m, hb, s0 = sp.symbols('z t g m hbar s', positive=True)
Zs, Ts = sp.symbols('Z T')
a = 1 + sp.I * hb * Ts / (m * s0 ** 2)
Psi_free = sp.exp(-Zs ** 2 / (2 * s0 ** 2 * a)) / sp.sqrt(a)            # paquete libre, marco que cae
free_res = sp.simplify(sp.I * hb * sp.diff(Psi_free, Ts) + hb ** 2 / (2 * m) * sp.diff(Psi_free, Zs, 2))
phase = (m / hb) * (g ** 2 * t ** 3 / 6 - g * t * z)                    # Λ = e^{iφ} de la slide
psi = sp.exp(-sp.I * phase) * Psi_free.subs({Zs: z - g * t ** 2 / 2, Ts: t})   # ψ = Λ^{-1} Ψ
newton_res = sp.simplify((sp.I * hb * sp.diff(psi, t) + hb ** 2 / (2 * m) * sp.diff(psi, z, 2) + m * g * z * psi) / psi)
record("I.1a", "S", "Ψ(Z,T) del marco que cae resuelve la Schrödinger libre", free_res == 0)
record("I.1b", "S", "ψ = Λ⁻¹Ψ(z−½gt², t) resuelve iħψ_t = −ħ²/2m ψ_zz − mgzψ (z hacia abajo)", newton_res == 0)
dphi_t = sp.simplify(hb * sp.diff(phase, t)); dphi_z = sp.simplify(hb * sp.diff(phase, z))
record("I.1c", "S", f"ħ∂φ/∂t = {dphi_t} ; ħ∂φ/∂z = {dphi_z}  (las dos reglas de la slide)",
       sp.simplify(dphi_t - (-m * g * z + m * g ** 2 * t ** 2 / 2)) == 0 and sp.simplify(dphi_z + m * g * t) == 0)

print("\nI.2  La fase con t³ es el reloj de masa leído en dos tiempos (ronda 7, C1)")
c_ = sp.symbols('c', positive=True)
T_fall = (c_ ** 2 / g + z) / c_ * sp.sinh(g * t / c_)        # tiempo de Minkowski del marco que cae (z hacia arriba)
clock = sp.limit(m * c_ ** 2 * (T_fall - t) / hb, c_, sp.oo)
penrose = (m / hb) * (g ** 2 * t ** 3 / 6 - g * t * (-z))     # z -> -z
record("I.2", "S", f"lim mc²(T−t)/ħ = {sp.factor(clock)} = fase de Penrose con z hacia arriba",
       sp.simplify(clock - penrose) == 0)

print("\nI.3  La partícula inestable: τ ~ ħ/ΔE, y la cota exacta de ortogonalidad de dos niveles")
for p in (0.5, 0.3):
    tt = np.linspace(0, 2 * np.pi, 400001)
    ov = np.abs((1 - p) + p * np.exp(-1j * tt))
    i = np.argmin(ov)
    record(f"I.3({p})", "N", f"pesos ({1-p:.1f},{p:.1f}), brecha E=1: traslape mínimo {ov[i]:.1e} en tE = {tt[i]:.5f}; 1−2p = {1-2*p:.1f}",
           abs(tt[i] - np.pi) < 1e-4 and abs(ov[i] - abs(1 - 2 * p)) < 1e-6)
print("      -> τ = πħ/E_G (Mandelstam–Tamm) y solo la superposición ½–½ se vuelve ortogonal; el '≈' de Penrose fija aquí π")

print("\nI.4  'The error, integrated over space': las dos formas de E_G")
def field_sphere(x, y, zz, R=1.0, m=1.0, G=1.0):
    r = np.sqrt(x * x + y * y + zz * zz)
    f = np.where(r < R, -G * m * r / R ** 3, -G * m / np.maximum(r, 1e-300) ** 2)
    return f * np.array([x, y, zz]) / np.maximum(r, 1e-300)

def EG_field(d, L=60.0):
    fun = lambda rho, zz: ((field_sphere(rho, 0, zz - d / 2) - field_sphere(rho, 0, zz + d / 2)) ** 2).sum() * 2 * np.pi * rho
    v, _ = integrate.dblquad(fun, -L, L, 0, L, epsabs=1e-7, epsrel=1e-6)
    return v / (8 * np.pi)

for lam in (0.25, 0.5, 1.0):
    ef, ec = EG_field(2 * lam), float(EG_sphere(lam))
    record(f"I.4a({lam})", "N", f"(1/8πG)∫(a−a′)² = {ef:.5f} ; fórmula cerrada = {ec:.5f}", abs(ef - ec) < 1e-4)
rng = np.random.default_rng(1)
def ball(n):
    v = rng.normal(size=(n, 3)); v /= np.linalg.norm(v, axis=1)[:, None]
    return v * rng.random(n)[:, None] ** (1 / 3)
n = 2_000_000; d = 1.0                                   # lam = 0.5
A, B = ball(n), ball(n); A2 = ball(n)
self_int = np.mean(1 / np.linalg.norm(A - A2, axis=1))   # ⟨1/|r−r'|⟩ misma esfera
cross = np.mean(1 / np.linalg.norm(A - (B + np.array([0, 0, d])), axis=1))
EG_density = 0.5 * 2 * (self_int - cross)                # (G/2)∬Δρ Δρ'/|r−r'|, m = G = R = 1
record("I.4b", "N", f"(G/2)∬[ρ−ρ′][ρ−ρ′]/|r−r′| por Monte Carlo = {EG_density:.4f} ; cerrada = {float(EG_sphere(0.5)):.4f}",
       abs(EG_density - float(EG_sphere(0.5))) < 5e-3)

print("\nI.5  'Penrose's collapse time': τ ≈ ħ/E_G en escalas de laboratorio (ramas separadas)")
for name, mass, R in [("sílice R=1 μm", 2200 * 4 / 3 * np.pi * 1e-18, 1e-6), ("agua R=1 mm", 1000 * 4 / 3 * np.pi * 1e-9, 1e-3)]:
    EG = 1.2 * Gn * mass ** 2 / R
    print(f"      {name}: E_G = {EG/eV:.3e} eV ; ħ/E_G = {hbar/EG:.3e} s ; πħ/E_G = {np.pi*hbar/EG:.3e} s")
    print(f"      {name}, ramas en contacto (d = 2R, E_G = 0.7 Gm²/R): πħ/E_G = {np.pi*hbar/(0.7*Gn*mass**2/R):.3e} s")

print("\nI.6  'Natural units ħ = c = 1' (Dirac): en la torre la escala sale de φ y π")
record("I.6", "P", f"ε0·M_PCF = {eps0*M_PCF:.15f} = π ; M_PCF = 6√3π/log φ = {M_PCF:.4f}", abs(eps0 * M_PCF - np.pi) < 1e-14)

print("\nI.7  'Quantum gravity': Z = ∫Dg e^{iS/ħ} y Wheeler–DeWitt ĤΨ = 0 — contexto de la plática.")
print("      En el corpus: la gaussiana autodual es el peso euclídeo de la integral de camino (art. 9, §11.2, (F9)) [P/R].")


# ==============================================================================================
section("PARTE II. LO DEMOSTRADO EN EL SPRINT")
# ==============================================================================================

print("\nRonda 1 — la ley de Penrose en la torre")
sig = np.linspace(-5, 60, 14)
record("R1.1", "P/N", "ε(σ)τ(σ) = π en todo nivel (closure_each_level)", np.allclose(eps(sig) * tau(sig), np.pi))
record("R1.2", "P/N", "energía por bit constante ε/S = 1/M_PCF (energy_per_bit_constant)", np.allclose(eps(sig) / S(sig), 1 / M_PCF))
record("R1.3", "P/N", "conjugación tiempo–escala S·τ = π M_PCF (CW6, Time–scale conjugacy)", np.allclose(S(sig) * tau(sig), np.pi * M_PCF))
Gt, mt, Rt = 0.5, 3.0, 2.0
ratio = float(EG_sphere(1e12, Gt, mt, Rt)) / ((1 / (2 * np.pi * Rt)) * 4 * np.pi * Gt * mt ** 2)
record("R1.4", "N", f"E_G(ramas separadas) = (3/5)·T_R·S_BH, T_R = 1/2πR, S_BH = 4πGm²: cociente {ratio:.12f}", abs(ratio - 0.6) < 1e-9)
lam = 1e-3; record("R1.5", "N", f"E_G cuadrática a desplazamiento pequeño: E_G/(2λ²Gm²/R) = {float(EG_sphere(lam)/(2*lam**2)):.5f}",
                               abs(float(EG_sphere(lam) / (2 * lam ** 2)) - 1) < 1e-3)
ms = np.logspace(0, 3, 20)
slope = np.polyfit(np.log(ms), np.log(1 / EG_sphere(10.0, 1, ms, 1)), 1)[0]
record("R1.6", "N", f"τ_Penrose ∝ m^{slope:.4f} con R fijo; torre con S = S_BH: m^-2", abs(slope + 2) < 1e-9)
print("      Ronda 6 limita R1.6: con la masa por bit del corpus (lineal), la torre escala como m^-1 en materia posconfinamiento.")

print("\nRonda 2 — el lump con dos niveles (tamaño y horizonte)")
ok = True
for mm, R in [(1e-3, 1.0), (0.2, 5.0), (3.0, 40.0)]:
    rs = 2 * mm
    lhs = float(EG_sphere(1e12, 1, mm, R)); rhs = 0.6 * (rs / R) ** 2 * (1 / (2 * np.pi * R)) * np.pi * R ** 2
    ok &= abs(lhs - rhs) < 1e-12 * max(1, lhs)
record("R2.1", "N", "E_G = (3/5)·T_GH(σ_R)·S(σ_m) con G = ℓ_P = 1 (nivel del tamaño por área, Prop. nested diamonds)", ok)
_TGH = lambda s_: np.sqrt(2) * phi ** (-s_ / 2) / (2 * np.pi)
record("R2.2", "P", "las dos temperaturas del corpus: T_GH(σ) = H(σ)/2π y T = 1/M_PCF son distintas (art. 9, §11.1, inciso (b))",
       abs(_TGH(0) - _TGH(10)) > 1e-3 and all(abs(eps(s_) / S(s_) - 1 / M_PCF) < 1e-14 for s_ in (0, 10, 40)))

print("\nRonda 3 — el arrastre: puente ER=EPR (CW6) y peso de Kiely")
Tb = lambda s1, s2: (1 + eps(s1)) / (1 + eps(s2))
record("R3.1", "P/N", f"cociclo T(1,4)T(4,7) = T(1,7): diferencia {Tb(1,4)*Tb(4,7)-Tb(1,7):.1e}; ida y vuelta {Tb(9,2)*Tb(2,9):.12f}",
       abs(Tb(1, 4) * Tb(4, 7) - Tb(1, 7)) < 1e-12 and abs(Tb(9, 2) * Tb(2, 9) - 1) < 1e-12)
record("R3.2", "S/N", "el puente en bits: T = (M_PCF + S1)/(M_PCF + S2)", abs(Tb(9, 2) - (M_PCF + S(9)) / (M_PCF + S(2))) < 1e-12)
record("R3.3", "N", f"en niveles altos el puente es la razón de relojes: T(60,58) = {Tb(60,58):.6f} = φ² ; T(12,10) = {Tb(12,10):.4f}",
       abs(Tb(60, 58) - phi ** 2) < 1e-6)
fb = phi / (1 + phi)
record("R3.4", "P/N", f"niveles consecutivos como fragmentos: f = 1/φ = {fb:.5f} y 1/φ² (ley aditiva)", abs(fb - 1 / phi) < 1e-12)
cst = np.log(3 / (5 * np.sqrt(2) * eps0)) / np.log(phi)
ok = True
for rs, R in [(0.3, 4.0), (2.0, 50.0), (7.0, 7.0)]:
    EG = float(EG_sphere(1e12, 0.5, rs, R)); sstar = zlev(rs) - zlev(R) / 2 + cst
    ok &= abs(eps(sstar) - EG) < 1e-10
record("R3.5", "N", f"nivel-reloj de un lump: E_G = ε(σ*), σ* = σ_m − σ_R/2 + c, c = {cst:.4f} (unidad ℓ, G_N = ½)", ok)
record("R3.6", "R", "el marco no tiene término de calentamiento (grupo de puentes, V†V = 1, δS = 0 en vacío): no predice la radiación de Gran Sasso")

print("\nRonda 4 — verificación de lo abierto")
rng = np.random.default_rng(20261210)
def gauss_tau(tt, G2):
    msk = (G2 > 0.2) & (G2 < 0.98)
    return 1 / np.sqrt(np.polyfit(tt[msk] ** 2, -np.log(G2[msk]), 1)[0])
N = 400; gk = rng.normal(0, 1, N) / np.sqrt(N); tt = np.linspace(1e-4, 1.2, 4000)
tauD = 1 / np.sqrt(2 * np.sum(gk ** 2)); ok = True
for f in (0.5, 1 / phi, 1 / phi ** 2, 0.9):
    k = int(round(f * N)); idx = rng.permutation(N)[:k]
    tF = gauss_tau(tt, np.prod(np.cos(2 * np.outer(tt, gk[idx])), axis=1) ** 2)
    f_eff = np.sum(gk[idx] ** 2) / np.sum(gk ** 2)      # fracción del acoplamiento al cuadrado
    pred = tauD / np.sqrt(2 * f_eff)                     # τ_D de |Γ_total| = exp(−(t/τ_D)²)
    print(f"      f = {k/N:.4f}: τ_F simulado = {tF:.4f} ; τ_D/√(2f) = {pred:.4f}")
    ok &= abs(tF / pred - 1) < 0.01
record("V1", "N", "spin-star de desfase puro: τ_F = τ_D/√(2f) para f = ½, 1/φ, 1/φ², 0.9 (fracción del acoplamiento²)", ok)
gc = 0.01; tt = np.linspace(1e-4, 30, 200000); ok = True
for sA, sB in [(5, 6), (5, 7), (8, 13)]:
    NA, NB = int(S(sA)), int(S(sB))
    r = gauss_tau(tt, np.cos(2 * gc * tt) ** (2 * NA)) / gauss_tau(tt, np.cos(2 * gc * tt) ** (2 * NB))
    ok &= abs(r / np.sqrt(NB / NA) - 1) < 0.01
    print(f"      niveles {sA},{sB}: τ_mayor/τ_menor = {r:.4f} ; √(N_B/N_A) = {np.sqrt(NB/NA):.4f} ; φ^(d/2) = {phi**((sB-sA)/2):.4f}")
record("V2", "N", "par mutuo: el menor queda registrado antes, con la razón √(N_mayor/N_menor) ≈ φ^(d/2)", ok)
E_l = hbar * cl / (np.sqrt(2) * lP) / eV
shift = np.log(E_l / u_eV) / np.log(phi)
record("V3", "N", f"regla de unidades: geometría en ℓ, energía en u, desplazamiento {shift:.2f} = 203.56/2 niveles", abs(shift - 101.78) < 0.01)
record("V3b", "N", f"control: σ_obs = 583.789 da R_dS = {lP*phi**(583.789/2):.3e} m", abs(lP * phi ** (583.789 / 2) / 1.62e26 - 1) < 0.01)

print("\nRonda 5 — quién es el acumulador mayor (sílice R = 1 μm, ramas a 2 μm)")
mlump = 2200 * 4 / 3 * np.pi * 1e-18
dE = mlump * 9.81 * 2e-6
print(f"      Tierra, campo uniforme: mgd = {dE/eV:.3f} eV ; como registro sería πħ/mgd = {np.pi*hbar/dE:.1e} s")
dE_Rb = 87 * 1.66054e-27 * 9.81 * 0.54
record("R5.1", "L/N", f"mgd es fase, no registro: rubidio a 54 cm interfiere 1 s [Kov15], mientras πħ/mgd = {np.pi*hbar/dE_Rb:.1e} s",
       3.5e-10 < np.pi * hbar / dE_Rb < 4.5e-10)
Lam = lambda a_, T_: 40320 * 8 * zeta(9) * cl * a_ ** 6 / (9 * np.pi) * (kB * T_ / (hbar * cl)) ** 9
for name, T_ in [("fotones a 300 K", 300.0), ("fondo cósmico 2.725 K", 2.725)]:
    print(f"      {name}: τ_D = {1/(Lam(1e-6, T_)*4e-12):.2e} s [MAQRO, ec. 4, factor dieléctrico = 1]")
_t300, _tcmb = 1 / (Lam(1e-6, 300.0) * 4e-12), 1 / (Lam(1e-6, 2.725) * 4e-12)
record("R5.2", "N", "fotones térmicos a 300 K: 6.4×10⁻¹² s; fondo cósmico: 1.5×10⁷ s (tabla 1)",
       abs(_t300 / 6.4e-12 - 1) < 0.01 and abs(_tcmb / 1.5e7 - 1) < 0.02)

print("\nRonda 6 — la media celda, límite de capacidad de la ley de área")
m_thr = mP / (2 * np.sqrt(2))
_rs_thr = 2 * Gn * m_thr / cl ** 2 / (np.sqrt(2) * lP)          # r_s en la unidad ℓ
record("R6.1", "N", f"el horizonte de una masa queda sobre la saturación de la ley de área (σ = {s_sat:.4f}) solo si m ≥ m_P/(2√2) = {m_thr*1e9:.2f} μg",
       abs(_rs_thr - 0.5) < 1e-9 and abs(zlev(_rs_thr) - s_sat) < 1e-9 and abs(m_thr * 1e9 - 7.69) < 0.01)
record("R6.2", "N", f"σ*(u) ≥ saturación ⇔ ΔS ≥ M_PCF ε0/2 = {M_PCF*eps0/2:.6f} = π/2 bits (media celda, límite de capacidad de la ley de área)",
       abs(M_PCF * eps0 / 2 - np.pi / 2) < 1e-12)
E_sat = eps0 * phi ** s_sat * u_eV * eV
Rh = (E_sat / (1.2 * Gn * (2200 * 4 / 3 * np.pi) ** 2)) ** 0.2
print(f"      en sílice: R ≥ {Rh*1e3:.2f} mm, m ≥ {2200*4/3*np.pi*Rh**3*1e3:.3f} g, E_G ≥ {E_sat/eV/1e3:.2f} keV")
record("R6.3", "P/N", f"la masa de un bit de materia es la de constituyente: M = 313.84 MeV, m_p/3 = {938.272/3:.2f} MeV ({100*(313.84-938.272/3)/313.84:.2f} %)",
       abs(100 * (313.84 - 938.272 / 3) / 313.84 - 0.34) < 0.01)
for name, mass, R in [("sílice 1 μm", mlump, 1e-6), ("nucleón", 1.6726e-27, 0.84e-15), ("Tierra", 5.972e24, 6.371e6)]:
    l = np.sqrt(2) * lP
    print(f"      {name}: σ_m = {zlev(2*Gn*mass/cl**2/l):8.2f} ; σ_R = {zlev(R/l):7.2f} ; bits lineales m/M = {mass/(M_eV*eV/cl**2):.3e}")
x1, x2, p1, p2, kk = sp.symbols('x1 x2 p1 p2 k', positive=True); X, r_, P, pr = sp.symbols('X r P p_r')
Hj = sp.expand(sp.simplify((p1 ** 2 / (2 * m) + p2 ** 2 / (2 * m) + kk * (x1 - x2) ** 2 / 2)
                           .subs({p1: P / 2 + pr, p2: P / 2 - pr, x1: X + r_ / 2, x2: X - r_ / 2})))
record("R6.4", "S", f"centro de masa separado de los modos internos (newtoniano): H = {Hj}",
       Hj == sp.expand(P ** 2 / (4 * m) + pr ** 2 / m + kk * r_ ** 2 / 2))
print("      R6.4 vale para desplazamientos horizontales; la ronda 8 lo corrige en vertical (dilatación temporal).")

print("\nRonda 7 — los abiertos que quedaban")
ok = True
for p in (0.5, 0.3, 0.1):
    Hm = np.diag([0, 1.0]); v = np.sqrt([1 - p, p])
    ok &= abs(4 * (v @ Hm @ Hm @ v - (v @ Hm @ v) ** 2) - 4 * p * (1 - p)) < 1e-12
record("C2", "N", "información de Fisher temporal F_t = 4p(1−p)E_G²/ħ²; en p = ½, E_G = ħ√F_t (un bit de Fisher)", ok)
def field_shell(x, y, zz, R=1.0):
    rr = np.sqrt(x * x + y * y + zz * zz)
    f = np.where(rr < R, 0.0, -1 / np.maximum(rr, 1e-300) ** 2)
    return f * np.array([x, y, zz]) / np.maximum(rr, 1e-300)
fun = lambda rho, zz: ((field_shell(rho, 0, zz - 3) - field_shell(rho, 0, zz + 3)) ** 2).sum() * 2 * np.pi * rho
vsh, _ = integrate.dblquad(fun, -80, 80, 0, 80, epsabs=1e-7, epsrel=1e-6)
record("C3", "N", f"cáscara delgada (salto de Israel): E_G(d=6R) = {vsh/(8*np.pi):.5f} = Gm²/R − Gm²/d = {1-1/6:.5f}", abs(vsh / (8 * np.pi) - 5 / 6) < 1e-3)
print(f"      cáscara de un nivel: E_G/ε = √(πS/2)/M_PCF, igual a 1 en σ = {np.log(2*M_PCF**2/np.pi**2)/np.log(phi):.2f} (sin lectura)")
MPl, hGs = 1.2209e19, 6.582119569e-25
# C5 (el confinamiento en σ_H ≈ 372.8) se retiró: el paper no sostiene esa lectura.
record("C4", "P/R", "los puentes llevan la representación de lo que unen y no son estados asintóticos (CW6): los fotones son fragmentos; el puente, su entrelazamiento")

print("\nRonda 8 — literatura: dilatación temporal [PZCB15]")
def tau_pik(mass, dx, T_=300.0, amu=20.0):
    Nn = 3 * mass / (amu * 1.66054e-27)
    return np.sqrt(2) * hbar * cl ** 2 / (np.sqrt(Nn) * kB * T_ * 9.81 * dx)
for name, mass, dx, T_ in [("sílice 1 μm, Δx = 2 μm, 300 K", mlump, 2e-6, 300.0), ("sílice 1 μm, Δx = 2 μm, 4 K", mlump, 2e-6, 4.0)]:
    print(f"      {name}: τ_dilatación = {tau_pik(mass, dx, T_):.3e} s ; τ_Penrose = {np.pi*hbar/(1.2*Gn*mass**2/1e-6):.3e} s")
_td300, _td4 = tau_pik(mlump, 2e-6, 300.0), tau_pik(mlump, 2e-6, 4.0)
record("R8.1", "L/N", "en superposición vertical los modos internos son relojes y registran: 1.8×10² s a 300 K y 1.4×10⁴ s a 4 K (tabla 1)",
       abs(_td300 / 1.8e2 - 1) < 0.01 and abs(_td4 / 1.356e4 - 1) < 0.01 and abs(_td4 / _td300 - 75) < 1e-9)
record("R8.2", "L", "Giacomini–Brukner: con marcos cuánticos la equivalencia vale en superposiciones sin colapso espontáneo (apoya C1 y B3)")




# ==============================================================================================
section("ADENDA. PAGE: EL SISTEMA MAYOR FIJA EL ESTADO DEL MENOR (sprint del paper, segunda ronda)")
# ==============================================================================================
rng = np.random.default_rng(13)
def page_exact(dA, dB):       # Page 1993, dA <= dB
    return sum(1.0 / k for k in range(dB + 1, dA * dB + 1)) - (dA - 1) / (2 * dB)
def page_sim(dA, dB, n=400):
    out = []
    for _ in range(n):
        psi = rng.normal(size=(dA, dB)) + 1j * rng.normal(size=(dA, dB)); psi /= np.linalg.norm(psi)
        p = np.linalg.svd(psi, compute_uv=False) ** 2
        out.append(-(p * np.log(p)).sum())
    return np.mean(out)
ok = True
for dA, dB in [(2, 2), (2, 8), (4, 16), (8, 8), (8, 64)]:
    sim, ex = page_sim(dA, dB), page_exact(dA, dB)
    print(f"      d_A={dA}, d_B={dB}: S_A simulada = {sim:.4f} ; Page exacta = {ex:.4f} ; log d_A − d_A/2d_B = {np.log(dA)-dA/(2*dB):.4f}")
    ok &= abs(sim - ex) < 0.02
record("PG1", "L/N", "Page: la entropía media del menor es log d_A − d_A/(2 d_B); su déficit cae como la razón de dimensiones", ok)
_ok = all(((S(a) <= S(b)) == (S(a) / (S(a) + S(b)) <= 0.5)) for a in np.linspace(-3, 20, 40) for b in np.linspace(-3, 20, 40))
record("PG2", "P", "d_A ≤ d_B ⇔ S_A ≤ S_B ⇔ f_A = S_A/(S_A+S_B) ≤ ½: la condición de Page es el umbral ½ del registro", _ok)
for d in (1, 2, 5):
    sA = 3.0
    print(f"      niveles {sA:.0f} y {sA+d:.0f}: déficit = ½·exp(S_A − S_B) = {0.5*np.exp(S(sA)-S(sA+d)):.3e}")
# el par mutuo realiza el estado de Page para un modo del menor: su coherencia cae a cero y su entropía sube a log 2
gc, NB = 0.01, int(S(6)); tt = np.array([0.5, 1, 2, 4]) / (gc * np.sqrt(2 * NB))
_ent = {}
for t_ in tt:
    r = abs(np.cos(2 * gc * t_)) ** NB; lam = np.array([(1 + r) / 2, (1 - r) / 2]); lam = lam[lam > 0]
    _ent[round(t_ * gc * np.sqrt(2 * NB), 1)] = -(lam * np.log(lam)).sum()
    print(f"      t/τ_A = {t_*gc*np.sqrt(2*NB):.1f}: coherencia {r:.3e} ; entropía del modo = {_ent[round(t_*gc*np.sqrt(2*NB),1)]:.4f} (log 2 = {np.log(2):.4f})")
record("PG3", "N", "en el par mutuo, un modo del menor llega al estado máximamente mezclado: entropía 0.625 en τ_A y log 2 en 2τ_A",
       abs(_ent[1.0] - 0.625) < 0.002 and abs(_ent[2.0] - np.log(2)) < 1e-3)
print(f"\n      número abierto: log_φ(M_Pl/M) = {np.log(1.2209e19/0.31384)/np.log(phi):.3f} ; log_φ(M_PCF/√2) = {np.log(M_PCF/np.sqrt(2))/np.log(phi):.3f} ; suma = 101.78")

c_gap = 2 * np.sqrt(2) * np.pi ** 2.5 / np.sqrt(M_PCF)
sg = np.linspace(0, 40, 9)
ratio_gap = (2 * np.pi ** 1.5 / np.sqrt(M_PCF) * phi ** (-sg / 2)) / (np.sqrt(2) * phi ** (-sg / 2) / (2 * np.pi))
record("PG4", "P/N", f"gap de color / T_GH = 2√2 π^(5/2)/(q√M_PCF) = {c_gap:.4f}/q en todo nivel (CW6: σ_tension·S = 4π⁴/(q²M_PCF))",
       np.allclose(ratio_gap, c_gap))

# --- Discusión: las dos cuentas de la masa
M_kg = M_eV * eV / cl ** 2
m_cross = mP ** 2 / (4 * np.pi * M_kg)           # m/M = 4πGm²/(ħc)
print(f"\n      cuenta lineal N = m/M ; cuenta por área S_BH = 4πGm²/ħc ; coinciden en m× = m_P²/(4πM) = {m_cross:.3e} kg")
for name, mass in [("sílice 1 μm", mlump), ("sílice 1.01 g", 1.013e-3), ("Tierra", 5.972e24)]:
    print(f"      {name}: N = {mass/M_kg:.3e} ; S_BH = {4*np.pi*Gn*mass**2/(hbar*cl):.3e} ; N/S_BH = m×/m = {m_cross/mass:.3e}")
_r1 = (mlump / M_kg) / (4 * np.pi * Gn * mlump ** 2 / (hbar * cl))
record("D1", "N", f"las dos cuentas de la masa coinciden en m× = m_P²/(4πM) = {m_cross:.2e} kg; debajo, la lineal es mayor por m×/m",
       abs(m_cross / 6.74e10 - 1) < 0.01 and abs(_r1 / (m_cross / mlump) - 1) < 1e-9 and abs(_r1 / 7.3e24 - 1) < 0.01)
# pendientes del tiempo con cada cuenta (R fijo y densidad fija)
ms = np.logspace(-15, -3, 20)
for lab, Sm in [("lineal", ms / M_kg), ("área", 4 * np.pi * Gn * ms ** 2 / (hbar * cl))]:
    print(f"      τ ∝ 1/S con la cuenta {lab}: pendiente en m = {np.polyfit(np.log(ms), np.log(1/Sm), 1)[0]:.3f}")

# --- Discusión: la saturación en la coordenada del anillo y la fase de la dilatación del tiempo
import sympy as _sp
_z = _sp.symbols('z', positive=True)
ok_sat = _sp.solve(_sp.Eq(2 * _sp.pi * _z ** 2, _sp.pi * _z), _z) == [_sp.Rational(1, 2)]
s_sat = -np.log(2) / np.log(phi)
z_sat, rho_sat = phi ** s_sat, phi ** (s_sat / 2) / np.sqrt(2)
print(f"\n      saturación: 2πz² ≥ πz ⇔ z ≥ ½ ; en σ_sat = {s_sat:.4f}: anillo z = {z_sat:.4f}, parche ϱ = {rho_sat:.4f}")
record("D2", "P", "2πz² ≥ πz ⇔ z ≥ ½, y en σ_sat el radio del anillo z = φ^σ coincide con el del parche ϱ = φ^(σ/2)/√2 = ½",
       ok_sat and abs(z_sat - 0.5) < 1e-12 and abs(rho_sat - 0.5) < 1e-12)
_m, _g, _t, _c, _hb, _E, _z1, _z2 = _sp.symbols('m g t c hbar E z1 z2', positive=True)
_clock = lambda zz: (_m / _hb) * (_g ** 2 * _t ** 3 / 6 + _g * _t * zz)          # fase del reloj de la masa (Prop. 1)
_rel = _sp.simplify((_clock(_z1) - _clock(_z2)).subs(_m, _E / _c ** 2))           # m c² → E_int
record("D3", "S", "la fase relativa de la dilatación del tiempo, E_int·g·Δx·t/(ħc²), es el término gtz del reloj de la masa con E_int en lugar de mc²",
       _sp.simplify(_rel - _E * _g * (_z1 - _z2) * _t / (_hb * _c ** 2)) == 0)

# --- Revisión contra CW6 y dS: la carga q y la masa de coincidencia
q2 = 2 * np.pi                                     # cargas iguales en τ = i (CW6 self_dual_charges; dS, Imp. de la soldadura)
r_gap = 2 * np.sqrt(2) * np.pi ** 2.5 / (np.sqrt(q2) * np.sqrt(M_PCF))
higuchi = np.pi ** 3 / (q2 * M_PCF)                # razón de dS: Δ²/(2H²) = π³/(q² M_PCF) = 0.0727
r_from_higuchi = 2 * np.pi * np.sqrt(2 * higuchi)  # Δ/T_GH = 2π Δ/H
print(f"\n      q² = 2π: Δ_colour/T_GH = {r_gap:.4f} = 2π²/√M_PCF = {2*np.pi**2/np.sqrt(M_PCF):.4f} ; desde la razón de Higuchi de dS ({higuchi:.4f}): {r_from_higuchi:.4f}")
print(f"      E_G = (3/5)(√M_PCF/2π²) Δ_colour(σ_R) S(σ_m) = {0.6/r_gap:.4f} · Δ_colour(σ_R) S(σ_m)")
record("PG5", "P/N", "con q² = 2π la razón gap/temperatura es 2π²/√M_PCF = 2.397, la misma razón de Higuchi de dS leída con T_GH = H/2π",
       abs(r_gap - 2*np.pi**2/np.sqrt(M_PCF)) < 1e-12 and abs(r_gap - r_from_higuchi) < 1e-12 and abs(higuchi - 0.0727) < 5e-5)
ratio_cells = mP / M_kg
print(f"      m×/m_P = (M_Pl/M)/4π = {m_cross/mP:.4e} ; log_φ(M_Pl/M) = {np.log(ratio_cells)/np.log(phi):.3f}")
record("D4", "P/N", "la masa en que coinciden las dos cuentas es m× = m_P·(M_Pl/M)/4π: la fija el número de celdas abierto",
       abs(m_cross / mP - ratio_cells / (4 * np.pi)) < 1e-6 * m_cross / mP and abs(np.log(ratio_cells)/np.log(phi) - 93.737) < 2e-3)

# --- Sprint Penrose y la holografía: la cuenta del bulto no excede la de un nivel (libertad funcional)
ok_h = True
for k in range(0, 13):
    bulk = sum(S(j) for j in range(0, k + 1))            # bits acumulados en los niveles 0..k
    ok_h &= abs(bulk - (S(k + 2) - S(1))) < 1e-9 * S(k + 2)
cum = np.cumsum([int(np.floor(S(j))) for j in range(0, 7)])
print(f"\n      Σ_(j≤k) S(j) = S(k+2) − S(1) para k = 0..12: {ok_h} ; modos acumulados 0..6: {list(cum)} (CW6: 3,8,16,29,50,84,140) ; S(8) − S(1) = {S(8)-S(1):.1f}")
record("H1", "P/N", "los bits de todos los niveles hasta k suman S(k+2) − S(1): el bulto bajo un nivel cabe en la cuenta de área del nivel k+2",
       ok_h and list(cum) == [3, 8, 16, 29, 50, 84, 140])

# --- Sprint holografía, H3: la garganta cumple la condición de convergencia del teorema de singularidades
import sympy as _sp2
_w, _t5, _x1, _x2, _x3 = _sp2.symbols('w t x1 x2 x3', real=True)
_A = -_w                                                     # garganta AdS5 de radio 1: ds² = dw² + e^{2A(w)}(−dt² + dx²), A' = −1
_coords = [_w, _t5, _x1, _x2, _x3]
_g = _sp2.diag(1, -_sp2.exp(2*_A), _sp2.exp(2*_A), _sp2.exp(2*_A), _sp2.exp(2*_A))
_gi = _g.inv()
def _Gam(a, b, c):
    return sum(_gi[a, d]*(_sp2.diff(_g[d, b], _coords[c]) + _sp2.diff(_g[d, c], _coords[b]) - _sp2.diff(_g[b, c], _coords[d])) for d in range(5))/2
_G = [[[_sp2.simplify(_Gam(a, b, c)) for c in range(5)] for b in range(5)] for a in range(5)]
def _Ric(b, c):
    return _sp2.simplify(sum(_sp2.diff(_G[a][b][c], _coords[a]) - _sp2.diff(_G[a][b][a], _coords[c])
                             + sum(_G[a][a][d]*_G[d][b][c] - _G[a][c][d]*_G[d][b][a] for d in range(5)) for a in range(5)))
_R = _sp2.Matrix(5, 5, lambda b, c: _Ric(b, c))
_einstein = _sp2.simplify(_R + 4*_g) == _sp2.zeros(5, 5)
_tvec = _sp2.Matrix([0, _sp2.exp(-_A), 0, 0, 0])            # unitario temporal: g(t,t) = −1
_kvec = _sp2.Matrix([0, _sp2.exp(-_A), _sp2.exp(-_A), 0, 0]) # nulo
_Rtt = _sp2.simplify((_tvec.T*_R*_tvec)[0]); _Rkk = _sp2.simplify((_kvec.T*_R*_kvec)[0])
print(f"\n      garganta: R_AB = −4 g_AB: {_einstein} ; R(t,t) = {_Rtt} (> 0: convergencia temporal) ; R(k,k) = {_Rkk}")
record("H2", "S", "la garganta (Λ₅ = −6, R_AB = −4g_AB) cumple la convergencia temporal, R(t,t) = 4 > 0: la premisa del teorema de singularidades que Penrose usa se cumple",
       _einstein and _Rtt == 4 and _Rkk == 0)

# --- Sprint: el umbral ½, el costo de Kiely y la redundancia del entorno (modelo de §3.4)
rng_u = np.random.default_rng(7)
# U1: la información de Fisher de dos ramas es máxima a pesos iguales; con F = 4 la cota de Cramér-Rao da σ = ½
p_ = np.linspace(0, 1, 100001); w4 = 4 * p_ * (1 - p_)
record("U1", "P/N", "4p(1−p) ≤ 1 con igualdad solo en p = ½ (Prop. 2); con F_max = 4, Var ≥ 1/4 = μ², desviación ½ = el módulo",
       abs(p_[np.argmax(w4)] - 0.5) < 1e-9 and abs(w4.max() - 1) < 1e-12 and abs(1/4 - 0.5**2) < 1e-15)
# U2: la información de Fisher de un fragmento (Kiely) es 4 veces la distinguibilidad del modelo: F_K = 4(1 − |r_K|²)
def rK(g, t): return np.prod(np.cos(2 * np.outer(t, g)), axis=1)
N_u = 400
gG = rng_u.normal(0, 1, N_u) / np.sqrt(N_u)
tD = 1 / np.sqrt(2 * np.sum(gG ** 2))
tt_u = np.linspace(0, 3 * tD, 301)
F_kiely = 4 * (1 - np.prod(np.cos(2 * np.outer(tt_u, gG[:200])) ** 2, axis=1))
record("U2", "P", "F_K = 4[1 − ∏cos²(2g_k t)] (Kiely et al.) = 4(1 − |r_K|²) con r_K de la ec. del modelo; tiende a F_max = 4",
       np.allclose(F_kiely, 4 * (1 - rK(gG[:200], tt_u) ** 2)) and F_kiely[-1] > 3.99)
# U3: el cruce τ_F = τ_D ocurre en f = ½ para cualquier distribución de acoplamientos
def t_cross(g, frac):
    k = int(round(frac * len(g))); gK = g[:k]
    target = 4 * (1 - np.exp(-1.0))
    ts = np.linspace(0, 4 * tD_g(g), 40001)
    F = 4 * (1 - np.prod(np.cos(2 * np.outer(ts, gK)) ** 2, axis=1))
    return ts[np.argmax(F >= target)]
def tD_g(g): return 1 / np.sqrt(2 * np.sum(g ** 2))
ok3 = True
for name, g in [("gaussiana", rng_u.normal(0, 1, N_u)), ("uniforme", rng_u.uniform(0.5, 1.5, N_u)), ("exponencial", rng_u.exponential(1, N_u))]:
    g = g / np.sqrt(N_u) * 0.3
    g = rng_u.permutation(g)
    tc = t_cross(g, 0.5) / tD_g(g)
    # f efectivo: fracción de Σg², no de número
    f_eff = np.sum(g[:N_u//2] ** 2) / np.sum(g ** 2)
    print(f"      {name}: t(f=½)/τ_D = {tc:.4f} ; predicción 1/√(2 f_eff) = {1/np.sqrt(2*f_eff):.4f}")
    ok3 &= abs(tc - 1 / np.sqrt(2 * f_eff)) < 0.005
record("U3", "N", "el fragmento que tiene la mitad del entorno adquiere el registro en τ_D, cualquiera que sea la distribución de acoplamientos", ok3)
# U4: redundancia: número máximo de fragmentos disjuntos (de igual peso en Σg²) que tienen el registro, R(t) = ⌊2(t/τ_D)²⌋.
#     Los tiempos se eligen lejos de los enteros de 2(t/τ_D)²: en un entero exacto el conteo oscila por fluctuaciones finitas.
g = rng_u.normal(0, 1, 4000) / np.sqrt(4000) * 0.3; tDg = tD_g(g); target = 4 * (1 - np.exp(-1.0))
def balanced(g, m):
    bins = [[] for _ in range(m)]; load = np.zeros(m)
    for x in sorted(g, key=lambda v: -v * v):
        i = int(np.argmin(load)); bins[i].append(x); load[i] += x * x
    return [np.array(b) for b in bins]
ok4 = True
for x in [1.05, 1.5, 2.1, 3.05]:
    t = x * tDg; best = 1
    for m in range(1, 40):
        if all(4 * (1 - np.prod(np.cos(2 * t * pk) ** 2)) >= target for pk in balanced(g, m)): best = m
    print(f"      t = {x}·τ_D: fragmentos disjuntos de igual peso con el registro = {best} ; ⌊2(t/τ_D)²⌋ = {int(np.floor(2*x*x))}")
    ok4 &= best == int(np.floor(2 * x * x))
record("U4", "P/N", "la redundancia del registro es R(t) = ⌊2(t/τ_D)²⌋ fragmentos disjuntos: el entorno lo tiene dos veces, en dos mitades, desde τ_D", ok4)
# U5: partición áurea: dos niveles consecutivos son fragmentos 1/φ y 1/φ² del nivel que los une
fa, fb = 1/phi, 1/phi**2
ta, tb = 1/np.sqrt(2*fa), 1/np.sqrt(2*fb)
print(f"      fracciones 1/φ = {fa:.4f}, 1/φ² = {fb:.4f}: τ_F/τ_D = {ta:.4f} y {tb:.4f} ; razón {tb/ta:.4f} = φ^(1/2) = {phi**0.5:.4f}")
record("U5", "P", "en la partición áurea solo el nivel mayor (1/φ > ½) tiene el registro en τ_D; la razón de tiempos es φ^(1/2), la ec. del par con d = 1",
       ta < 1 < tb and abs(tb/ta - phi**0.5) < 1e-12)


# ==============================================================================================
section("REVISIÓN: unidades de ΔS y temperatura por bit (Proposición 4, Imported statement 3)")
# ==============================================================================================
T_u = u_eV / M_PCF                                   # temperatura por bit en eV
print(f"      T = u/M_PCF = {T_u/1e3:.2f} keV ; M = M_PCF·u = {M_PCF*u_eV/1e6:.2f} MeV ; M·T/u² = {M_PCF*u_eV*T_u/u_eV**2:.6f}")
record("D5", "P/N", "la temperatura por bit T = u/M_PCF (68.18 keV) y la masa de un bit de materia M = M_PCF·u son distintas: M·T = u², M/T = M_PCF²",
       abs(T_u / 1e3 - 68.18) < 0.01 and abs(M_PCF * u_eV * T_u / u_eV ** 2 - 1) < 1e-12)
EG_eV = 1.2 * Gn * mlump ** 2 / 1e-6 / eV
dS_u = EG_eV / T_u
E_l_eV = hbar * cl / (np.sqrt(2) * lP) / eV
sig_ell = np.log(EG_eV / E_l_eV / eps0) / np.log(phi)
print(f"      esfera de 1 μm: ΔS = E_G/T = {dS_u:.3e} ; S(σ*_u) = {S(sig_ell + 101.78):.3e} ; σ*_u = {sig_ell+shift:.2f} ; con E_G en ℓ sería {M_PCF*EG_eV/E_l_eV:.2e}")
record("D6", "P/N", "ΔS = M_PCF E_G/u = E_G/T = S(σ* + 101.78): para la esfera de 1 μm, 6.2×10⁻¹⁹ bits y σ*_u = −89.5",
       abs(dS_u / S(sig_ell + shift) - 1) < 1e-9 and abs(dS_u / 6.2e-19 - 1) < 0.01 and abs(sig_ell + shift + 89.5) < 0.1)

# --- H3: la garganta tiene curvatura constante; su centro se alcanza con parámetro afín finito a distancia infinita
_w, _t, _y1, _y2, _y3 = sp.symbols('w t y1 y2 y3', real=True); _X = [_w, _t, _y1, _y2, _y3]; _n = 5
_g = sp.diag(1, -sp.exp(-2 * _w), sp.exp(-2 * _w), sp.exp(-2 * _w), sp.exp(-2 * _w))
_gi = sp.diag(*[1 / _g[i, i] for i in range(_n)])
_Gm = [[[sum(_gi[a, d] * (sp.diff(_g[d, b], _X[c]) + sp.diff(_g[d, c], _X[b]) - sp.diff(_g[b, c], _X[d])) for d in range(_n)) / 2
         for c in range(_n)] for b in range(_n)] for a in range(_n)]
def _Rlow(a, b, c, d):
    up = (sp.diff(_Gm[a][b][d], _X[c]) - sp.diff(_Gm[a][b][c], _X[d])
          + sum(_Gm[a][c][e] * _Gm[e][b][d] - _Gm[a][d][e] * _Gm[e][b][c] for e in range(_n)))
    return sp.simplify(_g[a, a] * up)
_const = all(sp.simplify(_Rlow(a, b, c, d) + (_g[a, c] * _g[b, d] - _g[a, d] * _g[b, c])) == 0
             for a in range(_n) for b in range(_n) for c in range(_n) for d in range(_n) if a < b and c < d)
_K = 2 * _n * (_n - 1)                                  # R_ABCD R^ABCD para curvatura −1 en n dimensiones
_lam = sp.integrate(sp.exp(-_w), (_w, 0, sp.oo))         # parámetro afín (por 1/E) hasta el centro
_dist = sp.integrate(1, (_w, 0, sp.oo))                  # distancia propia hasta el centro
print(f"\n      garganta: R_ABCD = −(g_AC g_BD − g_AD g_BC): {_const} ; Kretschmann = {_K} ; afín al centro = {_lam}/E ; distancia = {_dist}")
record("H3", "S", "la garganta tiene curvatura constante (Kretschmann 40); una geodésica nula radial llega al centro con parámetro afín 1/E, a distancia propia infinita",
       _const and _K == 40 and _lam == 1 and _dist == sp.oo)

# --- B1: desde qué nivel lleva el puente la razón de los relojes (Proposición 6)
_frac = {sg: np.log(Tb(sg + 1, sg)) / np.log(phi) for sg in (3, 6, 12, 20)}
_cross = np.log(M_PCF / np.pi) / np.log(phi)
print(f"\n      parte de la razón de relojes que lleva el puente entre niveles consecutivos: "
      + ", ".join(f"σ={k}: {v:.3f}" for k, v in _frac.items()) + f" ; cruce S(σ) = M_PCF en σ = {_cross:.2f}")
record("B1", "N", "el puente lleva la razón de los relojes desde S(σ) = M_PCF, σ = 6.39: 0.20 en σ = 3, 0.51 en 6, 0.95 en 12, 0.999 en 20",
       abs(_frac[3] - 0.20) < 0.005 and abs(_frac[6] - 0.51) < 0.01 and abs(_frac[12] - 0.95) < 0.005
       and _frac[20] > 0.998 and abs(_cross - 6.39) < 0.01 and abs(S(_cross) - M_PCF) < 1e-9)

# --- Cuatro dimensiones: Λ(0) = 3/G_N y |Λ5| = d(d−1)/2 coinciden solo en d = 4 con G_N = ½ (Imported statement 7)
_dims = [d for d in range(2, 30) if d * (d - 1) // 2 == 6]
print(f"\n      |Λ5| = d(d−1)/2 = 6 para d = {_dims} ; Λ(0) = 3/G_N = 6 para G_N = {3/6}")
record("D7", "P/N", "el parche del nivel 0, Λ(0) = 3/G_N = 6, y la garganta, |Λ5| = d(d−1)/2 = 6, coinciden solo en d = 4 con G_N = ½",
       _dims == [4] and abs(3 / 0.5 - 6) < 1e-15)

# --- N1: cifras del texto que solo se imprimían (tabla 1, §4.5, §4.6, §4.9)
_mS = 2200 * 4 / 3 * np.pi * 1e-18
_tw = np.pi * hbar / (1.2 * Gn * _mS ** 2 / 1e-6)                 # ramas muy separadas
_tc = np.pi * hbar / (0.7 * Gn * _mS ** 2 / 1e-6)                 # ramas en contacto
_lu = np.sqrt(2) * lP
_mn, _Rn = 1.6726e-27, 0.84e-15
_sm = zlev(2 * Gn * _mn / cl ** 2 / _lu); _sR = zlev(_Rn / _lu)
_snu = _sm - _sR / 2 + cst + shift                                 # nivel-reloj del nucleón leído en u
_RdS = lP * phi ** (583.789 / 2)
_TGHobs = hbar * cl / (2 * np.pi * kB * _RdS)
_d34, _d35 = 0.5 * np.exp(S(3) - S(4)), 0.5 * np.exp(S(3) - S(5))
print(f"\n      tiempo de vida 1 μm: contacto {_tc:.3f} s, muy separadas {_tw:.3f} s ; nucleón σ*_u = {_snu:.1f} ; "
      f"T_GH del horizonte del observador = {_TGHobs:.2e} K ; déficits de Page {_d34:.1e}, {_d35:.0e}")
record("N1", "N", "cifras del texto: 0.084 y 0.049 s (tabla 1), nucleón σ*_u = −168.0 (§4.5), T_GH = 2.2×10⁻³⁰ K (§4.9), déficits 1.3×10⁻⁴ y 2×10⁻¹⁰ (§4.6)",
       abs(_tc - 0.0835) < 0.0005 and abs(_tw - 0.049) < 0.001 and abs(_snu + 168.0) < 0.1
       and abs(_TGHobs / 2.2e-30 - 1) < 0.03 and abs(_d34 / 1.3e-4 - 1) < 0.04 and abs(_d35 / 2.2e-10 - 1) < 0.02)

# --- E1–E3: los dos marcos de Penrose como dos órbitas de un grupo (§4.1)
_tt, _xx, _HH, _DD = sp.symbols('t x H Delta', positive=True)
_r = sp.exp(_HH * _tt) * _xx
_ts = _tt - sp.log(1 - _HH ** 2 * _r ** 2) / (2 * _HH)
_sub = {_tt: _tt + _DD, _xx: sp.exp(-_HH * _DD) * _xx}
_e1 = sp.simplify(_r.subs(_sub, simultaneous=True) - _r) == 0 and sp.simplify(_ts.subs(_sub, simultaneous=True) - _ts - _DD) == 0
record("E1", "S", "en el corte plano del parche, la traslación del tiempo del observador geodésico es la dilatación t ↦ t+Δ, x ↦ e^(−HΔ)x: conserva el radio estático y avanza el tiempo estático en Δ", _e1)
_s, _rho, _R = sp.symbols('s rho R', positive=True)
_Xe = sp.Matrix([_rho * sp.sinh(_s / _rho), _rho * sp.cosh(_s / _rho), 0, 0, sp.sqrt(_R ** 2 - _rho ** 2)])
_eta = sp.diag(-1, 1, 1, 1, 1); _dot = lambda a, b: (a.T * _eta * b)[0]
_V = _Xe.diff(_s); _A = _V.diff(_s); _a4 = _A - _dot(_A, _Xe) * _Xe / _R ** 2
_a2 = sp.simplify(_dot(_a4, _a4))
_e2 = (sp.simplify(_dot(_V, _V) + 1) == 0 and sp.simplify(_dot(_Xe, _Xe) - _R ** 2) == 0
       and sp.simplify(_a2 - (1 / _rho ** 2 - 1 / _R ** 2)) == 0
       and sp.simplify((1 / _rho) ** 2 - (_a2 + 1 / _R ** 2)) == 0)
_t2, _r2 = sp.symbols('t r', positive=True)
_chi = sp.sqrt(1 - _r2 ** 2 / _R ** 2)
_Xs = sp.Matrix([_R * _chi * sp.sinh(_t2 / _R), _R * _chi * sp.cosh(_t2 / _R), _r2, 0, 0])
_B01 = sp.Matrix([[0, 1, 0, 0, 0], [1, 0, 0, 0, 0], [0] * 5, [0] * 5, [0] * 5])
_Us = _Xs.diff(_t2) / _chi; _As = _Us.diff(_t2) / _chi; _As4 = _As - _dot(_As, _Xs) * _Xs / _R ** 2
_a2s = sp.simplify(_dot(_As4, _As4))
_e2 = (_e2 and sp.simplify(_Xs.diff(_t2) - _B01 * _Xs / _R) == sp.zeros(5, 1)
       and sp.simplify(_dot(_Us, _Us) + 1) == 0
       and sp.simplify(_a2s - _r2 ** 2 / (_R ** 2 * (_R ** 2 - _r2 ** 2))) == 0
       and sp.simplify((1 / _R ** 2 + _a2s) - 1 / (_R * _chi) ** 2) == 0)
record("E2", "S", "la órbita de aceleración a es la del observador estático a radio r de un parche: órbita de su boost, tiempo propio χt, χ = √(1−r²/R²), ρ = Rχ, a² = r²/R²(R²−r²); 2πT = √(H²+a²) = H/χ [NPT96, DL97, TE30]", _e2)
_RdS2 = lP * phi ** (583.789 / 2); _Hobs = cl / _RdS2; _gE = 9.80665
_aH = _gE / (cl * _Hobs); _dsig = -np.log(1 + _aH ** 2) / np.log(phi)
_TU = hbar * _gE / (2 * np.pi * cl * kB); _TG = hbar * _Hobs / (2 * np.pi * kB)
print(f"\n      laboratorio en la Tierra al nivel del observador: a/H = {_aH:.2e} ; Δσ = {_dsig:.2f} ; T_Unruh = {_TU:.2e} K ; T_GH = {_TG:.2e} K")
_chiE = 1 / np.sqrt(1 + _aH ** 2); _dist = _RdS2 * np.arcsin(_chiE); _dsig_chi = 2 * np.log(_chiE) / np.log(phi)
print(f"      χ = {_chiE:.3e} ; Δσ = 2 log_φ χ = {_dsig_chi:.3f} ; distancia propia al horizonte R·arcsin χ = {_dist:.4e} m ; c²/g = {cl**2/_gE:.4e} m")
record("E3", "N", "órbita de la aceleración g en el parche del observador: a/H = 1.8×10¹⁰, χ = 5.6×10⁻¹¹, Δσ = −log_φ(1 + a²/H²) = 2 log_φ χ = −98.1, horizonte a c²/g = 9.2×10¹⁵ m, T_Unruh = 4.0×10⁻²⁰ K frente a 2.2×10⁻³⁰ K",
       abs(_aH / 1.77e10 - 1) < 0.01 and abs(_dsig + 98.1) < 0.05 and abs(_TU / 3.98e-20 - 1) < 0.01 and abs(_TG / 2.24e-30 - 1) < 0.01
       and abs(_chiE / 5.64e-11 - 1) < 0.01 and abs(_dsig_chi - _dsig) < 1e-9 and abs(_dist / (cl ** 2 / _gE) - 1) < 1e-6)

# --- E4: frecuencia positiva relativa a la órbita; periodicidad KMS (§4.1)
_aa, _ss, _tt4 = sp.symbols('a s tau', positive=True)
_X4 = lambda t: sp.Matrix([sp.sinh(_aa * t) / _aa, sp.cosh(_aa * t) / _aa])
_d4 = _X4(_tt4 + _ss) - _X4(_tt4)
_ok4a = sp.simplify((-_d4[0] ** 2 + _d4[1] ** 2 + 4 / _aa ** 2 * sp.sinh(_aa * _ss / 2) ** 2).rewrite(sp.exp)) == 0
_Y4 = lambda t: sp.Matrix([_rho * sp.sinh(t / _rho), _rho * sp.cosh(t / _rho), 0, 0, sp.sqrt(_R ** 2 - _rho ** 2)])
_dY4 = _Y4(_tt4 + _ss) - _Y4(_tt4)
_ok4b = sp.simplify((_dot(_dY4, _dY4) + 4 * _rho ** 2 * sp.sinh(_ss / (2 * _rho)) ** 2).rewrite(sp.exp)) == 0
_W4 = lambda x: 1 / sp.sinh(x / (2 * _rho)) ** 2
_ok4c = sp.simplify((_W4(-_ss - 2 * sp.pi * sp.I * _rho) - _W4(_ss)).rewrite(sp.exp)) == 0
record("E4", "S", "a lo largo de la órbita el intervalo es −4ρ² sinh²(s/2ρ) (Rindler con ρ = 1/g; de Sitter con ρ = Rχ) y la función de dos puntos es periódica en tiempo propio imaginario 2πρ: térmica a 1/2πρ [BD82]",
       _ok4a and _ok4b and _ok4c)

# --- E7: los dos términos de la fase (§4.1)
_g7, _T7, _c7 = sp.symbols('g T c', positive=True)
record("E7", "S", "∫₀ᵗ (gt′)²/2c² dt′ = g²t³/6c²: el término cúbico de la fase es la dilatación por la velocidad gt; el lineal, gz/c², el corrimiento entre alturas",
       sp.simplify(sp.integrate((_g7 * _T7) ** 2 / (2 * _c7 ** 2), (_T7, 0, _T7)) - _g7 ** 2 * _T7 ** 3 / (6 * _c7 ** 2)) == 0)

# --- E8: τ en los dos marcos (§4.2)
_lag = _gE ** 2 * 0.049 ** 3 / (6 * cl ** 2)
print(f"      g²τ³/6c² para τ = 0.049 s: {_lag:.3e} s")
record("E8", "N", "τ es un tiempo propio; laboratorio y marco que cae difieren en g²τ³/6c² = 2.1×10⁻²⁰ s para τ = 0.049 s", abs(_lag / 2.10e-20 - 1) < 0.01)

# --- E5: la energía de Penrose en temperaturas (§4.3, Proposición 6)
_G5, _h5, _c5, _k5, _Da = sp.symbols('G hbar c k_B Delta_a', positive=True)
_DT5 = _h5 * _Da / (2 * sp.pi * _c5 * _k5)
_id5 = sp.simplify(_Da ** 2 / (8 * sp.pi * _G5) - sp.pi * _c5 ** 2 * _k5 ** 2 / (2 * _G5 * _h5 ** 2) * _DT5 ** 2) == 0
_m5, _Rb5, _r5 = sp.symbols('m R_b r', positive=True)
_one5 = sp.simplify((sp.integrate((_G5 * _m5 * _r5 / _Rb5 ** 3) ** 2 * 4 * sp.pi * _r5 ** 2, (_r5, 0, _Rb5))
                     + sp.integrate((_G5 * _m5 / _r5 ** 2) ** 2 * 4 * sp.pi * _r5 ** 2, (_r5, _Rb5, sp.oo))) / (8 * sp.pi * _G5))
_ball5 = sp.simplify(_one5 - sp.Rational(3, 5) * _G5 * _m5 ** 2 / _Rb5) == 0 and sp.simplify(2 * _one5 - sp.Rational(6, 5) * _G5 * _m5 ** 2 / _Rb5) == 0
_unit5 = sp.simplify((sp.pi * _c5 ** 2 * _k5 ** 2 / (2 * _G5 * _h5 ** 2) * _DT5 ** 2).subs({_h5: 1, _c5: 1, _k5: 1, _G5: sp.Rational(1, 2)}) - sp.pi * (_Da / (2 * sp.pi)) ** 2) == 0
record("E5", "S", "E_G = (1/8πG)∫|a−a′|² = (πc²k_B²/2Għ²)∫|T−T′|² d³r con T = ħa/2πck_B; en ℓ, E_G = π∫|T−T′|²; cada rama de la bola aporta 3/5 Gm²/R, las ramas separadas 6/5 Gm²/R",
       _id5 and _ball5 and _unit5)

# --- E6: los observadores estáticos de un parche comparten la simultaneidad (§5.3)
_th6 = sp.symbols('theta')
_g6 = sp.diag(-(1 - _r2 ** 2 / _R ** 2), 1 / (1 - _r2 ** 2 / _R ** 2), _r2 ** 2, _r2 ** 2 * sp.sin(_th6) ** 2)
_u6 = sp.Matrix([1 / _chi, 0, 0, 0])
_ok6 = all(sp.simplify((_u6.T * _g6 * e)[0]) == 0 for e in [sp.Matrix([0, 1, 0, 0]), sp.Matrix([0, 0, 1, 0]), sp.Matrix([0, 0, 0, 1])]) and sp.simplify((_u6.T * _g6 * _u6)[0] + 1) == 0
record("E6", "S", "la cuadrivelocidad de todo observador estático es ortogonal a las hojas de tiempo estático constante: los observadores estáticos de un parche, a todo r, comparten la simultaneidad", _ok6)

# ==============================================================================================
section("RESUMEN")
# ==============================================================================================
n_ok = sum(r[3] == "verificado" for r in RESULTS)
n_reg = sum(r[3] == "registrado" for r in RESULTS)
fails = [r for r in RESULTS if r[3] == "FALLA"]
print(f"Resultados: {len(RESULTS)} ; verificados: {n_ok} ; registrados (lectura o literatura): {n_reg} ; fallas: {len(fails)}")
for r in fails:
    print("  FALLA:", r)

