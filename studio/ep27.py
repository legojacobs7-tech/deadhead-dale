"""Episode 27: Let Me Talk to My Manager."""
import sys, random, math
sys.path.insert(0, "/home/claude/deadhead-dale/studio")

S = ["Dale walks into a car dealership in Chattanooga to buy one used pickup, and that's his first goddamn mistake.",
     "The salesman is a gerbil in a sport coat, standing on the desk, sweating through his tiny-ass tie.",
     "Dale offers nine grand. The gerbil goes, ooh, let me talk to my manager, and scurries off.",
     "Forty minutes. The free coffee is hot water with one bean floating in it, the cheapskate assholes.",
     "The gerbil's back. His manager says eleven, plus a forty-dollar fee for breathing the showroom air, which is some shady shit.",
     "Dale says ten. The gerbil goes, ooh, let me talk to my manager's manager.",
     "That one's a turtle. He takes ninety minutes to cross the showroom, then laughs at Dale's credit score till he coughs up lettuce, the wrinkly prick.",
     "Dale says, fuck it, take me to the top guy.",
     "The gerbil leads him down a hallway behind the showroom. It's six miles long, and halfway down it starts snowing.",
     "At the end, in a leather chair, sits the big boss: the inflatable tube man from the parking lot, perfectly still, dead-eyed as hell.",
     "He says he flails out there all day so he doesn't have to feel anything. Dale says, damn, buddy. Same.",
     "They split a bottle of whiskey, and the tube man cries so hard he deflates, the poor floppy dumbass.",
     "Dale blows him back up with a leaf blower, and he signs off on nine grand, on a napkin, in crayon.",
     "Back in the showroom, the gerbil says, great, now let's talk rustproofing, you big dumb sucker.",
     "Six more hours of paperwork. Dale signs his name so many times his hand quits and walks the hell out.",
     "They hand him the keys. It's his own old truck, the one he traded in, washed, with a bow on it, the sneaky shitheads.",
     "Dale drives off the lot, and at the first red light the whole goddamn transmission falls out.",
     "So he leaves it in the intersection and walks back across the street, toward the tube man waving out front."]

SHOTS = [(0, "lot"), (1, "gerbil"), (2, "offer"), (3, "coffee"), (4, "fee"), (5, "ten"), (6, "turtle"), (7, "topguy"),
         (8, "hallway"), (9, "boss"), (10, "same"), (11, "whiskey"), (12, "blower"), (13, "rustproof"), (14, "paperwork"),
         (15, "keys"), (16, "transmission"), (17, "walkback")]

SFX = {"lot": [(0.1, "whoosh", 0.3), (0.75, "buzz", 0.3)], "gerbil": [(0.3, "ding", 0.3)],
       "offer": [(0.1, "cha", 0.4), (0.75, "whoosh", 0.5)], "coffee": [(0.15, "ring", 0.3), (0.6, "picfall", 0.3)],
       "fee": [(0.2, "ding", 0.3), (0.5, "cha", 0.4), (0.8, "buzz", 0.3)], "ten": [(0.1, "cha", 0.3), (0.8, "whoosh", 0.5)],
       "turtle": [(0.2, "grind", 0.25), (0.6, "burp", 0.5), (0.75, "burp", 0.5)], "topguy": [(0.3, "crash", 0.4)],
       "hallway": [(0.15, "whoosh", 0.3), (0.6, "whoosh", 0.4)], "boss": [(0.3, "ding", 0.3), (0.7, "buzz", 0.3)],
       "same": [(0.8, "sob", 0.2)], "whiskey": [(0.15, "cha", 0.3), (0.45, "sob", 0.5), (0.7, "whoosh", 0.4)],
       "blower": [(0.05, "grind", 0.6), (0.7, "ding", 0.4)], "rustproof": [(0.3, "cha", 0.3)],
       "paperwork": [(0.2, "picfall", 0.4), (0.7, "whoosh", 0.3)], "keys": [(0.1, "ring", 0.3), (0.45, "ding", 0.4), (0.8, "buzz", 0.3)],
       "transmission": [(0.3, "horn", 0.3), (0.62, "crash", 0.6), (0.68, "grind", 0.4)], "walkback": [(0.2, "horn", 0.3), (0.6, "whoosh", 0.3)]}

GOLD = (0.95, 0.75, 0.15); RED = (0.85, 0.12, 0.1); BLUE = (0.15, 0.35, 0.75); NAVY = (0.1, 0.15, 0.35)
STEEL = (0.65, 0.67, 0.7); TILE = (0.92, 0.92, 0.9); GERB = (0.85, 0.65, 0.4); TURT = (0.3, 0.55, 0.25)
SHELL = (0.45, 0.35, 0.2); TUBE = (0.98, 0.45, 0.1); LEATHER = (0.35, 0.18, 0.1); WHISKEY = (0.75, 0.45, 0.1)
TRUCK = (0.45, 0.55, 0.35); LETTUCE = (0.5, 0.85, 0.3); TEAR = (0.3, 0.65, 1.0); PAPER = (0.97, 0.97, 0.94)


