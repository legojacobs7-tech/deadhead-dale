"""Shared per-shot helpers (3D title cards, talking mouths, cuts, bubbles), so each episode file only holds its own props.
Use: h = common.tools(N); then h.f, h.caps3, h.cut, h.mouth_go, ... and call h.finalize_caps() at the end of build()."""
import math, random
from types import SimpleNamespace

INK = (0.08, 0.08, 0.1)

def tools(N):
    import bpy
    from kit import (cam_key, appear_at as _appear, hide_from, K, box, ball, cyl, text, empty, sign, R, WHITE, BLACK, MOUTH)
    f = lambda x: max(1, int(round(1 + x * (N - 1))))
    caps = []

    def appear_at(o, fr, pop=True):
        o["_fin"] = fr; _appear(o, fr, pop)

    def cap(body, size, col, slot=0):
        w = empty("cap", None, (0, 0, 0))
        t = text(body, 1.0, col, (0, 0, 0), w, rot=(0, 0, 0), extrude=0.05)
        text(body, 1.0, BLACK, (0.06, -0.06, -0.04), t, rot=(0, 0, 0), extrude=0.05)
        caps.append((w, t, max(len(l) for l in body.split("\n")), size, 0.58 - slot * 0.32))
        return t

    def finalize_caps():
        sc = bpy.context.scene; cam = sc.camera
        for w, t, ml, size, yrel in caps:
            sc.frame_set(int(t.get("_fin", 1))); hh = 18.0 / cam.data.lens
            s = min(0.25 if size >= 0.3 else 0.19, 2.1 / ml) * hh
            w.parent = cam; w.location = (0, yrel * hh, -1.0); w.scale = (s, s, s)
        sc.frame_set(1)

    def caps3(a, b, c3, cols, cuts=(0.33, 0.66)):
        it = [(a, cols[0], 0.03, cuts[0] if (b or c3) else None)]
        if b: it.append((b, cols[1], cuts[0] + 0.01, cuts[1] if c3 else None))
        if c3: it.append((c3, cols[2], cuts[1] + 0.01, None))
        for body, col, t0, t1 in it:
            t = cap(body, 0.45, col); appear_at(t, f(t0))
            if t1: hide_from(t, f(t1))

    def mouth_go(m, f0, f1, rate=4, amt=3.0):
        s = tuple(m["_s"])
        for i, fr in enumerate(range(f0, f1, rate)):
            K(m, "scale", fr, (s[0], s[1], s[2] * (amt if i % 2 == 0 else 1)), "CONSTANT")
        K(m, "scale", f1, s, "CONSTANT")

    def bubble(label, loc, col=INK, w=2.4, h=0.9, ts=0.26, rot=0):
        return sign(label, loc, size=(w, 0.08, h), color=WHITE, tcol=col, tsize=ts, rot=(0, 0, R(rot)))

    def cut(fc, a_loc, a_tgt, a_lens, b_loc, b_tgt, b_lens):
        cam_key(None, fc - 1, a_loc, a_tgt, lens=a_lens, kind="CONSTANT"); cam_key(None, fc, b_loc, b_tgt, lens=b_lens)

    def facebits(parent, loc, s=1.0, brow=None, shades=False, mouth_w=0.26):
        """Simple face on a prop facing -y. Returns the mouth (use mouth_go on it). brow: 'angry' | 'sad' | None."""
        g = empty("face", parent, loc); g.scale = (s, s, s)
        if shades:
            box((0.62, 0.05, 0.2), BLACK, (0, -0.02, 0.0), g); box((0.2, 0.06, 0.04), (0.5, 0.5, 0.6), (-0.16, -0.03, 0.04), g)
        else:
            for x in (-0.15, 0.15):
                box((0.16, 0.04, 0.2), WHITE, (x, 0, 0), g); box((0.08, 0.05, 0.11), BLACK, (x, -0.02, -0.01), g)
        if brow:
            for x in (-1, 1):
                box((0.22, 0.05, 0.05), BLACK, (x * 0.16, -0.02, 0.17), g, rot=(0, R(x * (22 if brow == "sad" else -22)), 0))
        m = box((mouth_w, 0.05, 0.05), MOUTH, (0, -0.02, -0.24), g); m["_s"] = (mouth_w, 0.05, 0.05)
        return m

    def drips(parent, pts, f0, f1, fall=0.9, col=(0.3, 0.65, 1.0), size=0.08, per=12):
        """Looping tears/drops falling from each point."""
        for x, y, z in pts:
            for k in range(3):
                t = box((size, size, size * 1.5), col, (x, y, z), parent)
                for fr in range(f0, f1, per):
                    ph = fr + k * per // 3
                    K(t, "location", ph, (x, y, z), "LINEAR"); K(t, "location", ph + per - 1, (x + (0.12 if x > 0 else -0.12), y - 0.1, z - fall), "LINEAR")

    def hop(o, f0, f1, h=0.25, rate=6, phase=0):
        base = tuple(o.location)
        for i, fr in enumerate(range(f0 + phase, f1, rate)):
            K(o, "location", fr, (base[0], base[1], base[2] + (h if i % 2 else 0)))
        K(o, "location", f1 + 1, base)

    def sparks(f0, f1, center, n=24, seed=1, color=(1, 0.8, 0.1), spread=2.5, size=0.14):
        """Like kit.sparks but small (kit's keys scale to 1, which turns every spark into a 1 m cube)."""
        rnd = random.Random(seed)
        for i in range(n):
            s = size * rnd.uniform(0.6, 1.4); o = box((s, s, s), color, center)
            a, b, q = rnd.uniform(-1, 1), rnd.uniform(-1, 0.3), rnd.uniform(0.2, 1.2); l = math.sqrt(a * a + b * b + q * q); d = rnd.uniform(0.6, spread) / l
            if f0 > 2: K(o, "scale", 1, (0, 0, 0), "LINEAR")
            K(o, "scale", max(1, f0 - 1), (0, 0, 0), "LINEAR"); K(o, "scale", f0, (s, s, s), "LINEAR"); K(o, "scale", f1, (0, 0, 0), "LINEAR")
            K(o, "location", f0, tuple(center), "LINEAR"); K(o, "location", f1, (center[0] + a * d, center[1] + b * d, max(0.05, center[2] + q * d - 0.4)), "LINEAR")

    def puff(loc, f0, n=6, col=(0.55, 0.7, 0.3), seed=1, rise=1.6, size=0.5, gap=4, life=36, drift=(0, 0)):
        rnd = random.Random(seed)
        for k in range(n):
            o = ball((1, 1, 1), col, loc); a = f0 + k * gap; s = size * rnd.uniform(0.6, 1.2)
            K(o, "scale", max(1, a - 1), (0, 0, 0), "CONSTANT"); K(o, "scale", a, (s * 0.3,) * 3, "LINEAR"); K(o, "scale", a + life // 2, (s,) * 3, "LINEAR"); K(o, "scale", a + life, (0, 0, 0), "LINEAR")
            K(o, "location", a, loc, "LINEAR")
            K(o, "location", a + life, (loc[0] + drift[0] + rnd.uniform(-0.7, 0.7), loc[1] + drift[1] + rnd.uniform(-0.4, 0.4), loc[2] + rise * rnd.uniform(0.7, 1.2)), "LINEAR")

    return SimpleNamespace(**{k: v for k, v in locals().items() if callable(v)})
