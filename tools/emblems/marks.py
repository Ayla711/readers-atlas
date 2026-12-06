"""The landmark for each country or territory that had none (12-06), put together with kit.Scene.
One function a country; MARKS maps the code to it. LABELS says what is drawn (for the credits and the review)."""
import math
from kit import Scene

R = lambda x, y, w, d: [(x, y), (x + w, y), (x + w, y + d), (x, y + d)]


def wall(x0, y0, x1, y1, z0, z1):
    return ((x0, y0, z0), (x1, y1, z0), (x0, y0, z1))


def hills(s, y=160, pts=((-150, 0), (-70, 34), (-10, 12), (60, 44), (150, 8)), tone=0.12):
    s.face([(pts[0][0], y, 0)] + [(x, y, z) for x, z in pts] + [(pts[-1][0], y, 0)], kind="wash", tone=tone, two=True)


def shadow(s, *a, **k):   # shadows are now thrown by the pieces themselves (kit.Scene.render)
    pass


def bs():   # Bahamas: the Elbow Reef lighthouse at Hope Town
    s = Scene(seed=3)
    s.cyl(0, 0, 0, 78, 11, 7.2, n=16)
    for z0, z1 in ((14, 27), (41, 54), (66, 78)):
        s.cyl(0, 0, z0, z1, 11 - 3.8 * z0 / 78 + 0.15, 11 - 3.8 * z1 / 78 + 0.15, n=16, tone=0.16)
    s.cyl(0, 0, 78, 80.5, 10, 10, n=16); s.cyl(0, 0, 80.5, 90, 5.2, 5.2, n=12, tone=0.1); s.cyl(0, 0, 90, 97, 5.8, 0, n=12)
    s.box(-34, -6, 0, 20, 14, 10); s.gable(-34, -6, 10, 20, 14, 6, over=1)
    s.on(wall(-34, -6, -14, -6, 0, 10), [(0.15, 0.2, 0.32, 0.7), (0.6, 0.0, 0.78, 0.75)])
    s.on(wall(-2.2, -11.2, 2.2, -11.2, 0, 9), [(0, 0, 1, 1)])
    s.palm(26, -8, 0, 30, lean=-0.1); s.palm(36, 4, 0, 22, lean=0.14)
    s.ground(-50, 50, -22, 26); shadow(s, -8, -8, 14, 16)
    return s.render()


def sm():   # San Marino: the Guaita, the first tower, on Monte Titano
    s = Scene(seed=5, yaw=-30, pitch=9)
    s.rock(4, 8, -46, 50, 48, n=9, rough=0.25, flat=0.62, ry=30)
    s.prism([(-14, -8), (-2, -12), (10, -6), (8, 8), (-10, 10)], 2, 44)
    s.prism([(-15.5, -9), (-2, -13.5), (11.5, -7), (9, 9.5), (-11.5, 11.5)], 44, 49, tone=0.06)
    for a in range(10):
        t = 2 * math.pi * a / 10; s.box(-2 + 11 * math.cos(t) - 1.4, -1 + 9 * math.sin(t) - 1.4, 49, 2.8, 2.8, 3.2)
    s.prism([(-6, -4), (2, -5), (5, 2), (-3, 4)], 49, 56); s.prism([(-6, -4), (2, -5), (5, 2), (-3, 4)], 56, 64, top=0)
    s.box(8, -4, 2, 30, 5, 17); s.box(-44, 0, 2, 32, 5, 14)
    for k in range(6): s.box(9 + k * 5, -4, 19, 2.6, 5, 3)
    for k in range(6): s.box(-43 + k * 5.2, 0, 16, 2.6, 5, 3)
    s.box(34, -8, 2, 12, 12, 26); s.pyramid(33, -9, 28, 14, 14, 9)
    s.on(wall(34, -8, 46, -8, 2, 28), [(0.35, 0.62, 0.65, 0.86)])
    s.on(wall(-9, -10.3, 3, -13.6, 2, 44), [(0.4, 0.5, 0.62, 0.64), (0.4, 0.2, 0.62, 0.3)])
    return s.render(fit=(20, 36, 190, 236))


def mn():   # Mongolia: gers on the steppe
    s = Scene(seed=8, yaw=-24, pitch=10)
    def ger(cx, cy, r, h):
        s.cyl(cx, cy, 0, h, r, r, n=18); s.cyl(cx, cy, h, h * 1.62, r * 1.02, r * 0.16, n=18)
        s.cyl(cx, cy, h * 1.62, h * 1.7, r * 0.16, r * 0.16, n=10, tone=0.12)
        a = math.radians(-112); dx, dy = math.cos(a), math.sin(a); px, py = -dy, dx
        c = (cx + dx * r * 1.01, cy + dy * r * 1.01); w = r * 0.2
        s.face([(c[0] - px * w, c[1] - py * w, 0), (c[0] + px * w, c[1] + py * w, 0), (c[0] + px * w, c[1] + py * w, h * 0.86), (c[0] - px * w, c[1] - py * w, h * 0.86)], kind="detail", tone=0.3)
        for k in (0.33, 0.66): s.cyl(cx, cy, h * k, h * k + 0.9, r * 1.004, r * 1.004, n=18, tone=0.1)
    ger(0, 0, 30, 22); ger(60, 38, 22, 16)
    hills(s); s.ground(-60, 100, -40, 70); shadow(s, -24, -18, 30, 40, L=50)
    return s.render(fit=(22, 110, 192, 226))


def ec():   # Ecuador: Cotopaxi
    s = Scene(seed=11, yaw=-18, pitch=6)
    s.rock(0, 0, 0, 120, 96, n=15, rough=0.16, flat=0.07)
    s.rock(0, 0, 56, 52, 41, n=9, rough=0.3, flat=0.16, tone=-0.2, bias=40)     # the snow cap, left pale, with a ragged lower edge
    s.rock(-110, 60, 0, 60, 30, n=7, rough=0.3, kind="wash", tone=0.14); s.rock(120, 70, 0, 70, 36, n=7, rough=0.3, kind="wash", tone=0.12)
    s.ground(-170, 170, -110, 40, tone=0.1)
    return s.render(fit=(8, 96, 198, 226))


def gy():   # Guyana: Kaieteur Falls
    s = Scene(seed=13, yaw=-24, pitch=6)
    s.prism([(-80, 0), (-12, -4), (-9, 44), (-80, 54)], 0, 78); s.prism([(12, -4), (84, 6), (84, 56), (9, 44)], 0, 74)
    s.prism([(-12, 10), (12, 10), (9, 44), (-9, 44)], 0, 72, tone=0.22)                                      # the dark recess behind the fall
    s.face([(-6, 9.4, 73), (6, 9.4, 73), (10, 6, 6), (-10, 6, 6)], tone=-0.4, two=True, bias=30)             # the fall, left almost white
    for (x, y, z, r) in ((-50, 22, 78, 24), (-22, 30, 78, 14), (46, 26, 74, 28), (20, 34, 74, 12)): s.rock(x, y, z, r, 7, n=7, rough=0.4, flat=0.6, tone=0.12)   # forest on the rim
    for k, (x, r) in enumerate(((0, 16), (-14, 10), (14, 11))): s.rock(x, -8, -2, r, 10, n=8, rough=0.35, flat=0.5, kind="wash", tone=0.14)   # spray
    s.ground(-100, 100, -50, 6, tone=0.1)
    return s.render(fit=(14, 90, 196, 232))


def church(s, x, y, w, d, h, roof, tower=None, spire=None):
    s.box(x, y, 0, w, d, h); s.gable(x, y, h, w, d, roof, along="y", over=0.6)


