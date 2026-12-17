"""Synestia check for impact scenario 2, the canon path (A-002, A-003, A-009, A-010, A-023).
Rows add target spin aligned with the hit. Scenario 2's spin is not aligned (A-004); its total is a vector sum, in approach_3d.py. Arithmetic, not an SPH run.

Slow approach (v_inf 2.6 km/s, A-011). Post-impact angular momentum = orbital +
target spin. Spin calibrated to 1.05 M_E at 2.4 hr = 2.7 L_EM (Carter et al. 2020).
Q_S = Q_R (1 + Mp/Mt)(1 - b) (Lock & Stewart 2017). Hit-and-run K as in
kl_calibration.py (A-006).

Run:  python3 -I synestia_check.py
"""
import math

G, ME, LEM, VINF = 6.674e-11, 5.972e24, 3.5e34, 2.6e3
R = lambda m: 6371e3 * m ** 0.27                     # rocky mass-radius, m


def l_spin(m, p_hr):
    return 0.0 if p_hr is None else 2.7 * (m / 1.05) ** 1.54 * (2.4 / p_hr)


def v_cr(g, th):
    f = min(max((g - 0.10) / 0.40, 0), 1)
    v30, v45 = 1.75 - 0.30 * f, 1.25 - 0.10 * f
    return v30 + (v45 - v30) * (th - 30) / 15


def case(f_theia, p_hr, th, m_tot=1.01):
    mp = f_theia * m_tot
    mt = m_tot - mp
    rt, rp = R(mt), R(mp)
    ve = math.sqrt(2 * G * m_tot * ME / (rt + rp))
    v = math.hypot(ve, VINF)
    b = math.sin(math.radians(th))
    mu = mt * mp / m_tot * ME
    l_orb = mu * v * b * (rt + rp) / LEM
    q_s = 0.5 * mu * v * v / (m_tot * ME) * (1 + mp / mt) * (1 - b)
    k = (v / ve) / v_cr(mp / mt, th)
    return v / 1e3, l_orb, l_orb + l_spin(mt, p_hr), q_s, k


def q_s_ref(mp, mt, v, b):
    mu = mp * mt / (mp + mt) * ME
    return 0.5 * mu * v * v / ((mp + mt) * ME) * (1 + mp / mt) * (1 - b)


print(f"Reference, sub-CoRoL (canonical, Lock et al. 2018): Q_S = {q_s_ref(0.13, 0.9, 9200, 0.75):.1e}")
print(f"Reference, super-CoRoL (half-Earth, Lock et al. 2018): Q_S = {q_s_ref(0.47, 0.57, 9700, 0.55):.1e}")
print("\nTheia  spin  angle |  v km/s  L_orb  L_tot     Q_S     K")
for f in (0.13, 0.20, 0.25, 0.30, 0.35):
    for p in (None, 4, 3):
        for th in (30, 45):
            v, lo, lt, qs, k = case(f, p, th)
            mark = "  <- scenario 2: the hit alone; spin per A-004 adds sideways, total 1.8 L_EM (approach_3d.py)" if (f, p, th) == (0.30, None, 30) else ""
            print(f"{f:5.2f} {str(p):>5} {th:5d}  | {v:6.2f}  {lo:5.2f}  {lt:5.2f}  {qs:7.1e}  {k:4.2f}{mark}")
