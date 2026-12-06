"""Episode 31: Backing In."""
import sys, random, math
sys.path.insert(0, "/home/claude/deadhead-dale/studio")

S = ["It's two AM at a packed truck stop, and there's one parking spot left.",
     "It's between a cattle hauler and a trailer full of fireworks, and it's narrow as a goddamn hallway.",
     "Dale starts backing in, and every driver in the lot flips on his cab light to watch, like it's the fucking Super Bowl.",
     "A guy in a lawn chair does commentary on the CB, whispering like it's golf, the nosy bastard.",
     "Attempt one, Dale taps the fireworks. A rocket goes off and spells LOL over Rawlins, Wyoming.",
     "Attempt six, the cows start booing. One throws a beer can, the mouthy heifer.",
     "Attempt fourteen, Dale backs up so far he backs right into 1986.",
     "Same truck stop, same spot, and there's young Dale, full head of hair, backing in like a dumbass.",
     "Young Dale looks at old Dale and says, holy shit, I get fat?",
     "Old Dale says, and you never learn to back up, you mullet-headed punk.",
     "He shows him how and jackknifes into the diner. They're both terrible. It's genetic, goddamn it.",
     "Dale pulls forward hard, and he's back in tonight, with every cab light still on him.",
     "The CB guy whispers, he's lining it up... oh no. Oh hell no.",
     "He hits the cattle hauler. The cows climb out and wave him back like airport ground crew, the bossy bastards.",
     "He slides in perfect. Dead center. The whole lot honks, and the fireworks go off all at once out of pure damn joy.",
     "Then a trucker taps on his window: you're in my spot, pal. I just went in to take a shit.",
     "So Dale pulls out, drives eight hundred miles, and his butthole puckers at the next packed truck stop."]

SHOTS = [(0, "lot"), (1, "narrow"), (2, "lights"), (3, "cb"), (4, "lol"), (5, "cows"), (6, "warp"), (7, "young"), (8, "fat"),
         (9, "punk"), (10, "diner"), (11, "tonight"), (12, "lining"), (13, "crew"), (14, "perfect"), (15, "tap"), (16, "next")]

SFX = {"lot": [(0.2, "horn", 0.2)], "narrow": [(0.5, "ding", 0.2)], "lights": [(0.3, "ding", 0.3), (0.45, "ding", 0.3), (0.6, "ding", 0.3), (0.8, "party", 0.4)],
       "cb": [(0.2, "buzz", 0.2)], "lol": [(0.2, "beep", 0.3), (0.35, "crash", 0.3), (0.45, "whoosh", 0.5), (0.6, "party", 0.4)],
       "cows": [(0.25, "flock", 0.3), (0.65, "whoosh", 0.4), (0.75, "crash", 0.3)], "warp": [(0.4, "beep", 0.3), (0.6, "whoosh", 0.6), (0.7, "ring", 0.3)],
       "young": [(0.4, "beep", 0.3), (0.7, "crash", 0.2)], "fat": [(0.6, "ding", 0.3)], "punk": [(0.5, "cha", 0.2)],
       "diner": [(0.25, "grind", 0.4), (0.35, "crash", 0.6), (0.4, "picfall", 0.4)], "tonight": [(0.2, "whoosh", 0.6), (0.5, "horn", 0.3)],
       "lining": [(0.3, "buzz", 0.2), (0.75, "beep", 0.3)], "crew": [(0.1, "crash", 0.5), (0.4, "flock", 0.3), (0.6, "beep", 0.3)],
       "perfect": [(0.2, "ding", 0.4), (0.35, "horn", 0.5), (0.45, "honk", 0.4), (0.55, "party", 0.5), (0.65, "crash", 0.3)],
       "tap": [(0.1, "ring", 0.3), (0.2, "ring", 0.3), (0.75, "burp", 0.3)], "next": [(0.2, "whoosh", 0.3), (0.75, "horn", 0.3)]}

NIGHT = (0.04, 0.06, 0.16); ASPH = (0.22, 0.22, 0.25); LINE = (0.9, 0.9, 0.85); CABY = (1.0, 0.9, 0.45); GOLD = (0.95, 0.75, 0.15)
RED = (0.85, 0.12, 0.1); NEON = (1.0, 0.3, 0.75); NEON2 = (0.2, 0.9, 1.0); RETRO = (0.35, 0.12, 0.45); WOOD = (0.55, 0.35, 0.2)
CABS = [(0.15, 0.3, 0.7), (0.9, 0.9, 0.9), (0.2, 0.5, 0.25), (0.95, 0.6, 0.1), (0.4, 0.4, 0.45), (0.55, 0.15, 0.5)]
ORANGE = (1.0, 0.5, 0.05); PINKC = (0.95, 0.65, 0.7)