def sr():   # Suriname: the wooden cathedral of Saint Peter and Paul, Paramaribo
    s = Scene(seed=17, yaw=-34, pitch=8)
    s.box(-13, 0, 0, 26, 60, 30); s.gable(-13, 0, 30, 26, 60, 14, along="y", over=0.6)
    for x in (-19, 9):
        s.box(x, -8, 0, 10, 10, 46); s.box(x + 1, -7, 46, 8, 8, 10, tone=0.06); s.pyramid(x - 0.5, -8.5, 56, 11, 11, 30)
        s.on(wall(x, -8, x + 10, -8, 0, 46), [(0.35, 0.5, 0.65, 0.72), (0.35, 0.8, 0.65, 0.94)])
    s.box(-9, -5, 0, 18, 5, 34); s.gable(-9, -5, 34, 18, 5, 9, along="y")
    s.arch_on(wall(-9, -5, 9, -5, 0, 34), 0.36, 0, 0.64, 0.42); s.arch_on(wall(-9, -5, 9, -5, 0, 34), 0.38, 0.56, 0.62, 0.86, tone=0.2)
    s.on(wall(13, 0, 13, 60, 0, 30), [(0.06 + 0.16 * k, 0.3, 0.14 + 0.16 * k, 0.78) for k in range(6)])
    s.ground(-40, 40, -24, 70); shadow(s, -19, -8, 32, 60, L=40)
    return s.render(fit=(30, 40, 184, 232))


def va():   # Vatican City: Saint Peter's
    s = Scene(seed=19, yaw=-22, pitch=8)
    s.box(-46, 0, 0, 92, 26, 30); s.box(-46, 0, 30, 92, 26, 7, tone=0.05)
    s.face([(-17, -0.3, 30), (17, -0.3, 30), (0, -0.3, 38)], kind="detail", tone=0.12)
    f = wall(-46, 0, 46, 0, 0, 30)
    s.on(f, [(0.045 + 0.105 * k, 0.5, 0.085 + 0.105 * k, 0.86) for k in range(9)]); s.arch_on(f, 0.46, 0, 0.54, 0.4)
    for k in (0.1, 0.24, 0.72, 0.86): s.arch_on(f, k, 0, k + 0.05, 0.32, tone=0.26)
    s.cyl(0, 44, 30, 54, 22, 22, n=18); s.dome(0, 44, 54, 23, h=27, n=18, rings=6)
    s.cyl(0, 44, 81, 90, 4.5, 4.5, n=10); s.cyl(0, 44, 90, 96, 4.8, 0, n=10)
    for a in range(9):
        t = math.radians(-170 + a * 20); s.on(((22.06 * math.cos(t) - 1.4 * math.sin(t), 44 + 22.06 * math.sin(t) + 1.4 * math.cos(t), 34), (22.06 * math.cos(t) + 1.4 * math.sin(t), 44 + 22.06 * math.sin(t) - 1.4 * math.cos(t), 34), (22.06 * math.cos(t) - 1.4 * math.sin(t), 44 + 22.06 * math.sin(t) + 1.4 * math.cos(t), 50)), [(0, 0, 1, 1)], tone=0.2)
    for x in (-34, 34): s.cyl(x, 26, 37, 44, 6, 6, n=10); s.dome(x, 26, 44, 6.3, h=7, n=10, rings=3)
    s.ground(-70, 70, -30, 60); shadow(s, -46, 0, 92, 26, L=50)
    return s.render(fit=(10, 70, 196, 230))


def cd():   # DR Congo: Nyiragongo
    s = Scene(seed=23, yaw=-16, pitch=7)
    s.rock(0, 0, 0, 110, 84, n=15, rough=0.16, flat=0.26)
    s.rock(0, 0, 80, 24, 5, n=9, rough=0.2, flat=0.7, tone=0.24)                         # the crater's dark mouth
    for k, (x, z, r) in enumerate(((2, 96, 12), (10, 112, 16), (24, 130, 20))): s.rock(x, 2, z - r * 0.5, r, r, n=8, rough=0.35, flat=0.5, kind="wash", tone=0.12 - 0.02 * k)   # smoke drifting off
    s.rock(-120, 50, 0, 70, 40, n=8, rough=0.25, kind="wash", tone=0.14)
    for k in range(7): s.rock(-90 + k * 30, -70 + (k % 3) * 8, 0, 14, 12 + (k % 2) * 5, n=6, rough=0.4, tone=0.12)   # forest at its foot
    s.ground(-160, 160, -100, 30)
    return s.render(fit=(8, 70, 198, 228))


def pa():   # Panama: the cathedral tower of Panama Viejo
    s = Scene(seed=29, yaw=-32, pitch=9)
    s.box(-11, -11, 0, 22, 22, 70); s.box(-11, -11, 70, 22, 7, 5); s.box(-11, 4, 70, 9, 7, 8)       # the broken head
    f = wall(-11, -11, 11, -11, 0, 70); g = wall(11, -11, 11, 11, 0, 70)
    for v in (0.2, 0.44, 0.68): s.arch_on(f, 0.36, v, 0.64, v + 0.15); s.arch_on(g, 0.36, v, 0.64, v + 0.15)
    s.arch_on(f, 0.3, 0, 0.7, 0.14)
    s.box(11, -4, 0, 36, 5, 16); s.box(47, -4, 0, 5, 26, 11); s.box(-40, 6, 0, 29, 5, 9)            # ruined walls
    s.arch_on(wall(11, -4, 47, -4, 0, 16), 0.4, 0, 0.62, 0.7)
    s.palm(-34, -14, 0, 34, lean=0.1)
    s.ground(-56, 64, -26, 34); shadow(s, -11, -11, 22, 22, L=56)
    return s.render(fit=(28, 46, 188, 232))


def er():   # Eritrea: the Fiat Tagliero building, Asmara
    s = Scene(seed=31, yaw=-30, pitch=6)
    s.box(-9, -8, 0, 18, 16, 30); s.box(-7, -6, 30, 14, 12, 12); s.box(-5, -4, 42, 10, 8, 8); s.cyl(0, 0, 50, 62, 0.6, 0.6, n=5)
    s.prism([(-9, -9), (-66, -6), (-66, 6), (-9, 9)], 22, 24.5); s.prism([(9, -9), (9, 9), (66, 6), (66, -6)], 22, 24.5)   # the two wings
    s.prism([(-12, -18), (12, -18), (9, -8), (-9, -8)], 0, 22, tone=0.04)                                                   # the rounded front office
    f = wall(-12, -18, 12, -18, 0, 22)
    s.on(f, [(0.08, 0.3, 0.3, 0.8), (0.39, 0.3, 0.61, 0.8), (0.7, 0.3, 0.92, 0.8)])
    s.on(wall(-7, -6, 7, -6, 30, 42), [(0.15, 0.25, 0.85, 0.75)]); s.on(wall(-5, -4, 5, -4, 42, 50), [(0.2, 0.25, 0.8, 0.75)])
    s.ground(-80, 80, -34, 30); shadow(s, -9, -8, 18, 16, L=44)
    return s.render(fit=(6, 96, 198, 226))


def qa():   # Qatar: the Museum of Islamic Art, Doha
    s = Scene(seed=37, yaw=-36, pitch=10)
    s.box(-40, -34, 0, 80, 68, 16)
    s.box(-30, -24, 16, 60, 48, 14); s.box(-22, -18, 30, 44, 36, 13)
    s.prism([(-14, -6), (-6, -14), (6, -14), (14, -6), (14, 6), (6, 14), (-6, 14), (-14, 6)], 43, 58); s.box(-9, -9, 58, 18, 18, 14)
    s.arch_on(wall(-9, -9, 9, -9, 58, 72), 0.3, 0.42, 0.7, 0.86, tone=0.3)                    # the eye-like slit
    s.on(wall(-40, -34, 40, -34, 0, 16), [(0.44, 0, 0.56, 0.72)]); s.on(wall(40, -34, 40, 34, 0, 16), [(0.1 + 0.12 * k, 0.3, 0.16 + 0.12 * k, 0.75) for k in range(7)])
    s.box(-60, -40, 0, 20, 6, 3); s.palm(-58, -44, 0, 26, lean=0.08); s.palm(-48, -46, 0, 20, lean=-0.1)
    s.ground(-90, 80, -70, 50); shadow(s, -40, -34, 80, 68, L=40)
    return s.render(fit=(14, 70, 194, 230))


