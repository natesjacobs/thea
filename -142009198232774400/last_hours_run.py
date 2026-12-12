"""Last hours: the sky from each impact site, with both bodies spinning.

Uses the trajectory from approach_run.py (same contact state, same direction).
Adds spin per A-017 (proto-Earth) and A-018 (Theia). Observers stand at the
contact point on each body. Modeled, not published.

Run:  python3 -I last_hours_run.py
"""
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import approach_run as A  # noqa: E402

HR = 3600.0
DAY_PE = 6.0 * HR         # A-017
OBLIQ_PE = 120.0          # A-017: axis angle from the orbit normal, deg
DAY_TH = 10.0 * HR        # A-018, prograde, axis on the orbit normal
N = np.array([0.0, 0.0, 1.0])


def rot(v, axis, ang):
    """Rodrigues rotation of v about unit axis by ang (rad)."""
    return (v * math.cos(ang) + np.cross(axis, v) * math.sin(ang)
            + axis * (axis @ v) * (1 - math.cos(ang)))


def state(sol, t):
    q = A.unpack(sol, t)[0]
    return [np.array([p[0], p[1], 0.0]) for p in q]   # Sun, Earth, Theia


def sky(site_c, zen, axis, tgt):
    """Altitude, azimuth (deg from north toward east) of tgt seen from a surface site."""
    d = tgt - site_c
    d /= np.linalg.norm(d)
    east = np.cross(axis, zen)
    east /= np.linalg.norm(east)
    north = np.cross(zen, east)
    alt = math.degrees(math.asin(np.clip(d @ zen, -1, 1)))
    az = math.degrees(math.atan2(d @ east, d @ north)) % 360
    return alt, az


def solar_time(zen, axis, sun_dir, day_h):
    """Local solar time in the body's own hours (0-day_h) and in today's 24-hour clock."""
    p = zen - (zen @ axis) * axis
    s = sun_dir - (sun_dir @ axis) * axis
    ha = math.atan2(np.cross(s, p) @ axis, s @ p)   # + after noon
    frac = (0.5 + ha / (2 * math.pi)) % 1.0
    return frac * day_h, frac * 24.0


def compass(az):
    return ["N", "NE", "E", "SE", "S", "SW", "W", "NW"][int((az + 22.5) // 45) % 8]


def main():
    sol = A.run(A.PHI_CHOSEN)
    s0, e0, t0 = state(sol, 0.0)
    r_hat = (t0 - e0) / np.linalg.norm(t0 - e0)       # contact direction, Earth to Theia
    u = np.cross(N, r_hat)                              # in plane, 90 deg ahead of contact point
    ob = math.radians(OBLIQ_PE)
    ax_pe = math.sin(ob) * u + math.cos(ob) * N         # contact point sits on the equator
    ax_th = N.copy()
    w_pe, w_th = 2 * math.pi / DAY_PE, 2 * math.pi / DAY_TH

    print(f"A-017 proto-Earth: day {DAY_PE / HR:.0f} hr, axis {OBLIQ_PE:.0f} deg from orbit normal; "
          "impact site on the equator")
    print(f"A-018 Theia: day {DAY_TH / HR:.0f} hr, prograde, axis on orbit normal")
    print("Times are hours:minutes before contact. Alt/az from the impact site. "
          "Clock = local solar time on today's 24 h dial.")
    hdr = ("before | EARTH SITE: clock  sun alt/az     | Theia alt/az    size  || "
           "THEIA SITE: clock  sun alt/az     | Earth alt/az    size")
    print(hdr)
    times = [-x * HR for x in (8, 7, 6, 5, 4, 3.5, 3, 2.5, 2, 1.5, 1, 0.75, 0.5, 0.25)] + [-600, -300, -60, 0.0]
    for t in times:
        s, e, th = state(sol, t)
        # Earth site
        z_e = rot(r_hat, ax_pe, w_pe * t)
        c_e = e + A.R_PE * z_e
        sa, sz = sky(c_e, z_e, ax_pe, s)
        ta, tz = sky(c_e, z_e, ax_pe, th)
        _, clk_e = solar_time(z_e, ax_pe, (s - e) / np.linalg.norm(s - e), DAY_PE / HR)
        size_t = 2 * math.degrees(math.asin(min(1.0, A.R_TH / np.linalg.norm(th - c_e))))
        # Theia site
        z_t = rot(-r_hat, ax_th, w_th * t)
        c_t = th + A.R_TH * z_t
        sa2, sz2 = sky(c_t, z_t, ax_th, s)
        ea, ez = sky(c_t, z_t, ax_th, e)
        _, clk_t = solar_time(z_t, ax_th, (s - th) / np.linalg.norm(s - th), DAY_TH / HR)
        size_e = 2 * math.degrees(math.asin(min(1.0, A.R_PE / np.linalg.norm(e - c_t))))
        m = -t / 60
        lab = f"{int(m // 60)}:{int(m % 60):02d}"
        print(f"{lab:>6} | {clk_e:5.1f}h  {sa:6.1f} {compass(sz):>2} | {ta:6.1f} {compass(tz):>2} {size_t:6.1f} || "
              f"{clk_t:5.1f}h  {sa2:6.1f} {compass(sz2):>2} | {ea:6.1f} {compass(ez):>2} {size_e:6.1f}")


if __name__ == "__main__":
    main()