def build(name, N):
    import bpy
    from kit import (reset, person, cam_key, arms, walk, expr, talk, face, appear_at, hide_from, K, box, ball,
                     cyl, cone, plane, text, empty, R, WHITE, BLACK, SKIN, BOOT, BROWN, MOUTH, sign, confetti, sparks, semi, highway, trucker)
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

    def caps3(a, b, c3, cols, cuts=(0.33, 0.66)):
        t1 = cap(a, 0.45, cols[0]); appear_at(t1, f(0.03)); hide_from(t1, f(cuts[0]))
        if b:
            t2 = cap(b, 0.45, cols[1]); appear_at(t2, f(cuts[0] + 0.01))
            if c3: hide_from(t2, f(cuts[1]))
        if c3:
            t3 = cap(c3, 0.45, cols[2]); appear_at(t3, f(cuts[1] + 0.01))

    # ---------------------------------------------------------------- props
    def rig(loc, rot=0, kind="box", cab=None, label="", light=False, seed=0):
        """Semi facing -y, trailer kind: box / cattle / fireworks / none. Returns dict(root, trailer, light, cows)."""
        rnd = random.Random(seed)
        cabc = cab or CABS[seed % len(CABS)]
        g = semi(loc, rot, trailer=False, cab=cabc)
        lt = box((2.15, 0.08, 0.92), CABY, (0, -1.28, 2.55), g); lt.scale = (0, 0, 0) if not light else lt.scale
        lt["_s"] = (2.15, 0.08, 0.92)
        t = empty("trl", g, (0, 7.6, 0))
        out = dict(root=g, trailer=t, light=lt, cows=[])
        if kind == "box":
            box((2.6, 13, 3.4), rnd.choice([WHITE, (0.85, 0.85, 0.8), (0.7, 0.75, 0.8)]), (0, 0, 2.6), t)
            if label:
                for sx in (-1, 1): text(label, 0.9, RED, (sx * 1.32, 0, 2.6), t, rot=(R(90), 0, R(90 * sx)))
        elif kind == "cattle":
            for z in (1.0, 4.2): box((2.6, 13, 0.25), (0.6, 0.6, 0.62), (0, 0, z), t)
            for zz in (1.6, 2.3, 3.0, 3.7):
                for sx in (-1, 1): box((0.08, 13, 0.25), (0.7, 0.7, 0.72), (sx * 1.3, 0, zz), t)
            box((2.6, 0.2, 3.4), (0.6, 0.6, 0.62), (0, 6.5, 2.6), t); box((2.6, 0.2, 3.4), (0.6, 0.6, 0.62), (0, -6.5, 2.6), t)
            box((2.4, 12.8, 3.0), (0.25, 0.2, 0.15), (0, 0, 2.6), t)
            for i, y in enumerate((-4.5, -1.5, 1.5, 4.5)):
                for sx in (-1, 1):
                    h = cowhead(t, (sx * 1.35, y, 2.65), 90 if sx > 0 else -90, s=0.75)
                    out["cows"].append(h)
        elif kind == "fireworks":
            box((2.6, 13, 3.4), (0.75, 0.08, 0.06), (0, 0, 2.6), t)
            for sx in (-1, 1):
                text("FIREWORKS", 0.9, GOLD, (sx * 1.32, 0, 2.9), t, rot=(R(90), 0, R(90 * sx)))
                text("HIGHLY EXPLOSIVE", 0.4, WHITE, (sx * 1.32, 0, 1.9), t, rot=(R(90), 0, R(90 * sx)))
                for k in range(5): cone(0.25, 0, 0.1, GOLD, (sx * 1.33, -5 + k * 2.5, 4.0), t, rot=(0, R(90 * sx), 0), verts=5)
        for y in (4.5, 5.8):
            if kind != "none":
                for x in (-1.15, 1.15): cyl(0.55, 0.45, BLACK, (x, y, 0.55), t, rot=(0, R(90), 0), verts=12)
        return out

    def cowhead(parent, loc, rot, s=1.0):
        g = empty("chd", parent, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s, s, s)
        box((0.6, 0.7, 0.7), WHITE, (0, -0.1, 0), g); box((0.3, 0.3, 0.3), BLACK, (0.15, -0.05, 0.2), g)
        box((0.5, 0.3, 0.32), PINKC, (0, -0.5, -0.18), g)
        for x in (-0.18, 0.18): box((0.1, 0.06, 0.12), BLACK, (x, -0.46, 0.15), g)
        for x in (-0.42, 0.42): box((0.3, 0.12, 0.15), WHITE, (x, -0.05, 0.25), g)
        mo = box((0.3, 0.06, 0.15), MOUTH, (0, -0.67, -0.24), g); mo.scale = (0, 0, 0); mo["_s"] = (0.3, 0.06, 0.15)
        return dict(root=g, mouth=mo)

    def boo(h, f0, f1, rate=5):
        for fr in range(f0, f1, rate): K(h["mouth"], "scale", fr, h["mouth"]["_s"] if (fr // rate) % 2 == 0 else (0, 0, 0), "CONSTANT")
        K(h["mouth"], "scale", f1, (0, 0, 0), "CONSTANT")

    def cowman(loc, rot=0, seed=0):
        P = person("cow%d" % seed, shirt=WHITE, pants=WHITE, skin=WHITE, hat=None, belly=True, mustache=False, hair=None)
        for (x, z) in ((-0.25, 0.5), (0.25, 0.2)): box((0.3, 0.6, 0.3), BLACK, (x, -0.05, z), P["torso"])
        box((0.5, 0.25, 0.3), PINKC, (0, -0.45, 0.2), P["neck"])
        for x in (-0.1, 0.1): box((0.06, 0.04, 0.1), BLACK, (x, -0.58, 0.2), P["neck"])
        for x in (-0.5, 0.5): box((0.3, 0.12, 0.15), WHITE, (x, 0, 0.6), P["neck"])
        for h in P["hands"]:
            w = cyl(0.07, 0.7, ORANGE, (0, -0.2, -0.3), h, rot=(R(60), 0, 0), verts=6)
        P["root"].location = loc; face(P, rot)
        return P

    def wands(P, f0, f1, rate=6):
        for fr in range(f0, f1, rate):
            up = (fr // rate) % 2
            arms(P, fr, l=(150 if up else 90, 30), r=(90 if up else 150, 30))

    def young_dale(loc, rot=0):
        Y = person("young", shirt=(0.15, 0.35, 0.8), pants=(0.25, 0.35, 0.65), belly=False, mustache=True, hair=None)
        box((0.86, 0.3, 0.75), BROWN, (0, 0.33, 0.25), Y["neck"])          # mullet
        box((0.9, 0.2, 0.3), BROWN, (0, 0.35, -0.1), Y["neck"])
        for sx in (-1, 1): box((0.1, 0.5, 0.45), BROWN, (sx * 0.44, 0.1, 0.45), Y["neck"])
        Y["root"].location = loc; face(Y, rot)
        return Y

    def lot(bg=NIGHT, n_left=3, n_right=3, light=False, retro=False, building=True, seed=1):
        reset(bg)
        plane((200, 200), ASPH)
        for x in range(-24, 25, 3): box((0.15, 14, 0.01), LINE, (x * 1.1 + 1.65, 7, 0.02))
        rnd = random.Random(seed)
        if not retro:
            for i in range(80): box((0.15, 0.15, 0.15), (1, 1, 0.9), (rnd.uniform(-80, 80), 90, rnd.uniform(10, 50)))
        rigs = []
        xs = [-3.3 * (k + 2) for k in range(n_left)] + [3.3 * (k + 2) for k in range(n_right)]
        for i, x in enumerate(xs):
            rigs.append(rig((x, 0.5, 0), 0, kind="box", light=light, seed=i + seed, label=rnd.choice(["", "", "ACME", "BIG RIG CO"])))
        if building:
            bld = empty("bld", None, (8, 30, 0))
            box((30, 8, 6), (0.75, 0.7, 0.6) if not retro else (0.9, 0.85, 0.7), (0, 0, 3), bld)
            sign("TRUCK STOP  -  DINER", (0, -4.2, 6.8), size=(12, 0.3, 1.5), color=RED if not retro else NEON, tcol=WHITE if not retro else (1, 1, 0.6), tsize=0.8, parent=bld)
            for x in (-8, -3, 3, 8): box((3, 0.1, 1.8), CABY if not retro else NEON2, (x, -4.05, 2.4), bld)
        for x in (-14, 14):
            cyl(0.15, 9, (0.4, 0.4, 0.42), (x, -6, 4.5), verts=6); ball((0.8, 0.8, 0.4), CABY, (x, -6, 9))
        return rigs

    def spot_neighbors(light=False):
        ca = rig((-3.3, 0.5, 0), 0, kind="cattle", cab=(0.3, 0.3, 0.32), light=light, seed=11)
        fw = rig((3.3, 0.5, 0), 0, kind="fireworks", cab=(0.95, 0.85, 0.2), light=light, seed=12)
        return ca, fw

    def dale_rig(y=-12, x=0.0, rot=0, light=False):
        return rig((x, y, 0), rot, kind="box", cab=(0.8, 0.07, 0.05), label="DALE FREIGHT", light=light, seed=0)

    def lights_on(rigs, f0, f1, seed=3):
        rnd = random.Random(seed)
        for r in rigs:
            fr = rnd.randint(f0, f1)
            K(r["light"], "scale", 1, (0, 0, 0), "CONSTANT"); K(r["light"], "scale", fr, r["light"]["_s"], "CONSTANT")

    def lawnchair_guy(loc, rot=0):
        g = empty("lc", None, loc); g.rotation_euler = (0, 0, R(rot))
        box((1.0, 0.9, 0.08), (0.2, 0.6, 0.3), (0, 0, 0.5), g); box((1.0, 0.08, 1.0), (0.2, 0.6, 0.3), (0, 0.45, 0.95), g, rot=(R(-12), 0, 0))
        for x in (-0.48, 0.48):
            for y in (-0.4, 0.4): cyl(0.03, 0.55, (0.8, 0.8, 0.82), (x, y, 0.25), g, verts=4)
        P = trucker("cbguy", seed=5); P["root"].parent = g; P["root"].location = (0, 0.05, 0.0)
        P["hips"].location = (0, 0, 0.55)
        for lp in P["legs"]: lp.rotation_euler = (R(85), 0, 0)
        mic = empty("mic", P["hands"][1], (0, 0, 0)); box((0.15, 0.1, 0.25), BLACK, (0, -0.05, -0.05), mic)
        arms(P, 1, r=(150, -25))
        P["arms"][1].rotation_euler = (R(-150), 0, R(-35))
        cord = box((0.03, 0.03, 1.4), BLACK, (0.5, 0.2, 0.5), g)
        return g, P

    def burst(f0, f1, center, n=24, seed=1, col=GOLD, spread=6):
        rnd = random.Random(seed)
        for i in range(n):
            o = ball((0.9, 0.9, 0.9), col, center)
            d = (rnd.uniform(-1, 1), rnd.uniform(-0.5, 0.5), rnd.uniform(-1, 1))
            K(o, "scale", 1, (0, 0, 0), "CONSTANT"); K(o, "scale", f0 - 1, (0, 0, 0), "CONSTANT"); K(o, "scale", f0, (0.9, 0.9, 0.9), "CONSTANT")
            K(o, "location", f0, center, "LINEAR")
            K(o, "location", f0 + 10, (center[0] + d[0] * spread, center[1] + d[1] * spread, center[2] + d[2] * spread))
            K(o, "location", f1, (center[0] + d[0] * spread * 1.2, center[1] + d[1] * spread, center[2] + d[2] * spread - 3))
            K(o, "scale", f1, (0.1, 0.1, 0.1))

    # ---------------------------------------------------------------- shots
    if name == "lot":
        rigs = lot()
        ca, fw = spot_neighbors()
        D = dale_rig(-14, rot=0)
        K(D["root"], "location", 1, (0, -18, 0)); K(D["root"], "location", f(0.6), (0, -12, 0))
        arrow = cone(0.6, 0, 1.0, GOLD, (0, 0.5, 0.6), rot=(R(180), 0, 0), verts=4)
        for fr in range(f(0.5), N, 8): K(arrow, "location", fr, (0, 0.5, 0.6 if (fr // 8) % 2 else 1.0))
        appear_at(arrow, f(0.5))
        caps3("2 AM", "ONE SPOT LEFT", None, (WHITE, GOLD, WHITE), cuts=(0.45, 0.99))
        cam_key(c, 1, (0, -30.0, 14.0), (0, 2, 0), lens=26); cam_key(c, N, (0, -22.0, 10.0), (0, 2, 0), lens=30)

    elif name == "narrow":
        rigs = lot()
        ca, fw = spot_neighbors()
        for fr in range(1, N, 8): boo(ca["cows"][1], fr, fr + 1)
        caps3("CATTLE", "FIREWORKS", "NARROW AS A\nGODDAMN HALLWAY", (WHITE, GOLD, RED), cuts=(0.28, 0.5))
        cam_key(c, 1, (-8.0, -6.0, 3.5), (-3.3, 4, 2.6), lens=24); cam_key(c, f(0.28), (-7.0, -6.0, 3.5), (-3.0, 4, 2.6), lens=24)
        cam_key(c, f(0.29), (8.0, -6.0, 3.5), (3.3, 4, 2.6), lens=24, kind="CONSTANT"); cam_key(c, f(0.5), (7.0, -6.0, 3.5), (3.0, 4, 2.6), lens=24)
        cam_key(c, f(0.51), (0, -7.0, 2.2), (0, 10, 2.0), lens=26, kind="CONSTANT"); cam_key(c, N, (0, -2.0, 2.0), (0, 10, 2.0), lens=30)

    elif name == "lights":
        rigs = lot(n_left=4, n_right=4)
        ca, fw = spot_neighbors()
        D = dale_rig(-13, rot=0)
        K(D["root"], "location", 1, (0, -17, 0)); K(D["root"], "location", N, (0, -12, 0))
        lights_on(rigs + [ca, fw], f(0.15), f(0.6))
        caps3("BACKING IN", "*CLICK CLICK CLICK*", "LIKE IT'S THE\nFUCKING SUPER BOWL", (WHITE, CABY, GOLD), cuts=(0.15, 0.62))
        cam_key(c, 1, (0, -28.0, 6.0), (0, 0, 2.6), lens=24); cam_key(c, N, (0, -26.0, 5.0), (0, 0, 2.6), lens=26)

    elif name == "cb":
        rigs = lot(light=True)
        ca, fw = spot_neighbors(light=True)
        g, P = lawnchair_guy((-9.5, -5.5, 0), 30)
        talk(P, f(0.05), f(0.9), rate=6)
        expr(P, 1, eyes="closed")
        caps3("*WHISPERS*", "\"A BOLD\nCHOICE HERE\"", "NOSY BASTARD", (WHITE, (0.6, 1.0, 0.6), RED), cuts=(0.3, 0.68))
        cam_key(c, 1, (-6.0, -10.0, 1.8), (-9.5, -5.5, 1.2), lens=26); cam_key(c, N, (-8.0, -8.6, 1.5), (-9.5, -5.5, 1.3), lens=30)

    elif name == "lol":
        rigs = lot(light=True)
        ca, fw = spot_neighbors(light=True)
        D = dale_rig(-6, rot=0, light=True)
        K(D["root"], "location", 1, (0.0, -10, 0)); K(D["root"], "location", f(0.15), (0.0, -7.0, 0)); K(D["root"], "rotation_euler", 1, (0, 0, 0)); K(D["root"], "rotation_euler", f(0.15), (0, 0, R(5)))
        sparks(f(0.15), f(0.25), (2.0, 4.0, 2.0), n=12)
        rk = cyl(0.3, 1.2, RED, (3.3, 4, 4.4), verts=6)
        K(rk, "location", f(0.22), (3.3, 4, 4.4)); K(rk, "location", f(0.42), (1.0, 14, 14), "LINEAR"); hide_from(rk, f(0.43))
        lol = text("LOL", 7.0, GOLD, (1.0, 16, 14), extrude=0.3)
        appear_at(lol, f(0.43))
        burst(f(0.43), f(0.8), (1.0, 15.5, 14), n=30, spread=9, col=GOLD)
        caps3("ATTEMPT 1", "RAWLINS,\nWYOMING", None, (WHITE, WHITE, WHITE), cuts=(0.42, 0.99))
        cam_key(c, 1, (-7.0, -20.0, 5.0), (0, -3, 3.0), lens=24); cam_key(c, f(0.4), (-6.0, -20.0, 5.0), (0, 0, 6.0), lens=24)
        cam_key(c, N, (-3.0, -16.0, 3.0), (1, 14, 12), lens=24)

    elif name == "cows":
        rigs = lot(light=True)
        ca, fw = spot_neighbors(light=True)
        D = dale_rig(-6, rot=0, light=True); D["root"].location = (0.3, -17, 0)
        for i, h in enumerate(ca["cows"]):
            if i % 2 == 1: boo(h, f(0.05) + i, f(0.95))
        can = cyl(0.14, 0.35, (0.75, 0.75, 0.8), (-1.6, 4.6, 2.65), verts=8)
        K(can, "location", f(0.6), (-1.6, 4.6, 2.65)); K(can, "location", f(0.72), (-0.3, 1.5, 4.0)); K(can, "location", f(0.8), (0.5, -1.0, 3.4))
        K(can, "rotation_euler", f(0.85), (9, 4, 0))
        caps3("ATTEMPT 6", "*BOOOOO*", "MOUTHY\nHEIFER", (WHITE, PINKC, RED), cuts=(0.25, 0.6))
        cam_key(c, 1, (0.6, -1.0, 3.4), (-2.0, 8, 2.7), lens=24); cam_key(c, N, (0.4, -1.5, 3.0), (-2.0, 4, 2.7), lens=26)

    elif name == "warp":
        rigs = lot(light=True)
        ca, fw = spot_neighbors(light=True)
        D = dale_rig(-6, rot=0, light=True)
        K(D["root"], "location", 1, (0, -16, 0)); K(D["root"], "location", f(0.55), (0, 2, 0), "LINEAR")
        rnd = random.Random(4)
        rings = []
        for i in range(10):
            r = cyl(3 + i * 0.8, 0.15, [NEON, NEON2, GOLD][i % 3], (0, 16 + i * 2, 2.5), rot=(R(90), 0, 0), verts=16)
            r.scale = (0, 0, 0); K(r, "scale", f(0.45) - 1, (0, 0, 0), "CONSTANT"); K(r, "scale", f(0.55) + i, (1, 1, 1))
            K(r, "rotation_euler", f(0.55), (R(90), 0, 0)); K(r, "rotation_euler", N, (R(90), 0, R(180 if i % 2 else -180)))
        big = text("1986", 3.0, NEON, (0, 14, 9), extrude=0.3); appear_at(big, f(0.62))
        shk(f(0.5), f(0.75), amp=0.12)
        caps3("ATTEMPT 14", "SO FAR...", None, (WHITE, NEON2, WHITE), cuts=(0.35, 0.99))
        cam_key(c, 1, (-4.0, -20.0, 4.0), (0, -4, 2.5), lens=24); cam_key(c, f(0.5), (-3.0, -12.0, 4.0), (0, 6, 3.0), lens=24)
        cam_key(c, N, (-1.0, -10.0, 5.0), (0, 14, 6.0), lens=24)

    elif name == "young":
        rigs = lot(bg=RETRO, retro=True, light=False, seed=5)
        ca, fw = spot_neighbors()
        Yt = rig((0, -10, 0), 0, kind="box", cab=(0.2, 0.3, 0.7), label="YOUNG DALE", seed=7)
        for fr in range(1, N, 12):
            K(Yt["root"], "rotation_euler", fr, (0, 0, R(-10 if (fr // 12) % 2 else 12)))
            K(Yt["root"], "location", fr, (0.6 if (fr // 12) % 2 else -0.6, -12 + (fr / N) * 3, 0))
        Y = young_dale((0, 0, 0), 0); Y["root"].parent = Yt["root"]; Y["root"].location = (0.0, -1.55, 0.45)
        arms(Y, 1, l=(70, 10), r=(70, 10))
        caps3("1986", "FULL HEAD\nOF HAIR", "LIKE A\nDUMBASS", (NEON, GOLD, RED), cuts=(0.3, 0.62))
        cam_key(c, 1, (3.0, -26.0, 4.0), (0, -12, 2.6), lens=26); cam_key(c, N, (1.5, -20.0, 3.4), (0, -11, 2.8), lens=30)

    elif name == "fat":
        lot(bg=RETRO, retro=True, seed=5)
        Y = young_dale((-1.5, -10, 0), 60); D = person("dale"); D["root"].location = (1.6, -10, 0); face(D, -60)
        expr(Y, f(0.2), eyes="wide"); talk(Y, f(0.35), f(0.75)); expr(Y, f(0.75), eyes="wide", mouth="huge")
        expr(D, f(0.8), eyes="closed")
        caps3("YOUNG DALE", "HOLY SHIT,\nI GET FAT?", None, (NEON2, GOLD, WHITE), cuts=(0.32, 0.99))
        cam_key(c, 1, (0, -16.0, 2.4), (0, -10, 1.8), lens=28); cam_key(c, f(0.32), (0, -15.0, 2.3), (0, -10, 1.8), lens=28)
        cam_key(c, f(0.33), (2.6, -13.2, 2.0), (-1.0, -10, 2.1), lens=32, kind="CONSTANT"); cam_key(c, N, (2.3, -12.8, 2.0), (-1.0, -10, 2.1), lens=34)

    elif name == "punk":
        lot(bg=RETRO, retro=True, seed=5)
        Y = young_dale((-1.5, -10, 0), 60); D = person("dale"); D["root"].location = (1.6, -10, 0); face(D, -60)
        talk(D, f(0.05), f(0.85)); expr(Y, 1, eyes="wide")
        arms(D, f(0.5), r=(60, -20))
        caps3("YOU NEVER LEARN\nTO BACK UP", "MULLET-HEADED\nPUNK", None, (WHITE, RED, WHITE), cuts=(0.5, 0.99))
        cam_key(c, 1, (-2.6, -13.0, 2.0), (1.2, -10, 2.1), lens=32); cam_key(c, N, (-2.3, -12.6, 2.0), (1.2, -10, 2.1), lens=34)

    elif name == "diner":
        reset(RETRO); plane((200, 200), ASPH)
        bld = empty("bld", None, (0, 12, 0))
        box((22, 8, 6), (0.9, 0.85, 0.7), (0, 0, 3), bld)
        sign("DINER", (0, -4.2, 6.8), size=(8, 0.3, 1.6), color=NEON, tcol=(1, 1, 0.6), tsize=1.0, parent=bld)
        for x in (-7, -2.5, 2.5, 7): box((3, 0.1, 1.8), NEON2, (x, -4.05, 2.4), bld)
        T = rig((0, -14, 0), 0, kind="box", cab=(0.8, 0.07, 0.05), label="DALE FREIGHT", seed=0)
        K(T["root"], "location", 1, (0, -16, 0)); K(T["root"], "location", f(0.3), (-2.0, -9, 0))
        K(T["trailer"], "rotation_euler", 1, (0, 0, 0)); K(T["trailer"], "rotation_euler", f(0.3), (0, 0, R(-45)))
        burst(f(0.32), f(0.55), (4, 7.5, 2.5), n=24, col=(0.75, 0.65, 0.5), spread=5)
        shk(f(0.32), f(0.55), amp=0.15)
        Y = young_dale((-7, -6, 0), 20); expr(Y, f(0.4), eyes="wide", mouth="open")
        caps3("*JACKKNIFE*", "BOTH TERRIBLE", "IT'S GENETIC,\nGODDAMN IT", (WHITE, GOLD, RED), cuts=(0.4, 0.66))
        cam_key(c, 1, (-12.0, -26.0, 6.0), (0, -2, 2.5), lens=22); cam_key(c, N, (-11.0, -24.0, 5.0), (0, 0, 2.5), lens=22)

    elif name == "tonight":
        rigs = lot(light=True)
        ca, fw = spot_neighbors(light=True)
        D = dale_rig(-6, rot=0, light=True)
        K(D["root"], "location", 1, (0, -4, 0)); K(D["root"], "location", f(0.2), (0, -14, 0))
        rings = []
        for i in range(6):
            r = cyl(3 + i * 0.8, 0.15, [NEON, NEON2, GOLD][i % 3], (0, 6 + i * 2, 2.5), rot=(R(90), 0, 0), verts=16)
            K(r, "scale", 1, (1, 1, 1)); K(r, "scale", f(0.2), (0, 0, 0))
        caps3("BACK TO\nTONIGHT", "EVERY CAB\nLIGHT ON HIM", None, (WHITE, CABY, WHITE), cuts=(0.4, 0.99))
        cam_key(c, 1, (0, -26.0, 5.0), (0, -3, 2.6), lens=24); cam_key(c, N, (0, -24.0, 5.5), (0, 0, 2.6), lens=24)

    elif name == "lining":
        rigs = lot(light=True)
        ca, fw = spot_neighbors(light=True)
        D = dale_rig(-6, rot=0, light=True)
        K(D["root"], "location", f(0.55), (0.0, -12, 0)); K(D["root"], "location", N, (-1.0, -9.0, 0)); K(D["root"], "rotation_euler", f(0.55), (0, 0, 0)); K(D["root"], "rotation_euler", N, (0, 0, R(-12)))
        g, P = lawnchair_guy((-9.5, -5.5, 0), 30)
        talk(P, f(0.05), f(0.5), rate=6); expr(P, f(0.6), eyes="wide", mouth="huge")
        caps3("\"HE'S LINING\nIT UP...\"", "\"OH NO.\"", "\"OH HELL NO.\"", ((0.6, 1.0, 0.6), WHITE, RED), cuts=(0.45, 0.72))
        cam_key(c, 1, (-6.0, -10.0, 1.8), (-9.5, -5.5, 1.2), lens=26); cam_key(c, f(0.45), (-7.0, -9.4, 1.6), (-9.5, -5.5, 1.3), lens=28)
        cam_key(c, f(0.46), (-12.0, -14.0, 4.0), (-1.5, 0, 2.5), lens=24, kind="CONSTANT"); cam_key(c, N, (-11.0, -13.0, 4.0), (-1.5, 0, 2.5), lens=24)

    elif name == "crew":
        rigs = lot(light=True)
        ca, fw = spot_neighbors(light=True)
        D = dale_rig(-6, rot=0, light=True)
        K(D["root"], "location", 1, (-0.5, -9.0, 0)); K(D["root"], "location", f(0.08), (-0.3, -9.5, 0)); K(D["root"], "location", N, (0, -6, 0))
        shk(1, f(0.15), amp=0.15)
        cows = []
        for i, (x, y) in enumerate(((-2.0, -15), (2.0, -15.5), (0, -17))):
            Cw = cowman((x, y, 0), 150, seed=i); cows.append(Cw)
            appear_at(Cw["root"], f(0.2 + i * 0.05))
            wands(Cw, f(0.3), N, rate=6 + i)
        caps3("*CLANG*", "GROUND CREW", "BOSSY\nBASTARDS", (WHITE, ORANGE, RED), cuts=(0.2, 0.62))
        cam_key(c, 1, (-6.0, -24.0, 4.0), (0, -12, 2.4), lens=24); cam_key(c, N, (-4.5, -22.0, 3.2), (0, -13, 2.0), lens=26)

    elif name == "perfect":
        rigs = lot(light=True)
        ca, fw = spot_neighbors(light=True)
        D = dale_rig(-6, rot=0, light=True)
        K(D["root"], "location", 1, (0, -4, 0)); K(D["root"], "location", f(0.2), (0, 0.5, 0)); K(D["root"], "rotation_euler", 1, (0, 0, 0))
        for i in range(6):
            x = -14 + i * 5.6
            burst(f(0.5) + i * 4, f(0.95), (x, 10 + (i % 3) * 3, 14 + (i % 2) * 4), n=18, seed=i, col=[GOLD, NEON, NEON2, (0.4, 1, 0.4), RED, WHITE][i], spread=6)
            rk = cyl(0.12, 0.6, RED, (3.3, 6, 4.4), verts=6)
            K(rk, "location", f(0.42), (3.3, 6, 4.4)); K(rk, "location", f(0.5) + i * 4, (x, 10 + (i % 3) * 3, 14 + (i % 2) * 4), "LINEAR"); hide_from(rk, f(0.5) + i * 4 + 1)
        caps3("DEAD CENTER", "*HONK HONK*", "PURE DAMN JOY", (WHITE, GOLD, NEON), cuts=(0.3, 0.55))
        cam_key(c, 1, (0, -22.0, 5.0), (0, 0, 2.6), lens=24); cam_key(c, f(0.4), (0, -22.0, 5.0), (0, 0, 3.0), lens=24)
        cam_key(c, N, (0, -24.0, 3.0), (0, 8, 10.0), lens=22)

    elif name == "tap":
        rigs = lot(light=True)
        D = dale_rig(0.5, rot=0, light=True)
        Dl = person("dale"); Dl["root"].location = (-1.05, 0.2, 0.75); face(Dl, -90)
        T = trucker("pal", seed=8); T["root"].location = (-3.0, -0.6, 0); face(T, 70)
        for fr in range(f(0.03), f(0.25), 4): K(T["arms"][0], "rotation_euler", fr, (R(-120 if (fr // 4) % 2 else -100), 0, R(-20)))
        talk(T, f(0.28), f(0.9))
        expr(Dl, f(0.3), eyes="wide")
        caps3("*TAP TAP*", "YOU'RE IN\nMY SPOT, PAL", "WENT IN TO\nTAKE A SHIT", (WHITE, GOLD, (0.7, 0.45, 0.2)), cuts=(0.25, 0.62))
        cam_key(c, 1, (-6.5, -6.0, 2.6), (-2.0, 0.0, 2.4), lens=28); cam_key(c, N, (-5.8, -5.0, 2.5), (-2.0, 0.0, 2.5), lens=30)

    elif name == "next":
        reset((0.04, 0.06, 0.16)); highway()
        D = dale_rig(0, rot=0, light=True)
        K(D["root"], "location", 1, (2, 30, 0), "LINEAR"); K(D["root"], "location", f(0.45), (2, -30, 0), "LINEAR")
        sign("800 MILES", (6, -10, 3.5), size=(3.4, 0.15, 1.0), color=(0.1, 0.45, 0.2), tcol=WHITE, tsize=0.55)
        hide_from(D["root"], f(0.5))
        # next packed lot (far side of the cut)
        grp = []
        for i, x in enumerate((-6.6, -3.3, 3.3, 6.6, 9.9, -9.9)):
            r = rig((x, -80, 0), 0, kind="box", light=True, seed=20 + i)
        sign("TRUCK STOP\nFULL", (0, -66, 6), size=(5, 0.2, 2.2), color=RED, tcol=WHITE, tsize=0.7)
        tt = cap("*PUCKER*", 0.5, PINKC); appear_at(tt, f(0.78))
        t1 = cap("800 MILES\nLATER", 0.45, WHITE); appear_at(t1, f(0.05)); hide_from(t1, f(0.48))
        t2 = cap("THE NEXT PACKED\nTRUCK STOP", 0.4, GOLD); appear_at(t2, f(0.5)); hide_from(t2, f(0.77))
        cam_key(c, 1, (9.0, 8.0, 3.0), (2, 0, 2.0), lens=24); cam_key(c, f(0.48), (9.0, -16.0, 3.0), (2, -30, 2.0), lens=24)
        cam_key(c, f(0.49), (0, -100.0, 9.0), (0, -80, 2.0), lens=26, kind="CONSTANT"); cam_key(c, N, (0, -96.0, 7.0), (0, -80, 2.4), lens=28)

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
