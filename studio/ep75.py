"""Episode 75: Ten Items or Less (random pick 2026-12-27-C)."""
import sys, random, math
sys.path.insert(0, "/home/claude/deadhead-dale/studio")

S = [l for l in '''Dale's in the express lane at a grocery store in Pocatello, Idaho, and the sign says TEN ITEMS OR LESS.
He's got eleven, and the sign leans down off its pole and counts them out loud like a goddamn gym teacher.
The guy behind him has three items and a face like he's about to call Dale's mother, the judgmental prick.
The cashier is a ferret in a visor who just says "sir" over and over, each one meaner than the last, the sassy little shit.
Dale says the two bananas are attached, so that's one item, and the sign says that's bullshit and you know it.
So the items have to decide which one of them gets cut, like the last day of goddamn football camp.
The beef jerky says he's a veteran, he's ridden in every cart Dale's ever pushed, don't you fucking dare.
The canned beans start crying, the ketchup gives a speech about teamwork, and the toilet paper says, you need me, Dale, you know you need me, you fat bastard.
The bananas break up rather than lose each other, which is the saddest goddamn thing anybody in Pocatello has ever seen.
Then a bag of kale nobody remembers putting in the cart says, it's fine, I'll go, I was never really one of you.
Dale didn't buy any kale; it's been riding in every cart in Idaho for years looking for a family, the sneaky leafy bastard.
The whole store slow-claps as the kale walks back to produce dragging a tiny suitcase.
The sign says fine, ten items, the ferret scans everything, and the total is forty-one eighteen for some goddamn reason.
Then the guy behind him rolls a second cart out from behind the pie display with forty-seven more items, and the sign doesn't say one damn word, the two-faced son of a bitch.
Out in the parking lot Dale realizes he forgot the one thing he came for, which was milk.
He goes back in, grabs the milk, a bag of chips and nine other things, and walks straight to the express lane.'''.split("\n")]

SHOTS = list(enumerate(['lane', 'count', 'guy', 'ferret', 'bananas', 'tryouts', 'jerky', 'speeches',
                        'breakup', 'kale', 'kalehistory', 'suitcase', 'total', 'secondcart', 'parking', 'back']))

SFX = {"lane": [(0.1, "cartroll", 0.5), (0.7, "beep", 0.3)],
       "count": [(0.1, "signbend", 0.8), (0.55, "beep", 0.35)],
       "guy": [(0.6, "growl", 0.3)],
       "ferret": [(0.15, "ferretchitter", 0.7), (0.75, "ferretchitter", 0.5)],
       "bananas": [(0.3, "squeak", 0.3), (0.8, "scratch", 0.35)],
       "tryouts": [(0.2, "chant", 0.45)],
       "jerky": [(0.3, "tackle", 0.5), (0.85, "rimshot", 0.3)],
       "speeches": [(0.05, "tinysobs", 0.6), (0.4, "slowsax", 0.3)],
       "breakup": [(0.2, "bananarip", 0.9), (0.6, "sob", 0.4)],
       "kale": [(0.2, "gasp", 0.4)],
       "kalehistory": [(0.1, "cartroll", 0.6), (0.6, "westwind", 0.3)],
       "suitcase": [(0.05, "slowclap", 0.6), (0.3, "tinysuitcase", 0.7)],
       "total": [(0.2, "receipt", 0.5), (0.75, "registerdrop", 0.5)],
       "secondcart": [(0.2, "cartroll", 0.7), (0.8, "trombone", 0.3)],
       "parking": [(0.2, "keyjingle", 0.5), (0.8, "crow", 0.3)],
       "back": [(0.1, "exitdoor", 0.5), (0.5, "steps", 0.4), (0.9, "beep", 0.3)]}

INK = (0.08, 0.08, 0.1); RED = (0.85, 0.1, 0.08); YEL = (0.98, 0.82, 0.15); ORNG = (0.95, 0.5, 0.1)
BANANA = (0.98, 0.85, 0.2); KALE = (0.2, 0.55, 0.25); JERKY = (0.5, 0.25, 0.12); KETCH = (0.8, 0.08, 0.06)
TPW = (0.97, 0.97, 0.97); BEANS = (0.85, 0.55, 0.3); FERRET = (0.78, 0.65, 0.48); VISOR = (0.1, 0.55, 0.3)
CAMO = (0.35, 0.42, 0.25); BELT = (0.12, 0.12, 0.13); COUNTER = (0.85, 0.83, 0.78); SKYB = (0.6, 0.75, 0.9)
MILKB = (0.2, 0.4, 0.9); PIE = (0.85, 0.6, 0.3)


