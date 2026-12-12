"""Episode 42: The Ladder (random pick 2026-12-11-D)."""
import sys, random, math
sys.path.insert(0, "/home/claude/deadhead-dale/studio")

S = ["Dale climbs a ladder up onto his roof to get the neighbor kid's frisbee out of the gutter.",
     "The whole way up, the ladder's shaking, and at the top it whispers, I'm scared of heights, man, I'm scared of fucking heights.",
     "Dale grabs the frisbee, turns around, and the ladder's already running across the yard on its little rubber feet, the gutless aluminum bitch.",
     "Now he's stuck on the roof in his slippers, in December, with a frisbee and a bladder full of coffee.",
     "He yells for help. The neighbor's dog looks up, shrugs, and goes back to licking his own ass.",
     "A crow lands next to him. It's got a little lawn chair and a cooler up there, and it's mad as hell Dale's in its spot.",
     "The crow says this half of the roof is his, and Dale can have the side by the chimney, where the wind cuts like a goddamn knife.",
     "Hour three, a weather balloon drifts by. Dale grabs it, rises about four inches, and the balloon says, nope, too heavy, fatass, and lets go.",
     "Hour five, a hot-air balloon full of retired dentists floats over, and they all wave and don't stop, the cheerful pricks.",
     "The frisbee asks Dale if he's ever been thrown. It says it's the best feeling in the world, you just let go of all your shit.",
     "Hour seven, Dale has to pee, so he goes down the gutter, and the downspout gurgles, you sick bastard.",
     "Down at the end of the driveway, the ladder's hitchhiking, with a little cardboard sign that says ANYWHERE FLAT.",
     "The neighbor kid comes out and yells, can I have my frisbee back, and Dale says, Tyler, I am in hell.",
     "Sundown. The crow cracks him a beer, and they watch the sun set over the Walgreens, and it's honestly not bad for shit.",
     "Then the ladder comes back. Nobody picked it up. It leans on the gutter and says, sorry, man, I panicked like a goddamn idiot.",
     "Dale climbs down, every rung shaking, and the ladder cries the whole way, and so does Dale, a little, the big baby.",
     "At the bottom he finally throws the frisbee to Tyler, and it's a perfect throw, and the frisbee screams with joy, sails over the fence, and lands right back in the damn gutter."]

SHOTS = [(i, n) for i, n in enumerate(['climb', 'scared', 'runaway', 'stuck', 'dog', 'crow', 'chimney', 'wballoon', 'hotair', 'frisbee',
                                        'downspout', 'hitch', 'tyler', 'sundown', 'comeback', 'climbdown', 'throw'])]

SFX = {"climb": [(0.1, "steps", 0.4), (0.7, "rattle", 0.35)],
       "scared": [(0.05, "rattle", 0.5), (0.45, "whispers", 0.35)],
       "runaway": [(0.3, "ladderrun", 0.8), (0.55, "ladderrun", 0.6), (0.85, "rimshot", 0.3)],
       "stuck": [(0.1, "westwind", 0.4), (0.7, "gurgle", 0.3)],
       "dog": [(0.05, "alarm", 0.0), (0.3, "bark", 0.5), (0.75, "slide", 0.3)],
       "crow": [(0.05, "crow", 0.7), (0.45, "chairfold", 0.4), (0.8, "crow", 0.5)],
       "chimney": [(0.2, "crow", 0.35), (0.6, "westwind", 0.7)],
       "wballoon": [(0.05, "whoosh", 0.3), (0.4, "squeak", 0.4), (0.75, "thud", 0.5)],
       "hotair": [(0.05, "burner", 0.8), (0.45, "laugh", 0.3), (0.7, "burner", 0.5)],
       "frisbee": [(0.15, "boing", 0.3), (0.7, "whispers", 0.3)],
       "downspout": [(0.1, "ding", 0.25), (0.45, "gurgle", 0.8), (0.82, "gasp", 0.3)],
       "hitch": [(0.1, "horn", 0.4), (0.5, "whoosh", 0.4)],
       "tyler": [(0.1, "knock", 0.0), (0.7, "trombone", 0.3)],
       "sundown": [(0.15, "beercan", 0.8), (0.5, "organ", 0.25)],
       "comeback": [(0.05, "ladderrun", 0.5), (0.4, "thud", 0.4), (0.7, "sob", 0.3)],
       "climbdown": [(0.05, "rattle", 0.45), (0.45, "sob", 0.5), (0.8, "ding", 0.2)],
       "throw": [(0.15, "whoosh", 0.4), (0.3, "frisbee", 0.9), (0.85, "thud", 0.5), (0.9, "scratch", 0.3)]}
for _k in list(SFX):
    SFX[_k] = [x for x in SFX[_k] if x[2] > 0]

INK = (0.08, 0.08, 0.1); GOLD = (0.95, 0.75, 0.15); RED = (0.85, 0.12, 0.1); BLUE = (0.2, 0.35, 0.8)
SILVER = (0.78, 0.8, 0.86); GRASS = (0.5, 0.6, 0.42); SNOW = (0.92, 0.94, 0.98); WALLC = (0.78, 0.7, 0.55)
ROOF = (0.35, 0.3, 0.32); GUT = (0.85, 0.85, 0.82); BRICK = (0.6, 0.28, 0.2); ORANGE = (1.0, 0.5, 0.08)
SKY = (0.62, 0.75, 0.9); DUSK = (0.95, 0.55, 0.3); PINKS = (0.97, 0.6, 0.7); CROW = (0.1, 0.1, 0.14)
T20 = math.tan(math.radians(20))


def roofz(y):
    return 4.13 + (y - 0.7) * T20


