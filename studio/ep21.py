"""Episode 21: The Drive-Thru."""
import sys, random, math
sys.path.insert(0, "/home/claude/deadhead-dale/studio")

S = ["Dale pulls his semi into a burger drive-thru outside Tulsa.",
     "The speaker says, welcome, and then it sneezes all over his goddamn windshield.",
     "The menu board is forty feet tall, and every burger on it has a face.",
     "Dale asks for a number three. The speaker says number three moved to Ohio, asshole.",
     "Fine, a number four. Number four is a live horse in a paper bag.",
     "The speaker asks if he wants to make it a large. The horse gets bigger. Dale says, what the fuck.",
     "Dale panics and orders a salad, and the whole restaurant gasps like he shot somebody.",
     "Then the speaker says, Dale, this is your fourth-grade teacher, Mrs. Hendricks, and you still owe me a book report.",
     "Dale says, Mrs. Hendricks, how the hell are you in a speaker?",
     "She says it's a long story, and the benefits are shit.",
     "Dale writes the book report on a napkin at window one. It's about a pig. He never read it.",
     "Mrs. Hendricks gives him a D-minus and a free pie, which is the nicest shit anybody's done for him all year.",
     "At window two, they hand him the horse in the bag. The bag is soaked. Dale is pissed the fuck off.",
     "The horse rides shotgun to Amarillo and controls the radio, the bossy son of a bitch.",
     "The only song it likes is the speaker sneezing.",
     "A cop pulls them over and orders a number three.",
     "The horse says number three moved to Ohio, dumbass.",
     "Dale is starving. All he's eaten is a pie and a D-minus.",
     "The horse says it knows a place that's open all night, best goddamn burgers in Oklahoma."]

SHOTS = [(0, "arrive"), (1, "sneeze"), (2, "menu"), (3, "three_ohio"), (4, "four_horse"), (5, "large"), (6, "salad"),
         (7, "hendricks"), (8, "how"), (9, "benefits"), (10, "napkin"), (11, "dminus"), (12, "window2"), (13, "shotgun"),
         (14, "radio"), (15, "cop"), (16, "horse_ohio"), (17, "starving"), (18, "place")]

SFX = {"arrive": [(0.1, "horn", 0.4), (0.75, "grind", 0.3)], "sneeze": [(0.45, "sneeze", 0.9)], "menu": [(0.3, "whoosh", 0.4)],
       "three_ohio": [(0.45, "whoosh", 0.4), (0.8, "buzz", 0.4)], "four_horse": [(0.55, "ding", 0.4)],
       "large": [(0.3, "whoosh", 0.4), (0.45, "grind", 0.4)], "salad": [(0.4, "crash", 0.3)],
       "hendricks": [(0.08, "picfall", 0.4), (0.3, "ring", 0.3)], "how": [(0.6, "buzz", 0.3)],
       "benefits": [(0.6, "sob", 0.3)], "napkin": [(0.2, "grind", 0.3), (0.55, "grind", 0.3)],
       "dminus": [(0.15, "ding", 0.4), (0.45, "party", 0.3), (0.7, "sob", 0.3)], "window2": [(0.3, "chomp", 0.3), (0.65, "buzz", 0.4)],
       "shotgun": [(0.1, "horn", 0.3)], "radio": [(0.15, "sneeze", 0.8), (0.5, "sneeze", 0.8), (0.8, "sneeze", 0.6)],
       "cop": [(0.05, "siren", 0.5)], "horse_ohio": [(0.75, "buzz", 0.4)], "starving": [(0.2, "burp", 0.3)],
       "place": [(0.5, "ding", 0.3), (0.85, "whoosh", 0.4)]}

BUN = (0.88, 0.62, 0.3); PATTY = (0.36, 0.2, 0.1); CHEESE = (0.98, 0.78, 0.1); LETT = (0.3, 0.7, 0.25)
HORSE = (0.55, 0.33, 0.16); BAG = (0.78, 0.62, 0.42); WETBAG = (0.55, 0.4, 0.25); RED = (0.85, 0.12, 0.1)
GOLD = (0.95, 0.75, 0.15); BLUE = (0.15, 0.35, 0.75); GREEN = (0.15, 0.5, 0.25); DUSK = (0.98, 0.66, 0.45)
NIGHT = (0.12, 0.12, 0.25); SPK = (0.25, 0.25, 0.28); CLASS = (0.92, 0.85, 0.62); CARD = (0.5, 0.25, 0.5)
PINK = (0.95, 0.6, 0.7); CREW = (0.8, 0.1, 0.1); TAN = (0.88, 0.8, 0.62)


