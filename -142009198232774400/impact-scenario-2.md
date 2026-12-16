# Impact scenario 2: synestia

Alternative to `impact-scenario-1.md`. Earth becomes a synestia and the Moon condenses inside it. Values in `assumptions.md` (A-021 to A-025). Which scenario is canon is A-021. Reproduce with `python3 -I synestia_check.py`. Arithmetic, not an SPH run.

## Why

Scenario 1 matches oxygen and iron because Theia started Earth-like (A-007). Tungsten does not fit as well. In a synestia, Earth and the Moon equilibrate in one body of rock vapor, so the isotopes match whatever Theia was made of (Lock et al. 2018).

## Inputs

- The approach from part one stands: slow, ending near escape speed (A-011 to A-016). Fast hits are less common.
- The extra energy comes from a larger Theia and a faster-spinning Earth, not from speed (A-022).

| | Scenario 1 | Scenario 2 |
|---|---|---|
| Theia | 0.13 M⊕, 3,500 km | 0.30 M⊕, ~4,600 km. ~2.8 Mars masses |
| Proto-Earth | 0.88 M⊕, spin opposing the hit | 0.71 M⊕, ~5,800 km. 4-hr day, spin aligned with the hit |
| Contact | 45°, 9.5 km/s | 30°, ~9.2 km/s. Escape speed 8.8 km/s |

## Tests

- **Angular momentum.** A substantial fraction of impacts leaving more than 1.7 L_EM are likely synestias (Canup et al. 2021 review). Scenario 2: 2.6 L_EM.
- **Heat.** Modified specific energy Q_S (Lock & Stewart 2017). Published reference cases: a canonical impact is sub-corotation-limit at 1.3 × 10⁶ J/kg; a half-Earth impact is super at 9.6 × 10⁶. Scenario 2: 6.3 × 10⁶. Past halfway. *Likely, not certain.*
- **Merge, not hit-and-run.** K = 0.69 (A-006).
- **Spin drain.** 2.6 L_EM must fall to 1.0 through the evection resonance, ~60% removed. Published drains reach 2–3× depending on obliquity (Ćuk et al. 2016, 2021). Inside range.

## What follows

- Angle is the main lever on heat. At 45° the same bodies give Q_S 3.7 × 10⁶, too glancing. About a quarter of impacts come in at 30° or steeper.
- Faster spin adds angular momentum, not heat.
- Below the line, Earth is a swollen, partly vaporized planet with a separate hot disk. The Moon still forms from the disk over months to decades. Less mixing.
## Approach

In 3D, not one plane. Lane and tilt are A-024; horizon is A-025. Run `python3 -I approach_3d.py`. Part one's tables (`last-years-approach-1.md`) are scenario 1.

- **Tilt.** Theia's orbit is tilted 1.4–1.8° to Earth's, typical for late embryos with e ~0.07. The orbits meet only on one line through the Sun. Contact is on it.
- **Transit.** Six months out, Earth crosses the Sun as seen from Theia. A black disc 2.1' across on a Sun 29' wide, about a fourteenth of its width. Six hours on the disc, a little off centre. That night Theia is at opposition from Earth. The lane is set so the crossing falls on the meeting line, half an orbit before contact. Only there does it survive any realistic tilt.
- **Arrival.** Theia is never lost in the glare. In the last week it stands at least 33° from the Sun at dusk, a widening crescent, visible to the end.
- **Last days.** Hill entry ~5 d, Moon distance ~30 hr, Roche limit ~21 min. Theia ~1.3× wider than in scenario 1 at each step. Tides on Earth ~2.4×.
- **Past passes.** Orbits a 0.98 and 1.06 AU, conjunctions every ~9 years. Most are far apart in height. The last close pass is 235 years out at 1.1 million km. Nothing close after it until the end.
- **Certainty.** Not set by one pass. Known to 1 km and 1 mm/s, the hit holds in 95% of runs from 50 years, 70% from 100, 5% from 150. An unseen 100-km planetesimal hit undoes it beyond ~20 years. 20 runs per cell.

To build: the synestia's structure, the Moon condensing, the evection drain and its tidal heating.
