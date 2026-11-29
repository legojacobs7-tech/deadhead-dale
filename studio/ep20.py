"""Episode 20: Gift Wrap."""
import sys, random, math
sys.path.insert(0, "/home/claude/deadhead-dale/studio")

S = ["Dale wraps a present for Gary.",
     "It's a bowling ball, the worst goddamn shape there is to wrap.",
     "The paper's two inches short. It's always two inches short.",
     "He can't find the end of the tape. He picks at it with his thumbnail for forty fucking minutes.",
     "The tape says, you'll never find my end, Dale.",
     "Dale says, I'll find your end, you sticky bitch.",
     "He spins the roll so hard he takes off like a helicopter and hovers over Lubbock.",
     "A hawk flies up next to him and asks if he's single.",
     "Dale says, I'm wrapping a present, mind your own damn business.",
     "He lands in a mall Santa's lap. Santa asks what he wants for Christmas.",
     "Dale says, the end of the tape, you bearded asshole.",
     "Santa doesn't have it. Dale always knew Santa was a fraud.",
     "Back home, the bowling ball has wrapped itself in a grocery bag and a sock.",
     "It looks like shit, but it's proud of itself.",
     "Dale is jealous of a bowling ball, which is a new goddamn low.",
     "On Christmas, Gary opens it and says, oh, a bowling ball.",
     "It's the same ball Gary gave Dale last year, the cheap son of a bitch.",
     "That ball has been going back and forth since 1998. It's tired as hell.",
     "Gary goes in the back to wrap it up for Dale.",
     "Next December, Dale wraps a present for Gary..."]

SHOTS = [(0, "wrap"), (1, "ball"), (2, "short"), (3, "pick"), (4, "tape_talks"), (5, "reply"), (6, "heli"),
         (7, "hawk"), (8, "business"), (9, "santa_lap"), (10, "tape_end"), (11, "fraud"), (12, "bag_ball"),
         (13, "proud"), (14, "jealous"), (15, "gary_opens"), (16, "same_ball"), (17, "back_forth"),
         (18, "gary_wrap"), (19, "wrap_end")]

SFX = {"wrap": [(0.3, "grind", 0.3)], "ball": [(0.3, "crash", 0.3)], "short": [(0.5, "buzz", 0.4)],
       "pick": [(0.2, "grind", 0.3), (0.6, "grind", 0.3)], "tape_talks": [(0.1, "whoosh", 0.3)],
       "reply": [(0.6, "buzz", 0.3)], "heli": [(0.1, "whoosh", 0.6), (0.5, "whoosh", 0.5)], "hawk": [(0.15, "honk", 0.4)],
       "business": [(0.7, "whoosh", 0.4)], "santa_lap": [(0.05, "crash", 0.5), (0.5, "ring", 0.3)],
       "tape_end": [(0.7, "sob", 0.3)], "fraud": [(0.4, "buzz", 0.5)], "bag_ball": [(0.2, "ding", 0.4)],
       "proud": [(0.2, "party", 0.4)], "jealous": [(0.5, "sob", 0.4)], "gary_opens": [(0.1, "grind", 0.4), (0.6, "ding", 0.3)],
       "same_ball": [(0.4, "picfall", 0.4)], "back_forth": [(0.1, "whoosh", 0.4), (0.4, "whoosh", 0.4), (0.7, "whoosh", 0.4)],
       "gary_wrap": [(0.6, "grind", 0.3)], "wrap_end": [(0.3, "grind", 0.3)]}

RED = (0.85, 0.12, 0.1); BLUE = (0.15, 0.35, 0.75); GREEN = (0.15, 0.5, 0.25); GOLD = (0.95, 0.75, 0.15)
BALLC = (0.12, 0.2, 0.55); PAPER = (0.85, 0.15, 0.2); PAPER2 = (0.15, 0.55, 0.3); TAPE = (0.8, 0.85, 0.9)
WALL = (0.82, 0.75, 0.6); WOOD = (0.5, 0.32, 0.16); SANTA = (0.8, 0.08, 0.08); BAG = (0.72, 0.58, 0.4)
LGRAY = (0.75, 0.75, 0.75)