def build(name, N):
    import bpy
    from kit import (reset, person, cam_key, shake, arms, walk, expr, talk, face, appear_at, hide_from, K, box, ball,
                     cyl, cone, plane, text, empty, R, WHITE, BLACK, SKIN, BOOT, BROWN, MOUTH, sign, confetti, outdoor,
                     sparks, semi, car, highway, cry)
    c = None
    pending = []
    shk = lambda *a, **k: pending.append((a, k))
    f = lambda x: max(1, int(round(1 + x * (N - 1))))
    RB = (R(90), 0, R(180))   # text readable from +y

    # ------------------------------------------------------------ props
    def burger(loc, s=1.0, parent=None):
        g = empty("burger", parent, loc); g.scale = (s, s, s)
        cyl(0.6, 0.25, BUN, (0, 0, 0), g, verts=14); cyl(0.66, 0.2, PATTY, (0, 0, 0.2), g, verts=14)
        box((1.15, 1.15, 0.05), CHEESE, (0, 0, 0.32), g, rot=(0, 0, R(45))); cyl(0.68, 0.06, LETT, (0, 0, 0.37), g, verts=14)
        ball((1.25, 1.25, 0.85), BUN, (0, 0, 0.55), g, sub=2)
        for (x, z) in ((-0.3, 0.88), (0.1, 0.95), (0.35, 0.85), (-0.05, 0.78)): box((0.07, 0.04, 0.04), WHITE, (x, -0.35, z), g)
        eyes = []
        for x in (-0.2, 0.2):
            box((0.17, 0.04, 0.2), WHITE, (x, -0.6, 0.68), g); eyes.append(box((0.08, 0.05, 0.1), BLACK, (x, -0.62, 0.66), g))
        flat = box((0.3, 0.04, 0.05), BLACK, (0, -0.62, 0.45), g)
        huge = box((0.34, 0.05, 0.3), MOUTH, (0, -0.63, 0.45), g); huge.scale = (0, 0, 0); huge["_s"] = (0.34, 0.05, 0.3)
        return dict(root=g, flat=flat, huge=huge, eyes=eyes)

    def gasp(B, fr):
        K(B["flat"], "scale", fr, (0, 0, 0), "CONSTANT"); K(B["huge"], "scale", 1, (0, 0, 0), "CONSTANT")
        K(B["huge"], "scale", fr, (0.34, 0.05, 0.3), "CONSTANT")

    def blink(objs, f0, f1, every=30, seed=0):
        rnd = random.Random(seed)
        fr = f0 + rnd.randint(0, every)
        while fr < f1:
            for o in objs: K(o, "scale", fr, (0.08, 0.05, 0.01), "CONSTANT"); K(o, "scale", fr + 3, (0.08, 0.05, 0.1), "CONSTANT")
            fr += every + rnd.randint(-8, 8)

    def bag_horse(loc, s=1.0, parent=None, soaked=False, rot=0):
        g = empty("baghorse", parent, loc); g.scale = (s, s, s); g.rotation_euler = (0, 0, R(rot))
        col = WETBAG if soaked else BAG
        box((0.9, 0.7, 1.0), col, (0, 0, 0.5), g); box((0.94, 0.74, 0.12), (0.62, 0.48, 0.3), (0, 0, 1.0), g)
        text("BURGER HUT", 0.13, RED, (0, -0.37, 0.55), g)
        nk = empty("hneck", g, (0, 0.05, 0.95)); box((0.36, 0.42, 0.9), HORSE, (0, 0, 0.4), nk)
        box((0.1, 0.3, 0.9), BLACK, (0, 0.2, 0.45), nk)
        hd = empty("hhead", nk, (0, -0.05, 0.85))
        box((0.42, 0.85, 0.42), HORSE, (0, -0.25, 0), hd); box((0.44, 0.3, 0.36), (0.32, 0.18, 0.08), (0, -0.62, -0.04), hd)
        for x in (-0.12, 0.12):
            box((0.09, 0.04, 0.11), BLACK, (x, -0.45 + 0.0, 0.16), hd); box((0.05, 0.03, 0.05), BLACK, (x * 0.7, -0.78, 0.02), hd)
            cone(0.07, 0, 0.22, HORSE, (x, 0.08, 0.3), hd, verts=4)
        mflat = box((0.3, 0.04, 0.04), BLACK, (0, -0.78, -0.14), hd)
        mopen = box((0.3, 0.05, 0.16), MOUTH, (0, -0.78, -0.14), hd); mopen.scale = (0, 0, 0)
        return dict(root=g, neck=nk, head=hd, flat=mflat, open=mopen, bag_top=1.0)

    def htalk(H, f0, f1, rate=4):
        on = True
        for fr in range(f0, f1, rate):
            K(H["open"], "scale", fr, (0.3, 0.05, 0.16) if on else (0, 0, 0), "CONSTANT"); K(H["flat"], "scale", fr, (0, 0, 0) if on else (0.3, 0.04, 0.04), "CONSTANT")
            on = not on
        K(H["open"], "scale", f1, (0, 0, 0), "CONSTANT"); K(H["flat"], "scale", f1, (0.3, 0.04, 0.04), "CONSTANT")

    def hbob(H, f0, f1, rate=8, amt=12):
        for k, fr in enumerate(range(f0, f1, rate)): K(H["neck"], "rotation_euler", fr, (R(amt if k % 2 else -amt), 0, 0))

    def speaker(loc, rot=0):
        g = empty("speaker", None, loc); g.rotation_euler = (0, 0, R(rot))
        cyl(0.08, 1.5, (0.5, 0.5, 0.52), (0, 0, 0.75), g, verts=8)
        box((1.0, 0.05, 1.4), SPK, (0, 0.25, 2.2), g)
        for x in (-0.5, 0.5): box((0.05, 0.5, 1.4), SPK, (x, 0, 2.2), g)
        for z in (1.5, 2.9): box((1.05, 0.5, 0.05), SPK, (0, 0, z), g)
        box((0.9, 0.02, 1.3), CLASS, (0, 0.22, 2.2), g)                # inside wall (classroom paint)
        cb = box((0.6, 0.02, 0.32), (0.1, 0.3, 0.15), (0.1, 0.2, 2.5), g); text("BOOK REPORT", 0.07, WHITE, (0.1, 0.18, 2.52), g)
        box((0.85, 0.45, 0.02), (0.55, 0.35, 0.18), (0, 0, 1.53), g)    # floor
        hg = empty("hinge", g, (-0.5, -0.25, 2.2))
        box((1.0, 0.05, 1.4), (0.3, 0.3, 0.33), (0.5, 0, 0), hg)
        for z in range(7): box((0.7, 0.03, 0.05), BLACK, (0.5, -0.03, 0.4 - z * 0.1), hg)
        lt = box((0.18, 0.04, 0.12), (0.2, 0.9, 0.3), (0.5, -0.04, -0.45), hg)
        text("ORDER HERE", 0.12, WHITE, (0.5, -0.04, 0.58), hg)
        return dict(root=g, hinge=hg, light=lt)

    def spk_talk(Sp, f0, f1, rate=4):
        on = True
        for fr in range(f0, f1, rate):
            K(Sp["light"], "scale", fr, (0.18, 0.04, 0.12) if on else (0.05, 0.04, 0.04), "CONSTANT"); on = not on
        K(Sp["light"], "scale", f1, (0.18, 0.04, 0.12), "CONSTANT")

    def hendricks(loc, s=1.0, rot=0, parent=None):
        P = person("hendricks", shirt=CARD, pants=(0.35, 0.3, 0.4), hat=None, belly=False, mustache=False, hair=(0.75, 0.75, 0.78))
        ball((0.4, 0.4, 0.35), (0.75, 0.75, 0.78), (0, 0.15, 0.95), P["neck"])
        for x in (-0.15, 0.15): box((0.2, 0.03, 0.17), (0.6, 0.85, 0.95), (x, -0.42, 0.4), P["neck"])
        box((0.5, 0.03, 0.03), BLACK, (0, -0.43, 0.49), P["neck"])
        if parent: P["root"].parent = parent
        P["root"].location = loc; P["root"].scale = (s, s, s); face(P, rot)
        return P

    def dale(loc=(0, 0, 0), rot=0, tears=False):
        D = person("dale", tears=tears); D["root"].location = loc; face(D, rot); return D

    def crew(loc, seed=0, rot=0):
        rnd = random.Random(seed)
        P = person("crew%d" % seed, shirt=CREW, pants=BLACK, hat=None, belly=rnd.random() < 0.4, mustache=rnd.random() < 0.3,
                   skin=rnd.choice([(0.92, 0.65, 0.48), (0.75, 0.5, 0.35), (0.55, 0.36, 0.24)]), hair=rnd.choice([BROWN, BLACK, GOLD]))
        box((0.9, 0.85, 0.1), CREW, (0, 0, 0.75), P["neck"]); box((0.7, 0.35, 0.05), CREW, (0, -0.5, 0.72), P["neck"])
        P["root"].location = loc; face(P, rot); return P

    def cop_p(loc, rot=0):
        P = person("cop", shirt=(0.2, 0.3, 0.55), pants=(0.15, 0.15, 0.2), hat="police", belly=False, mustache=True, skin=(0.75, 0.52, 0.38))
        P["root"].location = loc; face(P, rot); return P

    def pie(loc, parent=None, s=1.0):
        g = empty("pie", parent, loc); g.scale = (s, s, s)
        cyl(0.4, 0.14, (0.85, 0.65, 0.35), (0, 0, 0), g, verts=14); cyl(0.36, 0.05, (0.7, 0.15, 0.2), (0, 0, 0.07), g, verts=14)
        for x in (-0.15, 0.0, 0.15):
            box((0.05, 0.7, 0.03), (0.9, 0.7, 0.4), (x, 0, 0.1), g); box((0.7, 0.05, 0.03), (0.9, 0.7, 0.4), (0, x, 0.1), g)
        return g

    def drops(f0, f1, P, n=8, z=0.0, spread=0.35):
        for i in range(n):
            st = f0 + int((f1 - f0) * i / n); x = (i % 3 - 1) * spread
            d = box((0.07, 0.07, 0.12), (0.45, 0.65, 0.95), (x, -0.1, z), P)
            K(d, "scale", 1, (0, 0, 0), "CONSTANT"); K(d, "scale", st, (0.07, 0.07, 0.12), "CONSTANT")
            K(d, "location", st, (x, -0.1, z), "LINEAR"); K(d, "location", min(f1, st + 12), (x, -0.1, z - 1.6), "LINEAR")
            K(d, "scale", min(f1, st + 12), (0, 0, 0), "CONSTANT")

    def restaurant(loc=(8, 4, 0)):
        g = empty("rest", None, loc)
        box((8, 6, 4), TAN, (0, 0, 2), g); box((8.4, 6.4, 0.6), RED, (0, 0, 4.2), g)
        box((0.15, 2.4, 1.6), (0.55, 0.75, 0.9), (-4.0, -1.0, 2.2), g)
        box((3.5, 0.15, 1.8), (0.55, 0.75, 0.9), (1.5, -3.02, 1.8), g)
        sign("BURGER HUT", (0, -3.3, 5.6), size=(6.5, 0.3, 1.6), color=RED, tcol=GOLD, tsize=1.0, parent=g)
        return g

    def lot(bg=DUSK):
        reset(bg); outdoor(ground=(0.5, 0.62, 0.32))
        plane((6, 60), (0.3, 0.3, 0.32), (0, 0, 0.012))
        for y in range(-20, 30, 5): box((0.15, 2.0, 0.01), GOLD, (-2.6, y, 0.02))

    def menu_board(loc, horse_live=False, empty3=False):
        g = empty("menu", None, loc)
        for x in (-3.2, 3.2): box((0.4, 0.4, 13), (0.4, 0.4, 0.42), (x, 0.3, 6.5), g)
        box((8.0, 0.3, 12.0), (0.12, 0.1, 0.1), (0, 0, 7.2), g)
        sign("BURGER HUT MENU", (0, -0.1, 13.8), size=(8.4, 0.3, 1.4), color=RED, tcol=GOLD, tsize=0.9, parent=g)
        items = {}
        prices = ["$4.99", "$5.49", "$5.99", "$6.99", "$7.49", "$3.99", "$8.99", "$2.99"]
        for i in range(8):
            row, col = i // 2, i % 2
            x = -1.95 if col == 0 else 1.95; z = 11.6 - row * 2.85
            box((3.6, 0.1, 2.6), (0.95, 0.9, 0.78), (x, -0.18, z), g)
            text("#%d  %s" % (i + 1, prices[i]), 0.32, RED, (x, -0.26, z - 1.0), g)
            if i == 3:
                items[i] = bag_horse((x, -0.4, z - 0.78), s=0.75, parent=g)
            elif i == 2 and empty3:
                items[i] = None
            else:
                items[i] = burger((x, -0.5, z - 0.55), s=1.0, parent=g)
        return g, items

    def cab_set(bg=(0.6, 0.6, 0.65), back=True, horse=False):
        reset(bg); plane((300, 300), (0.32, 0.32, 0.34), (0, 0, -0.02))
        fr = empty("frame", None, (0, 0, 0)); CR = (0.8, 0.07, 0.05)
        box((3.6, 0.3, 0.5), CR, (0, 0, 3.75), fr); box((3.6, 0.3, 1.2), CR, (0, 0, 1.2), fr)
        for x in (-1.65, 1.65): box((0.3, 0.3, 3.2), CR, (x, 0, 2.2), fr)
        box((3.0, 2.4, 0.1), (0.15, 0.15, 0.17), (0, 1.2, 3.95), fr)
        if back: box((3.2, 0.1, 3.0), (0.2, 0.2, 0.22), (0, 2.4, 2.4), fr)
        box((3.4, 2.6, 0.1), (0.2, 0.2, 0.22), (0, 1.2, 0.55), fr)
        box((3.0, 0.8, 0.4), (0.18, 0.18, 0.2), (0, 0.4, 1.7), fr)
        cyl(0.38, 0.06, BLACK, (0.75, 0.75, 1.95), fr, rot=(R(60), 0, 0), verts=16)
        rad = empty("radio", fr, (-0.15, 0.1, 1.95)); box((0.55, 0.12, 0.25), (0.08, 0.08, 0.1), (0, 0, 0), rad)
        box((0.32, 0.03, 0.1), (0.2, 0.9, 0.4), (-0.06, -0.06, 0.03), rad)
        for x in (0.17, 0.22): cyl(0.035, 0.05, (0.6, 0.6, 0.6), (x, -0.07, 0), rad, rot=(R(90), 0, 0), verts=8)
        D = dale((0.75, 1.4, 0.55), 0); arms(D, 1, l=(60, 5), r=(60, 5))
        H = bag_horse((-0.75, 1.3, 0.7), s=0.95) if horse else None
        return D, H, rad

    def window_set(label="WINDOW 1", crew_n=1, bg=DUSK):
        reset(bg); plane((60, 60), (0.3, 0.3, 0.32))
        W = TAN
        for x in (-4.2, 4.2): box((6, 0.3, 5), W, (x, 0, 2.5))
        box((2.4, 0.3, 1.4), W, (0, 0, 0.7)); box((2.4, 0.3, 2.0), W, (0, 0, 4.0))
        box((2.8, 0.7, 0.1), (0.7, 0.7, 0.72), (0, -0.2, 1.42))
        box((14, 0.6, 0.5), RED, (0, -0.1, 5.2))
        sign(label, (0, -0.2, 3.55), size=(2.2, 0.08, 0.5), color=RED, tcol=GOLD, tsize=0.35)
        plane((10, 10), (0.75, 0.72, 0.7), (0, 3, 0.01)); box((10, 0.2, 5), (0.85, 0.8, 0.7), (0, 4.5, 2.5))
        for i in range(3): box((1.2, 0.8, 0.3), (0.7, 0.7, 0.72), (-3 + i * 3, 4.0, 2.5))
        return [crew((x, 1.4, 0), seed=i + 1) for i, x in enumerate([0, -0.9, 0.9][:crew_n])]

    def spray(f0, f1, src, dst, n=12, seed=4, col=(0.75, 0.9, 0.7)):
        rnd = random.Random(seed)
        for i in range(n):
            st = f0 + rnd.randint(0, max(1, (f1 - f0) // 3))
            o = ball((0.12, 0.12, 0.12), col, src)
            K(o, "scale", 1, (0, 0, 0), "CONSTANT"); K(o, "scale", st, (0.12, 0.12, 0.12), "CONSTANT")
            d = (dst[0] + rnd.uniform(-0.8, 0.8), dst[1], dst[2] + rnd.uniform(-0.6, 0.6))
            K(o, "location", st, src, "LINEAR"); K(o, "location", st + 6, d, "LINEAR")
            K(o, "scale", st + 6, (0.25, 0.05, 0.25), "LINEAR")

    # ------------------------------------------------------------ shots
    if name == "arrive":
        lot(); restaurant((8, 6, 0))
        Sp = speaker((2.4, -3.5, 0), rot=0)
        sign("TULSA  5", (-5, -10, 3.2), size=(2.8, 0.15, 1.0), color=GREEN, tsize=0.6)
        cyl(0.08, 2.8, (0.6, 0.6, 0.6), (-5, -9.9, 1.4))
        T = semi((0, 22, 0), 0, label="DALE FREIGHT")
        K(T, "location", 1, (0, 22, 0)); K(T, "location", f(0.8), (0, -0.5, 0)); K(T, "location", N, (0, -0.6, 0))
        cam_key(c, 1, (8, -13, 4.5), (1.5, -1, 2.4), lens=25); cam_key(c, N, (7.5, -11.5, 4.2), (1.5, -1.5, 2.4), lens=26)

    elif name == "sneeze":
        lot(); restaurant((8, 6, 0))
        T = semi((0, -0.6, 0), 0)
        Sp = speaker((2.4, -3.5, 0), rot=-90)
        spk_talk(Sp, f(0.05), f(0.3))
        t1 = text("WELCOME", 0.45, GOLD, (2.4, -4.5, 3.5)); appear_at(t1, f(0.1)); hide_from(t1, f(0.42))
        t2 = text("ACHOO!", 0.8, (0.4, 0.75, 0.3), (2.0, -4.5, 3.6)); appear_at(t2, f(0.45))
        spray(f(0.45), f(0.7), (1.9, -3.5, 2.2), (0.0, -1.95, 2.55), n=16)
        for i in range(8):
            rnd = random.Random(i)
            b = ball((0.3, 0.06, 0.25), (0.72, 0.88, 0.6), (rnd.uniform(-0.9, 0.9), -1.38, rnd.uniform(2.2, 2.95)))
            appear_at(b, f(0.52) + i)
        shk(f(0.45), f(0.55), amp=0.1)
        cam_key(c, 1, (4.2, -9.0, 3.0), (1.2, -2.5, 2.4), lens=30); cam_key(c, N, (3.8, -8.2, 3.0), (1.0, -2.3, 2.4), lens=32)

    elif name == "menu":
        lot(); Mb, items = menu_board((3, 2, 0))
        T = semi((-4.5, -2, 0), 0)
        for i, B in items.items():
            if B and "eyes" in B: blink(B["eyes"], 1, N, every=26, seed=i)
        t = text("40 FEET", 1.1, WHITE, (3.0, -1.5, 15.6)); appear_at(t, f(0.25))
        cam_key(c, 1, (-2, -13, 2.0), (2.5, 0, 7.5), lens=22); cam_key(c, N, (-1.6, -11.8, 2.1), (2.5, 0, 7.8), lens=22)

    elif name == "three_ohio":
        lot(); Mb, items = menu_board((0, 0, 0))
        B = items[2]; x0 = -1.95; z0 = 8.75 - 0.55
        suit = box((0.5, 0.25, 0.4), (0.45, 0.25, 0.1), (0.55, -0.1, 0.25), B["root"])
        K(B["root"], "location", 1, (x0, -0.5, z0)); K(B["root"], "location", f(0.4), (x0, -0.5, z0))
        for k in range(6):
            fr = f(0.4 + k * 0.08); K(B["root"], "location", fr, (x0 - (k + 1) * 0.9, -0.5, z0 + (0.3 if k % 2 == 0 else 0)))
        sg = sign("MOVED TO\nOHIO", (x0, -0.3, z0 + 0.4), size=(2.4, 0.06, 1.2), color=WHITE, tcol=BLUE, tsize=0.42)
        appear_at(sg, f(0.5))
        t = text("ASSHOLE", 0.7, RED, (x0 + 1.2, -0.8, 10.6)); appear_at(t, f(0.78))
        t0 = text("#3?", 0.8, WHITE, (x0 + 1.2, -0.8, 10.6)); appear_at(t0, f(0.05)); hide_from(t0, f(0.45))
        cam_key(c, 1, (0.0, -7.5, 9.0), (-0.6, 0, 9.2), lens=30); cam_key(c, N, (-0.3, -6.8, 9.0), (-1.0, 0, 9.2), lens=31)

    elif name == "four_horse":
        lot(); Mb, items = menu_board((0, 0, 0))
        H = items[3]
        hbob(H, f(0.5), N, rate=10, amt=8)
        t = text("LIVE HORSE", 0.55, RED, (1.95, -0.8, 10.4)); appear_at(t, f(0.5))
        t2 = text("IN A PAPER BAG", 0.38, BLACK, (1.95, -0.8, 9.85)); appear_at(t2, f(0.65))
        cam_key(c, 1, (2.2, -6.0, 9.0), (1.95, 0, 8.9), lens=32); cam_key(c, N, (2.1, -5.2, 9.0), (1.95, 0, 8.9), lens=34)

    elif name == "large":
        lot(); Mb, items = menu_board((3, 6, 0))
        T = semi((-2.5, 0, 0), 0)
        H = bag_horse((2.2, -3.5, 0), s=1.2)
        K(H["root"], "scale", 1, (1.2, 1.2, 1.2)); K(H["root"], "scale", f(0.3), (1.2, 1.2, 1.2))
        K(H["root"], "scale", f(0.55), (3.4, 3.4, 3.4))
        t1 = text("MAKE IT A LARGE?", 0.5, GOLD, (1.0, -5.5, 7.6)); appear_at(t1, f(0.05)); hide_from(t1, f(0.6))
        t2 = text("WHAT THE FUCK", 0.7, RED, (0.5, -5.5, 7.8)); appear_at(t2, f(0.75))
        shk(f(0.3), f(0.55), amp=0.08)
        cam_key(c, 1, (4.5, -17, 4.0), (0.5, -2, 4.0), lens=26); cam_key(c, N, (4.5, -17.5, 4.5), (0.5, -2, 4.5), lens=25)

    elif name == "salad":
        Cs = window_set("WINDOW 1", crew_n=3)
        Bs = [burger((x, 1.0, 1.6), s=0.55) for x in (-1.6, 1.6)]
        for P in Cs: expr(P, f(0.4), eyes="wide", mouth="huge")
        for B in Bs: gasp(B, f(0.4))
        t1 = text("A SALAD?!", 0.5, LETT, (0, -0.5, 3.75)); appear_at(t1, f(0.2))
        t2 = text("GASP", 0.7, RED, (0, -0.5, 4.35)); appear_at(t2, f(0.42))
        shk(f(0.4), f(0.5), amp=0.08)
        cam_key(c, 1, (0.3, -4.4, 2.6), (0, 1.0, 1.75), lens=26); cam_key(c, N, (0.3, -3.9, 2.6), (0, 1.0, 1.75), lens=27)

    elif name == "hendricks":
        reset(DUSK); plane((60, 60), (0.3, 0.3, 0.32))
        Sp = speaker((0, 0, 0)); K(Sp["hinge"], "rotation_euler", 1, (0, 0, 0)); K(Sp["hinge"], "rotation_euler", f(0.08), (0, 0, 0))
        K(Sp["hinge"], "rotation_euler", f(0.2), (0, 0, R(-115)))
        Hn = hendricks((-0.15, 0.02, 1.54), s=0.4, rot=0)
        talk(Hn, f(0.2), f(0.95))
        t1 = text("MRS. HENDRICKS", 0.17, CARD, (0, -0.4, 3.45)); appear_at(t1, f(0.3))
        t2 = text("4TH GRADE", 0.13, BLUE, (0, -0.4, 3.22)); appear_at(t2, f(0.4)); hide_from(t2, f(0.68))
        t3 = text("YOU OWE ME\nA BOOK REPORT", 0.15, RED, (0, -0.4, 3.12)); appear_at(t3, f(0.7))
        cam_key(c, 1, (0.25, -3.6, 2.4), (0, 0, 2.5), lens=34); cam_key(c, N, (0.2, -3.0, 2.4), (0, 0, 2.5), lens=36)

    elif name in ("how", "starving", "dminus"):
        D, _, _ = cab_set(bg=DUSK, horse=False)
        if name == "how":
            expr(D, 1, eyes="wide"); talk(D, f(0.05), f(0.9))
            t = text("HOW THE HELL ARE\nYOU IN A SPEAKER?", 0.26, RED, (0, -1.0, 3.3)); appear_at(t, f(0.35))
        elif name == "starving":
            bl = D["belly"]
            for k, fr in enumerate(range(f(0.1), f(0.5), 4)): K(bl, "scale", fr, (1.07, 0.85, 0.95) if k % 2 else (0.95, 0.75, 0.85))
            expr(D, f(0.1), eyes="closed")
            for i, (x, z, r) in enumerate(((-0.1, 3.0, 0.08), (-0.4, 3.2, 0.12))): b = ball((r * 2, r * 2, r * 2), WHITE, (x, -0.3, z)); appear_at(b, f(0.4) + i * 3)
            bub = empty("bub", None, (-0.95, -0.3, 3.35)); ball((1.4, 0.1, 0.75), WHITE, (0, 0, 0), bub)
            pie((-0.25, -0.1, 0), bub, s=0.55).rotation_euler = (R(70), 0, 0)
            text("+ D-", 0.26, RED, (0.3, -0.08, -0.05), bub); appear_at(bub, f(0.5))
            t = text("STARVING", 0.4, RED, (0.6, -1.0, 3.4)); appear_at(t, f(0.1))
        else:
            P = pie((0, 0, 0), D["hands"][1], s=0.7); P.location = (-0.2, -0.35, 0.1)
            arms(D, 1, l=(60, 5), r=(80, 15))
            nap = empty("nap", None, (-0.6, 0.15, 2.4)); box((0.7, 0.02, 0.55), WHITE, (0, 0, 0), nap)
            text("D-", 0.35, RED, (0, -0.03, 0), nap); appear_at(nap, f(0.1))
            t1 = text("FREE PIE", 0.35, GOLD, (0.5, -1.0, 3.4)); appear_at(t1, f(0.3)); hide_from(t1, f(0.55))
            t2 = text("NICEST SHIT\nALL YEAR", 0.28, RED, (0.3, -1.0, 3.25)); appear_at(t2, f(0.58))
            expr(D, f(0.55), eyes="closed")
        cam_key(c, 1, (0.3, -4.2, 2.9), (0, 1.2, 2.75), lens=30); cam_key(c, N, (0.3, -3.6, 2.9), (0, 1.2, 2.75), lens=32)

    elif name == "benefits":
        reset(DUSK); plane((60, 60), (0.3, 0.3, 0.32))
        Sp = speaker((0, 0, 0)); Sp["hinge"].rotation_euler = (0, 0, R(-115))
        Hn = hendricks((-0.15, 0.02, 1.54), s=0.4, rot=0)
        mug = cyl(0.04, 0.07, WHITE, (0, 0, 0), Hn["hands"][1], verts=8); mug.location = (0, -0.1, 0)
        arms(Hn, 1, r=(70, 5)); talk(Hn, f(0.05), f(0.9)); expr(Hn, 1, eyes="closed")
        cw = box((0.25, 0.01, 0.25), (0.85, 0.85, 0.85), (0.38, 0.19, 2.78), rot=(0, R(45), 0))
        t1 = text("LONG STORY", 0.1, CARD, (0, -0.35, 2.78)); appear_at(t1, f(0.1)); hide_from(t1, f(0.5))
        t2 = text("THE BENEFITS\nARE SHIT", 0.1, RED, (0, -0.35, 2.74)); appear_at(t2, f(0.52))
        cam_key(c, 1, (0.15, -2.0, 2.3), (0, 0.1, 2.25), lens=34); cam_key(c, N, (0.1, -1.7, 2.3), (0, 0.1, 2.25), lens=35)

    elif name == "napkin":
        Cs = window_set("WINDOW 1", crew_n=1)
        nap = box((1.0, 0.7, 0.01), WHITE, (0, -0.25, 1.48))
        pig = empty("pig", None, (0, -0.25, 1.49))
        parts = [((0.45, 0.3, 0.01), (0, 0, 0)), ((0.2, 0.2, 0.01), (-0.3, -0.05, 0)), ((0.06, 0.06, 0.012), (-0.38, -0.05, 0.001)),
                 ((0.06, 0.1, 0.01), (-0.12, 0.17, 0)), ((0.06, 0.1, 0.01), (0.12, 0.17, 0)), ((0.08, 0.04, 0.01), (0.27, 0.05, 0))]
        for i, (sz, p) in enumerate(parts): b = box(sz, PINK, p, pig); appear_at(b, f(0.1 + i * 0.07))
        pen = empty("pen", None, (0.1, -0.3, 1.6)); box((0.04, 0.04, 0.4), GOLD, (0, 0, 0.2), pen, rot=(R(-20), 0, 0))
        for k, fr in enumerate(range(f(0.08), f(0.55), 4)): K(pen, "location", fr, (-0.3 + (k % 5) * 0.15, -0.3 + (k % 3) * 0.05, 1.5))
        t1 = text("BOOK REPORT:\nTHE PIG", 0.18, BLUE, (0, -0.6, 2.0)); appear_at(t1, f(0.2)); hide_from(t1, f(0.62))
        t2 = text("NEVER READ IT", 0.22, BLUE, (0, -0.6, 2.0)); appear_at(t2, f(0.65))
        cam_key(c, 1, (0.1, -2.1, 3.0), (0, -0.2, 1.7), lens=31); cam_key(c, N, (0.1, -1.8, 2.9), (0, -0.2, 1.7), lens=32)

    elif name == "window2":
        Cs = window_set("WINDOW 2", crew_n=1)
        Cw = Cs[0]; arms(Cw, 1, l=(80, 5), r=(80, -5))
        H = bag_horse((0, 0.5, 1.5), s=0.9, soaked=True)
        K(H["root"], "location", 1, (0, 0.6, 1.5)); K(H["root"], "location", f(0.25), (0, -0.8, 1.5))
        drops(f(0.25), N, H["root"], n=12, z=0.0)
        pud = box((1.2, 0.8, 0.01), (0.45, 0.65, 0.95), (0, -1.1, 0.02)); K(pud, "scale", 1, (0, 0, 0.01)); K(pud, "scale", f(0.35), (0.25, 0.15, 0.01)); K(pud, "scale", N, (1.6, 1.0, 0.01))
        t1 = text("SOAKED", 0.55, BLUE, (0, -1.0, 4.45)); appear_at(t1, f(0.35)); hide_from(t1, f(0.62))
        t2 = text("PISSED THE\nFUCK OFF", 0.48, RED, (0, -1.0, 4.4)); appear_at(t2, f(0.64))
        cam_key(c, 1, (1.0, -5.6, 2.8), (0, 0, 2.6), lens=28); cam_key(c, N, (0.9, -5.0, 2.8), (0, 0, 2.6), lens=29)

    elif name == "shotgun":
        D, H, rad = cab_set(bg=(0.6, 0.75, 0.9), horse=True)
        hoof = empty("hoof", H["root"], (0.25, -0.2, 0.8)); box((0.18, 0.18, 0.7), HORSE, (0, -0.3, 0), hoof, rot=(R(70), 0, R(-35)))
        box((0.2, 0.2, 0.12), BLACK, (0.22, -0.62, 0.12), hoof)
        for k, fr in enumerate(range(f(0.2), f(0.7), 8)): K(hoof, "rotation_euler", fr, (R(10 if k % 2 else 0), 0, 0))
        expr(D, 1, eyes="closed")
        sg = sign("AMARILLO 260", (0, -6, 2.5), size=(3.0, 0.15, 0.9), color=GREEN, tsize=0.5)
        t = text("BOSSY SON\nOF A BITCH", 0.3, RED, (0, -0.4, 3.3)); appear_at(t, f(0.6))
        cam_key(c, 1, (0.0, -4.4, 2.9), (0, 1.2, 2.6), lens=29); cam_key(c, N, (0.0, -3.8, 2.9), (0, 1.2, 2.6), lens=30)

    elif name == "radio":
        D, H, rad = cab_set(bg=(0.6, 0.75, 0.9), horse=True)
        hbob(H, 1, N, rate=6, amt=14)
        t0 = text("NOW PLAYING:", 0.09, (0.2, 0.9, 0.4), (-0.15, 0.0, 2.18)); appear_at(t0, f(0.02))
        for i, (fr, x) in enumerate(((0.15, -0.6), (0.5, -0.1), (0.8, -0.4))):
            t = text("ACHOO!", 0.22, (0.4, 0.75, 0.3), (x, -0.3, 2.45 + i * 0.12)); appear_at(t, f(fr)); hide_from(t, f(fr) + 14)
        expr(D, 1, eyes="closed")
        cam_key(c, 1, (-0.3, -2.0, 2.45), (-0.3, 0.6, 2.2), lens=30); cam_key(c, N, (-0.3, -1.6, 2.45), (-0.3, 0.6, 2.2), lens=31)

    elif name == "cop":
        reset((0.6, 0.75, 0.9)); highway()
        T = semi((4.2, -2, 0), 0)
        Cr = car((4.2, 16.5, 0), 0, police=True)
        for k, fr in enumerate(range(1, N, 6)):
            pass
        fl = [box((0.6, 0.35, 0.25), col, (4.2 + dx, 16.8, 1.95)) for dx, col in ((-0.3, (1, 0.2, 0.2)), (0.3, (0.2, 0.3, 1)))]
        for k, fr in enumerate(range(1, N, 6)):
            K(fl[0], "scale", fr, (1.4, 1.4, 1.4) if k % 2 else (0.8, 0.8, 0.8), "CONSTANT")
            K(fl[1], "scale", fr, (0.8, 0.8, 0.8) if k % 2 else (1.4, 1.4, 1.4), "CONSTANT")
        Cp = cop_p((7.5, 14, 0), 0); walk(Cp, 1, f(0.45), (7.5, 14, 0), (6.4, -1.5, 0)); face(Cp, 160)
        talk(Cp, f(0.5), f(0.9))
        t = text("ONE NUMBER\nTHREE, PLEASE", 0.7, BLUE, (6.5, -5.5, 5.6)); appear_at(t, f(0.55))
        cam_key(c, 1, (11.5, -11.5, 4.2), (5.5, 1, 2.6), lens=27); cam_key(c, N, (10.8, -10.5, 4.0), (5.5, 0, 2.8), lens=28)

    elif name == "horse_ohio":
        D, H, rad = cab_set(bg=(0.6, 0.75, 0.9), horse=True)
        Cp = cop_p((-2.9, 1.8, 0), 90)
        K(H["neck"], "rotation_euler", 1, (0, 0, 0)); K(H["neck"], "rotation_euler", f(0.15), (0, R(-25), R(-50)))
        htalk(H, f(0.2), f(0.85)); expr(D, 1, eyes="closed")
        t = text("MOVED TO OHIO,\nDUMBASS", 0.27, RED, (-0.6, -0.4, 3.35)); appear_at(t, f(0.4))
        cam_key(c, 1, (-1.9, -4.6, 2.9), (-1.2, 1.0, 2.6), lens=26); cam_key(c, N, (-1.8, -4.1, 2.9), (-1.2, 1.0, 2.6), lens=27)

    elif name == "place":
        D, H, rad = cab_set(bg=NIGHT, back=False, horse=True)
        plane((30, 200), (0.2, 0.2, 0.22), (0, -100, 0.0))
        lines = empty("lines", None, (0, 0, 0))
        for y in range(-120, 0, 8): box((0.25, 3.5, 0.02), GOLD, (0, y, 0.02), lines)
        K(lines, "location", 1, (0, 0, 0), "LINEAR"); K(lines, "location", N, (0, 16, 0), "LINEAR")
        hoof = empty("hoof", H["root"], (0.0, -0.2, 0.9)); box((0.18, 0.18, 0.9), HORSE, (0, -0.45, 0), hoof, rot=(R(85), 0, 0))
        box((0.2, 0.2, 0.12), BLACK, (0, -0.9, 0.04), hoof)
        sg = sign("BEST BURGERS\nIN OKLAHOMA", (0, -48, 8), size=(14, 0.4, 5), color=(0.1, 0.1, 0.12), tcol=GOLD, tsize=1.8, rot=(0, 0, R(180)))
        s2 = sign("OPEN ALL NIGHT", (0, -48, 4.2), size=(10, 0.4, 1.8), color=RED, tcol=WHITE, tsize=1.1, rot=(0, 0, R(180)))
        for i in range(6): cyl(0.15, 4, (0.4, 0.4, 0.42), (-5 + i * 2, -48.4, 2.0))
        appear_at(s2, f(0.4))
        htalk(H, f(0.05), f(0.9))
        from mathutils import Vector
        from kit import interp
        prev = [None]
        def camk(fr, loc, tgt, kind="BEZIER"):
            cam = bpy.context.scene.camera; loc = Vector(loc)
            e = (Vector(tgt) - loc).to_track_quat("-Z", "Y").to_euler()
            if prev[0] is not None: e.make_compatible(prev[0])
            prev[0] = e.copy(); cam.location = loc; cam.rotation_euler = e; cam.data.lens = 26
            interp(kind); cam.keyframe_insert("location", frame=fr); cam.keyframe_insert("rotation_euler", frame=fr); interp("BEZIER")
        camk(1, (0.1, 3.9, 3.0), (0, -30, 4.5)); camk(f(0.6) - 1, (0.1, 3.3, 3.0), (0, -30, 4.5), "CONSTANT")
        camk(f(0.6), (0.0, -3.0, 3.2), (0, -48, 5.5), "LINEAR"); camk(N, (0.0, -24, 4.0), (0, -48, 6.0))
    for a, k in pending: shake(c, *a, **k)
    return N


if __name__ == "__main__":
    import bpy
    k = int(sys.argv[1]); N = int(sys.argv[2]); out = sys.argv[3]
    build(SHOTS[k][1], N)
    from kit import render_frames
    render_frames(out, N)