def vu():   # Vanuatu: Mount Yasur
    s = Scene(seed=41, yaw=-20, pitch=8)
    s.rock(0, 0, 0, 100, 64, n=15, rough=0.18, flat=0.34)
    s.rock(0, 0, 60, 30, 5, n=9, rough=0.2, flat=0.7, tone=0.24)
    for k, (x, z, r) in enumerate(((2, 74, 12), (12, 92, 17), (28, 112, 22))): s.rock(x, 2, z - r * 0.5, r, r, n=8, rough=0.35, flat=0.5, kind="wash", tone=0.14 - 0.02 * k)   # ash drifting off
    s.palm(-96, -60, 0, 36, lean=0.1); s.palm(-80, -66, 0, 28, lean=-0.08)
    s.ground(-150, 150, -100, 30)
    return s.render(fit=(8, 60, 198, 228))


def gm():   # The Gambia: Arch 22, Banjul
    s = Scene(seed=43, yaw=-30, pitch=10)
    for x in (-27, -19, 15, 23):
        for y in (-8, 5): s.cyl(x + 2, y + 1.5, 0, 52, 2.6, 2.6, n=10)
    s.box(-31, -11, 52, 62, 22, 5, tone=0.04); s.box(-29, -9, 57, 58, 18, 14)
    s.on(wall(-29, -9, 29, -9, 57, 71), [(0.05 + 0.115 * k, 0.25, 0.115 + 0.115 * k, 0.75) for k in range(8)])
    s.gable(-29, -9, 71, 58, 18, 9, along="y", over=1.5)
    s.face([(-30.5, -10.6, 71), (30.5, -10.6, 71), (0, -10.6, 80)], kind="detail", tone=0.06)
    s.box(-31, -11, 0, 20, 22, 3); s.box(11, -11, 0, 20, 22, 3)
    s.ground(-56, 56, -34, 30); shadow(s, -31, -11, 62, 22, L=50)
    return s.render(fit=(22, 60, 192, 230))


def mosque(s, w, d, h, dome_r, mins, mh):
    s.box(-w / 2, 0, 0, w, d, h); s.cyl(0, d / 2, h, h + dome_r * 0.5, dome_r, dome_r, n=14); s.dome(0, d / 2, h + dome_r * 0.5, dome_r * 1.02, h=dome_r, n=14, rings=5, onion=0.12)
    s.cyl(0, d / 2, h + dome_r * 1.5, h + dome_r * 1.5 + dome_r * 0.5, 0.5, 0, n=5)
    for (x, y) in mins:
        s.cyl(x, y, 0, mh * 0.62, 3.4, 3.0, n=10); s.cyl(x, y, mh * 0.62, mh * 0.66, 4.6, 4.6, n=10, tone=0.06)
        s.cyl(x, y, mh * 0.66, mh * 0.88, 2.5, 2.3, n=10); s.cyl(x, y, mh * 0.88, mh * 0.9, 3.4, 3.4, n=10, tone=0.06); s.cyl(x, y, mh * 0.9, mh, 2.6, 0, n=10)


def td():   # Chad: the Grand Mosque of N'Djamena
    s = Scene(seed=47, yaw=-28, pitch=9)
    mosque(s, 64, 36, 22, 11, [(-38, -2), (38, -2)], 86)
    f = wall(-32, 0, 32, 0, 0, 22)
    for k in range(5): s.arch_on(f, 0.08 + 0.18 * k, 0, 0.2 + 0.18 * k, 0.72)
    s.on(wall(32, 0, 32, 36, 0, 22), [(0.14 + 0.2 * k, 0.25, 0.24 + 0.2 * k, 0.75) for k in range(4)])
    s.ground(-66, 66, -26, 50); shadow(s, -32, 0, 64, 36, L=46)
    return s.render(fit=(16, 44, 194, 230))


def hut(s, cx, cy, r, wall_h, roof_h, door=-112, n=14):
    s.cyl(cx, cy, 0, wall_h, r, r, n=n); s.cyl(cx, cy, wall_h * 0.92, wall_h * 0.92 + roof_h, r * 1.28, 0, n=n, tone=0.08)
    a = math.radians(door); dx, dy = math.cos(a), math.sin(a); px, py = -dy, dx
    c = (cx + dx * r * 1.01, cy + dy * r * 1.01); w = r * 0.22
    s.face([(c[0] - px * w, c[1] - py * w, 0), (c[0] + px * w, c[1] + py * w, 0), (c[0] + px * w, c[1] + py * w, wall_h * 0.8), (c[0] - px * w, c[1] - py * w, wall_h * 0.8)], kind="detail", tone=0.3)


def ss():   # South Sudan: tukuls
    s = Scene(seed=53, yaw=-26, pitch=9)
    hut(s, 0, 0, 20, 16, 34); hut(s, 50, 30, 15, 12, 26); hut(s, -46, 36, 13, 11, 22)
    s.rock(-70, 80, 0, 22, 34, n=8, rough=0.4, flat=0.7, kind="wash", tone=0.16); s.cyl(-70, 80, 0, 14, 2, 2, n=5, kind="wash", tone=0.2)   # an acacia far off
    s.ground(-80, 80, -34, 70); shadow(s, -16, -14, 24, 30, L=50)
    return s.render(fit=(16, 84, 194, 228))


def tg():   # Togo: a takienta, the tower-house of Koutammakou
    s = Scene(seed=59, yaw=-28, pitch=10)
    s.prism(s.ngon(0, 0, 26, 12, ry=20), 0, 26, top=0.92)
    for (x, y, r, h, rh) in ((-24, -8, 8.5, 32, 15), (24, -6, 8.5, 34, 16), (-6, 16, 8, 30, 14), (14, 18, 7, 28, 12)):
        s.cyl(x, y, 0, h, r, r * 0.9, n=12); s.cyl(x, y, h - 1, h + rh, r * 1.3, 0, n=12, tone=0.08)
    s.arch_on(wall(-6, -19.7, 6, -19.7, 0, 26), 0.2, 0, 0.8, 0.56)
    s.cyl(2, -4, 26, 31, 6, 5.4, n=10); s.cyl(2, -4, 30, 40, 7.4, 0, n=10, tone=0.08)
    s.ground(-56, 56, -36, 40); shadow(s, -24, -14, 40, 30, L=44)
    return s.render(fit=(22, 96, 192, 228))


def ga():   # Gabon: the church of Saint-Michel de Nkembo, Libreville
    s = Scene(seed=61, yaw=-34, pitch=9)
    s.box(-18, 6, 0, 36, 56, 16)
    s.gable(-20, -4, 16, 40, 68, 30, along="y", over=1)
    for k in range(7): s.cyl(-18 + k * 6, -2, 0, 16, 1.5, 1.5, n=7)
    for k in range(8): s.cyl(21.5, 2 + k * 8, 0, 16, 1.4, 1.4, n=7)
    s.face([(-21, -5.3, 16), (21, -5.3, 16), (0, -5.3, 46)], kind="detail", tone=0.04)
    s.face([(-6, -5.6, 17), (6, -5.6, 17), (6, -5.6, 30), (0, -5.6, 36), (-6, -5.6, 30)], kind="detail", tone=0.24)
    s.box(-2, 20, 40, 4, 4, 22); s.pyramid(-3, 19, 62, 6, 6, 10)
    s.on(wall(-18, 6, 18, 6, 0, 16), [(0.38, 0, 0.62, 0.8)])
    s.ground(-46, 50, -26, 76); shadow(s, -18, 0, 36, 60, L=40)
    return s.render(fit=(28, 70, 188, 230))


