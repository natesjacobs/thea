"""Scenario 2 approach in 3D: tilted orbits, the transit of Earth seen from Theia,
past close passes, and when the hit becomes certain.

Sun, proto-Earth and Theia as point masses (A-013, but no longer one plane).
Scenario 2 bodies (A-022), lane and tilt (A-024). The tilt enters as the angle BETA
that the contact velocity leans out of Earth's orbital plane; it gives the mutual
inclination printed below. Modeled, not published.

Run:  python3 -I approach_3d.py            (needs: pip install rebound)
      python3 -I approach_3d.py certainty  (slow: ~10 min)
"""
import math
import os
import sys

import numpy as np
import rebound

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import approach_run as A

A.M_PE, A.R_PE, A.M_TH, A.R_TH, A.V_CONTACT, A.ANGLE = 0.707, 5802.0, 0.303, 4615.0, 9.17, 30.0
A.GM = np.array([A.GM_SUN, A.M_PE * A.GM_E, A.M_TH * A.GM_E])
GM, AU, DAY, YEAR = A.GM, A.AU, A.DAY, A.YEAR
R_SUM = A.R_PE + A.R_TH
HILL = AU * ((GM[1] + GM[2]) / (3 * GM[0])) ** (1 / 3)
PHI, BETA = 246.0, 30.0
EPOCHS, RUNS = [2, 5, 10, 20, 50, 100, 150, 200], 20
KICKS = {"10 km": 2e-8, "30 km": 5.4e-7, "100 km": 2e-5}   # km/s, as history_run.py
RNG = np.random.default_rng(1)


def contact(phi_deg=PHI, beta_deg=BETA):
    p, b, a = map(math.radians, (phi_deg, beta_deg, A.ANGLE))
    rh = np.array([math.cos(p), math.sin(p), 0.0])
    th = np.array([-math.sin(p), math.cos(p), 0.0])
    z = np.array([0.0, 0.0, 1.0])
    r_rel = R_SUM * rh
    v_rel = A.V_CONTACT * (-math.cos(a) * rh + math.sin(a) * (math.cos(b) * th + math.sin(b) * z))
    vc = math.sqrt(GM.sum() / AU)
    f1, f2 = GM[2] / (GM[1] + GM[2]), GM[1] / (GM[1] + GM[2])
    br, bv = np.array([AU, 0.0, 0.0]), np.array([0.0, vc, 0.0])
    pos = [np.zeros(3), br - f1 * r_rel, br + f2 * r_rel]
    vel = [np.zeros(3), bv - f1 * v_rel, bv + f2 * v_rel]
    cp = sum(GM[i] * pos[i] for i in range(3)) / GM.sum()
    cv = sum(GM[i] * vel[i] for i in range(3)) / GM.sum()
    return [(pos[i] - cp, vel[i] - cv) for i in range(3)]


def make_sim(state, t0=0.0):
    s = rebound.Simulation()
    s.G, s.integrator, s.t = 1.0, "ias15", t0
    for i, (p, v) in enumerate(state):
        s.add(m=GM[i], x=p[0], y=p[1], z=p[2], vx=v[0], vy=v[1], vz=v[2])
    return s


def xyz(s):
    return [np.array(q.xyz) for q in s.particles]


def sep(s):
    return math.dist(s.particles[1].xyz, s.particles[2].xyz)


def angle(u, v):
    return math.degrees(math.acos(np.clip(u @ v / (np.linalg.norm(u) * np.linalg.norm(v)), -1, 1)))


def mutual_inc(s):
    S = np.array(s.particles[0].xyz); Sv = np.array(s.particles[0].vxyz)
    h = [np.cross(np.array(s.particles[i].xyz) - S, np.array(s.particles[i].vxyz) - Sv) for i in (1, 2)]
    return angle(h[0], h[1])


