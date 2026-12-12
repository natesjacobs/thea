# Last hours 1

The final eight hours, seen from each impact site. Not canon. One spin scenario, picked to make the sky concrete.

Trajectory from `approach_run.py` (see `last-years-approach-1.md`). Spin added per A-017 and A-018 in `assumptions.md`. Reproduce with `python3 -I last_hours_run.py`.

## The scenario

- **Proto-Earth (A-017).** Day of 6 hr. Axis 120° from the orbit normal, so the spin partly cancels the impact's angular momentum, as A-004 requires. Partly retrograde. The impact site sits on the equator.
- **Theia (A-018).** Day of 10 hr. Prograde, axis upright. No constraint picks these values.
- **Observers.** One at each contact point. Altitude is degrees above the horizon. Sizes are as seen from the surface, not from the centre.
- **Clock.** Local solar time, scaled to a 24-hour dial. Noon is noon, midnight is midnight. Real hours are shorter: one proto-Earth "hour" is 15 minutes, one Theia "hour" is 25 minutes.

## Morning, not evening

`last-years-approach-1.md` calls Theia an evening object and puts the impact at 5 p.m. That assumes prograde spin with the axis upright. A-004 needs a partly retrograde spin. Under A-017 the sky runs the other way. Theia, east of the Sun, rises before it. The impact lands at about 8 a.m.

Other spin choices move the clock. The day-or-night answer below holds only for A-017 and A-018.

## Earth's impact site

The site sees more than one full day in the last eight hours. The Sun's noon altitude here is only 33°. The axis tilt puts the Sun far to the south.

| Before impact | Clock | Sun | Theia | Theia's size | What the site sees |
|---|---|---|---|---|---|
| 8:00 | midnight | down | down | 3° | Night. Theia is below the horizon with the Sun |
| 7:00 | 4 a.m. | 17° below | 11° below, SE | 3° | Pre-dawn. Theia rises first, ahead of the Sun |
| 6:00 | 8 a.m. | 15° up, SE | 26° up, SE | 4° | Morning. A thin crescent, two fingers wide, above the Sun |
| 5:00 | noon | 33° up, S | 36° up, S | 4½° | Midday. The crescent rides just above the Sun |
| 4:00 | 4 p.m. | 17° up, SW | setting, SW | 5° | Theia sets before the Sun |
| 3:30 | 6 p.m. | setting | 20° below | 5½° | Sunset. Theia already gone |
| 3:00 to 1:30 | 8 p.m. to 2 a.m. | down | down | 6° to 9° | Night. Theia never shows. Only the tides and the shaking say it is there |
| 1:00 | 4 a.m. | 17° below | 7° below, SE | 13° | Pre-dawn. The eastern sky brightens. Theia is just under the horizon |
| 0:45 | 5 a.m. | 9° below | 6° up, SE | 16° | **Theia rises.** A crescent wider than a spread hand, lit on the side toward the dawn |
| 0:30 | 6 a.m. | at the horizon | 21° up, SE | 22° | Sunrise. The crescent stands above the rising Sun |
| 0:15 | 7 a.m. | 7° up | 40° up | 37° | It fills a fifth of the sky. Visibly growing |
| 0:10 | 7 a.m. | 10° up | 50° up | 49° | A quarter of the sky. Climbing toward the zenith |
| 0:05 | 7:30 a.m. | 12° up | 63° up | 74° | Over a third of the sky |
| 0:01 | 8 a.m. | 14° up | 82° up | 126° | Nearly overhead. Most of the sky is Theia |
| 0:00 | 8 a.m. | 15° up, SE | overhead | horizon to horizon | Contact. Low morning Sun under the edge |

- **The last sight is a dawn.** For the site's people, if there were any, Theia rose with the Sun forty-five minutes before the end.
- **The crescent faced the Sun.** The lit edge pointed down toward the dawn. The rest of the disk glowed dimly, lit by earthshine. From the 30% crescent at the end, most of what hung overhead was the night side.
- **Theia climbs fast.** Two motions add. The site spins toward it, and Theia swings across the sky as it falls in.

## Theia's impact site

| Before impact | Clock | Sun | Earth | Earth's size | What the site sees |
|---|---|---|---|---|---|
| 8:00 | 10 a.m. | 57° up, E | down | 5° | Morning. Earth below the horizon |
| 7:00 | noon | overhead | down | 6° | Midday |
| 5:00 | 5 p.m. | 15° up, W | down | 7° | Late afternoon |
| 4:00 | 7:30 p.m. | 21° below | rising, E | 9° | **Earth rises after sunset.** Nearly full, a fist wide |
| 3:00 | 10 p.m. | down | 35° up, E | 11° | Night. Earth climbs, full |
| 2:00 | midnight | down | 67° up, E | 15° | High and bright. Bright enough to read by |
| 1:30 | 1:30 a.m. | down | 83° up | 19° | Near the zenith |
| 1:00 | 2:30 a.m. | down | 83° up, W | 26° | Past the zenith |
| 0:30 | 4 a.m. | 33° below | 73° up, W | 40° | Earth stalls in the sky. Spin and fall roughly cancel |
| 0:15 | 4:30 a.m. | 24° below | 73° up, W | 60° | A third of the sky. Gibbous, its lit side low toward the coming dawn |
| 0:05 | 5 a.m. | 18° below | 80° up | 97° | Over half the sky |
| 0:01 | 5 a.m. | 16° below | 87° up | 140° | Nearly the whole sky |
| 0:00 | 5 a.m. | 15° below, E | overhead | horizon to horizon | Contact. First grey of twilight in the east |

- **Theia's site died in the dark.** Its last night was lit by Earth, rising at dusk and swelling until it filled the sky.
- **Earth was gibbous, not full, at the end.** 92% lit an hour out, 63% at contact. The lit part faced the Sun, below the eastern horizon.
- **The two views mirror.** Earth's site saw a crescent rising with the dawn. Theia's site saw a gibbous Earth overhead in the hour before its dawn.

## Limits

- One plane for the orbits (A-013). The tilted axis is the only 3D element.
- Spin periods and axes are picks, not results (A-017, A-018). Other picks change the clock and the day-or-night answer, not the sizes.
- Point-mass trajectory. No tidal distortion of the shapes. Inside the Roche limit, the last ~23 min, Theia would be stretched toward Earth.
- Altitudes ignore refraction and any atmosphere.