def bh():   # Bahrain: the World Trade Center, Manama
    s = Scene(seed=67, yaw=-22, pitch=5)
    def sail(sx):
        base = [(sx * 6, -16), (sx * 30, 0), (sx * 6, 16)] if sx > 0 else [(-6, 16), (-30, 0), (-6, -16)]
        n = 6
        for k in range(n):
            t0, t1 = 1 - 0.86 * (k / n) ** 1.25, 1 - 0.86 * ((k + 1) / n) ** 1.25
            c = (sx * 9, 0)
            b0 = [(c[0] + (x - c[0]) * t0, c[1] + (y - c[1]) * t0) for x, y in base]
            s.prism(b0, k * 20, (k + 1) * 20, top=t1 / t0)
    sail(1); sail(-1)
    for z in (30, 60, 88): s.box(-7, -1.2, z, 14, 2.4, 1.8, tone=0.08); s.cyl(0, -2.2, z + 0.9, z + 1.6, 6.2, 6.2, n=3, tone=0.14)
    s.box(-40, -20, 0, 80, 40, 7)
    s.ground(-64, 64, -44, 40); shadow(s, -30, -16, 60, 32, L=64)
    return s.render(fit=(36, 20, 180, 232))


def dj():   # Djibouti: the limestone chimneys of Lake Abbe
    s = Scene(seed=71, yaw=-24, pitch=7)
    for (x, y, r, h, ln) in ((0, 0, 11, 70, 3), (-22, 10, 9, 46, -2), (20, 14, 8, 54, 2), (40, -4, 6, 30, 1), (-44, -6, 7, 26, -1), (-10, -22, 5, 18, 0), (58, 22, 9, 40, 2), (-64, 30, 8, 34, 0)):
        s.rock(x, y, 0, r, h, n=7, rough=0.3, lean=(ln, 0), flat=0.16)
    s.ground(-90, 90, -40, 50)
    return s.render(fit=(14, 70, 194, 228))


def mv():   # Maldives: the minaret of the Old Friday Mosque, Malé
    s = Scene(seed=73, yaw=-28, pitch=9)
    s.cyl(0, 0, 0, 5, 15, 15, n=18); s.cyl(0, 0, 5, 46, 12.5, 11.5, n=18)
    for z in (16, 28, 40): s.cyl(0, 0, z, z + 2.2, 12.6 - z * 0.022, 12.6 - z * 0.022, n=18, tone=0.14)
    s.cyl(0, 0, 46, 49, 13.6, 13.6, n=18, tone=0.05); s.cyl(0, 0, 49, 58, 7, 6.4, n=14); s.dome(0, 0, 58, 6.6, h=5, n=14, rings=3); s.cyl(0, 0, 63, 70, 0.6, 0, n=5)
    s.on(wall(-3, -12.6, 3, -12.6, 5, 20), [(0, 0, 1, 1)])
    s.box(22, -10, 0, 34, 24, 13); s.gable(22, -10, 13, 34, 24, 8, over=2.5); s.gable(27, -5, 20, 24, 14, 6, over=1.5)
    s.on(wall(22, -10, 56, -10, 0, 13), [(0.12 + 0.2 * k, 0.15, 0.22 + 0.2 * k, 0.8) for k in range(4)])
    s.palm(-30, -6, 0, 40, lean=-0.12); s.palm(-40, 8, 0, 30, lean=0.1)
    s.ground(-60, 70, -30, 36); shadow(s, -12, -10, 20, 20, L=36)
    return s.render(fit=(14, 76, 196, 230))


def bn():   # Brunei: the Omar Ali Saifuddien Mosque
    s = Scene(seed=79, yaw=-26, pitch=8)
    s.box(-26, 0, 0, 52, 40, 24); s.cyl(0, 20, 24, 32, 14, 14, n=16); s.dome(0, 20, 32, 14.6, h=17, n=16, rings=6, onion=0.14); s.cyl(0, 20, 49, 58, 0.6, 0, n=5)
    for (x, y) in ((-26, 0), (26, 0), (26, 40), (-26, 40)): s.cyl(x, y, 0, 30, 3, 3, n=8); s.dome(x, y, 30, 3.3, h=4.5, n=8, rings=3, onion=0.14)
    s.box(-48, 8, 0, 9, 9, 70); s.box(-49.5, 6.5, 70, 12, 12, 3, tone=0.05); s.cyl(-43.5, 12.5, 73, 80, 3.4, 3.4, n=8); s.dome(-43.5, 12.5, 80, 3.8, h=6, n=8, rings=3, onion=0.14)
    f = wall(-26, 0, 26, 0, 0, 24)
    for k in range(5): s.arch_on(f, 0.07 + 0.18 * k, 0.12, 0.2 + 0.18 * k, 0.8)
    s.on(wall(-48, 8, -39, 8, 0, 70), [(0.3, 0.3 + 0.2 * k, 0.7, 0.4 + 0.2 * k) for k in range(3)])
    s.face([(-80, -30, 0.2), (70, -30, 0.2), (70, -8, 0.2), (-80, -8, 0.2)], kind="wash", tone=0.16, two=True)      # the lagoon
    s.ground(-80, 70, -8, 60)
    return s.render(fit=(14, 64, 194, 230))


def st():   # São Tomé and Príncipe: Pico Cão Grande
    s = Scene(seed=83, yaw=-20, pitch=5)
    s.rock(0, 0, 0, 26, 150, n=8, rough=0.22, lean=(4, 0), flat=0.34)
    s.rock(2, 0, 150, 9.5, 16, n=7, rough=0.3, lean=(2, 0))
    s.rock(-4, 6, 0, 70, 34, n=10, rough=0.2, flat=0.3, tone=0.1)                 # the forested shoulder
    for k in range(9): s.rock(-80 + k * 20, -50 + (k % 3) * 9, 0, 12, 14 + (k % 2) * 6, n=6, rough=0.4, tone=0.14)
    s.face([(-60, 30, 86), (-10, 30, 80), (40, 30, 92), (30, 30, 104), (-40, 30, 100)], kind="wash", tone=0.1, two=True)   # a band of cloud
    s.ground(-110, 110, -70, 20)
    return s.render(fit=(30, 16, 186, 232))


def fm():   # Micronesia: rai, the stone money of Yap
    s = Scene(seed=89, yaw=-30, pitch=8)
    def rai(cx, cy, r, th, tilt=0.0):
        n = 20
        out = [(cx + r * math.cos(2 * math.pi * k / n), r + r * math.sin(2 * math.pi * k / n) * 0.98) for k in range(n)]
        inn = [(cx + r * 0.2 * math.cos(2 * math.pi * k / n), r + r * 0.2 * math.sin(2 * math.pi * k / n)) for k in range(n)]
        Y = lambda z: cy + (z - r) * tilt
        for k in range(n):                                             # the front, as a ring of wedges, and the rim
            j = (k + 1) % n
            s.face([(out[k][0], Y(out[k][1]), out[k][1]), (out[j][0], Y(out[j][1]), out[j][1]), (inn[j][0], Y(inn[j][1]), inn[j][1]), (inn[k][0], Y(inn[k][1]), inn[k][1])], two=True)
            s.face([(out[j][0], Y(out[j][1]), out[j][1]), (out[k][0], Y(out[k][1]), out[k][1]), (out[k][0], Y(out[k][1]) + th, out[k][1]), (out[j][0], Y(out[j][1]) + th, out[j][1])], two=True)
        s.face([(inn[k][0], Y(inn[k][1]) + 0.3, inn[k][1]) for k in range(n)], kind="detail", tone=0.26)
    rai(0, 0, 30, 7, tilt=0.16); rai(48, 14, 20, 5, tilt=0.2); rai(-44, 22, 15, 4, tilt=0.12)
    s.palm(-70, 40, 0, 62, lean=0.12); s.palm(84, 44, 0, 50, lean=-0.1)
    s.ground(-90, 100, -24, 60); shadow(s, -20, 0, 30, 10, L=44)
    return s.render(fit=(14, 70, 196, 230))


