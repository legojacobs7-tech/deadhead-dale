"""Episode 29: Mini Golf."""
import sys, random, math
sys.path.insert(0, "/home/claude/deadhead-dale/studio")

S = ["Dale and Gary play mini golf in Myrtle Beach, and Gary's cheating before they even pay.",
     "Hole one is a windmill smoking a cigarette, and it hates every goddamn person here.",
     "Every time Dale putts, the windmill swats his ball into the parking lot, the spinning asshole.",
     "Gary kicks his ball in with his boot and writes down a one, the lying sack of shit.",
     "Hole six is a giant clown head. It chews Dale's ball, spits it out and says, needs salt, fatso.",
     "Hole nine is a pirate ship with real pirates, retired, and bitter as hell they ended up at a putt-putt.",
     "On hole twelve, Dale's ball rolls into the fake volcano, and the volcano erupts for real.",
     "Lava, ash, screaming families. The whole damn Pompeii thing.",
     "Two thousand years later, archaeologists dig Dale up, still crouched over his putter.",
     "They put him in a museum. The plaque says, Big Man, Losing At Mini Golf.",
     "A kid on a field trip taps the glass and says his grip's all wrong. The little shit's right.",
     "Dale cracks out of the ash, back on hole twelve. Gary didn't even notice he was gone, the self-centered prick.",
     "Hole eighteen eats the ball for good. The sign says Thanks For Playing, the thieving bastard.",
     "Dale reaches in up to his shoulder, and something down there shakes his hand. Hell of a grip.",
     "Final score: Gary eighteen, Dale four hundred and twelve. Gary gets the scorecard laminated.",
     "In the parking lot, Gary says, best two out of three, and pays for the next round with Dale's wallet."]

SHOTS = [(0, "myrtle"), (1, "windmill"), (2, "swat"), (3, "gary"), (4, "clown"), (5, "pirates"), (6, "volcano"), (7, "pompeii"),
         (8, "dig"), (9, "museum"), (10, "kid"), (11, "crack"), (12, "eighteen"), (13, "reach"), (14, "score"), (15, "parking")]

SFX = {"myrtle": [(0.1, "whoosh", 0.3), (0.7, "cha", 0.3)], "windmill": [(0.2, "grind", 0.25), (0.6, "burp", 0.3)],
       "swat": [(0.25, "ding", 0.3), (0.42, "crash", 0.4), (0.6, "whoosh", 0.4), (0.8, "crash", 0.3)],
       "gary": [(0.2, "chomp", 0.3), (0.55, "ding", 0.4)], "clown": [(0.3, "chomp", 0.5), (0.45, "chomp", 0.5), (0.58, "burp", 0.5)],
       "pirates": [(0.15, "horn", 0.25), (0.6, "sob", 0.2)],
       "volcano": [(0.25, "ding", 0.3), (0.55, "crash", 0.5), (0.62, "grind", 0.5)],
       "pompeii": [(0.05, "crash", 0.4), (0.2, "siren", 0.3), (0.5, "flock", 0.2)],
       "dig": [(0.15, "grind", 0.3), (0.5, "grind", 0.3), (0.8, "whoosh", 0.3)], "museum": [(0.2, "ding", 0.3), (0.7, "cha", 0.3)],
       "kid": [(0.15, "ring", 0.25), (0.25, "ring", 0.25), (0.75, "buzz", 0.3)],
       "crack": [(0.08, "crash", 0.6), (0.12, "picfall", 0.4), (0.6, "whoosh", 0.3)],
       "eighteen": [(0.2, "chomp", 0.5), (0.3, "burp", 0.3), (0.7, "buzz", 0.3)],
       "reach": [(0.2, "whoosh", 0.3), (0.55, "ding", 0.3), (0.75, "grind", 0.3)],
       "score": [(0.2, "cha", 0.4), (0.7, "ding", 0.3)], "parking": [(0.3, "cha", 0.4), (0.75, "horn", 0.3)]}

GOLD = (0.95, 0.75, 0.15); RED = (0.85, 0.12, 0.1); BLUE = (0.15, 0.35, 0.75); NAVY = (0.1, 0.15, 0.35)
STEEL = (0.65, 0.67, 0.7); TURF = (0.15, 0.62, 0.25); TURF2 = (0.12, 0.52, 0.2); BRICK = (0.75, 0.35, 0.22)
GARYSH = (0.25, 0.45, 0.25); ASH = (0.55, 0.55, 0.55); ASHD = (0.42, 0.42, 0.43); LAVA = (1.0, 0.35, 0.05)
LAVA2 = (1.0, 0.7, 0.1); ROCK = (0.4, 0.3, 0.25); SAND = (0.92, 0.82, 0.6); WOOD = (0.5, 0.3, 0.15)
PINK = (0.95, 0.6, 0.7); TEAL = (0.2, 0.7, 0.7); PURPLE = (0.55, 0.25, 0.65); CREAM = (0.97, 0.95, 0.88)


