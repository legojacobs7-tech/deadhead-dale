"""Episode 19: The Bathroom Key."""
import sys, random, math
sys.path.insert(0, "/home/claude/deadhead-dale/studio")

S = ["Dale pulls into a gas station outside Amarillo and asks for the bathroom key.",
     "The cashier hands him a key chained to a whole goddamn canoe.",
     "Dale drags the canoe across the parking lot like a dumbass.",
     "The bathroom door says, password.",
     "Dale says, I gotta piss. The door says, close enough.",
     "Inside, the bathroom is a ballroom, with a chandelier and a string quartet, and it still smells like shit.",
     "A swan in a tuxedo asks Dale to dance.",
     "Dale doesn't dance, but the swan is very persuasive, the feathery bastard.",
     "They win the dance contest. The trophy is a urinal cake.",
     "One of the judges is the raccoon who cut off Dale's ear. Dale is still pissed the fuck off about that.",
     "The canoe gets jealous of the swan and starts a fight, which is petty as hell for a canoe.",
     "Somebody knocks. It's Gary. He's been holding it since Oklahoma.",
     "Dale tells him the line's long, Gary. The line is a goddamn waltz.",
     "Gary dances with the canoe. They're actually pretty fucking good.",
     "Dale finally finds the toilet behind the string quartet. Out of order. Of course it is.",
     "He drags the canoe back to the counter.",
     "The cashier says, you gotta buy something to use the bathroom, asshole.",
     "Dale buys the canoe.",
     "Two hundred miles later, he has to piss again.",
     "Dale pulls into a gas station outside Amarillo and asks for the bathroom key..."]

SHOTS = [(0, "arrive"), (1, "canoe_key"), (2, "drag"), (3, "password"), (4, "close_enough"), (5, "ballroom"),
         (6, "swan"), (7, "dance"), (8, "trophy"), (9, "judge"), (10, "canoe_fight"), (11, "gary"), (12, "waltz"),
         (13, "gary_canoe"), (14, "toilet"), (15, "drag_back"), (16, "cashier"), (17, "buy"), (18, "miles"),
         (19, "arrive_end")]

SFX = {"arrive": [(0.1, "horn", 0.4)], "canoe_key": [(0.5, "crash", 0.4)], "drag": [(0.05, "grind", 0.5)],
       "password": [(0.2, "buzz", 0.4)], "close_enough": [(0.7, "ding", 0.5)],
       "ballroom": [(0.05, "whoosh", 0.5), (0.2, "party", 0.4)], "swan": [(0.2, "honk", 0.4)],
       "dance": [(0.1, "whoosh", 0.4), (0.6, "whoosh", 0.4)], "trophy": [(0.1, "party", 0.5), (0.6, "ding", 0.4)],
       "judge": [(0.2, "buzz", 0.3)], "canoe_fight": [(0.3, "crash", 0.5), (0.6, "honk", 0.5)],
       "gary": [(0.05, "picfall", 0.4)], "waltz": [(0.2, "party", 0.3)], "gary_canoe": [(0.4, "whoosh", 0.4)],
       "toilet": [(0.55, "buzz", 0.5)], "drag_back": [(0.05, "grind", 0.5)], "cashier": [(0.8, "ding", 0.3)],
       "buy": [(0.2, "cha", 0.6)], "miles": [(0.05, "horn", 0.5)], "arrive_end": [(0.1, "horn", 0.4)]}

RED = (0.85, 0.12, 0.1); BLUE = (0.15, 0.35, 0.75); GREEN = (0.15, 0.5, 0.25); GOLD = (0.95, 0.75, 0.15)
CANOE = (0.2, 0.55, 0.3); WOOD = (0.55, 0.32, 0.15); MAROON = (0.45, 0.08, 0.12); GRAY = (0.45, 0.45, 0.48)
LGRAY = (0.75, 0.75, 0.75); CHAIN = (0.7, 0.7, 0.72); STINK = (0.45, 0.6, 0.15); PINK = (0.95, 0.55, 0.75)