def gd():   # Grenada: Fort George above St George's
    s = Scene(seed=97, yaw=-30, pitch=12)
    s.rock(0, 10, -40, 70, 42, n=9, rough=0.2, flat=0.7, ry=46)
    s.prism([(-44, -10), (-20, -26), (0, -12), (20, -26), (44, -10), (40, 30), (-40, 30)], 2, 20, top=0.94)       # the bastioned wall
    s.box(-16, 0, 20, 32, 16, 12); s.gable(-16, 0, 32, 32, 16, 7, over=1)
    s.on(wall(-16, 0, 16, 0, 20, 32), [(0.1 + 0.18 * k, 0.25, 0.2 + 0.18 * k, 0.75) for k in range(5)])
    s.cyl(26, 8, 20, 52, 0.6, 0.6, n=5); s.face([(26, 8, 52), (38, 8, 50), (26, 8, 45)], two=True, tone=0.4)      # flagstaff
    for x in (-34, -8, 10, 34): s.box(x, -14 if abs(x) < 20 else -6, 20, 4, 2.4, 2.2, tone=0.1)                   # guns at the embrasures
    s.palm(-58, 4, 0, 30, lean=0.1)
    return s.render(fit=(10, 70, 196, 236))


def mc():   # Monaco: the Casino de Monte-Carlo
    s = Scene(seed=101, yaw=-26, pitch=8)
    s.box(-36, 0, 0, 72, 30, 26); s.box(-14, -5, 0, 28, 6, 30); s.box(-36, 0, 26, 72, 30, 3, tone=0.05)
    for x in (-27, 27):
        s.box(x - 7, -3, 0, 14, 12, 40); s.cyl(x, 3, 40, 46, 5.4, 5.4, n=10); s.dome(x, 3, 46, 5.8, h=10, n=10, rings=4, onion=0.1); s.cyl(x, 3, 56, 66, 0.6, 0, n=5)
        s.arch_on(wall(x - 7, -3, x + 7, -3, 0, 40), 0.28, 0.45, 0.72, 0.8); s.on(wall(x - 7, -3, x + 7, -3, 0, 40), [(0.3, 0.08, 0.7, 0.34)])
    f = wall(-14, -5, 14, -5, 0, 30)
    for k in range(3): s.arch_on(f, 0.1 + 0.29 * k, 0, 0.32 + 0.29 * k, 0.58)
    s.cyl(0, -2, 30, 31, 5, 5, n=12, tone=0.2); s.dome(0, 12, 29, 12, h=9, n=14, rings=4)
    s.palm(-52, -14, 0, 36, lean=0.08); s.palm(54, -12, 0, 32, lean=-0.1)
    s.ground(-66, 66, -30, 44); shadow(s, -36, 0, 72, 30, L=44)
    return s.render(fit=(10, 84, 196, 230))


def canoe(s, x, y, L=70, sail=58, flip=1):
    s.prism([(x - L / 2, y), (x - L / 2 + 8, y - 4), (x + L / 2 - 8, y - 4), (x + L / 2, y), (x + L / 2 - 8, y + 4), (x - L / 2 + 8, y + 4)], 0, 8, top=1.1, tone=0.1)
    s.box(x - 10, y - 26, 2, 20, 2, 2); s.box(x - 8, y - 24, 1.5, 2, 24, 1.5); s.box(x + 6, y - 24, 1.5, 2, 24, 1.5)            # the outrigger and its booms
    s.cyl(x + 2, y, 6, 6 + sail, 0.8, 0.5, n=5)
    s.face([(x + 2 - flip * L * 0.42, y - 0.5, 9), (x + 2 + flip * L * 0.3, y - 0.5, 11), (x + 2, y - 0.5, 6 + sail)], two=True, tone=0.26)   # the sail


def mh():   # Marshall Islands: an outrigger sailing canoe
    s = Scene(seed=103, yaw=-24, pitch=10)
    canoe(s, 0, 0)
    s.face([(-90, -30, 0.1), (90, -30, 0.1), (90, 40, 0.1), (-90, 40, 0.1)], kind="wash", tone=0.14, two=True)
    s.rock(90, 150, 0, 60, 6, n=8, rough=0.3, flat=0.6, kind="wash", tone=0.16)
    return s.render(fit=(24, 60, 190, 226))


def pw():   # Palau: a bai, the men's meeting house
    s = Scene(seed=107, yaw=-34, pitch=9)
    for x in (-16, 16):
        for y in (0, 22, 44, 66): s.box(x - 1.6, y - 1.6, 0, 3.2, 3.2, 8)
    s.box(-20, -4, 8, 40, 74, 9)
    s.gable(-20, -4, 17, 40, 74, 38, along="y", over=3)
    s.face([(-23, -7.3, 17), (23, -7.3, 17), (0, -7.3, 55)], kind="detail", tone=0.02)
    for k in range(5):                                                       # the painted bands of the gable
        z = 21 + k * 6.4; w = 23 * (1 - (z - 17) / 38) - 1.5
        s.face([(-w, -7.6, z), (w, -7.6, z), (w * 0.86, -7.6, z + 2.6), (-w * 0.86, -7.6, z + 2.6)], kind="detail", tone=0.2)
    s.on(wall(-20, -4, 20, -4, 8, 17), [(0.4, 0.1, 0.6, 0.9)]); s.on(wall(20, -4, 20, 70, 8, 17), [(0.12 + 0.2 * k, 0.2, 0.2 + 0.2 * k, 0.85) for k in range(4)])
    s.palm(-46, 30, 0, 56, lean=0.1)
    s.ground(-56, 54, -28, 84); shadow(s, -20, -4, 40, 70, L=36)
    return s.render(fit=(24, 70, 190, 230))


def maneaba(s, w=70, d=40, post=9, roof=34):
    for k in range(6):
        for y in (-d / 2, d / 2): s.cyl(-w / 2 + k * w / 5, y, 0, post, 1.5, 1.5, n=6)
    s.prism(R(-w / 2 - 6, -d / 2 - 6, w + 12, d + 12), post, post + roof * 0.55, top=0.62, tone=0.06)
    s.gable(-w * 0.31 - 3.7, -d * 0.31 - 3.7, post + roof * 0.55, w * 0.62 + 7.4, d * 0.62 + 7.4, roof * 0.45, along="x", tone=0.06)


def ki():   # Kiribati: a maneaba, the village meeting house
    s = Scene(seed=109, yaw=-30, pitch=9)
    maneaba(s)
    s.palm(-58, 14, 0, 58, lean=0.1); s.palm(56, 20, 0, 50, lean=-0.12); s.palm(66, -6, 0, 38, lean=0.14)
    s.ground(-74, 80, -40, 44); shadow(s, -35, -20, 70, 40, L=30)
    return s.render(fit=(12, 80, 196, 230))


def nr():   # Nauru: the phosphate loading cantilever
    s = Scene(seed=113, yaw=-22, pitch=7)
    for x in (-40, -14): s.box(x - 4, -5, 0, 8, 10, 30)
    s.box(-58, -4, 30, 120, 8, 6, tone=0.04)
    for k in range(12):                                                        # the truss above the beam
        x = -56 + k * 10
        s.face([(x, -4.2, 36), (x + 1.6, -4.2, 36), (x + 6.6, -4.2, 50), (x + 5, -4.2, 50)], two=True, tone=0.4); s.face([(x + 5, -4.2, 50), (x + 6.6, -4.2, 50), (x + 11.6, -4.2, 36), (x + 10, -4.2, 36)], two=True, tone=0.36)
    s.box(-58, -4, 50, 120, 8, 2, tone=0.04)
    s.box(-64, -7, 30, 12, 14, 26); s.gable(-64, -7, 56, 12, 14, 5, along="y")
    s.box(58, -1.5, 14, 3, 3, 18, tone=0.1)                                    # the loading chute
    s.face([(-10, -40, 0.1), (110, -40, 0.1), (110, 40, 0.1), (-10, 40, 0.1)], kind="wash", tone=0.15, two=True)   # sea
    s.rock(-70, 10, 0, 44, 8, n=8, rough=0.3, flat=0.7, tone=0.06)
    for (x, y, h) in ((-84, -18, 14), (-70, -24, 10), (-56, -20, 16)): s.rock(x, y, 0, 4, h, n=6, rough=0.3)      # limestone pinnacles
    return s.render(fit=(6, 100, 198, 226))


