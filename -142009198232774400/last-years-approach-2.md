# Last year's approach 2

The canon approach (A-021). Scenario 2 bodies, orbits tilted. Values from A-002 to A-004 and A-009 to A-016 in `assumptions.md`. Scenario 1's planar approach is `last-years-approach-1.md`. Reproduce with `python3 -I approach_3d.py`.

Everything here is computed from published inputs, not published itself. Brightness assumes reflectivity 0.15 for Theia (rock) and 0.3 for Earth (cloud).

## The run

- Three bodies: the Sun, proto-Earth and Theia. Point masses, in 3D.
- Started at contact and integrated backward. Contact at 9.2 km/s, 30° (A-003), from 246° (A-024).
- Orbits one year out:

| | Proto-Earth | Theia |
|---|---|---|
| Semi-major axis | 0.983 AU | 1.049 AU |
| Eccentricity | 0.029 | 0.070 |
| Year | 356 days | 392 days |

- Theia's orbit is tilted 1.8° to Earth's (A-013). The two orbits meet only on one line through the Sun. Contact is on it.
- Conjunctions come every ~10 years (A-014). Most pass far apart in height.

## The closing distance

| Before impact | Distance | Relative speed | Theia's size from Earth |
|---|---|---|---|
| 1 yr | 94 million km (0.63 AU) | 15.8 km/s | 0.3′, a point |
| 6 mo | 19 million km (0.13 AU) | 3.7 km/s | 1.6′ |
| 3 mo | 20 million km | 2.3 km/s | 1.6′ |
| 1 mo | 7.2 million km | 2.9 km/s | 4.4′ |
| 2 wk | 3.4 million km | 2.7 km/s | 9.3′ |
| 1 wk | 1.8 million km | 2.7 km/s | 18′ |
| 5.9 d | 1.50 million km. Enters Earth's Hill sphere. From here it is falling | 2.7 km/s | 21′ |
| 3 d | 820,000 km | 2.8 km/s | 39′ |
| 30 hr | 384,000 km, today's Moon distance | — | ~1.4° |
| 1 d | 322,000 km | 3.1 km/s | 1.6° |
| 12 hr | 185,000 km | 3.3 km/s | 2.9° |
| 6 hr | 110,000 km | 3.8 km/s | 4.8° |
| 1 hr | 33,000 km | 5.6 km/s | 16° |
| 19 min | 18,500 km. Crosses the Roche limit | — | ~28° |
| 10 min | 14,900 km | 7.8 km/s | 34° |
| 1 min | 10,900 km | 9.0 km/s | 46° |
| 0 | contact | 9.2 km/s | horizon to horizon |

The relative speed a year out is mostly the two bodies being on opposite sides of a curve, not closing. The real approach is slow. Theia swings in to 0.13 AU at six months, out again, and back.

## Theia from Earth

Positions from Earth's centre. East of the Sun is evening; west is morning. Latitude is above (+) or below (−) the Sun's path.

| Before impact | Where | Size | Brightness | Lit |
|---|---|---|---|---|
| 12–10 mo | Morning sky, 74° to 87° west of the Sun | 0.3–0.4′, a point | mag −2.4 to −2.7, like Jupiter | 67 → 73% |
| 9–7 mo | Pre-dawn, swinging away from the Sun, 98° to 137° west | 0.5–1.0′ | mag −3 to −5 | 76 → 90% |
| 6 mo (182 d) | **Opposition.** Opposite the Sun. Up all night | 1.6′ | mag −6.4 | full |
| 5–3 mo | Evening sky, 130° then 82° east. Sliding south of the Sun's path | 1.6–1.7′ | mag −5 to −6 | 85 → 50% |
| 2–1 mo | Evening, 68° then 52° east, 17° to 20° south | 2.2 → 4.3′ | mag −5.4 to −6 | 36 → 21% |
| Last 3 wk | Evening, 46° to 34° east, ~21° south. A crescent, visible after sunset every night | 6′ → 39′ | mag −6.4 to −9.3 | 16 → 9% |
| 1.4 d | **Closest to the Sun, 33° east.** Still clear of the glare | ~1.2° | mag −10 | 8% |
| Last day | Pulls away east and north, 34° to 44° | 1.6° → 16° | mag −11 to −17 | 8 → 14% |
| Last hour | 44° to 65° east of the Sun, climbing to the Sun's path | 16° → 46° | mag −17 to −21 | 14 → 29% |

- **It never hid.** It stayed at least 33° from the Sun. For the last month it hung in the west after sunset, well south of the Sun's path. A thin crescent, larger each night. Visible in daylight for the last day.
- **The night side glowed.** It was lit by Earth, full and huge in Theia's sky. Strong earthshine. Its surface temperature is open (A-017). If Theia ran hot, its night side would glow red too.
- **No eclipse.** Theia never crossed the Sun as seen from Earth.
- **The impact was in the morning.** Contact was on the equator, 59° west of the noon line: about 8 a.m. local time, in hours of today's length. The day was 2.9 hours long, and Earth spun backwards, tipped over (A-004).
- **After impact, Earth is tilted 70°.** The hit and the old spin combine that way by choice, for the spin drain (A-023). Today it is 23.4°.
- A surface observer sees Theia shifted from these positions by up to ~10° an hour out, and more in the last minutes. *Estimate.*

