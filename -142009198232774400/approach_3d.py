"""Scenario 2 approach in 3D (part one for the canon path): tilted orbits, the transit of Earth seen from Theia,
past close passes, and when the hit becomes certain.

Sun, proto-Earth and Theia as point masses, in 3D.
Bodies and contact A-002 to A-004, A-009, A-010; tilt A-013; lane A-024. The tilt enters as the angle BETA
that the contact velocity leans out of Earth's orbital plane; it gives the mutual
inclination printed below. Modeled, not published.

Run:  python3 -I approach_3d.py            (tables, transit, passes; needs: pip install rebound)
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


L_EM = 3.5e34                  # kg m^2 s^-1
L_TARGET, OBL_TARGET = 1.8, 70.0   # A-023: Cuk et al. 2016 main run


def spin_budget():
    """Pre-impact spin that leaves L_TARGET at OBL_TARGET after the hit (slowest such spin).
    Spin angular momentum calibrated as in synestia_check.py."""
    st = contact()
    r, v = (st[2][0] - st[1][0]) * 1e3, (st[2][1] - st[1][1]) * 1e3
    mu = GM[1] * GM[2] / (GM[1] + GM[2]) / A.GM_E * 5.972e24
    l_hit = mu * np.cross(r, v) / L_EM
    z = np.array([0.0, 0.0, 1.0])
    h = l_hit - (l_hit @ z) * z
    h /= np.linalg.norm(h)
    o = math.radians(OBL_TARGET)
    total = L_TARGET * (math.sin(o) * h + math.cos(o) * z)
    spin = total - l_hit
    day = 2.7 * (A.M_PE / 1.05) ** 1.54 * 2.4 / np.linalg.norm(spin)
    return dict(axis=spin / np.linalg.norm(spin), day=day, pre_obl=angle(spin, z),
                L=np.linalg.norm(total), post_obl=angle(total, z), hit=np.linalg.norm(l_hit))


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


def sample(times):
    """States (Sun, Earth, Theia positions and velocities) at the given times (s, <= 0)."""
    s = make_sim(contact())
    out = {}
    for t in sorted(set(times), reverse=True):
        if t < 0:
            s.integrate(t, exact_finish_time=1)
        out[t] = [(np.array(q.xyz), np.array(q.vxyz)) for q in s.particles]
    return out


def view3(obs, tgt, sun, r_tgt, albedo):
    """Elongation (deg, + east of the Sun), latitude off the ecliptic (deg), size (deg), mag, lit."""
    to_t, to_s = tgt - obs, sun - obs
    d = np.linalg.norm(to_t)
    el = angle(to_s, to_t)
    if np.cross(to_s, to_t)[2] < 0:
        el = -el
    lat = math.degrees(math.asin(to_t[2] / d))
    s_t, o_t = sun - tgt, obs - tgt
    alpha = math.radians(angle(s_t, o_t))
    rh = np.linalg.norm(s_t) / AU
    flux = albedo * (r_tgt / d) ** 2 * A.phase_lambert(alpha) / rh ** 2
    mag = A.M_SUN_MAG - 2.5 * math.log10(flux) if flux > 0 else float("nan")
    return el, lat, math.degrees(2 * math.atan(r_tgt / d)), mag, (1 + math.cos(alpha)) / 2


def tables():
    marks = [("1 yr", YEAR), ("6 mo", YEAR / 2), ("3 mo", YEAR / 4), ("1 mo", 30 * DAY),
             ("2 wk", 14 * DAY), ("1 wk", 7 * DAY), ("5 d", 5 * DAY), ("3 d", 3 * DAY),
             ("1 d", DAY), ("12 hr", 43200), ("6 hr", 21600), ("2 hr", 7200),
             ("1 hr", 3600), ("10 min", 600), ("1 min", 60), ("0", 0.0)]
    monthly = [(f"{m} mo", m * YEAR / 12) for m in range(12, 0, -1)]
    monthly += [("3 wk", 21 * DAY), ("2 wk", 14 * DAY), ("1 wk", 7 * DAY), ("3 d", 3 * DAY),
                ("2 d", 2 * DAY), ("1 d", DAY), ("6 hr", 21600), ("1 hr", 3600),
                ("30 min", 1800), ("10 min", 600), ("1 min", 60)]
    grid_year = [-k * DAY / 4 for k in range(0, 365 * 4 + 1)]
    grid_fine = [-k * 60.0 for k in range(0, 40 * 24 * 60 + 1)]
    st = sample([-dt for _, dt in marks + monthly] + grid_year + grid_fine)
    P = lambda t: [x[0] for x in st[t]]
    V = lambda t: [x[1] for x in st[t]]
    sim = make_sim(st[-YEAR])
    for name, i in (("Proto-Earth", 1), ("Theia", 2)):
        o = sim.particles[i].orbit(primary=sim.particles[0])
        print(f"{name} one year out: a = {o.a / AU:.3f} AU, e = {o.e:.3f}, year = {o.P / DAY:.0f} d")
    print(f"Mutual inclination one year out: {mutual_inc(sim):.2f} deg")
    print(f"Hill radius {HILL:,.0f} km; Roche limit 18,500 km")
    dist = {t: np.linalg.norm(P(t)[2] - P(t)[1]) for t in grid_fine}
    for label, target in (("Hill entry", HILL), ("Moon distance", A.MOON_D), ("Roche", 18500.0)):
        t = max(t for t in grid_fine if dist[t] > target)
        print(f"  {label}: {-t / 3600:.2f} hr ({-t / DAY:.2f} d) before contact")
    print("\nClosing distance and tides")
    print("  before | distance km | rel km/s | Theia from Earth | Earth from Theia | tide Earth | tide Theia")
    for label, dt in marks:
        p, v = P(-dt), V(-dt)
        d = np.linalg.norm(p[2] - p[1])
        f = lambda x: f"{x * 60:.1f}'" if x < 1 else f"{x:.1f} deg"
        print(f"  {label:6s} | {d:13,.0f} | {np.linalg.norm(v[2] - v[1]):5.2f} | "
              f"{f(math.degrees(2 * math.atan(A.R_TH / d))):>8s} | {f(math.degrees(2 * math.atan(A.R_PE / d))):>8s} | "
              f"{A.tide_on_earth(d):10.3g} | {A.tide_on_theia(d):10.3g}")
    print("\nTheia from Earth || Earth from Theia: elong (+E), lat, size, mag, lit")
    for label, dt in monthly:
        S, E, T = P(-dt)
        te = view3(E, T, S, A.R_TH, A.ALB_TH)
        ee = view3(T, E, S, A.R_PE, A.ALB_PE)
        f = lambda x: f"{x * 60:.1f}'" if x < 1 else f"{x:.1f} deg"
        print(f"  {label:6s} | {te[0]:7.1f} {te[1]:5.1f} {f(te[2]):>8s} {te[3]:6.1f} {te[4]:4.0%} || "
              f"{ee[0]:7.1f} {ee[1]:5.1f} {f(ee[2]):>8s} {ee[3]:6.1f} {ee[4]:4.0%}")
    opp = max(grid_year, key=lambda t: abs(view3(P(t)[1], P(t)[2], P(t)[0], A.R_TH, A.ALB_TH)[0]))
    o = view3(P(opp)[1], P(opp)[2], P(opp)[0], A.R_TH, A.ALB_TH)
    print(f"\nOpposition: {o[0]:.1f} deg from the Sun, {-opp / DAY:.0f} d out, mag {o[3]:.1f}")
    late = [t for t in grid_fine if t <= -DAY / 24]
    mn = min(late, key=lambda t: abs(view3(P(t)[1], P(t)[2], P(t)[0], A.R_TH, A.ALB_TH)[0]))
    print(f"Smallest elongation in the last 40 d (before the last hour): "
          f"{abs(view3(P(mn)[1], P(mn)[2], P(mn)[0], A.R_TH, A.ALB_TH)[0]):.1f} deg at {-mn / DAY:.1f} d")
    first = lambda fn: -max(t for t in grid_year + grid_fine if fn(t)) if any(fn(t) for t in grid_year + grid_fine) else None
    dd = lambda t: np.linalg.norm(P(t)[2] - P(t)[1])
    tm = min(t for t in grid_year + grid_fine if math.degrees(2 * math.atan(A.R_TH / dd(t))) >= 31 / 60)
    te_ = min(t for t in grid_year + grid_fine if A.tide_on_earth(dd(t)) >= 1)
    tt_ = min(t for t in grid_year + grid_fine if A.tide_on_theia(dd(t)) >= 1)
    print(f"Theia wider than the full Moon: {-tm / DAY:.1f} d out; tide on Earth = today's lunar: "
          f"{-te_ / DAY:.1f} d; on Theia: {-tt_ / DAY:.1f} d")
    S, E, T = P(0.0)
    sp = spin_budget()
    u = sp["axis"]
    proj = lambda x: x - (x @ u) * u
    to_sun, to_hit = proj(S - E), proj(T - E)
    ha = angle(to_sun, to_hit) * (1 if np.cross(to_sun, to_hit) @ u > 0 else -1)
    lat = 90 - angle(u, T - E)
    print(f"Pre-impact spin (A-004): {sp['day']:.2f} h day, axis {sp['pre_obl']:.0f} deg from the orbit normal. "
          f"Contact at latitude {lat:+.0f}, {ha:+.0f} deg from the Sun -> local time {12 + ha / 15:.1f} h")
    print(f"After impact: total {sp['L']:.2f} L_EM, obliquity {sp['post_obl']:.0f} deg (A-023)")
    ecl = 0
    for t in grid_fine[: 4 * 60]:
        S, E, T = P(t)
        if angle(T - E, S - E) < math.degrees(math.asin(min(1, A.R_TH / np.linalg.norm(T - E)))) - \
                math.degrees(math.asin(A.R_SUN / np.linalg.norm(S - E))):
            ecl += 1
    print(f"Minutes the Sun is fully hidden by Theia from Earth's centre, last 4 hr: {ecl}")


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
    tables()
    print()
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
