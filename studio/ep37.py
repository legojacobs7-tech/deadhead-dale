"""Episode 37: Bingo Night."""
import sys, random, math
sys.path.insert(0, "/home/claude/deadhead-dale/studio")

S = ["It's bingo night at the VFW hall in Dubuque, and Dale's got one card and one dauber, like a goddamn rookie.",
     "Next to him, Marge, the eighty-four-year-old who opened his pickle jar, is playing forty cards with her eyes shut and a cigarette going, not giving a single shit.",
     "The caller is a ping-pong ball with a tiny microphone, and it keeps calling its own number, the self-centered little prick.",
     "Dale's dauber is so damn nervous it pees purple ink down his arm every time a number gets called.",
     "Marge wins a ham. Marge wins a toaster. Marge wins a timeshare in Branson and doesn't even look up, the ruthless old buzzard.",
     "Dale needs O-seventy-one. The ball calls O-seventeen, and Dale yells BINGO so loud the ham falls off the table.",
     "False bingo. The hall goes dead quiet, and Marge stubs her cigarette out on his card, slow as hell.",
     "By VFW law, six grandmas carry him out the back door like a canoe and chuck his fat ass in a snowbank.",
     "Across the street, the Elks Lodge is having bingo too, and over there, the balls are bowling balls and the daubers are paint rollers.",
     "The caller is a moose head on the wall that still thinks it's alive, and nobody has the balls to tell him.",
     "Dale wins nine games straight. A jet ski. A fax machine. A live alpaca named Doreen who spits right in his face, the ungrateful bitch.",
     "But it doesn't feel right. The bikers over there are nice to him, and that's no damn fun.",
     "So he drags the jet ski and Doreen back across the street through the goddamn snow.",
     "Marge stares at him for a long time. Then she slides one card his way, and Doreen spits on her.",
     "Marge spits right back, dead center, and now they're best friends, which scares the shit out of everybody.",
     "Last game, Dale needs one number. The ping-pong ball calls its own number again, and Marge wins another fucking ham.",
     "Next Tuesday at seven, Dale ties Doreen up by the door, cracks his knuckles, and walks in."]

SHOTS = [(i, n) for i, n in enumerate(["vfw", "marge", "caller", "dauber", "wins", "bingo", "false", "canoe", "elks", "moose",
                                       "doreen", "nice", "drag", "stare", "bff", "ham", "tuesday"])]

SFX = {"vfw": [(0.05, "steps", 0.35), (0.7, "dauber", 0.6)],
       "marge": [(0.25, "dauber", 0.5), (0.5, "dauber", 0.5)],
       "caller": [(0.05, "bingocage", 0.6), (0.4, "boing", 0.4), (0.85, "rimshot", 0.35)],
       "dauber": [(0.2, "gurgle", 0.3), (0.55, "splat", 0.45), (0.85, "squeak", 0.3)],
       "wins": [(0.08, "ding", 0.35), (0.35, "ding", 0.35), (0.62, "tada", 0.4)],
       "bingo": [(0.4, "bingocage", 0.4), (0.7, "thud", 0.6)],
       "false": [(0.05, "scratch", 0.4), (0.15, "gasp", 0.4), (0.68, "sob", 0.3)],
       "canoe": [(0.08, "exitdoor", 0.5), (0.4, "steps", 0.4), (0.8, "snowbank", 0.9)],
       "elks": [(0.1, "slam", 0.3), (0.45, "bowling", 0.7), (0.8, "roller", 0.5)],
       "moose": [(0.1, "moo", 0.5), (0.7, "laugh", 0.3)],
       "doreen": [(0.1, "party", 0.35), (0.32, "horn", 0.3), (0.5, "beep", 0.4), (0.82, "spit", 0.9)],
       "nice": [(0.4, "applause", 0.3), (0.85, "trombone", 0.3)],
       "drag": [(0.05, "snowsteps", 0.6), (0.5, "dresserdrag", 0.4)],
       "stare": [(0.1, "whoosh", 0.3), (0.6, "whoosh", 0.3), (0.82, "spit", 0.9)],
       "bff": [(0.08, "spit", 0.9), (0.4, "gasp", 0.4), (0.7, "kiss", 0.35)],
       "ham": [(0.05, "bingocage", 0.5), (0.42, "boing", 0.4), (0.75, "tada", 0.35)],
       "tuesday": [(0.05, "snowsteps", 0.4), (0.4, "punch", 0.3), (0.85, "slam", 0.5)]}

PANEL = (0.62, 0.42, 0.24); DPANEL = (0.4, 0.26, 0.15); FLOOR = (0.72, 0.65, 0.5); RED = (0.85, 0.12, 0.1); BLUE = (0.15, 0.25, 0.6)
GOLD = (0.95, 0.75, 0.15); PINK = (1.0, 0.55, 0.65); PURPLE = (0.55, 0.15, 0.75); HAM = (0.95, 0.55, 0.55); SNOW = (0.93, 0.95, 0.98)
NIGHT = (0.05, 0.06, 0.14); STEEL = (0.75, 0.77, 0.8); ALP = (0.97, 0.94, 0.86); LEATHER = (0.12, 0.1, 0.1); MOOSE = (0.38, 0.24, 0.12)
ANTLER = (0.85, 0.78, 0.6); GREEN = (0.15, 0.55, 0.25); LIME = (0.5, 1.0, 0.3); TEAL = (0.1, 0.7, 0.75)


