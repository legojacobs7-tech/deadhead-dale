"""Episode 67: The Food Truck (random pick 2026-12-19-A)."""
import sys, random, math
sys.path.insert(0, "/home/claude/deadhead-dale/studio")

S = [l for l in '''Dale's in line at a food truck in Ocala, Florida, for one goddamn taco.
The truck is called Lil' Ricky's, and it's alive, and it keeps revving its engine at Dale's semi across the lot like a horny little shit.
The cook in the window is a pelican, and he takes every order in his beak and swallows it, the greedy bastard.
The menu has one item. It says TACO, and under that, in tiny letters, PROBABLY. Real fucking confidence.
Dale finally gets to the window, and the pelican says, we're out, pal, and slams the window shut on his mustache.
Then Lil' Ricky honks twice and peels out of the lot with Dale still stuck in the window by his goddamn face.
Now Dale's flapping off the side of a food truck on the interstate at seventy miles an hour, yelling every swear word he knows, and a couple brand-new ones.
They pass Dale's own semi going the other way, and nobody's driving it, and it's chasing Lil' Ricky like a lovesick dumbass.
Inside, the pelican flips the sign from PROBABLY to DEFINITELY and starts cooking, and it smells incredible, which pisses Dale off even more.
At a red light in Gainesville, the window cracks open, and the pelican hands Dale a taco. Just hands it to him. While he's still stuck by the mustache.
It's the best taco Dale has ever eaten, and he cries, a big hairy man, crying on the side of a food truck at a red light like a goddamn baby.
The pelican says, that'll be fourteen dollars. Fourteen dollars for one taco, you feathery crook.
Dale pays. Lil' Ricky turns around, drives back to Ocala, and parks in the exact same spot like nothing happened, the lying piece of shit.
Dale's semi pulls in next to him, and the two trucks just idle there, not making eye contact, like a couple of exes at a damn funeral.
The window lets go of his mustache, and Dale stands up, and he's starving again, because it was one fucking taco.
So he walks to the back of the line.'''.split("\n")]

SHOTS = list(enumerate(['line', 'ricky', 'pelican', 'menu', 'out', 'peel', 'highway', 'semi', 'cooking', 'redlight',
                        'cries', 'fourteen', 'back', 'exes', 'starving', 'backofline']))

SFX = {"line": [(0.3, "crowd", 0.3), (0.75, "growl", 0.4)],
       "ricky": [(0.25, "truckstart", 0.5), (0.7, "horn", 0.4)],
       "pelican": [(0.35, "pelicangulp", 0.7), (0.75, "pelicangulp", 0.5)],
       "menu": [(0.45, "pageflip", 0.4), (0.85, "rimshot", 0.3)],
       "out": [(0.6, "windowslam", 0.8)],
       "peel": [(0.15, "peelout", 0.8)],
       "highway": [(0.02, "highwaywind", 0.6), (0.6, "beep", 0.3)],
       "semi": [(0.2, "horn", 0.4), (0.6, "kiss", 0.4)],
       "cooking": [(0.12, "signflip", 0.5), (0.35, "tacogrill", 0.7), (0.85, "growl", 0.3)],
       "redlight": [(0.1, "brakefail", 0.3), (0.45, "squeak", 0.4), (0.8, "chomp", 0.5)],
       "cries": [(0.2, "choir", 0.4), (0.6, "sob", 0.6)],
       "fourteen": [(0.3, "cha", 0.5), (0.75, "trombone", 0.3)],
       "back": [(0.1, "receipt", 0.3), (0.4, "tirekick", 0.3), (0.8, "slam", 0.3)],
       "exes": [(0.25, "dieselsnore", 0.4), (0.7, "organ", 0.3)],
       "starving": [(0.15, "squeak", 0.3), (0.6, "firetruckbelly", 0.5)],
       "backofline": [(0.2, "steps", 0.4), (0.8, "slowclap", 0.3)]}
SFX = {k: [x for x in v if x[2] > 0] for k, v in SFX.items()}

INK = (0.08, 0.08, 0.1); GOLD = (0.95, 0.75, 0.15); RED = (0.85, 0.1, 0.08); YEL = (0.98, 0.82, 0.15); ORNG = (0.95, 0.5, 0.1)
TEAL = (0.15, 0.65, 0.65); PINK = (0.98, 0.55, 0.7); DARK = (0.1, 0.08, 0.08); GLASS = (0.55, 0.75, 0.9); PEL = (0.92, 0.9, 0.85)
BEAK = (0.98, 0.65, 0.2); TACO = (0.95, 0.8, 0.35); LET = (0.3, 0.75, 0.3); MEAT = (0.5, 0.25, 0.12); TEAR = (0.4, 0.7, 1.0)
SKY = (0.55, 0.78, 0.98); GREEN = (0.25, 0.6, 0.3)


