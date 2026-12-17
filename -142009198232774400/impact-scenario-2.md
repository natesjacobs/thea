# Impact scenario 2: synestia

The canon impact (A-021). Contact to the end of the spin drain. Earth becomes a synestia and the Moon condenses inside it. Values in `assumptions.md`. The approach is `last-years-approach-2.md`. The alternative is `impact-scenario-1.md`.

Heuristic: published structure and timescales from Lock et al. 2018, applied to this anchor's bodies. Not an SPH run. Reproduce the impact numbers with `python3 -I synestia_check.py`. Lines marked *estimate* are arithmetic here, not published.

## Why

Scenario 1 matches oxygen and iron because Theia started Earth-like (A-007). Tungsten does not fit as well. In a synestia, Earth and the Moon equilibrate in one body of rock vapor, so the isotopes match whatever Theia was made of (Lock et al. 2018).

## Inputs

- The approach is slow, ending near escape speed (A-011). That is the common case. The extra energy comes from a larger Theia and a fast-spinning Earth, not from speed.

| | Scenario 1 | Scenario 2 |
|---|---|---|
| Theia | 0.13 M⊕, 3,500 km | 0.30 M⊕, ~4,600 km. ~2.8 Mars masses (A-002, A-010) |
| Proto-Earth | 0.88 M⊕, spin opposing the hit | 0.71 M⊕, ~5,800 km. 2.9-hr day, backwards and tipped over (A-004, A-009) |
| After impact | ~1.0 L_EM | 1.8 L_EM, Earth tilted 70° (A-023) |
| Contact | 45°, 9.5 km/s | 30°, 9.2 km/s. Escape speed 8.8 km/s (A-003) |

## Tests

- **Angular momentum.** A substantial fraction of impacts leaving more than 1.7 L_EM are likely synestias (Canup et al. 2021 review). Here: 1.8 L_EM, just over. The hit carries 1.73; the old spin, mostly sideways to it, adds a little and tips the total over.
- **Heat.** Modified specific energy Q_S (Lock & Stewart 2017). Published reference cases: a canonical impact is sub-corotation-limit at 1.3 × 10⁶ J/kg; a half-Earth impact is super at 9.6 × 10⁶. Here: 6.3 × 10⁶. Past halfway. With angular momentum only just over 1.7, a synestia is *plausible, not certain.* Theia at 0.35 M⊕ would give 7.3 × 10⁶.
- **Merge, not hit-and-run.** K = 0.69 (A-006).
- **Spin drain.** 1.8 L_EM must fall to 1.0. Matches the Ćuk et al. 2016 main run. Contested; see below (A-023).
- Angle is the main lever on heat. At 45° the same bodies give Q_S 3.7 × 10⁶, too glancing. Faster spin adds angular momentum, not heat.
- Just below the line, Earth is a swollen, partly vaporized planet with a separate hot disk. The Moon still forms from the disk, over months to decades. Less mixing.

## The first hours

- **0.** Contact at 30°, 9.2 km/s, on the proto-Earth's equator at about 8 a.m. local time (`last-years-approach-2.md`). Theia is 9,200 km wide. Sweeping its own width takes ~17 min. *Estimate.*
- **Energy.** ~5 × 10³¹ J of motion becomes heat. *Estimate.* Shocks of tens to hundreds of GPa cross both bodies.
- **0–1 hr.** Theia flattens against Earth. Its core ploughs into Earth's mantle. Much of both mantles melts, and the outer layers vaporize.
- **Hours.** Theia's core sinks and joins Earth's. Almost none of it reaches orbit, which is why the Moon is short of iron.
- **Hours to days.** The mass settles into a new shape (Lock et al. 2018). Not a planet and a disk. One spinning body of rock vapor, liquid and melt.

## The synestia

Structure from Lock et al. 2018's examples. This anchor's bodies are similar in mass and spin, so the scale should carry. *Estimate.*

- **Inner region,** to ~8,500 km from the centre. Mostly molten rock. Turns together, like a planet.
- **Outer region,** to ~24,000 km, about 3.7 present Earth radii. Vapor that orbits rather than turns as one. No edge between planet and disk.
- **Midplane:** tens of bars of rock vapor, at the conditions where the Moon will grow.
- **Photosphere:** ~2,300 K, at 10⁻⁶ to 10⁻² bar. Set by where silicate vapor condenses.
- **Seen from outside:** a flattened, glowing, orange-white disk ~50,000 km across. No surface anywhere. *Estimate.*

It is far larger than the Roche limit (18,500 km). The Moon grows inside it.

## The Moon condenses

- **Cooling.** The photosphere radiates. Rock condenses at first at about a lunar mass per year (Lock et al. 2018).
- **Weeks.** A seed moonlet forms in the outer vapor, beyond the Roche limit. Within a short time it holds a few tenths of a lunar mass.
- **About a year.** The Moon grows by sweeping up condensate and smaller moonlets. Rock rain falls through the vapor.
- **Several to tens of years.** The synestia cools and contracts. Its edge falls inside the Moon's orbit. The Moon is left nearly fully grown, a few Earth radii out. *Distance not published for this case.*
- The Moon grew in hot, dense vapor. That is where it lost its zinc, potassium and other volatiles, and why its rock matches Earth's isotope for isotope.
- **After.** The remaining vapor condenses onto Earth. The synestia becomes a planet again: molten, spinning near breakup, ~2.5 hr a day, tilted 70°. The Moon orbits in Earth's tilted equator.

## The spin drain

The system holds 1.8 times today's angular momentum, and Earth is tilted 70°. It must lose ~45%. This anchor uses the high-obliquity path (Ćuk et al. 2016, 2021).

- **Close in.** Earth's bulge steers the Moon. Its orbit stays in Earth's tilted equator. Tides push it outward. In the main run this early stage lasts ~16 Myr (Ćuk et al. 2016).
- **The handover.** At ~17 Earth radii the Sun's pull on the orbit matches the bulge's. This is the Laplace-plane transition. With Earth tilted 70°, the handover is unstable. The orbit swings, stretches and tilts.
- **The drain.** While the orbit is unstable, tides brake Earth and the Sun takes the excess. Angular momentum passes to Earth's orbit round the Sun. Earth stands more upright.
- **The result.** In the main run: today's angular momentum, a low obliquity, and a Moon whose orbit is tilted ~5° to Earth's path, as it is now. Dynamics run to ~35 Myr.
- **The margins.** 65° and 75° behave alike. At 60° nothing goes unstable. At 80° the Moon falls back onto Earth.
- **Whether it works.** Contested. Tian & Wisdom 2020 argued a high-obliquity start cannot reach the present state. Ćuk et al. 2021 reply that it can, through a spin-orbit resonance late in the transition. Weakest step in the scenario.
- **Heat.** Slowing Earth from ~2.5 hr to ~5 hr releases ~2 × 10³¹ J. *Estimate.* Spread over tens of Myr, mostly in Earth.
- **Where it goes.** Earth's orbit widens by ~300 km. *Estimate.*
- **Alternative.** The evection quasi-resonance, at low obliquity (Rufu & Canup 2020). Not used.

## Limits

- The synestia's structure and timing are taken from published examples, not run for these bodies.
- The heat test is past halfway, not past the line. A near-miss gives a hot disk instead, with the same story in outline and less mixing.
- The spin drain is the open problem for every high-angular-momentum model.
- Recession after the drain is not yet modeled for this scenario.
