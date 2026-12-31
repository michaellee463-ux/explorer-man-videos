"""Every number in the video, computed from sourced inputs (see facts.md)."""
YR = 365.25 * 86400; c = 299792.458; mi = 1.609344
print('--- the ball'); print('139 ft in 60 s =', round(139 / 60, 2), 'ft/s =', round(139 / 60 * 3600 / 5280, 2), 'mph')
print('--- light'); print('Moon, average 384,400 km:', round(384400 / c, 3), 's (range 363,300-405,500 km:', round(363300 / c, 2), '-', round(405500 / c, 2), 's)'); print('in 60 s:', round(60 * c / 1e6, 2), 'million km =', round(60 * c / mi / 1e6, 2), 'million miles =', round(60 * c / 384400, 1), 'Moon distances (', round(60 * c / 405500, 1), 'to', round(60 * c / 363300, 1), ')')
print('--- red blood cells'); print('2.0 million/s x 60 =', 2.0 * 60, 'million; 2.4 million/s x 60 =', 2.4 * 60, 'million')
print('--- neutrinos'); print('about 1e14/s x 60 = %.1e = 6,000 trillion; with 65e9 per cm2 per s x 6,000-8,000 cm2 = %.1e to %.1e per s -> %.1e to %.1e in 60 s' % (6e15, 65e9 * 6000, 65e9 * 8000, 65e9 * 6000 * 60, 65e9 * 8000 * 60)); print('low end: "tens of trillions" (DOE), 5e13 x 60 = %.1e = 3,000 trillion' % (5e13 * 60))
print('--- babies'); [print(f'{b} million a year ->', round(b * 1e6 / YR * 60, 1), 'a minute') for b in (132, 132.5)]
print('--- pulsar'); print('716.35 Hz x 60 =', round(716.35 * 60), 'turns; radius < 16 km -> width < 32 km =', round(32 / mi, 1), 'miles; drawn at 1 turn a second =', 716, 'times slower')
print('--- black hole'); E = 1.98841e30 / 5.9722e24; [print(f'{n}:', round(m * E / (YR / 60)), "Earths a minute") for n, m in (('335 Suns a year (2026)', 335), ('1 Sun a day (ESO 2024)', 365.25), ('280 a year', 280), ('490 a year', 490))]
print('--- supernovae'); print('30/s ->', 1800, '; 40/s ->', 2400, '; the live counter uses 35/s ->', 2100, '; extremes 1/s -> 60, 130/s ->', 7800)
print('--- the Sun'); J = 382.8e24 * 60; print('60 s x 3.828e26 W = %.3e J' % J); [print(f'world energy {e} EJ a year ->', round(J / (e * 1e18) / 1e6, 1), 'million years') for e in (600, 623, 655)]; print('mass turned into light and heat:', round(4.26e9 * 60 / 1e12, 3), 'x 10^12 kg = 256 million tonnes'); print('Sun / Earth width:', round(695700 / 6371, 1))