## Earth from Theia

Earth was the inner planet. From Theia it behaved like Venus does for us.

| Before impact | Where | Size | Brightness | Lit |
|---|---|---|---|---|
| 12–8 mo | Evening star, 70° then 52° east of the Sun | 0.4–0.8′ | mag −3.5 to −3.8 | 64 → 31% |
| 7 mo | Sinking toward the Sun, 36° east | 1.3′ | mag −3.5 | 14% |
| 6 mo (182 d) | **Transit.** Crosses the Sun's face | 2.1′ | dark disc | 0% |
| 5–3 mo | Morning star, 45° then 90° west | 1.9–2.1′ | mag −5 to −6.7 | 18 → 57% |
| 2–1 mo | 107° then 126° west, 17° to 20° above the Sun's path | 2.7 → 5.4′ | mag −7.7 to −9.5 | 69 → 81% |
| Last 3 wk | High in the night sky, ~145° from the Sun | 8′ → 49′ | mag −10 to −15 | 85 → 92% |
| Last day | Night sky, then sinking west | 2.1° at 1 day, 20° at 1 hr, 58° at contact | mag −17 to −23 | 92 → 71% |

**The transit.** Earth crosses the Sun as seen from Theia, 182 days before contact.
- A black disc 2.1′ across on a Sun 29′ wide. About a fourteenth of its width.
- On the disc for 6 hours, crossing 0.43 Sun radii off centre.
- The same night, from Earth, Theia is at opposition, full and at its brightest of the year.
- Only possible because the alignment falls on the orbits' meeting line, half an orbit before contact (A-024).

## The final weeks

From the run. Tide is tidal acceleration over surface gravity, in units of today's Moon on today's Earth.

| Before impact | Theia from Earth | Earth from Theia | Tide on Earth | Tide on Theia |
|---|---|---|---|---|
| 2 wk | 9′ | 12′ | 0.04 | 0.10 |
| 1 wk | 18′ | 23′ | 0.27 | 0.74 |
| 5 d | 25′ | 31′ | 0.7 | 1.9 |
| 3 d | 39′ | 49′ | 2.7 | 7.4 |
| 1 d | 1.6° | 2.1° | 45 | 120 |
| 12 hr | 2.9° | 3.6° | 240 | 640 |
| 6 hr | 4.8° | 6.0° | 1,100 | 3,100 |
| 1 hr | 16° | 20° | 41,000 | 110,000 |

Thresholds, Theia from Earth:
- **Brighter than any star:** already a year out, mag −2.4.
- **Brighter than Venus:** ~7 months out, mag −5.
- **A disk:** ~1 month out, ~4′, a crescent 52° from the Sun.
- **Larger than the Moon:** 3.8 days out.
- **Growing while you watch:** the last ~2 hours.

**The last normal days.** Both bodies were in free fall. The only felt signal was tides. The proto-Earth probably had no moon.
- **Earth, ~4.4 days out.** Theia's tide matches today's lunar tide.
- 1 day out: ~45×. Metres to tens of metres in shallow basins, if there were oceans. *Estimate.*
- 12 hr out: ~240×. Solid ground flexing tens of metres a cycle. Quakes and eruptions likely rise. *Estimate.*
- Last hour: the bulge reaches kilometres.
- **Theia, ~6.3 days out.** It felt ~2.7× Earth's tidal stress throughout and broke from normal first.

## The decades before

Same contact state, integrated backward 1,500 years, then forward from earlier epochs with small errors.

**Close passes.** Conjunctions every ~10 years, but the tilt keeps most far apart in height. Inside two mutual Hill radii (3.0 million km), 14 passes in 1,500 years. Irregular.

**The last close pass.** 235 years before contact, at 1.1 million km (0.75 Hill radii). Nothing comes within 3 million km after it until the end.

**When the hit becomes certain.** Forward runs, 20 per cell. Theia known to 1 km and 1 mm/s.

| Years before | Still hits | Contact angle, 5–95% |
|---|---|---|
| 2 | 100% | 29.7–30.4° |
| 5 | 100% | 29.2–30.8° |
| 10 | 100% | 28.4–31.1° |
| 20 | 100% | 28.8–31.2° |
| 50 | 95% | 10.9–70.3° |
| 100 | 55% | 8.7–47.2° |
| 150 | 0% | — |
| 200 | 0% | — |

- No single pass locks it. With tilted orbits a hit needs both the meeting line and the timing to line up, so certainty builds slowly (A-015).
- Angle within ±1°: ~5 years out.

**Unseen planetesimal hits on Theia,** at ~10 km/s (A-016):
- 10 km: no effect.
- 30 km: all still hit from 50 years; 80% from 100.
- 100 km: certain only inside ~20 years. 2 years out, 24–37°. 10 years out, 8–62°.

**Merger.** At 30°, K ≈ 0.7: a merger (A-006). The wide angles reached from 50+ years out are outside A-006's 30–45° range.

**Limits.** Point masses. No other planets or planetesimals. One lane and one tilt. 20 runs per cell.