def clock_tower(s, x, y, w, h):
    s.box(x - w * 0.9, y - w * 0.9, 0, w * 1.8, w * 1.8, h * 0.1, tone=0.04); s.box(x - w / 2, y - w / 2, h * 0.1, w, w, h * 0.5)
    s.box(x - w * 0.62, y - w * 0.62, h * 0.6, w * 1.24, w * 1.24, h * 0.2); s.pyramid(x - w * 0.66, y - w * 0.66, h * 0.8, w * 1.32, w * 1.32, h * 0.14)
    s.cyl(x, y, h * 0.94, h * 1.06, 0.5, 0, n=5)
    for wl in (wall(x - w * 0.62, y - w * 0.62, x + w * 0.62, y - w * 0.62, h * 0.6, h * 0.8), wall(x + w * 0.62, y - w * 0.62, x + w * 0.62, y + w * 0.62, h * 0.6, h * 0.8)):
        s.arch_on(wl, 0.22, 0.18, 0.78, 0.9, tone=0.14)
    s.on(wall(x - w / 2, y - w / 2, x + w / 2, y - w / 2, h * 0.1, h * 0.6), [(0.36, 0.3, 0.64, 0.46), (0.36, 0.62, 0.64, 0.78)])


def sc():   # Seychelles: the clock tower of Victoria
    s = Scene(seed=127, yaw=-30, pitch=9)
    clock_tower(s, 0, 0, 10, 80)
    s.rock(-70, 60, 0, 60, 70, n=9, rough=0.25, kind="wash", tone=0.14)                 # the granite hills of Mahé
    s.palm(-30, 6, 0, 52, lean=0.12); s.palm(32, 10, 0, 44, lean=-0.12)
    s.ground(-56, 56, -26, 34); shadow(s, -6, -6, 12, 12, L=50)
    return s.render(fit=(24, 36, 190, 230))


def tv():   # Tuvalu: a maneapa among coconut palms on the atoll
    s = Scene(seed=131, yaw=-28, pitch=10)
    maneaba(s, w=46, d=30, post=8, roof=22)
    s.palm(-44, 4, 0, 62, lean=0.14); s.palm(-58, 24, 0, 48, lean=-0.08); s.palm(44, 10, 0, 56, lean=-0.14); s.palm(60, -8, 0, 40, lean=0.1)
    s.face([(-110, -60, 0.1), (110, -60, 0.1), (110, -30, 0.1), (-110, -30, 0.1)], kind="wash", tone=0.15, two=True)
    s.ground(-80, 80, -30, 40)
    return s.render(fit=(10, 70, 196, 228))


def eh():   # Western Sahara: a khaima among the dunes
    s = Scene(seed=137, yaw=-26, pitch=10)
    base = [(-34, -20), (34, -20), (40, 0), (34, 20), (-34, 20), (-40, 0)]
    for i in range(6):
        j = (i + 1) % 6
        s.face([(*base[i], 0), (*base[j], 0), (0, 0, 42)])
    s.face([(-10, -20.4, 0), (10, -20.4, 0), (0, -15.6, 22)], kind="detail", tone=0.3)                      # the open door
    s.cyl(0, 0, 42, 50, 0.7, 0.7, n=5, tone=0.2)
    s.rock(-90, 120, 0, 90, 34, n=9, rough=0.2, lean=(30, 0), kind="wash", tone=0.14); s.rock(80, 150, 0, 110, 46, n=9, rough=0.2, lean=(-30, 0), kind="wash", tone=0.11)
    s.ground(-90, 90, -44, 50); shadow(s, -34, -20, 60, 40, L=30)
    return s.render(fit=(30, 96, 180, 226))