def build(name, N):
    import bpy
    from kit import (reset, person, cam_key, arms, walk, expr, talk, face, appear_at, hide_from, K, box, ball, mat,
                     cyl, cone, plane, text, empty, R, WHITE, BLACK, SKIN, BOOT, BROWN, MOUTH, sign, confetti, sparks,
                     trucker, cry, SKIN)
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

    # ---------------------------------------------------------------- characters / props
    def dale(loc=(0, 0, 0), rot=0):
        D = person("dale"); D["root"].location = loc; face(D, rot); return D

    def marge(loc, rot=0, cig=True):
        P = person("marge", shirt=PINK, pants=(0.45, 0.35, 0.6), hat=None, belly=False, mustache=False, hair=(0.78, 0.78, 0.8))
        ball((1.0, 0.95, 0.55), (0.78, 0.78, 0.8), (0, 0.08, 0.72), P["neck"], sub=2)
        for x in (-0.15, 0.15): box((0.2, 0.03, 0.14), (0.3, 0.3, 0.3), (x, -0.42, 0.4), P["neck"])
        if cig:
            cg = empty("cig", P["neck"], (0.12, -0.5, 0.1))
            cyl(0.03, 0.3, WHITE, (0.1, -0.05, 0), cg, rot=(0, R(80), R(-20)), verts=6)
            ball((0.05, 0.05, 0.05), (1.0, 0.4, 0.1), (0.25, -0.1, -0.02), cg); P["cig"] = cg
        P["root"].location = loc; face(P, rot); return P

    def smoke(f0, f1, origin, n=5, seed=2):
        rnd = random.Random(seed)
        for k in range(n):
            o = ball((0.12, 0.12, 0.12), (0.85, 0.85, 0.85), origin); ox, oy, oz = origin
            K(o, "scale", 1, (0, 0, 0), "CONSTANT")
            for fr in range(f0 + k * 9, f1, 45):
                x0 = ox + rnd.uniform(-0.1, 0.1)
                K(o, "location", fr, (x0, oy, oz), "LINEAR"); K(o, "scale", fr, (0.06, 0.06, 0.06), "LINEAR")
                K(o, "location", fr + 44, (x0 + 0.3, oy, oz + 1.4), "LINEAR"); K(o, "scale", fr + 44, (0.3, 0.3, 0.3), "LINEAR")
                K(o, "scale", fr + 45, (0, 0, 0), "CONSTANT")

    def granny(loc, rot=0, seed=0):
        rnd = random.Random(seed)
        hair = rnd.choice([(0.85, 0.85, 0.88), (0.7, 0.72, 0.8), (0.95, 0.9, 0.95)])
        P = person("gran", shirt=rnd.choice([(0.4, 0.6, 0.8), (0.6, 0.3, 0.5), (0.3, 0.6, 0.4), (0.85, 0.7, 0.3)]), pants=(0.35, 0.3, 0.45),
                   hat=None, belly=rnd.random() < 0.4, mustache=False, hair=hair)
        ball((0.95, 0.9, 0.5), hair, (0, 0.08, 0.72), P["neck"], sub=2)
        P["root"].location = loc; face(P, rot); return P

    def biker(loc, rot=0, seed=0):
        rnd = random.Random(seed)
        P = person("biker", shirt=rnd.choice([(0.3, 0.3, 0.32), WHITE, (0.5, 0.15, 0.1)]), pants=(0.12, 0.12, 0.18), hat=None, belly=True,
                   mustache=True, hair=(0.2, 0.15, 0.1), skin=rnd.choice([(0.92, 0.65, 0.48), (0.7, 0.48, 0.32)]))
        box((1.0, 0.66, 0.95), LEATHER, (0, 0.02, 0.38), P["torso"]); box((0.45, 0.68, 0.95), rnd.choice([(0.3, 0.3, 0.32), WHITE]), (0, 0.0, 0.38), P["torso"])
        box((0.5, 0.06, 0.45), (0.55, 0.45, 0.4), (0, -0.42, -0.05), P["neck"])  # beard
        box((0.88, 0.82, 0.2), rnd.choice([RED, BLACK, BLUE]), (0, 0.02, 0.74), P["neck"])  # bandana
        P["root"].location = loc; face(P, rot); return P

    def card(loc=(0, 0, 0), parent=None, rot=(0, 0, 0), s=1.0, dots=0, seed=1):
        g = empty("card", parent, loc); g.rotation_euler = rot; g.scale = (s, s, s)
        box((0.9, 1.1, 0.02), WHITE, (0, 0, 0), g); box((0.9, 0.2, 0.025), RED, (0, 0.45, 0), g)
        for i in range(6): box((0.01, 0.9, 0.025), (0.4, 0.4, 0.4), (-0.45 + i * 0.18, -0.1, 0), g)
        for j in range(6): box((0.9, 0.01, 0.025), (0.4, 0.4, 0.4), (0, 0.35 - j * 0.18, 0), g)
        rnd = random.Random(seed)
        for k in range(dots):
            box((0.12, 0.12, 0.03), PURPLE, (-0.36 + rnd.randint(0, 4) * 0.18, 0.26 - rnd.randint(0, 4) * 0.18, 0.01), g)
        return g

    def dauber(loc=(0, 0, 0), parent=None, s=1.0, face_=False, rot=(0, 0, 0)):
        g = empty("dauber", parent, loc); g.scale = (s, s, s); g.rotation_euler = rot
        cyl(0.12, 0.5, PURPLE, (0, 0, 0.25), g, verts=10); cyl(0.13, 0.1, (0.9, 0.9, 0.95), (0, 0, 0.55), g, verts=10)
        cyl(0.1, 0.05, (0.35, 0.05, 0.5), (0, 0, 0.0), g, verts=10)
        out = dict(root=g)
        if face_:
            for x in (-0.05, 0.05): box((0.05, 0.03, 0.07), WHITE, (x, -0.12, 0.38), g); box((0.025, 0.03, 0.035), BLACK, (x, -0.135, 0.37), g)
            mo = box((0.08, 0.03, 0.03), BLACK, (0, -0.12, 0.28), g); out["mouth"] = mo
        return out

    def pingpong(loc=(0, 0, 0), s=1.0):
        g = empty("pp", None, loc); g.scale = (s, s, s)
        ball((0.6, 0.6, 0.6), (1.0, 0.98, 0.92), (0, 0, 0), g, sub=2)
        tx = text("17", 0.18, RED, (0, -0.31, 0.1), g, extrude=0.01)
        for x in (-0.1, 0.1): box((0.06, 0.03, 0.09), BLACK, (x, -0.29, -0.04), g)
        mo = box((0.12, 0.03, 0.03), MOUTH, (0, -0.29, -0.14), g); mo["_s"] = (0.12, 0.03, 0.03)
        mic = empty("mic", g, (0.22, -0.3, -0.12)); cyl(0.015, 0.2, BLACK, (0, 0, -0.1), mic, verts=6); ball((0.06, 0.06, 0.08), (0.3, 0.3, 0.3), (0, 0, 0.02), mic)
        return dict(root=g, mouth=mo, num=tx)

    def cage(loc=(0, 0, 0), s=1.0):
        g = empty("cage", None, loc); g.scale = (s, s, s)
        box((1.2, 0.8, 0.8), (0.75, 0.6, 0.3), (0, 0, 0.4), g)
        wheel = empty("wheel", g, (0, 0, 1.3))
        for k in range(6): box((0.04, 0.04, 1.0), GOLD, (0, 0, 0), wheel, rot=(0, R(k * 30), 0))
        cyl(0.5, 0.6, (0.9, 0.9, 0.95), (0, 0, 0), wheel, rot=(0, R(90), 0), verts=8).display_type = "WIRE"
        for k in range(5): ball((0.12, 0.12, 0.12), WHITE, (math.cos(k) * 0.25, 0, -0.2 + math.sin(k) * 0.15), wheel)
        return dict(root=g, wheel=wheel)

    def board(loc, label="BINGO", dark=False):
        g = empty("board", None, loc)
        box((5.2, 0.15, 2.6), (0.1, 0.1, 0.12), (0, 0, 0), g)
        for i, L in enumerate("BINGO"): text(L, 0.4, GOLD, (-2.1, -0.1, 0.95 - i * 0.45), g, extrude=0.02)
        rnd = random.Random(3)
        for i in range(5):
            for j in range(15):
                on = rnd.random() < 0.3
                box((0.2, 0.05, 0.2), (1.0, 0.85, 0.3) if on else (0.3, 0.3, 0.32), (-1.6 + j * 0.26, -0.1, 0.95 - i * 0.45), g)
        return g

    def flag(loc, s=1.0):
        g = empty("flag", None, loc); g.scale = (s, s, s)
        for k in range(7): box((1.8, 0.05, 0.14), RED if k % 2 == 0 else WHITE, (0, 0, -k * 0.14), g)
        box((0.75, 0.06, 0.56), BLUE, (-0.52, -0.01, -0.21), g)
        return g

    def vfw():
        reset((0.3, 0.22, 0.15))
        plane((60, 60), FLOOR)
        for x in range(-15, 16): box((0.02, 60, 0.005), (0.62, 0.55, 0.42), (x * 0.9, 0, 0.003))
        box((30, 0.3, 8), PANEL, (0, 7, 4)); box((0.3, 30, 8), PANEL, (-9, 0, 4)); box((0.3, 30, 8), PANEL, (9, 0, 4))
        for x in range(-14, 15): box((0.06, 0.32, 8), DPANEL, (x * 0.7, 6.98, 4))
        sign("VFW POST 9663", (0, 6.8, 6.4), size=(5.0, 0.1, 0.9), color=(0.12, 0.2, 0.5), tsize=0.55)
        board((-4.0, 6.75, 3.8)); flag((4.2, 6.8, 4.6))

    def btable(loc, w=4.0, d=1.0):
        g = empty("bt", None, loc)
        box((w, d, 0.08), (0.9, 0.9, 0.88), (0, 0, 0.92), g)
        for x in (-w / 2 + 0.15, w / 2 - 0.15): box((0.06, d * 0.8, 0.9), STEEL, (x, 0, 0.46), g)
        return g

    def chairs_sit(P, loc):
        P["root"].location = loc
        for lp in P["legs"]: lp.rotation_euler = (R(85), 0, 0)

    def ham(loc, parent=None, s=1.0):
        g = empty("ham", parent, loc); g.scale = (s, s, s)
        ball((0.6, 0.5, 0.45), HAM, (0, 0, 0.22), g, sub=2); cyl(0.06, 0.35, WHITE, (0.35, 0, 0.3), g, rot=(0, R(70), 0), verts=6)
        for k in range(3): box((0.62, 0.02, 0.03), (0.8, 0.35, 0.3), (0, -0.25, 0.12 + k * 0.1), g, rot=(0, R(30), 0))
        return g

    def toaster(loc, parent=None, s=1.0):
        g = empty("toaster", parent, loc); g.scale = (s, s, s)
        box((0.6, 0.35, 0.4), STEEL, (0, 0, 0.2), g)
        for x in (-0.12, 0.12): box((0.08, 0.25, 0.02), BLACK, (x, 0, 0.41), g)
        return g

    def jetski(loc, rot=0, s=1.0):
        g = empty("jetski", None, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s, s, s)
        box((0.9, 2.4, 0.5), TEAL, (0, 0, 0.35), g); cone(0.45, 0.1, 0.8, TEAL, (0, -1.5, 0.35), g, rot=(R(90), 0, 0), verts=4)
        box((0.6, 1.0, 0.3), BLACK, (0, 0.4, 0.7), g); box((0.8, 0.08, 0.08), BLACK, (0, -0.4, 1.05), g)
        box((0.08, 0.08, 0.4), BLACK, (0, -0.4, 0.85), g)
        return g

    def fax(loc, parent=None, s=1.0):
        g = empty("fax", parent, loc); g.scale = (s, s, s)
        box((0.7, 0.55, 0.3), (0.85, 0.85, 0.82), (0, 0, 0.15), g); box((0.5, 0.05, 0.4), WHITE, (0, 0.2, 0.45), g, rot=(R(-20), 0, 0))
        box((0.3, 0.2, 0.05), BLACK, (0.15, -0.15, 0.31), g)
        return g

    def alpaca(loc, rot=0, s=1.0):
        g = empty("alpaca", None, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s, s, s)
        body = empty("ab", g, (0, 0, 0))
        ball((0.9, 1.4, 0.9), ALP, (0, 0, 1.2), body, sub=2)
        for x in (-0.25, 0.25):
            for y in (-0.45, 0.45): box((0.16, 0.16, 0.9), ALP, (x, y, 0.45), body); box((0.17, 0.17, 0.1), (0.3, 0.25, 0.2), (x, y, 0.03), body)
        neck = empty("aneck", body, (0, -0.55, 1.5))
        box((0.35, 0.35, 1.1), ALP, (0, 0, 0.5), neck)
        hd = empty("ahead", neck, (0, -0.1, 1.15))
        box((0.42, 0.55, 0.38), ALP, (0, -0.1, 0), hd); ball((0.5, 0.45, 0.35), ALP, (0, 0.05, 0.22), hd)
        box((0.3, 0.2, 0.22), (0.85, 0.78, 0.7), (0, -0.42, -0.06), hd)
        for x in (-0.14, 0.14):
            box((0.08, 0.04, 0.08), BLACK, (x, -0.36, 0.08), hd); box((0.08, 0.08, 0.28), ALP, (x, 0.12, 0.32), hd, rot=(0, R(x * 60), 0))
        mo = box((0.14, 0.03, 0.03), BLACK, (0, -0.53, -0.1), hd); mo["_s"] = (0.14, 0.03, 0.03)
        box((0.12, 0.12, 0.08), PINK, (0, -0.1, 0.4), hd)  # little bow
        tag = text("DOREEN", 0.12, RED, (0, -0.37, -0.25), neck, extrude=0.01)
        return dict(root=g, body=body, neck=neck, head=hd, mouth=mo)

    def spit(f0, f1, a, b, n=5, col=(0.85, 0.95, 1.0)):
        for k in range(n):
            o = ball((0.12, 0.12, 0.12), col, a); K(o, "scale", 1, (0, 0, 0), "CONSTANT")
            t0 = f0 + k
            K(o, "scale", t0 - 1, (0, 0, 0), "CONSTANT"); K(o, "scale", t0, (0.12, 0.12, 0.12), "CONSTANT")
            mid = tuple((a[i] + b[i]) / 2 + (0.35 if i == 2 else 0) for i in range(3))
            K(o, "location", t0, a, "LINEAR"); K(o, "location", t0 + (f1 - f0) // 2, mid, "LINEAR"); K(o, "location", t0 + (f1 - f0), b, "LINEAR")
            K(o, "scale", t0 + (f1 - f0) + 1, (0, 0, 0), "CONSTANT")
        sp = empty("splash", None, b)
        for k in range(6):
            d = box((0.08, 0.08, 0.08), col, (math.cos(k) * 0.25, -0.05, math.sin(k) * 0.25), sp)
        appear_at(sp, f1 + n, pop=True)
        return sp

    def moosehead(loc, s=1.0):
        g = empty("moose", None, loc); g.scale = (s, s, s)
        box((1.2, 0.15, 1.4), (0.5, 0.32, 0.18), (0, 0.15, 0), g)  # plaque
        hd = empty("mh", g, (0, -0.3, 0))
        box((0.9, 0.8, 0.9), MOOSE, (0, 0, 0.1), hd); box((0.7, 1.0, 0.6), MOOSE, (0, -0.7, -0.15), hd)
        box((0.5, 0.1, 0.3), (0.2, 0.12, 0.06), (0, -1.2, -0.05), hd)
        for x in (-0.25, 0.25): box((0.1, 0.05, 0.12), BLACK, (x, -0.42, 0.35), hd)
        jaw = empty("mj", hd, (0, -0.3, -0.45)); box((0.55, 0.9, 0.15), (0.25, 0.15, 0.08), (0, -0.4, 0), jaw)
        for sx in (-1, 1):
            a = empty("ant", hd, (sx * 0.45, 0, 0.5))
            box((0.9, 0.15, 0.08), ANTLER, (sx * 0.45, 0, 0), a); box((1.0, 0.15, 0.5), ANTLER, (sx * 1.0, 0, 0.3), a)
            for k in range(4): box((0.08, 0.1, 0.4), ANTLER, (sx * (0.6 + k * 0.22), 0, 0.65), a)
        box((0.3, 0.35, 0.3), (0.3, 0.2, 0.1), (0, -0.2, -0.55), hd)  # bell
        return dict(root=g, head=hd, jaw=jaw)

    def moose_talk(M, f0, f1, rate=5):
        for fr in range(f0, f1, rate):
            K(M["jaw"], "rotation_euler", fr, (R(25 if (fr // rate) % 2 == 0 else 0), 0, 0), "CONSTANT")
        K(M["jaw"], "rotation_euler", f1, (0, 0, 0), "CONSTANT")

    def elks():
        reset((0.15, 0.1, 0.08))
        plane((60, 60), (0.55, 0.38, 0.25))
        box((30, 0.3, 8), DPANEL, (0, 7, 4)); box((0.3, 30, 8), DPANEL, (-9, 0, 4)); box((0.3, 30, 8), DPANEL, (9, 0, 4))
        sign("ELKS LODGE", (0, 6.8, 6.4), size=(4.0, 0.1, 0.9), color=(0.45, 0.1, 0.45), tcol=GOLD, tsize=0.55)
        board((4.0, 6.75, 3.6))

    def street(snowbank=True):
        reset(NIGHT)
        plane((160, 160), SNOW)
        plane((60, 8), (0.3, 0.3, 0.33), (0, 0, 0.01))
        for x in range(-24, 25, 4): box((1.6, 0.2, 0.01), GOLD, (x, 0, 0.02))
        rnd = random.Random(4)
        for i in range(70): box((0.15, 0.15, 0.15), (1, 1, 0.9), (rnd.uniform(-40, 40), 70, rnd.uniform(6, 50)))
        # VFW (near side, y=-9) and Elks (far side, y=+9)
        v = empty("vfwb", None, (-3, 9, 0))
        box((10, 6, 5), PANEL, (0, 3, 2.5), v); box((10.4, 6.4, 0.4), (0.3, 0.2, 0.12), (0, 3, 5.1), v)
        sign("VFW", (0, -0.1, 3.9), size=(2.4, 0.1, 0.8), color=(0.12, 0.2, 0.5), tsize=0.55, parent=v)
        box((1.4, 0.1, 2.4), (0.3, 0.18, 0.1), (0, -0.05, 1.2), v)
        for x in (-3.5, 3.5): box((1.8, 0.1, 1.2), (1.0, 0.85, 0.45), (x, -0.05, 2.4), v)
        e = empty("elksb", None, (12, 9, 0))
        box((10, 6, 6), (0.55, 0.5, 0.48), (0, 3, 3), e)
        sign("ELKS LODGE", (0, -0.1, 4.6), size=(4.0, 0.1, 0.9), color=(0.45, 0.1, 0.45), tcol=GOLD, tsize=0.5, parent=e)
        box((1.6, 0.1, 2.4), (0.3, 0.18, 0.1), (0, -0.05, 1.2), e)
        for x in (-3.0, 3.0): box((1.8, 0.1, 1.2), (1.0, 0.85, 0.45), (x, -0.05, 2.4), e)
        for k in range(5): box((0.8, 2.0, 1.1), (0.15, 0.15, 0.18), (7 + k * 1.1, 5.0, 0.6))  # motorcycles-ish
        if snowbank:
            box((6, 2.2, 1.3), SNOW, (-6.0, 4.6, 0.55)); ball((3.2, 2.4, 1.8), SNOW, (-5.0, 4.6, 0.8))

    def snowfall(f0, f1, cx, cy, w=14, d=8, top=8, n=70, seed=6):
        rnd = random.Random(seed)
        for i in range(n):
            x = cx + rnd.uniform(-w / 2, w / 2); y = cy + rnd.uniform(-d / 2, d / 2); z0 = rnd.uniform(0, top)
            o = box((0.08, 0.08, 0.08), WHITE, (x, y, z0))
            K(o, "location", f0, (x, y, z0), "LINEAR"); K(o, "location", f1, (x - 1.2, y, z0 - 3), "LINEAR")

    def ink(f0, f1, hand_obj, n=6):
        for k in range(n):
            o = box((0.06, 0.06, 0.12), PURPLE, (0, 0, 0)); o.parent = hand_obj
            K(o, "scale", 1, (0, 0, 0), "CONSTANT")
            for fr in range(f0 + k * 4, f1, 24):
                K(o, "location", fr, (0, 0, -0.05), "LINEAR"); K(o, "scale", fr, (0.06, 0.06, 0.12), "CONSTANT")
                K(o, "location", fr + 20, (0, 0.05, 0.75), "LINEAR"); K(o, "scale", fr + 21, (0, 0, 0), "CONSTANT")

    # standard bingo-table layout
    def bingo_row(dale_loc=(0.6, 1.0, 0.0), marge_loc=(-0.6, 1.0, 0.0), n_cards=40, extra=True):
        btable((0, 0.4, 0), w=5.0)
        D = dale((0, 0, 0), 0); chairs_sit(D, dale_loc)
        M = marge((0, 0, 0), 0); chairs_sit(M, marge_loc)
        card((dale_loc[0], 0.25, 0.97), rot=(0, 0, 0), s=0.9, dots=2, seed=5)
        rnd = random.Random(8)
        for k in range(min(n_cards, 40)):
            i, j = k % 8, k // 8
            card((marge_loc[0] - 1.8 + i * 0.35 + rnd.uniform(-0.05, 0.05), 0.55 - j * 0.12, 0.97 + k * 0.006), rot=(0, 0, R(rnd.uniform(-15, 15))), s=0.45, dots=rnd.randint(3, 10), seed=k)
        if extra:
            for k, (x, sd) in enumerate(((-3.5, 1), (3.2, 2))):
                G = granny((0, 0, 0), 0, seed=sd + 7); chairs_sit(G, (x, 1.0, 0))
        return D, M

    # ---------------------------------------------------------------- shots
    if name == "vfw":
        vfw()
        for y in (3.0,): btable((0, y, 0), w=8.0)
        for k, x in enumerate((-3.0, -1.5, 1.5, 3.0)):
            G = granny((0, 0, 0), 0, seed=k); chairs_sit(G, (x, 3.6, 0)); face(G, 180)
        D = dale((0, -3.5, 0), 0)
        walk(D, 1, f(0.4), (0, -4.0, 0), (0, -0.2, 0), step=6)
        cd = card((0, 0, 0), s=0.6); cd.parent = D["hands"][0]; cd.location = (0, -0.1, -0.2); cd.rotation_euler = (R(90), 0, 0)
        db = dauber((0, 0, 0), s=0.8); db["root"].parent = D["hands"][1]; db["root"].location = (0, -0.05, -0.1)
        arms(D, f(0.45), l=(70, 0), r=(70, 0))
        one = text("1 CARD\n1 DAUBER", 0.3, WHITE, (0.9, -0.6, 2.5), extrude=0.03); appear_at(one, f(0.55))
        caps3("BINGO NIGHT", "VFW HALL,\nDUBUQUE", "LIKE A GODDAMN\nROOKIE", (GOLD, WHITE, RED), cuts=(0.28, 0.55))
        cam_key(c, 1, (0, -10.0, 3.2), (0, 2, 2.6), lens=24); cam_key(c, N, (0.4, -4.6, 2.6), (0.2, 0, 1.9), lens=28)

    elif name == "marge":
        vfw()
        D, M = bingo_row()
        expr(M, 1, eyes="closed")
        smoke(1, N, (-0.35, 0.3, 2.3))
        db = dauber((0, 0, 0), s=0.6); db["root"].parent = M["hands"][1]; db["root"].location = (0, 0, -0.1)
        rnd = random.Random(3)
        for fr in range(f(0.1), N, 10):
            K(M["arms"][1], "rotation_euler", fr, (R(-60 + rnd.uniform(-15, 15)), R(rnd.uniform(-30, 10)), 0), "CONSTANT")
        expr(D, f(0.4), eyes="wide")
        K(D["neck"], "rotation_euler", f(0.3), (0, 0, 0)); K(D["neck"], "rotation_euler", f(0.38), (0, 0, R(35)))
        caps3("MARGE, 84", "40 CARDS,\nEYES SHUT", "NOT GIVING\nA SINGLE SHIT", (PINK, GOLD, WHITE), cuts=(0.3, 0.62))
        cam_key(c, 1, (-0.2, -3.6, 2.6), (-0.2, 1.0, 1.7), lens=26); cam_key(c, N, (-0.7, -2.6, 2.4), (-0.7, 1.0, 1.8), lens=28)

    elif name == "caller":
        vfw()
        stage = box((4, 2.5, 0.6), DPANEL, (0, 4.5, 0.3))
        Cg = cage((1.4, 4.4, 0.6), s=1.0)
        K(Cg["wheel"], "rotation_euler", 1, (0, 0, 0)); K(Cg["wheel"], "rotation_euler", N, (0, R(720), 0), "LINEAR")
        P = pingpong((-0.3, 4.2, 1.6), s=1.6)
        for fr in range(1, N, 16): K(P["root"], "location", fr, (-0.3, 4.2, 1.6 + (0.25 if (fr // 16) % 2 else 0)))
        mouth_go(P["mouth"], f(0.08), f(0.92), rate=4, amt=3.0)
        cal = sign("\"SEVENTEEN!\"", (-0.3, 3.6, 3.3), size=(2.6, 0.1, 0.6), color=WHITE, tcol=RED, tsize=0.35); appear_at(cal, f(0.3)); hide_from(cal, f(0.55))
        cal2 = sign("\"SEVENTEEN.\nAGAIN.\"", (-0.3, 3.6, 3.4), size=(2.6, 0.1, 0.9), color=WHITE, tcol=RED, tsize=0.32); appear_at(cal2, f(0.56))
        caps3("THE CALLER", "A PING-PONG BALL", "SELF-CENTERED\nLITTLE PRICK", (WHITE, WHITE, RED), cuts=(0.22, 0.6))
        cam_key(c, 1, (0, -0.8, 2.3), (0.3, 4.2, 1.8), lens=28); cam_key(c, N, (-0.2, 0.4, 2.2), (-0.2, 4.2, 2.0), lens=30)

    elif name == "dauber":
        vfw()
        D, M = bingo_row(extra=False)
        db = dauber((0, 0, 0), s=0.9, face_=True); db["root"].parent = D["hands"][1]; db["root"].location = (0, 0, -0.1)
        arms(D, 1, r=(70, 0))
        rnd = random.Random(2)
        for fr in range(f(0.1), N, 3):
            db["root"].rotation_euler = (R(rnd.uniform(-8, 8)), R(rnd.uniform(-8, 8)), 0); db["root"].keyframe_insert("rotation_euler", frame=fr)
        ink(f(0.35), N, D["hands"][1], n=6)
        stripe = box((0.12, 0.04, 1.0), PURPLE, (0, 0, 0)); stripe.parent = D["arms"][1]; stripe.location = (0, -0.14, -0.45)
        K(stripe, "scale", 1, (0.12, 0.04, 0.01), "CONSTANT"); K(stripe, "scale", f(0.4), (0.12, 0.04, 0.01)); K(stripe, "scale", N, (0.12, 0.04, 0.7))
        expr(D, f(0.6), eyes="wide")
        caps3("THE DAUBER", "SO DAMN\nNERVOUS", "PEES PURPLE\nDOWN HIS ARM", (PURPLE, WHITE, PURPLE), cuts=(0.25, 0.5))
        cam_key(c, 1, (1.0, -2.8, 2.4), (0.7, 0.6, 1.7), lens=28); cam_key(c, N, (1.2, -2.3, 2.3), (0.7, 0.6, 1.7), lens=30)

    elif name == "wins":
        vfw()
        D, M = bingo_row()
        expr(M, 1, eyes="closed"); smoke(1, N, (-0.35, 0.3, 2.3))
        prizes = [ham((0, 0, 0), s=1.0), toaster((0, 0, 0), s=1.0)]
        for k, (o, t0) in enumerate(zip(prizes, (0.05, 0.3))):
            o.location = (-0.9 + k * 0.9, 0.2, 2.8); appear_at(o, f(t0))
            K(o, "location", f(t0), (-0.9 + k * 0.9, 0.2, 2.8)); K(o, "location", f(t0 + 0.08), (-1.4 + k * 0.7, 0.3, 1.0))
        ts = sign("BRANSON\nTIMESHARE", (-2.3, 0.0, 2.4), size=(1.6, 0.08, 0.8), color=GOLD, tcol=BLACK, tsize=0.25); appear_at(ts, f(0.55))
        for k, (lab, t0) in enumerate((("HAM", 0.05), ("TOASTER", 0.3), ("TIMESHARE", 0.55))):
            o = text("MARGE WINS\n" + lab, 0.3, WHITE, (1.3, 0.2, 3.0), extrude=0.02); appear_at(o, f(t0))
            if k < 2: hide_from(o, f(t0 + 0.24))
        expr(D, f(0.6), eyes="wide", mouth="open")
        caps3("A HAM", "A TOASTER", "RUTHLESS\nOLD BUZZARD", (HAM, (0.8, 0.85, 0.9), RED), cuts=(0.28, 0.6))
        cam_key(c, 1, (-0.3, -3.8, 2.6), (-0.3, 1.0, 1.9), lens=26); cam_key(c, N, (-0.5, -3.0, 2.5), (-0.5, 1.0, 1.9), lens=27)

    elif name == "bingo":
        vfw()
        D, M = bingo_row(extra=False)
        hm = ham((-1.6, 0.4, 0.97), s=0.8)
        o17 = sign("O-17", (0, 3.5, 3.2), size=(1.6, 0.1, 0.8), color=WHITE, tcol=RED, tsize=0.5); appear_at(o17, f(0.38))
        K(D["root"], "location", f(0.55), (0.6, 1.0, 0.0)); K(D["root"], "location", f(0.6), (0.6, 1.0, 0.6))
        for lp in D["legs"]: K(lp, "rotation_euler", f(0.55), (R(85), 0, 0)); K(lp, "rotation_euler", f(0.6), (0, 0, 0))
        arms(D, f(0.58), l=(170, 30), r=(170, 30)); expr(D, f(0.58), eyes="wide", mouth="huge")
        bg = text("BINGO!!", 1.2, RED, (0.6, 0.2, 3.7), extrude=0.08); appear_at(bg, f(0.6))
        K(hm, "location", f(0.62), (-1.6, 0.4, 0.97)); K(hm, "location", f(0.72), (-2.2, -0.4, 0.0)); K(hm, "rotation_euler", f(0.72), (R(100), 0, R(40)))
        shk(f(0.6), f(0.72), amp=0.12)
        caps3("NEEDS O-71", "THE BALL CALLS\nO-17", "BINGO!!", (GOLD, WHITE, RED), cuts=(0.3, 0.58))
        cam_key(c, 1, (0.3, -3.6, 2.4), (0.0, 1.0, 1.8), lens=26); cam_key(c, f(0.5), (0.3, -3.6, 2.4), (0.0, 1.5, 2.2), lens=26)
        cam_key(c, N, (0.0, -5.0, 2.6), (-0.3, 0.8, 2.0), lens=24)

    elif name == "false":
        vfw()
        D, M = bingo_row()
        D["root"].location = (0.6, 1.0, 0.6)
        for lp in D["legs"]: lp.rotation_euler = (0, 0, 0)
        cd = card((0.6, 0.25, 0.97), s=0.9, dots=3, seed=5)
        expr(D, 1, eyes="wide", mouth="flat")
        # Marge reaches over and stubs the cigarette
        K(M["cig"], "location", f(0.3), (0.12, -0.5, 0.1))
        cg = M["cig"]
        arms(M, f(0.4), r=(30, 10)); arms(M, f(0.6), r=(75, -40))
        stub = empty("stub", None, (0.55, 0.25, 1.0)); cyl(0.03, 0.15, WHITE, (0, 0, 0.05), stub, rot=(0, R(70), 0), verts=6)
        ball((0.1, 0.1, 0.03), (0.15, 0.15, 0.15), (0, 0, 0), stub); appear_at(stub, f(0.68), pop=False)
        hide_from(cg, f(0.66))
        smoke(f(0.68), N, (0.55, 0.25, 1.05), n=4, seed=6)
        for k in range(2):
            G = granny((0, 0, 0), 0, seed=k + 20); G["root"].location = (-2.5 + k * 5.0, 3.2, 0); face(G, 180)
        caps3("FALSE BINGO", "*DEAD QUIET*", "SLOW AS HELL", (RED, WHITE, (0.75, 0.75, 0.75)), cuts=(0.22, 0.5))
        cam_key(c, 1, (0, -4.2, 2.8), (0, 1.0, 2.1), lens=24); cam_key(c, f(0.5), (-0.6, -2.4, 2.7), (0.2, 0.5, 1.4), lens=26)
        cam_key(c, N, (-0.5, -2.0, 2.6), (0.3, 0.4, 1.2), lens=28)

    elif name == "canoe":
        street(snowbank=True)
        snowfall(1, N, -3, 3, w=14, d=8, top=8, n=70)
        rig = empty("canoe", None, (2.0, 6.0, 0))
        D = dale((0, 0, 0), 0); D["root"].parent = rig; D["root"].location = (-1.1, -0.2, 2.75); D["root"].rotation_euler = (0, R(90), 0)
        gr = []
        for k in range(6):
            x = -0.7 + (k // 2) * 0.7; y = -0.55 if k % 2 == 0 else 0.55
            G = granny((0, 0, 0), 0, seed=k + 30); G["root"].parent = rig; G["root"].location = (x, y, 0); face(G, 90)
            arms(G, 1, l=(170, 0), r=(170, 0)); gr.append(G)
            for fr in range(1, N, 6):
                K(G["legs"][0], "rotation_euler", fr, (R(25 if (fr // 6) % 2 else -25), 0, 0)); K(G["legs"][1], "rotation_euler", fr, (R(-25 if (fr // 6) % 2 else 25), 0, 0))
        law = sign("BY VFW LAW", (-3, 8.8, 6.2), size=(3.4, 0.1, 0.8), color=RED, tsize=0.45); appear_at(law, f(0.05))
        K(rig, "location", 1, (-2.6, 6.0, 0)); K(rig, "location", f(0.6), (-3.4, 3.4, 0), "LINEAR")
        K(D["root"], "location", f(0.65), (-1.1, -0.2, 2.75)); K(D["root"], "location", f(0.72), (-1.8, 0.6, 4.8)); K(D["root"], "location", f(0.8), (-2.6, 1.2, 2.3))
        K(D["root"], "rotation_euler", f(0.65), (0, R(90), 0)); K(D["root"], "rotation_euler", f(0.8), (0, R(180), 0))
        sparks(f(0.8), f(0.92), (-6.0, 4.6, 1.4), n=26, color=WHITE, spread=2.5)
        expr(D, f(0.65), eyes="wide", mouth="huge")
        shk(f(0.8), f(0.9), amp=0.12)
        caps3("BY VFW LAW", "SIX GRANDMAS,\nLIKE A CANOE", "HIS FAT ASS\nIN A SNOWBANK", (RED, WHITE, SNOW), cuts=(0.25, 0.62))
        cam_key(c, 1, (-1.0, -1.0, 2.8), (-2.6, 6.0, 1.8), lens=26); cam_key(c, N, (-3.6, -1.8, 2.8), (-5.6, 4.4, 1.6), lens=26)

    elif name == "elks":
        elks()
        btable((0, 1.0, 0), w=6.0)
        for k, x in enumerate((-2.2, -0.6, 2.6)):
            B = biker((x, 1.8, 0), 0, seed=k); chairs_sit(B, (x, 1.7, 0)); face(B, 0)
        D = dale((0, 0, 0), 0); chairs_sit(D, (1.1, 1.7, 0)); face(D, 0)
        for k in range(4):
            bb = ball((0.5, 0.5, 0.5), [BLACK, (0.6, 0.1, 0.1), (0.1, 0.2, 0.6), BLACK][k], (-6.0, 0.9, 1.25), sub=2)
            K(bb, "location", f(0.4) + k * 6, (-6.0, 0.9, 1.25)); K(bb, "location", f(0.4) + k * 6 + 30, (-1.6 + k * 0.6, 0.9, 1.25), "LINEAR")
            K(bb, "rotation_euler", f(0.4) + k * 6, (0, 0, 0)); K(bb, "rotation_euler", f(0.4) + k * 6 + 30, (0, R(-400), 0), "LINEAR")
        for k, x in enumerate((-2.2, 0.0, 2.2)):
            rl = empty("roller", None, (x + 0.4, 1.2, 1.0)); cyl(0.04, 0.8, (0.8, 0.8, 0.8), (0, 0, 0.4), rl, verts=6)
            cyl(0.14, 0.55, PURPLE, (0, 0, 0.85), rl, rot=(0, R(90), 0), verts=10)
            appear_at(rl, f(0.7 + k * 0.04))
            for fr in range(f(0.75), N, 8): K(rl, "location", fr, (x + 0.4, 1.2 - (0.3 if (fr // 8) % 2 else 0), 1.0))
        bl = None
        caps3("ACROSS THE STREET:\nTHE ELKS LODGE", "BOWLING BALLS", "PAINT ROLLERS", (GOLD, WHITE, PURPLE), cuts=(0.4, 0.68))
        cam_key(c, 1, (0, -6.0, 3.6), (0, 3, 2.6), lens=24); cam_key(c, N, (-0.5, -4.2, 3.0), (-0.5, 2, 1.6), lens=24)

    elif name == "moose":
        elks()
        Mh = moosehead((0, 6.6, 4.0), s=1.2)
        moose_talk(Mh, f(0.05), f(0.95))
        K(Mh["head"], "rotation_euler", f(0.2), (0, 0, R(-10))); K(Mh["head"], "rotation_euler", f(0.4), (0, 0, R(10))); K(Mh["head"], "rotation_euler", f(0.6), (0, 0, 0))
        bks = []
        for k, x in enumerate((-2.0, 0.0, 2.0)):
            B = biker((x, 2.0, 0), 0, seed=k + 3); bks.append(B)
        for B in bks: K(B["neck"], "rotation_euler", f(0.55), (0, 0, 0)); K(B["neck"], "rotation_euler", f(0.62), (R(-25), 0, 0))
        expr(bks[1], f(0.62), eyes="closed")
        sp = sign("\"B-FOUR! I'M\nSTILL ALIVE!\"", (0, 5.6, 2.3), size=(3.4, 0.1, 1.0), color=WHITE, tcol=BLACK, tsize=0.3); appear_at(sp, f(0.25))
        caps3("THE CALLER:\nA MOOSE HEAD", "THINKS IT'S\nSTILL ALIVE", "NOBODY HAS\nTHE BALLS", (MOOSE if False else (0.85, 0.6, 0.35), WHITE, GOLD), cuts=(0.28, 0.6))
        cam_key(c, 1, (0, -3.0, 3.4), (0, 6.6, 3.6), lens=26); cam_key(c, f(0.55), (0, -1.0, 3.4), (0, 6.6, 3.8), lens=28)
        cam_key(c, f(0.56), (0, -2.0, 3.6), (0, 3.0, 1.5), lens=24, kind="CONSTANT"); cam_key(c, N, (0, -2.6, 3.7), (0, 3.0, 1.6), lens=24)

    elif name == "doreen":
        elks()
        D = dale((0.6, 0.6, 0), -10)
        js = jetski((-2.4, 2.2, 0), 30, s=0.9); appear_at(js, f(0.16))
        fx = fax((2.2, 1.4, 0.0), s=1.3); appear_at(fx, f(0.3))
        Al = alpaca((-0.9, 1.4, 0), 40, s=0.85); appear_at(Al["root"], f(0.42))
        K(Al["neck"], "rotation_euler", f(0.7), (0, 0, 0)); K(Al["neck"], "rotation_euler", f(0.76), (R(-25), 0, R(-30)))
        sp = spit(f(0.8), f(0.86), (-0.2, 0.6, 2.9), (0.55, 0.15, 2.0), n=6)
        sp.parent = None
        expr(D, f(0.05), eyes="normal", mouth="open"); expr(D, f(0.2), mouth="flat")
        expr(D, f(0.86), eyes="closed", mouth="flat")
        confetti(f(0.04), f(0.4), (0, 2, 0), n=30, h=5)
        caps3("9 GAMES\nSTRAIGHT", "A JET SKI.\nA FAX MACHINE.", "DOREEN,\nTHE UNGRATEFUL BITCH", (GOLD, TEAL, ALP), cuts=(0.15, 0.42))
        cam_key(c, 1, (0.2, -5.0, 3.0), (0.0, 2.0, 1.8), lens=24); cam_key(c, f(0.7), (0.0, -4.0, 2.7), (0.0, 1.5, 1.8), lens=26)
        cam_key(c, N, (0.4, -2.3, 2.3), (0.4, 1.0, 2.0), lens=28)

    elif name == "nice":
        elks()
        D = dale((0, 0.8, 0), 0)
        bks = []
        for k, (x, y, r) in enumerate(((-1.6, 1.6, -40), (1.6, 1.6, 40), (-0.9, 2.6, -15), (1.0, 2.6, 20))):
            B = biker((x, y, 0), -x * 25, seed=k + 5); bks.append(B)
            arms(B, f(0.35), l=(40, 10), r=(60, 30))
            expr(B, f(0.35), mouth="open")
        K(bks[0]["arms"][1], "rotation_euler", f(0.45), (R(-90), R(-20), 0))
        mug = empty("mug", bks[1]["hands"][1], (0, -0.1, -0.1)); cyl(0.12, 0.25, GOLD, (0, 0, 0), mug, verts=8)
        for k in range(3):
            h = text(["NICE GAME,\nBUDDY", "PROUD OF\nYOU, MAN", "HUG?"][k], 0.25, WHITE, (-1.4 + k * 1.4, 1.6, 3.2 - (k % 2) * 0.3), extrude=0.02)
            appear_at(h, f(0.4 + k * 0.12))
        expr(D, 1, eyes="normal"); expr(D, f(0.7), eyes="closed")
        sad = text("...", 0.6, WHITE, (0, 0.5, 2.7), extrude=0.03); appear_at(sad, f(0.85))
        caps3("IT DOESN'T\nFEEL RIGHT", "THE BIKERS\nARE NICE", "NO DAMN FUN", (WHITE, GOLD, RED), cuts=(0.32, 0.7))
        cam_key(c, 1, (0, -4.0, 2.6), (0, 1.5, 1.9), lens=24); cam_key(c, N, (0, -2.6, 2.4), (0, 1.0, 1.9), lens=26)

    elif name == "drag":
        street(snowbank=False)
        snowfall(1, N, 4, 2, w=16, d=8, top=8, n=70)
        D = dale((10, 4.5, 0), -60)
        walk(D, 1, f(0.95), (10, 4.0, 0), (-2.0, -3.0, 0), step=7, bob=0.04)
        face(D, -60, 1)
        rope = box((0.05, 2.2, 0.05), (0.6, 0.5, 0.3), (0, 1.2, 0.0)); rope.parent = D["hands"][1]; rope.location = (0, 1.1, -0.05)
        rig = empty("rig", None, (0, 0, 0))
        js = jetski((0, 0, 0), 0, s=0.85); js.parent = rig; js.location = (0.4, 2.0, 0)
        Al = alpaca((0, 0, 0), 0, s=0.75); Al["root"].parent = rig; Al["root"].location = (-0.9, 3.6, 0)
        rig.parent = D["root"]; rig.location = (0, 0, 0); rig.rotation_euler = (0, 0, 0)
        for fr in range(1, N, 7): K(Al["body"], "rotation_euler", fr, (0, R(4 if (fr // 7) % 2 else -4), 0))
        expr(D, 1, eyes="closed")
        sn = text("THROUGH THE\nGODDAMN SNOW", 0.4, WHITE, (3, 1.0, 3.6), extrude=0.03); appear_at(sn, f(0.5))
        caps3("THE JET SKI", "AND DOREEN", "BACK ACROSS\nTHE STREET", (TEAL, ALP, WHITE), cuts=(0.3, 0.55))
        cam_key(c, 1, (6.0, -6.0, 3.0), (7.5, 2.5, 1.5), lens=26); cam_key(c, N, (1.0, -9.0, 3.0), (0.5, -1.5, 1.5), lens=26)

    elif name in ("stare", "bff"):
        vfw()
        btable((0, 0.4, 0), w=5.0)
        M = marge((0, 0, 0), 0); chairs_sit(M, (-0.8, 1.0, 0))
        D = dale((0.9, -0.6, 0), 30)
        Al = alpaca((2.4, -0.6, 0), 60, s=0.75)
        if name == "stare":
            expr(M, 1, eyes="normal"); smoke(1, N, (-0.55, 0.3, 2.3))
            st = text("*STARE*", 0.45, WHITE, (-0.8, 0.5, 3.4), extrude=0.03); appear_at(st, f(0.05)); hide_from(st, f(0.45))
            cd = card((-0.8, 0.3, 0.97), s=0.9, dots=0)
            K(cd, "location", f(0.5), (-0.8, 0.3, 0.97)); K(cd, "location", f(0.6), (0.7, 0.2, 0.97))
            arms(M, f(0.48), r=(70, -20)); arms(M, f(0.62), r=(10, 10))
            K(Al["neck"], "rotation_euler", f(0.7), (0, 0, 0)); K(Al["neck"], "rotation_euler", f(0.76), (R(-20), 0, R(40)))
            sp = spit(f(0.8), f(0.86), (1.4, -0.5, 2.3), (-0.8, 0.6, 2.2), n=6)
            expr(M, f(0.88), eyes="closed")
            caps3("A LONG TIME", "ONE CARD,\nHIS WAY", "DOREEN SPITS\nON HER", (WHITE, GOLD, ALP), cuts=(0.42, 0.72))
            cam_key(c, 1, (-0.8, -2.0, 2.3), (-0.8, 1.0, 1.8), lens=30); cam_key(c, f(0.45), (-0.6, -2.2, 2.3), (-0.6, 1.0, 1.8), lens=30)
            cam_key(c, f(0.46), (0.6, -4.8, 2.6), (0.6, 0.4, 1.6), lens=24, kind="CONSTANT"); cam_key(c, N, (0.6, -4.4, 2.6), (0.6, 0.4, 1.6), lens=24)
        else:
            dots = empty("drip", M["neck"], (0, -0.45, 0.3))
            for k in range(5): box((0.08, 0.04, 0.08), (0.85, 0.95, 1.0), (math.cos(k) * 0.2, 0, math.sin(k) * 0.2), dots)
            hide_from(dots, f(0.2))
            K(M["neck"], "rotation_euler", f(0.04), (R(15), 0, 0)); K(M["neck"], "rotation_euler", f(0.08), (R(-10), 0, R(-15)))
            sp = spit(f(0.08), f(0.15), (-0.5, 0.5, 2.3), (1.8, -0.7, 2.75), n=6)
            expr(M, f(0.1), eyes="wide")
            dc = text("DEAD CENTER", 0.4, GOLD, (1.8, -0.8, 3.5), extrude=0.03); appear_at(dc, f(0.18)); hide_from(dc, f(0.45))
            hs = []
            for k in range(5):
                h = text("<3", 0.4, PINK, (0.5 + (k - 2) * 0.45, -0.2, 3.3 + (k % 2) * 0.3), extrude=0.03); appear_at(h, f(0.45 + k * 0.05))
            K(Al["root"], "location", f(0.4), (2.4, -0.6, 0)); K(Al["root"], "location", f(0.52), (0.6, 0.1, 0))
            K(Al["root"], "rotation_euler", f(0.52), (0, 0, R(90)))
            for k in range(3):
                G = granny((0, 0, 0), 0, seed=k + 40); G["root"].location = (-3.2 + k * 0.6, 2.8 - k * 0.3, 0); face(G, 160)
                expr(G, f(0.68), eyes="wide", mouth="huge"); arms(G, f(0.7), l=(160, 20), r=(160, 20))
            shk(f(0.7), f(0.8), amp=0.08)
            caps3("DEAD CENTER", "BEST FRIENDS", "SCARES THE SHIT\nOUT OF EVERYBODY", (GOLD, PINK, WHITE), cuts=(0.3, 0.62))
            cam_key(c, 1, (0.4, -4.4, 2.6), (0.4, 0.4, 1.8), lens=24); cam_key(c, f(0.6), (-0.4, -4.8, 2.8), (-0.6, 0.8, 1.8), lens=24)
            cam_key(c, N, (-1.0, -5.4, 3.0), (-1.2, 1.2, 1.7), lens=24)

    elif name == "ham":
        vfw()
        D, M = bingo_row()
        Al = alpaca((2.8, 0.8, 0), 0, s=0.7)
        stage = box((3, 1.5, 0.6), DPANEL, (2.0, 5.0, 0.3))
        P = pingpong((2.0, 5.0, 1.8), s=1.4)
        mouth_go(P["mouth"], f(0.35), f(0.6), rate=4, amt=3.0)
        one = text("NEEDS ONE", 0.4, GOLD, (0.6, 0.0, 2.7), extrude=0.03); appear_at(one, f(0.05)); hide_from(one, f(0.32))
        o17 = sign("\"SEVENTEEN!\"", (2.0, 4.2, 3.2), size=(2.4, 0.1, 0.6), color=WHITE, tcol=RED, tsize=0.32); appear_at(o17, f(0.38))
        hm = ham((-0.6, 0.6, 3.5), s=1.1); appear_at(hm, f(0.68))
        K(hm, "location", f(0.68), (-0.6, 0.6, 3.5)); K(hm, "location", f(0.78), (-0.6, 0.6, 1.0))
        expr(D, f(0.7), eyes="closed"); expr(M, f(0.7), eyes="closed")
        caps3("NEEDS ONE\nNUMBER", "ITS OWN\nNUMBER AGAIN", "ANOTHER\nFUCKING HAM", (GOLD, WHITE, HAM), cuts=(0.3, 0.64))
        cam_key(c, 1, (0.4, -3.6, 2.4), (0.4, 1.0, 1.8), lens=26); cam_key(c, f(0.33), (0.4, -3.6, 2.4), (0.4, 1.0, 1.8), lens=26)
        cam_key(c, f(0.34), (1.6, 1.2, 2.4), (2.0, 5.0, 2.0), lens=28, kind="CONSTANT"); cam_key(c, f(0.64), (1.6, 1.6, 2.4), (2.0, 5.0, 2.0), lens=30)
        cam_key(c, f(0.65), (-0.4, -3.4, 2.6), (-0.4, 1.0, 1.8), lens=26, kind="CONSTANT"); cam_key(c, N, (-0.4, -3.0, 2.5), (-0.4, 1.0, 1.8), lens=27)

    elif name == "tuesday":
        street(snowbank=False)
        snowfall(1, N, -3, 4, w=14, d=8, top=8, n=60)
        tt = text("NEXT TUESDAY, 7:00", 0.6, GOLD, (-3, 8.7, 6.2), extrude=0.04); appear_at(tt, f(0.03))
        post = empty("post", None, (-5.2, 8.0, 0)); cyl(0.08, 1.2, (0.4, 0.3, 0.2), (0, 0, 0.6), post, verts=6)
        Al = alpaca((-6.2, 7.2, 0), 30, s=0.75)
        D = dale((-3.6, 6.0, 0), 200)
        rope = box((0.04, 1.4, 0.04), (0.6, 0.5, 0.3), (-5.7, 7.6, 1.0), rot=(0, 0, R(40)))
        arms(D, f(0.3), l=(80, -20), r=(80, 20))
        for k in range(3):
            K(D["arms"][0], "rotation_euler", f(0.4) + k * 6, (R(-80), R(-20), 0)); K(D["arms"][0], "rotation_euler", f(0.4) + k * 6 + 3, (R(-95), R(-30), 0))
        kn = text("*CRACK*", 0.4, WHITE, (-3.0, 5.3, 3.2), extrude=0.03); appear_at(kn, f(0.42)); hide_from(kn, f(0.58))
        face(D, 200, f(0.58)); face(D, 180, f(0.62))
        walk(D, f(0.62), f(0.88), (-3.6, 6.0, 0), (-3.0, 8.6, 0), step=6)
        hide_from(D["root"], f(0.9))
        caps3("NEXT TUESDAY\nAT SEVEN", "CRACKS HIS\nKNUCKLES", "AND WALKS IN", (GOLD, WHITE, RED), cuts=(0.35, 0.6))
        cam_key(c, 1, (-3.0, -1.5, 2.8), (-3.6, 7.0, 2.2), lens=26); cam_key(c, N, (-3.0, -0.5, 2.6), (-3.2, 8.0, 2.0), lens=28)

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
