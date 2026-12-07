"""Episode 32: Adult Skate."""
import sys, random, math
sys.path.insert(0, "/home/claude/deadhead-dale/studio")

S = ["It's adult skate night at the roller rink in Erie, and Dale's renting a pair of skates.",
     "The left skate wants to go left. The right skate wants to go to Canada. They bitch at each other like an old married couple.",
     "Dale rolls onto the floor and lands flat on his ass in front of forty people.",
     "A grandma in sequins laps him eleven times, backwards, flipping him off every single lap.",
     "He grabs the wall. The wall says, everybody grabs me, I'm not your goddamn mother.",
     "The DJ is a lava lamp in headphones, and it only plays the Hokey Pokey, the one-song jackass.",
     "Then the right skate wins. Dale shoots out the fire exit, down the hill and onto frozen Lake Erie at sixty miles an hour.",
     "A team of beavers playing hockey out there uses him as the goal, and they score on him all night, the toothy little shits.",
     "He crashes through an ice-fishing shack. The guy inside says, you scared off every fish in the lake, you rolling dumbass.",
     "It takes Dale four hours to waddle back up the hill, and when he gets inside, it's couples skate.",
     "Nobody will skate with him. Not the grandma. Not the lava lamp. Not even the damn wall.",
     "Then the left skate and the right skate unbuckle themselves and roll off together under the disco lights, the two-faced little bastards.",
     "Dale stands at the rail in his socks, a big sad man, watching his own shoes fall in love.",
     "They kiss. The grandma cries. The lava lamp finally plays something else, and it's the Chicken Dance, for fuck's sake.",
     "At closing, the skate guy says they do this every Thursday, and the deposit's non-refundable, big guy.",
     "Next Thursday, Dale's first in line, with his size-fifteen foot already up on the counter."]

SHOTS = [(i, n) for i, n in enumerate(["rent", "skates", "ass", "grandma", "wall", "dj", "exit", "beavers", "shack", "waddle",
                                       "nobody", "unbuckle", "sad", "kiss", "closing", "next"])]

SFX = {"rent": [(0.02, "organ", 0.5), (0.7, "cha", 0.4)],
       "skates": [(0.05, "skates", 0.5), (0.5, "squeak", 0.4)],
       "ass": [(0.2, "skates", 0.4), (0.42, "thud", 0.8), (0.7, "laugh", 0.5)],
       "grandma": [(0.1, "skates", 0.5), (0.45, "whoosh", 0.4), (0.9, "rimshot", 0.5)],
       "wall": [(0.06, "slam", 0.6)],
       "dj": [(0.25, "organ", 0.6), (0.82, "scratch", 0.6)],
       "exit": [(0.22, "exitdoor", 0.7), (0.38, "whoosh", 0.6), (0.55, "skates", 0.5)],
       "beavers": [(0.15, "puck", 0.6), (0.5, "punch", 0.5), (0.62, "puck", 0.5)],
       "shack": [(0.08, "splinter", 0.8), (0.3, "thud", 0.4)],
       "waddle": [(0.05, "steps", 0.5), (0.63, "ding", 0.4)],
       "nobody": [(0.8, "trombone", 0.6)],
       "unbuckle": [(0.12, "boing", 0.5), (0.35, "skates", 0.5)],
       "sad": [(0.45, "sob", 0.4)],
       "kiss": [(0.08, "kiss", 0.7), (0.3, "sob", 0.4), (0.62, "party", 0.5)],
       "closing": [(0.35, "cha", 0.4), (0.85, "slam", 0.5)],
       "next": [(0.08, "steps", 0.5), (0.55, "thud", 0.6), (0.9, "rimshot", 0.4)]}

PURP = (0.16, 0.06, 0.24); WOOD = (0.78, 0.56, 0.32); WOOD2 = (0.7, 0.48, 0.27); CARPET = (0.25, 0.1, 0.45)
NEON = (1.0, 0.3, 0.75); NEON2 = (0.2, 0.9, 1.0); GOLD = (0.95, 0.75, 0.15); RED = (0.85, 0.12, 0.1); LIME = (0.5, 1.0, 0.3)
NIGHT = (0.05, 0.08, 0.22); SNOW = (0.93, 0.95, 1.0); ICE = (0.72, 0.86, 0.95); BEAV = (0.45, 0.27, 0.12); BEAV2 = (0.3, 0.17, 0.07)
SEQ = (0.95, 0.35, 0.75); GRAY = (0.85, 0.85, 0.88); TAN = (0.85, 0.7, 0.5); LAVA = (1.0, 0.35, 0.1); BLOB = (1.0, 0.85, 0.1)
PINK = (1.0, 0.55, 0.75); SOCK = (0.97, 0.97, 0.95)