def build(name, N):
    import bpy
    from kit import (reset, person, cam_key, shake, arms, walk, expr, talk, face, appear_at, hide_from, K, box, ball,
                     cyl, cone, plane, text, empty, R, WHITE, BLACK, SKIN, BOOT, BROWN, sign, confetti, outdoor, sparks)
    c = None
    f = lambda x: max(1, int(round(1 + x * (N - 1))))

    # ------------------------------------------------------------ helpers
    def bball(loc, r=0.35, parent=None, faced=False):
        g = empty("bball", parent, loc)
        ball((r * 2, r * 2, r * 2), BALLC, (0, 0, 0), g, sub=2)
        if faced:
            for x in (-0.3, 0.3): box((0.14 * r, 0.05, 0.3 * r), WHITE, (x * r, -0.97 * r, 0.25 * r), g)
            box((0.4 * r, 0.05, 0.08 * r), BLACK, (0, -0.97 * r, -0.25 * r), g)
        else:
            for (x, z, rr) in ((-0.28, 0.3, 0.1), (0.28, 0.3, 0.1), (0, -0.2, 0.15)):
                y = -(max(0.0, 1 - x * x - z * z)) ** 0.5 * r * 0.99
                cyl(rr * r, 0.05, BLACK, (x * r, y, z * r), g, rot=(R(90), 0, 0), verts=10)
        return g

    def tape(loc, s=1.0, parent=None, faced=False):
        g = empty("tape", parent, loc); g.scale = (s, s, s)
        cyl(0.4, 0.25, TAPE, (0, 0, 0), g, rot=(R(90), 0, 0), verts=16)
        cyl(0.22, 0.27, (0.85, 0.75, 0.55), (0, 0, 0), g, rot=(R(90), 0, 0), verts=12)
        if faced:
            for x in (-0.15, 0.15): box((0.06, 0.04, 0.1), BLACK, (x, -0.15, 0.3), g)
            m = box((0.18, 0.04, 0.05), BLACK, (0, -0.15, -0.3), g)
            return g, m
        return g, None

    def dale(loc=(0, 0, 0), rot=0, tears=False):
        D = person("dale", tears=tears); D["root"].location = loc; face(D, rot)
        return D

    def gary(loc, rot=0):
        G = person("gary", shirt=(0.25, 0.45, 0.25), pants=(0.4, 0.35, 0.3), hat=None, belly=False, mustache=False,
                   hair=(0.6, 0.6, 0.6))
        box((0.5, 0.05, 0.08), BLACK, (0, -0.42, 0.42), G["neck"])
        G["root"].location = loc; face(G, rot)
        return G

    def santa(loc=(0, 0, 0), rot=0):
        P = person("santa", shirt=SANTA, pants=SANTA, hat=None, belly=True, mustache=False, hair=WHITE)
        box((0.7, 0.25, 0.55), WHITE, (0, -0.4, 0.1), P["neck"])
        box((0.5, 0.08, 0.1), WHITE, (0, -0.44, 0.22), P["neck"])
        cone(0.42, 0.05, 0.7, SANTA, (0, 0.05, 1.05), P["neck"], verts=10); ball((0.2, 0.2, 0.2), WHITE, (0, 0.1, 1.45), P["neck"])
        cyl(0.44, 0.1, WHITE, (0, 0, 0.75), P["neck"], verts=12)
        box((0.95, 0.66, 0.12), BLACK, (0, 0, -0.03), P["torso"]); box((0.18, 0.05, 0.14), GOLD, (0, -0.48, -0.03), P["torso"])
        P["root"].location = loc; face(P, rot)
        return P

    def hawk(loc, rot=0, s=1.0):
        g = empty("hawk", None, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s, s, s)
        ball((0.5, 0.9, 0.5), (0.45, 0.28, 0.12), (0, 0, 0), g); ball((0.4, 0.5, 0.35), (0.92, 0.88, 0.8), (0, -0.15, -0.1), g)
        hd = empty("hhead", g, (0, -0.45, 0.25)); ball((0.35, 0.35, 0.35), (0.92, 0.88, 0.8), (0, 0, 0), hd)
        cone(0.08, 0.0, 0.2, GOLD, (0, -0.22, -0.03), hd, rot=(R(90), 0, 0), verts=4)
        for x in (-0.09, 0.09): box((0.05, 0.03, 0.05), BLACK, (x, -0.17, 0.06), hd)
        box((0.25, 0.03, 0.04), BLACK, (0, -0.18, 0.13), hd)   # brow
        wings = []
        for x in (-1, 1):
            w = empty("hw", g, (x * 0.2, 0, 0.1)); box((1.2, 0.5, 0.06), (0.4, 0.25, 0.1), (x * 0.6, 0, 0), w); wings.append(w)
        box((0.3, 0.5, 0.05), (0.4, 0.25, 0.1), (0, 0.6, 0), g)
        return dict(root=g, wings=wings, head=hd)

    def flap(wings, f0, f1, rate=5, amt=35):
        for k, fr in enumerate(range(f0, f1, rate)):
            for i, w in enumerate(wings):
                s = 1 if i else -1
                K(w, "rotation_euler", fr, (0, R(s * (amt if k % 2 else -amt)), 0))

    def living(tree=False):
        plane((40, 40), (0.55, 0.38, 0.25))
        for x in range(-20, 21, 1): box((0.03, 40, 0.01), (0.45, 0.3, 0.18), (x, 0, 0.005))
        box((40, 0.3, 8), WALL, (0, 4, 4)); box((0.3, 40, 8), (0.78, 0.7, 0.55), (-7, 0, 4))
        box((2.6, 0.1, 1.8), (0.55, 0.75, 0.9), (2.8, 3.84, 3.2))
        for x in (1.5, 4.1): box((0.15, 0.12, 1.9), WHITE, (x, 3.8, 3.2))
        box((3.5, 1.2, 0.8), (0.35, 0.45, 0.6), (-3.8, 3.0, 0.4)); box((3.5, 0.4, 1.4), (0.35, 0.45, 0.6), (-3.8, 3.5, 1.0))
        # table
        box((2.4, 1.6, 0.12), WOOD, (0, 0.5, 1.3))
        for x in (-1.0, 1.0):
            for y in (-0.1, 1.1): box((0.12, 0.12, 1.3), (0.45, 0.28, 0.14), (x, y, 0.65))
        if tree:
            tr = empty("tree", None, (3.8, 2.5, 0))
            cyl(0.2, 0.6, BROWN, (0, 0, 0.3), tr)
            for i, (r, z) in enumerate(((1.4, 1.3), (1.1, 2.3), (0.75, 3.2))): cone(r, 0, 1.4, GREEN, (0, 0, z), tr, verts=10)
            cone(0.2, 0, 0.3, GOLD, (0, 0, 4.1), tr, verts=5)
            rnd = random.Random(4)
            for i in range(14):
                a = rnd.uniform(0, math.tau); z = rnd.uniform(0.9, 3.2); rr = 1.3 - (z - 0.9) * 0.4
                ball((0.18, 0.18, 0.18), rnd.choice([RED, GOLD, BLUE, WHITE]), (rr * math.cos(a), rr * math.sin(a), z), tr)

    def paper_roll(loc, rot=0):
        g = empty("roll", None, loc); g.rotation_euler = (0, 0, R(rot))
        cyl(0.15, 1.6, PAPER, (0, 0, 0), g, rot=(0, R(90), 0), verts=10)
        for x in (-0.6, 0, 0.6): cyl(0.152, 0.08, PAPER2, (x, 0, 0), g, rot=(0, R(90), 0), verts=10)
        return g

    def wrapped_short(loc, r=0.35):
        g = empty("wrapped", None, loc)
        bball((0, 0, 0), r, g)
        # paper sheet hugging the ball but leaving a gap at the front
        w = 2 * r + 0.08
        box((w, w, 0.05), PAPER, (0, 0, r + 0.02), g); box((w, w, 0.05), PAPER, (0, 0, -r - 0.02), g)
        box((w, 0.05, w), PAPER, (0, r + 0.02, 0), g)
        for x in (-1, 1): box((0.05, w, w), PAPER, (x * (r + 0.02), 0, 0), g)
        box((w, 0.05, r * 0.75), PAPER, (0, -r - 0.02, r * 0.62), g); box((w, 0.05, r * 0.75), PAPER, (0, -r - 0.02, -r * 0.62), g)
        for x in (-0.6, 0.6): box((0.08, 0.06, w), PAPER2, (x * r, -r - 0.04, 0), g)
        return g

    def mall():
        plane((60, 60), (0.82, 0.82, 0.8))
        box((60, 0.3, 10), (0.9, 0.88, 0.85), (0, 8, 5))
        for x in (-8, 8): box((4, 0.2, 2.5), (0.55, 0.75, 0.9), (x, 7.8, 2.5)); box((4, 0.2, 0.6), BLUE, (x, 7.8, 4.2))
        text("FOOD COURT", 0.5, WHITE, (-8, 7.65, 4.2)); text("SHOES", 0.5, WHITE, (8, 7.65, 4.2))
        box((5, 4, 0.4), WHITE, (0, 2, 0.2))   # snow platform
        for x in (-2.2, 2.2): cyl(0.15, 1.2, WHITE, (x, 0.2, 0.9), verts=8); ball((0.3, 0.3, 0.3), RED, (x, 0.2, 1.6))
        th = empty("throne", None, (0, 2.6, 0.4))
        box((1.6, 1.2, 0.8), GOLD, (0, 0, 0.4), th); box((1.6, 0.3, 2.2), SANTA, (0, 0.5, 1.1), th)
        tr = empty("tree", None, (-3.2, 3.5, 0.4))
        for i, (r, z) in enumerate(((1.4, 1.0), (1.1, 2.0), (0.75, 2.9))): cone(r, 0, 1.4, GREEN, (0, 0, z), tr, verts=10)
        sign("SANTA'S\nWORKSHOP", (0, 5.5, 4.0), size=(4.0, 0.15, 1.6), color=SANTA, tsize=0.55)

    def sky_town():
        plane((300, 300), (0.75, 0.68, 0.45))
        rnd = random.Random(6)
        for i in range(40):
            x = rnd.uniform(-60, 60); y = rnd.uniform(-20, 80); h = rnd.uniform(1, 6)
            box((rnd.uniform(2, 5), rnd.uniform(2, 5), h), rnd.choice([(0.85, 0.8, 0.7), (0.7, 0.6, 0.5), (0.6, 0.62, 0.65)]), (x, y, h / 2))
        for y in range(-20, 80, 6): box((0.3, 3, 0.01), WHITE, (0, y, 0.02))
        plane((6, 200), (0.3, 0.3, 0.32), (0, 30, 0.01))

    def drops(f0, f1, P, n=6):
        for i in range(n):
            st = f0 + int((f1 - f0) * i / n); sgn = 1 if i % 2 else -1
            d = box((0.07, 0.07, 0.12), (0.4, 0.7, 1.0), (sgn * 0.4, -0.2, 0.6), P)
            K(d, "scale", 1, (0, 0, 0), "CONSTANT"); K(d, "scale", st, (1, 1, 1), "CONSTANT")
            K(d, "location", st, (sgn * 0.35, -0.25, 0.3), "LINEAR"); K(d, "location", min(f1, st + 12), (sgn * 0.6, -0.3, -0.3), "LINEAR")
            K(d, "scale", min(f1, st + 12), (0, 0, 0), "CONSTANT")

    # ------------------------------------------------------------ shots
    if name in ("wrap", "wrap_end"):
        reset((0.6, 0.6, 0.6)); living(tree=True)
        D = dale((0, 1.75, 0), 0); arms(D, 1, l=(60, 10), r=(60, -10))
        B = bball((0, 0.4, 1.71), 0.35)
        paper_roll((-0.5, 0.9, 1.51), rot=10)
        box((1.6, 1.0, 0.02), PAPER, (0.2, 0.4, 1.37))
        tag = sign("FOR GARY", (0.9, 0.0, 1.55), size=(0.8, 0.04, 0.3), color=WHITE, tcol=RED, tsize=0.2, rot=(R(-30), 0, 0))
        cam_key(c, 1, (1.8, -4.6, 3.2), (0, 0.8, 2.0), lens=26); cam_key(c, N, (1.6, -4.0, 3.0), (0, 0.8, 2.0), lens=27)

    elif name == "ball":
        reset((0.6, 0.6, 0.6)); living()
        B = bball((0, 0.4, 1.71), 0.35)
        box((1.6, 1.0, 0.02), PAPER, (0.2, 0.4, 1.37))
        for k, fr in enumerate(range(1, N, 10)): K(B, "rotation_euler", fr, (0, 0, R(k * 25)))
        t = text("WORST SHAPE", 0.32, RED, (0, 0.3, 2.6)); appear_at(t, f(0.45))
        cam_key(c, 1, (0.6, -2.6, 2.4), (0, 0.4, 1.8), lens=32); cam_key(c, N, (0.5, -2.1, 2.3), (0, 0.4, 1.8), lens=34)

    elif name == "short":
        reset((0.6, 0.6, 0.6)); living()
        W = wrapped_short((0, 0.4, 1.71), 0.35)
        for x in (-1, 1):
            ar = cone(0.1, 0, 0.25, (1, 0.9, 0.1), (x * 0.65, 0.0, 1.71), rot=(0, R(-90 * x), 0), verts=4); appear_at(ar, f(0.3))
        t = text("2 INCHES SHORT", 0.24, RED, (0, 0.0, 2.35)); appear_at(t, f(0.3))
        t2 = text("ALWAYS", 0.3, RED, (0, 0.0, 2.7)); appear_at(t2, f(0.65))
        cam_key(c, 1, (0.0, -2.4, 1.5), (0, 0.4, 1.75), lens=34); cam_key(c, N, (0.0, -2.0, 1.55), (0, 0.4, 1.8), lens=36)

    elif name == "pick":
        reset((0.6, 0.6, 0.6)); living()
        D = dale((0, -0.5, 0), 0)
        tp, _ = tape((0, 0, 0), s=0.6, parent=D["hands"][1]); tp.location = (0.25, -0.35, 0.15)
        arms(D, 1, l=(95, -20), r=(95, 25))
        for k, fr in enumerate(range(1, N, 4)): K(D["arms"][0], "rotation_euler", fr, (R(-95 - (8 if k % 2 else 0)), R(-20), 0))
        expr(D, 1, eyes="closed")
        clk = empty("clk", None, (-2.0, 3.8, 4.4))
        cyl(0.7, 0.08, WHITE, (0, 0, 0), clk, rot=(R(90), 0, 0), verts=16); cyl(0.75, 0.06, BLACK, (0, 0.03, 0), clk, rot=(R(90), 0, 0), verts=16)
        hand = empty("hand", clk, (0, -0.07, 0)); box((0.05, 0.03, 0.55), BLACK, (0, 0, 0.25), hand)
        K(hand, "rotation_euler", 1, (0, 0, 0), "LINEAR"); K(hand, "rotation_euler", N, (0, R(240 * 4), 0), "LINEAR")
        t = text("40 MINUTES", 0.6, RED, (-2.0, 3.6, 3.3)); appear_at(t, f(0.55))
        cam_key(c, 1, (0.8, -3.6, 2.9), (-0.4, 0.5, 2.6), lens=28); cam_key(c, N, (0.7, -3.0, 2.9), (-0.4, 0.5, 2.6), lens=30)

    elif name == "tape_talks":
        reset((0.85, 0.8, 0.65))
        tp, m = tape((0, 0, 0), s=2.0, faced=True)
        for k, fr in enumerate(range(f(0.05), f(0.9), 4)): K(m, "scale", fr, (0.18, 0.04, 0.16 if k % 2 else 0.05), "CONSTANT")
        K(tp, "rotation_euler", 1, (0, 0, 0)); K(tp, "rotation_euler", N, (0, R(30), 0))
        t = text("YOU'LL NEVER\nFIND MY END", 0.32, BLUE, (0, -0.6, 1.4)); appear_at(t, f(0.2))
        cam_key(c, 1, (0, -4.5, 0.4), (0, 0, 0.4), lens=32); cam_key(c, N, (0, -3.9, 0.4), (0, 0, 0.4), lens=33)

    elif name == "reply":
        reset((0.6, 0.6, 0.6)); living()
        D = dale((0, -0.5, 0), 0)
        tp, _ = tape((0, 0, 0), s=0.6, parent=D["hands"][1]); tp.location = (0.25, -0.35, 0.15)
        arms(D, 1, r=(95, 25)); expr(D, 1, eyes="wide"); talk(D, f(0.05), f(0.85))
        t = text("STICKY BITCH", 0.35, RED, (0, -0.6, 3.6)); appear_at(t, f(0.6))
        cam_key(c, 1, (0.5, -4.6, 2.8), (0, -0.5, 2.4), lens=28); cam_key(c, N, (0.45, -4.0, 2.8), (0, -0.5, 2.4), lens=29)

    elif name == "heli":
        reset((0.55, 0.78, 0.98)); sky_town()
        D = dale((0, 0, 0), 0); arms(D, 1, l=(180, 0), r=(180, 0))
        rot_g = empty("rotor", D["root"], (0, 0, 2.95))
        tp, _ = tape((0, 0, 0), s=0.6, parent=rot_g); tp.rotation_euler = (R(90), 0, 0)
        for x in (-1, 1): box((1.6, 0.15, 0.04), TAPE, (x * 0.8, 0, 0), rot_g)
        K(rot_g, "rotation_euler", 1, (0, 0, 0), "LINEAR"); K(rot_g, "rotation_euler", N, (0, 0, R(360 * 12)), "LINEAR")
        K(D["root"], "location", 1, (0, 0, 0)); K(D["root"], "location", f(0.5), (0, 0, 14)); K(D["root"], "location", N, (0, 0, 15))
        for k, fr in enumerate(range(1, N, 3)): K(D["legs"][k % 2], "rotation_euler", fr, (R(20 if k % 4 < 2 else -20), 0, 0))
        sg = sign("LUBBOCK", (3, 14, 11), size=(9, 0.3, 2.6), color=GREEN, tsize=1.6)
        cam_key(c, 1, (2, -9, 2.5), (0, 0, 2.5), lens=24)
        cam_key(c, f(0.5), (2, -7.5, 15.5), (0.5, 0, 15), lens=22); cam_key(c, N, (2.5, -8.5, 16.5), (1, 3, 14), lens=21)

    elif name in ("hawk", "business"):
        reset((0.55, 0.78, 0.98)); sky_town()
        D = dale((0, 0, 14), 0 if name == "hawk" else 60); arms(D, 1, l=(180, 0), r=(180, 0))
        rot_g = empty("rotor", D["root"], (0, 0, 2.95))
        tp, _ = tape((0, 0, 0), s=0.6, parent=rot_g); tp.rotation_euler = (R(90), 0, 0)
        for x in (-1, 1): box((1.6, 0.15, 0.04), TAPE, (x * 0.8, 0, 0), rot_g)
        K(rot_g, "rotation_euler", 1, (0, 0, 0), "LINEAR"); K(rot_g, "rotation_euler", N, (0, 0, R(360 * 10)), "LINEAR")
        H = hawk((2.0, 0, 16.6), rot=-90, s=1.3); flap(H["wings"], 1, N)
        if name == "hawk":
            K(H["root"], "location", 1, (9, 4, 17)); K(H["root"], "location", f(0.3), (2.0, 0, 16.6))
            t = text("YOU SINGLE?", 0.45, BLUE, (2.2, 0, 17.8)); appear_at(t, f(0.5))
            K(H["head"], "rotation_euler", f(0.5), (0, 0, 0)); K(H["head"], "rotation_euler", f(0.6), (0, R(20), 0))
        else:
            talk(D, f(0.05), f(0.8))
            t = text("MIND YOUR OWN\nDAMN BUSINESS", 0.4, RED, (0, -0.3, 19.4)); appear_at(t, f(0.4))
            K(H["root"], "location", f(0.7), (2.0, 0, 16.6)); K(H["root"], "location", N, (12, 6, 18))
        cam_key(c, 1, (1.0, -6.5, 16.0), (1.0, 0, 16.4), lens=26); cam_key(c, N, (1.0, -5.8, 16.0), (1.0, 0, 16.4), lens=27)

    elif name in ("santa_lap", "tape_end", "fraud"):
        reset((0.7, 0.72, 0.75)); mall()
        Sa = santa((0, 2.3, 0.65), 0)
        for lp in Sa["legs"]: lp.rotation_euler = (R(90), 0, 0)
        D = dale((0.55, 1.55, 0.85), 0)
        for lp in D["legs"]: lp.rotation_euler = (R(90), 0, 0)
        if name == "santa_lap":
            K(D["root"], "location", 1, (0.55, 1.55, 14)); K(D["root"], "location", f(0.2), (0.55, 1.55, 0.85))
            expr(Sa, f(0.2), eyes="wide"); talk(Sa, f(0.5), f(0.9))
            t = text("WHAT DO YOU WANT\nFOR CHRISTMAS?", 0.3, SANTA, (0, 1.0, 5.4)); appear_at(t, f(0.5))
            cam_key(c, 1, (0.5, -5.0, 3.6), (0, 1.8, 3.2), lens=26); cam_key(c, f(0.25), (0.5, -5.0, 3.6), (0, 1.8, 3.2), lens=26)
            cam_key(c, N, (0.4, -4.4, 3.4), (0, 1.8, 3.2), lens=27)
            shake(c, f(0.2), f(0.3), amp=0.1)
        elif name == "tape_end":
            talk(D, f(0.05), f(0.85)); expr(D, 1, eyes="wide")
            tp, _ = tape((0, 0, 0), s=0.5, parent=D["hands"][1]); tp.location = (0, -0.3, 0.1); arms(D, 1, r=(80, 0))
            t = text("THE END OF\nTHE TAPE", 0.35, BLUE, (0, 1.0, 5.4)); appear_at(t, f(0.2))
            t2 = text("BEARDED ASSHOLE", 0.3, RED, (0, 1.0, 4.6)); appear_at(t2, f(0.7))
            cam_key(c, 1, (0.3, -3.6, 3.6), (0, 1.5, 3.5), lens=28); cam_key(c, N, (0.3, -3.0, 3.6), (0, 1.5, 3.5), lens=30)
        else:
            arms(Sa, 1, l=(0, 10), r=(0, 10)); arms(Sa, f(0.15), l=(40, 60), r=(40, 60))
            expr(D, f(0.4), eyes="closed")
            t = text("FRAUD", 0.9, RED, (0, 1.0, 5.5)); appear_at(t, f(0.45))
            cam_key(c, 1, (-0.6, -4.4, 3.4), (0, 1.8, 3.2), lens=27); cam_key(c, N, (-0.5, -3.8, 3.4), (0, 1.8, 3.2), lens=28)

    elif name in ("bag_ball", "proud"):
        reset((0.6, 0.6, 0.6)); living()
        g = empty("bagged", None, (0, 0.4, 1.36))
        box((0.9, 0.7, 0.9), BAG, (0, 0, 0.45), g); box((0.92, 0.72, 0.1), (0.6, 0.48, 0.32), (0, 0, 0.88), g)
        for x in (-0.3, 0.3): box((0.08, 0.05, 0.4), BAG, (x, 0, 1.05), g)
        text("THANK YOU", 0.12, RED, (0, -0.36, 0.55), g)
        sock = empty("sock", g, (0.25, -0.1, 1.05)); box((0.2, 0.2, 0.55), (0.95, 0.95, 0.9), (0, 0, 0.2), sock)
        box((0.2, 0.35, 0.18), (0.95, 0.95, 0.9), (0, -0.1, -0.05), sock); box((0.21, 0.21, 0.1), RED, (0, 0, 0.45), sock)
        sock.rotation_euler = (0, R(-25), 0)
        eyes = [box((0.07, 0.03, 0.1), BLACK, (x, -0.36, 0.72), g) for x in (-0.12, 0.12)]
        sm = box((0.22, 0.03, 0.04), BLACK, (0, -0.36, 0.33), g)
        if name == "bag_ball":
            K(g, "scale", 1, (0, 0, 0), "CONSTANT"); K(g, "scale", f(0.1), (0, 0, 0), "CONSTANT"); K(g, "scale", f(0.2), (1, 1, 1))
            t = text("BAG + SOCK", 0.32, BLUE, (0, 0.3, 3.0)); appear_at(t, f(0.5))
            cam_key(c, 1, (1.4, -3.6, 2.6), (0, 0.4, 1.9), lens=28); cam_key(c, N, (1.2, -3.0, 2.5), (0, 0.4, 1.9), lens=30)
        else:
            for k, fr in enumerate(range(1, N, 6)): K(g, "rotation_euler", fr, (0, R(6 if k % 2 else -6), 0))
            sparks(f(0.1), f(0.5), (0, 0.2, 2.3), n=18, color=GOLD, spread=1.5)
            t = text("LOOKS LIKE SHIT", 0.28, (0.45, 0.3, 0.15), (0, 0.3, 3.3)); appear_at(t, f(0.15))
            t2 = text("PROUD", 0.5, GOLD, (0, 0.3, 3.75)); appear_at(t2, f(0.55))
            cam_key(c, 1, (0.0, -3.4, 2.4), (0, 0.4, 2.5), lens=28); cam_key(c, N, (0.0, -2.9, 2.4), (0, 0.4, 2.5), lens=30)

    elif name == "jealous":
        reset((0.6, 0.6, 0.6)); living()
        g = empty("bagged", None, (0.6, 0.4, 1.36))
        box((0.9, 0.7, 0.9), BAG, (0, 0, 0.45), g); box((0.92, 0.72, 0.1), (0.6, 0.48, 0.32), (0, 0, 0.88), g)
        sock = box((0.2, 0.2, 0.55), (0.95, 0.95, 0.9), (0.25, -0.1, 1.2), g, rot=(0, R(-25), 0))
        D = dale((-1.0, -0.6, 0), 40); expr(D, f(0.2), eyes="closed")
        bd = box((0.3, 0.05, 0.08), (0.3, 0.6, 0.25), (0, -0.43, 0.48), D["neck"])
        t = text("JEALOUS", 0.45, GREEN, (-1.0, -0.6, 3.6)); appear_at(t, f(0.25))
        t2 = text("NEW LOW", 0.5, RED, (0.0, 0.6, 4.3)); appear_at(t2, f(0.6))
        cam_key(c, 1, (0.4, -6.2, 3.0), (-0.2, 0.0, 2.3), lens=26); cam_key(c, N, (0.35, -5.6, 3.0), (-0.2, 0.0, 2.3), lens=27)

    elif name == "gary_opens":
        reset((0.6, 0.6, 0.6)); living(tree=True)
        G = gary((1.0, -0.4, 0), -20)
        D = dale((-1.4, -0.4, 0), 20)
        B = bball((0, 0, 0), 0.35, G["hands"][1]); B.location = (-0.2, -0.3, 0.0)
        arms(G, 1, r=(75, 10))
        for i in range(8):
            p = box((0.3, 0.05, 0.3), PAPER, (1.0, -0.9, 1.8), rot=(i, i * 2, 0))
            K(p, "location", f(0.1), (1.0, -0.9, 1.8)); K(p, "location", f(0.3), (1.0 + (i - 3.5) * 0.4, -1.2, 0.05))
        expr(G, f(0.5), mouth="open"); expr(G, f(0.75), mouth="flat")
        t = text("OH. A BOWLING BALL.", 0.32, GREEN, (0, -0.4, 3.7)); appear_at(t, f(0.5))
        cam_key(c, 1, (0.2, -6.0, 3.0), (0, 0.5, 2.0), lens=27); cam_key(c, N, (0.2, -5.2, 3.0), (0, 0.5, 2.0), lens=28)

    elif name == "same_ball":
        reset((0.6, 0.6, 0.6)); living(tree=True)
        G = gary((1.0, -0.4, 0), -20)
        D = dale((-1.4, -0.4, 0), 20); expr(D, f(0.1), eyes="closed")
        B = bball((0, 0, 0), 0.35, G["hands"][1], faced=False); B.location = (-0.2, -0.3, 0.0)
        arms(G, 1, r=(75, 10))
        tg = sign("TO DALE\nFROM GARY\n2025", (1.7, -0.9, 2.0), size=(0.9, 0.04, 0.8), color=WHITE, tcol=RED, tsize=0.17)
        appear_at(tg, f(0.2))
        t = text("CHEAP SON OF A BITCH", 0.28, RED, (0, -0.4, 3.8)); appear_at(t, f(0.6))
        cam_key(c, 1, (0.0, -5.4, 2.8), (0.1, 0, 2.2), lens=26); cam_key(c, N, (0.0, -4.8, 2.8), (0.1, 0, 2.2), lens=27)

    elif name == "back_forth":
        reset((0.55, 0.78, 0.98)); outdoor(asphalt=False)
        for x, col, lbl in ((-6, (0.75, 0.3, 0.2), "DALE"), (6, (0.3, 0.45, 0.65), "GARY")):
            box((5, 5, 4), col, (x, 3, 2)); cone(4.2, 0, 2.2, (0.35, 0.2, 0.15), (x, 3, 5.1), verts=4, rot=(0, 0, R(45)))
            box((1.0, 0.1, 2.0), (0.4, 0.25, 0.12), (x, 0.45, 1.0)); text(lbl, 0.7, WHITE, (x, 0.4, 3.0))
        B = bball((0, 0, 0), 0.9, faced=True)
        drops(1, N, B, n=10)
        hops = 6
        for i in range(hops + 1):
            fr = f(i / hops); x = -4.5 if i % 2 == 0 else 4.5
            K(B, "location", fr, (x, 0, 0.9))
            if i < hops: K(B, "location", int((fr + f((i + 1) / hops)) / 2), (0, 0, 4.5))
        yr = text("1998", 0.9, RED, (0, -0.5, 7.0))
        for i, (y0, t0) in enumerate((("1998", 0), ("2007", 0.33), ("2016", 0.6), ("2026", 0.85))):
            ty = text(y0, 0.9, RED, (0, -0.5, 7.0)); appear_at(ty, f(t0) if t0 else 1)
            if i < 3: hide_from(ty, f((0.33, 0.6, 0.85)[i]))
        yr.scale = (0, 0, 0)
        tt = text("TIRED AS HELL", 0.55, BLUE, (0, -0.5, 6.0)); appear_at(tt, f(0.65))
        cam_key(c, 1, (0, -12, 4.0), (0, 0, 3.6), lens=19); cam_key(c, N, (0, -11, 4.0), (0, 0, 3.6), lens=19)

    elif name == "gary_wrap":
        reset((0.6, 0.6, 0.6)); living(tree=True)
        box((1.6, 0.2, 3.2), (0.45, 0.3, 0.15), (-4.5, 3.85, 1.6))
        G = gary((0, 0, 0), 0)
        B = bball((0, 0, 0), 0.35, G["hands"][1]); B.location = (-0.2, -0.3, 0.0)
        rl = paper_roll((0, 0, 0)); rl.parent = G["hands"][0]; rl.location = (0.0, -0.2, 0.0); rl.scale = (0.6, 0.6, 0.6)
        walk(G, f(0.05), N, (0.5, -0.5, 0), (-4.5, 3.4, 0)); face(G, 130)
        t = text("FOR DALE", 0.45, RED, (-1.5, 1.0, 3.8)); appear_at(t, f(0.5))
        cam_key(c, 1, (1.0, -4.6, 2.9), (-1.0, 1.0, 2.0), lens=25); cam_key(c, N, (0.6, -3.8, 2.9), (-2.2, 1.8, 2.0), lens=26)
    return N


if __name__ == "__main__":
    import bpy
    k = int(sys.argv[1]); N = int(sys.argv[2]); out = sys.argv[3]
    build(SHOTS[k][1], N)
    from kit import render_frames
    render_frames(out, N)