def build(name, N):
    import bpy
    from kit import (reset, person, cam_key, shake, arms, walk, expr, talk, face, appear_at, hide_from, K, box, ball,
                     cyl, cone, plane, text, empty, R, WHITE, BLACK, SKIN, BOOT, BROWN, sign, confetti, outdoor,
                     storefront, semi, highway, shelf_unit, sparks)
    c = None
    f = lambda x: max(1, int(round(1 + x * (N - 1))))

    # ------------------------------------------------------------ helpers
    def canoe(loc=(0, 0, 0), rot=0, s=1.0, parent=None):
        g = empty("canoe", parent, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s, s, s)
        ball((0.8, 4.0, 0.55), CANOE, (0, 0, 0.3), g)
        box((0.62, 3.0, 0.1), (0.1, 0.3, 0.15), (0, 0, 0.55), g)
        for y in (-0.8, 0.8): box((0.7, 0.12, 0.06), WOOD, (0, y, 0.55), g)
        return g

    def chain(a, b, n=10, parent=None):
        for i in range(n):
            t = i / (n - 1); p = [a[j] + (b[j] - a[j]) * t for j in range(3)]; p[2] -= 0.25 * math.sin(math.pi * t)
            ball((0.09, 0.09, 0.09), CHAIN, tuple(p), parent)

    def dale(loc=(0, 0, 0), rot=0):
        D = person("dale"); D["root"].location = loc; face(D, rot)
        return D

    def cashier(loc, rot=0):
        P = person("cashier", shirt=(0.15, 0.45, 0.65), pants=(0.2, 0.2, 0.25), hat=None, belly=False, mustache=False,
                   hair=(0.1, 0.06, 0.03), apron=(0.85, 0.85, 0.8))
        box((0.5, 0.05, 0.06), BLACK, (0, -0.42, 0.42), P["neck"])
        P["root"].location = loc; face(P, rot)
        return P

    def gary(loc, rot=0):
        G = person("gary", shirt=(0.25, 0.45, 0.25), pants=(0.4, 0.35, 0.3), hat=None, belly=False, mustache=False,
                   hair=(0.6, 0.6, 0.6))
        box((0.5, 0.05, 0.08), BLACK, (0, -0.42, 0.42), G["neck"])
        G["root"].location = loc; face(G, rot)
        return G

    def swan(loc=(0, 0, 0), rot=0, s=1.0):
        g = empty("swan", None, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s, s, s)
        body = empty("sbody", g, (0, 0, 0))
        ball((0.75, 1.0, 0.7), WHITE, (0, 0.1, 0.65), body)
        box((0.8, 0.5, 0.5), BLACK, (0, 0.5, 0.65), body)            # tux tails
        cone(0.25, 0.0, 0.6, BLACK, (0, 0.85, 0.55), body, rot=(R(-70), 0, 0), verts=4)
        for x in (-0.12, 0.12): box((0.06, 0.06, 0.35), (0.95, 0.55, 0.1), (x, 0.1, 0.18), body); box((0.14, 0.2, 0.03), (0.95, 0.55, 0.1), (x, 0.0, 0.02), body)
        nk = empty("sneck", body, (0, -0.25, 0.85))
        cyl(0.08, 0.9, WHITE, (0, 0, 0.45), nk, verts=8)
        hd = empty("shead", nk, (0, 0, 0.9))
        ball((0.22, 0.3, 0.22), WHITE, (0, -0.05, 0.05), hd)
        box((0.1, 0.22, 0.07), (0.95, 0.5, 0.1), (0, -0.28, 0.03), hd); box((0.1, 0.06, 0.08), BLACK, (0, -0.15, 0.06), hd)
        for x in (-0.09, 0.09): box((0.04, 0.03, 0.05), BLACK, (x, -0.13, 0.1), hd)
        for x in (-0.09, 0.09): cone(0.1, 0.0, 0.14, BLACK, (x, -0.06, -0.12), nk, rot=(0, R(90 if x > 0 else -90), 0), verts=4)  # bowtie
        wings = []
        for x in (-1, 1):
            w = empty("wing", body, (x * 0.36, 0.05, 0.85)); ball((0.12, 0.55, 0.35), WHITE, (x * 0.05, 0.1, -0.1), w); wings.append(w)
        return dict(root=g, body=body, neck=nk, head=hd, wings=wings)

    def raccoon(loc=(0, 0, 0), rot=0, s=1.0):
        g = empty("raccoon", None, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s, s, s)
        for x in (-0.18, 0.18): box((0.18, 0.2, 0.4), GRAY, (x, 0, 0.2), g); box((0.22, 0.3, 0.08), BLACK, (x, -0.05, 0.03), g)
        ball((0.7, 0.55, 0.85), GRAY, (0, 0, 0.75), g); ball((0.45, 0.2, 0.55), LGRAY, (0, -0.2, 0.72), g)
        nk = empty("rneck", g, (0, 0, 1.15))
        ball((0.6, 0.5, 0.45), GRAY, (0, 0, 0.15), nk); ball((0.25, 0.3, 0.2), LGRAY, (0, -0.25, 0.08), nk)
        ball((0.09, 0.09, 0.08), BLACK, (0, -0.4, 0.12), nk)
        box((0.58, 0.05, 0.13), BLACK, (0, -0.22, 0.22), nk)
        for x in (-0.12, 0.12): box((0.07, 0.03, 0.07), WHITE, (x, -0.25, 0.23), nk)
        for x in (-0.2, 0.2): cone(0.1, 0, 0.18, GRAY, (x, 0, 0.42), nk, verts=4)
        tl = empty("tail", g, (0, 0.35, 0.4)); tl.rotation_euler = (R(-50), 0, 0)
        for k in range(6): cyl(0.13, 0.14, BLACK if k % 2 else GRAY, (0, 0, 0.07 + k * 0.14), tl, verts=8)
        return dict(root=g, neck=nk)

    def station_ext():
        outdoor(ground=(0.78, 0.68, 0.45))
        storefront((0, 12, 0), label="GAS N GO", accent=RED)
        box((14, 6, 0.5), WHITE, (0, 3, 6.0)); box((14.2, 6.2, 0.4), RED, (0, 3, 5.6))
        for x in (-4, 4):
            cyl(0.25, 5.6, (0.85, 0.85, 0.85), (x, 3, 2.8), verts=8)
            box((0.8, 0.6, 1.8), RED, (x + 1.2, 3, 0.9)); box((0.5, 0.05, 0.4), BLACK, (x + 1.2, 2.68, 1.4))
        sg = sign("AMARILLO 12", (-9, 0, 4.2), size=(4.2, 0.2, 1.1), color=GREEN, tsize=0.6)
        cyl(0.12, 3.6, LGRAY, (-9, 0, 1.8), verts=5)
        box((3.5, 0.15, 0.8), BLUE, (6.5, 8.85, 2.8)); text("RESTROOM", 0.42, WHITE, (6.5, 8.75, 2.8))

    def store_in():
        plane((40, 40), (0.82, 0.8, 0.76))
        for x in range(-20, 21, 2): box((0.03, 40, 0.01), (0.7, 0.7, 0.68), (x, 0, 0.005))
        box((40, 0.3, 8), (0.9, 0.88, 0.8), (0, 4.5, 4))
        box((30, 0.3, 1.0), RED, (0, 4.3, 5.6)); text("GAS N GO", 0.8, WHITE, (0, 4.1, 5.6))
        shelf_unit(-3.5, 3.6, 4, seed=5); shelf_unit(3.5, 3.6, 4, seed=6)
        box((4.0, 1.2, 1.3), (0.5, 0.32, 0.18), (0, 1.2, 0.65)); box((4.1, 1.3, 0.08), (0.9, 0.9, 0.88), (0, 1.2, 1.32))
        reg = empty("reg", None, (1.2, 1.3, 1.36)); box((0.8, 0.6, 0.4), BLACK, (0, 0, 0.2), reg); box((0.6, 0.08, 0.35), (0.3, 0.8, 0.4), (0, 0.2, 0.55), reg, rot=(R(-15), 0, 0))
        for i, col in enumerate([(0.9, 0.2, 0.1), (0.95, 0.75, 0.1), (0.2, 0.4, 0.8)]):
            box((0.3, 0.3, 0.4), col, (-1.4 + i * 0.4, 0.9, 1.56))

    def ballroom(quartet=True, toilet=False):
        plane((60, 60), (0.9, 0.86, 0.75))
        for x in range(-12, 13, 2):
            for y in range(-8, 14, 2):
                if (x + y) % 4 == 0: box((2, 2, 0.01), (0.35, 0.2, 0.1), (x, y, 0.005))
        box((60, 0.3, 12), MAROON, (0, 12, 6))
        for x in (-14, 14): box((0.3, 40, 12), MAROON, (x, 0, 6))
        for x in (-9, -4.5, 4.5, 9):
            cyl(0.5, 11, (0.92, 0.9, 0.82), (x, 11.3, 5.5), verts=10); box((1.4, 1.4, 0.4), GOLD, (x, 11.3, 11.0))
        box((7, 0.1, 1.0), GOLD, (0, 11.8, 9.0)); text("RESTROOM", 0.7, MAROON, (0, 11.7, 9.0))
        for y in (2, 5, 8): box((0.6, 0.6, 1.4), WHITE, (-13.6, y, 2.0)); box((0.5, 0.2, 0.8), (0.85, 0.85, 0.85), (-13.4, y, 1.7))  # urinals
        # chandelier
        ch = empty("chand", None, (0, 4, 8.5))
        cyl(0.05, 3.0, GOLD, (0, 0, 1.5), ch, verts=4); cone(1.6, 0.3, 1.0, GOLD, (0, 0, 0), ch, verts=12)
        for i in range(10):
            a = i * math.tau / 10; ball((0.25, 0.25, 0.35), (1, 0.95, 0.6), (1.6 * math.cos(a), 1.6 * math.sin(a), -0.6), ch)
        for i in range(6):
            a = i * math.tau / 6; ball((0.18, 0.18, 0.4), (0.85, 0.95, 1.0), (0.9 * math.cos(a), 0.9 * math.sin(a), -1.0), ch)
        Q = []
        if quartet:
            cols = [(0.1, 0.1, 0.12)] * 4
            for i, x in enumerate((-5.8, -4.0, -2.2, -0.4) if not toilet else (-4.2, -2.6, 2.6, 4.2)):
                y = 8.5
                P = person("q%d" % i, shirt=cols[i], pants=BLACK, hat=None, belly=False, mustache=(i % 2 == 0), hair=(0.3, 0.2, 0.1))
                P["root"].location = (x, y, 0); face(P, 0)
                box((0.2, 0.05, 0.12), WHITE, (0, -0.31, 0.75), P["torso"])
                big = (i == 3)
                ins = empty("ins", None, (x + 0.1, y - 0.6, 0))
                if big: ball((0.7, 0.35, 1.1), WOOD, (0, 0, 1.1), ins); box((0.06, 0.06, 1.0), BLACK, (0, 0, 2.2), ins)
                else: ball((0.25, 0.12, 0.55), WOOD, (0.3, 0, 2.3), ins, rot=(0, R(-40), 0))
                bw = box((0.04, 0.04, 1.2), (0.8, 0.7, 0.5), (0.4, -0.15, 1.3 if big else 2.2), ins, rot=(0, R(70), 0))
                for k, fr in enumerate(range(1, N, 10)): K(bw, "location", fr, (0.4 + (0.25 if k % 2 else -0.25), -0.15, 1.3 if big else 2.2))
                Q.append(P)
        return Q

    def stink(f0, f1, center, n=8, seed=3, spread=3.0, h=3.0):
        rnd = random.Random(seed)
        for i in range(n):
            st = f0 + int((f1 - f0) * i / n)
            x = center[0] + rnd.uniform(-spread, spread); y = center[1] + rnd.uniform(-1, 1)
            g = empty("stk", None, (x, y, center[2]))
            for k in range(4): box((0.12, 0.05, 0.4), STINK, ((0.15 if k % 2 else -0.15), 0, k * 0.38), g, rot=(0, R(30 if k % 2 else -30), 0))
            K(g, "scale", 1, (0, 0, 0), "CONSTANT"); K(g, "scale", st, (1, 1, 1), "CONSTANT")
            K(g, "location", st, (x, y, center[2]), "LINEAR"); K(g, "location", min(f1, st + 40), (x + 0.3, y, center[2] + h), "LINEAR")
            K(g, "scale", min(f1, st + 40), (0, 0, 0), "CONSTANT")

    def notes(f0, f1, center, n=6, seed=2):
        rnd = random.Random(seed)
        for i in range(n):
            st = f0 + int((f1 - f0) * i / n)
            g = empty("note", None, center); s = 0.45
            ball((0.5, 0.25, 0.38), BLACK, (0, 0, 0), g, rot=(0, R(-20), 0)); box((0.07, 0.07, 1.0), BLACK, (0.2, 0, 0.5), g)
            K(g, "scale", 1, (0, 0, 0), "CONSTANT"); K(g, "scale", st, (s, s, s), "CONSTANT")
            K(g, "location", st, center, "LINEAR")
            K(g, "location", min(f1, st + 30), (center[0] + rnd.uniform(-2.5, 2.5), center[1], center[2] + rnd.uniform(1.5, 3)), "LINEAR")
            K(g, "scale", min(f1, st + 30), (0, 0, 0), "CONSTANT")

    def spin(root, f0, f1, center, r=0.6, turns=2, phase=0, base_rot=0):
        steps = 16 * turns
        for i in range(steps + 1):
            t = i / steps; fr = int(f0 + (f1 - f0) * t); a = phase + t * turns * math.tau
            K(root, "location", fr, (center[0] + r * math.cos(a), center[1] + r * math.sin(a), center[2]), "LINEAR")
            K(root, "rotation_euler", fr, (0, 0, R(base_rot) + a), "LINEAR")

    def door(loc, open_f=None):
        g = empty("door", None, loc)
        box((2.0, 0.2, 3.6), (0.55, 0.55, 0.58), (0, 0.15, 1.8), g)
        hinge = empty("hinge", g, (-0.8, 0, 0))
        box((1.6, 0.12, 3.2), (0.25, 0.4, 0.6), (0.8, 0, 1.6), hinge)
        cyl(0.08, 0.15, GOLD, (1.4, -0.1, 1.5), hinge, rot=(R(90), 0, 0))
        box((1.0, 0.03, 0.4), WHITE, (0.8, -0.08, 2.6), hinge); text("MEN", 0.28, BLUE, (0.8, -0.1, 2.6), hinge)
        if open_f:
            K(hinge, "rotation_euler", open_f, (0, 0, 0)); K(hinge, "rotation_euler", open_f + 8, (0, 0, R(-100)))
        return g

    # ------------------------------------------------------------ shots
    if name in ("arrive", "arrive_end"):
        reset((0.55, 0.78, 0.98)); station_ext()
        T = semi((0, 0, 0), rot=90, label="DALE FREIGHT")
        K(T, "location", 1, (14, 1.0, 0)); K(T, "location", f(0.45), (2.5, 1.0, 0))
        D = dale((0, 0, 0), 0)
        K(D["root"], "scale", 1, (0, 0, 0), "CONSTANT"); K(D["root"], "scale", f(0.5), (1, 1, 1), "CONSTANT")
        walk(D, f(0.5), N, (-1.2, -1.5, 0), (-0.5, 4.5, 0)); face(D, 180)
        q = text("BATHROOM KEY?", 0.55, BLUE, (0, 2.2, 4.2)); appear_at(q, f(0.75))
        cam_key(c, 1, (-3.0, -9.5, 3.6), (1.0, 2, 2.3), lens=24); cam_key(c, N, (-2.4, -8.5, 3.4), (-0.3, 2.5, 2.2), lens=25)

    elif name == "canoe_key":
        reset((0.6, 0.6, 0.6)); store_in()
        C = cashier((0, 2.1, 0), 0)
        D = dale((0.3, -0.6, 0), 180)
        cn = canoe((0, 0, 0), rot=90, s=0.9)
        K(cn, "location", 1, (-1.0, 2.1, 6.0)); K(cn, "location", f(0.45), (-1.0, 2.1, 6.0)); K(cn, "location", f(0.55), (-1.6, -0.6, 0.0))
        arms(C, 1, r=(70, 0)); arms(C, f(0.4), r=(70, 0))
        ky = empty("key", C["hands"][1], (0, -0.1, -0.1)); box((0.1, 0.05, 0.35), GOLD, (0, 0, -0.1), ky)
        talk(C, f(0.05), f(0.4))
        t = text("WHOLE CANOE", 0.45, RED, (-0.4, 0.3, 3.9)); appear_at(t, f(0.6))
        cam_key(c, 1, (4.8, -3.2, 3.0), (-0.2, 0.8, 1.9), lens=24); cam_key(c, N, (4.4, -2.8, 3.0), (-0.5, 0.5, 1.8), lens=25)
        shake(c, f(0.55), f(0.7), amp=0.1)

    elif name in ("drag", "drag_back"):
        reset((0.55, 0.78, 0.98)); station_ext()
        T = semi((-6, 0.5, 0), rot=90)
        mv = empty("mv", None, (0, 0, 0))
        D = dale((0, 0, 0), 90 if name == "drag" else -90)
        D["root"].parent = mv
        arms(D, 1, r=(-30, 10) if name == "drag" else (-30, -10))
        sgn = 1 if name == "drag" else -1
        cn = canoe((sgn * -2.9, 0.0, 0), rot=90, s=0.8, parent=mv)
        chain((sgn * -0.6, -0.1, 0.4), (sgn * -1.4, 0, 0.35), n=6, parent=mv)
        x0, x1 = (-1.0, 6.5) if name == "drag" else (6.5, -1.0)
        walk(D, 1, N, (0, 0, 0), (0, 0, 0), step=6)
        K(mv, "location", 1, (x0, 0, 0), "LINEAR"); K(mv, "location", N, (x1, 0, 0), "LINEAR")
        sparks(1, N, (x0 + sgn * -3, 0, 0.1), n=10, color=(1, 0.8, 0.2), spread=1.0) if False else None
        if name == "drag":
            t = text("DUMBASS", 0.6, RED, (-1.2, -0.3, 3.4), mv); appear_at(t, f(0.55))
        cam_key(c, 1, (x0 + sgn * 3.0, -6.5, 3.0), (x0 - sgn * 1.2, 0, 1.2), lens=22, kind="LINEAR")
        cam_key(c, N, (x1 + sgn * 3.0, -6.5, 3.0), (x1 - sgn * 1.2, 0, 1.2), lens=22, kind="LINEAR")

    elif name in ("password", "close_enough"):
        reset((0.55, 0.78, 0.98)); outdoor(ground=(0.78, 0.68, 0.45))
        box((10, 0.4, 6), (0.88, 0.86, 0.8), (0, 2.2, 3)); box((3.5, 0.15, 0.8), BLUE, (0, 1.95, 4.4)); text("RESTROOM", 0.42, WHITE, (0, 1.85, 4.4))
        dr = door((0, 1.95, 0), open_f=f(0.7) if name == "close_enough" else None)
        D = dale((1.3, -0.6, 0), 200 if name == "password" else 330)
        cn = canoe((3.4, 0.3, 0), rot=10, s=0.8)
        if name == "password":
            t = text("PASSWORD?", 0.5, RED, (0, 1.6, 3.7)); appear_at(t, f(0.25))
            cam_key(c, 1, (-1.2, -6.4, 2.6), (0.8, 1.0, 2.0), lens=26); cam_key(c, N, (-1.0, -5.8, 2.6), (0.8, 1.0, 2.0), lens=27)
        else:
            talk(D, f(0.05), f(0.4))
            t = text("I GOTTA PISS", 0.36, BLUE, (1.1, -0.8, 3.15)); appear_at(t, f(0.1))
            t2 = text("CLOSE ENOUGH", 0.5, GREEN, (0, 1.6, 3.9)); appear_at(t2, f(0.5))
            for i in range(5):
                gl = box((0.5, 0.05, 0.5), (1, 0.95, 0.6), (-0.3 + i * 0.15, 2.6, 1.5 + (i % 2) * 0.6)); appear_at(gl, f(0.72) + i)
            cam_key(c, 1, (-0.9, -6.6, 2.6), (0.8, 0.8, 2.2), lens=25); cam_key(c, N, (-0.6, -5.8, 2.5), (0.6, 1.0, 2.1), lens=26)

    elif name == "ballroom":
        reset((0.3, 0.1, 0.12)); Q = ballroom()
        D = dale((1.5, -3.0, 0), 160)
        cn = canoe((3.5, -3.4, 0), rot=80, s=0.8)
        notes(1, N, (-3.0, 7.5, 3.0), n=6)
        stink(f(0.6), N, (1.5, -2.5, 2.5), n=8, spread=2.5)
        t = text("STILL SMELLS", 0.5, STINK, (1.2, -2.0, 4.3)); appear_at(t, f(0.75))
        cam_key(c, 1, (2.5, -9.0, 3.0), (1.5, 0, 2.5), lens=22)
        cam_key(c, f(0.45), (1.2, -12.5, 5.0), (-0.5, 4, 4.5), lens=18); cam_key(c, N, (1.5, -11.5, 4.6), (0.3, 2, 3.5), lens=19)

    elif name == "swan":
        reset((0.3, 0.1, 0.12)); ballroom()
        D = dale((1.0, -1.0, 0), -20)
        Sw = swan((0, 0, 0), rot=60, s=1.6)
        K(Sw["root"], "location", 1, (-4.0, 1.5, 0)); K(Sw["root"], "location", f(0.45), (-1.0, -0.3, 0))
        for k, fr in enumerate(range(1, f(0.45), 6)): K(Sw["body"], "rotation_euler", fr, (0, R(6 if k % 2 else -6), 0))
        K(Sw["wings"][1], "rotation_euler", f(0.5), (0, 0, 0)); K(Sw["wings"][1], "rotation_euler", f(0.6), (0, R(-70), 0))
        t = text("DANCE?", 0.55, BLUE, (-0.8, -0.3, 4.4)); appear_at(t, f(0.55))
        expr(D, f(0.6), eyes="wide")
        cam_key(c, 1, (0.5, -7.5, 2.8), (-0.6, 0, 2.2), lens=26); cam_key(c, N, (0.3, -6.6, 2.8), (-0.2, -0.4, 2.2), lens=27)

    elif name in ("dance", "waltz"):
        reset((0.3, 0.1, 0.12)); ballroom()
        if name == "dance":
            D = dale(); Sw = swan(s=1.5)
            spin(D["root"], 1, N, (0, 0, 0), r=0.55, turns=2, base_rot=90)
            spin(Sw["root"], 1, N, (0, 0, 0), r=0.55, turns=2, phase=math.pi, base_rot=90)
            arms(D, 1, l=(80, 20), r=(80, -20)); expr(D, f(0.4), eyes="closed")
            t = text("DOESN'T DANCE", 0.45, RED, (0, -0.5, 4.6)); appear_at(t, f(0.1))
            t2 = text("FEATHERY BASTARD", 0.42, BLUE, (0, -0.5, 4.0)); appear_at(t2, f(0.65))
            cam_key(c, 1, (2.5, -7.5, 3.4), (0, 0, 2.0), lens=26); cam_key(c, N, (-2.5, -7.0, 3.4), (0, 0, 2.0), lens=26)
        else:
            D = dale((3.0, -3.0, 0), -30); talk(D, f(0.05), f(0.35))
            cols = [(0.6, 0.2, 0.2), (0.2, 0.3, 0.6), (0.3, 0.5, 0.3), (0.6, 0.5, 0.2), (0.4, 0.2, 0.5), (0.2, 0.5, 0.5)]
            for i in range(6):
                P = person("w%d" % i, shirt=cols[i], pants=(0.2, 0.2, 0.25), hat=None, belly=False, mustache=(i % 2 == 0), hair=(0.3, 0.2, 0.1))
                cy = -1 + i * 1.8; cx = -1.5 + (i % 2) * 0.8
                spin(P["root"], 1, N, (cx, cy, 0), r=0.35, turns=2, phase=i, base_rot=0)
                arms(P, 1, l=(70, 30), r=(70, -30))
            t = text("THE LINE", 0.6, GOLD, (-0.8, -1.0, 4.4)); appear_at(t, f(0.45))
            t2 = text("A GODDAMN WALTZ", 0.45, WHITE, (-0.8, -1.0, 3.8)); appear_at(t2, f(0.6))
            cam_key(c, 1, (4.5, -9.0, 4.0), (-0.5, 2, 2.0), lens=24); cam_key(c, N, (4.0, -8.2, 4.0), (-0.5, 2, 2.0), lens=25)

    elif name == "trophy":
        reset((0.3, 0.1, 0.12)); ballroom()
        D = dale((-0.9, 0, 0), 0); Sw = swan((0.9, 0, 0), rot=0, s=1.4)
        tr = empty("trophy", None, (0, -0.9, 0))
        box((0.9, 0.9, 1.5), (0.95, 0.95, 0.95), (0, 0, 0.75), tr); text("1ST", 0.35, GOLD, (0, -0.47, 1.0), tr)
        cake = cyl(0.35, 0.15, PINK, (0, 0, 1.6), tr, verts=12)
        for i in range(5): box((0.05, 0.05, 0.2), PINK, (0.2 * math.cos(i), 0.2 * math.sin(i), 1.75), tr)
        K(tr, "scale", 1, (0, 0, 0), "CONSTANT"); K(tr, "scale", f(0.45), (0, 0, 0), "CONSTANT"); K(tr, "scale", f(0.52), (1, 1, 1))
        confetti(1, N, (0, 0, 0), n=50, h=6)
        arms(D, 1, l=(0, 120), r=(0, 120))
        t = text("URINAL CAKE", 0.5, PINK, (0, -0.8, 3.6)); appear_at(t, f(0.6))
        stink(f(0.6), N, (0, -0.9, 1.9), n=5, spread=0.4, h=1.8)
        cam_key(c, 1, (0.0, -7.5, 2.8), (0, 0, 2.0), lens=27); cam_key(c, N, (0.0, -6.0, 2.4), (0, -0.5, 1.8), lens=29)

    elif name == "judge":
        reset((0.3, 0.1, 0.12)); ballroom(quartet=False)
        box((6, 1.2, 1.2), (0.92, 0.9, 0.82), (0, 1.5, 0.6)); box((6.2, 1.3, 0.1), MAROON, (0, 1.5, 1.25))
        for i, x in enumerate((-2.0, 2.0)):
            box((0.9, 0.1, 0.6), WHITE, (x, 0.85, 0.7)); text("9.5" if i else "10", 0.3, BLACK, (x, 0.79, 0.7))
            J = person("j%d" % i, shirt=(0.15, 0.15, 0.18), pants=BLACK, hat=None, belly=False, mustache=True, hair=LGRAY)
            J["root"].location = (x, 2.4, -0.15); face(J, 0)
        Rc = raccoon((0, 2.3, 1.3), rot=0, s=1.0)
        box((0.9, 0.1, 0.6), WHITE, (0, 0.85, 0.7)); text("2", 0.3, RED, (0, 0.79, 0.7))
        D = dale((1.0, -3.0, 0), 170)
        K(Rc["neck"], "rotation_euler", f(0.2), (0, 0, 0)); K(Rc["neck"], "rotation_euler", f(0.3), (0, 0, R(20)))
        expr(D, f(0.45), eyes="wide", mouth="flat")
        t = text("THE EAR GUY", 0.4, RED, (0, 1.9, 3.6)); appear_at(t, f(0.25))
        t2 = text("STILL PISSED", 0.4, RED, (1.0, -3.3, 3.35), rot=(R(90), 0, R(180))); appear_at(t2, f(0.6))
        cam_key(c, 1, (0, -4.6, 2.5), (0, 2.0, 2.1), lens=22)
        cam_key(c, f(0.5), (0, -4.6, 2.5), (0, 2.0, 2.1), lens=22)
        cam_key(c, f(0.58), (0.3, 0.7, 2.6), (1.0, -3.0, 2.2), lens=26); cam_key(c, N, (0.35, 0.4, 2.6), (1.0, -3.0, 2.2), lens=27)

    elif name == "canoe_fight":
        reset((0.3, 0.1, 0.12)); ballroom()
        Sw = swan((0.6, 0, 0), rot=-90, s=1.4)
        cn = canoe((0, 0, 0), rot=0, s=0.8)
        K(cn, "location", 1, (-5, 0, 0)); K(cn, "rotation_euler", 1, (0, 0, R(90)))
        for i in range(4):
            K(cn, "location", f(0.08 + i * 0.07), (-5 + i * 0.8, 0, 0.8)); K(cn, "location", f(0.12 + i * 0.07), (-4.6 + i * 0.8, 0, 0))
        K(cn, "location", f(0.42), (-1.3, 0, 0)); K(cn, "rotation_euler", f(0.42), (0, 0, R(90)))
        K(cn, "location", f(0.5), (-0.6, 0, 0.5)); K(cn, "rotation_euler", f(0.5), (0, R(-25), R(90)))
        K(Sw["root"], "location", f(0.48), (0.6, 0, 0)); K(Sw["root"], "location", f(0.6), (1.6, 0, 0.4))
        K(Sw["root"], "rotation_euler", f(0.48), (0, 0, R(-90))); K(Sw["root"], "rotation_euler", f(0.6), (0, R(20), R(-90)))
        for k, fr in enumerate(range(f(0.6), N, 5)):
            K(cn, "location", fr, (-0.6 + (0.4 if k % 2 else 0), 0, 0.3)); K(Sw["root"], "location", fr, (1.4 - (0.3 if k % 2 else 0), 0, 0))
        sparks(f(0.5), f(0.65), (0.4, -0.3, 1.8), n=18, color=WHITE)
        t = text("JEALOUS", 0.6, GREEN, (-1.5, 0, 3.6)); appear_at(t, f(0.15))
        t2 = text("PETTY AS HELL", 0.45, RED, (0, 0, 4.4)); appear_at(t2, f(0.68))
        cam_key(c, 1, (0, -8.0, 2.8), (-1, 0, 1.8), lens=26); cam_key(c, N, (0, -7.0, 2.6), (0, 0, 1.8), lens=27)
        shake(c, f(0.5), f(0.6), amp=0.1)

    elif name == "gary":
        reset((0.3, 0.1, 0.12)); ballroom(quartet=False)
        box((3.0, 0.3, 4.2), (0.92, 0.9, 0.82), (0, 3.1, 2.1))
        dr = door((0, 2.9, 0), open_f=f(0.3))
        G = gary((0, 3.6, 0), 0)
        K(G["root"], "location", f(0.3), (0, 3.6, 0)); K(G["root"], "location", f(0.42), (0, 2.0, 0))
        for k, fr in enumerate(range(f(0.42), N, 5)): K(G["legs"][0], "rotation_euler", fr, (0, R(10 if k % 2 else -5), 0)); K(G["legs"][1], "rotation_euler", fr, (0, R(-10 if k % 2 else 5), 0))
        expr(G, f(0.45), eyes="wide")
        for k, fr in enumerate(range(1, f(0.25), 6)):
            kk = text("KNOCK", 0.4, WHITE, (-0.8 + (k % 2) * 1.4, 2.7, 2.8 + (k % 2) * 0.5)); appear_at(kk, fr)
            hide_from(kk, f(0.3))
        t = text("GARY", 0.55, GREEN, (0, 1.8, 3.6)); appear_at(t, f(0.45))
        t2 = text("SINCE OKLAHOMA", 0.4, RED, (0, 1.8, 3.0)); appear_at(t2, f(0.65))
        cam_key(c, 1, (0.3, -4.0, 2.4), (0, 2.6, 2.0), lens=27); cam_key(c, N, (0.3, -3.2, 2.4), (0, 2.2, 2.2), lens=29)

    elif name == "gary_canoe":
        reset((0.3, 0.1, 0.12)); ballroom()
        G = gary((0, 0, 0), 0)
        mv = empty("pair", None, (0, 0, 0)); G["root"].parent = mv
        cn = canoe((0.0, -0.9, 0.0), rot=0, s=0.55, parent=mv); cn.rotation_euler = (R(80), 0, R(0))
        cn.location = (0, -0.75, 1.1)
        arms(G, 1, l=(80, 0), r=(80, 0))
        spin(mv, 1, N, (0, 0, 0), r=0.4, turns=2)
        expr(G, f(0.5), eyes="closed")
        t = text("ACTUALLY GOOD", 0.35, GOLD, (0, -0.5, 4.3)); appear_at(t, f(0.55))
        confetti(f(0.5), N, (0, 0, 0), n=30, h=6)
        cam_key(c, 1, (1.8, -7.0, 3.0), (0, 0, 2.0), lens=27); cam_key(c, N, (-1.5, -6.4, 3.0), (0, 0, 2.0), lens=27)

    elif name == "toilet":
        reset((0.3, 0.1, 0.12)); Q = ballroom(toilet=True)
        tl = empty("toilet", None, (0, 10.5, 0))
        box((1.0, 0.9, 0.9), WHITE, (0, 0, 0.45), tl); box((1.0, 0.4, 1.0), WHITE, (0, 0.45, 1.3), tl)
        cyl(0.55, 0.12, WHITE, (0, -0.15, 0.95), tl, verts=12)
        sg = sign("OUT OF\nORDER", (0, 10.0, 2.6), size=(1.8, 0.05, 1.3), color=(0.98, 0.85, 0.1), tcol=BLACK, tsize=0.42)
        appear_at(sg, f(0.5))
        D = dale((0.8, 7.0, 0), 160)
        K(D["root"], "location", 1, (1.6, 5.0, 0)); K(D["root"], "location", f(0.35), (1.1, 8.6, 0))
        expr(D, f(0.6), eyes="closed")
        t = text("OF COURSE", 0.5, RED, (0, 9.6, 4.0)); appear_at(t, f(0.75))
        cam_key(c, 1, (0.4, 1.0, 3.2), (0.3, 9.5, 1.8), lens=24); cam_key(c, N, (0.4, 2.5, 3.0), (0.3, 9.8, 1.8), lens=26)

    elif name in ("cashier", "buy"):
        reset((0.6, 0.6, 0.6)); store_in()
        C = cashier((0, 2.1, 0), 0)
        D = dale((0.4, -0.8, 0), 180)
        cn = canoe((-2.0, -0.6, 0), rot=80, s=0.8)
        if name == "cashier":
            talk(C, f(0.1), f(0.85))
            t = text("BUY SOMETHING", 0.45, BLUE, (0, 1.9, 4.2)); appear_at(t, f(0.3))
            t2 = text("ASSHOLE", 0.55, RED, (0, 1.9, 3.6)); appear_at(t2, f(0.75))
            cam_key(c, 1, (-1.6, -4.0, 3.0), (0, 1.8, 2.5), lens=27); cam_key(c, N, (-1.3, -3.2, 2.9), (0, 1.8, 2.5), lens=29)
        else:
            bl = empty("cash", D["hands"][1], (0, -0.1, -0.1)); box((0.4, 0.05, 0.2), (0.4, 0.7, 0.35), (0, 0, 0), bl)
            arms(D, 1, r=(0, 10)); arms(D, f(0.15), r=(80, 0))
            tg = sign("SOLD", (-2.0, -0.6, 1.4), size=(1.4, 0.08, 0.6), color=RED, tsize=0.42); appear_at(tg, f(0.3))
            cam_key(c, 1, (2.6, -5.5, 3.2), (-0.6, 0.5, 1.6), lens=25); cam_key(c, N, (2.3, -4.8, 3.0), (-0.8, 0.3, 1.5), lens=26)

    elif name == "miles":
        reset((0.55, 0.78, 0.98)); highway()
        T = semi((0, 0, 0), rot=0)
        cn = canoe((0, 4.0, 4.2), rot=0, s=1.1, parent=T)
        K(T, "location", 1, (-3.5, 20, 0), "LINEAR"); K(T, "location", N, (-3.5, -20, 0), "LINEAR")
        sg = sign("AMARILLO 200", (-9.5, -22, 4), size=(5.0, 0.2, 1.3), color=GREEN, tsize=0.7)
        cyl(0.15, 4, LGRAY, (-9.5, -22, 1.8), verts=5)
        t = text("200 MILES LATER", 1.3, RED, (0, 0, 0), rot=(R(90), 0, R(40)))
        K(t, "location", 1, (-3.5, 16, 8.0), "LINEAR"); K(t, "location", N, (-3.5, -24, 8.0), "LINEAR")
        cam_key(c, 1, (8, 8, 6), (-3.5, 18, 2.8), lens=26, kind="LINEAR"); cam_key(c, N, (8, -32, 6), (-3.5, -22, 2.8), lens=26, kind="LINEAR")
    return N


if __name__ == "__main__":
    import bpy
    k = int(sys.argv[1]); N = int(sys.argv[2]); out = sys.argv[3]
    build(SHOTS[k][1], N)
    from kit import render_frames
    render_frames(out, N)
