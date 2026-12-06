"""A small kit for the landmark drawings behind a country's sheet (data/emblems/<code>.js), 12-06.
A landmark is put together from solid pieces in space (x to the right, y away from the viewer, z up), looked at from
low on the left with the light coming from the right, as the earlier drawings are. Each face that can be seen becomes
one flat touch of wash: pale and dry where the light reaches it (#ink-lit), darker and wet in the shade (#ink-shade);
what is far off or lies on the ground goes into the loose wash (#ink-wash). Hidden parts are cut away, so no touch
shows through another. Output is the same markup as the existing emblems: three <g filter> groups of <path>s in a
200 x 230 box."""
import math, random
import numpy as np
from shapely.geometry import Polygon, MultiPolygon, GeometryCollection
from shapely.ops import unary_union

LIGHT = np.array([0.8, -0.34, 0.46]); LIGHT = LIGHT / np.linalg.norm(LIGHT)


class Scene:
    def __init__(self, yaw=-28, pitch=7, dist=900, seed=1):
        self.faces = []      # dicts: pts (Nx3), kind ('solid' | 'wash' | 'detail'), tone (None or opacity), bias
        self.yaw, self.pitch, self.dist = math.radians(yaw), math.radians(pitch), dist
        self.rng = random.Random(seed)
        self.shadows = 0.3      # the tone of cast shadows (0 for none)
        self.xf = None

    # ---- pieces
    def face(self, pts, kind="solid", tone=None, bias=0.0, two=False, cast=True):
        P = np.array(pts, float)
        if self.xf: k, dx, dy = self.xf; P = P * k + np.array([dx, dy, 0.0])     # a group of pieces placed larger or elsewhere
        self.faces.append(dict(pts=P, kind=kind, tone=tone, bias=bias, two=two, cast=cast))

    def terrain(self, f, x0, x1, y0, y1, nx=22, ny=14, tone=None, floor=0.6, **kw):
        """Ground with relief: z = f(x, y) over a grid, as many small facets, each lit or shaded by its own slope.
        tone(x, y, z) may lighten (negative) or darken a facet, e.g. snow above a line."""
        xs = [x0 + (x1 - x0) * i / nx for i in range(nx + 1)]; ys = [y0 + (y1 - y0) * j / ny for j in range(ny + 1)]
        Z = [[f(x, y) for y in ys] for x in xs]
        for i in range(nx):
            for j in range(ny):
                a, b, c, d = (xs[i], ys[j], Z[i][j]), (xs[i + 1], ys[j], Z[i + 1][j]), (xs[i + 1], ys[j + 1], Z[i + 1][j + 1]), (xs[i], ys[j + 1], Z[i][j + 1])
                for tri in ((a, b, c), (a, c, d)):
                    if max(p[2] for p in tri) <= floor: continue
                    t = None
                    if tone: cx, cy, cz = (sum(p[k] for p in tri) / 3 for k in range(3)); t = tone(cx, cy, cz)
                    self.face(tri, tone=t, cast=False, **kw); self.faces[-1]["relief"] = True

    def box(self, x, y, z, w, d, h, **kw):
        """A block with its near-left-bottom corner at (x, y, z)."""
        X, Y, Z = (x, x + w), (y, y + d), (z, z + h)
        self.face([(X[0], Y[0], Z[0]), (X[1], Y[0], Z[0]), (X[1], Y[0], Z[1]), (X[0], Y[0], Z[1])], **kw)   # front
        self.face([(X[1], Y[0], Z[0]), (X[1], Y[1], Z[0]), (X[1], Y[1], Z[1]), (X[1], Y[0], Z[1])], **kw)   # right
        self.face([(X[1], Y[1], Z[0]), (X[0], Y[1], Z[0]), (X[0], Y[1], Z[1]), (X[1], Y[1], Z[1])], **kw)   # back
        self.face([(X[0], Y[1], Z[0]), (X[0], Y[0], Z[0]), (X[0], Y[0], Z[1]), (X[0], Y[1], Z[1])], **kw)   # left
        self.face([(X[0], Y[0], Z[1]), (X[1], Y[0], Z[1]), (X[1], Y[1], Z[1]), (X[0], Y[1], Z[1])], **kw)   # top

    def prism(self, base, z0, z1, top=None, **kw):
        """An upright prism over a polygon (list of (x, y), counter-clockwise seen from above); `top` scales it about its centre."""
        b = np.array(base, float); c = b.mean(axis=0)
        t = c + (b - c) * (1.0 if top is None else top)
        n = len(b)
        for i in range(n):
            j = (i + 1) % n
            if top == 0: self.face([(*b[i], z0), (*b[j], z0), (*c, z1)], **kw)
            else: self.face([(*b[i], z0), (*b[j], z0), (*t[j], z1), (*t[i], z1)], **kw)
        if top != 0: self.face([(*p, z1) for p in t], **kw)

    def ngon(self, cx, cy, r, n=14, rot=0.0, ry=None):
        ry = r if ry is None else ry
        return [(cx + r * math.cos(rot + 2 * math.pi * k / n), cy + ry * math.sin(rot + 2 * math.pi * k / n)) for k in range(n)]

    def cyl(self, cx, cy, z0, z1, r, r1=None, n=14, **kw):
        """A round tower; r1 is the radius at the top (0 for a cone)."""
        self.prism(self.ngon(cx, cy, r, n), z0, z1, top=None if r1 is None else (r1 / r if r else 0), **kw)

    def dome(self, cx, cy, z0, r, h=None, n=14, rings=5, onion=0.0, **kw):
        """A dome on the circle of radius r at height z0, h high (r by default); onion > 0 swells it out above the base."""
        h = r if h is None else h
        prof = []
        for k in range(rings + 1):
            a = (math.pi / 2) * k / rings
            rr = math.cos(a) * (1 + onion * math.sin(a * 2) * 0.9); zz = math.sin(a)
            prof.append((r * rr, z0 + h * zz))
        for k in range(rings):
            (ra, za), (rb, zb) = prof[k], prof[k + 1]
            for i in range(n):
                a0, a1 = 2 * math.pi * i / n, 2 * math.pi * (i + 1) / n
                p = [(cx + ra * math.cos(a0), cy + ra * math.sin(a0), za), (cx + ra * math.cos(a1), cy + ra * math.sin(a1), za)]
                if rb < 1e-6: p.append((cx, cy, zb))
                else: p += [(cx + rb * math.cos(a1), cy + rb * math.sin(a1), zb), (cx + rb * math.cos(a0), cy + rb * math.sin(a0), zb)]
                self.face(p, **kw)

    def gable(self, x, y, z, w, d, h, along="x", over=0.0, **kw):
        """A pitched roof over the rectangle (x, y, w, d) at height z, ridge h above it, running along x or y."""
        x0, x1, y0, y1 = x - over, x + w + over, y - over, y + d + over
        if along == "x":
            ym = (y0 + y1) / 2
            self.face([(x0, y0, z), (x1, y0, z), (x1, ym, z + h), (x0, ym, z + h)], **kw)
            self.face([(x1, y1, z), (x0, y1, z), (x0, ym, z + h), (x1, ym, z + h)], **kw)
            self.face([(x1, y0, z), (x1, y1, z), (x1, ym, z + h)], **kw)
            self.face([(x0, y1, z), (x0, y0, z), (x0, ym, z + h)], **kw)
        else:
            xm = (x0 + x1) / 2
            self.face([(x0, y1, z), (x0, y0, z), (xm, y0, z + h), (xm, y1, z + h)], **kw)
            self.face([(x1, y0, z), (x1, y1, z), (xm, y1, z + h), (xm, y0, z + h)], **kw)
            self.face([(x0, y0, z), (x1, y0, z), (xm, y0, z + h)], **kw)
            self.face([(x1, y1, z), (x0, y1, z), (xm, y1, z + h)], **kw)

    def pyramid(self, x, y, z, w, d, h, **kw):
        self.prism([(x, y), (x + w, y), (x + w, y + d), (x, y + d)], z, z + h, top=0, **kw)

    def rock(self, cx, cy, z0, r, h, n=7, rough=0.3, lean=(0, 0), flat=0.0, ry=None, **kw):
        """A crag or a mountain: an uneven cone, optionally with a flattened top."""
        g = self.rng; ry = r if ry is None else ry
        base = [(cx + r * (1 + g.uniform(-rough, rough)) * math.cos(2 * math.pi * k / n + 0.3), cy + ry * (1 + g.uniform(-rough, rough)) * math.sin(2 * math.pi * k / n + 0.3)) for k in range(n)]
        ax, ay = cx + lean[0], cy + lean[1]
        if flat <= 0:
            for i in range(n):
                j = (i + 1) % n
                self.face([(*base[i], z0), (*base[j], z0), (ax, ay, z0 + h * (1 + g.uniform(-0.03, 0.03)))], **kw)
        else:
            top = [(ax + (bx - cx) * flat, ay + (by - cy) * flat) for bx, by in base]
            hs = [z0 + h * (1 + g.uniform(-rough * 0.25, rough * 0.25)) for _ in range(n)]
            for i in range(n):
                j = (i + 1) % n
                self.face([(*base[i], z0), (*base[j], z0), (*top[j], hs[j]), (*top[i], hs[i])], **kw)
            self.face([(*top[i], hs[i]) for i in range(n)], **kw)

    def on(self, wall, rects, tone=0.3):
        """Dark touches (windows, doors) on a wall: wall = (p0, pu, pv), the corner and the ends of its two edges;
        rects = [(u0, v0, u1, v1)] in fractions of the wall."""
        p0, pu, pv = (np.array(p, float) for p in wall)
        n = np.cross(pu - p0, pv - p0); n = n / np.linalg.norm(n)
        for u0, v0, u1, v1 in rects:
            q = [p0 + (pu - p0) * u + (pv - p0) * v + n * 0.05 for u, v in ((u0, v0), (u1, v0), (u1, v1), (u0, v1))]
            self.face(q, kind="detail", tone=tone)

    def arch_on(self, wall, u0, v0, u1, v1, tone=0.34, n=7):
        """An arched opening on a wall (fractions as in on())."""
        p0, pu, pv = (np.array(p, float) for p in wall)
        nn = np.cross(pu - p0, pv - p0); nn = nn / np.linalg.norm(nn)
        um, ur = (u0 + u1) / 2, (u1 - u0) / 2
        lu, lv = np.linalg.norm(pu - p0), np.linalg.norm(pv - p0)
        rv = ur * lu / lv            # the arch's rise in v, so that it is round
        pts = [(u0, v0), (u1, v0), (u1, v1 - rv)] + [(um + ur * math.cos(math.pi * k / n), v1 - rv + rv * math.sin(math.pi * k / n)) for k in range(1, n)] + [(u0, v1 - rv)]
        self.face([p0 + (pu - p0) * u + (pv - p0) * v + nn * 0.05 for u, v in pts], kind="detail", tone=tone)

    def palm(self, x, y, z, h, lean=0.12, r=1.0, fr=None):
        """A coconut palm: a thin leaning trunk and a head of fronds, as flat touches facing the viewer."""
        g = self.rng; fr = h * 0.42 if fr is None else fr
        tx = x + h * lean
        self.face([(x - r, y, z), (x + r, y, z), (tx + r * 0.6, y, z + h), (tx - r * 0.6, y, z + h)], two=True, tone=0.4, kind="solid")
        for k in range(8):
            a = math.pi * (k / 7) * 1.25 - 0.4 + g.uniform(-0.1, 0.1)
            L = fr * g.uniform(0.8, 1.1); dx, dz = math.cos(a) * L, math.sin(a) * L * 0.75 - L * 0.12
            mx, mz = dx * 0.5, dz * 0.5 + L * 0.2
            wx, wz = -dz * 0.11, dx * 0.11
            self.face([(tx, y - 0.2 * k, z + h), (tx + mx + wx, y - 0.2 * k, z + h + mz + wz), (tx + dx, y - 0.2 * k, z + h + dz - L * 0.12), (tx + mx - wx, y - 0.2 * k, z + h + mz - wz)],
                      two=True, tone=0.3 + 0.05 * (k % 3), kind="solid")

    def ground(self, x0, x1, y0, y1, z=0.0, tone=0.1, shadow=None):
        """The ground the landmark stands on (a loose wash), and optionally its shadow falling to the left."""
        self.face([(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)], kind="wash", tone=tone, two=True)
        if shadow: self.face(shadow, kind="wash", tone=0.2, two=True)

    # ---- drawing
    def _project(self, P):
        cy, sy, cp, sp = math.cos(self.yaw), math.sin(self.yaw), math.cos(self.pitch), math.sin(self.pitch)
        x = P[:, 0] * cy - P[:, 1] * sy; y = P[:, 0] * sy + P[:, 1] * cy; z = P[:, 2]
        y2 = y * cp - z * sp; z2 = y * sp + z * cp
        k = self.dist / (self.dist + y2)
        return np.stack([x * k, -z2 * k], axis=1), y2

    def render(self, fit=(24, 30, 188, 230), anchor="bottom", jitter=0.35):
        """Returns the emblem's markup. fit = the box (x0, y0, x1, y1) the drawing is scaled into (ground wash may run past)."""
        cy, sy, cp, sp = math.cos(self.yaw), math.sin(self.yaw), math.cos(self.pitch), math.sin(self.pitch)
        items = []
        for f in self.faces:
            P = f["pts"]
            n = np.cross(P[1] - P[0], P[2] - P[0]); ln = np.linalg.norm(n)
            if ln < 1e-9: continue
            n = n / ln
            # the eye is in front (negative y), a little to the left, and low
            eye = np.array([math.sin(self.yaw) * self.dist, -math.cos(self.yaw) * self.dist, math.sin(self.pitch) * self.dist + 30])
            to_eye = eye - P.mean(axis=0)
            facing = float(np.dot(n, to_eye))
            if facing <= 0:
                if not f["two"] and f["kind"] != "wash": continue
                n = -n
            xy, depth = self._project(P)
            items.append(dict(f=f, xy=xy, depth=float(depth.mean()) - f["bias"], n=n))
        solid = [it for it in items if it["f"]["kind"] != "wash"]
        mainxy = np.concatenate([it["xy"] for it in solid]) if solid else np.concatenate([it["xy"] for it in items])
        x0, y0 = mainxy.min(axis=0); x1, y1 = mainxy.max(axis=0)
        fx0, fy0, fx1, fy1 = fit
        s = min((fx1 - fx0) / max(x1 - x0, 1e-6), (fy1 - fy0) / max(y1 - y0, 1e-6))
        ox = fx0 + ((fx1 - fx0) - (x1 - x0) * s) / 2 - x0 * s
        oy = (fy1 - y1 * s) if anchor == "bottom" else fy0 + ((fy1 - fy0) - (y1 - y0) * s) / 2 - y0 * s
        g = self.rng
        out = {"wash": {}, "shade": {}, "lit": {}}
        cover = None
        # what the pieces throw on the ground, away from the light: one soft-edged dark touch, hidden where a piece stands in front
        sh = []
        for f in self.faces:
            if f["kind"] != "solid" or not f.get("cast", True) or f["pts"][:, 2].max() < 1.5: continue
            Q = f["pts"].copy(); t = np.maximum(Q[:, 2], 0) / LIGHT[2]
            Q[:, 0] -= LIGHT[0] * t; Q[:, 1] -= LIGHT[1] * t; Q[:, 2] = 0
            q, _ = self._project(Q)
            pq = Polygon([(px * s + ox, py * s + oy) for px, py in q])
            if not pq.is_valid: pq = pq.buffer(0)
            if not pq.is_empty and pq.area > 0.2: sh.append(pq)
        cast = unary_union(sh) if sh else None
        for it in sorted(items, key=lambda it: (it["f"]["kind"] == "wash", it["depth"])):
            f = it["f"]
            poly = Polygon([(px * s + ox, py * s + oy) for px, py in it["xy"]])
            if not poly.is_valid: poly = poly.buffer(0)
            if poly.is_empty or poly.area < 0.05: continue
            vis = poly if cover is None else poly.difference(cover)
            if f["kind"] == "solid":
                cover = poly if cover is None else unary_union([cover, poly])
            if vis.is_empty: continue
            i = float(np.dot(it["n"], LIGHT))
            if f["kind"] == "wash":
                grp, op = "wash", (f["tone"] or 0.12)
            elif f["kind"] == "detail":
                grp, op = "shade", min(0.78, (0.34 if i > 0.2 else 0.52) + (f["tone"] or 0.3))
            elif f["tone"] is not None and f["two"]:
                grp, op = "shade", f["tone"]
            elif f.get("relief"):
                # relief: one continuous range from the lit slope to the slope turned away, so that ridges and gullies read
                u = min(1.0, max(0.0, (0.95 - i) / 1.0))
                op = 0.2 + 0.6 * u ** 0.7 + (f["tone"] or 0.0) * (1 - 0.5 * u)
                grp = "lit" if i > 0.5 else "shade"
            elif i > 0.2:
                grp, op = "lit", 0.44 - 0.24 * min(1.0, (i - 0.2) / 0.7)
                if f["tone"] is not None: op = min(0.5, op + f["tone"])
            else:
                grp, op = "shade", 0.52 + 0.22 * min(1.0, (0.2 - i) / 0.9)
                if f["tone"] is not None: op = min(0.76, op + f["tone"])
            op = max(0.04, op)
            op = round(round(op / 0.02) * 0.02, 2)
            out[grp].setdefault(op, []).extend(self._paths(vis, jitter))
        if cast is not None and self.shadows:
            vis = cast.difference(cover) if cover is not None else cast
            if not vis.is_empty: out["shade"].setdefault(self.shadows, []).extend(self._paths(vis, jitter))
        parts = []
        for grp, fid in (("wash", "ink-wash"), ("shade", "ink-shade"), ("lit", "ink-lit")):
            if not out[grp]: continue
            parts.append('<g filter="url(#%s)">' % fid + "".join('<path fill-rule="evenodd" opacity="%s" d="%s"/>' % (("%g" % op), "".join(ds)) for op, ds in sorted(out[grp].items())) + "</g>")
        return "".join(parts)

    def _paths(self, geom, jitter):
        polys = [geom] if isinstance(geom, Polygon) else [p for p in getattr(geom, "geoms", []) if isinstance(p, Polygon)]
        g = self.rng; ds = []
        for p in polys:
            if p.area < 0.3: continue
            for ring in [p.exterior] + list(p.interiors):
                c = list(ring.coords)[:-1]; pts = []
                for a, b in zip(c, c[1:] + c[:1]):
                    L = math.hypot(b[0] - a[0], b[1] - a[1]); k = max(1, int(L / 5.5))
                    for t in range(k):
                        u = t / k; j = jitter if t else jitter * 0.4
                        pts.append((a[0] + (b[0] - a[0]) * u + g.uniform(-j, j), a[1] + (b[1] - a[1]) * u + g.uniform(-j, j)))
                ds.append("M" + "L".join("%.1f %.1f" % q for q in pts) + "Z")
        return ds