def build(name, N):
    import bpy
    from kit import (reset, person, cam_key, arms, walk, expr, talk, face, appear_at, hide_from, K, box, ball, mat,
                     cyl, cone, plane, text, empty, R, WHITE, BLACK, SKIN, BOOT, BROWN, MOUTH, sign, confetti, sparks, cry, car)
    c = None
    pending = []
    shk = lambda *a, **k: pending.append((a, k))
    f = lambda x: max(1, int(round(1 + x * (N - 1))))

    caps = []
    _appear = appear_at

    def appear_at(o, fr, pop=True):
        o["_fin"] = fr; _appear(o, fr, pop)

    def cap(body, size, col, slot=0):
        w = empty("cap", None, (0, 0, 0))
        t = text(body, 1.0, col, (0, 0, 0), w, rot=(0, 0, 0), extrude=0.05)
        text(body, 1.0, BLACK, (0.06, -0.06, -0.04), t, rot=(0, 0, 0), extrude=0.05)
        lines = body.split("\n")
        caps.append((w, t, max(len(l) for l in lines), size, 0.58 - slot * 0.32))
        return t

    def finalize_caps():
        sc = bpy.context.scene; cam = sc.camera
        for w, t, ml, size, yrel in caps:
            sc.frame_set(int(t.get("_fin", 1))); hh = 18.0 / cam.data.lens
            s = min(0.25 if size >= 0.3 else 0.19, 2.1 / ml) * hh
            w.parent = cam; w.location = (0, yrel * hh, -1.0); w.scale = (s, s, s)
        sc.frame_set(1)

    def capseq(items):
        for body, col, a, b in items:
            t = cap(body, 0.45, col); appear_at(t, f(a))
            if b: hide_from(t, f(b))

    def caps3(a, b, c3, cols, cuts=(0.33, 0.66)):
        it = [(a, cols[0], 0.03, cuts[0] if (b or c3) else None)]
        if b: it.append((b, cols[1], cuts[0] + 0.01, cuts[1] if c3 else None))
        if c3: it.append((c3, cols[2], cuts[1] + 0.01, None))
        capseq(it)

    def big(o, z):
        s_ = tuple(o["_s"]); return (s_[0], s_[1], s_[2] * z)

    def mouth_go(m, f0, f1, rate=4, amt=2.6):
        for fr in range(f0, f1, rate):
            K(m, "scale", fr, big(m, amt) if (fr // rate) % 2 == 0 else big(m, 1), "CONSTANT")
        K(m, "scale", f1, big(m, 1), "CONSTANT")

    def bubble(label, loc, col=INK, w=2.4, h=0.9, ts=0.26, rot=0):
        return sign(label, loc, size=(w, 0.08, h), color=WHITE, tcol=col, tsize=ts, rot=(0, 0, R(rot)))

    def wiggle(o, f0, f1, axis=1, amt=4, rate=2, base=(0, 0, 0)):
        for k, fr in enumerate(range(f0, f1, rate)):
            r = list(base); r[axis] += R(amt if k % 2 else -amt)
            K(o, "rotation_euler", fr, tuple(r), "LINEAR")
        K(o, "rotation_euler", f1, base, "LINEAR")

    # ---------------------------------------------------------------- set
    def yard(bg=SKY, sun=False):
        reset(bg)
        plane((120, 120), GRASS)
        rnd = random.Random(5)
        for k in range(14):
            plane((rnd.uniform(1, 3), rnd.uniform(0.8, 2)), SNOW, (rnd.uniform(-14, 14), rnd.uniform(-12, -1), 0.01))
        h = empty("house", None, (0, 0, 0))
        box((10, 6, 4), WALLC, (0, 4, 2), h)
        box((11, 3.62, 0.25), ROOF, (0, 0.7 + 1.69, 4.0 + 0.62), h, rot=(R(20), 0, 0))
        box((11, 3.62, 0.25), ROOF, (0, 4.08 + 1.69, 4.0 + 0.62), h, rot=(R(-20), 0, 0))
        box((1.1, 2.2, 0.25), ROOF, (0, 0, 0)) if False else None
        box((11.2, 0.3, 0.25), GUT, (0, 0.55, 3.98), h)
        box((1.0, 1.0, 2.6), BRICK, (3.6, 3.0, 5.0), h)
        box((1.3, 0.12, 2.4), (0.45, 0.25, 0.15), (-1.0, 0.95, 1.2), h)
        for x in (-3.4, 2.4):
            box((1.6, 0.1, 1.2), (0.6, 0.8, 0.95), (x, 0.95, 2.4), h); box((1.7, 0.12, 0.1), WHITE, (x, 0.93, 2.4), h)
        cyl(0.13, 3.9, GUT, (5.45, 0.55, 2.05), h, verts=8)
        box((0.3, 0.6, 0.2), GUT, (5.45, 0.35, 0.12), h)
        # driveway + street
        plane((3.6, 16), (0.55, 0.55, 0.55), (8.0, -6.0, 0.015))
        plane((120, 5), (0.3, 0.3, 0.32), (0, -16.0, 0.02))
        # side fence to the neighbor's yard
        for y in range(-8, 8):
            box((0.12, 0.08, 1.6), (0.92, 0.9, 0.85), (-7.0, y * 0.5 * 2, 0.8))
        box((0.1, 16, 0.12), (0.92, 0.9, 0.85), (-7.0, 0, 1.3)); box((0.1, 16, 0.12), (0.92, 0.9, 0.85), (-7.0, 0, 0.4))
        # trees in the distance
        for x, y in ((-14, 14), (12, 15), (-20, 10), (18, 9)):
            cyl(0.3, 2.0, BROWN, (x, y, 1.0)); cone(2.0, 0, 4.0, (0.15, 0.35, 0.2), (x, y, 3.5), verts=8)
        if sun:
            ball((16, 0.5, 16), (1.0, 0.72, 0.25), (9, 80, 4.0))
            sg = sign("WALGREENS", (2.5, 30, 5.5), size=(9, 0.3, 2.2), color=RED, tcol=WHITE, tsize=1.2)
            box((0.4, 0.4, 4.5), INK, (2.5, 30.3, 2.2))
        return h

    def ladder(loc, lean=-20, rot=0, L=4.5, faced=True):
        g = empty("ladder", None, loc); g.rotation_euler = (R(lean), 0, R(rot))
        body = empty("lbody", g, (0, 0, 0))
        for x in (-0.38, 0.38): box((0.1, 0.12, L), SILVER, (x, 0, L / 2), body)
        for k in range(int(L / 0.42)): box((0.76, 0.08, 0.06), SILVER, (0, 0, 0.35 + k * 0.42), body)
        feet = [box((0.2, 0.26, 0.14), BLACK, (x, -0.02, 0.07), g) for x in (-0.38, 0.38)]
        out = dict(root=g, body=body, feet=feet, L=L)
        if faced:
            ez = L * 0.78
            for x in (-0.38, 0.38):
                ball((0.22, 0.08, 0.22), WHITE, (x, -0.1, ez), body); ball((0.09, 0.06, 0.09), BLACK, (x, -0.16, ez - 0.02), body)
            m = box((0.36, 0.06, 0.06), BLACK, (0, -0.1, ez - 0.4), body); m["_s"] = (0.36, 0.06, 0.06)
            out["mouth"] = m
            tears = [box((0.07, 0.07, 0.1), (0.3, 0.65, 1.0), (x, -0.14, ez - 0.15), body) for x in (-0.38, 0.38)]
            for t in tears: t.scale = (0, 0, 0)
            out["tears"] = tears; out["ez"] = ez
        return out

    def ladder_cry(Ld, f0, f1):
        for i, t in enumerate(Ld["tears"]):
            x = -0.38 if i == 0 else 0.38
            for fr in range(f0, f1, 10):
                K(t, "scale", fr, (1, 1, 1), "CONSTANT")
                K(t, "location", fr, (x, -0.14, Ld["ez"] - 0.15), "LINEAR"); K(t, "location", fr + 9, (x, -0.2, Ld["ez"] - 1.4), "LINEAR")

    def run(Ld, f0, f1, a, b, hop=0.25, rate=4):
        K(Ld["root"], "location", f0, a, "LINEAR"); K(Ld["root"], "location", f1, b, "LINEAR")
        for k, fr in enumerate(range(f0, f1, rate)):
            K(Ld["body"], "location", fr, (0, 0, hop if k % 2 else 0), "LINEAR")
            K(Ld["body"], "rotation_euler", fr, (0, R(6 if k % 2 else -6), 0), "LINEAR")
        K(Ld["body"], "location", f1, (0, 0, 0)); K(Ld["body"], "rotation_euler", f1, (0, 0, 0))

    def dale(loc=(0, 0, 0), rot=0, slippers=True, tears=False):
        D = person("dale", tears=tears); D["root"].location = loc; face(D, rot)
        if slippers:
            for lp in D["legs"]:
                box((0.42, 0.56, 0.2), PINKS, (0, -0.08, -0.84), lp); ball((0.2, 0.15, 0.15), WHITE, (0, -0.32, -0.78), lp)
        return D

    def sit(P, loc, rot=0):
        P["root"].location = (loc[0], loc[1], loc[2] - 0.72); face(P, rot)
        for lp in P["legs"]: lp.rotation_euler = (R(-85), 0, 0)

    def frisbee(parent=None, loc=(0, 0, 0), faced=False, s=1.0):
        g = empty("fris", parent, loc); g.scale = (s, s, s)
        cyl(0.5, 0.1, ORANGE, (0, 0, 0), g, verts=16); cyl(0.42, 0.11, (1.0, 0.62, 0.2), (0, 0, 0.01), g, verts=16)
        out = dict(root=g)
        if faced:
            for x in (-0.16, 0.16):
                ball((0.12, 0.12, 0.05), WHITE, (x, 0.05, 0.07), g); ball((0.05, 0.05, 0.04), BLACK, (x, 0.0, 0.1), g)
            m = box((0.22, 0.08, 0.03), BLACK, (0, -0.2, 0.07), g); m["_s"] = (0.22, 0.08, 0.03); out["mouth"] = m
        return out

    def crow(loc, rot=0, s=1.0):
        g = empty("crow", None, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s, s, s)
        body = ball((0.5, 0.7, 0.5), CROW, (0, 0, 0.45), g, sub=2)
        hd = empty("chead", g, (0, -0.35, 0.8))
        ball((0.36, 0.36, 0.36), CROW, (0, 0, 0), hd, sub=2)
        cone(0.1, 0.0, 0.3, (0.3, 0.3, 0.3), (0, -0.3, -0.02), hd, rot=(R(90), 0, 0), verts=6)
        for x in (-0.1, 0.1):
            ball((0.09, 0.05, 0.09), WHITE, (x, -0.16, 0.07), hd); ball((0.04, 0.04, 0.04), BLACK, (x, -0.19, 0.07), hd)
            box((0.12, 0.04, 0.03), BLACK, (x, -0.18, 0.16), hd, rot=(0, R(-25 if x < 0 else 25), 0))  # angry brows
        wings = []
        for sx in (-1, 1):
            w = empty("cw", g, (sx * 0.25, 0, 0.55)); box((0.08, 0.55, 0.35), CROW, (sx * 0.05, 0.05, 0), w); wings.append(w)
        for x in (-0.1, 0.1): box((0.05, 0.05, 0.25), GOLD, (x, 0, 0.1), g)
        box((0.25, 0.35, 0.06), CROW, (0, 0.45, 0.35), g, rot=(R(-30), 0, 0))
        return dict(root=g, head=hd, wings=wings)

    def flap(wings, f0, f1, rate=3, amt=50):
        for k, fr in enumerate(range(f0, f1, rate)):
            for i, w in enumerate(wings):
                sx = 1 if i else -1
                K(w, "rotation_euler", fr, (0, R(sx * (amt if k % 2 else -amt)), 0))
        for w in wings: K(w, "rotation_euler", f1, (0, 0, 0))

    def lawnchair(loc, rot=0):
        g = empty("chair", None, loc); g.rotation_euler = (0, 0, R(rot))
        for k in range(4): box((0.6, 0.12, 0.04), [(0.2, 0.6, 0.3), WHITE][k % 2], (0, -0.1 + k * 0.12, 0.25), g)
        for k in range(4): box((0.6, 0.04, 0.12), [(0.2, 0.6, 0.3), WHITE][k % 2], (0, 0.3, 0.32 + k * 0.12), g)
        for x in (-0.3, 0.3): box((0.04, 0.5, 0.04), SILVER, (x, 0.05, 0.12), g, rot=(R(20), 0, 0))
        return g

    def cooler(loc):
        g = empty("cooler", None, loc)
        box((0.6, 0.4, 0.4), BLUE, (0, 0, 0.2), g); box((0.62, 0.42, 0.08), WHITE, (0, 0, 0.42), g)
        return g

    def can(parent=None, loc=(0, 0, 0)):
        g = empty("can", parent, loc); cyl(0.09, 0.26, (0.85, 0.1, 0.1), (0, 0, 0), g, verts=10); cyl(0.08, 0.02, SILVER, (0, 0, 0.14), g, verts=10)
        return g

    def dog(loc, rot=0):
        g = empty("dog", None, loc); g.rotation_euler = (0, 0, R(rot))
        col = (0.6, 0.42, 0.22)
        ball((0.6, 1.1, 0.6), col, (0, 0, 0.75), g)
        for x in (-0.2, 0.2):
            for y in (-0.35, 0.35): box((0.14, 0.14, 0.5), col, (x, y, 0.25), g)
        hd = empty("dhead", g, (0, -0.6, 1.1))
        ball((0.5, 0.55, 0.45), col, (0, 0, 0), hd); box((0.25, 0.35, 0.2), (0.5, 0.33, 0.18), (0, -0.3, -0.08), hd)
        ball((0.1, 0.08, 0.08), BLACK, (0, -0.48, -0.02), hd)
        for x in (-0.12, 0.12): ball((0.07, 0.04, 0.07), BLACK, (x, -0.25, 0.1), hd)
        for x in (-0.22, 0.22): box((0.12, 0.08, 0.3), (0.4, 0.25, 0.12), (x, 0.05, 0.05), hd, rot=(0, R(x * 60), 0))
        cyl(0.05, 0.5, col, (0, 0.6, 0.95), g, rot=(R(-50), 0, 0), verts=6)
        return dict(root=g, head=hd)

    def kid(loc, rot=0):
        P = person("tyler", shirt=(0.2, 0.55, 0.9), pants=(0.25, 0.25, 0.3), hat=None, belly=False, mustache=False, hair=(0.9, 0.75, 0.3))
        P["root"].location = loc; P["root"].scale = (0.68, 0.68, 0.68); face(P, rot); return P

    def snow(f0, f1, center=(0, 0, 0), n=40, seed=1, w=10, h=8):
        rnd = random.Random(seed)
        for i in range(n):
            x = center[0] + rnd.uniform(-w, w); y = center[1] + rnd.uniform(-4, 4); z0 = center[2] + rnd.uniform(0, h)
            o = ball((0.07, 0.07, 0.07), WHITE, (x, y, z0))
            K(o, "location", f0, (x, y, z0), "LINEAR"); K(o, "location", f1, (x + rnd.uniform(-1, 1), y, z0 - rnd.uniform(3, 6)), "LINEAR")

    def windlines(f0, f1, center, n=14, seed=2):
        rnd = random.Random(seed)
        for i in range(n):
            y = center[1] + rnd.uniform(-2, 2); z = center[2] + rnd.uniform(-1, 2.5)
            o = box((rnd.uniform(0.8, 2.0), 0.04, 0.04), WHITE, (center[0] + 8, y, z))
            t0 = f0 + int((f1 - f0) * i / n)
            K(o, "location", t0, (center[0] + 8, y, z), "LINEAR"); K(o, "location", t0 + 14, (center[0] - 8, y, z - 0.3), "LINEAR")

    # common placements
    LBASE = (-2.0, -1.05, 0.0)

    # ---------------------------------------------------------------- shots
    if name == "climb":
        yard()
        fr_ = frisbee(None, (-1.6, 0.55, 4.12), s=0.9)
        Ld = ladder(LBASE, -20)
        D = dale((-2.0, -1.4, 0.4), 180)
        K(D["root"], "location", 1, (-2.0, -1.55, 0.3)); K(D["root"], "location", f(0.9), (-2.0, -0.05, 2.75))
        for k, fr in enumerate(range(1, f(0.9), 8)):
            arms(D, fr, l=(150 if k % 2 else 170, 5), r=(170 if k % 2 else 150, 5))
            K(D["legs"][0], "rotation_euler", fr, (R(30 if k % 2 else 5), 0, 0)); K(D["legs"][1], "rotation_euler", fr, (R(5 if k % 2 else 30), 0, 0))
        kd = kid((-10.0, -2.0, 0), 60)
        b = bubble("MY FRISBEE!", (-9.2, -2.2, 2.6), col=BLUE, w=2.0, h=0.6, ts=0.26, rot=-20); appear_at(b, f(0.55))
        caps3("UP ON\nHIS ROOF", "THE NEIGHBOR\nKID'S FRISBEE", "IN THE\nGUTTER", (WHITE, ORANGE, GOLD), cuts=(0.3, 0.6))
        cam_key(c, 1, (-9.0, -10.0, 2.6), (-2.0, 0.5, 2.2), lens=26); cam_key(c, N, (-6.5, -7.5, 3.6), (-2.0, 0.5, 3.4), lens=28)

    elif name == "scared":
        yard()
        frisbee(None, (-1.6, 0.55, 4.12), s=0.9)
        Ld = ladder(LBASE, -20)
        wiggle(Ld["root"], 1, N, axis=1, amt=3, rate=2, base=(R(-20), 0, 0))
        mouth_go(Ld["mouth"], f(0.35), f(0.95), rate=5, amt=2.2)
        D = dale((-2.0, -0.6, 1.1), 180)
        arms(D, 1, l=(160, 5), r=(160, 5))
        b1 = bubble("i'm scared of\nheights, man", (0.2, -1.2, 4.4), col=INK, w=2.4, h=0.8, ts=0.24, rot=40); appear_at(b1, f(0.35)); hide_from(b1, f(0.68))
        b2 = bubble("scared of\nFUCKING heights", (0.2, -1.2, 4.4), col=RED, w=2.4, h=0.8, ts=0.24, rot=40); appear_at(b2, f(0.7))
        caps3("THE LADDER'S\nSHAKING", "IT WHISPERS", "SCARED OF\nFUCKING HEIGHTS", (WHITE, SILVER, RED), cuts=(0.3, 0.65))
        cam_key(c, 1, (3.4, -3.6, 3.8), (-1.2, -0.2, 3.5), lens=26); cam_key(c, N, (2.8, -3.0, 3.8), (-1.2, -0.2, 3.5), lens=28)

    elif name == "runaway":
        yard()
        D = dale((-1.8, 1.25, roofz(1.25)), 180)
        fr_ = frisbee(D["hands"][1], (0, -0.1, -0.1), s=0.8)
        arms(D, 1, r=(140, 0)); arms(D, f(0.15), r=(60, 0))
        face(D, 180, 1); K(D["root"], "rotation_euler", f(0.15), (0, 0, R(180))); K(D["root"], "rotation_euler", f(0.25), (0, 0, 0))
        Ld = ladder(LBASE, -20)
        K(Ld["root"], "rotation_euler", f(0.22), (R(-20), 0, 0)); K(Ld["root"], "rotation_euler", f(0.3), (0, 0, R(90)))
        run(Ld, f(0.3), f(0.95), LBASE, (11.0, -6.0, 0), hop=0.3, rate=3)
        expr(D, f(0.32), eyes="wide", mouth="huge")
        bb = text("GUTLESS ALUMINUM\nBITCH", 0.35, RED, (3.5, -4.5, 3.0), extrude=0.03); appear_at(bb, f(0.72))
        caps3("GRABS THE\nFRISBEE", "THE LADDER'S\nRUNNING", "GUTLESS\nALUMINUM BITCH", (ORANGE, SILVER, RED), cuts=(0.25, 0.62))
        cam_key(c, 1, (-1.0, -7.0, 4.6), (-1.8, 1.0, 4.4), lens=30); cam_key(c, f(0.3), (0.0, -11.0, 4.0), (1.0, 0.0, 2.6), lens=24)
        cam_key(c, N, (3.0, -14.0, 3.4), (5.0, -3.0, 1.6), lens=24)

    elif name == "stuck":
        yard(bg=(0.7, 0.75, 0.82))
        D = dale((-1.0, 1.25, roofz(1.25)), 0)
        fr_ = frisbee(D["hands"][1], (0, -0.1, -0.1), s=0.8)
        arms(D, 1, l=(15, 25), r=(40, 10))
        for k, fr in enumerate(range(1, N, 3)): K(D["root"], "location", fr, (-1.0 + (0.03 if k % 2 else -0.03), 1.25, roofz(1.25)), "LINEAR")
        K(D["legs"][0], "rotation_euler", f(0.6), (0, R(-12), 0)); K(D["legs"][1], "rotation_euler", f(0.6), (0, R(12), 0))
        snow(1, N, (-1.0, 0.0, 4.0), n=50, seed=3, w=6)
        cf = text("FULL OF\nCOFFEE", 0.26, (0.5, 0.3, 0.12), (0.2, 0.2, 5.4), extrude=0.02); appear_at(cf, f(0.72))
        caps3("IN HIS\nSLIPPERS", "IN DECEMBER", "A BLADDER FULL\nOF COFFEE", (PINKS, WHITE, GOLD), cuts=(0.3, 0.55))
        cam_key(c, 1, (-1.0, -5.0, 4.4), (-1.0, 1.2, 4.6), lens=30); cam_key(c, f(0.6), (-1.0, -3.4, 4.6), (-1.0, 1.2, 4.6), lens=32)
        cam_key(c, N, (-1.0, -3.4, 3.2), (-1.0, 1.2, 4.4), lens=30)

    elif name == "dog":
        yard()
        D = dale((-1.0, 1.25, roofz(1.25)), 0)
        frisbee(D["hands"][1], (0, -0.1, -0.1), s=0.8)
        arms(D, 1, l=(150, 20), r=(150, 20)); expr(D, 1, mouth="huge")
        talk(D, 2, f(0.25), rate=4); arms(D, f(0.3), l=(150, 20), r=(150, 20)); expr(D, f(0.3), mouth="flat")
        Dg = dog((1.0, -5.0, 0), 150)
        K(Dg["head"], "rotation_euler", f(0.25), (0, 0, 0)); K(Dg["head"], "rotation_euler", f(0.32), (R(50), 0, 0))
        K(Dg["head"], "rotation_euler", f(0.45), (R(50), R(20), 0)); K(Dg["head"], "rotation_euler", f(0.5), (R(50), R(-20), 0))
        K(Dg["head"], "rotation_euler", f(0.55), (R(50), 0, 0)); K(Dg["head"], "rotation_euler", f(0.65), (R(-60), 0, R(170)))
        sh = text("*SHRUG*", 0.35, WHITE, (0.6, -5.6, 1.7), extrude=0.03); appear_at(sh, f(0.45)); hide_from(sh, f(0.62))
        lk = text("*LICK LICK*", 0.35, PINKS, (0.6, -5.6, 1.7), extrude=0.03); appear_at(lk, f(0.68))
        hp = text("HELP!", 0.6, RED, (-1.0, 0.6, 7.6), extrude=0.04); appear_at(hp, f(0.04)); hide_from(hp, f(0.3))
        caps3("HE YELLS\nFOR HELP", "THE DOG\nSHRUGS", "LICKING HIS\nOWN ASS", (RED, (0.7, 0.5, 0.3), PINKS), cuts=(0.25, 0.55))
        cam_key(c, 1, (2.6, -8.0, 1.4), (-0.4, 1.0, 4.6), lens=24); cam_key(c, f(0.4), (3.2, -8.6, 1.6), (1.0, -5.0, 1.0), lens=26)
        cam_key(c, N, (3.6, -8.6, 1.6), (1.0, -5.0, 0.9), lens=30)

    elif name == "crow":
        yard()
        D = dale((-1.0, 1.25, roofz(1.25)), 0)
        frisbee(D["hands"][1], (0, -0.1, -0.1), s=0.8)
        ch = lawnchair((0.6, 1.6, roofz(1.6)), 0); appear_at(ch, f(0.4))
        co = cooler((1.3, 1.6, roofz(1.6))); appear_at(co, f(0.45))
        Cw = crow((6.0, -2.0, 7.0), 0, s=0.9)
        K(Cw["root"], "location", 1, (8.0, -2.0, 8.0)); K(Cw["root"], "location", f(0.3), (0.3, 1.2, roofz(1.2)))
        flap(Cw["wings"], 1, f(0.3), rate=3)
        for k, fr in enumerate(range(f(0.6), N, 6)): K(Cw["head"], "rotation_euler", fr, (R(-10 if k % 2 else 10), 0, 0))
        b = bubble("THAT'S\nMY SPOT!", (0.6, 0.6, 6.4), col=RED, w=1.9, h=0.8, ts=0.26); appear_at(b, f(0.65))
        expr(D, f(0.3), eyes="wide")
        caps3("A CROW\nLANDS", "A LAWN CHAIR\nAND A COOLER", "MAD AS HELL", (WHITE, (0.3, 0.8, 0.4), RED), cuts=(0.3, 0.6))
        cam_key(c, 1, (0.0, -6.0, 5.2), (0.0, 1.2, 4.8), lens=26); cam_key(c, N, (-0.2, -4.4, 5.0), (-0.2, 1.3, 4.8), lens=30)

    elif name == "chimney":
        yard(bg=(0.68, 0.74, 0.84))
        D = dale((0, 0, 0), -90); sit(D, (2.6, 2.4, roofz(2.4)), -90)
        frisbee(D["hands"][1], (0, -0.1, -0.1), s=0.8)
        arms(D, 1, l=(40, -20), r=(40, -20))
        for k, fr in enumerate(range(1, N, 3)): K(D["torso"], "rotation_euler", fr, (0, R(2 if k % 2 else -2), 0), "LINEAR")
        ch = lawnchair((-3.0, 1.6, roofz(1.6)), 0); co = cooler((-2.2, 1.4, roofz(1.4)))
        Cw = crow((-3.0, 1.55, roofz(1.6) + 0.2), 0, s=0.9)
        ln = box((0.06, 3.6, 0.04), (1.0, 1.0, 0.3), (0, 2.4, roofz(2.4) + 0.02), rot=(R(20), 0, 0)); appear_at(ln, f(0.15))
        hs = text("HIS", 0.4, GOLD, (-1.6, 0.8, 5.0), extrude=0.03); appear_at(hs, f(0.2))
        windlines(f(0.5), N, (2.6, 2.4, roofz(2.4)), n=18)
        snow(f(0.5), N, (2.6, 1.0, 4.6), n=30, seed=7, w=4)
        caps3("THIS HALF\nIS HIS", "DALE GETS\nTHE CHIMNEY", "CUTS LIKE A\nGODDAMN KNIFE", (WHITE, BRICK, RED), cuts=(0.3, 0.55))
        cam_key(c, 1, (-0.2, -6.0, 6.4), (-0.2, 1.8, 4.6), lens=24); cam_key(c, f(0.5), (2.2, -3.0, 5.4), (2.6, 2.4, 5.0), lens=28)
        cam_key(c, N, (2.4, -2.4, 5.4), (2.6, 2.4, 5.1), lens=32)

    elif name == "wballoon":
        yard()
        y0 = 1.6; z0 = roofz(y0)
        D = dale((0.0, y0, z0), 0)
        frisbee(D["hands"][0], (0, -0.1, -0.1), s=0.8)
        bl = empty("wb", None, (-10.0, 0.5, 9.0))
        bb = ball((2.2, 2.2, 2.4), WHITE, (0, 0, 0), bl, sub=2)
        cyl(0.02, 3.6, INK, (0, 0, -2.9), bl, verts=4); box((0.4, 0.3, 0.3), (0.9, 0.7, 0.3), (0, 0, -4.8), bl)
        bf = empty("bface", bl, (0, -1.05, 0.2))
        for x in (-0.4, 0.4): ball((0.25, 0.08, 0.3), BLACK, (x, 0, 0.2), bf)
        mo = box((0.6, 0.06, 0.1), BLACK, (0, 0, -0.35), bf); mo["_s"] = (0.6, 0.06, 0.1)
        K(bl, "location", 1, (-10.0, 0.5, 9.0)); K(bl, "location", f(0.35), (0.6, 0.5, 9.2))
        arms(D, f(0.3), r=(0, 10)); arms(D, f(0.38), r=(175, 0))
        K(D["root"], "location", f(0.4), (0.0, y0, z0)); K(D["root"], "location", f(0.5), (0.0, y0, z0 + 0.3))
        K(bl, "location", f(0.4), (0.6, 0.5, 9.2)); K(bl, "location", f(0.5), (0.6, 0.5, 9.5))
        mouth_go(mo, f(0.55), f(0.85), rate=5, amt=2.5)
        sp = bubble("NOPE.\nTOO HEAVY,\nFATASS", (1.6, -0.9, 7.6), col=RED, w=2.2, h=0.9, ts=0.24); appear_at(sp, f(0.58))
        K(D["root"], "location", f(0.86), (0.0, y0, z0 + 0.3)); K(D["root"], "location", f(0.9), (0.0, y0, z0))
        K(bl, "location", f(0.86), (0.6, 0.5, 9.5)); K(bl, "location", N, (1.5, 0.5, 16.0))
        expr(D, f(0.88), eyes="wide", mouth="open")
        h3 = text("HOUR 3", 0.6, WHITE, (-4.0, 0.5, 8.0), extrude=0.04); appear_at(h3, f(0.03))
        caps3("HOUR THREE", "A WEATHER\nBALLOON", "TOO HEAVY,\nFATASS", (WHITE, WHITE, RED), cuts=(0.2, 0.55))
        cam_key(c, 1, (0.0, -8.0, 7.0), (-3.0, 1.0, 7.4), lens=24); cam_key(c, f(0.4), (0.4, -7.4, 7.0), (0.3, 1.0, 7.0), lens=24)
        cam_key(c, N, (0.4, -7.0, 6.6), (0.3, 1.0, 7.0), lens=24)

    elif name == "hotair":
        yard()
        D = dale((-1.0, 1.25, roofz(1.25)), 0)
        frisbee(D["hands"][1], (0, -0.1, -0.1), s=0.8)
        hb = empty("hab", None, (-16.0, 6.0, 17.0)); hb.scale = (1.7, 1.7, 1.7)
        cols = [(0.9, 0.2, 0.2), (1.0, 0.8, 0.1), (0.2, 0.5, 0.9), (0.3, 0.8, 0.3)]
        ball((4.6, 4.6, 5.4), cols[0], (0, 0, 0), hb, sub=2)
        for k in range(8):
            a = k * math.tau / 8
            box((0.7, 0.2, 4.6), cols[1 + k % 3], (2.22 * math.cos(a), 2.22 * math.sin(a), 0), hb, rot=(0, 0, a + R(90)))
        cone(1.8, 0.6, 1.6, cols[0], (0, 0, -3.4), hb, verts=8)
        bk = box((1.6, 1.6, 0.9), (0.6, 0.42, 0.22), (0, 0, -5.2), hb)
        for x in (-0.7, 0.7):
            for y in (-0.7, 0.7): cyl(0.03, 1.4, INK, (x, y, -4.4), hb, verts=4)
        dents = []
        for k, (x, y) in enumerate(((-0.45, -0.5), (0.45, -0.5), (-0.45, 0.3), (0.45, 0.3))):
            P = person("dent%d" % k, shirt=WHITE, pants=(0.5, 0.7, 0.8), hat=None, belly=False, mustache=(k == 1), hair=[(0.75, 0.75, 0.75), (0.4, 0.3, 0.2)][k % 2])
            P["root"].parent = hb; P["root"].location = (x, y, -5.45); P["root"].scale = (0.38, 0.38, 0.38)
            dents.append(P)
            for j, fr in enumerate(range(f(0.3) + k * 2, N, 5)):
                K(P["arms"][1], "rotation_euler", fr, (R(-170), R(-25 if j % 2 else 15), 0))
            expr(P, f(0.3), mouth="open")
        fl = cone(0.3, 0, 0.9, (1.0, 0.6, 0.1), (0, 0, -4.4), hb); appear_at(fl, f(0.05)); hide_from(fl, f(0.2))
        K(hb, "location", 1, (-12.0, 6.0, 17.5)); K(hb, "location", N, (8.0, 6.0, 17.0))
        D_w = arms(D, f(0.5), r=(170, 20))
        expr(D, f(0.3), eyes="wide")
        h5 = text("HOUR 5", 0.6, WHITE, (-4.0, 0.5, 7.0), extrude=0.04); appear_at(h5, f(0.03))
        caps3("HOUR FIVE", "RETIRED\nDENTISTS", "THE CHEERFUL\nPRICKS", (WHITE, (0.5, 0.8, 0.95), RED), cuts=(0.2, 0.55))
        cam_key(c, 1, (-1.0, -7.0, 4.6), (-4.0, 5.0, 10.6), lens=18); cam_key(c, N, (-1.0, -7.0, 4.6), (3.0, 5.0, 10.6), lens=18)

    elif name == "frisbee":
        yard(bg=(0.72, 0.78, 0.86))
        D = dale((-1.0, 1.25, roofz(1.25)), 0)
        arms(D, 1, r=(70, 0))
        Fr = frisbee(None, (-0.1, 0.4, roofz(1.25) + 1.7), faced=True, s=1.0)
        Fr["root"].rotation_euler = (R(75), 0, 0)
        mouth_go(Fr["mouth"], f(0.05), f(0.95), rate=5, amt=3.0)
        b1 = bubble("EVER BEEN\nTHROWN?", (0.8, -0.2, 7.0), col=ORANGE, w=2.2, h=0.8, ts=0.24); appear_at(b1, f(0.05)); hide_from(b1, f(0.4))
        b2 = bubble("BEST FEELING\nIN THE WORLD", (0.8, -0.2, 7.0), col=ORANGE, w=2.4, h=0.8, ts=0.24); appear_at(b2, f(0.42)); hide_from(b2, f(0.7))
        b3 = bubble("LET GO OF\nALL YOUR SHIT", (0.8, -0.2, 7.0), col=RED, w=2.4, h=0.8, ts=0.24); appear_at(b3, f(0.72))
        caps3("THE FRISBEE\nTALKS", "EVER BEEN\nTHROWN?", "LET GO OF\nALL YOUR SHIT", (WHITE, ORANGE, RED), cuts=(0.25, 0.6))
        cam_key(c, 1, (-0.4, -3.4, 6.2), (-0.8, 0.8, 5.8), lens=30); cam_key(c, N, (-0.6, -2.6, 6.0), (-0.8, 0.6, 5.8), lens=34)

    elif name == "downspout":
        yard(bg=(0.6, 0.66, 0.78))
        D = dale((4.9, 1.1, roofz(1.1)), 180)
        frisbee(D["hands"][1], (0, -0.1, -0.1), s=0.8)
        arms(D, 1, l=(30, 10), r=(30, -10))
        rnd = random.Random(4)
        for k in range(10):
            o = ball((0.06, 0.06, 0.09), (1.0, 0.9, 0.2), (5.2, 0.6, 4.2))
            t0 = f(0.3) + k * 3
            K(o, "scale", 1, (0, 0, 0), "CONSTANT"); K(o, "scale", t0, (1, 1, 1), "CONSTANT")
            K(o, "location", t0, (5.1, 0.8, 4.8), "LINEAR"); K(o, "location", t0 + 6, (5.4, 0.55, 4.0), "LINEAR"); K(o, "scale", t0 + 7, (0, 0, 0), "CONSTANT")
        for k in range(4):
            o = ball((0.18, 0.18, 0.18), (0.75, 0.85, 1.0), (5.45, 0.0, 0.15)); t0 = f(0.45) + k * 6
            appear_at(o, t0); K(o, "location", t0, (5.45, 0.05, 0.15)); K(o, "location", t0 + 10, (5.45 + 0.3 * (k % 2), -0.4, 0.7)); hide_from(o, t0 + 11)
        g1 = text("*GURGLE*", 0.4, BLUE, (5.2, -0.9, 0.7), extrude=0.03); appear_at(g1, f(0.45))
        b = bubble("YOU SICK\nBASTARD", (5.8, -0.8, 2.3), col=RED, w=1.8, h=0.8, ts=0.26); appear_at(b, f(0.65))
        h7 = text("HOUR 7", 0.6, WHITE, (4.6, -0.6, 2.8), extrude=0.04); appear_at(h7, f(0.03)); hide_from(h7, f(0.4))
        caps3("HOUR SEVEN", "DOWN THE\nGUTTER", "YOU SICK\nBASTARD", (WHITE, GOLD, RED), cuts=(0.25, 0.6))
        cam_key(c, 1, (5.6, -6.0, 1.6), (5.2, 0.6, 3.6), lens=24); cam_key(c, f(0.42), (6.0, -4.0, 1.2), (5.4, 0.4, 1.2), lens=26)
        cam_key(c, N, (6.0, -3.6, 1.3), (5.6, 0.3, 1.4), lens=28)

    elif name == "hitch":
        yard(bg=(0.6, 0.66, 0.78))
        Ld = ladder((9.6, -13.5, 0), 0, 0)
        armL = empty("larm", Ld["body"], (0.45, 0, 2.6)); box((0.6, 0.1, 0.1), SILVER, (0.3, 0, 0), armL); box((0.1, 0.1, 0.25), SILVER, (0.6, 0, 0.12), armL)
        for k, fr in enumerate(range(1, N, 10)): K(armL, "rotation_euler", fr, (0, R(-10 if k % 2 else 10), 0))
        sg = sign("ANYWHERE\nFLAT", (9.4, -14.0, 1.4), size=(1.6, 0.05, 0.9), color=(0.72, 0.56, 0.36), tcol=INK, tsize=0.3)
        cr = car((-20.0, -17.0, 0), 90, color=(0.3, 0.5, 0.3))
        K(cr, "location", f(0.3), (-20.0, -17.0, 0), "LINEAR"); K(cr, "location", f(0.7), (30.0, -17.0, 0), "LINEAR")
        caps3("END OF THE\nDRIVEWAY", "HITCHHIKING", "ANYWHERE\nFLAT", (WHITE, SILVER, (0.85, 0.65, 0.4)), cuts=(0.25, 0.5))
        cam_key(c, 1, (6.0, -21.0, 2.2), (9.4, -13.5, 2.0), lens=30); cam_key(c, N, (7.4, -18.6, 2.0), (9.5, -13.6, 2.0), lens=34)

    elif name == "tyler":
        yard(bg=(0.6, 0.66, 0.78))
        D = dale((-1.8, 1.25, roofz(1.25)), 0)
        frisbee(D["hands"][1], (0, -0.1, -0.1), s=0.8)
        Ty = kid((-9.0, -3.0, 0), -130)
        talk(Ty, f(0.05), f(0.45), rate=4); K(Ty["arms"][1], "rotation_euler", f(0.05), (R(-150), 0, 0))
        b1 = bubble("CAN I HAVE MY\nFRISBEE BACK?", (-9.0, -3.2, 2.4), col=BLUE, w=2.6, h=0.8, ts=0.24, rot=-30); appear_at(b1, f(0.08)); hide_from(b1, f(0.55))
        talk(D, f(0.55), f(0.95), rate=5); expr(D, f(0.55), eyes="closed")
        b2 = bubble("TYLER,\nI AM IN HELL.", (-1.6, -0.9, 4.3), col=RED, w=2.0, h=0.9, ts=0.28); appear_at(b2, f(0.57))
        caps3("THE NEIGHBOR\nKID", "\"CAN I HAVE MY\nFRISBEE BACK?\"", "TYLER,\nI AM IN HELL", (WHITE, BLUE, RED), cuts=(0.15, 0.55))
        cam_key(c, 1, (-12.0, -7.0, 2.0), (-8.0, -2.0, 2.0), lens=26); cam_key(c, f(0.52), (-12.0, -7.0, 2.2), (-6.0, -1.0, 3.0), lens=26)
        cam_key(c, f(0.54), (-3.6, -4.0, 5.2), (-1.8, 1.25, 5.6), lens=28, kind="CONSTANT"); cam_key(c, N, (-3.0, -3.6, 5.4), (-1.8, 1.0, 5.4), lens=28)

    elif name == "sundown":
        yard(bg=DUSK, sun=True)
        y0 = 3.6; z0 = roofz(y0)
        D = dale((0, 0, 0), 180); sit(D, (-0.6, y0, z0), 180)
        frisbee(D["hands"][0], (0, -0.1, -0.1), s=0.8)
        Cw = crow((0.6, y0, z0 + 0.05), 180, s=0.9)
        cn = can(None, (0.6, y0 - 0.4, z0 + 0.6)); K(cn, "location", f(0.25), (0.6, y0 - 0.4, z0 + 0.6)); K(cn, "location", f(0.38), (-0.4, y0 - 0.3, z0 + 1.1))
        can(Cw["root"], (0.0, -0.35, 0.5))
        fz = text("*PSHHT*", 0.3, WHITE, (0.4, y0 - 1.0, z0 + 1.6), extrude=0.02); appear_at(fz, f(0.15)); hide_from(fz, f(0.3))
        arms(D, f(0.38), r=(70, 0))
        caps3("SUNDOWN", "OVER THE\nWALGREENS", "NOT BAD\nFOR SHIT", (GOLD, RED, WHITE), cuts=(0.2, 0.55))
        cam_key(c, 1, (0.2, -0.6, 7.2), (1.5, 30.0, 4.0), lens=24); cam_key(c, N, (0.2, -1.6, 7.4), (1.5, 30.0, 4.6), lens=22)

    elif name == "comeback":
        yard(bg=(0.45, 0.4, 0.55))
        D = dale((-1.6, 1.25, roofz(1.25)), 0)
        frisbee(D["hands"][1], (0, -0.1, -0.1), s=0.8)
        Ld = ladder((9.0, -8.0, 0), 0, 90)
        run(Ld, 1, f(0.35), (9.0, -8.0, 0), (-2.0, -1.05, 0), hop=0.2, rate=5)
        K(Ld["root"], "rotation_euler", f(0.35), (0, 0, R(90))); K(Ld["root"], "rotation_euler", f(0.42), (R(-20), 0, 0))
        mouth_go(Ld["mouth"], f(0.5), f(0.95), rate=5, amt=2.2)
        b = bubble("sorry, man.\nI PANICKED LIKE A\nGODDAMN IDIOT", (0.9, -1.6, 2.8), col=INK, w=2.8, h=1.1, ts=0.22); appear_at(b, f(0.55))
        nb = text("NOBODY PICKED\nIT UP", 0.3, WHITE, (5.0, -6.0, 2.2), extrude=0.03); appear_at(nb, f(0.12)); hide_from(nb, f(0.4))
        caps3("THE LADDER\nCOMES BACK", "NOBODY\nPICKED IT UP", "PANICKED LIKE A\nGODDAMN IDIOT", (WHITE, SILVER, RED), cuts=(0.2, 0.5))
        cam_key(c, 1, (2.0, -12.0, 3.0), (2.0, -3.0, 1.6), lens=24); cam_key(c, f(0.45), (0.8, -5.6, 3.6), (-1.8, 0.0, 3.6), lens=28)
        cam_key(c, N, (0.6, -5.0, 3.8), (-1.8, 0.0, 3.8), lens=30)

    elif name == "climbdown":
        yard(bg=(0.45, 0.4, 0.55))
        Ld = ladder(LBASE, -20)
        wiggle(Ld["root"], 1, N, axis=1, amt=3, rate=2, base=(R(-20), 0, 0))
        ladder_cry(Ld, f(0.1), N)
        D = dale((-2.0, -0.05, 2.75), 0, tears=True)
        fr_ = frisbee(D["hands"][1], (0, -0.1, -0.1), s=0.8)
        K(D["root"], "location", 1, (-2.0, 0.05, 2.75)); K(D["root"], "location", N, (-2.0, -1.4, 0.35))
        for k, fr in enumerate(range(1, N, 8)):
            K(D["legs"][0], "rotation_euler", fr, (R(30 if k % 2 else 5), 0, 0)); K(D["legs"][1], "rotation_euler", fr, (R(5 if k % 2 else 30), 0, 0))
        arms(D, 1, l=(60, 10), r=(60, 10))
        cry(D, f(0.55), N)
        bb = text("THE BIG BABY", 0.35, (0.4, 0.7, 1.0), (0.2, -1.6, 1.0), extrude=0.03); appear_at(bb, f(0.75))
        caps3("EVERY RUNG\nSHAKING", "THE LADDER\nCRIES", "SO DOES DALE,\nA LITTLE", (WHITE, (0.4, 0.7, 1.0), (0.4, 0.7, 1.0)), cuts=(0.3, 0.6))
        cam_key(c, 1, (1.6, -5.6, 3.8), (-2.0, -0.2, 3.6), lens=28); cam_key(c, N, (1.0, -6.0, 1.6), (-2.0, -1.0, 1.4), lens=28)

    elif name == "throw":
        yard(bg=(0.45, 0.4, 0.55))
        Ld = ladder(LBASE, -20)
        D = dale((-3.6, -2.6, 0), -90)
        Ty = kid((-10.0, -2.0, 0), -90)
        arms(D, 1, r=(20, -40)); arms(D, f(0.12), r=(90, 60), kind="LINEAR")
        Fr = frisbee(None, (-4.2, -2.8, 1.2), faced=True, s=0.9)
        mo = Fr["mouth"]; K(mo, "scale", f(0.14), big(mo, 4.0), "CONSTANT")
        pts = [(f(0.12), (-4.2, -2.8, 1.2)), (f(0.35), (-8.0, -2.4, 4.0)), (f(0.5), (-10.5, -1.0, 6.5)),
               (f(0.68), (-6.0, 1.5, 7.0)), (f(0.82), (-1.0, 0.8, 5.0)), (f(0.88), (-0.8, 0.55, 4.12))]
        for fr, p in pts: K(Fr["root"], "location", fr, p, "LINEAR")
        for fr in range(f(0.12), f(0.88), 2): K(Fr["root"], "rotation_euler", fr, (0, 0, R(fr * 40)), "LINEAR")
        K(Fr["root"], "rotation_euler", f(0.9), (0, 0, 0))
        wh = text("WHEEEE!", 0.6, ORANGE, (-8.0, -1.0, 7.4), extrude=0.04); appear_at(wh, f(0.3)); hide_from(wh, f(0.7))
        K(Ty["arms"][1], "rotation_euler", f(0.35), (R(-170), 0, 0))
        expr(D, f(0.88), eyes="wide", mouth="huge")
        caps3("A PERFECT\nTHROW", "OVER THE\nFENCE", "RIGHT BACK IN\nTHE DAMN GUTTER", (WHITE, ORANGE, RED), cuts=(0.25, 0.6))
        cam_key(c, 1, (-4.0, -11.0, 2.2), (-5.5, -2.0, 1.8), lens=24); cam_key(c, f(0.5), (-4.0, -13.0, 4.0), (-6.0, -1.0, 5.0), lens=22)
        cam_key(c, f(0.82), (-1.2, -4.0, 4.6), (-0.8, 0.6, 4.2), lens=28); cam_key(c, N, (-1.1, -3.2, 4.4), (-0.8, 0.6, 4.1), lens=32)

    finalize_caps()
    sc = bpy.context.scene; cam = sc.camera
    for a, k in pending:
        f0, f1 = a[0], a[1]; amp = k.get("amp", 0.08); rnd = random.Random(7)
        for fr in range(f0, f1 + 1, 2):
            sc.frame_set(fr); base = cam.location.copy(); kk = 1 - (fr - f0) / max(1, f1 - f0)
            cam.location = (base.x + rnd.uniform(-1, 1) * amp * kk, base.y, base.z + rnd.uniform(-1, 1) * amp * kk)
            cam.keyframe_insert("location", frame=fr)
        sc.frame_set(f1 + 2); cam.keyframe_insert("location", frame=f1 + 2)
    sc.frame_set(1)
    return N


if __name__ == "__main__":
    import bpy
    k = int(sys.argv[1]); N = int(sys.argv[2]); out = sys.argv[3]
    build(SHOTS[k][1], N)
    from kit import render_frames
    render_frames(out, N)