def build(name, N):
    import bpy
    from kit import (reset, person, cam_key, arms, walk, expr, talk, face, appear_at, hide_from, K, box, ball,
                     cyl, cone, plane, text, empty, R, WHITE, BLACK, SKIN, BOOT, BROWN, MOUTH, sign, confetti, sparks, trucker, cry)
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
        """items: [(text, color, start_frac, end_frac or None)]"""
        for body, col, a, b in items:
            t = cap(body, 0.45, col); appear_at(t, f(a))
            if b: hide_from(t, f(b))

    def caps3(a, b, c3, cols, cuts=(0.33, 0.66)):
        it = [(a, cols[0], 0.03, cuts[0] if (b or c3) else None)]
        if b: it.append((b, cols[1], cuts[0] + 0.01, cuts[1] if c3 else None))
        if c3: it.append((c3, cols[2], cuts[1] + 0.01, None))
        capseq(it)

    # ---------------------------------------------------------------- props
    def big(o, z):
        s_ = tuple(o["_s"]); return (s_[0], s_[1], s_[2] * z)

    def skate(parent=None, loc=(0, 0, 0), s=1.0, col=WHITE, face_on=True, rot=0):
        g = empty("skate", parent, loc); g.scale = (s, s, s); g.rotation_euler = (0, 0, R(rot))
        box((0.36, 0.52, 0.3), col, (0, -0.02, 0.15), g)
        box((0.34, 0.3, 0.36), col, (0, 0.1, 0.46), g)
        box((0.36, 0.32, 0.06), (0.9, 0.15, 0.1), (0, 0.1, 0.65), g)
        box((0.32, 0.58, 0.06), TAN, (0, 0, -0.02), g)
        for x in (-0.13, 0.13):
            for y in (-0.18, 0.18): cyl(0.09, 0.07, (1.0, 0.55, 0.1), (x, y, -0.1), g, rot=(0, R(90), 0), verts=10)
        cyl(0.06, 0.08, RED, (0, -0.3, -0.04), g, rot=(R(90), 0, 0), verts=8)
        for z in (0.33, 0.42, 0.52): box((0.2, 0.03, 0.025), (0.85, 0.15, 0.1), (0, -0.07, z), g, rot=(R(-35), 0, 0))
        out = dict(root=g)
        if face_on:
            for x in (-0.08, 0.08): box((0.07, 0.03, 0.08), BLACK, (x, -0.285, 0.22), g)
            mo = box((0.16, 0.03, 0.05), MOUTH, (0, -0.285, 0.1), g); mo["_s"] = (0.16, 0.03, 0.05)
            out["mouth"] = mo
        return out

    def yap(sk, f0, f1, rate=4):
        m = sk["mouth"]
        for fr in range(f0, f1, rate):
            K(m, "scale", fr, big(m, 2.6) if (fr // rate) % 2 == 0 else big(m, 1), "CONSTANT")
        K(m, "scale", f1, big(m, 1), "CONSTANT")

    def skates_on(P, col=WHITE, face_on=False):
        out = []
        for lp in P["legs"]:
            out.append(skate(lp, (0, -0.06, -0.86), 1.0, col, face_on))
        return out

    def socks(P):
        return [box((0.37, 0.5, 0.2), SOCK, (0, -0.06, -0.84), lp) for lp in P["legs"]]

    def dale(loc=(0, 0, 0.2), rot=0, sk=True, tears=False):
        D = person("dale", tears=tears); D["root"].location = loc; face(D, rot)
        D["sk"] = skates_on(D) if sk else []
        return D

    def grandma(loc=(0, 0, 0.2), rot=0, tears=False):
        G = person("gma", shirt=SEQ, pants=(0.85, 0.3, 0.65), hair=GRAY, belly=False, mustache=False, hat=None, tears=tears)
        rnd = random.Random(3)
        for i in range(26):
            box((0.07, 0.07, 0.07), rnd.choice([GOLD, WHITE, NEON2]), (rnd.uniform(-0.4, 0.4), -0.3, rnd.uniform(0.0, 0.8)), G["torso"])
        ball((0.4, 0.4, 0.35), GRAY, (0, 0.12, 0.85), G["neck"])  # bun
        for x in (-0.15, 0.15): cyl(0.1, 0.03, BLACK, (x, -0.42, 0.4), G["neck"], rot=(R(90), 0, 0), verts=10)  # glasses
        G["finger"] = box((0.07, 0.07, 0.24), SKIN, (0, 0, -0.16), G["hands"][1])
        G["root"].location = loc; face(G, rot)
        skates_on(G, col=(0.98, 0.75, 0.85))
        return G

    def lava_lamp(loc=(0, 0, 0), s=1.0):
        g = empty("lava", None, loc); g.scale = (s, s, s)
        cone(0.45, 0.25, 0.6, GRAY, (0, 0, 0.3), g, verts=12)
        cone(0.28, 0.42, 1.4, LAVA, (0, 0, 1.3), g, verts=12)
        cone(0.42, 0.22, 0.4, GRAY, (0, 0, 2.2), g, verts=12)
        blobs = [ball((0.22, 0.22, 0.3), BLOB, (0.05 * i, -0.05, 0.9 + i * 0.35), g) for i in range(3)]
        for x in (-0.1, 0.1): box((0.07, 0.04, 0.12), BLACK, (x, -0.38, 1.75), g)
        mo = box((0.2, 0.04, 0.06), MOUTH, (0, -0.38, 1.55), g); mo["_s"] = (0.2, 0.04, 0.06)
        box((0.95, 0.1, 0.08), BLACK, (0, 0, 2.48), g)
        for x in (-0.47, 0.47): cyl(0.18, 0.12, (0.2, 0.2, 0.22), (x, 0, 1.95), g, rot=(0, R(90), 0), verts=10)
        for x in (-0.47, 0.47): box((0.06, 0.06, 0.55), BLACK, (x, 0, 2.2), g)
        return dict(root=g, blobs=blobs, mouth=mo)

    def lava_go(L, f0, f1, rate=10):
        for i, b in enumerate(L["blobs"]):
            for fr in range(f0, f1, rate):
                K(b, "location", fr + i * 3, (0.05 * i, -0.05, 0.75 + ((fr // rate + i) % 3) * 0.4))
        for fr in range(f0, f1, rate):
            K(L["root"], "rotation_euler", fr, (0, R(6 if (fr // rate) % 2 else -6), L["root"].rotation_euler[2]))

    def lava_talk(L, f0, f1, rate=4):
        for fr in range(f0, f1, rate): K(L["mouth"], "scale", fr, big(L["mouth"], 2.5) if (fr // rate) % 2 == 0 else big(L["mouth"], 1), "CONSTANT")
        K(L["mouth"], "scale", f1, big(L["mouth"], 1), "CONSTANT")

    def dj_booth(loc=(0, 0, 0)):
        g = empty("dj", None, loc)
        box((3.2, 1.4, 1.2), (0.12, 0.12, 0.15), (0, 0, 0.6), g)
        box((3.2, 0.05, 0.3), NEON, (0, -0.72, 0.9), g)
        for x in (-0.9, 0.9): cyl(0.4, 0.06, BLACK, (x, 0, 1.23), g, verts=16)
        text("DJ", 0.5, NEON2, (0, -0.75, 0.45), g)
        L = lava_lamp((0, 0.2, 1.2), 1.0); L["root"].parent = g; L["root"].location = (0, 0.2, 1.2)
        return g, L

    def heart(loc, s=1.0, col=(0.95, 0.15, 0.3), parent=None):
        g = empty("heart", parent, loc); g.scale = (s, s, s)
        for x in (-0.22, 0.22): ball((0.5, 0.25, 0.5), col, (x, 0, 0.12), g)
        box((0.5, 0.24, 0.5), col, (0, 0, -0.15), g, rot=(0, R(45), 0))
        return g

    def rink(bg=PURP, lights=True, couples=False, seed=1):
        reset(bg)
        plane((80, 80), CARPET, (0, 0, -0.01))
        plane((30, 22), WOOD, (0, 6, 0.0))
        for i in range(-14, 15, 2): box((0.05, 22, 0.01), WOOD2, (i, 6, 0.01))
        # boards around the rink
        for (x, y, sx, sy) in ((0, -5, 30, 0.3), (0, 17, 30, 0.3), (-15, 6, 0.3, 22), (15, 6, 0.3, 22)):
            box((sx, sy, 1.1), (0.15, 0.15, 0.55), (x, y, 0.55)); box((sx + 0.1, sy + 0.1, 0.12), GRAY, (x, y, 1.15))
        box((40, 0.5, 9), (0.2, 0.08, 0.32), (0, 21, 4.5))
        sign("COUPLES SKATE" if couples else "ADULT SKATE NIGHT", (0, 20.6, 6.5), size=(14, 0.3, 1.8),
             color=PINK if couples else NEON, tcol=WHITE, tsize=0.95)
        if couples:
            for x in (-9, 9): heart((x, 20.4, 6.5), 1.6)
        db = ball((1.6, 1.6, 1.6), GRAY, (0, 6, 8), sub=2)
        rnd = random.Random(seed)
        spots = []
        if lights:
            for i in range(14):
                col = [NEON, NEON2, GOLD, LIME, PINK][i % 5]
                d = cyl(0.9, 0.02, col, (rnd.uniform(-12, 12), rnd.uniform(-3, 15), 0.03), verts=14)
                spots.append(d)
        return spots

    def spots_move(spots, N, seed=2):
        rnd = random.Random(seed)
        for d in spots:
            for fr in range(1, N + 24, 24):
                K(d, "location", fr, (rnd.uniform(-12, 12), rnd.uniform(-3, 15), 0.03))

    def crowd(n=10, seed=4, ring=(5, 9), center=(0, 6), skating=False, N=1):
        rnd = random.Random(seed); out = []
        for i in range(n):
            P = trucker("cr%d" % i, seed=seed * 10 + i)
            a = rnd.uniform(0, 2 * math.pi); r = rnd.uniform(*ring)
            P["root"].location = (center[0] + math.cos(a) * r, center[1] + math.sin(a) * r, 0.2)
            skates_on(P, col=rnd.choice([WHITE, (0.2, 0.2, 0.2), TAN]))
            face(P, math.degrees(math.atan2(-(center[0] - P["root"].location[0]), (center[1] - P["root"].location[1]))) + 180)
            out.append(P)
        return out

    def counter_set(closing=False):
        reset((0.1, 0.05, 0.16) if closing else PURP)
        plane((80, 80), CARPET, (0, 0, -0.01))
        box((16, 0.5, 7), (0.25, 0.12, 0.38), (0, 4.0, 3.5))
        rnd = random.Random(9)
        for row in range(4):
            for col in range(9):
                x = -6 + col * 1.5; z = 1.0 + row * 1.2
                box((1.3, 0.8, 1.0), (0.3, 0.2, 0.12), (x, 3.4, z))
                skate(None, (x - 0.2, 3.2, z - 0.3), 0.8, rnd.choice([TAN, WHITE, (0.3, 0.3, 0.3)]), face_on=False, rot=90)
        box((9, 1.2, 1.2), (0.85, 0.15, 0.25), (0, 0, 0.6)); box((9.3, 1.4, 0.12), (0.9, 0.9, 0.9), (0, 0, 1.26))
        sign("SKATE RENTAL  $4", (0, 3.6, 6.4), size=(8, 0.2, 1.1), color=GOLD, tcol=BLACK, tsize=0.6)
        guy = trucker("skateguy", seed=21); guy["root"].location = (0, 1.4, 0); face(guy, 0)
        expr(guy, 1, eyes="closed")
        return guy

    def lake(bg=NIGHT, hill=False, shack=False):
        reset(bg)
        plane((200, 200), ICE, (0, 0, 0))
        rnd = random.Random(5)
        for i in range(40): box((rnd.uniform(1, 4), 0.05, 0.02), (0.88, 0.95, 1.0), (rnd.uniform(-30, 30), rnd.uniform(-20, 60), 0.01), rot=(0, 0, rnd.uniform(0, 3)))
        for i in range(90): box((0.2, 0.2, 0.2), (1, 1, 0.9), (rnd.uniform(-90, 90), 100, rnd.uniform(8, 60)))
        ball((6, 6, 6), (0.98, 0.96, 0.85), (40, 100, 45))
        for x in range(-60, 61, 8):
            ball((10, 6, 4), SNOW, (x + rnd.uniform(-2, 2), 80, 0))
        if hill:
            h = box((40, 33, 1.0), SNOW, (0, 45, 4.6), rot=(R(18.4), 0, 0))
            bld = empty("bld", None, (0, 64, 10))
            box((20, 6, 6), (0.35, 0.15, 0.5), (0, 0, 3), bld)
            sign("ROLLER RINK", (0, -3.2, 6.6), size=(8, 0.2, 1.4), color=NEON, tcol=WHITE, tsize=0.8, parent=bld)
            box((1.8, 0.1, 2.6), (0.6, 0.6, 0.62), (0, -3.05, 1.3), bld)
            sign("EXIT", (0, -3.1, 3.0), size=(1.6, 0.1, 0.6), color=RED, tcol=WHITE, tsize=0.4, parent=bld)

    def hill_pos(y):
        # surface of the hill slab: y from 30 (z 0) to 60 (z 10)
        if y <= 30: return 0.2
        return 0.2 + min(10.0, (y - 30) / 3.0)

    def beaver(loc, rot=0, seed=0):
        g = empty("beav", None, loc); g.rotation_euler = (0, 0, R(rot))
        ball((0.9, 0.8, 1.2), BEAV, (0, 0, 0.75), g)
        ball((0.75, 0.7, 0.65), BEAV, (0, -0.05, 1.55), g)
        box((0.6, 1.0, 0.12), BEAV2, (0, 0.7, 0.15), g, rot=(R(-15), 0, 0))
        for x in (-0.13, 0.13): box((0.1, 0.05, 0.14), BLACK, (x, -0.38, 1.68), g)
        box((0.3, 0.1, 0.12), BLACK, (0, -0.42, 1.5), g)
        box((0.22, 0.06, 0.2), WHITE, (0, -0.4, 1.3), g)
        for x in (-0.3, 0.3): ball((0.2, 0.15, 0.2), BEAV2, (x, 0, 1.9), g)
        box((0.92, 0.82, 0.3), [RED, (0.15, 0.3, 0.8)][seed % 2], (0, 0, 0.95), g)
        st = empty("stick", g, (0.35, -0.3, 0.9)); st.rotation_euler = (R(25), 0, R(-10))
        box((0.07, 0.07, 1.4), (0.6, 0.4, 0.2), (0, 0, -0.5), st); box((0.07, 0.4, 0.12), BLACK, (0, -0.2, -1.15), st)
        for x in (-0.25, 0.25): box((0.2, 0.3, 0.12), BEAV2, (x, -0.05, 0.06), g)
        return dict(root=g, stick=st)

    def net(loc):
        g = empty("net", None, loc)
        for x in (-1.6, 1.6): cyl(0.07, 1.6, RED, (x, 0, 0.8), g, verts=6)
        cyl(0.07, 3.2, RED, (0, 0, 1.6), g, rot=(0, R(90), 0), verts=6)
        box((3.2, 0.05, 1.6), WHITE, (0, 1.0, 0.8), g); box((3.2, 1.0, 0.05), WHITE, (0, 0.5, 1.6), g)
        return g

    def shack_obj(loc):
        g = empty("shack", None, loc)
        box((2.6, 2.4, 2.4), (0.55, 0.33, 0.18), (0, 0, 1.2), g)
        box((3.0, 2.8, 0.2), (0.3, 0.3, 0.32), (0, 0, 2.5), g, rot=(R(8), 0, 0))
        box((0.9, 0.05, 1.8), (0.4, 0.22, 0.1), (0.5, -1.23, 0.9), g)
        sign("BAIT", (-0.6, -1.25, 1.8), size=(0.9, 0.05, 0.4), color=WHITE, tcol=RED, tsize=0.3, parent=g)
        return g

    def fisher(loc, rot=0):
        P = trucker("fisher", seed=33)
        b = cyl(0.3, 0.6, (0.9, 0.5, 0.1), (loc[0], loc[1], 0.3), verts=10)
        P["root"].location = (loc[0], loc[1], 0.0); P["hips"].location = (0, 0, 0.62); face(P, rot)
        for lp in P["legs"]: lp.rotation_euler = (R(80), 0, 0)
        rod = empty("rod", P["hands"][1], (0, 0, 0)); cyl(0.025, 2.2, (0.2, 0.2, 0.2), (0, -0.9, -0.3), rod, rot=(R(75), 0, 0), verts=4)
        arms(P, 1, r=(60, 10))
        cyl(0.5, 0.03, (0.1, 0.2, 0.35), (loc[0] + 0.2, loc[1] - 1.6, 0.01), verts=12)
        return P

    def burst(f0, f1, center, n=24, seed=1, col=WOOD, spread=6, sz=0.5, yb=(-1, 0.5)):
        rnd = random.Random(seed)
        for i in range(n):
            o = box((sz * 2, sz * 0.4, sz * 0.2), col, center, rot=(rnd.random() * 3, rnd.random() * 3, 0))
            d = (rnd.uniform(-1, 1), rnd.uniform(*yb), rnd.uniform(0.2, 1.2))
            K(o, "scale", 1, (0, 0, 0), "CONSTANT"); K(o, "scale", f0 - 1, (0, 0, 0), "CONSTANT"); K(o, "scale", f0, (1, 1, 1), "CONSTANT")
            K(o, "location", f0, center, "LINEAR")
            K(o, "location", f0 + 8, (center[0] + d[0] * spread, center[1] + d[1] * spread, center[2] + d[2] * spread * 0.6))
            K(o, "location", f1, (center[0] + d[0] * spread * 1.3, center[1] + d[1] * spread * 1.3, 0.1))
            K(o, "rotation_euler", f1, (rnd.random() * 9, rnd.random() * 9, 0))

    def wall_face(loc, s=1.0, rot=0):
        g = empty("wf", None, loc); g.scale = (s, s, s); g.rotation_euler = (0, 0, R(rot))
        for x in (-0.6, 0.6):
            box((0.4, 0.05, 0.3), WHITE, (x, -0.2, 0.75), g); box((0.15, 0.06, 0.15), BLACK, (x, -0.23, 0.72), g)
            box((0.45, 0.05, 0.07), BLACK, (x, -0.22, 0.97), g, rot=(0, R(-12 if x < 0 else 12), 0))
        mo = box((0.9, 0.05, 0.12), MOUTH, (0, -0.2, 0.42), g); mo["_s"] = (0.9, 0.05, 0.12)
        return dict(root=g, mouth=mo)

    def flail(P, f0, f1, rate=4):
        for fr in range(f0, f1, rate):
            u = (fr // rate) % 2
            arms(P, fr, l=(120 if u else 40, 60), r=(40 if u else 120, 60))

    def skate_pose(P, f0, f1, rate=10):
        for fr in range(f0, f1, rate):
            u = (fr // rate) % 2
            K(P["legs"][0], "rotation_euler", fr, (R(25 if u else -10), 0, 0)); K(P["legs"][1], "rotation_euler", fr, (R(-10 if u else 25), 0, 0))

    # ---------------------------------------------------------------- shots
    if name == "rent":
        guy = counter_set()
        D = dale((-1.0, -1.6, 0), 180, sk=False)
        talk(guy, f(0.55), f(0.75)); expr(guy, f(0.2), eyes="normal")
        for k_, xx in enumerate((0.5, 1.2)):
            sk1 = skate(None, (xx, 0.4, 1.32 + 0.16), 0.9, TAN, face_on=True, rot=0)
            appear_at(sk1["root"], f(0.6 + 0.05 * k_))
            K(sk1["root"], "location", f(0.6), (xx, 0.5, 1.48)); K(sk1["root"], "location", f(0.8), (xx, -0.1, 1.48))
        caps3("ADULT SKATE\nNIGHT", "ERIE, PA", "RENTING\nSKATES", (NEON, WHITE, GOLD), cuts=(0.3, 0.55))
        cam_key(c, 1, (5.5, -7.5, 3.0), (0, 0.5, 1.6), lens=26); cam_key(c, N, (4.5, -5.0, 2.6), (0.3, 0.2, 1.5), lens=30)

    elif name == "skates":
        rink(lights=True)
        L = skate(None, (-0.7, 0, 0.18 * 2.5), 2.5, TAN, rot=-20); Rr = skate(None, (0.7, 0, 0.18 * 2.5), 2.5, TAN, rot=20)
        yap(L, f(0.05), f(0.2)); yap(Rr, f(0.22), f(0.42)); yap(L, f(0.45), f(0.95), rate=3); yap(Rr, f(0.47), f(0.95), rate=3)
        for fr in range(f(0.45), N, 6):
            K(L["root"], "rotation_euler", fr, (0, 0, R(-20 + (10 if (fr // 6) % 2 else -5))))
            K(Rr["root"], "rotation_euler", fr, (0, 0, R(20 - (10 if (fr // 6) % 2 else -5))))
        a1 = text("<- LEFT", 0.6, GOLD, (-1.6, -1.2, 2.4)); appear_at(a1, f(0.05))
        a2 = text("CANADA ->", 0.6, RED, (1.6, -1.2, 2.4)); appear_at(a2, f(0.22))
        hide_from(a1, f(0.45)); hide_from(a2, f(0.45))
        caps3("LEFT", "CANADA", "LIKE AN OLD\nMARRIED COUPLE", (GOLD, RED, PINK), cuts=(0.2, 0.44))
        cam_key(c, 1, (0, -6.5, 1.6), (0, 0, 1.0), lens=28); cam_key(c, N, (0, -5.5, 1.4), (0, 0, 1.0), lens=30)

    elif name == "ass":
        spots = rink(); spots_move(spots, N)
        crowd(14, ring=(4, 9))
        D = dale((0, 0, 0.2), 0)
        K(D["root"], "location", 1, (-3, -1, 0.2)); K(D["root"], "location", f(0.38), (0, 0, 0.2))
        flail(D, f(0.15), f(0.4)); expr(D, f(0.2), eyes="wide")
        K(D["root"], "rotation_euler", f(0.38), (0, 0, 0)); K(D["root"], "rotation_euler", f(0.44), (R(-80), 0, 0))
        K(D["root"], "location", f(0.44), (0, 0.4, 0.45))
        expr(D, f(0.45), eyes="closed"); arms(D, f(0.45), l=(170, 30), r=(170, 30))
        shk(f(0.44), f(0.55), amp=0.15)
        n40 = text("40 PEOPLE", 0.9, GOLD, (0, 10, 4.5), extrude=0.1); appear_at(n40, f(0.6))
        caps3("ADULT SKATE", "*THUD*", "FLAT ON\nHIS ASS", (NEON, WHITE, GOLD), cuts=(0.42, 0.55))
        cam_key(c, 1, (-3.0, -12.0, 4.0), (-1.5, 0, 1.2), lens=26); cam_key(c, f(0.4), (-1.0, -10.0, 4.0), (0, 0, 1.0), lens=28)
        cam_key(c, N, (0.5, -6.0, 3.5), (0, 0.6, 0.5), lens=28)

    elif name == "grandma":
        spots = rink(); spots_move(spots, N)
        D = dale((0, 0.4, 0.45), 0); D["root"].rotation_euler = (R(-80), 0, 0); expr(D, 1, eyes="wide")
        G = grandma((4, 0, 0.2), 0)
        laps = 4
        for i in range(0, laps * 12 + 1):
            fr = f(0.03 + 0.92 * i / (laps * 12)); a = 2 * math.pi * i / 12
            K(G["root"], "location", fr, (math.cos(a) * 3.6, 0.4 + math.sin(a) * 3.6, 0.2), "LINEAR")
            K(G["root"], "rotation_euler", fr, (0, 0, a + math.pi), "LINEAR")
        arms(G, f(0.45), r=(170, 10)); arms(G, 1, r=(0, 10))
        expr(G, f(0.45), eyes="closed")
        caps3("SEQUINS", "BACKWARDS", "EVERY.\nSINGLE. LAP.", (SEQ, NEON2, RED), cuts=(0.25, 0.48))
        lap = text("LAP 11", 0.8, GOLD, (0, 6, 4.2), extrude=0.1); appear_at(lap, f(0.3))
        cam_key(c, 1, (0, -8.0, 4.5), (0, 0.6, 0.8), lens=26); cam_key(c, N, (0, -7.0, 4.0), (0, 0.6, 1.0), lens=28)

    elif name == "wall":
        rink(lights=True)
        W = wall_face((0.8, -4.83, 0.0), 1.0, rot=180)
        D = dale((-0.7, -3.9, 0.2), 0)
        arms(D, f(0.05), l=(80, 10), r=(80, 10))
        D["root"].rotation_euler = (R(12), 0, 0); expr(D, 1, eyes="wide")
        for fr in range(1, N, 8): K(D["legs"][0], "rotation_euler", fr, (R(20 if (fr // 8) % 2 else -20), 0, 0))
        for fr in range(f(0.28), f(0.92), 4): K(W["mouth"], "scale", fr, big(W["mouth"], 3.5) if (fr // 4) % 2 == 0 else big(W["mouth"], 1), "CONSTANT")
        caps3("*GRABS WALL*", "\"EVERYBODY\nGRABS ME\"", "\"I'M NOT YOUR\nGODDAMN MOTHER\"", (WHITE, GOLD, RED), cuts=(0.25, 0.55))
        cam_key(c, 1, (3.5, -0.5, 2.0), (0, -4.6, 1.0), lens=24); cam_key(c, N, (3.0, -1.2, 1.7), (0.1, -4.6, 0.9), lens=26)

    elif name == "dj":
        spots = rink(); spots_move(spots, N)
        g, L = dj_booth((0, 14, 0))
        lava_go(L, 1, N)
        for i in range(5):
            P = trucker("hp%d" % i, seed=40 + i); P["root"].location = (-6 + i * 3, 6, 0.2); skates_on(P); face(P, 180)
            for fr in range(f(0.3), N, 12):
                u = (fr // 12 + i) % 2
                arms(P, fr, l=(90 if u else 0, 20), r=(0 if u else 90, 20))
                K(P["legs"][u], "rotation_euler", fr, (R(-40), 0, 0)); K(P["legs"][1 - u], "rotation_euler", fr, (0, 0, 0))
        hp = text("HOKEY POKEY", 0.9, GOLD, (0, 13, 5.0), extrude=0.1); appear_at(hp, f(0.4))
        rep = text("(AGAIN)", 0.6, WHITE, (0, 13, 4.0), extrude=0.1); appear_at(rep, f(0.6))
        hide_from(hp, f(0.72)); hide_from(rep, f(0.72))
        caps3("DJ LAVA LAMP", "ONLY PLAYS\nTHE HOKEY POKEY", "ONE-SONG\nJACKASS", (LAVA, GOLD, RED), cuts=(0.32, 0.72))
        cam_key(c, 1, (0, 9.5, 3.0), (0, 14.2, 2.6), lens=26); cam_key(c, f(0.32), (0, 10.0, 3.0), (0, 14.2, 2.6), lens=26)
        cam_key(c, f(0.33), (5.0, -2.0, 4.0), (0, 8, 2.0), lens=24, kind="CONSTANT"); cam_key(c, f(0.72), (4.0, -1.0, 4.0), (0, 8, 2.0), lens=24)
        cam_key(c, f(0.73), (0, 10.2, 2.9), (0, 14.2, 2.6), lens=28, kind="CONSTANT"); cam_key(c, N, (0, 10.8, 2.9), (0, 14.2, 2.7), lens=30)

    elif name == "exit":
        # part A: inside, yanked to the exit (0 -> 0.3); part B: outside down the hill (0.3 -> 1)
        lake(hill=True)
        D = dale((0, 62, 10.2), 0); flail(D, 1, N, rate=3); expr(D, 1, eyes="wide", mouth="huge")
        K(D["root"], "location", 1, (0, 60.6, 10.2)); K(D["root"], "location", f(0.3), (0, 59.5, 10.2))
        ys = [59.5, 55, 48, 40, 33, 28, 15, 0, -15]
        for i, y in enumerate(ys):
            K(D["root"], "location", f(0.3 + 0.7 * i / (len(ys) - 1)), (0, y, hill_pos(y)), "LINEAR")
        K(D["root"], "rotation_euler", f(0.3), (R(-18.4), 0, 0)); K(D["root"], "rotation_euler", f(0.62), (R(-18.4), 0, 0)); K(D["root"], "rotation_euler", f(0.68), (0, 0, 0))
        sparks(f(0.2), f(0.32), (0, 61, 11), n=16, color=(1, 1, 1))
        capseq([("THE RIGHT\nSKATE WINS", RED, 0.03, 0.22), ("*FIRE EXIT*", WHITE, 0.23, 0.45), ("60 MPH", GOLD, 0.46, 0.7),
                ("FROZEN\nLAKE ERIE", NEON2, 0.71, None)])
        cam_key(c, 1, (2, 52, 12.5), (0, 60, 11), lens=26); cam_key(c, f(0.3), (2, 53, 12.0), (0, 59, 11), lens=28)
        for i, y in enumerate(ys):
            t = 0.3 + 0.7 * i / (len(ys) - 1)
            if t < 0.4: continue
            z = hill_pos(y)
            cam_key(c, f(t), (10, y - 8, z + 4.0), (0, y - 1, z + 1.0), lens=26, kind="LINEAR")

    elif name == "beavers":
        lake()
        net((0, 9, 0))
        D = dale((0, 8.3, 0.2), 0); arms(D, 1, l=(10, 80), r=(10, 80)); expr(D, 1, eyes="wide")
        Bs = [beaver((x, y, 0), 0, seed=i) for i, (x, y) in enumerate(((-2.5, 2), (0.5, 0.5), (3, 2.5), (-1, -2), (2, -2.5)))]
        for i, B in enumerate(Bs):
            for fr in range(1, N, 10):
                K(B["root"], "location", fr, (B["root"].location[0] + random.Random(fr + i).uniform(-0.6, 0.6), B["root"].location[1], 0))
                K(B["stick"], "rotation_euler", fr, (R(25 if (fr // 10 + i) % 2 else -30), 0, R(-10)))
        hits = [0.12, 0.27, 0.42, 0.5, 0.58, 0.72, 0.85]
        for j, t in enumerate(hits):
            B = Bs[j % len(Bs)]; s0 = B["root"].location
            pk = cyl(0.18, 0.08, BLACK, (s0[0], s0[1] - 0.5, 0.05), verts=10)
            K(pk, "location", f(t) - 6, (s0[0], s0[1] - 0.5, 0.05), "LINEAR"); K(pk, "location", f(t), (random.Random(j).uniform(-1, 1), 8.7, random.Random(j + 9).uniform(0.4, 1.6)), "LINEAR")
            K(pk, "scale", 1, (0, 0, 0), "CONSTANT"); K(pk, "scale", f(t) - 6, (1, 1, 1), "CONSTANT")
            K(D["root"], "rotation_euler", f(t), (R(-10), 0, 0)); K(D["root"], "rotation_euler", f(t) + 3, (0, 0, 0))
        lamp = ball((0.5, 0.5, 0.5), RED, (0, 10.5, 2.4))
        for fr in range(f(0.12), N, 5): K(lamp, "scale", fr, (1, 1, 1) if (fr // 5) % 2 else (0.2, 0.2, 0.2), "CONSTANT")
        sc = text("BEAVERS 47\nDALE 0", 0.7, WHITE, (-3.2, 11, 3.6), extrude=0.08); appear_at(sc, f(0.6))
        caps3("BEAVER HOCKEY", "DALE IS\nTHE GOAL", "TOOTHY\nLITTLE SHITS", (TAN, WHITE, RED), cuts=(0.3, 0.62))
        cam_key(c, 1, (3.0, -8.0, 3.2), (0, 5, 1.2), lens=26); cam_key(c, N, (2.0, -5.5, 2.4), (0, 6, 1.3), lens=28)

    elif name == "shack":
        lake()
        sh = shack_obj((0, 0, 0))
        P = fisher((0.3, 0.3, 0), 200)
        hide_from(sh, f(0.1))
        burst(f(0.1), f(0.4), (0, 0.5, 1.3), n=26, col=(0.55, 0.33, 0.18), spread=3.5, sz=0.3, yb=(-0.2, 1.0))
        D = dale((0, 25, 0.2), 0); flail(D, 1, f(0.1), rate=3)
        K(D["root"], "location", 1, (0, 22, 0.2), "LINEAR"); K(D["root"], "location", f(0.1), (0, 1, 0.2), "LINEAR")
        K(D["root"], "location", f(0.22), (-0.6, -2.6, 0.45)); K(D["root"], "rotation_euler", f(0.12), (0, 0, 0)); K(D["root"], "rotation_euler", f(0.22), (R(-80), 0, R(20)))
        expr(D, f(0.2), eyes="closed")
        shk(f(0.1), f(0.25), amp=0.2)
        expr(P, f(0.25), eyes="wide"); talk(P, f(0.32), f(0.95))
        fish = text("FISH: 0", 0.5, WHITE, (-1.8, 1.5, 2.6), rot=(R(90), 0, R(15)), extrude=0.06); appear_at(fish, f(0.45))
        caps3("*CRASH*", "SCARED OFF\nEVERY FISH", "YOU ROLLING\nDUMBASS", (WHITE, NEON2, RED), cuts=(0.3, 0.7))
        cam_key(c, 1, (6.0, -8.0, 3.0), (0, 2, 1.2), lens=24); cam_key(c, f(0.3), (5.0, -7.5, 2.6), (0, 0, 1.0), lens=26)
        cam_key(c, N, (3.5, -6.0, 2.0), (0.2, 0, 1.0), lens=28)

    elif name == "waddle":
        lake(hill=True)
        D = dale((0, 32, hill_pos(32)), 180)
        ys = [32, 36, 40, 44, 48]
        for i, y in enumerate(ys):
            K(D["root"], "location", f(0.05 + 0.5 * i / (len(ys) - 1)), (0, y, hill_pos(y) + 0.1), "LINEAR")
        for fr in range(1, f(0.58), 5):
            u = (fr // 5) % 2
            K(D["root"], "rotation_euler", fr, (R(-18), R(10 if u else -10), R(180)))
            K(D["legs"][u], "rotation_euler", fr, (R(-20), 0, 0)); K(D["legs"][1 - u], "rotation_euler", fr, (R(10), 0, 0))
        hide_from(D["root"], f(0.6))
        # inside: couples skate
        couples = []
        for i in range(4):
            a = trucker("ca%d" % i, seed=60 + i); b = trucker("cb%d" % i, seed=70 + i)
            for P in (a, b): skates_on(P); appear_at(P["root"], f(0.6), pop=False)
            ang0 = i * math.pi / 2
            for k in range(13):
                fr = f(0.6 + 0.4 * k / 12); ang = ang0 + k * 0.25
                for j, P in enumerate((a, b)):
                    r = 6 + j * 1.1
                    K(P["root"], "location", fr, (math.cos(ang) * r, 106 + math.sin(ang) * r, 0.2), "LINEAR")
                    K(P["root"], "rotation_euler", fr, (0, 0, ang), "LINEAR")
            arms(a, f(0.6), r=(0, 40)); arms(b, f(0.6), l=(0, 40))
        # rink interior far away from the lake
        g = empty("rinkin", None, (0, 100, -40))
        plane((40, 30), WOOD, (0, 6, 0.0), parent=g)
        box((40, 0.5, 9), (0.2, 0.08, 0.32), (0, 21, 4.5), g)
        sign("COUPLES SKATE", (0, 20.6, 6.5), size=(14, 0.3, 1.8), color=PINK, tcol=WHITE, tsize=0.95, parent=g)
        for x in (-9, 9): heart((x, 20.4, 6.5), 1.6, parent=g)
        g.location = (0, 100, 0)
        for P in couples: pass
        caps3("4 HOURS", "BACK INSIDE", "COUPLES SKATE", (WHITE, NEON, PINK), cuts=(0.4, 0.6))
        cam_key(c, 1, (7, 26, 3.5), (0, 32, 1.5), lens=26); cam_key(c, f(0.58), (7, 42, 9.0), (0, 48, 6.8), lens=26)
        cam_key(c, f(0.6), (0, 88, 6.0), (0, 112, 3.0), lens=24, kind="CONSTANT"); cam_key(c, N, (0, 90, 5.0), (0, 112, 3.5), lens=24)

    elif name == "nobody":
        spots = rink(couples=True); spots_move(spots, N)
        D = dale((0, 2, 0.2), 0)
        G = grandma((-4, 6, 0.2), 200)
        g, L = dj_booth((4, 12, 0)); lava_go(L, 1, N)
        W = wall_face((10, -5.2, 0.0))
        expr(D, 1, eyes="normal"); arms(D, f(0.32), l=(40, 40)); arms(D, f(0.52), r=(40, 40))
        K(G["root"], "rotation_euler", f(0.33), (0, 0, R(200))); K(G["root"], "rotation_euler", f(0.38), (0, 0, R(20)))
        K(L["root"], "rotation_euler", f(0.53), (0, 0, 0)); K(L["root"], "rotation_euler", f(0.58), (0, 0, R(180)))
        K(W["root"], "location", f(0.74), (10, -5.2, 0)); K(W["root"], "location", f(0.8), (13, -5.2, 0))
        expr(D, f(0.85), eyes="closed")
        capseq([("NOBODY", WHITE, 0.03, 0.31), ("NOT THE\nGRANDMA", SEQ, 0.32, 0.52), ("NOT THE\nLAVA LAMP", LAVA, 0.53, 0.73),
                ("NOT EVEN THE\nDAMN WALL", RED, 0.74, None)])
        cam_key(c, 1, (0, -6.0, 3.0), (0, 3, 1.5), lens=26); cam_key(c, f(0.31), (0, -5.0, 2.8), (0, 3, 1.5), lens=28)
        cam_key(c, f(0.32), (-1.0, 0.0, 2.2), (-4, 6, 1.6), lens=30, kind="CONSTANT"); cam_key(c, f(0.52), (-1.2, 0.5, 2.2), (-4, 6, 1.6), lens=32)
        cam_key(c, f(0.53), (4, 7.0, 3.0), (4, 12.2, 2.6), lens=28, kind="CONSTANT"); cam_key(c, f(0.73), (4, 7.5, 3.0), (4, 12.2, 2.6), lens=30)
        cam_key(c, f(0.74), (6.0, -10.0, 2.0), (10, -5.2, 0.7), lens=28, kind="CONSTANT"); cam_key(c, N, (7.0, -10.0, 2.0), (11, -5.2, 0.7), lens=28)

    elif name == "unbuckle":
        spots = rink(); spots_move(spots, N)
        D = dale((0, 0, 0.2), 0)
        for s_ in D["sk"]: hide_from(s_["root"], f(0.12))
        so = socks(D)
        for s_ in so: appear_at(s_, f(0.12), pop=False)
        K(D["root"], "location", f(0.11), (0, 0, 0.2)); K(D["root"], "location", f(0.14), (0, 0, 0.0))
        expr(D, f(0.15), eyes="wide")
        Lk = skate(None, (-0.19, -0.06, 0.15), 1.0, WHITE); Rk = skate(None, (0.19, -0.06, 0.15), 1.0, WHITE)
        for k, sk in enumerate((Lk, Rk)):
            appear_at(sk["root"], f(0.12), pop=False)
            x0 = -0.19 if k == 0 else 0.19
            K(sk["root"], "location", f(0.12), (x0, -0.06, 0.15)); K(sk["root"], "location", f(0.18), (x0 * 2, -0.8, 0.5))
            K(sk["root"], "location", f(0.24), (x0 * 1.5, -1.5, 0.18))
            for j in range(8):
                a = j * 0.5
                K(sk["root"], "location", f(0.3 + 0.08 * j), (x0 * 1.6 + math.sin(a) * 2, -1.5 + j * 1.6, 0.18))
            K(sk["root"], "rotation_euler", f(0.3), (0, 0, R(180))); K(sk["root"], "rotation_euler", N, (0, 0, R(180)))
        for i in range(5):
            h = heart((math.sin(i) * 1.2, 2 + i * 1.8, 1.4), 0.5); appear_at(h, f(0.4 + i * 0.08))
        caps3("*UNBUCKLE*", "UNDER THE\nDISCO LIGHTS", "TWO-FACED\nLITTLE BASTARDS", (WHITE, NEON2, RED), cuts=(0.25, 0.6))
        cam_key(c, 1, (1.5, -3.0, 0.9), (0, 0, 0.4), lens=26); cam_key(c, f(0.25), (1.5, -3.2, 1.0), (0, 0.5, 0.4), lens=26)
        cam_key(c, N, (0, -6.0, 3.0), (0, 6, 0.5), lens=26)

    elif name == "sad":
        spots = rink(); spots_move(spots, N)
        D = dale((0, -5.7, 0.0), 180, sk=False, tears=True); so = socks(D)
        arms(D, 1, l=(50, 10), r=(50, 10)); expr(D, 1, eyes="closed")
        cry(D, f(0.3), N)
        Lk = skate(None, (0, 6, 0.18 * 1.6), 1.6, WHITE); Rk = skate(None, (0, 6, 0.18 * 1.6), 1.6, WHITE)
        for k, sk in enumerate((Lk, Rk)):
            for j in range(13):
                a = j * 0.45 + k * 0.5
                K(sk["root"], "location", f(j / 12), (math.cos(a) * 3.5, 7 + math.sin(a) * 3.5, 0.29), "LINEAR")
                K(sk["root"], "rotation_euler", f(j / 12), (0, 0, a), "LINEAR")
        h = heart((0, 7, 3.2), 0.9); appear_at(h, f(0.65))
        for fr in range(f(0.65), N, 8): K(h, "scale", fr, (0.9, 0.9, 0.9) if (fr // 8) % 2 else (1.1, 1.1, 1.1))
        caps3("IN HIS SOCKS", "A BIG\nSAD MAN", "HIS OWN SHOES\nFELL IN LOVE", (SOCK, WHITE, PINK), cuts=(0.3, 0.6))
        cam_key(c, 1, (-2.5, -1.5, 2.0), (0, -5.6, 1.8), lens=28); cam_key(c, f(0.6), (-2.0, -2.2, 2.0), (0, -5.6, 1.9), lens=30)
        cam_key(c, f(0.61), (0.6, -4.5, 2.4), (0, 7, 0.6), lens=26, kind="CONSTANT"); cam_key(c, N, (0.6, -4.0, 2.3), (0, 7, 0.6), lens=28)

    elif name == "kiss":
        spots = rink(); spots_move(spots, N)
        Lk = skate(None, (-1.2, 0, 0.18 * 2.4), 2.4, WHITE, rot=90); Rk = skate(None, (1.2, 0, 0.18 * 2.4), 2.4, WHITE, rot=-90)
        K(Lk["root"], "location", 1, (-1.6, 0, 0.43)); K(Lk["root"], "location", f(0.08), (-0.75, 0, 0.43))
        K(Rk["root"], "location", 1, (1.6, 0, 0.43)); K(Rk["root"], "location", f(0.08), (0.75, 0, 0.43))
        h = heart((0, -0.3, 2.0), 0.6); appear_at(h, f(0.1))
        G = grandma((-30, 0, 0.2), 0, tears=True); cry(G, f(0.28), N); expr(G, f(0.28), eyes="closed", mouth="open")
        g, L = dj_booth((30, 0, 0)); lava_go(L, f(0.5), N, rate=6)
        for i in range(4):
            P = trucker("cd%d" % i, seed=80 + i); P["root"].location = (27 + i * 2, -3, 0.2); skates_on(P); face(P, 0)
            for fr in range(f(0.55), N, 6):
                u = (fr // 6) % 2
                arms(P, fr, l=(30, 70 if u else 20), r=(30, 70 if u else 20))
                K(P["root"], "rotation_euler", fr, (0, 0, R(15 if u else -15)))
        cd = text("CHICKEN DANCE", 0.6, GOLD, (30, 2, 3.9), extrude=0.08); appear_at(cd, f(0.6))
        capseq([("*MWAH*", PINK, 0.03, 0.26), ("THE GRANDMA\nCRIES", SEQ, 0.27, 0.48), ("FINALLY\nSOMETHING ELSE", WHITE, 0.49, 0.68),
                ("FOR FUCK'S\nSAKE", RED, 0.69, None)])
        cam_key(c, 1, (0, -5.5, 1.6), (0, 0, 1.0), lens=28); cam_key(c, f(0.26), (0, -5.0, 1.6), (0, 0, 1.0), lens=30)
        cam_key(c, f(0.27), (-30, -3.8, 2.2), (-30, 0, 1.9), lens=32, kind="CONSTANT"); cam_key(c, f(0.48), (-30, -3.4, 2.2), (-30, 0, 1.9), lens=34)
        cam_key(c, f(0.49), (30, -9.0, 3.0), (30, 0, 2.0), lens=24, kind="CONSTANT"); cam_key(c, N, (30, -8.0, 3.0), (30, 0, 2.0), lens=26)

    elif name == "closing":
        guy = counter_set(closing=True)
        D = dale((1.4, -1.6, 0), 180, sk=False); so = socks(D)
        expr(guy, 1, eyes="normal"); talk(guy, f(0.05), f(0.92))
        s1 = sign("EVERY\nTHURSDAY", (-2.8, 0.2, 2.6), size=(2.4, 0.1, 1.4), color=GOLD, tcol=BLACK, tsize=0.42); appear_at(s1, f(0.3))
        s2 = sign("DEPOSIT\nNON-REFUNDABLE", (2.8, 0.2, 2.6), size=(3.0, 0.1, 1.4), color=RED, tcol=WHITE, tsize=0.36); appear_at(s2, f(0.55))
        caps3("CLOSING TIME", "EVERY\nTHURSDAY", "BIG GUY", (WHITE, GOLD, RED), cuts=(0.28, 0.78))
        cam_key(c, 1, (-2.0, -7.5, 2.8), (0.4, 0.6, 1.9), lens=24); cam_key(c, N, (-1.6, -6.6, 2.6), (0.4, 0.6, 1.9), lens=26)

    elif name == "next":
        guy = counter_set()
        D = dale((0, -1.4, 0), 180, sk=False)
        line = []
        for i in range(5):
            P = trucker("ln%d" % i, seed=90 + i); P["root"].location = (0.3 * (i % 2), -3.5 - i * 1.6, 0); face(P, 180); line.append(P)
        K(D["legs"][1], "rotation_euler", f(0.45), (0, 0, 0)); K(D["legs"][1], "rotation_euler", f(0.55), (R(-95), 0, 0))
        K(D["root"], "location", f(0.45), (0, -1.4, 0)); K(D["root"], "location", f(0.55), (0, -1.6, 0.38))
        big = box((0.55, 0.8, 0.3), BOOT, (0, -0.15, -0.85), D["legs"][1]); appear_at(big, f(0.55))
        expr(D, f(0.6), eyes="normal")
        n1 = text("#1", 0.9, GOLD, (0.0, -1.5, 3.5), rot=(R(90), 0, R(180)), extrude=0.08); appear_at(n1, f(0.3))
        caps3("NEXT THURSDAY", "FIRST IN LINE", "SIZE 15", (NEON, WHITE, GOLD), cuts=(0.3, 0.55))
        cam_key(c, 1, (-5.0, -6.0, 2.8), (0, -2.0, 1.4), lens=24); cam_key(c, f(0.45), (-5.8, -3.8, 2.6), (0, -1.0, 1.3), lens=24)
        cam_key(c, N, (-5.6, -3.6, 2.6), (0, -0.8, 1.3), lens=24)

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
