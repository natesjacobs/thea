# Impact scenario 2: synestia

Alternative to `impact-scenario-1.md`. Earth becomes a synestia and the Moon condenses inside it. Values in `assumptions.md` (A-021 to A-023). Which scenario is canon is A-021. Reproduce with `python3 -I synestia_check.py`. Arithmetic, not an SPH run.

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
- Part one's sky views and tides need rerunning for the larger Theia: ~1.3× wider, ~0.6 mag brighter, its tides on Earth ~2–3×.

To build: the synestia's structure, the Moon condensing, the evection drain and its tidal heating.