def build(name, N):
    import bpy
    from kit import (reset, person, cam_key, shake, arms, walk, expr, talk, face, appear_at, hide_from, K, box, ball,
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

    def cap(body, size, col, loc=None, slot=0):
        w = empty("cap", None, (0, 0, 0))
        t = text(body, 1.0, col, (0, 0, 0), w, rot=(0, 0, 0), extrude=0.05)
        text(body, 1.0, BLACK, (0.06, -0.06, -0.04), t, rot=(0, 0, 0), extrude=0.05)
        lines = body.split("\n")
        caps.append((w, t, max(len(l) for l in lines), size, 0.58 - slot * 0.32))
        return t

    def finalize_caps():
        import bpy as _b
        sc = _b.context.scene; cam = sc.camera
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

    def drops(parent, loc, f0, f1, s=1.0, n=3, spread=0.1):
        for side in (-1, 1):
            for k in range(n):
                t = box((0.06 * s, 0.06 * s, 0.09 * s), TEAR, (loc[0] + side * spread * s, loc[1], loc[2]), parent)
                for fr in range(f0, f1, 12):
                    ph = fr + k * 4
                    K(t, "location", ph, (loc[0] + side * spread * s, loc[1] - 0.02, loc[2]), "LINEAR")
                    K(t, "location", ph + 11, (loc[0] + side * (spread + 0.25) * s, loc[1] - 0.1, loc[2] - 0.7 * s), "LINEAR")

    def dale(loc=(0, 0, 0), rot=0, tears=False):
        D = person("dale", tears=tears)
        D["root"].location = loc; face(D, rot)
        return D

    def showroom():
        reset((0.92, 0.94, 0.96))
        plane((40, 40), TILE)
        for x in range(-20, 21, 2):
            for y in range(-20, 21, 2):
                if (x + y) % 4 == 0: box((2, 2, 0.01), (0.84, 0.84, 0.82), (x + 1, y + 1, 0.005))
        box((40, 0.3, 8), (0.8, 0.88, 0.95), (0, 7, 4))
        for x in range(-12, 13, 3): box((0.12, 0.2, 8), STEEL, (x, 6.85, 4))
        for i, x in enumerate(range(-9, 10, 3)):
            box((1.2, 0.05, 0.5), [RED, GOLD, BLUE][i % 3], (x, 6.6, 5.6), rot=(0, 0, R(0)))
        sign("SALE! SALE! SALE!", (0, 6.6, 4.4), size=(6.5, 0.1, 0.9), color=RED, tcol=GOLD, tsize=0.55)
        car((-5.5, 4.0, 0), rot=30, color=(0.9, 0.85, 0.2))

    def desk(loc=(0, 1.5, 0)):
        g = empty("desk", None, loc)
        box((2.4, 1.1, 0.08), (0.55, 0.38, 0.22), (0, 0, 1.0), g)
        box((2.3, 0.05, 0.95), (0.45, 0.3, 0.18), (0, -0.5, 0.5), g)
        for x in (-1.1, 1.1): box((0.08, 1.0, 0.95), (0.45, 0.3, 0.18), (x, 0, 0.5), g)
        box((0.6, 0.4, 0.02), PAPER, (-0.6, 0.1, 1.05), g)
        return g

    def gerbil(loc, s=1.0, rot=0):
        g = empty("gerbil", None, loc); g.scale = (s, s, s); g.rotation_euler = (0, 0, R(rot))
        body = empty("gb", g, (0, 0, 0))
        ball((0.5, 0.45, 0.6), GERB, (0, 0, 0.35), body, sub=2)
        box((0.54, 0.46, 0.4), NAVY, (0, 0.0, 0.33), body)  # sport coat
        box((0.2, 0.05, 0.3), WHITE, (0, -0.22, 0.38), body)
        box((0.05, 0.04, 0.24), RED, (0, -0.25, 0.37), body)
        hd = empty("gh", body, (0, -0.05, 0.75))
        ball((0.42, 0.4, 0.36), GERB, (0, 0, 0), hd, sub=2)
        ball((0.18, 0.2, 0.14), (0.95, 0.85, 0.7), (0, -0.2, -0.05), hd)
        box((0.06, 0.04, 0.04), (0.9, 0.5, 0.5), (0, -0.3, -0.02), hd)
        for x in (-0.13, 0.13):
            ball((0.14, 0.05, 0.14), (0.95, 0.65, 0.6), (x * 1.3, 0.0, 0.2), hd)
            box((0.05, 0.03, 0.07), BLACK, (x * 0.7, -0.19, 0.06), hd)
        for x in (-0.1, 0.1): box((0.15, 0.01, 0.01), BLACK, (x * 1.6, -0.27, -0.05), hd)
        Fc = facebits(hd, (0, -0.2, -0.06), s=0.5, mouth_w=0.2, eye_h=0.0001)
        tail = cyl(0.03, 0.4, GERB, (0, 0.3, 0.15), body, rot=(R(70), 0, 0), verts=6)
        return dict(root=g, body=body, head=hd, face=Fc)

    def sweat(parent, loc, f0, f1, n=4):
        for k in range(n):
            d = ball((0.05, 0.05, 0.07), (0.5, 0.75, 1.0), loc, parent)
            x = loc[0] + (k - n / 2) * 0.06
            for fr in range(f0 + k * 5, f1, 18):
                K(d, "location", fr, (x, loc[1], loc[2]), "LINEAR"); K(d, "location", fr + 17, (x * 1.5, loc[1], loc[2] - 0.5), "LINEAR")

    def turtle(loc, s=1.0, rot=0):
        g = empty("turtle", None, loc); g.scale = (s, s, s); g.rotation_euler = (0, 0, R(rot))
        ball((1.0, 1.2, 0.6), SHELL, (0, 0, 0.35), g, sub=2)
        for i in range(5): box((0.3, 0.3, 0.05), (0.35, 0.27, 0.15), (-0.25 + (i % 3) * 0.25, -0.2 + (i // 3) * 0.4, 0.64), g)
        hd = empty("th", g, (0, -0.65, 0.45))
        ball((0.35, 0.4, 0.32), TURT, (0, 0, 0), hd, sub=2)
        for x in (-0.08, 0.08):
            box((0.07, 0.03, 0.03), BLACK, (x, -0.2, 0.06), hd)
            box((0.09, 0.03, 0.04), TURT, (x, -0.19, 0.09), hd)
        box((0.16, 0.08, 0.06), (0.7, 0.75, 0.9), (0, -0.16, 0.08), hd)  # reading glasses bridge
        Fc = facebits(hd, (0, -0.2, -0.02), s=0.6, mouth_w=0.25, eye_h=0.0001)
        box((0.12, 0.04, 0.3), RED, (0, -0.55, 0.2), g)  # tie
        legs = []
        for x in (-0.42, 0.42):
            for y in (-0.35, 0.35):
                lg = empty("tl", g, (x, y, 0.2)); box((0.2, 0.2, 0.3), TURT, (0, 0, -0.1), lg); legs.append(lg)
        return dict(root=g, head=hd, face=Fc, legs=legs)

    def tube_man(loc, s=1.0, rot=0, sitting=False):
        g = empty("tube", None, loc); g.scale = (s, s, s); g.rotation_euler = (0, 0, R(rot))
        segs = []
        par = g
        for i in range(5):
            sg = empty("ts", par, (0, 0, 0 if i == 0 else 0.55))
            cyl(0.28, 0.6, TUBE, (0, 0, 0.3), sg, verts=12)
            if i == 2:
                for x in (-0.1, 0.1): box((0.05, 0.03, 0.12), (0.6, 0.2, 0.05), (x, -0.29, 0.3), sg)
            segs.append(sg); par = sg
        top = segs[-1]
        hd = empty("th", top, (0, 0, 0.6))
        cyl(0.3, 0.4, TUBE, (0, 0, 0.15), hd, verts=12)
        for k in range(7): cone(0.06, 0.0, 0.35, (0.1, 0.3, 0.95), (-0.2 + k * 0.07, 0, 0.45), hd, rot=(0, R(-30 + k * 10), 0))
        eyes = []
        for x in (-0.11, 0.11):
            box((0.16, 0.03, 0.16), WHITE, (x, -0.3, 0.2), hd); eyes.append(box((0.06, 0.04, 0.06), BLACK, (x, -0.32, 0.2), hd))
        Fc = facebits(hd, (0, -0.31, 0.03), s=0.9, mouth_w=0.28)
        armsL = []
        for sx in (-1, 1):
            a = empty("tarm", segs[3], (sx * 0.26, 0, 0.45))
            cyl(0.1, 0.9, TUBE, (sx * 0.45, 0, 0), a, rot=(0, R(90), 0), verts=8)
            ball((0.2, 0.2, 0.2), TUBE, (sx * 0.92, 0, 0), a)
            armsL.append((sx, a))
        return dict(root=g, segs=segs, head=hd, face=Fc, arms=armsL)

    def flail(T, f0, f1, amp=1.0, seed=0, rate=5):
        rnd = random.Random(seed)
        for fr in range(f0, f1, rate):
            for i, sg in enumerate(T["segs"]):
                if i == 0: continue
                K(sg, "rotation_euler", fr, (R(rnd.uniform(-12, 12) * amp), R(rnd.uniform(-22, 22) * amp), 0))
            for sx, a in T["arms"]:
                K(a, "rotation_euler", fr, (0, R(sx * rnd.uniform(-70, 40) * amp), 0))

    def leather_chair(loc, rot=0):
        g = empty("lchair", None, loc); g.rotation_euler = (0, 0, R(rot))
        box((1.8, 1.4, 0.6), LEATHER, (0, 0, 0.3), g); box((1.8, 0.4, 2.2), LEATHER, (0, 0.55, 1.1), g)
        for x in (-0.8, 0.8): box((0.3, 1.4, 0.9), LEATHER, (x, 0, 0.6), g)
        for x in (-0.6, 0, 0.6):
            for z in (0.8, 1.4, 1.9): ball((0.08, 0.04, 0.08), (0.2, 0.1, 0.05), (x, 0.34, z), g)
        return g

    def pickup(loc=(0, 0, 0), rot=0, color=TRUCK, bow=False, sparkle=None):
        g = empty("pickup", None, loc); g.rotation_euler = (0, 0, R(rot))
        body = empty("pbody", g, (0, 0, 0))
        box((1.9, 4.6, 0.75), color, (0, 0, 0.8), body)
        box((1.8, 1.6, 0.8), color, (0, -0.4, 1.55), body)
        box((1.82, 1.2, 0.5), (0.5, 0.7, 0.85), (0, -0.4, 1.6), body)
        box((1.7, 1.9, 0.3), (0.25, 0.25, 0.25), (0, 1.25, 1.1), body)
        box((0.9, 0.3, 0.3), (0.6, 0.4, 0.25), (0.55, 1.6, 1.0), body)  # rust patch
        box((1.9, 0.1, 0.2), STEEL, (0, -2.32, 0.6), body)
        for x in (-0.95, 0.95):
            for y in (-1.5, 1.5): cyl(0.4, 0.3, BLACK, (x, y, 0.4), g, rot=(0, R(90), 0), verts=12)
        if bow:
            bw = empty("bow", body, (0, -1.4, 1.25))
            for sx in (-1, 1): ball((0.45, 0.2, 0.3), RED, (sx * 0.3, 0, 0.1), bw, rot=(0, R(sx * 20), 0))
            ball((0.2, 0.2, 0.2), RED, (0, 0, 0.1), bw)
            box((0.15, 4.6, 0.02), RED, (0, 1.4, -0.07), bw); box((1.92, 0.15, 0.02), RED, (0, 0, -0.07), bw)
        return dict(root=g, body=body)

    def street():
        reset((0.98, 0.82, 0.6)); plane((120, 120), (0.55, 0.62, 0.42))
        plane((12, 120), (0.28, 0.28, 0.3), (0, 0, 0.01)); plane((120, 12), (0.28, 0.28, 0.3), (0, 0, 0.012))
        for y in range(-50, 51, 4):
            if abs(y) > 7: box((0.15, 2, 0.01), (0.95, 0.8, 0.1), (0, y, 0.02))
        for i in range(8): box((0.5, 3, 0.01), WHITE, (-4.5 + i * 1.3, -7.5, 0.02))

    def stoplight(loc, red_from=None):
        g = empty("light", None, loc)
        cyl(0.1, 4.5, (0.2, 0.2, 0.2), (0, 0, 2.25), g)
        box((0.5, 0.4, 1.4), (0.12, 0.12, 0.12), (0, 0, 4.6), g)
        rd = ball((0.3, 0.1, 0.3), (0.3, 0.05, 0.05), (0, -0.21, 5.0), g)
        lit = ball((0.32, 0.11, 0.32), (1.0, 0.1, 0.05), (0, -0.22, 5.0), g)
        ball((0.3, 0.1, 0.3), (0.3, 0.3, 0.05), (0, -0.21, 4.6), g); ball((0.3, 0.1, 0.3), (0.05, 0.3, 0.1), (0, -0.21, 4.2), g)
        if red_from: appear_at(lit, red_from, pop=False)
        return g

    def lot_set():
        reset((0.98, 0.82, 0.6)); outdoor(ground=(0.55, 0.62, 0.42))
        g = empty("dealer", None, (0, 12, 0))
        box((18, 6, 6), (0.92, 0.94, 0.96), (0, 3, 3), g)
        box((12, 0.2, 4), (0.55, 0.78, 0.92), (0, -0.05, 2.2), g)
        box((18.4, 6.4, 0.5), RED, (0, 3, 6.1), g)
        text("DOUBLE D MOTORS", 1.0, WHITE, (0, -0.3, 5.2), g)
        sign("CHATTANOOGA, TN", (7.5, 4.0, 1.9), size=(3.0, 0.12, 0.8), color=(0.1, 0.4, 0.2), tsize=0.38)
        cyl(0.08, 1.6, (0.5, 0.5, 0.5), (7.5, 4.05, 0.75))
        rnd = random.Random(2)
        for i in range(5):
            car((-7 + i * 3.2, 5.5, 0), rot=0, color=rnd.choice([(0.8, 0.1, 0.1), (0.2, 0.4, 0.8), (0.9, 0.9, 0.9), (0.15, 0.15, 0.15)]))
        for x in range(-9, 10, 2):
            for k in range(3): box((0.4, 0.02, 0.4), [RED, GOLD, BLUE][(x + k) % 3], (x + k * 0.6, 9.0, 6.6 - k * 0.15), rot=(0, R(45), 0))

    # ------------------------------------------------------------ shots
    if name == "lot":
        lot_set()
        T = tube_man((4.5, 7.5, 0), s=1.1); flail(T, 1, N, seed=1)
        D = dale((0, 0, 0), 180)
        walk(D, 1, f(0.9), (-1.5, -3.0, 0), (0.5, 8.0, 0))
        K(D["root"], "rotation_euler", 1, (0, 0, R(170)))
        t1 = cap("CHATTANOOGA", 0.5, GOLD); appear_at(t1, f(0.1)); hide_from(t1, f(0.4))
        t2 = cap("ONE USED PICKUP", 0.4, WHITE); appear_at(t2, f(0.42)); hide_from(t2, f(0.68))
        t3 = cap("FIRST GODDAMN\nMISTAKE", 0.4, RED); appear_at(t3, f(0.7))
        cam_key(c, 1, (2.0, -9.0, 2.6), (0.5, 4, 2.6), lens=26); cam_key(c, N, (1.2, -4.5, 2.4), (0.5, 7, 2.8), lens=27)

    elif name == "gerbil":
        showroom(); desk()
        Gb = gerbil((0.3, 1.4, 1.04), s=1.3)
        sweat(Gb["head"], (0, -0.18, 0.15), f(0.5), N)
        sweat(Gb["body"], (0, -0.27, 0.35), f(0.6), N, n=3)
        D = dale((-1.0, -0.2, 0), 30)
        t1 = cap("A GERBIL", 0.5, GERB); appear_at(t1, f(0.08)); hide_from(t1, f(0.3))
        t2 = cap("IN A SPORT COAT", 0.4, WHITE); appear_at(t2, f(0.32)); hide_from(t2, f(0.62))
        t3 = cap("TINY-ASS TIE", 0.5, RED); appear_at(t3, f(0.7))
        cam_key(c, 1, (0.3, -3.6, 2.2), (0.2, 1.4, 1.5), lens=26)
        cam_key(c, f(0.6), (0.3, -1.4, 1.9), (0.3, 1.4, 1.6), lens=28)
        cam_key(c, f(0.68), (0.3, -0.9, 1.85), (0.3, 1.4, 1.6), lens=30, kind="CONSTANT"); cam_key(c, N, (0.3, -0.75, 1.85), (0.3, 1.4, 1.6), lens=31)

    elif name == "offer":
        showroom(); desk()
        Gb = gerbil((0.3, 1.4, 1.04), s=1.3)
        D = dale((-0.9, -0.1, 0), 20)
        talk(D, f(0.02), f(0.2)); arms(D, f(0.05), r=(70, -10)); arms(D, f(0.25), r=(10, 10))
        ftalk(Gb["face"], f(0.3), f(0.62), rate=3)
        K(Gb["root"], "location", f(0.7), (0.3, 1.4, 1.04)); K(Gb["root"], "location", f(0.74), (0.8, 1.4, 1.04))
        K(Gb["root"], "rotation_euler", f(0.7), (0, 0, 0)); K(Gb["root"], "rotation_euler", f(0.72), (0, 0, R(-90)))
        K(Gb["root"], "location", f(0.85), (6.0, 2.6, 0.0), "LINEAR")
        for k, fr in enumerate(range(f(0.74), f(0.85), 2)): K(Gb["body"], "location", fr, (0, 0, 0.08 if k % 2 else 0), "CONSTANT")
        t1 = cap("$9,000", 0.55, (0.4, 0.85, 0.4)); appear_at(t1, f(0.05)); hide_from(t1, f(0.28))
        t2 = cap("OOH, LET ME TALK\nTO MY MANAGER", 0.32, WHITE); appear_at(t2, f(0.3)); hide_from(t2, f(0.7))
        t3 = cap("*SCURRY*", 0.45, GOLD); appear_at(t3, f(0.74))
        cam_key(c, 1, (-0.2, -3.0, 2.2), (0, 1.2, 1.5), lens=26); cam_key(c, N, (0.4, -3.4, 2.2), (0.8, 1.2, 1.4), lens=25)

    elif name == "coffee":
        showroom(); desk()
        D = dale((-0.4, 0.4, 0), 10)
        clock = empty("clock", None, (2.0, 6.5, 3.4)); cyl(0.6, 0.1, WHITE, (0, 0, 0), clock, rot=(R(90), 0, 0), verts=16)
        hand = empty("hand", clock, (0, -0.07, 0)); box((0.05, 0.02, 0.5), BLACK, (0, 0, 0.22), hand)
        K(hand, "rotation_euler", 1, (0, 0, 0), "LINEAR"); K(hand, "rotation_euler", f(0.3), (0, R(720), 0), "LINEAR")
        cup = empty("cup", D["hands"][1], (0, -0.18, 0.05)); cup.rotation_euler = (R(70), 0, 0)
        cyl(0.13, 0.25, WHITE, (0, 0, 0), cup, verts=12); cyl(0.115, 0.01, (0.85, 0.85, 0.75), (0, 0, 0.11), cup, verts=12)
        bean = ball((0.04, 0.03, 0.02), (0.35, 0.2, 0.1), (0.02, 0, 0.12), cup)
        arms(D, 1, r=(70, 0))
        expr(D, f(0.4), eyes="closed")
        t1 = cap("40 MINUTES", 0.5, WHITE); appear_at(t1, f(0.02)); hide_from(t1, f(0.25))
        t2 = cap("HOT WATER\n+ ONE BEAN", 0.4, (0.85, 0.6, 0.35)); appear_at(t2, f(0.3)); hide_from(t2, f(0.62))
        t3 = cap("CHEAPSKATE\nASSHOLES", 0.42, RED); appear_at(t3, f(0.66))
        cam_key(c, 1, (0.4, -3.0, 2.4), (0.4, 2.0, 2.4), lens=26)
        cam_key(c, f(0.28), (0.4, -1.9, 2.4), (0.15, -0.4, 1.4), lens=28, kind="CONSTANT")
        cam_key(c, N, (0.35, -1.7, 2.35), (0.15, -0.4, 1.4), lens=30)

    elif name == "fee":
        showroom(); desk()
        Gb = gerbil((0.3, 1.4, 1.04), s=1.3)
        K(Gb["root"], "location", 1, (3.0, 1.4, 1.04)); K(Gb["root"], "location", f(0.12), (0.3, 1.4, 1.04))
        ftalk(Gb["face"], f(0.15), f(0.95), rate=3)
        D = dale((-0.9, -0.1, 0), 20)
        expr(D, f(0.5), eyes="wide")
        air = sign("AIR FEE\n$40", (1.4, 1.6, 1.6), size=(0.9, 0.04, 0.7), color=WHITE, tcol=RED, tsize=0.2)
        appear_at(air, f(0.5))
        t1 = cap("$11,000", 0.55, (0.4, 0.85, 0.4)); appear_at(t1, f(0.2)); hide_from(t1, f(0.45))
        t2 = cap("+ $40 TO BREATHE", 0.38, GOLD); appear_at(t2, f(0.47)); hide_from(t2, f(0.72))
        t3 = cap("SHADY SHIT", 0.55, RED); appear_at(t3, f(0.76))
        cam_key(c, 1, (-0.2, -3.0, 2.2), (0.2, 1.2, 1.5), lens=26); cam_key(c, N, (0.2, -2.4, 2.1), (0.5, 1.4, 1.5), lens=27)

    elif name == "ten":
        showroom(); desk()
        Gb = gerbil((0.3, 1.4, 1.04), s=1.3)
        D = dale((-0.9, -0.1, 0), 20)
        talk(D, f(0.02), f(0.15)); arms(D, f(0.03), r=(80, -10)); arms(D, f(0.2), r=(10, 10))
        ftalk(Gb["face"], f(0.3), f(0.75), rate=3)
        K(Gb["root"], "location", f(0.8), (0.3, 1.4, 1.04)); K(Gb["root"], "rotation_euler", f(0.8), (0, 0, 0))
        K(Gb["root"], "rotation_euler", f(0.82), (0, 0, R(-90))); K(Gb["root"], "location", f(0.95), (6.0, 2.6, 0.0), "LINEAR")
        expr(D, f(0.6), eyes="closed")
        t1 = cap("TEN.", 0.6, (0.4, 0.85, 0.4)); appear_at(t1, f(0.03)); hide_from(t1, f(0.25))
        t2 = cap("MY MANAGER'S\nMANAGER", 0.4, WHITE); appear_at(t2, f(0.45))
        cam_key(c, 1, (0.6, -2.6, 2.0), (0.2, 1.2, 1.6), lens=27); cam_key(c, N, (0.6, -3.2, 2.1), (0.6, 1.2, 1.5), lens=26)

    elif name == "turtle":
        showroom(); desk()
        D = dale((-0.9, -0.1, 0), 20)
        Tt = turtle((5.0, 2.0, 0), s=1.3, rot=90)
        K(Tt["root"], "location", 1, (5.0, 2.0, 0), "LINEAR"); K(Tt["root"], "location", f(0.33), (1.3, 0.2, 0), "LINEAR")
        for k, fr in enumerate(range(1, f(0.33), 10)):
            for i, lg in enumerate(Tt["legs"]): K(lg, "rotation_euler", fr, (R(20 if (k + i) % 2 else -20), 0, 0))
        K(Tt["root"], "rotation_euler", f(0.34), (0, 0, R(90))); K(Tt["root"], "rotation_euler", f(0.38), (0, 0, R(30)))
        for k, fr in enumerate(range(f(0.45), f(0.75), 4)):
            K(Tt["root"], "rotation_euler", fr, (R(6 if k % 2 else -6), 0, R(30)))
        ftalk(Tt["face"], f(0.45), f(0.75), rate=3)
        rnd = random.Random(5)
        for i in range(12):
            le = box((0.18, 0.02, 0.14), LETTUCE, (1.0, -0.4, 0.75)); a = f(rnd.uniform(0.6, 0.78)); appear_at(le, a, pop=False)
            K(le, "location", a, (1.0, -0.3, 0.75)); K(le, "location", a + 14, (1.0 + rnd.uniform(-1.4, 0.4), -0.6 - rnd.uniform(0, 1.2), 0.05))
            K(le, "rotation_euler", a + 14, (rnd.uniform(0, 3), rnd.uniform(0, 3), 0))
        cs = sign("CREDIT SCORE\n412", (0.5, 2.5, 2.6), size=(2.2, 0.06, 1.1), color=(0.1, 0.1, 0.12), tcol=RED, tsize=0.36)
        appear_at(cs, f(0.42))
        expr(D, f(0.45), eyes="wide")
        t1 = cap("A TURTLE", 0.5, TURT); appear_at(t1, f(0.03)); hide_from(t1, f(0.18))
        t2 = cap("90 MINUTES", 0.5, WHITE); appear_at(t2, f(0.2)); hide_from(t2, f(0.4))
        t3 = cap("WRINKLY PRICK", 0.45, RED); appear_at(t3, f(0.8))
        cam_key(c, 1, (1.5, -4.2, 2.4), (2.5, 1.0, 1.0), lens=26); cam_key(c, f(0.35), (0.6, -3.6, 2.2), (0.6, 0.8, 1.2), lens=26)
        cam_key(c, N, (0.6, -4.2, 2.4), (0.5, 0.8, 1.3), lens=25)

    elif name == "topguy":
        showroom(); desk()
        Gb = gerbil((0.6, 1.4, 1.04), s=1.3)
        D = dale((-0.4, 0.0, 0), 10)
        talk(D, f(0.05), f(0.9)); arms(D, f(0.1), r=(80, -10)); arms(D, f(0.3), r=(40, 0)); arms(D, f(0.32), l=(80, 10))
        K(D["torso"], "rotation_euler", f(0.3), (0, 0, 0)); K(D["torso"], "rotation_euler", f(0.34), (R(-8), 0, 0))
        expr(D, f(0.05), eyes="wide")
        shk(f(0.3), f(0.4), amp=0.05)
        t1 = cap("FUCK IT.", 0.6, RED); appear_at(t1, f(0.05)); hide_from(t1, f(0.38))
        t2 = cap("TAKE ME TO\nTHE TOP GUY", 0.45, WHITE); appear_at(t2, f(0.4))
        cam_key(c, 1, (-0.3, -2.2, 2.2), (-0.4, 0.0, 2.1), lens=27); cam_key(c, N, (-0.3, -1.6, 2.2), (-0.4, 0.0, 2.15), lens=29)

    elif name == "hallway":
        reset((0.95, 0.95, 0.97))
        plane((6, 300), (0.75, 0.68, 0.55))
        for sx in (-1, 1): box((0.3, 300, 4), (0.88, 0.85, 0.78), (sx * 2.2, 140, 2))
        box((4.6, 300, 0.2), (0.95, 0.95, 0.93), (0, 140, 4))
        for y in range(0, 300, 6): box((1.0, 0.6, 0.05), (1.0, 1.0, 0.85), (0, y, 3.88))
        for y in range(4, 300, 12): sign("EXIT?" if y % 24 else "OFFICE >", (2.05, y, 2.6), size=(0.1, 1.2, 0.4), color=(0.1, 0.4, 0.2), tsize=0.2, rot=(0, 0, R(90)))
        D = dale((0, 0, 0), 180); Gb = gerbil((0.8, 0, 0), s=1.0, rot=180)
        walk(D, 1, N, (-0.3, 0, 0), (-0.3, 22, 0)); K(Gb["root"], "location", 1, (0.7, 1.5, 0), "LINEAR"); K(Gb["root"], "location", N, (0.7, 23.5, 0), "LINEAR")
        rnd = random.Random(4)
        snow = empty("snow", None, (0, 0, 0)); appear_at(snow, f(0.55), pop=False)
        for i in range(140):
            x = rnd.uniform(-2, 2); y = rnd.uniform(8, 32); z0 = rnd.uniform(0, 4)
            fl = box((0.06, 0.06, 0.06), WHITE, (x, y, z0), snow)
            K(fl, "location", f(0.55), (x, y, 4.0 - z0 * 0.3), "LINEAR"); K(fl, "location", N, (x + 0.3, y, max(0.02, 2.5 - z0)), "LINEAR")
        drift = box((4.2, 30, 0.3), WHITE, (0, 26, -0.2)); K(drift, "location", f(0.55), (0, 26, -0.2)); K(drift, "location", N, (0, 26, 0.05))
        t1 = cap("SIX MILES LONG", 0.42, WHITE); appear_at(t1, f(0.2)); hide_from(t1, f(0.52))
        t2 = cap("...IT'S SNOWING", 0.45, (0.7, 0.85, 1.0)); appear_at(t2, f(0.6))
        cam_key(c, 1, (0.6, -4.0, 2.4), (0, 8, 1.6), lens=26, kind="LINEAR"); cam_key(c, N, (0.6, 18.0, 2.4), (0, 30, 1.6), lens=26, kind="LINEAR")

    elif name == "boss":
        reset((0.3, 0.22, 0.18))
        plane((30, 30), (0.4, 0.12, 0.12))
        box((30, 0.3, 8), (0.45, 0.3, 0.2), (0, 4, 4))
        for x in (-3, 3): box((1.2, 0.1, 1.6), GOLD, (x, 3.8, 3.2))
        sign("THE BIG BOSS", (0, 3.8, 5.3), size=(3.6, 0.08, 0.6), color=(0.15, 0.1, 0.05), tcol=GOLD, tsize=0.35)
        ch = leather_chair((0, 1.8, 0))
        T = tube_man((0, 1.6, 0.6), s=0.8)
        for sx, a in T["arms"]: a.rotation_euler = (0, R(sx * 70), 0)
        D = dale((-1.4, -0.8, 0), -20); Gb = gerbil((1.5, -0.6, 0), s=1.0, rot=20)
        expr(D, f(0.5), eyes="wide")
        t1 = cap("THE BIG BOSS", 0.45, GOLD); appear_at(t1, f(0.05)); hide_from(t1, f(0.3))
        t2 = cap("THE TUBE MAN", 0.45, TUBE); appear_at(t2, f(0.32)); hide_from(t2, f(0.6))
        t3 = cap("DEAD-EYED\nAS HELL", 0.45, RED); appear_at(t3, f(0.7))
        cam_key(c, 1, (0.0, -6.0, 2.4), (0, 1.6, 2.2), lens=26)
        cam_key(c, f(0.62), (0.0, -2.5, 3.0), (0, 1.6, 3.2), lens=28)
        cam_key(c, f(0.66), (0.0, -0.3, 3.45), (0, 1.6, 3.45), lens=30, kind="CONSTANT"); cam_key(c, N, (0.0, -0.1, 3.45), (0, 1.6, 3.45), lens=31)

    elif name == "same":
        reset((0.3, 0.22, 0.18))
        plane((30, 30), (0.4, 0.12, 0.12)); box((30, 0.3, 8), (0.45, 0.3, 0.2), (0, 4, 4))
        ch = leather_chair((0.6, 1.8, 0))
        T = tube_man((0.6, 1.6, 0.6), s=0.8)
        for sx, a in T["arms"]: a.rotation_euler = (0, R(sx * 70), 0)
        ftalk(T["face"], f(0.02), f(0.62), rate=4)
        D = dale((-1.2, 0.3, 0), -30)
        talk(D, f(0.7), f(0.95))
        arms(D, f(0.85), l=(60, 30))
        t1 = cap("I FLAIL SO I DON'T\nHAVE TO FEEL", 0.3, WHITE); appear_at(t1, f(0.08)); hide_from(t1, f(0.62))
        t2 = cap("DAMN, BUDDY.", 0.45, GOLD); appear_at(t2, f(0.66)); hide_from(t2, f(0.85))
        t3 = cap("SAME.", 0.6, WHITE); appear_at(t3, f(0.87))
        cam_key(c, 1, (1.4, -2.6, 3.0), (0.4, 1.6, 2.9), lens=26)
        cam_key(c, f(0.64), (0.6, -2.0, 2.4), (-1.0, 0.3, 2.2), lens=28, kind="CONSTANT"); cam_key(c, N, (0.4, -1.6, 2.35), (-1.1, 0.3, 2.2), lens=29)

    elif name == "whiskey":
        reset((0.3, 0.22, 0.18))
        plane((30, 30), (0.4, 0.12, 0.12)); box((30, 0.3, 8), (0.45, 0.3, 0.2), (0, 4, 4))
        ch = leather_chair((0.6, 1.8, 0))
        T = tube_man((0.6, 1.6, 0.6), s=0.8)
        for sx, a in T["arms"]: a.rotation_euler = (0, R(sx * 70), 0)
        D = dale((-1.2, 0.3, 0), -30)
        bt = empty("bottle", None, (-0.2, 0.5, 0)); box((0.8, 0.8, 0.9), (0.45, 0.3, 0.18), (0, 0, 0.45), bt)
        cyl(0.12, 0.45, WHISKEY, (0, 0, 1.12), bt, verts=10); cyl(0.05, 0.2, WHISKEY, (0, 0, 1.45), bt, verts=8)
        box((0.18, 0.02, 0.15), (0.95, 0.9, 0.75), (0, -0.12, 1.1), bt)
        drops(T["head"], (0, -0.33, 0.25), f(0.35), N, s=1.3, spread=0.1)
        for i, sg in enumerate(T["segs"]):
            K(sg, "scale", f(0.45), (1, 1, 1)); K(sg, "scale", f(0.7), (1.25, 1.25, 0.45))
            K(sg, "rotation_euler", f(0.45), (0, 0, 0)); K(sg, "rotation_euler", f(0.7), (R(18 if i else 0), R(10 * (i % 2)), 0))
        for sx, a in T["arms"]: K(a, "rotation_euler", f(0.45), (0, R(sx * 70), 0)); K(a, "rotation_euler", f(0.7), (0, R(sx * -60), 0))
        arms(D, f(0.1), r=(70, -20))
        expr(D, f(0.55), eyes="wide")
        t1 = cap("WHISKEY", 0.5, WHISKEY); appear_at(t1, f(0.05)); hide_from(t1, f(0.35))
        t2 = cap("*PFFFFFT*", 0.5, WHITE); appear_at(t2, f(0.48)); hide_from(t2, f(0.72))
        t3 = cap("POOR FLOPPY\nDUMBASS", 0.42, RED); appear_at(t3, f(0.75))
        cam_key(c, 1, (0.0, -3.8, 2.6), (0.0, 1.2, 2.0), lens=26); cam_key(c, N, (0.0, -3.4, 2.2), (0.2, 1.2, 1.5), lens=26)

    elif name == "blower":
        reset((0.3, 0.22, 0.18))
        plane((30, 30), (0.4, 0.12, 0.12)); box((30, 0.3, 8), (0.45, 0.3, 0.2), (0, 4, 4))
        ch = leather_chair((0.6, 1.8, 0))
        T = tube_man((0.6, 1.6, 0.6), s=0.8)
        for i, sg in enumerate(T["segs"]):
            K(sg, "scale", 1, (1.25, 1.25, 0.45)); K(sg, "scale", f(0.3), (1, 1, 1))
            K(sg, "rotation_euler", 1, (R(18 if i else 0), 0, 0)); K(sg, "rotation_euler", f(0.3), (0, 0, 0))
        flail(T, f(0.32), f(0.5), seed=3, amp=0.8)
        D = dale((-1.2, 0.1, 0), -45)
        lb = empty("blower", D["hands"][1], (0, -0.1, -0.1)); box((0.3, 0.4, 0.3), (0.9, 0.5, 0.1), (0, 0, 0), lb)
        cyl(0.07, 0.9, (0.3, 0.3, 0.3), (0, -0.6, 0), lb, rot=(R(90), 0, 0), verts=8)
        arms(D, 1, r=(70, -10))
        rnd = random.Random(2)
        for i in range(16):
            ln = box((0.4, 0.02, 0.02), WHITE, (-0.5, 0.6, 1.4)); a = f(rnd.uniform(0.02, 0.28)); appear_at(ln, a, pop=False)
            K(ln, "location", a, (-0.6, 0.4, 1.3 + rnd.uniform(-0.2, 0.2)), "LINEAR"); K(ln, "location", a + 8, (0.6, 1.6, 1.6 + rnd.uniform(-0.4, 0.4)), "LINEAR")
            hide_from(ln, a + 9)
        nap = empty("napkin", None, (-0.2, 0.2, 1.6)); appear_at(nap, f(0.55))
        box((0.9, 0.02, 0.9), WHITE, (0, 0, 0), nap)
        text("$9,000", 0.2, (0.2, 0.4, 0.95), (0, -0.02, 0.1), nap, extrude=0.005)
        text("OK - BOSS", 0.12, RED, (0, -0.02, -0.2), nap, extrude=0.005)
        cr = cyl(0.04, 0.5, (0.2, 0.4, 0.95), (0.35, -0.08, -0.25), nap, rot=(0, R(40), 0), verts=6)
        t1 = cap("LEAF BLOWER", 0.45, (0.9, 0.5, 0.1)); appear_at(t1, f(0.03)); hide_from(t1, f(0.35))
        t2 = cap("NINE GRAND", 0.5, (0.4, 0.85, 0.4)); appear_at(t2, f(0.4)); hide_from(t2, f(0.62))
        t3 = cap("ON A NAPKIN.\nIN CRAYON.", 0.4, WHITE); appear_at(t3, f(0.66))
        cam_key(c, 1, (-0.4, -4.4, 2.6), (0.0, 1.2, 2.2), lens=25); cam_key(c, f(0.53), (-0.4, -3.8, 2.6), (0.0, 1.2, 2.2), lens=25)
        cam_key(c, f(0.55), (-0.2, -1.5, 1.7), (-0.2, 0.2, 1.6), lens=30, kind="CONSTANT"); cam_key(c, N, (-0.2, -1.3, 1.7), (-0.2, 0.2, 1.6), lens=31)

    elif name == "rustproof":
        showroom(); desk()
        Gb = gerbil((0.3, 1.4, 1.04), s=1.3)
        ftalk(Gb["face"], f(0.05), f(0.9), rate=3)
        brochure = sign("RUST\nPROOFING\n$2,999", (1.3, 1.5, 1.7), size=(0.9, 0.04, 1.0), color=GOLD, tcol=BLACK, tsize=0.18)
        appear_at(brochure, f(0.3))
        D = dale((-0.9, -0.1, 0), 20); expr(D, f(0.4), eyes="closed")
        t1 = cap("GREAT!", 0.55, GOLD); appear_at(t1, f(0.05)); hide_from(t1, f(0.25))
        t2 = cap("NOW LET'S TALK\nRUSTPROOFING", 0.36, WHITE); appear_at(t2, f(0.27)); hide_from(t2, f(0.6))
        t3 = cap("YOU BIG\nDUMB SUCKER", 0.42, RED); appear_at(t3, f(0.64))
        cam_key(c, 1, (0.4, -2.2, 1.9), (0.4, 1.4, 1.6), lens=27); cam_key(c, N, (0.4, -1.6, 1.85), (0.5, 1.4, 1.6), lens=28)

    elif name == "paperwork":
        showroom(); desk()
        D = dale((-0.2, 0.3, 0), 0)
        rnd = random.Random(3)
        for i in range(30):
            pg = box((0.55, 0.38, 0.02), PAPER, (0.2 + rnd.uniform(-0.05, 0.05), 1.3, 1.06 + i * 0.03), rot=(0, 0, R(rnd.uniform(-8, 8))))
            appear_at(pg, f(0.02 + i * 0.01), pop=False)
        for k, fr in enumerate(range(f(0.1), f(0.6), 4)): arms(D, fr, r=(65 if k % 2 else 55, -15 if k % 2 else -5))
        hd = D["arms"][1].children[1]
        hand = empty("walker", None, (0.35, 0.95, 1.1)); appear_at(hand, f(0.62), pop=False)
        box((0.22, 0.22, 0.22), SKIN, (0, 0, 0.11), hand)
        for x in (-0.06, 0.06):
            lg = box((0.05, 0.05, 0.2), SKIN, (x, 0, -0.05), hand)
        hide_from(hd, f(0.62))
        K(hand, "location", f(0.62), (0.35, 0.95, 1.12)); K(hand, "location", f(0.66), (0.9, 0.6, 0.12))
        K(hand, "location", N, (3.5, -1.5, 0.12), "LINEAR"); K(hand, "rotation_euler", f(0.66), (0, 0, R(-60)))
        for k, fr in enumerate(range(f(0.66), N, 3)): K(hand, "rotation_euler", fr, (0, R(10 if k % 2 else -10), R(-60)))
        expr(D, f(0.64), eyes="wide", mouth="open")
        t1 = cap("6 MORE HOURS", 0.45, WHITE); appear_at(t1, f(0.03)); hide_from(t1, f(0.35))
        t2 = cap("SIGN HERE.\nAND HERE.\nAND HERE.", 0.32, GOLD); appear_at(t2, f(0.37)); hide_from(t2, f(0.6))
        t3 = cap("WALKS THE\nHELL OUT", 0.42, RED); appear_at(t3, f(0.7))
        cam_key(c, 1, (0.8, -2.6, 2.4), (0.1, 0.9, 1.5), lens=26); cam_key(c, f(0.6), (0.8, -2.2, 2.4), (0.1, 0.9, 1.5), lens=27)
        cam_key(c, f(0.62), (2.2, -1.8, 1.0), (1.2, 0.4, 0.4), lens=27, kind="CONSTANT"); cam_key(c, N, (3.0, -3.0, 1.0), (3.0, -1.2, 0.3), lens=27)

    elif name == "keys":
        lot_set()
        P = pickup((1.0, 2.0, 0), rot=-25, bow=True)
        sparks(f(0.4), f(0.75), (1.0, 2.0, 1.6), n=26, color=(1, 1, 0.8), spread=2.0)
        D = dale((-1.4, -0.6, 0), 30)
        Gb = gerbil((-0.4, -1.2, 0), s=1.0, rot=-10)
        ky = empty("keys", None, (-0.3, -1.25, 0.9)); cyl(0.08, 0.02, STEEL, (0, 0, 0), ky, rot=(R(90), 0, 0), verts=8)
        box((0.04, 0.02, 0.2), GOLD, (0, 0, -0.14), ky)
        K(ky, "location", f(0.05), (-0.3, -1.25, 0.9)); K(ky, "location", f(0.15), (-1.0, -0.9, 1.2))
        hide_from(ky, f(0.16))
        expr(D, f(0.3), eyes="wide", mouth="open")
        t1 = cap("HIS OWN OLD TRUCK", 0.34, WHITE); appear_at(t1, f(0.2)); hide_from(t1, f(0.45))
        t2 = cap("WASHED.\nWITH A BOW.", 0.4, GOLD); appear_at(t2, f(0.48)); hide_from(t2, f(0.72))
        t3 = cap("SNEAKY\nSHITHEADS", 0.45, RED); appear_at(t3, f(0.75))
        cam_key(c, 1, (-2.2, -5.5, 2.4), (0.0, 1.2, 1.2), lens=25); cam_key(c, N, (-1.6, -4.8, 2.2), (0.3, 1.5, 1.2), lens=25)

    elif name == "transmission":
        street()
        sl = stoplight((3.0, -9.0, 0), red_from=f(0.3)); sl.rotation_euler = (0, 0, R(180))
        P = pickup((-2.0, -20, 0), rot=180)
        D = dale((0, 0, 0), 0); D["root"].parent = P["body"]; D["root"].location = (0.4, -0.5, 0.3); D["root"].rotation_euler = (0, 0, R(180))
        D["root"].scale = (0.75, 0.75, 0.75)
        K(P["root"], "location", 1, (-2.0, -26, 0)); K(P["root"], "location", f(0.4), (-2.0, -11.0, 0))
        trans = empty("trans", P["root"], (0, 0.3, 0.2)); box((1.0, 1.4, 0.6), (0.35, 0.35, 0.38), (0, 0, 0), trans)
        for k in range(5): box((1.05, 0.08, 0.66), (0.25, 0.25, 0.28), (0, -0.6 + k * 0.3, 0), trans)
        cyl(0.12, 1.2, (0.25, 0.25, 0.25), (0, 1.0, 0), trans, rot=(R(90), 0, 0), verts=8)
        appear_at(trans, f(0.6), pop=False)
        K(trans, "location", f(0.6), (0, 0.3, 0.45)); K(trans, "location", f(0.64), (0, 0.8, 0.3)); K(trans, "location", f(0.75), (0.4, 3.6, 0.3))
        K(trans, "rotation_euler", f(0.64), (R(15), R(20), 0)); K(trans, "rotation_euler", f(0.75), (R(15), R(80), R(40)))
        K(P["body"], "location", f(0.62), (0, 0, 0)); K(P["body"], "location", f(0.64), (0, 0, -0.15))
        K(P["body"], "rotation_euler", f(0.62), (0, 0, 0)); K(P["body"], "rotation_euler", f(0.66), (R(4), R(-3), 0))
        sparks(f(0.62), f(0.75), (-2.0, -10.7, 0.2), n=26)
        shk(f(0.62), f(0.75), amp=0.08)
        t1 = cap("RED LIGHT", 0.5, RED); appear_at(t1, f(0.3)); hide_from(t1, f(0.58))
        t2 = cap("WHOLE GODDAMN\nTRANSMISSION", 0.36, WHITE); appear_at(t2, f(0.66))
        cam_key(c, 1, (4.5, -18.0, 2.0), (-2.0, -14, 1.2), lens=25); cam_key(c, f(0.4), (4.0, -14.0, 1.6), (-2.0, -10.5, 0.8), lens=26)
        cam_key(c, N, (2.2, -17.5, 1.5), (-2.2, -12.8, 0.6), lens=25)

    elif name == "walkback":
        street()
        g = empty("dealer", None, (0, 16, 0))
        box((18, 6, 6), (0.92, 0.94, 0.96), (0, 3, 3), g); box((18.4, 6.4, 0.5), RED, (0, 3, 6.1), g)
        text("DOUBLE D MOTORS", 1.0, WHITE, (0, -0.3, 5.2), g)
        box((12, 0.2, 4), (0.55, 0.78, 0.92), (0, -0.05, 2.2), g)
        plane((30, 8), (0.6, 0.6, 0.62), (0, 12, 0.015))
        T = tube_man((3.5, 11.0, 0), s=1.1); flail(T, 1, N, seed=4)
        P = pickup((-2.0, -0.5, 0), rot=180)
        trans = box((0.8, 1.2, 0.5), (0.35, 0.35, 0.38), (-2.0, -0.2, 0.25), rot=(R(15), R(20), 0))
        D = dale((0, 0, 0), 180)
        walk(D, f(0.15), N, (-0.6, -1.5, 0), (1.5, 9.0, 0))
        K(D["root"], "rotation_euler", f(0.1), (0, 0, R(160)))
        cars = [car((x, y, 0), rot=r, color=col) for x, y, r, col in ((-8, 3.0, 90, (0.2, 0.4, 0.8)), (-14, 2.0, 90, (0.8, 0.1, 0.1)))]
        t1 = cap("LEAVES IT", 0.5, WHITE); appear_at(t1, f(0.05)); hide_from(t1, f(0.4))
        t2 = cap("RIGHT IN THE\nINTERSECTION", 0.38, GOLD); appear_at(t2, f(0.42)); hide_from(t2, f(0.7))
        cam_key(c, 1, (-1.0, -9.0, 2.6), (0.5, 4, 2.0), lens=25); cam_key(c, N, (0.4, -4.0, 2.6), (1.5, 10, 2.6), lens=26)

    finalize_caps()
    for a, k in pending: shake(c, *a, **k)
    return N


if __name__ == "__main__":
    import bpy
    k = int(sys.argv[1]); N = int(sys.argv[2]); out = sys.argv[3]
    build(SHOTS[k][1], N)
    from kit import render_frames
    render_frames(out, N)