def build(name, N):
    import bpy
    from kit import (reset, person, cam_key, arms, walk, expr, talk, face, hide_from, K, box, ball, cyl, cone, plane, text, empty,
                     R, WHITE, BLACK, SKIN, BROWN, MOUTH, sign, confetti, semi, highway, outdoor, trucker, shake, cry)
    from common import tools
    h = tools(N); f = h.f; appear_at = h.appear_at; caps3 = h.caps3; mouth_go = h.mouth_go
    facebits = h.facebits; hop = h.hop; puff = h.puff; sparks = h.sparks; drips = h.drips; bubble = h.bubble; c = None

    # ------------------------------------------------------------ props
    def lot(exp=0.95):
        reset(SKY); bpy.context.scene.view_settings.exposure = exp; outdoor()
        for k in range(5): x = -18 + k * 9; cyl(0.25, 5, (0.4, 0.25, 0.1), (x, 22, 2.5), verts=6); [box((2.6, 0.3, 0.5), GREEN, (x + math.cos(a) * 1.2, 22, 5.1 + math.sin(a) * 0.3), rot=(0, a, 0)) for a in (0.3, 1.6, 2.9)]
        sign("OCALA, FL", (-9, 14, 3.4), size=(3.0, 0.15, 0.8), color=GREEN, tcol=WHITE, tsize=0.5)

    def foodtruck(loc, rot=0, menu2=False, open_=True, brow=None):
        g = empty("ft", None, loc); g.rotation_euler = (0, 0, R(rot))
        box((6, 2.6, 0.1), (0.3, 0.3, 0.32), (0, 0, 0.65), g); box((6, 0.1, 2.8), TEAL, (0, 1.25, 2.0), g); box((6.2, 2.8, 0.14), WHITE, (0, 0, 3.45), g)
        for x in (-3, 3): box((0.1, 2.6, 2.8), TEAL, (x, 0, 2.0), g)
        box((6, 0.1, 1.35), TEAL, (0, -1.25, 1.33), g); box((6, 0.1, 0.42), TEAL, (0, -1.25, 3.2), g)
        box((2.6, 0.1, 1.0), TEAL, (-1.7, -1.25, 2.5), g); box((1.6, 0.1, 1.0), TEAL, (2.2, -1.25, 2.5), g)
        box((5.8, 0.05, 2.7), DARK, (0, 1.18, 2.0), g); box((1.9, 0.45, 0.08), (0.75, 0.75, 0.78), (0.5, -1.45, 2.0), g)
        box((2.4, 1.0, 0.06), RED, (0.5, -1.8, 3.4), g, rot=(R(-15), 0, 0))
        for k in range(4): box((0.3, 0.05, 0.6), WHITE, (-0.4 + k * 0.6, -2.28, 3.27), g, rot=(R(-15), 0, 0))
        text("LIL' RICKY'S", 0.3, YEL, (-1.6, -1.32, 3.2), g, extrude=0.01)
        sh = empty("shutter", g, (0.5, -1.32, 3.0)); box((1.85, 0.05, 1.0), (0.7, 0.72, 0.75), (0, 0, -0.5), sh)
        sh.rotation_euler = (R(-100) if open_ else 0, 0, 0)
        mb = empty("menu", g, (2.2, -1.33, 2.5)); box((1.3, 0.05, 0.95), INK, (0, 0, 0), mb)
        text("TACO", 0.3, WHITE, (0, -0.04, 0.15), mb, extrude=0.01)
        m1 = text("probably", 0.12, YEL, (0, -0.04, -0.2), mb, extrude=0.005); m2 = text("DEFINITELY", 0.17, (0.4, 1.0, 0.5), (0, -0.04, -0.22), mb, extrude=0.005)
        if menu2: m1.scale = (0, 0, 0)
        else: m2.scale = (0, 0, 0)
        box((1.4, 2.4, 2.0), TEAL, (-3.7, 0, 1.6), g); box((0.06, 2.0, 0.8), GLASS, (-4.41, 0, 2.1), g); box((0.6, 2.4, 0.8), TEAL, (-4.6, 0, 1.0), g)
        for x in (-4.92,): [box((0.05, 0.4, 0.25), (1, 0.95, 0.6), (x, y, 1.15), g) for y in (-0.8, 0.8)]
        for x in (-3.6, 2.0):
            for y in (-1.25, 1.25): cyl(0.5, 0.35, BLACK, (x, y, 0.5), g, rot=(R(90), 0, 0), verts=12)
        m = facebits(g, (-3.7, -1.24, 2.0), s=1.0, brow=brow)
        return dict(root=g, shutter=sh, menu=mb, m1=m1, m2=m2, mouth=m)

    def shut(T, fr, open_=False):
        K(T["shutter"], "rotation_euler", fr - 2, (R(-100) if open_ else 0, 0, 0) if False else tuple(T["shutter"].rotation_euler), "CONSTANT")
        K(T["shutter"], "rotation_euler", fr, (R(-100) if open_ else R(-8), 0, 0))

    def pelican(loc, parent=None, rot=180, s=1.0):
        g = empty("pel", parent, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s,) * 3
        ball((0.7, 0.8, 0.8), PEL, (0, 0, 0), g); nk = empty("pn", g, (0, -0.15, 0.35)); [ball((0.22, 0.22, 0.25), PEL, (0, 0, 0.15 * k), nk) for k in range(3)]
        hd = empty("ph", nk, (0, -0.1, 0.5)); ball((0.38, 0.42, 0.36), PEL, (0, 0, 0), hd)
        for x in (-0.12, 0.12): box((0.05, 0.05, 0.06), BLACK, (x, -0.18, 0.06), hd)
        cyl(0.2, 0.3, WHITE, (0, 0.02, 0.32), hd, verts=10); ball((0.5, 0.45, 0.25), WHITE, (0, 0.02, 0.5), hd)
        box((0.14, 0.75, 0.06), BEAK, (0, -0.55, -0.02), hd); jaw = empty("jaw", hd, (0, -0.15, -0.06)); ball((0.18, 0.75, 0.3), (0.95, 0.75, 0.45), (0, -0.4, -0.08), jaw)
        wg = empty("wing", g, (0.35, -0.1, 0.1)); box((0.12, 0.5, 0.6), PEL, (0, 0, -0.15), wg)
        return dict(root=g, head=hd, jaw=jaw, neck=nk, wing=wg)

    def yap(P, f0, f1, rate=4):
        for j, fr in enumerate(range(f0, f1, rate)): K(P["jaw"], "rotation_euler", fr, (R(20 if j % 2 else 0), 0, 0), "CONSTANT")
        K(P["jaw"], "rotation_euler", f1, (0, 0, 0), "CONSTANT")

    def taco(loc, parent=None, s=1.0):
        g = empty("taco", parent, loc); g.scale = (s,) * 3
        cyl(0.3, 0.12, TACO, (0, 0, 0), g, rot=(R(90), 0, 0), verts=12); box((0.5, 0.1, 0.12), LET, (0, 0, 0.2), g); box((0.4, 0.09, 0.08), MEAT, (0, 0, 0.12), g)
        box((0.7, 0.14, 0.36), (0, 0, 0), (0, 0, -0.2), g).hide_render = True
        return g

    def stuck_dale(T, rot_y=85, loc=(0.5, -1.45, 2.0)):
        pv = empty("pivot", T["root"], loc); pv.rotation_euler = (0, R(rot_y), R(180))
        D = person("dale"); D["root"].parent = pv; D["root"].location = (0, 0.42, -1.96)
        return pv, D

    def flap(pv, D, f0, f1, base=85, rate=3):
        for j, fr in enumerate(range(f0, f1, rate)):
            K(pv, "rotation_euler", fr, (R(6 if j % 2 else -6), R(base + (6 if j % 2 else -4)), R(180)))
            a = 20 if j % 2 else -20
            K(D["legs"][0], "rotation_euler", fr, (R(a), 0, 0)); K(D["legs"][1], "rotation_euler", fr, (R(-a), 0, 0))
            arms(D, fr, l=(150 + a, 20), r=(150 - a, -20))

    def dale(loc, rot=0):
        D = person("dale"); D["root"].location = loc; face(D, rot); return D

    def stoplight(loc, col="red"):
        g = empty("sl", None, loc); cyl(0.12, 5.0, (0.3, 0.3, 0.32), (0, 0, 2.5), g, verts=6); box((0.6, 0.5, 1.6), YEL, (0, 0, 5.4), g)
        for k, cc in enumerate([RED, YEL, (0.2, 0.9, 0.3)]):
            on = ["red", "yellow", "green"][k] == col
            cyl(0.2, 0.05, cc if on else (0.2, 0.2, 0.2), (0, -0.27, 5.9 - k * 0.5), g, rot=(R(90), 0, 0), verts=10)
        return g

    def swears(f0, f1, origin_at, seed=3, n=8):
        rnd = random.Random(seed)
        for k in range(n):
            a = f0 + k * max(1, (f1 - f0) // n); origin = origin_at(a)
            o = text(rnd.choice(["#@$%!", "&*%#", "$#!@", "%@#&*!"]), 0.35, rnd.choice([RED, YEL, WHITE]), origin, rot=(R(90), 0, R(90)), extrude=0.02)
            K(o, "scale", 1, (0, 0, 0), "CONSTANT"); K(o, "scale", a, (1, 1, 1), "CONSTANT"); K(o, "location", a, origin, "LINEAR")
            K(o, "location", min(f1, a + 24), (origin[0] + rnd.uniform(-0.5, 0.5), origin[1] + rnd.uniform(1.5, 4), origin[2] + rnd.uniform(0, 1.5)), "LINEAR"); K(o, "scale", min(f1, a + 24), (0, 0, 0), "LINEAR")

    # ------------------------------------------------------------ shots
    if name == "line":
        lot(); T = foodtruck((0, 4, 0)); P = pelican((0.5, 3.25, 2.0), None, 0, 0.55)
        for k in range(5): Tk = trucker("t%d" % k, k + 2); Tk["root"].location = (0.5 - k * 0.2, 1.8 - k * 1.3, 0); face(Tk, 180 + (k % 2) * 15)
        D = dale((-0.6, -5.6, 0), 160); K(D["neck"], "rotation_euler", f(0.6), (R(10), 0, R(-15)))
        tc = taco((-0.4, -6.0, 3.4), None, 1.4); appear_at(tc, f(0.6)); hop(tc, f(0.6), N, h=0.15)
        caps3("A FOOD TRUCK", "OCALA, FLORIDA", "ONE GODDAMN\nTACO", (TEAL, WHITE, GOLD), cuts=(0.3, 0.55))
        cam_key(c, 1, (5.0, -14, 4.0), (0, 0, 2.0), lens=26); cam_key(c, N, (3.0, -11, 3.4), (-0.4, -3, 2.0), lens=26)

    elif name == "ricky":
        lot(); T = foodtruck((0, 4, 0), brow="angry"); Se = semi((11, 6, 0), -90, label="DALE FREIGHT")
        mouth_go(T["mouth"], f(0.1), N, rate=5)
        for j, fr in enumerate(range(f(0.1), N, 6)): K(T["root"], "location", fr, (0 + (0.12 if j % 2 else 0), 4, 0.1 if j % 3 == 0 else 0))
        puff((3.1, 4.6, 0.6), f(0.15), n=10, col=(0.35, 0.35, 0.37), size=0.6, gap=6, life=30, drift=(1.5, 0))
        for k in range(3): ht = text("<3", 0.5, PINK, (4.5 + k * 1.6, 3.0, 3.6 + k * 0.4), extrude=0.03); appear_at(ht, f(0.55) + k * 6)
        nm = sign("LIL' RICKY'S", (-1.0, 2.0, 5.0), size=(3.2, 0.1, 0.7), color=TEAL, tcol=YEL, tsize=0.45); appear_at(nm, f(0.08))
        caps3("LIL' RICKY'S", "IT'S ALIVE", "LIKE A HORNY\nLITTLE SHIT", (YEL, TEAL, PINK), cuts=(0.25, 0.5))
        cam_key(c, 1, (3.0, -12, 4.0), (3.0, 4, 2.0), lens=24); cam_key(c, N, (4.5, -10, 3.4), (5.0, 4, 2.0), lens=24)

    elif name == "pelican":
        lot(); T = foodtruck((0, 4, 0)); P = pelican((0.5, 3.25, 2.0), None, 0, 0.55)
        for k in range(3):
            sl = box((0.3, 0.02, 0.4), WHITE, (0.5, 2.0, 2.4)); a = f(0.15) + k * int(N * 0.25)
            K(sl, "scale", 1, (0, 0, 0), "CONSTANT"); K(sl, "scale", a, (0.3, 0.02, 0.4), "CONSTANT"); K(sl, "location", a, (0.5, 1.6, 2.3), "LINEAR"); K(sl, "location", a + 10, (0.5, 2.85, 2.75), "LINEAR"); K(sl, "scale", a + 11, (0, 0, 0), "CONSTANT")
            yap(P, a + 8, a + 20, rate=3); K(P["neck"], "rotation_euler", a + 12, (R(-25), 0, 0)); K(P["neck"], "rotation_euler", a + 20, (0, 0, 0))
        Tk = trucker("t0", 3); Tk["root"].location = (-1.0, 1.6, 0); face(Tk, 160); arms(Tk, f(0.12), l=(5, 5), r=(80, -5))
        caps3("THE COOK:\nA PELICAN", "SWALLOWS EVERY\nORDER", "THE GREEDY\nBASTARD", (WHITE, BEAK, RED), cuts=(0.3, 0.62))
        cam_key(c, 1, (1.8, -2.6, 3.6), (0.5, 2.8, 2.6), lens=28); cam_key(c, N, (1.2, -1.4, 3.4), (0.5, 2.8, 2.7), lens=30)

    elif name == "menu":
        lot(); T = foodtruck((0, 4, 0))
        mg = text("(tiny)", 0.12, WHITE, (2.9, 2.6, 2.3), extrude=0.005); appear_at(mg, f(0.5))
        caps3("ONE ITEM: TACO", "IN TINY\nLETTERS:\nPROBABLY", "REAL FUCKING\nCONFIDENCE", (WHITE, YEL, RED), cuts=(0.35, 0.7))
        cam_key(c, 1, (2.6, -4.2, 2.8), (2.2, 2.6, 2.4), lens=30); cam_key(c, f(0.45), (2.3, -2.6, 2.6), (2.2, 2.6, 2.35), lens=30); cam_key(c, N, (2.3, -2.4, 2.6), (2.2, 2.6, 2.35), lens=30)

    elif name == "out":
        lot(); T = foodtruck((0, 4, 0)); P = pelican((0.5, 3.25, 2.0), None, 0, 0.55)
        D = dale((0.5, 1.6, 0), 180); walk(D, 1, f(0.2), (0.5, -1.0, 0), (0.5, 2.3, 0), step=6); face(D, 180, f(0.2))
        yap(P, f(0.3), f(0.5)); bu = bubble("WE'RE OUT, PAL.", (-0.4, 2.4, 3.9), col=INK, w=2.6, h=0.7, ts=0.3); appear_at(bu, f(0.3)); hide_from(bu, f(0.6))
        sl = f(0.6); K(T["shutter"], "rotation_euler", sl - 3, (R(-100), 0, 0)); K(T["shutter"], "rotation_euler", sl, (R(-6), 0, 0))
        expr(D, sl + 1, eyes="wide", mouth="huge"); sparks(sl, sl + 14, (0.5, 2.6, 2.0), n=12, color=YEL, spread=1.0, size=0.08)
        ow = text("OW!", 0.5, RED, (1.8, 2.0, 3.4), extrude=0.03); appear_at(ow, sl + 2)
        caps3("DALE FINALLY\nGETS TO THE WINDOW", "WE'RE OUT, PAL", "SLAMS IT SHUT ON\nHIS MUSTACHE", (WHITE, YEL, RED), cuts=(0.3, 0.58))
        cam_key(c, 1, (4.4, -3.4, 3.0), (0.5, 2.6, 2.0), lens=28); cam_key(c, N, (3.8, -1.8, 2.8), (0.5, 2.6, 2.1), lens=30)

    elif name == "peel":
        lot(); T = foodtruck((0, 4, 0), open_=False); T["shutter"].rotation_euler = (R(-6), 0, 0); pv, D = stuck_dale(T, rot_y=0)
        hk = [f(0.08), f(0.18)]
        for a in hk: ho = text("HONK", 0.5, YEL, (-4.5, 2.4, 3.2), extrude=0.03); appear_at(ho, a); hide_from(ho, a + 6)
        go = f(0.3); K(T["root"], "location", go, (0, 4, 0)); K(T["root"], "location", N, (-26, 4, 0)); K(pv, "rotation_euler", go, (0, 0, R(180))); K(pv, "rotation_euler", go + 10, (0, R(85), R(180)))
        flap(pv, D, go + 10, N); puff((3.0, 4.6, 0.4), go, n=10, col=(0.3, 0.3, 0.32), size=0.8, gap=3, life=24, drift=(2, 0))
        for k in range(6): sk = box((1.0, 0.2, 0.02), BLACK, (1 - k * 1.2, 2.75 + (k % 2) * 2.5, 0.03)); appear_at(sk, go + k * 3)
        caps3("LIL' RICKY\nHONKS TWICE", "AND PEELS OUT", "STILL STUCK BY\nHIS GODDAMN FACE", (YEL, TEAL, RED), cuts=(0.25, 0.48))
        cam_key(c, 1, (2.0, -10, 3.6), (0, 3, 2.0), lens=26); cam_key(c, go, (2.0, -10, 3.6), (0, 3, 2.0), lens=26); cam_key(c, N, (-8.0, -12, 4.0), (-14, 3, 2.0), lens=24)

    elif name == "highway":
        reset(SKY); bpy.context.scene.view_settings.exposure = 0.95; highway()
        T = foodtruck((-3.4, 20, 0), 90); pv, D = stuck_dale(T); flap(pv, D, 1, N, rate=3)
        [K(T["root"], "location", fr, (-3.4, 20 - 80 * (fr - 1) / max(1, N - 1), 0), "LINEAR") for fr in list(range(1, N + 1, 6)) + [N]]
        cam = bpy.context.scene.camera
        sp = sign("70", (7.5, -20, 2.8), size=(1.0, 0.1, 1.2), color=WHITE, tcol=INK, tsize=0.6, rot=(0, 0, R(90)))
        caps3("FLAPPING OFF THE\nSIDE OF A FOOD\nTRUCK", "SEVENTY MILES\nAN HOUR", "EVERY SWEAR WORD\nHE KNOWS", (TEAL, WHITE, RED), cuts=(0.3, 0.55))
        for fr in range(1, N + 1, 6):
            y = 20 - 80 * (fr - 1) / max(1, N - 1); cam_key(c, fr, (3.6, y - 2.2, 3.0), (-1.9, y + 1.5, 2.2), lens=26, kind="LINEAR")
        swears(f(0.55), N, lambda a: (-1.2, 20 - 80 * (a - 1) / max(1, N - 1) - 1.0, 3.0), n=10)

    elif name == "semi":
        reset(SKY); bpy.context.scene.view_settings.exposure = 0.95; highway()
        T = foodtruck((-3.4, 10, 0), 90); pv, D = stuck_dale(T); flap(pv, D, 1, N, rate=3)
        [K(T["root"], "location", fr, (-3.4, 10 - 40 * (fr - 1) / max(1, N - 1), 0), "LINEAR") for fr in list(range(1, N + 1, 6)) + [N]]
        Se = semi((3.4, -50, 0), 180, label="DALE FREIGHT"); K(Se, "location", 1, (3.4, -50, 0), "LINEAR"); K(Se, "location", f(0.45), (3.4, -8, 0), "LINEAR")
        K(Se, "rotation_euler", f(0.45), (0, 0, R(180))); K(Se, "rotation_euler", f(0.55), (0, 0, R(0))); K(Se, "location", N, (-3.4, -16, 0), "LINEAR")
        em = sign("NOBODY\nDRIVING", (3.4, -22, 6.0), size=(2.2, 0.1, 0.9), color=WHITE, tcol=RED, tsize=0.3); appear_at(em, f(0.25)); hide_from(em, f(0.45))
        for k in range(4): ht = text("<3", 0.6, PINK, (-2.0, -22 + k * 2.5, 5.0 + k * 0.4), rot=(R(90), 0, R(90)), extrude=0.03); appear_at(ht, f(0.6) + k * 5)
        caps3("DALE'S OWN SEMI\nGOING THE OTHER WAY", "NOBODY'S\nDRIVING IT", "LIKE A LOVESICK\nDUMBASS", (RED, WHITE, PINK), cuts=(0.3, 0.55))
        cam_key(c, 1, (16, -14, 8.0), (0, -8, 1.8), lens=22); cam_key(c, N, (16, -22, 8.0), (-1, -18, 1.8), lens=22)

    elif name == "cooking":
        reset(SKY); bpy.context.scene.view_settings.exposure = 0.95; highway(); T = foodtruck((0, 0, 0), 0, open_=True)
        P = pelican((0.5, -0.75, 2.0), None, 0, 0.55); pv, D = stuck_dale(T)
        T["shutter"].rotation_euler = (R(-6), 0, 0); flap(pv, D, 1, N, rate=3)
        fl = f(0.12); K(T["m1"], "scale", 1, (1, 1, 1), "CONSTANT"); K(T["m1"], "scale", fl, (0, 0, 0), "CONSTANT"); K(T["m2"], "scale", 1, (0, 0, 0), "CONSTANT"); K(T["m2"], "scale", fl, (1, 1, 1), "CONSTANT")
        K(T["menu"], "rotation_euler", fl - 4, (0, 0, 0)); K(T["menu"], "rotation_euler", fl + 2, (0, R(360), 0))
        puff((0.5, -1.4, 3.0), f(0.35), n=14, col=(0.9, 0.9, 0.85), size=0.4, gap=5, life=28, rise=1.2, drift=(3.0, 0))
        for k in range(3): w = text("~", 0.6, (0.85, 0.75, 0.5), (1.5 + k * 0.6, -1.6, 2.8 + k * 0.3), extrude=0.02); appear_at(w, f(0.55) + k * 5)
        ang = text("!!", 0.5, RED, (3.0, -2.0, 2.6), extrude=0.02); appear_at(ang, f(0.8))
        for j, fr in enumerate(range(f(0.35), N, 6)): K(P["wing"], "rotation_euler", fr, (R(40 if j % 2 else -10), 0, 0))
        caps3("PROBABLY ->\nDEFINITELY", "IT SMELLS\nINCREDIBLE", "PISSES DALE OFF\nEVEN MORE", ((0.4, 1.0, 0.5), BEAK, RED), cuts=(0.3, 0.62))
        cam_key(c, 1, (-3.4, -6.0, 3.6), (1.2, -1.2, 2.6), lens=26); cam_key(c, N, (-3.0, -5.2, 3.4), (1.4, -1.2, 2.6), lens=26)

    elif name == "redlight":
        lot(); sign("GAINESVILLE", (-9, 14, 3.4), size=(3.6, 0.15, 0.8), color=GREEN, tcol=WHITE, tsize=0.5); stoplight((-6.5, 1.0, 0))
        T = foodtruck((0, 4, 0)); pv, D = stuck_dale(T, rot_y=40); P = pelican((0.5, 3.25, 2.0), None, 0, 0.55)
        op = f(0.15); K(T["shutter"], "rotation_euler", 1, (R(-6), 0, 0)); K(T["shutter"], "rotation_euler", op, (R(-30), 0, 0))
        tc = taco((0.5, 2.6, 2.2), None, 0.8); appear_at(tc, f(0.4)); K(tc, "location", f(0.4), (0.5, 2.9, 2.2)); K(tc, "location", f(0.55), (0.5, 2.3, 2.3))
        for j, fr in enumerate(range(f(0.6), N, 4)): K(D["neck"], "rotation_euler", fr, (R(8 if j % 2 else 0), 0, 0))
        caps3("A RED LIGHT IN\nGAINESVILLE", "THE PELICAN\nHANDS DALE A TACO", "STILL STUCK BY\nTHE MUSTACHE", (RED, GOLD, WHITE), cuts=(0.25, 0.62))
        cam_key(c, 1, (-4.5, -8.0, 3.8), (-2.0, 2.5, 2.8), lens=24); cam_key(c, N, (-3.0, -6.0, 3.4), (-0.5, 2.6, 2.4), lens=24)

    elif name == "cries":
        lot(0.95); T = foodtruck((0, 4, 0)); T["shutter"].rotation_euler = (R(-30), 0, 0); pv, D = stuck_dale(T, rot_y=40)
        D2 = person("dale", tears=True); D2["root"].parent = pv; D2["root"].location = (0, 0.42, -1.96); D["root"].scale = (0, 0, 0)
        cry(D2, f(0.3), N); expr(D2, f(0.3), eyes="closed", mouth="open"); arms(D2, 1, l=(120, 0), r=(120, 0))
        tc = taco((0, -0.3, 0.1), D2["hands"][1], 0.8)
        gl = [cone(0.2, 0.0, 0.5, GOLD, (0.5 + math.cos(a) * 1.2, 2.3, 2.3 + math.sin(a) * 1.2), rot=(R(90), a, 0), verts=4) for a in [k * 0.8 for k in range(8)]]
        [appear_at(o, f(0.08)) for o in gl]; stoplight((-3.5, 1.0, 0))
        caps3("BEST TACO\nDALE HAS EVER\nEATEN", "A BIG HAIRY MAN,\nCRYING", "LIKE A\nGODDAMN BABY", (GOLD, WHITE, TEAR), cuts=(0.32, 0.65))
        cam_key(c, 1, (2.4, -3.0, 3.0), (0.5, 2.0, 1.9), lens=30); cam_key(c, N, (1.8, -2.2, 2.6), (0.5, 2.2, 1.9), lens=30)

    elif name == "fourteen":
        lot(); T = foodtruck((0, 4, 0)); T["shutter"].rotation_euler = (R(-30), 0, 0); pv, D = stuck_dale(T, rot_y=40); P = pelican((0.5, 3.25, 2.0), None, 0, 0.55)
        yap(P, f(0.03), f(0.3)); bl = sign("$14.00", (-1.4, 2.6, 4.2), size=(2.0, 0.1, 0.8), color=WHITE, tcol=RED, tsize=0.55); appear_at(bl, f(0.1))
        ft = text("FEATHERY\nCROOK", 0.35, YEL, (2.4, 2.2, 3.8), extrude=0.03); appear_at(ft, f(0.75))
        caps3("THAT'LL BE\nFOURTEEN DOLLARS", "FOR ONE TACO", "YOU FEATHERY\nCROOK", (WHITE, GOLD, YEL), cuts=(0.4, 0.65))
        cam_key(c, 1, (-2.8, -3.2, 3.6), (-0.2, 2.6, 2.9), lens=26); cam_key(c, N, (-2.4, -2.6, 3.5), (0.0, 2.6, 2.9), lens=26)

    elif name == "back":
        lot(); T = foodtruck((0, 4, 0)); T["shutter"].rotation_euler = (R(-6), 0, 0); pv, D = stuck_dale(T, rot_y=0)
        pa = f(0.12); dl = text("$14", 0.35, GREEN, (1.2, 2.0, 2.4), extrude=0.02); appear_at(dl, f(0.03)); hide_from(dl, pa)
        K(T["root"], "location", f(0.2), (-30, 4, 0)); K(T["root"], "location", f(0.75), (0, 4, 0)); K(T["root"], "location", 1, (-30, 4, 0), "CONSTANT")
        K(pv, "rotation_euler", f(0.7), (0, R(70), R(180))); K(pv, "rotation_euler", f(0.78), (0, 0, R(180)))
        sp = sign("SAME SPOT", (4.2, 2.0, 3.6), size=(2.4, 0.1, 0.6), color=WHITE, tcol=INK, tsize=0.36); appear_at(sp, f(0.8))
        whistle = text("~ la la ~", 0.3, WHITE, (-3.6, 2.2, 3.6), extrude=0.02); appear_at(whistle, f(0.82))
        caps3("DALE PAYS", "BACK TO OCALA,\nSAME EXACT SPOT", "THE LYING\nPIECE OF SHIT", (GREEN, WHITE, RED), cuts=(0.15, 0.7))
        cam_key(c, 1, (4.0, -10, 3.6), (0, 3, 2.0), lens=26); cam_key(c, N, (3.4, -9, 3.4), (0, 3, 2.0), lens=26)

    elif name == "exes":
        lot(); T = foodtruck((0, 4, 0), brow="sad"); T["shutter"].rotation_euler = (R(-6), 0, 0); pv, D = stuck_dale(T, rot_y=0)
        Se = semi((-9, 8, 0), 90, label="DALE FREIGHT"); K(Se, "location", 1, (-40, 8, 0)); K(Se, "location", f(0.3), (-9, 8, 0))
        sm = facebits(Se, (0, -3.1, 2.2), s=1.0, brow="sad"); sm.parent.rotation_euler = (0, 0, 0)
        for j, fr in enumerate(range(1, N, 4)):
            K(T["root"], "location", fr, (0.04 * (j % 2), 4, 0)); K(Se, "location", max(fr, f(0.3)), (-9 + 0.04 * (j % 2), 8, 0)) if fr > f(0.3) else None
        dots = text(". . .", 0.6, WHITE, (-4.5, 5.0, 4.6), extrude=0.02); appear_at(dots, f(0.45))
        caps3("DALE'S SEMI\nPULLS IN", "NOT MAKING\nEYE CONTACT", "LIKE EXES AT A\nDAMN FUNERAL", (RED, WHITE, (0.7, 0.7, 0.8)), cuts=(0.3, 0.6))
        cam_key(c, 1, (-2.0, -10, 4.2), (-4, 5, 2.2), lens=24); cam_key(c, N, (-3.0, -9, 4.0), (-4, 5, 2.2), lens=24)

    elif name == "starving":
        lot(); T = foodtruck((0, 4, 0)); T["shutter"].rotation_euler = (R(-6), 0, 0)
        D = dale((0.5, 2.18, 0), 180); lt = f(0.12); K(T["shutter"], "rotation_euler", lt, (R(-100), 0, 0))
        K(D["root"], "location", lt, (0.5, 2.18, 0)); K(D["root"], "location", lt + 8, (0.5, 0.8, 0)); K(D["root"], "rotation_euler", lt + 8, (0, 0, R(180))); K(D["root"], "rotation_euler", f(0.3), (0, 0, 0))
        bl = f(0.55); [K(D["belly"], "scale", fr, (1.03, 0.81, 0.92) if j % 2 else (0.95, 0.75, 0.85)) for j, fr in enumerate(range(bl, N, 4))]
        gr = text("GRRRMMBL", 0.4, ORNG, (1.6, 0.0, 1.6), extrude=0.03); appear_at(gr, bl); expr(D, bl, eyes="wide")
        caps3("THE WINDOW LETS\nGO OF HIS MUSTACHE", "DALE IS\nSTARVING AGAIN", "IT WAS ONE\nFUCKING TACO", (WHITE, ORNG, RED), cuts=(0.3, 0.62))
        cam_key(c, 1, (2.2, -4.4, 2.8), (0.5, 1.5, 2.0), lens=28); cam_key(c, N, (1.6, -3.4, 2.4), (0.5, 0.8, 1.6), lens=28)

    elif name == "backofline":
        lot(); T = foodtruck((0, 4, 0)); P = pelican((0.5, 3.25, 2.0), None, 0, 0.55)
        for k in range(6): Tk = trucker("t%d" % k, k + 5); Tk["root"].location = (0.5 - k * 0.15, 1.8 - k * 1.3, 0); face(Tk, 180)
        D = dale((-1.8, 0.0, 0), 160); walk(D, 1, f(0.8), (-1.8, 0.0, 0), (-0.4, -7.2, 0), step=6); face(D, 180, f(0.82))
        caps3("SO HE WALKS", "TO THE BACK", "OF THE LINE", (WHITE, YEL, TEAL), cuts=(0.35, 0.68))
        cam_key(c, 1, (6.0, -12, 4.4), (-0.5, -2, 1.8), lens=26); cam_key(c, N, (6.0, -14, 4.6), (-0.4, -4, 1.8), lens=26)

    h.finalize_caps()
    bpy.context.scene.frame_set(1)
    return N


if __name__ == "__main__":
    k = int(sys.argv[1]); N = int(sys.argv[2]); out = sys.argv[3]
    build(SHOTS[k][1], N)
    from kit import render_frames
    render_frames(out, N)