def last_year():
    s = make_sim(contact())
    best, glare = (99.0, 0.0), 99.0
    for k in range(1, 365 * 4):
        t = -k * DAY / 4
        s.integrate(t, exact_finish_time=1)
        S, E, T = xyz(s)
        best = min(best, (angle(E - T, S - T), -t / DAY))
        if DAY < -t < 7 * DAY:
            glare = min(glare, angle(T - E, S - E))
    print(f"Lane {PHI} deg, tilt angle {BETA} deg -> mutual inclination one year out "
          f"{mutual_inc(s):.2f} deg")
    print(f"Earth passes {best[0]:.2f} deg from the Sun's centre, seen from Theia, "
          f"{best[1]:.0f} d before contact")
    print(f"Theia's smallest angle from the Sun, seen from Earth, last week: {glare:.1f} deg")
    s = make_sim(contact())
    s.integrate(-175 * DAY)
    rows = []
    for k in range(0, 15 * 24 * 6):
        t = -175 * DAY - k * 600.0
        s.integrate(t, exact_finish_time=1)
        S, E, T = xyz(s)
        rs = math.degrees(math.asin(A.R_SUN / np.linalg.norm(S - T)))
        re = math.degrees(math.asin(A.R_PE / np.linalg.norm(E - T)))
        rows.append((-t / DAY, angle(E - T, S - T), rs, re))
    r = np.array(rows)
    i = r[:, 1].argmin()
    full = r[r[:, 1] < r[:, 2] - r[:, 3]]
    print(f"Transit: Earth {2 * r[i, 3] * 60:.1f}' across, Sun {2 * r[i, 2] * 60:.1f}'; "
          f"centre line {r[i, 1] / r[i, 2]:.2f} Sun radii off centre; "
          f"fully on the disc {(full[:, 0].max() - full[:, 0].min()) * 24:.1f} hr")


def history(years):
    s = make_sim(contact())
    prev2 = prev1 = None
    passes, saves = [], {}
    for k in range(1, int(years * 365.25) + 1):
        t = -k * DAY
        s.integrate(t, exact_finish_time=1)
        d, yr = sep(s), -t / YEAR
        if int(yr) > 0 and int(yr) not in saves:
            saves[int(yr)] = [(np.array(q.xyz), np.array(q.vxyz)) for q in s.particles]
        if prev2 is not None and prev1 < prev2 and prev1 < d and k > 30:
            passes.append((yr, prev1, mutual_inc(s)))
        prev2, prev1 = prev1, d
    return passes, saves


def forward(state, t0, dv=0.0, dr=0.0):
    st = [(p.copy(), v.copy()) for p, v in state]
    if dr or dv:
        u, w = RNG.normal(size=3), RNG.normal(size=3)
        st[2] = (st[2][0] + dr * u / np.linalg.norm(u), st[2][1] + dv * w / np.linalg.norm(w))
    s = make_sim(st, t0)
    s.integrate(-40 * DAY)
    t = -40 * DAY
    while t < 40 * DAY:
        prev = s.copy()
        t += 600.0
        s.integrate(t, exact_finish_time=1)
        if sep(s) < R_SUM:
            s, t = prev, prev.t
            while sep(s) > R_SUM:
                t += 1.0
                s.integrate(t, exact_finish_time=1)
            a, b = s.particles[1], s.particles[2]
            r = np.array(b.xyz) - np.array(a.xyz)
            v = np.array(b.vxyz) - np.array(a.vxyz)
            return True, math.degrees(math.acos(abs(r @ v) / (np.linalg.norm(r) * np.linalg.norm(v))))
    return False, None


def main():
    last_year()
    passes, saves = history(1500)
    print(f"\nClose passes inside 2 mutual Hill radii ({HILL:,.0f} km), last 1,500 years")
    for yr, d, inc in passes:
        if d < 2 * HILL:
            print(f"  {yr:7.1f} yr  {d:12,.0f} km  {d / HILL:4.2f} Hill  mutual inc {inc:.2f} deg")
    if len(sys.argv) > 1 and sys.argv[1] == "certainty":
        print(f"\nCertainty test, {RUNS} runs per cell: share still hitting, 5-95% contact angle")
        print("  yr back | nominal | tracking 1 km, 1 mm/s | kick 10 km | kick 30 km | kick 100 km")
        for yr in EPOCHS:
            nom = forward(saves[yr], -yr * YEAR)
            cells = []
            for kw in [dict(dr=1.0, dv=1e-6)] + [dict(dv=v) for v in KICKS.values()]:
                res = [forward(saves[yr], -yr * YEAR, **kw) for _ in range(RUNS)]
                angs = [x[1] for x in res if x[0]]
                rng = f"{np.percentile(angs, 5):4.1f}-{np.percentile(angs, 95):4.1f}" if angs else "-"
                cells.append(f"{100 * len(angs) / RUNS:3.0f}% {rng}")
            print(f"  {yr:6d}  | {'%5.1f' % nom[1] if nom[0] else ' miss'}   | " + " | ".join(cells))


if __name__ == "__main__":
    main()