def build(name, N):
    import bpy
    from kit import (reset, person, cam_key, arms, walk, expr, talk, face, hide_from, K, box, ball, cyl, cone, plane, text, empty,
                     R, WHITE, BLACK, SKIN, BROWN, MOUTH, sign, confetti, shake, shelf_unit, cry, milk, car)
    from common import tools
    h = tools(N); f = h.f; appear_at = h.appear_at; caps3 = h.caps3; mouth_go = h.mouth_go; facebits = h.facebits
    hop = h.hop; puff = h.puff; sparks = h.sparks; bubble = h.bubble; drips = h.drips; c = None

    def dale(loc, rot=0, s=1.0, tears=False):
        D = person("dale", tears=tears); D["root"].location = loc; D["root"].scale = (s,) * 3; face(D, rot); return D

    def store(exp=0.62):
        reset((0.9, 0.9, 0.88)); bpy.context.scene.view_settings.exposure = exp
        plane((60, 60), (0.8, 0.8, 0.78))
        for x in range(-30, 31, 2): box((0.03, 60, 0.01), (0.72, 0.72, 0.7), (x, 0, 0.005))
        box((60, 0.3, 9), (0.93, 0.92, 0.86), (0, 14, 4.5)); box((40, 0.3, 1.2), (0.2, 0.55, 0.3), (0, 13.8, 6.5))
        text("FRESH FOODS", 1.0, WHITE, (0, 13.6, 6.5))
        for x in (-9, -3, 3, 9): shelf_unit(x, 9, 5, seed=int(x + 20))
        for x in (-6, 0, 6):
            for y in (-2, 5, 12): box((2.5, 0.6, 0.08), (1, 1, 0.95), (x, y, 7.9))
        box((60, 40, 0.3), (0.85, 0.85, 0.83), (0, 0, 8.2))

    def counter():
        g = empty("counter", None, (0, 0, 0))
        box((6, 1.2, 1.0), COUNTER, (0, 0, 0.5), g); box((5.6, 0.9, 0.04), BELT, (-0.2, 0, 1.02), g)
        box((1.0, 1.0, 0.15), (0.3, 0.3, 0.32), (2.6, 0, 1.08), g)
        reg = empty("reg", g, (2.4, 0.6, 1.0)); box((0.7, 0.5, 0.4), (0.25, 0.25, 0.27), (0, 0, 0.2), reg)
        cyl(0.05, 0.6, (0.4, 0.4, 0.42), (0, 0, 0.6), reg); scr = box((0.7, 0.08, 0.45), (0.1, 0.12, 0.15), (0, 0, 1.05), reg, rot=(R(-10), 0, 0))
        return g

    def exp_sign(loc=(3.6, 0.9, 0), lean=False):
        cyl(0.06, 3.0, (0.6, 0.6, 0.62), (loc[0], loc[1], 1.5), verts=6)
        pv = empty("signpiv", None, (loc[0], loc[1], 3.0))
        sb = empty("sb", pv, (0, 0, 0.45)); box((1.5, 0.08, 0.9), (0.15, 0.35, 0.75), (0, 0, 0), sb)
        text("10 ITEMS\nOR LESS", 0.24, WHITE, (0, -0.06, 0.05), sb, extrude=0.01)
        m = facebits(sb, (0, -0.06, -0.3), s=0.5, brow="angry", mouth_w=0.3)
        return pv, sb, m

    def ferret(loc=(3.3, 1.2, 0), rot=0):
        g = empty("ferret", None, loc); g.rotation_euler = (0, 0, R(rot))
        box((0.55, 0.5, 1.6), FERRET, (0, 0, 1.3), g); box((0.4, 0.06, 0.9), WHITE, (0, -0.26, 1.3), g)
        hd = empty("fhead", g, (0, -0.1, 2.25)); ball((0.6, 0.7, 0.5), FERRET, (0, 0, 0), hd)
        box((0.42, 0.06, 0.18), (0.95, 0.92, 0.85), (0, -0.33, -0.05), hd)
        ball((0.1, 0.1, 0.1), BLACK, (0, -0.42, 0.0), hd)
        for x in (-0.25, 0.25): ball((0.16, 0.08, 0.16), FERRET, (x, 0, 0.28), hd)
        for x in (-0.13, 0.13): box((0.18, 0.05, 0.1), (0.35, 0.25, 0.2), (x, -0.32, 0.1), hd); box((0.06, 0.06, 0.07), BLACK, (x, -0.35, 0.1), hd)
        box((0.6, 0.55, 0.06), VISOR, (0, -0.35, 0.22), hd, rot=(R(-10), 0, 0)); box((0.62, 0.62, 0.12), VISOR, (0, 0, 0.2), hd)
        m = box((0.16, 0.04, 0.04), MOUTH, (0, -0.36, -0.12), hd); m["_s"] = (0.16, 0.04, 0.04)
        box((0.45, 0.06, 0.15), WHITE, (0, -0.28, 1.75), g); text("ROXY", 0.1, INK, (0, -0.32, 1.75), g, extrude=0.005)
        return g, hd, m

    def item(kind, loc, s=1.0, rot=0, parent=None, brow=None):
        g = empty(kind if isinstance(kind, str) else "grocery", parent, loc); g.scale = (s,) * 3; g.rotation_euler = (0, 0, R(rot))
        if kind == "jerky":
            box((0.55, 0.12, 0.8), JERKY, (0, 0, 0.4), g); box((0.45, 0.13, 0.25), YEL, (0, 0, 0.55), g)
            hm = empty("helm", g, (0, 0, 0.85)); ball((0.62, 0.5, 0.35), CAMO, (0, 0, 0), hm)
            m = facebits(g, (0, -0.08, 0.3), s=0.6, brow="angry")
        elif kind == "beans":
            cyl(0.25, 0.55, BEANS, (0, 0, 0.28), g, verts=12); cyl(0.26, 0.2, (0.95, 0.9, 0.8), (0, 0, 0.3), g, verts=12)
            m = facebits(g, (0, -0.26, 0.3), s=0.45, brow="sad")
        elif kind == "ketchup":
            cyl(0.18, 0.7, KETCH, (0, 0, 0.35), g, verts=10); cone(0.18, 0.06, 0.2, KETCH, (0, 0, 0.8), g, verts=10); cyl(0.07, 0.1, WHITE, (0, 0, 0.95), g)
            m = facebits(g, (0, -0.19, 0.45), s=0.4)
        elif kind == "tp":
            for x in (-0.22, 0.22):
                for z in (0.22, 0.66): cyl(0.21, 0.44, TPW, (x, 0, z), g, verts=12)
            box((0.9, 0.46, 0.9), (0.9, 0.93, 1.0), (0, 0, 0.45), g)
            m = facebits(g, (0, -0.24, 0.55), s=0.55)
        elif kind == "banana":
            for k in range(4): box((0.14, 0.14, 0.18), BANANA, (math.sin(k * 0.45) * 0.25, 0, 0.1 + k * 0.17), g, rot=(0, R(-k * 15), 0))
            box((0.06, 0.06, 0.08), (0.3, 0.25, 0.1), (0.4, 0, 0.78), g)
            m = facebits(g, (0.07, -0.09, 0.38), s=0.3)
        elif kind == "kale":
            box((0.55, 0.25, 0.7), (0.85, 0.95, 0.85), (0, 0, 0.35), g)
            for k in range(6): ball((0.25, 0.2, 0.22), KALE, (-0.2 + (k % 3) * 0.2, 0, 0.8 + (k // 3) * 0.12), g)
            box((0.4, 0.26, 0.15), KALE, (0, 0, 0.3), g); text("KALE", 0.11, WHITE, (0, -0.14, 0.3), g, extrude=0.005)
            m = facebits(g, (0, -0.13, 0.55), s=0.45, brow="sad")
        elif kind == "milk":
            box((0.4, 0.4, 0.65), WHITE, (0, 0, 0.32), g); box((0.41, 0.41, 0.18), MILKB, (0, 0, 0.3), g); cyl(0.07, 0.1, MILKB, (0, 0, 0.7), g)
            m = None
        else:  # generic grocery box
            box((0.4, 0.25, 0.55), kind if isinstance(kind, tuple) else (0.6, 0.3, 0.5), (0, 0, 0.27), g); m = None
        return g, m

    def guy(loc=(-3.6, -0.4, 0), rot=-60):
        P = person("guy", shirt=(0.35, 0.35, 0.55), hat=None, belly=False, mustache=False, hair=(0.25, 0.18, 0.1), tie=(0.6, 0.1, 0.1))
        for x in (-1, 1): box((0.18, 0.05, 0.04), BLACK, (x * 0.15, -0.39, 0.55), P["neck"], rot=(0, R(x * -25), 0))
        P["root"].location = loc; face(P, rot); return P

    def cart(loc, rot=0, load=0, seed=0):
        g = empty("cart", None, loc); g.rotation_euler = (0, 0, R(rot))
        for x in (-0.6, 0.6): box((0.05, 1.6, 0.9), (0.7, 0.7, 0.72), (x, 0, 1.0), g)
        for y in (-0.8, 0.8): box((1.25, 0.05, 0.9), (0.7, 0.7, 0.72), (0, y, 1.0), g)
        box((1.25, 1.6, 0.05), (0.6, 0.6, 0.62), (0, 0, 0.55), g); box((1.3, 0.06, 0.06), RED, (0, -1.0, 1.55), g)
        for x in (-0.5, 0.5):
            for y in (-0.7, 0.7): ball((0.15, 0.15, 0.15), BLACK, (x, y, 0.08), g)
        rnd = random.Random(seed); cols = [(0.9, 0.2, 0.1), (0.1, 0.4, 0.8), YEL, (0.2, 0.6, 0.25), WHITE, (0.6, 0.35, 0.15), ORNG]
        for k in range(load):
            box((rnd.uniform(0.2, 0.4), rnd.uniform(0.2, 0.4), rnd.uniform(0.2, 0.5)), rnd.choice(cols),
                (rnd.uniform(-0.45, 0.45), rnd.uniform(-0.65, 0.65), 0.7 + (k // 12) * 0.35 + rnd.uniform(0, 0.15)), g)
        return g

    def belt_items():
        its = {}
        xs = [-2.6, -2.1, -1.6, -1.1, -0.6, -0.1, 0.4, 0.9, 1.4]
        its["jerky"] = item("jerky", (xs[0], 0, 1.04), 0.5); its["beans"] = item("beans", (xs[1], 0, 1.04), 0.6)
        its["ketchup"] = item("ketchup", (xs[2], 0, 1.04), 0.6); its["tp"] = item("tp", (xs[3] + 0.1, 0, 1.04), 0.5)
        its["b1"] = item("banana", (xs[4] + 0.1, 0, 1.04), 0.55); its["b2"] = item("banana", (xs[5], 0, 1.04), 0.55, rot=180)
        its["kale"] = item("kale", (xs[6], 0, 1.04), 0.55)
        for k, col in enumerate([(0.9, 0.2, 0.1), (0.1, 0.4, 0.8), (0.6, 0.3, 0.5), ORNG]):
            item(col, (xs[7] + (k % 2) * 0.45, (k // 2) * 0.35 - 0.15, 1.04), 0.6)
        return its

    # ------------------------------------------------------------ shots
    if name == "lane":
        store(); counter(); pv, sb, sm = exp_sign()
        its = belt_items(); fg, fh, fm = ferret()
        D = dale((-2.6, -1.4, 0), -20); G = guy((-4.2, -1.2, 0), -20)
        caps3("POCATELLO,\nIDAHO", "THE EXPRESS\nLANE", "TEN ITEMS\nOR LESS", (WHITE, YEL, (0.4, 0.6, 1.0)), cuts=(0.3, 0.6))
        cam_key(c, 1, (-0.5, -8, 3.4), (0, 0, 1.6), lens=24); cam_key(c, N, (2.2, -6.0, 3.0), (2.4, 0.6, 2.4), lens=26)

    elif name == "count":
        store(); counter(); pv, sb, sm = exp_sign(); its = belt_items()
        K(pv, "rotation_euler", 1, (0, 0, 0)); K(pv, "rotation_euler", f(0.2), (R(-60), 0, R(30)))
        mouth_go(sm, f(0.25), N, rate=6, amt=4)
        for k in range(11):
            t = text(str(k + 1), 0.45, YEL if k < 10 else RED, (-2.6 + k * 0.42, -0.6, 1.9 + (0.3 if k == 10 else 0)), extrude=0.02)
            appear_at(t, f(0.3) + int(k * (N * 0.055)))
        D = dale((-2.8, -1.4, 0), -20)
        caps3("HE'S GOT\nELEVEN", "THE SIGN COUNTS\nTHEM OUT LOUD", "LIKE A GODDAMN\nGYM TEACHER", (WHITE, YEL, RED), cuts=(0.2, 0.55))
        cam_key(c, 1, (2.4, -6.5, 2.9), (2.2, 0, 2.5), lens=24); cam_key(c, N, (1.2, -6.2, 2.6), (0.6, 0, 1.9), lens=24)

    elif name == "guy":
        store(); counter(); its = belt_items()
        G = guy((-3.8, -1.2, 0), -25)
        bk = empty("basket", None, (0, 0, 0)); bk.parent = G["hands"][1]; box((0.5, 0.35, 0.3), RED, (0, -0.1, -0.2), bk)
        for k in range(3): box((0.12, 0.12, 0.2), [YEL, WHITE, (0.2, 0.6, 0.25)][k], (-0.15 + k * 0.15, -0.1, 0.0), bk)
        ph = empty("phone", G["hands"][0], (0, -0.1, 0)); box((0.12, 0.04, 0.22), BLACK, (0, 0, 0), ph); appear_at(ph, f(0.45))
        arms(G, f(0.45), l=(160, 40))
        cl = bubble("CALLING:\nDALE'S MOM", (-3.2, -1.6, 3.2), col=RED, w=1.3, h=0.5, ts=0.14); appear_at(cl, f(0.5))
        caps3("THREE ITEMS", "ABOUT TO CALL\nDALE'S MOTHER", "THE JUDGMENTAL\nPRICK", (WHITE, YEL, RED), cuts=(0.25, 0.6))
        cam_key(c, 1, (-2.0, -5.5, 2.6), (-3.8, -1.2, 2.0), lens=30); cam_key(c, N, (-2.4, -4.6, 2.5), (-3.8, -1.2, 2.1), lens=32)

    elif name == "ferret":
        store(); counter(); fg, fh, fm = ferret((3.3, 1.2, 0), -10)
        rnd = random.Random(4)
        sizes = [0.14, 0.18, 0.23, 0.3]
        for k in range(4):
            t = text("SIR." if k < 3 else "SIR.", sizes[k], [INK, ORNG, RED, RED][k], (2.9 + rnd.uniform(-0.3, 0.3) + k * 0.1, 0.2, 3.0 + k * 0.32 - (0.6 if k == 3 else 0)), extrude=0.02)
            appear_at(t, f(0.08 + k * 0.17)); mouth_go(fm, f(0.08 + k * 0.17), f(0.08 + k * 0.17) + 8, rate=3, amt=3)
        K(fh, "rotation_euler", f(0.6), (0, 0, 0)); K(fh, "rotation_euler", f(0.65), (R(-15), 0, R(-20)))
        caps3("A FERRET\nIN A VISOR", "SIR. SIR.\nSIR.", "THE SASSY\nLITTLE SHIT", (FERRET, ORNG, RED), cuts=(0.25, 0.65))
        cam_key(c, 1, (3.0, -3.4, 2.6), (3.2, 1.0, 2.5), lens=30); cam_key(c, N, (3.1, -2.6, 2.6), (3.2, 1.0, 2.6), lens=33)

    elif name == "bananas":
        store(); counter(); pv, sb, sm = exp_sign()
        D = dale((-0.6, -1.4, 0), -15); arms(D, 1, r=(90, 10))
        bn = empty("bn", D["hands"][1], (0, -0.2, 0.1)); bn.scale = (0.6,) * 3
        item("banana", (-0.15, 0, 0), 1.0, parent=bn); item("banana", (0.15, 0, 0), 1.0, rot=180, parent=bn)
        talk(D, f(0.02), f(0.45))
        b1 = bubble("THAT'S\nONE ITEM.", (-1.6, -1.6, 3.2), col=INK, w=1.2, h=0.5, ts=0.15); appear_at(b1, f(0.05)); hide_from(b1, f(0.5))
        K(pv, "rotation_euler", 1, (R(-35), 0, R(20))); mouth_go(sm, f(0.55), N, rate=5, amt=4)
        b2 = bubble("BULLSHIT.\nYOU KNOW IT.", (2.2, -0.6, 3.6), col=RED, w=1.4, h=0.5, ts=0.15); appear_at(b2, f(0.55))
        caps3("THE TWO BANANAS\nARE ATTACHED", "THAT'S\nONE ITEM", "THAT'S BULLSHIT\nAND YOU KNOW IT", (BANANA, WHITE, RED), cuts=(0.3, 0.5))
        cam_key(c, 1, (0.3, -6.6, 2.7), (0.3, -0.8, 2.2), lens=24); cam_key(c, N, (1.2, -6.6, 2.9), (1.4, -0.4, 2.6), lens=24)

    elif name == "tryouts":
        store(); counter(); its = belt_items()
        for k, (g, m) in enumerate(its.values()): hop(g, f(0.1), N, h=0.05, rate=10, phase=k * 2)
        D = dale((-2.9, -1.3, 0), -30)
        wh = empty("whistle", D["neck"], (0, -0.45, -0.1)); cyl(0.06, 0.15, (0.7, 0.7, 0.72), (0, 0, 0), wh, rot=(R(90), 0, 0))
        cb = empty("clip", D["hands"][1], (0, -0.15, 0)); box((0.4, 0.04, 0.55), (0.6, 0.45, 0.3), (0, 0, 0), cb); box((0.3, 0.05, 0.4), WHITE, (0, -0.02, -0.03), cb)
        arms(D, 1, r=(80, 0))
        cu = text("CUTS", 0.4, RED, (-3.4, -1.4, 3.2), extrude=0.02); appear_at(cu, f(0.55))
        caps3("WHICH ONE OF\nTHEM GETS CUT", "THE LAST DAY", "OF GODDAMN\nFOOTBALL CAMP", (WHITE, YEL, ORNG), cuts=(0.4, 0.62))
        cam_key(c, 1, (-1.4, -6.0, 2.5), (-1.4, 0, 1.5), lens=24); cam_key(c, N, (-1.6, -5.2, 2.3), (-1.6, 0, 1.5), lens=26)

    elif name == "jerky":
        store(); counter(); its = belt_items()
        g, m = its["jerky"]; mouth_go(m, f(0.05), N, rate=4, amt=3)
        sal = text("VETERAN", 0.18, YEL, (-2.6, -0.3, 1.85), extrude=0.01); appear_at(sal, f(0.1))
        for k in range(3): box((0.08, 0.02, 0.08), [YEL, RED, (0.2, 0.4, 0.9)][k], (-2.72 + k * 0.09, -0.09, 1.3))
        caps3("THE BEEF JERKY\nIS A VETERAN", "EVERY CART\nDALE'S EVER PUSHED", "DON'T YOU\nFUCKING DARE", (JERKY, WHITE, RED), cuts=(0.3, 0.62))
        cam_key(c, 1, (-2.3, -2.4, 1.7), (-2.6, 0, 1.45), lens=32); cam_key(c, N, (-2.4, -2.0, 1.65), (-2.6, 0, 1.5), lens=34)

    elif name == "speeches":
        store(); counter(); its = belt_items()
        gb, mb = its["beans"]; drips(gb, [(-0.1, -0.27, 0.38), (0.1, -0.27, 0.38)], 1, f(0.3), fall=0.4, size=0.06)
        mouth_go(mb, 1, f(0.25), rate=4)
        gk, mk = its["ketchup"]; mouth_go(mk, f(0.25), f(0.5), rate=4)
        pod = text("TEAMWORK", 0.12, KETCH, (-1.6, -0.3, 1.75), extrude=0.01); appear_at(pod, f(0.27)); hide_from(pod, f(0.5))
        gt, mt = its["tp"]; mouth_go(mt, f(0.5), N, rate=4)
        caps3("THE CANNED BEANS\nSTART CRYING", "A SPEECH ABOUT\nTEAMWORK", "YOU NEED ME,\nYOU FAT BASTARD", (BEANS, KETCH, WHITE), cuts=(0.25, 0.5))
        cam_key(c, 1, (-2.1, -2.4, 1.7), (-2.1, 0, 1.4), lens=32); cam_key(c, f(0.25), (-1.7, -2.4, 1.7), (-1.7, 0, 1.4), lens=32)
        cam_key(c, f(0.5), (-1.3, -2.6, 1.75), (-1.0, 0, 1.45), lens=32); cam_key(c, N, (-1.1, -2.4, 1.75), (-1.0, 0, 1.45), lens=33)

    elif name == "breakup":
        store(exp=0.58); counter()
        g1, m1 = item("banana", (-0.45, 0, 1.04), 0.7); g2, m2 = item("banana", (-0.25, 0, 1.04), 0.7, rot=180)
        K(g1, "location", f(0.15), (-0.45, 0, 1.04)); K(g1, "location", f(0.45), (-1.4, 0, 1.04))
        K(g2, "location", f(0.15), (-0.25, 0, 1.04)); K(g2, "location", f(0.45), (0.7, 0, 1.04))
        drips(None, [(-0.4, -0.1, 1.35), (-0.3, -0.1, 1.35)], f(0.2), N, fall=0.3, size=0.05)
        rain = empty("rain", None, (0, 0, 0))
        for k in range(30): box((0.02, 0.02, 0.25), (0.6, 0.7, 0.9), (random.Random(k).uniform(-2, 1.5), -0.4, random.Random(k + 50).uniform(1.2, 3.2)), rain)
        appear_at(rain, f(0.4), pop=False)
        G = guy((1.8, -1.6, 0), -30); cry(G, f(0.6), N) if G.get("tears") else None
        caps3("THE BANANAS\nBREAK UP", "RATHER THAN LOSE\nEACH OTHER", "SADDEST GODDAMN\nTHING IN POCATELLO", (BANANA, WHITE, (0.5, 0.7, 1.0)), cuts=(0.3, 0.55))
        cam_key(c, 1, (-0.35, -2.4, 1.6), (-0.35, 0, 1.4), lens=34); cam_key(c, N, (-0.3, -3.6, 1.9), (-0.3, 0, 1.5), lens=30)

    elif name == "kale":
        store(); counter(); its = belt_items()
        gk, mk = its["kale"]; mouth_go(mk, f(0.15), N, rate=5)
        qm = text("?", 0.5, YEL, (0.4, -0.3, 1.9), extrude=0.02); appear_at(qm, f(0.05)); hide_from(qm, f(0.2))
        caps3("A BAG OF KALE", "NOBODY REMEMBERS\nPUTTING IN THE CART", "IT'S FINE,\nI'LL GO", (KALE, WHITE, (0.6, 0.85, 0.6)), cuts=(0.2, 0.55))
        cam_key(c, 1, (0.4, -2.6, 1.65), (0.4, 0, 1.45), lens=32); cam_key(c, N, (0.4, -2.3, 1.7), (0.4, 0, 1.6), lens=33)

    elif name == "kalehistory":
        reset(SKYB); bpy.context.scene.view_settings.exposure = 0.62
        plane((300, 300), (0.75, 0.7, 0.5))
        rnd = random.Random(5)
        for k in range(8): cone(rnd.uniform(8, 14), 0, rnd.uniform(8, 16), (0.55, 0.5, 0.55), (-50 + k * 14, 70, 0), verts=6)
        for k in range(40): ball((0.6, 0.6, 0.4), (0.5, 0.4, 0.3), (rnd.uniform(-30, 30), rnd.uniform(5, 50), 0.2))
        sign("IDAHO", (-6, 8, 2.5), size=(3, 0.15, 1), color=(0.1, 0.3, 0.6), tcol=WHITE, tsize=0.6); cyl(0.08, 2, (0.6, 0.6, 0.62), (-6, 8, 1))
        carts = []
        for k in range(4):
            cg = cart((0, 0, 0), 90, load=4, seed=k)
            K(cg, "location", 1, (-14 + k * 6, 1 + k * 3.5, 0), "LINEAR"); K(cg, "location", N, (10 + k * 6, 1 + k * 3.5, 0), "LINEAR")
            kg, km = item("kale", (0, 0, 0.6), 0.9, parent=cg, rot=-90)
            carts.append(cg)
        yr = text("1998  2004  2011  2019", 0.5, YEL, (0, 2, 4.2), extrude=0.03); appear_at(yr, f(0.35))
        caps3("DALE DIDN'T BUY\nANY KALE", "EVERY CART IN IDAHO\nLOOKING FOR A FAMILY", "THE SNEAKY LEAFY\nBASTARD", (WHITE, KALE, YEL), cuts=(0.25, 0.6))
        cam_key(c, 1, (-1, -7, 2.6), (0, 4, 1.2), lens=24); cam_key(c, N, (1, -6.5, 2.4), (1, 4, 1.2), lens=24)

    elif name == "suitcase":
        store(); counter()
        produce = empty("produce", None, (-7, 6, 0))
        for k in range(3): box((2.5, 1.5, 0.9), [(0.2, 0.6, 0.25), (0.9, 0.3, 0.2), (0.95, 0.75, 0.2)][k], (k * 2.7, 0, 0.45), produce)
        sign("PRODUCE", (-4.3, 6.8, 3), size=(3, 0.1, 0.7), color=(0.2, 0.5, 0.25), tcol=WHITE, tsize=0.45)
        kg, km = item("kale", (0, 0, 0), 1.3)
        legs = []
        for x in (-0.1, 0.1): legs.append(box((0.05, 0.05, 0.3), KALE, (x, 0, -0.15), kg))
        sc = empty("suit", kg, (0.45, 0.15, -0.15)); box((0.3, 0.15, 0.25), (0.55, 0.3, 0.6), (0, 0, 0), sc); box((0.04, 0.04, 0.35), BLACK, (-0.1, 0, 0.25), sc)
        K(kg, "location", 1, (-3.4, -1.2, 0.3), "LINEAR"); K(kg, "location", N, (-5.0, 5.0, 0.3), "LINEAR")
        K(kg, "rotation_euler", 1, (0, 0, R(-165)))
        hop(kg, 1, N, h=0.08, rate=6)
        for k in range(9):
            P = person(f"sh{k}", shirt=[(0.6, 0.3, 0.3), (0.3, 0.5, 0.7), (0.4, 0.6, 0.3), (0.7, 0.6, 0.3)][k % 4], hat=None, belly=k % 3 == 0, mustache=k % 2 == 0,
                       hair=[BROWN, (0.85, 0.85, 0.85), (0.15, 0.1, 0.05)][k % 3])
            P["root"].location = (-9.0 + k * 1.1, 2.4 + (k % 2) * 0.9, 0) if k != 4 else (-7.5, 4.0, 0); face(P, (k - 4) * 6)
            for j, fr in enumerate(range(1 + k, N, 14)): arms(P, fr, l=(80, 40 if j % 2 else 15), r=(80, 40 if j % 2 else 15))
        caps3("THE WHOLE STORE\nSLOW-CLAPS", "BACK TO\nPRODUCE", "A TINY\nSUITCASE", (WHITE, KALE, (0.75, 0.5, 0.85)), cuts=(0.3, 0.6))
        cam_key(c, 1, (-1.8, -5.5, 2.2), (-3.4, -0.6, 1.0), lens=26); cam_key(c, N, (-2.4, -4.0, 2.6), (-4.6, 3.5, 1.0), lens=26)

    elif name == "total":
        store(); counter(); fg, fh, fm = ferret((3.3, 1.2, 0), -10); pv, sb, sm = exp_sign()
        K(pv, "rotation_euler", 1, (R(-30), 0, R(20)))
        fine = bubble("FINE.\nTEN ITEMS.", (3.3, 0.2, 3.9), col=INK, w=1.1, h=0.45, ts=0.14); appear_at(fine, f(0.02)); hide_from(fine, f(0.3))
        for k in range(10):
            g_, _ = item([(0.9, 0.2, 0.1), (0.1, 0.4, 0.8), (0.6, 0.3, 0.5), ORNG, YEL][k % 5], (0, 0, 0), 0.5)
            K(g_, "location", 1, (1.4, 0, 1.04)); K(g_, "location", f(0.3) + k * 3, (1.4, 0, 1.04), "LINEAR"); K(g_, "location", f(0.3) + k * 3 + 3, (3.0, 0, 1.15)); hide_from(g_, f(0.3) + k * 3 + 4)
        tot = text("$41.18", 0.32, (0.3, 1.0, 0.4), (2.4, 0.5, 2.1), extrude=0.01); appear_at(tot, f(0.68))
        qm = text("???", 0.3, RED, (1.4, -0.3, 2.9), extrude=0.02); appear_at(qm, f(0.78))
        caps3("THE SIGN\nSAYS FINE", "THE FERRET\nSCANS EVERYTHING", "FORTY-ONE\nEIGHTEEN", (WHITE, FERRET, (0.3, 1.0, 0.4)), cuts=(0.25, 0.6))
        cam_key(c, 1, (2.0, -5.0, 3.0), (2.6, 0.5, 2.6), lens=28); cam_key(c, f(0.62), (2.0, -4.4, 2.6), (2.2, 0.5, 1.8), lens=28)
        cam_key(c, f(0.62) + 1, (2.4, -1.1, 2.2), (2.4, 0.5, 2.1), lens=34); cam_key(c, N, (2.4, -0.8, 2.15), (2.4, 0.5, 2.1), lens=36)

    elif name == "secondcart":
        store(); counter(); pv, sb, sm = exp_sign()
        pd = empty("pies", None, (-7, -2, 0)); box((2.6, 1.2, 1.4), WOOD if False else (0.6, 0.4, 0.25), (0, 0, 0.7), pd)
        for k in range(6): cyl(0.28, 0.12, PIE, (-0.9 + (k % 3) * 0.9, -0.2 + (k // 3) * 0.4, 1.47 + (k // 3) * 0.13), pd, verts=12)
        sign("PIES", (-7, -2, 2.6), size=(1.4, 0.1, 0.5), color=PIE, tcol=WHITE, tsize=0.35)
        G = guy((0, 0, 0), 90); walk(G, 1, f(0.6), (-7.5, -0.6, 0), (-3.5, -1.6, 0), step=8)
        cg = cart((0, 0, 0), 90, load=47, seed=9)
        K(cg, "location", 1, (-6.2, -0.6, 0)); K(cg, "location", f(0.6), (-2.2, -1.6, 0))
        n47 = text("47 ITEMS", 0.4, RED, (-2.2, -1.8, 2.9), extrude=0.02); appear_at(n47, f(0.55))
        sil = text("...", 0.5, WHITE, (3.6, 0.6, 4.4), extrude=0.02); appear_at(sil, f(0.7))
        for o in sm.parent.children: pass
        caps3("A SECOND CART\nFROM BEHIND THE PIES", "47 MORE ITEMS,\nNOT ONE DAMN WORD", "THE TWO-FACED\nSON OF A BITCH", (PIE, WHITE, RED), cuts=(0.4, 0.68))
        cam_key(c, 1, (-3.0, -9.0, 3.6), (-3.5, -0.8, 1.4), lens=24); cam_key(c, N, (0.2, -8.0, 3.6), (0.4, -0.5, 2.2), lens=24)

    elif name == "parking":
        reset(SKYB); bpy.context.scene.view_settings.exposure = 0.62
        plane((200, 200), (0.9, 0.92, 0.95)); plane((60, 60), (0.3, 0.3, 0.32), (0, 0, 0.01))
        for x in range(-20, 21, 3): box((0.1, 4, 0.01), WHITE, (x, 4, 0.02))
        st = empty("storefront", None, (0, 24, 0)); box((30, 6, 6), (0.85, 0.82, 0.72), (0, 0, 3), st); box((30.4, 6.4, 0.8), (0.2, 0.55, 0.3), (0, 0, 6.2), st)
        text("GROCERY", 1.6, WHITE, (0, -3.3, 6.2), st, extrude=0.06)
        for x in (-8, 8): car((x, 4, 0), 0, color=[(0.2, 0.4, 0.8), (0.8, 0.8, 0.82)][x > 0])
        D = dale((0, 0, 0), 180); walk(D, 1, f(0.4), (0, 8, 0), (1.5, 1, 0), step=8)
        bg = empty("bag", D["hands"][1], (0, 0, -0.2)); box((0.5, 0.35, 0.6), (0.85, 0.75, 0.55), (0, 0, 0), bg)
        face(D, 0, f(0.55)); expr(D, f(0.6), eyes="wide", mouth="open")
        tb = bubble("MILK.", (1.5, 0.6, 3.4), col=MILKB, w=1.0, h=0.5, ts=0.3); appear_at(tb, f(0.65))
        caps3("OUT IN THE\nPARKING LOT", "HE FORGOT THE\nONE THING", "MILK", (WHITE, YEL, (0.6, 0.8, 1.0)), cuts=(0.3, 0.62))
        cam_key(c, 1, (3, -8, 3), (1, 4, 1.8), lens=26); cam_key(c, f(0.55), (2.5, -5, 2.6), (1.5, 1, 2.0), lens=30)
        cam_key(c, N, (2.0, -3.6, 2.4), (1.5, 1, 2.2), lens=34)

    elif name == "back":
        store(); counter(); pv, sb, sm = exp_sign()
        D = dale((0, 0, 0), 90); walk(D, 1, int(N * 0.8), (-9, -1.6, 0), (-3.2, -1.6, 0), step=8)
        arms(D, 1, l=(70, 10), r=(70, 10))
        hold = empty("hold", D["torso"], (0, -0.7, 0.3))
        item("milk", (-0.3, 0, 0), 0.6, parent=hold); box((0.4, 0.2, 0.5), (0.9, 0.3, 0.2), (0.15, 0, 0.15), hold)
        rnd = random.Random(3)
        for k in range(9):
            box((0.22, 0.2, 0.25), rnd.choice([(0.1, 0.4, 0.8), YEL, (0.2, 0.6, 0.25), ORNG, WHITE]), (-0.35 + (k % 3) * 0.3, rnd.uniform(-0.1, 0.1), 0.45 + (k // 3) * 0.27), hold)
        nn = text("+ 9 OTHER\nTHINGS", 0.25, YEL, (-4.5, -1.8, 3.0), extrude=0.02); appear_at(nn, f(0.45))
        caps3("GRABS THE MILK", "A BAG OF CHIPS\nAND NINE OTHER THINGS", "STRAIGHT TO THE\nEXPRESS LANE", ((0.6, 0.8, 1.0), YEL, WHITE), cuts=(0.25, 0.6))
        cam_key(c, 1, (-4, -6.5, 2.6), (-7, -1.6, 1.6), lens=26); cam_key(c, N, (-1.0, -6.5, 2.8), (-2.0, -0.8, 1.8), lens=24)

    h.finalize_caps()
    bpy.context.scene.frame_set(1)
    return N


if __name__ == "__main__":
    k = int(sys.argv[1]); N = int(sys.argv[2]); out = sys.argv[3]
    build(SHOTS[k][1], N)
    from kit import render_frames
    render_frames(out, N)