def hi():   # Hawaii: Diamond Head
    s = Scene(seed=139, yaw=-14, pitch=6)
    pts = [(-120, 0), (-96, 26), (-70, 38), (-40, 44), (-10, 52), (16, 70), (30, 88), (40, 74), (56, 58), (84, 46), (110, 30), (130, 0)]
    for (x0, z0), (x1, z1) in zip(pts, pts[1:]):                                   # the ridge, as slopes falling to the sea, and its lit crown
        s.face([(x0, -40, 0), (x1, -40, 0), (x1, 0, z1), (x0, 0, z0)], tone=0.04 if (x0 // 10) % 2 else 0)
        s.face([(x0, 0, z0), (x1, 0, z1), (x1, 44, z1 * 0.5), (x0, 44, z0 * 0.5)])
    for k in range(8): s.rock(-100 + k * 28, -48 + (k % 2) * 6, 0, 10, 8, n=6, rough=0.4, tone=0.1)
    s.palm(-112, -70, 0, 44, lean=0.12); s.palm(-96, -76, 0, 34, lean=-0.1)
    s.face([(-150, -110, 0.1), (150, -110, 0.1), (150, -60, 0.1), (-150, -60, 0.1)], kind="wash", tone=0.15, two=True)
    return s.render(fit=(6, 100, 198, 228))


def pr():   # Puerto Rico: a garita of El Morro, San Juan
    s = Scene(seed=149, yaw=-34, pitch=6)
    s.prism([(-60, 0), (0, -30), (50, 6), (50, 40), (-60, 40)], 0, 56, top=0.94)                           # the angle of the rampart
    s.cyl(0, -27, 40, 46, 5.2, 8.4, n=12, tone=0.05)                                                        # the corbel
    s.cyl(0, -27, 46, 66, 8.4, 8.4, n=12); s.cyl(0, -27, 66, 68, 9.6, 9.6, n=12, tone=0.05)
    s.dome(0, -27, 68, 9, h=9, n=12, rings=4); s.cyl(0, -27, 77, 81, 1.4, 1.4, n=6); s.dome(0, -27, 81, 1.8, h=2, n=6, rings=2)
    for a in (-150, -100, -50):
        t = math.radians(a); c = (8.5 * math.cos(t), -27 + 8.5 * math.sin(t)); px, py = -math.sin(t) * 1.1, math.cos(t) * 1.1
        s.face([(c[0] - px, c[1] - py, 52), (c[0] + px, c[1] + py, 52), (c[0] + px, c[1] + py, 61), (c[0] - px, c[1] - py, 61)], kind="detail", tone=0.3)
    s.face([(-140, -90, 0.1), (120, -90, 0.1), (120, -34, 0.1), (-140, -34, 0.1)], kind="wash", tone=0.15, two=True)
    return s.render(fit=(10, 50, 196, 236))


def fo():   # Faroe Islands: the turf-roofed church at Saksun
    s = Scene(seed=151, yaw=-32, pitch=9)
    s.box(-12, 0, 0, 24, 40, 14); s.gable(-12, 0, 14, 24, 40, 12, along="y", over=1.2, tone=0.1)
    s.box(-4, 2, 24, 8, 8, 6); s.pyramid(-5, 1, 30, 10, 10, 9, tone=0.1)
    s.on(wall(-12, 0, 12, 0, 0, 14), [(0.4, 0, 0.6, 0.7)]); s.on(wall(12, 0, 12, 40, 0, 14), [(0.14 + 0.28 * k, 0.3, 0.26 + 0.28 * k, 0.8) for k in range(3)])
    s.prism(R(-24, -12, 20, 2.6), 0, 3.4); s.prism(R(4, -12, 20, 2.6), 0, 3.4)                                  # the stone wall of the yard, with its gate
    s.rock(-70, 110, 0, 70, 80, n=9, rough=0.2, flat=0.4, kind="wash", tone=0.2); s.rock(70, 120, 0, 80, 64, n=9, rough=0.2, flat=0.5, kind="wash", tone=0.16)
    s.ground(-60, 60, -30, 60); shadow(s, -12, 0, 24, 40, L=36)
    return s.render(fit=(40, 60, 180, 228))


def pf():   # French Polynesia: Mount Otemanu, Bora Bora, and a bungalow over the lagoon
    s = Scene(seed=157, yaw=-18, pitch=6)
    s.rock(0, 60, 0, 86, 60, n=11, rough=0.18, flat=0.36, tone=0.06)
    s.prism([(-22, 50), (10, 46), (20, 62), (-14, 70)], 56, 118, top=0.7); s.rock(-34, 62, 56, 12, 40, n=6, rough=0.3, lean=(3, 0))
    for (x, y) in ((-70, -60), (-40, -66)):
        for dx in (0, 14):
            for dy in (0, 12): s.cyl(x + dx, y + dy, 0, 8, 0.9, 0.9, n=5)
        s.box(x - 2, y - 2, 8, 18, 16, 8); s.pyramid(x - 5, y - 5, 16, 24, 22, 12, tone=0.08)
        s.on(wall(x - 2, y - 2, x + 16, y - 2, 8, 16), [(0.35, 0, 0.65, 0.8)])
    s.palm(84, -40, 0, 48, lean=-0.12)
    s.face([(-150, -110, 0.1), (150, -110, 0.1), (150, -8, 0.1), (-150, -8, 0.1)], kind="wash", tone=0.14, two=True)
    return s.render(fit=(8, 50, 198, 228))


def im():   # Isle of Man: the Laxey Wheel
    s = Scene(seed=163, yaw=-34, pitch=6)
    R0, n = 34, 24
    for k in range(n):
        a0, a1 = 2 * math.pi * k / n, 2 * math.pi * (k + 1) / n
        for (ra, rb, y) in ((R0, R0 - 4.5, 0), (R0, R0 - 4.5, 6)):
            s.face([(ra * math.cos(a0), y, 40 + ra * math.sin(a0)), (ra * math.cos(a1), y, 40 + ra * math.sin(a1)), (rb * math.cos(a1), y, 40 + rb * math.sin(a1)), (rb * math.cos(a0), y, 40 + rb * math.sin(a0))], two=True, tone=0.34 if y == 0 else 0.5)
        s.face([(R0 * math.cos(a0), 0, 40 + R0 * math.sin(a0)), (R0 * math.cos(a1), 0, 40 + R0 * math.sin(a1)), (R0 * math.cos(a1), 6, 40 + R0 * math.sin(a1)), (R0 * math.cos(a0), 6, 40 + R0 * math.sin(a0))], two=True)
    for k in range(12):
        a = 2 * math.pi * k / 12; px, pz = -math.sin(a) * 0.7, math.cos(a) * 0.7
        s.face([(px, -0.3, 40 + pz), (-px, -0.3, 40 - pz), ((R0 - 4) * math.cos(a) - px, -0.3, 40 + (R0 - 4) * math.sin(a) - pz), ((R0 - 4) * math.cos(a) + px, -0.3, 40 + (R0 - 4) * math.sin(a) + pz)], two=True, tone=0.44)
    s.cyl(0, -1, 37, 43, 3.2, 3.2, n=8, tone=0.1)
    s.box(-8, 10, 0, 16, 12, 78); s.box(-10, 8, 78, 20, 16, 3, tone=0.05); s.box(-6, 12, 81, 12, 8, 6)       # the tower with its viewing platform
    s.on(wall(-8, 10, 8, 10, 0, 78), [(0.36, 0.84, 0.64, 0.94)])
    for k in range(6):                                                                                      # the rod viaduct
        x = 40 + k * 14; s.box(x, 2, 0, 3, 4, 26 - k * 2)
    s.box(38, 2, 26, 84, 4, 2.4, tone=0.04)
    s.box(-12, -2, 0, 24, 10, 8, tone=0.04)
    s.ground(-60, 130, -30, 40); shadow(s, -20, 0, 30, 20, L=40)
    return s.render(fit=(10, 50, 198, 230))


def aq():   # Antarctica: Scott's hut at Cape Evans under Mount Erebus
    s = Scene(seed=167, yaw=-24, pitch=8)
    s.box(-22, 0, 0, 44, 20, 9); s.gable(-22, 0, 9, 44, 20, 9, along="x", over=1.2)
    s.box(-34, 6, 0, 12, 12, 7); s.gable(-34, 6, 7, 12, 12, 5, along="x", over=0.6)
    s.on(wall(-22, 0, 22, 0, 0, 9), [(0.12, 0.3, 0.24, 0.8), (0.42, 0, 0.56, 0.84), (0.74, 0.3, 0.86, 0.8)])
    s.cyl(10, 10, 16, 23, 0.9, 0.9, n=5, tone=0.2)
    s.rock(14, 120, 0, 96, 70, n=12, rough=0.12, flat=0.12, kind="wash", tone=0.22)                           # Erebus, far off
    s.box(-4, -14, 0, 3, 3, 3, tone=0.1); s.box(2, -16, 0, 4, 3, 2.4, tone=0.1); s.box(30, -8, 0, 5, 4, 3, tone=0.1)     # stores left outside
    s.rock(-60, 40, 0, 30, 9, n=8, rough=0.3, flat=0.5, kind="wash", tone=0.1); s.rock(56, 30, 0, 26, 7, n=8, rough=0.3, flat=0.5, kind="wash", tone=0.1)   # drifts
    s.ground(-80, 80, -30, 50, tone=0.08); shadow(s, -22, 0, 44, 20, L=30)
    return s.render(fit=(30, 150, 182, 226))


MARKS = dict(ec=ec, gy=gy, sr=sr, va=va, cd=cd, mn=mn, pa=pa, er=er, qa=qa, vu=vu, gm=gm, td=td, ss=ss, tg=tg, ga=ga, bh=bh, dj=dj, mv=mv, bn=bn, bs=bs, st=st,
             fm=fm, gd=gd, mc=mc, mh=mh, pw=pw, ki=ki, nr=nr, sc=sc, sm=sm, tv=tv, eh=eh, hi=hi, pr=pr, fo=fo, pf=pf, im=im, aq=aq)
LABELS = dict(ec="Cotopaxi", gy="Kaieteur Falls", sr="Saint Peter and Paul Cathedral, Paramaribo", va="St Peter's Basilica", cd="Mount Nyiragongo", mn="Gers on the steppe",
              pa="Cathedral tower, Panama Viejo", er="Fiat Tagliero building, Asmara", qa="Museum of Islamic Art, Doha", vu="Mount Yasur", gm="Arch 22, Banjul",
              td="Grand Mosque of N'Djamena", ss="Tukuls", tg="Takienta of Koutammakou", ga="Saint-Michel de Nkembo, Libreville", bh="Bahrain World Trade Center",
              dj="Chimneys of Lake Abbe", mv="Minaret of the Old Friday Mosque, Male", bn="Omar Ali Saifuddien Mosque", bs="Elbow Reef Lighthouse, Hope Town",
              st="Pico Cao Grande", fm="Rai stones of Yap", gd="Fort George, St George's", mc="Casino de Monte-Carlo", mh="Outrigger sailing canoe", pw="Bai (meeting house)",
              ki="Maneaba (meeting house)", nr="Phosphate loading cantilever", sc="Victoria Clock Tower", sm="Guaita, Monte Titano", tv="Maneapa among coconut palms",
              eh="Khaima among the dunes", hi="Diamond Head", pr="Garita of El Morro, San Juan", fo="Turf-roofed church, Saksun", pf="Mount Otemanu, Bora Bora",
              im="Laxey Wheel", aq="Scott's hut at Cape Evans, Mount Erebus")


# ---------------------------------------------------------------------------------------------------------------
# Second pass (12-06): the mountains are modelled as relief (kit.Scene.terrain), not as single cones.
def _noise(seed):
    import random
    r = random.Random(seed); ph = [(r.uniform(0, 6.28), r.uniform(0, 6.28), r.uniform(0.6, 1.4)) for _ in range(6)]
    return lambda x, y, k=0.05: sum(math.sin(x * k * (i + 1) * w + a) * math.cos(y * k * (i + 1) * w + b) / (i + 1) for i, (a, b, w) in enumerate(ph)) / 2.0


def hi():   # Hawaii: Diamond Head (Le'ahi) from the Waikiki side: the fluted tuff ring rising to its summit, palms on the shore
    s = Scene(seed=139, yaw=-20, pitch=13); s.shadows = 0
    nz = _noise(7)
    def f(x, y):
        r = math.hypot(x / 1.25, y); th = math.atan2(y, x / 1.25)
        rim = 50 + 46 * math.exp(-((th - 0.45) / 0.6) ** 2) + 12 * math.exp(-((th + 2.2) / 0.5) ** 2)     # the summit on the right, a lower shoulder behind
        R = 56
        if r >= R:                                                                                      # outer flank: long, fluted by gullies
            t = (r - R) / 62.0
            flute = 1 - 0.36 * abs(math.sin(th * 13 + 0.6)) * min(1.0, t * 3.2) * (1 - t)
            z = rim * max(0.0, 1 - t) ** 1.25 * flute
        else:                                                                                           # inside the crater: a steep wall down to a flat floor
            t = (R - r) / 20.0
            z = rim * (1 - min(1.0, t) ** 0.8 * 0.72)
        return max(0.0, z + nz(x, y, 0.07) * 2.2 * min(1.0, z / 12))
    s.terrain(f, -128, 128, -118, 110, nx=44, ny=32)
    for (x, y, h, ln) in ((-112, -128, 70, 0.14), (-96, -134, 54, -0.1), (-80, -126, 40, 0.1), (104, -130, 60, -0.14), (118, -124, 44, 0.08)): s.palm(x, y, 0, h, lean=ln, r=1.6)
    s.face([(-190, -160, 0.1), (190, -160, 0.1), (190, -126, 0.1), (-190, -126, 0.1)], kind="wash", tone=0.2, two=True)          # the sea in front
    s.ground(-170, 170, -126, 120, tone=0.08)
    return s.render(fit=(2, 30, 200, 226))


def aq():   # Antarctica: Scott's hut at Cape Evans, Mount Erebus behind with its plume
    s = Scene(seed=167, yaw=-24, pitch=7)
    nz = _noise(21)
    def f(x, y):
        r = math.hypot(x - 34, (y - 150) * 1.3)
        z = 150 * math.exp(-(r / 62.0) ** 1.9) + 44 * math.exp(-(math.hypot(x + 34, (y - 140) * 1.3) / 24.0) ** 2) + 26 * math.exp(-(math.hypot(x - 96, (y - 150) * 1.3) / 22.0) ** 2)   # the cone, Fang Ridge and a lower shoulder
        if r < 10: z -= 8 * (1 - r / 10)                                                                            # the summit crater
        return max(0.0, z + nz(x, y, 0.045) * 7 * min(1.0, z / 30))
    s.terrain(f, -100, 130, 90, 230, nx=40, ny=22, tone=lambda x, y, z: -0.05 if z > 60 else 0.03)
    for k, (x, z, r) in enumerate(((40, 156, 9), (52, 168, 13), (70, 178, 18))): s.rock(x, 150, z - r * 0.5, r, r, n=8, rough=0.35, flat=0.5, kind="wash", tone=0.22 - 0.03 * k)   # the plume
    # the hut: weatherboarded, a low pitched roof, the stables as a lean-to along the back, a porch, stove pipes
    s.xf = (1.5, -26, 10)
    s.box(-34, 0, 0, 68, 30, 15); s.gable(-34, 0, 15, 68, 30, 10, along="x", over=1.6)
    s.prism([(-34, 30), (34, 30), (34, 42), (-34, 42)], 0, 9); s.face([(-36, 30, 15), (36, 30, 15), (36, 44, 8.5), (-36, 44, 8.5)], two=True)
    s.box(-46, 4, 0, 12, 16, 10); s.gable(-46, 4, 10, 12, 16, 5, along="y", over=0.8)
    fr = wall(-34, 0, 34, 0, 0, 15)
    s.on(fr, [(0.07, 0.34, 0.17, 0.8), (0.3, 0.34, 0.4, 0.8), (0.6, 0.34, 0.7, 0.8), (0.83, 0.34, 0.93, 0.8)], tone=0.34)
    s.on(wall(-46, 4, -34, 4, 0, 10), [(0.28, 0, 0.72, 0.86)], tone=0.34)
    s.on(wall(34, 0, 34, 30, 0, 15), [(0.36, 0.34, 0.64, 0.8)], tone=0.3)
    s.cyl(-8, 14, 23, 34, 1.0, 1.0, n=6, tone=0.2); s.cyl(18, 16, 22, 30, 0.9, 0.9, n=6, tone=0.2)
    for (x, y, w, d, h) in ((40, -10, 9, 7, 6), (50, -8, 7, 7, 5), (42, -18, 8, 6, 4)): s.box(x, y, 0, w, d, h, tone=0.08)                  # stores stacked by the door
    s.box(-10, -16, 0, 26, 1.2, 1.4, tone=0.24); s.box(-10, -11, 0, 26, 1.2, 1.4, tone=0.24); s.box(-8, -16, 1.4, 2, 6.2, 1.2, tone=0.24); s.box(12, -16, 1.4, 2, 6.2, 1.2, tone=0.24)   # a sledge
    s.xf = None
    s.ground(-130, 140, -40, 90, tone=0.08)
    return s.render(fit=(4, 24, 198, 224))


def _volcano(s, H, R, crater, seed, snow=None, gullies=9, x0=-150, x1=150, y0=-110, y1=120, nx=40, ny=26):
    nz = _noise(seed)
    def f(x, y):
        r = math.hypot(x, y * 1.15); th = math.atan2(y, x)
        z = H * max(0.0, 1 - r / R) ** 1.35
        z *= 1 - 0.16 * abs(math.sin(th * gullies + nz(x, y, 0.02))) * min(1.0, r / (R * 0.3))
        if r < crater: z = min(z, H * max(0.0, 1 - crater / R) ** 1.35 - (crater - r) * 0.7)
        return max(0.0, z + nz(x, y, 0.06) * 3 * min(1.0, z / 20))
    s.terrain(f, x0, x1, y0, y1, nx=nx, ny=ny, tone=(lambda x, y, z: -0.22 if z > snow + nz(x, y, 0.09) * 7 else 0.0) if snow else None)


def ec():   # Ecuador: Cotopaxi, snow from the shoulder up
    s = Scene(seed=11, yaw=-18, pitch=9); s.shadows = 0
    _volcano(s, 170, 140, 10, 3, snow=84)
    for k in range(9): s.rock(-128 + k * 32, -118 + (k % 3) * 7, 0, 16, 9 + (k % 2) * 5, n=7, rough=0.4, flat=0.5, tone=0.1)       # the paramo's low hills
    s.ground(-170, 170, -130, 60, tone=0.08)
    return s.render(fit=(2, 50, 200, 228))


def cd():   # DR Congo: Nyiragongo, its wide crater and the glow's smoke, forest at its foot
    s = Scene(seed=23, yaw=-16, pitch=14); s.shadows = 0
    _volcano(s, 130, 130, 26, 5, gullies=12)
    for k, (x, z, r) in enumerate(((2, 112, 14), (12, 132, 19), (30, 152, 24))): s.rock(x, 2, z - r * 0.5, r, r, n=8, rough=0.35, flat=0.5, kind="wash", tone=0.18 - 0.03 * k)
    for k in range(16): s.rock(-140 + k * 19, -112 + (k % 4) * 6, 0, 10, 11 + (k % 3) * 4, n=6, rough=0.4, tone=0.14)
    s.ground(-170, 170, -130, 60, tone=0.08)
    return s.render(fit=(2, 44, 200, 228))


def vu():   # Vanuatu: Mount Yasur, a low ash cone with an open crater, on its ash plain
    s = Scene(seed=41, yaw=-20, pitch=15); s.shadows = 0
    _volcano(s, 88, 110, 30, 9, gullies=7)
    for k, (x, z, r) in enumerate(((2, 80, 13), (14, 98, 18), (32, 118, 24))): s.rock(x, 2, z - r * 0.5, r, r, n=8, rough=0.35, flat=0.5, kind="wash", tone=0.2 - 0.03 * k)
    for (x, y, h, ln) in ((-120, -100, 42, 0.12), (-104, -108, 32, -0.1), (112, -104, 36, -0.12)): s.palm(x, y, 0, h, lean=ln)
    s.ground(-160, 160, -124, 60, tone=0.08)
    return s.render(fit=(2, 50, 200, 228))


MARKS.update(hi=hi, aq=aq, ec=ec, cd=cd, vu=vu)