def build(name, N):
    import bpy
    from kit import (reset, person, cam_key, arms, walk, expr, talk, face, appear_at, hide_from, K, box, ball,
                     cyl, cone, plane, text, empty, R, WHITE, BLACK, SKIN, BOOT, BROWN, MOUTH, sign, confetti, cry,
                     outdoor, sparks, car)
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

    def facebits(parent, loc, s=1.0, mouth_w=0.2, col=BLACK, eye_h=0.1):
        x0, y0, z0 = loc
        ey = [box((0.07 * s, 0.03, eye_h * s), col, (x0 + x * s, y0, z0 + 0.08 * s), parent) for x in (-0.1, 0.1)]
        flat = box((mouth_w * s, 0.03, 0.035 * s), col, (x0, y0, z0 - 0.08 * s), parent)
        op = box((mouth_w * 0.9 * s, 0.03, 0.12 * s), MOUTH, (x0, y0, z0 - 0.09 * s), parent); op["_s"] = tuple(op.scale); flat["_s"] = tuple(flat.scale)
        op.scale = (0, 0, 0)
        return dict(flat=flat, open=op, eyes=ey)

    def ftalk(Fc, f0, f1, rate=4):
        on = True
        so = tuple(Fc["open"]["_s"]); sf = tuple(Fc["flat"]["_s"])
        for fr in range(f0, f1, rate):
            K(Fc["open"], "scale", fr, so if on else (0, 0, 0), "CONSTANT"); K(Fc["flat"], "scale", fr, (0, 0, 0) if on else sf, "CONSTANT"); on = not on
        K(Fc["open"], "scale", f1, (0, 0, 0), "CONSTANT"); K(Fc["flat"], "scale", f1, sf, "CONSTANT")

    def dale(loc=(0, 0, 0), rot=0, tears=False, putter_=True):
        D = person("dale", tears=tears)
        D["root"].location = loc; face(D, rot)
        if putter_: D["putter"] = putter(D["hands"][1])
        return D

    def gary(loc, rot=0, putter_=True):
        G = person("gary", shirt=GARYSH, pants=(0.4, 0.35, 0.3), hat=None, belly=False, mustache=False, hair=(0.6, 0.6, 0.6))
        box((0.5, 0.05, 0.08), BLACK, (0, -0.42, 0.42), G["neck"])
        G["root"].location = loc; face(G, rot)
        if putter_: G["putter"] = putter(G["hands"][1], col=BLUE)
        return G

    def putter(hand, col=RED):
        g = empty("putter", hand, (0, 0, 0))
        cyl(0.03, 1.1, STEEL, (0, 0, -0.5), g, verts=6); box((0.1, 0.1, 0.25), col, (0, 0, -0.05), g)
        box((0.3, 0.1, 0.1), (0.3, 0.3, 0.32), (0.1, 0, -1.05), g)
        return g

    def putt_pose(P, fr):
        arms(P, fr, l=(25, -25), r=(25, -15))

    def swing(P, f0, f1):
        K(P["arms"][1], "rotation_euler", f0, (R(-25), R(15), 0)); K(P["arms"][1], "rotation_euler", f0 + 6, (R(-5), R(15), 0))
        K(P["arms"][1], "rotation_euler", f1, (R(-50), R(15), 0))

    def golfball(loc, parent=None):
        return ball((0.18, 0.18, 0.18), WHITE, loc, parent)

    def course(bg=(0.6, 0.82, 0.98), palms=True):
        reset(bg); plane((160, 160), SAND)
        plane((30, 30), TURF2, (0, 4, 0.01))

    def lane(loc, length=8, width=2.4, rot=0):
        g = empty("lane", None, loc); g.rotation_euler = (0, 0, R(rot))
        box((width, length, 0.06), TURF, (0, 0, 0.03), g)
        for sx in (-1, 1): box((0.25, length, 0.3), BRICK, (sx * width / 2, 0, 0.15), g)
        box((width + 0.25, 0.25, 0.3), BRICK, (0, length / 2, 0.15), g)
        return g

    def hole(loc, parent=None):
        g = empty("hole", parent, loc)
        cyl(0.2, 0.02, BLACK, (0, 0, 0.065), g, verts=12)
        cyl(0.02, 1.4, WHITE, (0.0, 0.0, 0.7), g, verts=6); box((0.5, 0.02, 0.32), RED, (0.25, 0, 1.25), g)
        return g

    def palm(loc, s=1.0):
        g = empty("palm", None, loc); g.scale = (s, s, s)
        for k in range(6): cyl(0.22 - k * 0.015, 1.0, (0.55, 0.4, 0.2), (k * 0.08, 0, 0.5 + k * 0.95), g, rot=(0, R(5), 0), verts=6)
        for k in range(6):
            a = k * math.pi / 3; box((2.2, 0.5, 0.06), (0.15, 0.55, 0.2), (0.48 + math.cos(a) * 1.0, math.sin(a) * 1.0, 6.0), g, rot=(R(-20 if k % 2 else 15), R(20), a))
        return g

    def windmill(loc, s=1.0):
        g = empty("wm", None, loc); g.scale = (s, s, s)
        cone(1.6, 1.0, 4.0, (0.85, 0.85, 0.8), (0, 0, 2.0), g, verts=8)
        cone(1.1, 0.0, 1.2, RED, (0, 0, 4.6), g, verts=8)
        box((0.9, 0.3, 1.0), (0.2, 0.15, 0.1), (0, -1.45, 0.5), g)
        Fc = facebits(g, (0, -1.25, 2.6), s=2.4, mouth_w=0.3)
        for x in (-0.25, 0.25): box((0.35, 0.06, 0.08), BLACK, (x, -1.25, 3.05), g, rot=(0, R(20 if x < 0 else -20), 0))
        cig = empty("cig", g, (0.35, -1.45, 2.3))
        cyl(0.05, 0.6, WHITE, (0.25, -0.05, 0), cig, rot=(0, R(80), 0), verts=6)
        ball((0.1, 0.1, 0.1), (1, 0.4, 0.1), (0.55, -0.05, 0), cig)
        hub = empty("hub", g, (0, -1.45, 3.6))
        cyl(0.18, 0.3, (0.3, 0.2, 0.1), (0, 0, 0), hub, rot=(R(90), 0, 0))
        for k in range(4):
            b = empty("blade", hub, (0, 0, 0)); b.rotation_euler = (0, R(k * 90), 0)
            box((0.6, 0.08, 2.4), (0.6, 0.4, 0.2), (0, -0.1, 1.4), b)
            for j in range(4): box((0.62, 0.1, 0.04), (0.4, 0.25, 0.1), (0, -0.12, 0.5 + j * 0.6), b)
        smoke = [ball((0.25, 0.25, 0.25), (0.85, 0.85, 0.85), (1.0, -1.5, 2.4 + k * 0.4), g) for k in range(4)]
        return dict(root=g, face=Fc, hub=hub, smoke=smoke)

    def spin(hub, f0, f1, speed=6):
        K(hub, "rotation_euler", f0, (0, 0, 0), "LINEAR"); K(hub, "rotation_euler", f1, (0, R(speed * (f1 - f0)), 0), "LINEAR")

    def smoke_loop(sm, f1, base):
        for k, o in enumerate(sm):
            for fr in range(1 + k * 6, f1, 24):
                K(o, "location", fr, base, "LINEAR"); K(o, "location", fr + 23, (base[0] + 0.6, base[1], base[2] + 2.0), "LINEAR")

    def clown(loc, s=1.0):
        g = empty("clown", None, loc); g.scale = (s, s, s)
        ball((3.0, 2.6, 3.0), CREAM, (0, 0, 1.6), g, sub=2)
        for sx in (-1, 1): ball((1.1, 1.1, 1.1), (0.95, 0.4, 0.1), (sx * 1.5, 0.3, 2.4), g, sub=2)
        ball((0.5, 0.5, 0.5), RED, (0, -1.35, 1.9), g)
        for sx in (-1, 1):
            box((0.4, 0.1, 0.5), (0.3, 0.55, 0.95), (sx * 0.6, -1.12, 2.5), g); box((0.15, 0.12, 0.2), BLACK, (sx * 0.6, -1.18, 2.5), g)
        cone(0.7, 0.0, 1.4, PURPLE, (0, 0.1, 3.6), g, verts=8)
        jaw = empty("jaw", g, (0, -0.9, 0.8))
        box((1.6, 0.5, 0.12), RED, (0, -0.2, 0.25), jaw)
        mouth = box((1.4, 0.3, 0.7), BLACK, (0, -1.05, 0.7), g)
        box((1.6, 0.4, 0.12), RED, (0, -1.1, 1.1), g)
        return dict(root=g, jaw=jaw)

    def chomp(jaw, f0, f1, rate=5):
        for fr in range(f0, f1, rate):
            K(jaw, "location", fr, (0, -0.9, 0.8 if (fr // rate) % 2 else 0.4), "CONSTANT")
        K(jaw, "location", f1, (0, -0.9, 0.8), "CONSTANT")

    def pirate(loc, rot=0, seed=0):
        rnd = random.Random(seed)
        P = person("pirate%d" % seed, shirt=rnd.choice([(0.85, 0.85, 0.8), (0.4, 0.2, 0.15), (0.2, 0.2, 0.3)]), pants=(0.25, 0.2, 0.15),
                   hat=None, belly=rnd.random() < 0.7, mustache=True, hair=(0.8, 0.8, 0.8))
        box((1.1, 0.5, 0.25), BLACK, (0, 0, 0.82), P["neck"]); cone(0.35, 0.0, 0.35, BLACK, (0, 0, 1.0), P["neck"], verts=3)
        box((0.18, 0.04, 0.16), BLACK, (0.15, -0.42, 0.4), P["neck"])
        ball((0.6, 0.35, 0.4), (0.85, 0.85, 0.85), (0, -0.3, 0.0), P["neck"])
        P["root"].location = loc; face(P, rot)
        return P

    def sit(P, z=0.0):
        P["hips"].location = (0, 0, 0.92 - 0.45 + z)
        for lp in P["legs"]: lp.rotation_euler = (R(80), 0, 0)

    def ship(loc):
        g = empty("ship", None, loc)
        box((3.6, 8.0, 1.8), WOOD, (0, 0, 0.9), g); cone(1.8, 0.2, 2.2, WOOD, (0, -5.0, 1.2), g, rot=(R(-90), 0, 0), verts=4)
        box((3.8, 8.2, 0.2), (0.35, 0.2, 0.08), (0, 0, 1.85), g)
        cyl(0.15, 7, (0.4, 0.25, 0.1), (0, 0.5, 4.5), g)
        box((3.4, 0.08, 2.6), CREAM, (0, 0.5, 5.6), g)
        box((1.2, 0.1, 0.8), BLACK, (0, 0.5, 8.2), g); text("X", 0.6, WHITE, (0, 0.44, 8.2), g)
        return g

    def volcano(loc, s=1.0):
        g = empty("volc", None, loc); g.scale = (s, s, s)
        cone(3.0, 0.8, 3.6, ROCK, (0, 0, 1.8), g, verts=10)
        cyl(0.75, 0.1, LAVA, (0, 0, 3.58), g, verts=10)
        for k in range(5): box((0.25, 0.1, 1.2 - k * 0.15), LAVA, (-1.2 + k * 0.55, -1.5 - (k % 2) * 0.3, 2.2 - k * 0.1), g, rot=(R(-35), 0, 0))
        box((1.0, 0.1, 0.8), BLACK, (0, -2.4, 0.4), g)
        return g

    def erupt(f0, f1, center, n=30, seed=3, h=8):
        rnd = random.Random(seed)
        for i in range(n):
            o = ball((0.5, 0.5, 0.5), rnd.choice([LAVA, LAVA2, ROCK]), center)
            st = f0 + rnd.randint(0, max(1, (f1 - f0) // 2))
            d = (rnd.uniform(-6, 6), rnd.uniform(-6, 4))
            K(o, "scale", 1, (0, 0, 0), "CONSTANT"); K(o, "scale", st - 1, (0, 0, 0), "CONSTANT"); K(o, "scale", st, (0.5, 0.5, 0.5), "CONSTANT")
            K(o, "location", st, center, "LINEAR")
            K(o, "location", st + 10, (center[0] + d[0] * 0.5, center[1] + d[1] * 0.5, center[2] + h * rnd.uniform(0.6, 1.0)))
            K(o, "location", st + 22, (center[0] + d[0], center[1] + d[1], 0.2))

    def ash_fall(f0, f1, n=60, seed=5, area=(10, 10), cz=0):
        rnd = random.Random(seed)
        for i in range(n):
            x = rnd.uniform(-area[0], area[0]); y = rnd.uniform(-area[1], area[1])
            o = box((0.12, 0.12, 0.12), ASHD, (x, y, 9))
            st = f0 + rnd.randint(0, max(1, f1 - f0 - 10))
            K(o, "location", f0, (x, y, 9 + rnd.uniform(0, 3)), "LINEAR"); K(o, "location", f1, (x + rnd.uniform(-1, 1), y, 0.1), "LINEAR")

    def statue(loc, rot=0, s=1.0):
        """Ash-covered Dale crouched over his putter."""
        P = person("statue", shirt=ASH, pants=ASHD, skin=ASH, hat=None, hair=ASHD)
        box((0.86, 0.82, 0.3), ASHD, (0, 0.02, 0.75), P["neck"]); box((0.66, 0.42, 0.05), ASHD, (0, -0.55, 0.63), P["neck"])
        P["hips"].location = (0, 0, 0.7)
        for lp in P["legs"]: lp.rotation_euler = (R(35), 0, 0)
        P["torso"].rotation_euler = (R(30), 0, 0)
        for sp in P["arms"]: sp.rotation_euler = (R(-20), 0, 0)
        g = empty("pt", P["hands"][1], (0, 0, 0)); cyl(0.04, 1.1, ASHD, (0, 0, -0.5), g, verts=6); box((0.3, 0.1, 0.1), ASHD, (0.1, 0, -1.05), g)
        P["root"].location = loc; P["root"].scale = (s, s, s); face(P, rot)
        return P

    def digger(loc, rot=0, seed=0):
        P = person("dig%d" % seed, shirt=(0.75, 0.65, 0.45), pants=(0.45, 0.4, 0.3), hat=None, belly=False, mustache=seed % 2 == 0,
                   hair=(0.3, 0.2, 0.1))
        cyl(0.6, 0.06, (0.85, 0.78, 0.55), (0, 0, 0.78), P["neck"]); ball((0.75, 0.7, 0.4), (0.85, 0.78, 0.55), (0, 0, 0.86), P["neck"])
        br = empty("brush", P["hands"][1], (0, 0, 0)); cyl(0.03, 0.4, WOOD, (0, 0, -0.2), br, verts=6); box((0.15, 0.1, 0.15), (0.9, 0.85, 0.6), (0, 0, -0.45), br)
        P["root"].location = loc; face(P, rot)
        return P

    def kid(loc, rot=0, seed=0, col=(0.9, 0.3, 0.3)):
        P = person("kid%d" % seed, shirt=col, hat=None, belly=False, mustache=False, hair=(0.3, 0.2, 0.1))
        box((0.55, 0.1, 0.4), (0.3, 0.3, 0.8), (0, 0.38, 0.35), P["torso"])
        P["root"].location = loc; P["root"].scale = (0.6, 0.6, 0.6); face(P, rot); return P

    def museum_set():
        reset((0.88, 0.86, 0.82))
        plane((60, 60), (0.75, 0.65, 0.5))
        for x in range(-20, 21, 2): box((0.04, 60, 0.01), (0.62, 0.52, 0.4), (x, 0, 0.005))
        box((60, 0.3, 10), (0.9, 0.88, 0.84), (0, 5, 5))
        for x in (-6, 6): box((2.0, 0.1, 1.4), (0.55, 0.35, 0.25), (x, 4.83, 3.5))
        sign("HALL OF\nANCIENT LOSERS", (0, 4.8, 6.6), size=(5.0, 0.1, 1.5), color=NAVY, tcol=GOLD, tsize=0.5)

    def glass_case(loc):
        g = empty("case", None, loc)
        box((2.6, 2.6, 0.8), (0.3, 0.25, 0.22), (0, 0, 0.4), g)
        for sx in (-1, 1): box((0.05, 2.6, 3.0), (0.85, 0.95, 1.0), (sx * 1.3, 0, 2.3), g)
        box((2.6, 2.6, 0.05), (0.85, 0.95, 1.0), (0, 0, 3.8), g)
        for sx in (-1, 1): box((0.06, 0.06, 3.0), STEEL, (sx * 1.3, -1.3, 2.3), g)
        pl = empty("plaque", g, (0, -1.35, 0.45))
        box((1.9, 0.06, 0.6), GOLD, (0, 0, 0), pl)
        text("BIG MAN,", 0.18, BLACK, (0, -0.04, 0.12), pl); text("LOSING AT MINI GOLF", 0.15, BLACK, (0, -0.04, -0.12), pl)
        return g

    def scorecard(loc, s=1.0, lam=False):
        g = empty("card", None, loc); g.scale = (s, s, s)
        box((2.6, 0.05, 3.4), WHITE, (0, 0, 0), g)
        text("SCORECARD", 0.35, NAVY, (0, -0.04, 1.3), g)
        text("GARY ..... 18", 0.32, BLUE, (0, -0.04, 0.45), g)
        text("DALE .... 412", 0.32, RED, (0, -0.04, -0.35), g)
        lamb = box((2.85, 0.09, 3.65), (0.8, 0.9, 1.0), (0, 0.04, 0), g)
        return g, lamb

    def fence_lot():
        plane((80, 80), (0.3, 0.3, 0.32), (0, 0, 0.005))
        for x in range(-16, 17, 4): box((0.15, 4, 0.01), WHITE, (x, 4, 0.02))

    def course_dressing(seed=1):
        rnd = random.Random(seed)
        for i in range(6):
            palm((rnd.choice([-1, 1]) * rnd.uniform(6, 12), rnd.uniform(4, 16), 0), s=rnd.uniform(0.8, 1.1))

    # ------------------------------------------------------------ shots
    if name == "myrtle":
        course()
        sign("MYRTLE BEACH\nPUTT-PUTT PARADISE", (0, 9, 4.5), size=(8, 0.2, 2.2), color=TEAL, tcol=WHITE, tsize=0.7)
        for x in (-3.6, 3.6): cyl(0.15, 4, WOOD, (x, 9.1, 2))
        bth = empty("booth", None, (3.5, 4.0, 0)); box((2.4, 1.6, 2.4), PINK, (0, 0, 1.2), bth); box((2.6, 1.8, 0.2), WHITE, (0, 0, 2.5), bth)
        sign("PAY HERE", (0, -0.85, 1.9), size=(1.8, 0.1, 0.4), color=WHITE, tcol=RED, tsize=0.28, parent=bth)
        course_dressing(2)
        lane((-1.8, 5.0, 0), length=6)
        hole((-1.8, 7.0, 0))
        D = dale((2.2, 0.5, 0), 0); G = gary((-1.8, 3.0, 0), 0)
        gb = golfball((-1.8, 2.4, 0.15))
        K(G["legs"][1], "rotation_euler", f(0.25), (0, 0, 0)); K(G["legs"][1], "rotation_euler", f(0.3), (R(60), 0, 0)); K(G["legs"][1], "rotation_euler", f(0.38), (R(-50), 0, 0))
        K(G["root"], "rotation_euler", f(0.2), (0, 0, 0)); K(G["root"], "rotation_euler", f(0.25), (0, 0, R(180)))
        K(gb, "location", f(0.38), (-1.8, 3.6, 0.15)); K(gb, "location", f(0.5), (-1.8, 7.0, 0.15), "LINEAR"); K(gb, "location", f(0.52), (-1.8, 7.0, -0.2))
        K(D["root"], "rotation_euler", f(0.4), (0, 0, 0)); K(D["root"], "rotation_euler", f(0.45), (0, 0, R(-60)))
        t1 = cap("MYRTLE BEACH", 0.45, TEAL); appear_at(t1, f(0.05)); hide_from(t1, f(0.4))
        t2 = cap("GARY'S CHEATING", 0.42, WHITE); appear_at(t2, f(0.42)); hide_from(t2, f(0.7))
        t3 = cap("BEFORE THEY\nEVEN PAY", 0.38, GOLD); appear_at(t3, f(0.72))
        cam_key(c, 1, (2.0, -7.0, 3.2), (0, 4, 2.6), lens=24); cam_key(c, N, (1.5, -4.5, 2.6), (-0.6, 3, 1.8), lens=26)

    elif name == "windmill":
        course(); course_dressing(3)
        lane((0, 0, 0), length=10)
        W = windmill((0, 4.5, 0), s=1.0)
        spin(W["hub"], 1, N, speed=3)
        smoke_loop(W["smoke"], N, (1.0, -1.5, 2.4))
        ftalk(W["face"], f(0.5), f(0.9), rate=5)
        t1 = cap("HOLE ONE", 0.5, WHITE); appear_at(t1, f(0.04)); hide_from(t1, f(0.3))
        t2 = cap("SMOKING", 0.5, (0.85, 0.85, 0.85)); appear_at(t2, f(0.32)); hide_from(t2, f(0.55))
        t3 = cap("HATES EVERY\nGODDAMN PERSON", 0.36, RED); appear_at(t3, f(0.58))
        cam_key(c, 1, (0, -6.0, 1.6), (0, 4, 3.0), lens=24); cam_key(c, N, (0.5, -2.0, 2.4), (0, 4, 3.2), lens=26)

    elif name == "swat":
        course(); course_dressing(3)
        lane((0, 0, 0), length=10)
        W = windmill((0, 4.5, 0), s=1.0)
        spin(W["hub"], 1, N, speed=4)
        smoke_loop(W["smoke"], N, (1.0, -1.5, 2.4))
        D = dale((0.35, -2.5, 0), -90); putt_pose(D, 1)
        gb = golfball((0, -2.6, 0.15))
        for k, ff in enumerate((0.1, 0.55)):
            st = f(ff)
            swing(D, st - 6 if st > 6 else 1, st + 8)
            K(gb, "location", st, (0, -2.6, 0.15)); K(gb, "location", st + 10, (0, 2.4, 0.15), "LINEAR")
            K(gb, "location", st + 22, (-14 if k == 0 else 14, -6, 9), "LINEAR"); K(gb, "location", st + 23, (0, -2.6, 0.15), "CONSTANT")
        ftalk(W["face"], f(0.2), f(0.4), rate=4)
        expr(D, f(0.75), eyes="closed")
        t1 = cap("*SWAT*", 0.55, GOLD); appear_at(t1, f(0.12) + 10); hide_from(t1, f(0.5))
        t2 = cap("PARKING LOT", 0.45, WHITE); appear_at(t2, f(0.52)); hide_from(t2, f(0.75))
        t3 = cap("SPINNING\nASSHOLE", 0.45, RED); appear_at(t3, f(0.77))
        cam_key(c, 1, (3.6, -5.0, 2.4), (0, 1, 1.6), lens=24); cam_key(c, N, (3.0, -4.2, 2.6), (0, 2, 2.0), lens=24)

    elif name == "gary":
        course(); course_dressing(4)
        lane((0, 0, 0), length=8)
        hole((0, 3.0, 0))
        G = gary((0.3, -0.5, 0), 180); gb = golfball((0, 0.2, 0.15))
        walk(G, 1, f(0.15), (0.3, -1.5, 0), (0.1, -0.3, 0))
        K(G["legs"][1], "rotation_euler", f(0.18), (0, 0, 0)); K(G["legs"][1], "rotation_euler", f(0.22), (R(-50), 0, 0)); K(G["legs"][1], "rotation_euler", f(0.3), (R(40), 0, 0))
        K(gb, "location", f(0.22), (0, 0.2, 0.15)); K(gb, "location", f(0.32), (0, 3.0, 0.15), "LINEAR"); K(gb, "location", f(0.34), (0, 3.0, -0.2))
        K(G["root"], "rotation_euler", f(0.4), (0, 0, R(180))); K(G["root"], "rotation_euler", f(0.45), (0, 0, R(20)))
        pad = empty("pad", G["hands"][0], (0, -0.1, -0.1)); box((0.5, 0.04, 0.6), WHITE, (0, -0.1, 0), pad); text("1", 0.4, BLUE, (0, -0.14, 0), pad)
        appear_at(pad, f(0.45), pop=False)
        arms(G, f(0.45), l=(80, -15), r=(70, -30))
        t1 = cap("KICKS IT IN", 0.45, WHITE); appear_at(t1, f(0.05)); hide_from(t1, f(0.42))
        t2 = cap("WRITES DOWN\nA ONE", 0.4, BLUE); appear_at(t2, f(0.45)); hide_from(t2, f(0.7))
        t3 = cap("LYING SACK\nOF SHIT", 0.45, RED); appear_at(t3, f(0.72))
        cam_key(c, 1, (2.6, -3.5, 1.6), (0, 0.5, 0.8), lens=26); cam_key(c, f(0.42), (2.2, -3.0, 1.6), (0, 1.0, 0.8), lens=26)
        cam_key(c, f(0.44), (0.8, -4.4, 2.2), (0.1, -0.3, 1.6), lens=28, kind="CONSTANT"); cam_key(c, N, (0.7, -3.8, 2.2), (0.1, -0.3, 1.6), lens=28)

    elif name == "clown":
        course(); course_dressing(5)
        lane((0, -1.0, 0), length=8)
        C = clown((0, 3.5, 0), s=1.2)
        D = dale((0.35, -3.0, 0), -90); putt_pose(D, 1)
        gb = golfball((0, -3.1, 0.15))
        swing(D, 1, f(0.08))
        K(gb, "location", f(0.05), (0, -3.1, 0.15)); K(gb, "location", f(0.25), (0, 2.2, 0.15), "LINEAR"); K(gb, "location", f(0.27), (0, 2.5, 1.0))
        chomp(C["jaw"], f(0.27), f(0.5))
        K(gb, "location", f(0.5), (0, 2.5, 1.0)); K(gb, "location", f(0.6), (0.2, -2.0, 0.5)); K(gb, "location", f(0.65), (0.3, -2.9, 0.15))
        K(gb, "scale", f(0.27), (0.18, 0.18, 0.18), "CONSTANT"); K(gb, "scale", f(0.28), (0, 0, 0), "CONSTANT"); K(gb, "scale", f(0.5), (0.18, 0.18, 0.18), "CONSTANT")
        chomp(C["jaw"], f(0.68), f(0.95), rate=4)
        t1 = cap("HOLE SIX", 0.5, WHITE); appear_at(t1, f(0.03)); hide_from(t1, f(0.27))
        t2 = cap("*CHEW CHEW*", 0.45, PURPLE); appear_at(t2, f(0.29)); hide_from(t2, f(0.66))
        t3 = cap("NEEDS SALT,\nFATSO", 0.45, RED); appear_at(t3, f(0.68))
        cam_key(c, 1, (3.0, -6.0, 2.0), (0, 1.0, 1.8), lens=24); cam_key(c, f(0.66), (1.5, -3.0, 2.2), (0, 3.0, 2.2), lens=26)
        cam_key(c, N, (1.2, -2.0, 2.3), (0, 3.0, 2.3), lens=28)

    elif name == "pirates":
        course(); course_dressing(6)
        plane((20, 14), (0.2, 0.5, 0.8), (0, 4, 0.02))
        sh = ship((0, 4, 0)); sh.rotation_euler = (0, 0, R(90))
        Ps = [pirate((x, 4 + y, 1.95), r, seed=i) for i, (x, y, r) in enumerate(((-2.4, -0.6, 10), (0, -0.8, 0), (2.4, -0.5, -15)))]
        for i, P in enumerate(Ps):
            if i != 1: sit(P, 0.0)
            pass
        arms(Ps[1], 1, l=(10, 10), r=(60, -5)); talk(Ps[1], f(0.6), f(0.85))
        mug = cyl(0.15, 0.3, (0.75, 0.6, 0.3), (0, 0, -0.1), Ps[1]["hands"][1], verts=8)
        expr(Ps[0], 1, eyes="closed"); expr(Ps[2], f(0.3), eyes="closed")
        t1 = cap("HOLE NINE", 0.5, WHITE); appear_at(t1, f(0.03)); hide_from(t1, f(0.3))
        t2 = cap("REAL PIRATES.\nRETIRED.", 0.38, GOLD); appear_at(t2, f(0.32)); hide_from(t2, f(0.62))
        t3 = cap("BITTER AS HELL", 0.42, RED); appear_at(t3, f(0.64))
        cam_key(c, 1, (0, -9.0, 3.6), (0, 4, 4.0), lens=26); cam_key(c, N, (0.3, -5.0, 3.4), (0, 3.5, 3.4), lens=28)

    elif name == "volcano":
        course(); course_dressing(7)
        lane((0, -1.0, 0), length=8)
        V = volcano((0, 4.5, 0))
        D = dale((0.35, -3.5, 0), -90); putt_pose(D, 1)
        gb = golfball((0, -3.6, 0.15)); swing(D, 1, f(0.08))
        K(gb, "location", f(0.05), (0, -3.6, 0.15)); K(gb, "location", f(0.3), (0, 2.1, 0.15), "LINEAR"); K(gb, "location", f(0.32), (0, 2.2, -0.2))
        erupt(f(0.52), N, (0, 4.5, 3.6), n=34, h=9)
        shk(f(0.52), f(0.9), amp=0.12)
        expr(D, f(0.55), eyes="wide", mouth="huge")
        t1 = cap("HOLE TWELVE", 0.48, WHITE); appear_at(t1, f(0.03)); hide_from(t1, f(0.5))
        t2 = cap("ERUPTS\nFOR REAL", 0.5, LAVA); appear_at(t2, f(0.55))
        cam_key(c, 1, (3.2, -7.5, 2.0), (0, 1, 2.0), lens=24); cam_key(c, f(0.5), (2.5, -6.5, 2.0), (0, 2, 2.4), lens=24)
        cam_key(c, N, (4.5, -11.0, 3.0), (0, 3, 5.0), lens=22)

    elif name == "pompeii":
        course((0.45, 0.35, 0.32)); course_dressing(7)
        V = volcano((0, 8.0, 0), s=1.3)
        erupt(1, N, (0, 8.0, 4.7), n=40, h=10, seed=8)
        ash_fall(1, N, n=90, area=(10, 10))
        for i in range(5):
            P = person("fam%d" % i, shirt=[PINK, TEAL, GOLD, BLUE, (0.9, 0.5, 0.2)][i], hat=None, belly=i % 2 == 0, mustache=i == 0, hair=(0.3, 0.2, 0.1))
            x0 = -5 + i * 2.3
            if i >= 3: P["root"].scale = (0.6, 0.6, 0.6)
            walk(P, 1, N, (x0, 2.0 - i * 0.4, 0), (x0 + (6 if i % 2 else -6), -4 - i * 0.5, 0), step=4)
            face(P, 30 if i % 2 == 0 else -30); arms(P, 2, l=(160, 10), r=(160, 10)); expr(P, 1, eyes="wide", mouth="huge")
        D = dale((0.5, -0.5, 0), 0, putter_=True); expr(D, 1, eyes="wide", mouth="huge")
        t1 = cap("LAVA. ASH.", 0.45, LAVA); appear_at(t1, f(0.03)); hide_from(t1, f(0.32))
        t2 = cap("SCREAMING\nFAMILIES", 0.42, WHITE); appear_at(t2, f(0.34)); hide_from(t2, f(0.6))
        t3 = cap("THE WHOLE DAMN\nPOMPEII THING", 0.34, LAVA2); appear_at(t3, f(0.62))
        cam_key(c, 1, (2.0, -8.0, 2.2), (0, 2, 3.0), lens=24); cam_key(c, N, (1.0, -6.0, 2.6), (0, 2, 3.8), lens=22)
        shk(1, N, amp=0.06)

    elif name == "dig":
        reset((0.85, 0.75, 0.6)); plane((120, 120), (0.7, 0.6, 0.45))
        box((8, 6, 0.4), (0.55, 0.45, 0.35), (0, 2, -0.1))
        for x in (-3.5, 3.5):
            for y in (-0.5, 4.5): cyl(0.05, 1.2, WOOD, (x, y, 0.6), verts=4)
        for y in (-0.5, 4.5): box((7, 0.02, 0.02), (0.9, 0.85, 0.2), (0, y, 1.1))
        St = statue((0, 2, 0), 0)
        dirt = box((2.2, 2.2, 2.6), (0.55, 0.42, 0.3), (0, 2, 1.3))
        K(dirt, "scale", 1, (2.2, 2.2, 2.6)); K(dirt, "location", 1, (0, 2, 1.3))
        K(dirt, "scale", f(0.6), (2.2, 2.2, 0.2)); K(dirt, "location", f(0.6), (0, 2, 0.1))
        Ds = [digger((x, y, 0), r, seed=i) for i, (x, y, r) in enumerate(((-1.6, 1.4, -60), (1.6, 1.6, 60), (0.6, 3.6, 160)))]
        for i, P in enumerate(Ds):
            for fr in range(1 + i * 3, N, 10):
                K(P["arms"][1], "rotation_euler", fr, (R(-70), 0, 0)); K(P["arms"][1], "rotation_euler", fr + 5, (R(-40), 0, 0))
            K(P["torso"], "rotation_euler", 1, (R(20), 0, 0))
        t1 = cap("2,000\nYEARS LATER", 0.45, GOLD); appear_at(t1, f(0.03)); hide_from(t1, f(0.45))
        t2 = cap("STILL CROUCHED\nOVER HIS PUTTER", 0.32, WHITE); appear_at(t2, f(0.5))
        cam_key(c, 1, (0.5, -7.0, 5.5), (0, 2, 0.8), lens=26); cam_key(c, N, (1.5, -3.5, 2.6), (0, 2, 1.4), lens=28)

    elif name == "museum":
        museum_set()
        gc = glass_case((0, 1.5, 0))
        St = statue((0, 1.5, 0.8), 0)
        sign("NO\nTOUCHING", (3.0, 1.5, 1.2), size=(1.0, 0.08, 0.7), color=WHITE, tcol=RED, tsize=0.22)
        cyl(0.04, 1.2, STEEL, (3.0, 1.55, 0.6), verts=6)
        t1 = cap("THE MUSEUM", 0.45, GOLD); appear_at(t1, f(0.03)); hide_from(t1, f(0.38))
        t2 = cap("BIG MAN,\nLOSING AT MINI GOLF", 0.3, WHITE); appear_at(t2, f(0.42))
        cam_key(c, 1, (0, -7.0, 3.2), (0, 1.5, 2.4), lens=26); cam_key(c, f(0.4), (0, -5.0, 2.6), (0, 1.5, 2.0), lens=28)
        cam_key(c, N, (0, -2.2, 1.0), (0, 0.15, 0.6), lens=30)

    elif name == "kid":
        museum_set()
        gc = glass_case((0, 1.5, 0))
        St = statue((0, 1.5, 0.8), 0)
        kids = [kid((x, -0.8 - abs(x) * 0.2, 0), 0 if x == 0.3 else (180 if True else 0), seed=i, col=col) for i, (x, col) in
                enumerate(((0.3, (0.9, 0.3, 0.3)), (-1.6, (0.3, 0.6, 0.9)), (1.8, (0.4, 0.8, 0.4))))]
        K0 = kids[0]; face(K0, 180)
        for P in kids[1:]: face(P, 180 + (20 if P["root"].location.x < 0 else -20))
        for fr in range(f(0.1), f(0.3), 5):
            K(K0["arms"][1], "rotation_euler", fr, (R(-100 if (fr // 5) % 2 else -80), 0, 0))
        K(K0["root"], "rotation_euler", f(0.32), (0, 0, R(180))); K(K0["root"], "rotation_euler", f(0.36), (0, 0, R(0)))
        talk(K0, f(0.38), f(0.65))
        t1 = cap("*TAP TAP*", 0.45, WHITE); appear_at(t1, f(0.08)); hide_from(t1, f(0.34))
        t2 = cap("HIS GRIP'S\nALL WRONG", 0.4, GOLD); appear_at(t2, f(0.38)); hide_from(t2, f(0.68))
        t3 = cap("THE LITTLE\nSHIT'S RIGHT", 0.4, RED); appear_at(t3, f(0.7))
        cam_key(c, 1, (2.5, -4.5, 2.0), (0, 0.5, 1.4), lens=26); cam_key(c, f(0.34), (2.0, -4.0, 1.8), (0, 0.5, 1.3), lens=26)
        cam_key(c, f(0.36), (0.3, -2.6, 1.0), (0.3, -0.8, 1.0), lens=28, kind="CONSTANT"); cam_key(c, f(0.68), (0.3, -2.3, 1.0), (0.3, -0.8, 1.0), lens=28)
        cam_key(c, f(0.7), (1.2, -3.0, 2.8), (0, 1.5, 1.8), lens=26, kind="CONSTANT"); cam_key(c, N, (1.0, -2.6, 2.6), (0, 1.5, 1.8), lens=26)

    elif name == "crack":
        course(); course_dressing(7)
        lane((0, -1.0, 0), length=8)
        V = volcano((0, 4.5, 0))
        D = dale((0.35, -2.0, 0), -90); putt_pose(D, 1)
        St = statue((0.35, -2.0, 0), -90)
        appear_at(St["root"], 1, pop=False); hide_from(St["root"], f(0.08))
        appear_at(D["root"], f(0.08), pop=False)
        rnd = random.Random(3)
        for i in range(24):
            o = box((0.35, 0.35, 0.2), ASH, (0.35, -2.0, 1.5))
            d = (rnd.uniform(-3, 3), rnd.uniform(-3, 3))
            K(o, "scale", 1, (0, 0, 0), "CONSTANT"); K(o, "scale", f(0.08) - 1, (0, 0, 0), "CONSTANT"); K(o, "scale", f(0.08), (0.35, 0.35, 0.2), "CONSTANT")
            K(o, "location", f(0.08), (0.35 + rnd.uniform(-0.4, 0.4), -2.0, rnd.uniform(0.4, 2.6)))
            K(o, "location", f(0.08) + 14, (0.35 + d[0], -2.0 + d[1], 0.1))
            K(o, "rotation_euler", f(0.08) + 14, (rnd.random() * 6, rnd.random() * 6, 0))
        G = gary((4.5, 1.0, 0), 200)
        for fr in range(f(0.4), N, 8): K(G["root"], "rotation_euler", fr, (0, 0, R(200 if (fr // 8) % 2 else 190)))
        expr(D, f(0.2), eyes="wide")
        shk(f(0.08), f(0.2), amp=0.08)
        t1 = cap("*CRACK*", 0.55, ASH); appear_at(t1, f(0.08)); hide_from(t1, f(0.38))
        t2 = cap("GARY DIDN'T\nEVEN NOTICE", 0.4, GARYSH); appear_at(t2, f(0.42)); hide_from(t2, f(0.7))
        t3 = cap("SELF-CENTERED\nPRICK", 0.4, RED); appear_at(t3, f(0.72))
        cam_key(c, 1, (2.5, -6.0, 2.2), (0.3, -1.6, 1.4), lens=26); cam_key(c, f(0.4), (2.0, -5.5, 2.2), (0.3, -1.6, 1.4), lens=26)
        cam_key(c, N, (0.5, -5.5, 2.4), (3.0, 0.5, 1.6), lens=26)

    elif name == "eighteen":
        course(); course_dressing(8)
        lane((0, -1.0, 0), length=8)
        mouth = empty("h18", None, (0, 2.8, 0))
        box((2.4, 1.6, 1.4), (0.85, 0.25, 0.6), (0, 0, 0.7), mouth); cyl(0.3, 0.1, BLACK, (0, -0.8, 0.25), mouth, rot=(R(90), 0, 0), verts=12)
        sign("THANKS FOR\nPLAYING!", (0, 3.8, 2.6), size=(3.2, 0.15, 1.3), color=GOLD, tcol=RED, tsize=0.45)
        for x in (-1.4, 1.4): cyl(0.08, 2.0, WOOD, (x, 3.9, 1.0), verts=6)
        text("18", 0.5, WHITE, (0, 1.95, 1.0), mouth if False else None)
        D = dale((0.35, -3.0, 0), -90); putt_pose(D, 1); swing(D, 1, f(0.08))
        gb = golfball((0, -3.1, 0.15))
        K(gb, "location", f(0.05), (0, -3.1, 0.15)); K(gb, "location", f(0.25), (0, 2.0, 0.15), "LINEAR"); K(gb, "location", f(0.27), (0, 2.6, 0.15))
        K(gb, "scale", f(0.27), (0.18, 0.18, 0.18), "CONSTANT"); K(gb, "scale", f(0.28), (0, 0, 0), "CONSTANT")
        expr(D, f(0.3), eyes="wide")
        t1 = cap("HOLE EIGHTEEN", 0.45, WHITE); appear_at(t1, f(0.03)); hide_from(t1, f(0.27))
        t2 = cap("*GULP*", 0.55, (0.85, 0.25, 0.6)); appear_at(t2, f(0.28)); hide_from(t2, f(0.55))
        t3 = cap("THIEVING\nBASTARD", 0.45, RED); appear_at(t3, f(0.72))
        cam_key(c, 1, (3.0, -6.5, 2.2), (0, 0.5, 1.4), lens=24); cam_key(c, f(0.5), (1.5, -3.0, 2.0), (0, 2.8, 1.4), lens=26)
        cam_key(c, N, (0.6, -1.6, 2.2), (0, 3.6, 2.4), lens=28)

    elif name == "reach":
        course(); course_dressing(8)
        lane((0, -1.0, 0), length=8)
        mouth = empty("h18", None, (0, 2.8, 0))
        box((2.4, 1.6, 1.4), (0.85, 0.25, 0.6), (0, 0, 0.7), mouth); cyl(0.3, 0.1, BLACK, (0, -0.8, 0.25), mouth, rot=(R(90), 0, 0), verts=12)
        D = dale((0.55, 1.4, 0), 0, putter_=False)
        K(D["root"], "rotation_euler", 1, (0, 0, R(180))); K(D["root"], "location", 1, (0.55, 1.2, 0))
        K(D["hips"], "location", 1, (0, 0, 0.92)); K(D["hips"], "location", f(0.15), (0, 0, 0.4))
        for lp in D["legs"]: K(lp, "rotation_euler", f(0.15), (R(-90), 0, 0))
        K(D["torso"], "rotation_euler", f(0.15), (R(30), 0, 0))
        K(D["arms"][1], "rotation_euler", f(0.15), (R(-90), 0, 0)); K(D["arms"][1], "rotation_euler", f(0.3), (R(-80), 0, 0))
        K(D["root"], "location", f(0.3), (0.45, 1.55, 0))
        for fr in range(f(0.5), f(0.85), 4): K(D["arms"][1], "rotation_euler", fr, (R(-80 if (fr // 4) % 2 else -70), 0, 0))
        expr(D, f(0.5), eyes="wide", mouth="open"); expr(D, f(0.85), eyes="normal", mouth="flat")
        t1 = cap("UP TO HIS\nSHOULDER", 0.4, WHITE); appear_at(t1, f(0.05)); hide_from(t1, f(0.45))
        t2 = cap("*SHAKES HIS HAND*", 0.32, GOLD); appear_at(t2, f(0.5)); hide_from(t2, f(0.75))
        t3 = cap("HELL OF A GRIP", 0.45, RED); appear_at(t3, f(0.77))
        cam_key(c, 1, (-3.5, -1.5, 2.2), (0.3, 1.8, 1.0), lens=26); cam_key(c, N, (-2.4, -0.6, 1.8), (0.3, 1.8, 0.8), lens=28)

    elif name == "score":
        course(); course_dressing(9)
        G = gary((-1.2, 0.5, 0), 20, putter_=False); D = dale((1.4, 0.5, 0), -20, putter_=False)
        card, lamb = scorecard((-0.3, -0.6, 1.6), s=0.42)
        card.rotation_euler = (0, 0, R(15))
        appear_at(lamb, f(0.62), pop=True)
        arms(G, 1, r=(70, -30))
        expr(D, f(0.3), eyes="closed")
        t1 = cap("GARY 18\nDALE 412", 0.5, WHITE); appear_at(t1, f(0.05)); hide_from(t1, f(0.58))
        t2 = cap("LAMINATED", 0.5, (0.6, 0.85, 1.0)); appear_at(t2, f(0.62))
        cam_key(c, 1, (0.5, -4.0, 2.2), (0, 0.2, 1.7), lens=26); cam_key(c, f(0.55), (-0.1, -2.0, 1.75), (-0.3, -0.6, 1.6), lens=30)
        cam_key(c, N, (0.2, -3.2, 2.0), (-0.3, 0.0, 1.7), lens=28)

    elif name == "parking":
        reset((0.98, 0.75, 0.5)); plane((120, 120), SAND); fence_lot()
        sign("MYRTLE BEACH\nPUTT-PUTT PARADISE", (0, 12, 4.5), size=(8, 0.2, 2.2), color=TEAL, tcol=WHITE, tsize=0.7)
        for x in (-3.6, 3.6): cyl(0.15, 4, WOOD, (x, 12.1, 2))
        bth = empty("booth", None, (0.8, 4.5, 0)); box((2.4, 1.6, 2.4), PINK, (0, 0, 1.2), bth); box((2.6, 1.8, 0.2), WHITE, (0, 0, 2.5), bth)
        sign("PAY HERE", (0, -0.85, 1.9), size=(1.8, 0.1, 0.4), color=WHITE, tcol=RED, tsize=0.28, parent=bth)
        car((-5, 2, 0), rot=90, color=(0.8, 0.1, 0.1)); car((6, 1.5, 0), rot=90, color=(0.2, 0.4, 0.8))
        G = gary((-0.8, 1.2, 0), 0, putter_=False); D = dale((1.0, 0.8, 0), -20, putter_=False)
        talk(G, f(0.05), f(0.35))
        wal = empty("wallet", G["hands"][1], (0, -0.05, -0.1)); box((0.35, 0.08, 0.25), BROWN, (0, 0, 0), wal); text("DALE", 0.1, WHITE, (0, -0.05, 0), wal)
        appear_at(wal, f(0.45), pop=True)
        K(G["root"], "rotation_euler", f(0.42), (0, 0, 0)); K(G["root"], "rotation_euler", f(0.48), (0, 0, R(180)))
        walk(G, f(0.5), N, (-0.8, 1.2, 0), (0.4, 3.4, 0))
        arms(G, f(0.5), r=(60, -10))
        expr(D, f(0.6), eyes="wide", mouth="open")
        K(D["root"], "rotation_euler", f(0.55), (0, 0, R(-20))); K(D["root"], "rotation_euler", f(0.6), (0, 0, R(160)))
        t1 = cap("BEST TWO\nOUT OF THREE", 0.42, WHITE); appear_at(t1, f(0.05)); hide_from(t1, f(0.42))
        t2 = cap("DALE'S WALLET", 0.45, RED); appear_at(t2, f(0.46))
        cam_key(c, 1, (0.4, -4.5, 2.4), (0.1, 1.0, 1.9), lens=26); cam_key(c, N, (1.5, -5.5, 3.0), (0.4, 3.5, 2.0), lens=26)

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
