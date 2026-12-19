"""Episode 57: Denise (random pick 2026-12-15-A)."""
import sys, random, math
sys.path.insert(0, "/home/claude/deadhead-dale/studio")

S = [l for l in '''Dale's at a coffee shop in Savannah, ordering one small black coffee, and they write Denise on the goddamn cup.
He says, it's Dale. The kid says, that's what I put, Denise.
The espresso machine screams DENISE, and eleven ostriches by the window look up and go, oh my God, bitch, you made it.
It's Denise's birthday. They've got a cake. They've got a fucking slideshow.
Every picture is Dale. Dale as a bridesmaid. Dale punching a dolphin. Dale's never even been to the damn beach.
He checks his wallet. The license says Denise, five foot two, and the photo looks amazing.
His phone rings, and a man says, where the hell are you, doctor, the patient's on his way in.
The ostriches clear off the pastry table, and somebody hands Dale a butter knife.
The patient is a six-foot blueberry muffin with chest pains, and he's scared shitless.
Dale says, I don't know shit about muffins. Then his hands just start doing it, and it's beautiful.
He pulls out one bad blueberry. It has a mustache. Nobody says a damn word.
The muffin lives, and his wife calls Dale the best goddamn surgeon in Georgia.
Then the door opens, and there's the real Denise: tiny, furious, holding a cup that says Dale.
She's been Dale all morning. She says, your truck smells like feet, and your knees are absolute horseshit.
They trade cups, real slow, like a hostage swap.
The ostriches leave with her, and not one of those bitches says goodbye.
Dale takes a sip. It's lavender oat milk, and it tastes like a candle's ass.
So he gets back in line, and practices it under his breath: Dale. D, A, L, E.'''.split("\n")]

SHOTS = list(enumerate(['order', 'kid', 'ostriches', 'cake', 'slides', 'license', 'phone', 'clear', 'muffin', 'surgery', 'berry', 'lives',
                        'door', 'insult', 'swap', 'leave', 'sip', 'line']))

SFX = {"order": [(0.02, "bells", 0.0), (0.05, "doorbell", 0.4), (0.8, "marker", 0.8)],
       "kid": [(0.1, "beep", 0.4), (0.8, "trombone", 0.3)],
       "ostriches": [(0.02, "steamscream", 1.0), (0.45, "ostrichparty", 1.0)],
       "cake": [(0.1, "party", 0.6), (0.6, "projector", 0.9), (0.85, "kazoo", 0.4)],
       "slides": [(0.05, "projector", 0.9), (0.3, "projector", 0.9), (0.4, "punch", 0.6), (0.6, "projector", 0.9), (0.75, "whoosh", 0.3)],
       "license": [(0.05, "pocket", 0.5), (0.55, "choir", 0.5)],
       "phone": [(0.02, "ring", 0.8), (0.4, "siren", 0.3)],
       "clear": [(0.05, "glass", 0.7), (0.3, "tableflip", 0.6), (0.75, "ding", 0.3)],
       "muffin": [(0.02, "heartmonitor", 0.8), (0.6, "gasp", 0.5)],
       "surgery": [(0.25, "drumline", 0.4), (0.55, "choir", 0.5)],
       "berry": [(0.05, "squeak", 0.6), (0.4, "countcrickets", 0.6)],
       "lives": [(0.03, "applause", 0.5), (0.5, "ostrichparty", 0.5), (0.8, "kiss", 0.5)],
       "door": [(0.02, "exitdoor", 0.6), (0.3, "doorbell", 0.4), (0.6, "growl", 0.5)],
       "insult": [(0.4, "slam", 0.4), (0.8, "rimshot", 0.4)],
       "swap": [(0.03, "westwind", 0.4), (0.5, "slowmo", 0.6)],
       "leave": [(0.02, "hooves", 0.5), (0.6, "slam", 0.6)],
       "sip": [(0.15, "slurpgag", 1.0), (0.85, "trombone", 0.3)],
       "line": [(0.05, "steps", 0.4), (0.6, "beep", 0.3)]}
SFX = {k: [x for x in v if x[2] > 0] for k, v in SFX.items()}

INK = (0.08, 0.08, 0.1); GOLD = (0.95, 0.75, 0.15); RED = (0.85, 0.12, 0.1); YEL = (0.98, 0.8, 0.1); GREEN = (0.15, 0.55, 0.3); LBLUE = (0.5, 0.75, 1.0)
WALL = (0.85, 0.72, 0.55); FLOOR1 = (0.3, 0.2, 0.14); FLOOR2 = (0.45, 0.3, 0.2); WOOD = (0.55, 0.36, 0.2); WOODD = (0.34, 0.21, 0.13); CHROME = (0.82, 0.86, 0.92)
METAL = (0.7, 0.72, 0.75); GREENAP = (0.12, 0.42, 0.3); CUP = (0.97, 0.96, 0.92); SLEEVE = (0.6, 0.42, 0.25); PINK = (0.98, 0.55, 0.72); LAV = (0.72, 0.6, 0.9)
OST = (0.12, 0.1, 0.1); OSTN = (0.9, 0.7, 0.65); MUF = (0.85, 0.62, 0.32); MUFT = (0.7, 0.45, 0.2); BERRY = (0.2, 0.18, 0.5); GLASS = (0.55, 0.78, 0.92); SKYW = (0.6, 0.8, 0.95)
BLONDE = (0.95, 0.82, 0.4); DOLPH = (0.5, 0.62, 0.75); SEA = (0.25, 0.55, 0.8); SAND = (0.92, 0.82, 0.55); GRAY = (0.45, 0.45, 0.48)


def build(name, N):
    import bpy
    from common import tools
    from kit import (reset, person, cam_key, arms, walk, expr, talk, face, hide_from, K, box, ball, cyl, cone, plane, text, empty, mat,
                     R, WHITE, BLACK, SKIN, BROWN, MOUTH, PLAID, sign, confetti)
    h = tools(N); f = h.f; appear_at = h.appear_at; caps3 = h.caps3; cut = h.cut; mouth_go = h.mouth_go
    facebits = h.facebits; hop = h.hop; puff = h.puff; sparks = h.sparks; c = None

    # ------------------------------------------------------------ set: counter along x at y=1.2, espresso machine at x=1.6, window wall at x=-6, door at x=6
    def shop(exp=0.85):
        reset((0.2, 0.15, 0.12)); bpy.context.scene.view_settings.exposure = exp
        for x in range(-9, 10):
            for y in range(-6, 5): box((1, 1, 0.1), FLOOR1 if (x + y) % 2 else FLOOR2, (x, y, -0.05))
        box((20, 0.3, 6), WALL, (0, 4.5, 3)); box((0.3, 12, 6), WALL, (-9.2, -1, 3)); box((0.3, 12, 6), WALL, (9.2, -1, 3))
        mb = empty("menu", None, (0, 4.3, 4.2)); box((5, 0.1, 1.6), INK, (0, 0, 0), mb)
        for i, t in enumerate(("COFFEE  2.50", "LATTE  4.75", "LAVENDER OAT  7.95")): text(t, 0.26, WHITE, (0, -0.07, 0.45 - i * 0.42), mb, extrude=0.01)
        box((8, 1.0, 1.1), WOOD, (0, 1.4, 0.55)); box((8.2, 1.2, 0.1), WOODD, (0, 1.4, 1.15))
        em = empty("esp", None, (2.4, 1.6, 1.2)); box((1.6, 0.9, 1.1), CHROME, (0, 0, 0.55), em); box((1.7, 1.0, 0.12), METAL, (0, 0, 1.15), em)
        for x in (-0.4, 0.4): cyl(0.08, 0.3, INK, (x, -0.45, 0.25), em, verts=6)
        em_m = facebits(em, (0, -0.47, 0.72), s=1.1, brow="angry")
        reg = empty("reg", None, (-1.2, 1.3, 1.2)); box((0.7, 0.5, 0.35), INK, (0, 0, 0.18), reg); box((0.6, 0.1, 0.35), (0.3, 0.8, 0.5), (0, 0.1, 0.5), reg, rot=(R(-20), 0, 0))
        # window wall at back-left with ostrich table
        box((4.4, 0.1, 2.6), GLASS, (-5.5, 4.32, 2.2)); box((4.6, 0.2, 0.15), WHITE, (-5.5, 4.3, 0.9)); box((4.6, 0.2, 0.15), WHITE, (-5.5, 4.3, 3.5))
        box((3.6, 1.2, 0.08), WOOD, (-5.5, 3.0, 1.0)); cyl(0.08, 1.0, WOODD, (-5.5, 3.0, 0.5), verts=6)
        # pastry table front-left
        return dict(esp=em, esp_m=em_m)

    def cup(parent, loc, label="DENISE", s=1.0, col=INK):
        g = empty("cup", parent, loc); g.scale = (s, s, s)
        cone(0.16, 0.2, 0.5, CUP, (0, 0, 0.25), g, verts=12); cyl(0.205, 0.18, SLEEVE, (0, 0, 0.25), g, verts=12); cyl(0.21, 0.06, WHITE, (0, 0, 0.53), g, verts=12)
        text(label, 0.11, col, (0, -0.22, 0.38), g, extrude=0.005)
        return g

    def barista(loc=(-0.3, 2.3, 0)):
        B = person("kid", shirt=(0.3, 0.3, 0.32), hat=None, belly=False, mustache=False, hair=(0.25, 0.15, 0.08), apron=GREENAP); B["root"].location = loc
        return B

    def ostrich(loc, rot=0, s=1.0, seed=0):
        g = empty("ost", None, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s, s, s); rnd = random.Random(seed)
        legs = []
        for x in (-0.18, 0.18):
            lp = empty("ol", g, (x, 0, 1.2)); cyl(0.05, 1.2, OSTN, (0, 0, -0.6), lp, verts=5); box((0.18, 0.3, 0.06), OSTN, (0, -0.1, -1.2), lp); legs.append(lp)
        ball((0.85, 1.05, 0.7), OST, (0, 0.05, 1.45), g, sub=2); ball((0.45, 0.4, 0.45), WHITE, (0, 0.55, 1.6), g)
        nk = empty("on", g, (0, -0.35, 1.6)); cyl(0.07, 1.1, OSTN, (0, 0, 0.55), nk, verts=6)
        hd = empty("oh", nk, (0, 0, 1.15)); ball((0.3, 0.34, 0.28), OSTN, (0, 0, 0), hd); box((0.12, 0.22, 0.08), (0.9, 0.75, 0.5), (0, -0.22, -0.02), hd)
        for x in (-1, 1): box((0.09, 0.05, 0.11), WHITE, (x * 0.1, -0.14, 0.06), hd); box((0.05, 0.06, 0.06), BLACK, (x * 0.1, -0.16, 0.06), hd)
        m = box((0.1, 0.06, 0.03), MOUTH, (0, -0.33, -0.06), hd); m["_s"] = (0.1, 0.06, 0.03)
        hat = cone(0.1, 0, 0.25, (PINK, YEL, LBLUE)[seed % 3], (0, 0, 0.25), hd, verts=6)
        return dict(root=g, neck=nk, head=hd, mouth=m, legs=legs)

    def flock(n=11, area=(-7.3, -3.7), y=(2.3, 3.6), rot=0, seed=1):
        rnd = random.Random(seed); O = []
        for k in range(n):
            x = area[0] + (area[1] - area[0]) * (k % 6) / 5 + rnd.uniform(-0.15, 0.15); yy = y[0] + (y[1] - y[0]) * (k // 6) + rnd.uniform(-0.1, 0.1)
            O.append(ostrich((x, yy, 0), rot + rnd.uniform(-15, 15), 0.8, seed=k))
        return O

    def muffin(loc, s=1.0, wife=False):
        g = empty("muf", None, loc); g.scale = (s, s, s)
        cone(0.7, 0.9, 1.0, MUFT, (0, 0, 0.5), g, verts=12)
        for k in range(12): a = k * 0.5236; box((0.06, 0.05, 1.0), (0.6, 0.38, 0.15), (0.82 * math.cos(a), 0.82 * math.sin(a), 0.5), g, rot=(0, 0, a))
        ball((2.1, 2.1, 1.3), MUF, (0, 0, 1.35), g, sub=2)
        rnd = random.Random(3 if not wife else 8)
        for k in range(14): a = rnd.uniform(0, 6.28); r_ = rnd.uniform(0.3, 0.95); ball((0.17, 0.17, 0.17), BERRY, (r_ * math.cos(a), r_ * math.sin(a) - 0.05, 1.35 + 0.55 * math.sqrt(max(0, 1 - (r_ / 1.05) ** 2))), g)
        m = facebits(g, (0, -0.98, 1.3), s=1.0, brow="sad")
        A = []
        for x in (-1, 1): a_ = empty("ma", g, (x * 0.85, 0, 1.0)); box((0.14, 0.14, 0.7), MUFT, (0, 0, -0.3), a_); A.append(a_)
        if wife:
            bw = empty("bow", g, (0.4, -0.3, 2.0)); [cone(0.18, 0.02, 0.28, PINK, (sx * 0.16, 0, 0), bw, rot=(0, R(-90 * sx), 0), verts=5) for sx in (-1, 1)]
        return dict(root=g, mouth=m, arms=A)

    def denise(loc, rot=0):
        P = person("denise", shirt=LAV, pants=(0.2, 0.2, 0.3), hat=None, belly=False, mustache=False, hair=(0.75, 0.75, 0.78))
        P["root"].location = loc; P["root"].scale = (0.62,) * 3; face(P, rot)
        ball((0.6, 0.6, 0.55), (0.75, 0.75, 0.78), (0, 0.15, 0.95), P["neck"])
        for x in (-1, 1): box((0.22, 0.05, 0.05), BLACK, (x * 0.16, -0.4, 0.55), P["neck"], rot=(0, R(x * -25), 0))
        return P

    def dale(loc, rot=0):
        D = person("dale"); D["root"].location = loc; face(D, rot); return D

    def phone(parent):
        g = empty("ph", parent, (0, -0.05, -0.05)); box((0.16, 0.05, 0.32), INK, (0, 0, 0), g); return g

    def pastry_table(loc=(-3.0, -0.6, 0), stuff=True):
        g = empty("pt", None, loc); box((3.2, 1.6, 0.1), WHITE, (0, 0, 1.0), g); [cyl(0.06, 1.0, WOODD, (x, y, 0.5), g, verts=6) for x in (-1.4, 1.4) for y in (-0.6, 0.6)]
        P = []
        if stuff:
            rnd = random.Random(2)
            for k in range(9):
                o = ball((0.3, 0.3, 0.2), (0.85, 0.6, 0.3) if k % 2 else PINK, (-1.2 + (k % 5) * 0.6, -0.3 + (k // 5) * 0.6, 1.15), g); P.append(o)
        return g, P

    # ------------------------------------------------------------ shots
    if name == "order":
        shop(); B = barista(); D = dale((0, -0.3, 0), 180)
        cp = cup(None, (-0.3, 1.0, 1.2)); cp.rotation_euler = (0, 0, R(-55)); appear_at(cp, f(0.6))
        mk = empty("mk", B["hands"][1], (0, -0.08, -0.05)); cyl(0.04, 0.3, INK, (0, 0, -0.1), mk, verts=6)
        for i, fr in enumerate(range(f(0.6), f(0.85), 3)): K(B["arms"][1], "rotation_euler", fr, (R(-60), 0, R(10 if i % 2 else -10)))
        caps3("SAVANNAH,\nGEORGIA", "ONE SMALL\nBLACK COFFEE", "DENISE", (WHITE, YEL, PINK), cuts=(0.3, 0.65))
        cam_key(c, 1, (2.5, -7.5, 3.4), (0, 1.2, 1.8), lens=28); cam_key(c, f(0.6), (0.8, -4.0, 2.6), (-0.2, 1.2, 1.5), lens=30); cam_key(c, N, (-1.9, -0.6, 2.2), (-0.3, 1.0, 1.45), lens=34)

    elif name == "kid":
        shop(); B = barista((0, 2.2, 0)); talk(B, f(0.45), f(0.9)); cp = cup(B["hands"][1], (0, -0.05, -0.15), s=1.4); cp.rotation_euler = (R(90), 0, 0); arms(B, 1, r=(90, 0))
        expr(B, 1, eyes="closed"); expr(B, f(0.7), eyes="normal")
        caps3("IT'S DALE.", "THAT'S WHAT\nI PUT:", "DENISE", (WHITE, YEL, PINK), cuts=(0.4, 0.7))
        cam_key(c, 1, (0.2, -2.6, 2.4), (0, 2.2, 2.0), lens=30); cam_key(c, N, (0.1, -1.6, 2.3), (0, 2.2, 2.05), lens=30)

    elif name == "ostriches":
        S_ = shop(); O = flock(); D = dale((0.8, -0.2, 0), 160)
        mouth_go(S_["esp_m"], 1, f(0.35), rate=3, amt=6); puff((2.4, 1.0, 2.6), 2, n=10, col=WHITE, size=0.5, rise=1.2, gap=2, life=20)
        t = text("DENISE!!!", 0.6, PINK, (2.4, 0.6, 3.2), extrude=0.03); appear_at(t, 2); hide_from(t, f(0.4))
        tr = f(0.4)
        for i, o in enumerate(O):
            K(o["root"], "rotation_euler", tr - 2, (0, 0, o["root"].rotation_euler[2])); K(o["root"], "rotation_euler", tr + 4 + i, (0, 0, R(-30)))
            hop(o["root"], f(0.55) + i, N, h=0.25, rate=6); mouth_go(o["mouth"], f(0.55) + i, N, rate=4, amt=4)
        caps3("DENISE!!!", "ELEVEN OSTRICHES", "OH MY GOD, BITCH,\nYOU MADE IT", (PINK, WHITE, YEL), cuts=(0.3, 0.55))
        cam_key(c, 1, (0.5, -6.0, 3.2), (1.5, 1.5, 2.2), lens=28); cut(f(0.4), (0.5, -6.0, 3.2), (1.5, 1.5, 2.2), 28, (-4.0, -4.6, 3.2), (-5.4, 3, 2.0), 28); cam_key(c, N, (-4.4, -3.6, 3.0), (-5.4, 3, 2.0), lens=28)

    elif name == "cake":
        shop(0.75); O = flock(area=(-8, -2), y=(1.6, 3.2), seed=4); D = dale((1.5, -1.2, 0), 120)
        ck = empty("cake", None, (0, -0.4, 1.0)); cyl(0.7, 0.5, PINK, (0, 0, 0.25), ck, verts=16); cyl(0.5, 0.35, WHITE, (0, 0, 0.67), ck, verts=16)
        for k in range(6): a = k * 1.047; cyl(0.03, 0.25, YEL, (0.3 * math.cos(a), 0.3 * math.sin(a), 0.97), ck, verts=5); ball((0.07, 0.07, 0.12), (1, 0.6, 0.1), (0.3 * math.cos(a), 0.3 * math.sin(a), 1.15), ck)
        box((1.6, 1.0, 0.95), WOODD, (0, -0.4, 0.5)); appear_at(ck, f(0.3))
        bn = sign("HAPPY BIRTHDAY DENISE", (0, 4.3, 5.4), size=(6.5, 0.1, 0.7), color=PINK, tcol=WHITE, tsize=0.42)
        sc = empty("screen", None, (4.8, 4.2, 2.6)); box((3.2, 0.1, 2.2), WHITE, (0, 0, 0), sc); box((3.4, 0.12, 0.12), INK, (0, 0, 1.15), sc)
        sl = box((2.6, 0.05, 1.7), (0.95, 0.85, 0.6), (0, -0.08, 0), sc); text("DENISE\n1979-TODAY", 0.3, INK, (0, -0.12, 0), sc, extrude=0.01); appear_at(sc, f(0.66))
        for o in O: hop(o["root"], 1, N, h=0.15, rate=8)
        caps3("DENISE'S\nBIRTHDAY", "THEY'VE GOT\nA CAKE", "A FUCKING\nSLIDESHOW", (PINK, WHITE, YEL), cuts=(0.3, 0.62))
        cam_key(c, 1, (0.5, -7.0, 3.4), (0.2, 1, 2.0), lens=28); cam_key(c, f(0.62), (1.0, -6.2, 3.4), (0.6, 1, 2.2), lens=28); cam_key(c, N, (3.6, -3.4, 3.0), (4.8, 4, 2.6), lens=28)

    elif name == "slides":
        reset((0.1, 0.08, 0.1)); bpy.context.scene.view_settings.exposure = 0.75
        box((9, 0.2, 7), WHITE, (0, 2.0, 3)); a, b, cc = f(0.03), f(0.3), f(0.6)
        # slide 1: Dale glamour portrait
        g1 = empty("s1", None, (0, 0, 0)); box((9, 0.1, 7), (0.95, 0.75, 0.8), (0, 1.85, 3), g1); D1 = dale((0, 0.5, 0.2), 0); D1["root"].parent = g1
        # slide 2: bridesmaid
        g2 = empty("s2", None, (0, 0, 0)); box((9, 0.1, 7), (0.85, 0.92, 0.85), (0, 1.84, 3), g2); D2 = dale((0, 0.5, 0.2), 0); D2["root"].parent = g2
        cone(0.95, 0.45, 1.6, PINK, (0, 0.5, 1.0), g2, verts=12); bq = empty("bq", D2["hands"][1], (0, -0.1, -0.1)); [ball((0.14,) * 3, (0.95, 0.3, 0.4) if k % 2 else WHITE, (0.1 * math.cos(k), 0, 0.1 * math.sin(k)), bq) for k in range(6)]; arms(D2, 1, r=(70, 0))
        for k in range(5): ball((0.12, 0.05, 0.12), PINK, (-0.3 + k * 0.15, 0.1, 2.75), g2)
        # slide 3: punching a dolphin on a beach
        g3 = empty("s3", None, (0, 0, 0)); box((9, 0.1, 3.5), SKYW, (0, 1.83, 4.8), g3); box((9, 0.1, 1.8), SEA, (0, 1.83, 2.2), g3); box((9, 0.1, 1.6), SAND, (0, 1.83, 0.6), g3)
        D3 = dale((-0.9, 0.5, 0.2), 70); D3["root"].parent = g3; arms(D3, 1, r=(90, -10), l=(40, 10))
        dl = empty("dol", g3, (1.0, 0.5, 2.0)); dl.rotation_euler = (0, R(-25), 0); ball((1.5, 0.5, 0.55), DOLPH, (0, 0, 0), dl); cone(0.25, 0, 0.45, DOLPH, (0.1, 0, 0.35), dl, verts=4); cone(0.15, 0, 0.5, DOLPH, (-0.9, 0, 0), dl, rot=(0, R(90), 0), verts=5); box((0.08, 0.05, 0.12), BLACK, (-0.45, -0.26, 0.08), dl)
        t = text("POW", 0.5, YEL, (0.3, 0.2, 3.1), g3, extrude=0.02)
        for g, a0, a1 in ((g1, 1, b), (g2, b, cc), (g3, cc, N + 1)):
            K(g, "scale", 1, (0, 0, 0) if a0 > 1 else (1, 1, 1), "CONSTANT")
            if a0 > 1: K(g, "scale", a0, (1, 1, 1), "CONSTANT")
            if a1 <= N: K(g, "scale", a1, (0, 0, 0), "CONSTANT")
        expr(D1, 1, eyes="closed"); K(D3["arms"][1], "rotation_euler", cc + 6, (R(-30), 0, 0)); K(D3["arms"][1], "rotation_euler", cc + 10, (R(-90), R(10), 0))
        caps3("EVERY PICTURE\nIS DALE", "DALE AS A\nBRIDESMAID", "DALE PUNCHING\nA DOLPHIN", (WHITE, PINK, LBLUE), cuts=(0.3, 0.6))
        cam_key(c, 1, (0, -6.2, 2.6), (0, 1, 2.3), lens=30); cam_key(c, N, (0, -5.4, 2.6), (0, 1, 2.3), lens=30)

    elif name == "license":
        reset((0.25, 0.2, 0.18)); bpy.context.scene.view_settings.exposure = 0.8
        lc = empty("lic", None, (0, 0, 2.0)); box((3.4, 0.08, 2.1), (0.85, 0.9, 0.95), (0, 0, 0), lc); box((3.4, 0.09, 0.35), (0.2, 0.35, 0.7), (0, 0, 0.88), lc)
        text("GEORGIA", 0.24, WHITE, (0, -0.06, 0.86), lc, extrude=0.01)
        for i, (t_, col) in enumerate((("DENISE", RED), ("HT 5'-02\"", INK), ("SEX  F", INK), ("EYES  HZL", INK))):
            o = text(t_, 0.24 if i else 0.34, col, (0.75, -0.06, 0.45 - i * 0.35), lc, extrude=0.01); appear_at(o, f(0.15 + 0.08 * i), pop=False)
        box((1.3, 0.09, 1.5), (0.7, 0.75, 0.9), (-0.95, 0, -0.1), lc)
        P = dale((-0.95, -0.2, 0.25), 0); P["root"].scale = (0.5,) * 3
        ball((1.15, 0.9, 1.1), BLONDE, (0, 0.18, 0.5), P["neck"]); [box((0.2, 0.05, 0.08), BLACK, (x * 0.16, -0.42, 0.55), P["neck"]) for x in (-1, 1)]; box((0.2, 0.05, 0.08), (0.9, 0.2, 0.35), (0, -0.43, 0.1), P["neck"])
        for k in range(8): s_ = box((0.06, 0.02, 0.06), WHITE, (-0.95 + random.Random(k).uniform(-0.6, 0.6), -0.3, 2.0 + random.Random(k + 9).uniform(-0.3, 0.8))); appear_at(s_, f(0.55) + k * 2)
        K(lc, "rotation_euler", 1, (0, 0, R(8))); K(lc, "rotation_euler", N, (0, 0, R(-3)))
        caps3("THE LICENSE:", "DENISE, 5'2\"", "THE PHOTO LOOKS\nAMAZING", (WHITE, RED, PINK), cuts=(0.2, 0.52))
        cam_key(c, 1, (0, -5.4, 2.3), (0, 0, 2.0), lens=30); cam_key(c, N, (-0.4, -4.0, 2.2), (-0.4, 0, 2.0), lens=30)

    elif name == "phone":
        shop(); D = dale((0, -0.5, 0), 10); ph = phone(D["hands"][1]); arms(D, 1, r=(0, 10)); K(D["arms"][1], "rotation_euler", f(0.12), (R(-150), R(-35), 0))
        for i, fr in enumerate(range(2, f(0.12), 3)): K(ph, "location", fr, (0.04 if i % 2 else -0.04, -0.05, -0.05))
        expr(D, f(0.3), eyes="wide")
        sv = empty("surg", None, (2.2, -0.2, 0)); S2 = person("doc", shirt=(0.3, 0.65, 0.55), pants=(0.3, 0.65, 0.55), hat=None, mustache=False, belly=False); S2["root"].parent = sv; box((0.5, 0.05, 0.3), (0.3, 0.65, 0.55), (0, -0.42, 0.15), S2["neck"]); ball((0.9, 0.85, 0.4), (0.3, 0.65, 0.55), (0, 0, 0.75), S2["neck"])
        talk(S2, f(0.3), f(0.95)); appear_at(sv, f(0.25)); box((2.6, 0.1, 3.2), (0.85, 0.92, 0.95), (2.2, 0.6, 1.6)); appear_at(bpy.context.object, f(0.25))
        caps3("WHERE THE HELL\nARE YOU,", "DOCTOR", "THE PATIENT'S\nON HIS WAY", (WHITE, (0.3, 0.85, 0.7), RED), cuts=(0.42, 0.6))
        cam_key(c, 1, (0.6, -4.2, 2.4), (0.3, 0, 2.0), lens=28); cam_key(c, N, (1.1, -5.4, 2.4), (1.1, 0, 2.0), lens=28)

    elif name == "clear":
        shop(); O = flock(n=5, area=(-4.6, -1.4), y=(0.3, 0.3), seed=6); g, P = pastry_table((-3.0, -0.8, 0))
        sw = f(0.12)
        for i, o in enumerate(P):
            K(o, "location", sw + i * 2, tuple(o.location)); K(o, "location", sw + i * 2 + 10, (o.location[0] + random.Random(i).uniform(-2, 2), o.location[1] - 3, -1.2))
        for i, o in enumerate(O): K(o["neck"], "rotation_euler", sw - 4 + i * 2, (0, 0, 0)); K(o["neck"], "rotation_euler", sw + i * 2, (R(-60), 0, 0)); K(o["neck"], "rotation_euler", sw + 10 + i * 2, (0, 0, 0))
        D = dale((0.4, -1.6, 0), 60); kn = empty("knife", D["hands"][1], (0, -0.05, -0.05)); box((0.05, 0.05, 0.5), METAL, (0, 0, -0.2), kn); box((0.06, 0.06, 0.2), WOOD, (0, 0, 0.08), kn); appear_at(kn, f(0.62))
        K(D["arms"][1], "rotation_euler", f(0.6), (0, 0, 0)); K(D["arms"][1], "rotation_euler", f(0.66), (R(-80), 0, 0)); expr(D, f(0.7), eyes="wide")
        caps3("CLEAR OFF THE\nPASTRY TABLE", "SOMEBODY HANDS DALE", "A BUTTER KNIFE", (WHITE, YEL, CHROME), cuts=(0.45, 0.68))
        cam_key(c, 1, (-1.2, -7.2, 3.4), (-1.6, 0, 1.4), lens=28); cam_key(c, N, (-0.6, -5.6, 3.0), (-0.9, 0, 1.6), lens=28)

    elif name in ("muffin", "berry", "lives"):
        shop(0.8); g, _ = pastry_table((0, 0, 0), stuff=False); M = muffin((0, 0, 1.05), 1.0)
        for x in (-1.4, 1.4): box((0.6, 0.06, 0.06), WHITE, (x, -0.4, 1.05))
        O = flock(n=6, area=(-3.6, 3.6), y=(1.8, 1.8), seed=2)
        if name == "muffin":
            K(M["arms"][0], "rotation_euler", 1, (R(-60), R(40), 0)); mouth_go(M["mouth"], f(0.4), f(0.95), amt=3)
            for i, fr in enumerate(range(1, N, 3)): K(M["root"], "location", fr, (0.03 if i % 2 else -0.03, 0, 1.05))
            dr = box((0.15, 0.05, 0.25), (0.4, 0.7, 1.0), (0.6, -0.93, 1.7), M["root"]); [appear_at(box((0.12, 0.05, 0.2), (0.4, 0.7, 1.0), (-0.5 + k * 0.2, -0.95, 1.9 - k * 0.1), M["root"]), f(0.6) + k * 4) for k in range(4)]
            caps3("SIX-FOOT\nBLUEBERRY MUFFIN", "CHEST PAINS", "SCARED SHITLESS", (BERRY if False else LAV, RED, WHITE), cuts=(0.35, 0.62))
            cam_key(c, 1, (0.5, -6.8, 3.0), (0, 0, 2.0), lens=28); cam_key(c, N, (0.2, -4.6, 2.8), (0, 0, 2.2), lens=28)
        elif name == "berry":
            D = dale((1.6, -1.0, 0), 60); bb = empty("bad", None, (0.3, -0.7, 2.2)); ball((0.32, 0.32, 0.32), BERRY, (0, 0, 0), bb); box((0.3, 0.06, 0.07), BROWN, (0, -0.17, -0.02), bb); [box((0.05, 0.05, 0.06), WHITE, (x * 0.07, -0.16, 0.06), bb) for x in (-1, 1)]
            K(bb, "location", 1, (0.3, -0.7, 2.2)); K(bb, "location", f(0.15), (0.6, -1.2, 2.9)); K(bb, "location", f(0.3), (0.3, -2.0, 2.7)); K(bb, "location", N, (0.3, -2.0, 2.7)); K(D["arms"][0], "rotation_euler", f(0.15), (R(-110), 0, 0))
            bb.scale = (2.4,) * 3
            for o in O: K(o["neck"], "rotation_euler", f(0.3), (R(-35), 0, 0))
            expr(D, f(0.4), eyes="wide")
            caps3("ONE BAD\nBLUEBERRY", "IT HAS A\nMUSTACHE", "NOBODY SAYS\nA DAMN WORD", (LAV, BROWN, WHITE), cuts=(0.3, 0.55))
            cam_key(c, 1, (0.8, -5.0, 3.2), (0.5, 0, 2.5), lens=30); cam_key(c, f(0.3), (0.6, -4.2, 3.0), (0.3, -2.0, 2.6), lens=30); cam_key(c, N, (0.5, -3.9, 3.0), (0.3, -2.0, 2.6), lens=30)
        else:
            K(M["root"], "rotation_euler", 1, (R(-5), 0, 0)); [K(a_, "rotation_euler", f(0.1), (0, R(s_ * 150), 0)) for a_, s_ in zip(M["arms"], (1, -1))]
            hop(M["root"], f(0.05), f(0.4), h=0.2, rate=6)
            W = muffin((2.6, -0.5, 0), 0.7, wife=True); mouth_go(W["mouth"], f(0.45), f(0.95), amt=3)
            D = dale((-2.2, -0.8, 0), -20)
            for o in O: hop(o["root"], f(0.1), N, h=0.25, rate=5)
            confetti(f(0.08), N, (0, -0.5, 4), n=40)
            caps3("THE MUFFIN LIVES", "HIS WIFE SAYS:", "BEST GODDAMN\nSURGEON IN GEORGIA", (WHITE, PINK, YEL), cuts=(0.35, 0.55))
            cam_key(c, 1, (0.2, -8.0, 3.2), (0.2, 0, 2.0), lens=28); cam_key(c, N, (0.3, -7.2, 3.1), (0.3, 0, 2.0), lens=28)

    elif name == "surgery":
        shop(0.8); g, _ = pastry_table((0, 0, 0), stuff=False); M = muffin((0, 0.2, 1.05), 1.0); expr_ = None
        D = dale((0, -1.4, 0), 0); kn = empty("knife", D["hands"][1], (0, -0.05, -0.05)); box((0.05, 0.05, 0.5), METAL, (0, 0, -0.2), kn)
        D["root"].rotation_euler = (0, 0, R(180)); talk(D, 2, f(0.3))
        go = f(0.38)
        for i, fr in enumerate(range(go, N, 2)):
            K(D["arms"][0], "rotation_euler", fr, (R(-70 - (25 if i % 2 else 0)), R(20 if i % 3 else -20), 0)); K(D["arms"][1], "rotation_euler", fr, (R(-70 - (0 if i % 2 else 25)), R(-20 if i % 3 else 20), 0))
        sparks(go, N, (0, -0.5, 2.4), n=30, color=YEL, spread=2.0, size=0.1)
        for k in range(6): b_ = ball((0.4, 0.05, 0.4), (1, 0.95, 0.7), (-1.6 + k * 0.65, 1.0, 3.6 + (k % 2) * 0.4)); appear_at(b_, go + k * 4)
        caps3("I DON'T KNOW SHIT\nABOUT MUFFINS", "HIS HANDS JUST\nSTART DOING IT", "IT'S BEAUTIFUL", (WHITE, YEL, PINK), cuts=(0.35, 0.65))
        cam_key(c, 1, (0.3, -1.0, 4.2), (0, 0.2, 2.2), lens=26); cam_key(c, f(0.35), (0.3, -1.0, 4.2), (0, 0.2, 2.2), lens=26); cam_key(c, N, (1.6, -4.6, 3.6), (0, 0, 2.2), lens=28)

    elif name in ("door", "insult", "swap", "leave"):
        shop(0.85); dr = empty("door", None, (6.0, 4.35, 0)); box((1.6, 0.12, 3.0), WOODD, (0.8, 0, 1.5), dr); box((1.0, 0.14, 1.2), GLASS, (0.8, 0, 2.1), dr); box((1.8, 0.1, 3.2), (0.95, 0.95, 0.9), (6.8, 4.42, 1.6))
        Dn = denise((6.8, 3.5, 0), 0); dcup = cup(Dn["hands"][1], (0, -0.12, -0.1), label="DALE", s=1.3); dcup.rotation_euler = (0, 0, 0); arms(Dn, 1, r=(60, 0))
        D = dale((4.8, 0.6, 0), -150 + 180 - 30)
        if name == "door":
            K(dr, "rotation_euler", 1, (0, 0, 0)); K(dr, "rotation_euler", f(0.12), (0, 0, R(-100))); appear_at(Dn["root"], f(0.15), pop=False)
            K(Dn["root"], "scale", f(0.15) - 1, (0, 0, 0)); K(Dn["root"], "scale", f(0.15), (0.62,) * 3)
            for i, fr in enumerate(range(f(0.5), N, 3)): K(Dn["torso"], "rotation_euler", fr, (0, R(4 if i % 2 else -4), 0))
            expr(D, f(0.3), eyes="wide")
            caps3("THE REAL DENISE", "TINY. FURIOUS.", "HER CUP\nSAYS DALE", (LAV, RED, WHITE), cuts=(0.35, 0.62))
            cam_key(c, 1, (5.2, -4.5, 2.6), (6.4, 3, 1.4), lens=28); cam_key(c, N, (6.2, -1.6, 1.6), (6.8, 3, 1.0), lens=30)
        elif name == "insult":
            K(dr, "rotation_euler", 1, (0, 0, R(-100))); Dn["root"].location = (5.6, 1.6, 0); face(Dn, 30); talk(Dn, f(0.05), f(0.95), rate=3)
            for i, fr in enumerate(range(f(0.3), N, 7)): K(Dn["arms"][0], "rotation_euler", fr, (R(-120 if i % 2 else -80), R(10), 0))
            ft = empty("feet", None, (3.0, 3.0, 2.8)); [box((0.45, 0.25, 0.2), BROWN, (x, 0, 0), ft) for x in (-0.3, 0.3)]; appear_at(ft, f(0.42)); [appear_at(text("~", 0.6, (0.5, 0.75, 0.3), (2.6 + k * 0.4, 2.8, 3.3 + k * 0.2), extrude=0.02), f(0.45) + k * 3) for k in range(3)]
            kn = sign("KNEES: HORSESHIT", (5.0, 0.2, 0.75), size=(2.0, 0.05, 0.4), color=WHITE, tcol=RED, tsize=0.2); appear_at(kn, f(0.72))
            caps3("SHE'S BEEN DALE\nALL MORNING", "YOUR TRUCK SMELLS\nLIKE FEET", "YOUR KNEES ARE\nHORSESHIT", (WHITE, (0.6, 0.85, 0.4), RED), cuts=(0.3, 0.62))
            cam_key(c, 1, (4.4, -3.6, 2.4), (5.2, 1.2, 1.4), lens=28); cam_key(c, N, (4.6, -2.8, 2.2), (5.2, 1.2, 1.4), lens=28)
        elif name == "swap":
            K(dr, "rotation_euler", 1, (0, 0, R(-100))); Dn["root"].location = (5.9, 1.4, 0); face(Dn, 90); D["root"].location = (4.3, 1.3, 0); face(D, -90)
            dc2 = cup(D["hands"][1], (0, -0.12, -0.1), label="DENISE", s=1.2); arms(D, 1, r=(60, 0)); arms(Dn, 1, r=(60, 0))
            for P_ in (D, Dn): K(P_["arms"][1], "rotation_euler", f(0.2), (R(-60), 0, 0)); K(P_["arms"][1], "rotation_euler", f(0.6), (R(-95), 0, 0)); K(P_["arms"][1], "rotation_euler", N, (R(-95), 0, 0))
            for P_, x0, x1 in ((D, 4.3, 4.6), (Dn, 5.9, 5.6)): K(P_["root"], "location", f(0.2), (x0, P_["root"].location[1], 0)); K(P_["root"], "location", f(0.65), (x1, P_["root"].location[1], 0))
            expr(D, 1, eyes="closed"); expr(Dn, 1, eyes="closed")
            caps3("THEY TRADE CUPS", "REAL SLOW", "LIKE A\nHOSTAGE SWAP", (WHITE, LBLUE, RED), cuts=(0.3, 0.6))
            cam_key(c, 1, (5.1, -2.8, 1.4), (5.1, 1.3, 1.4), lens=30); cam_key(c, N, (5.1, -1.6, 1.5), (5.1, 1.3, 1.4), lens=30)
        else:
            K(dr, "rotation_euler", 1, (0, 0, R(-100))); O = flock(n=11, area=(-1, 3), y=(1.0, 2.0), rot=-70, seed=9)
            walk(Dn, 1, f(0.5), (5.2, 1.6, 0), (6.8, 4.6, 0), step=5); face(Dn, -150); face(Dn, -150, 1)
            for i, o in enumerate(O):
                a = 2 + i * 3; x0, y0 = o["root"].location[0], o["root"].location[1]
                K(o["root"], "location", a, (x0, y0, 0), "LINEAR"); K(o["root"], "location", min(N, a + 40), (6.8, 4.8, 0), "LINEAR")
                for j, fr in enumerate(range(a, min(N, a + 40), 5)): K(o["legs"][0], "rotation_euler", fr, (R(30 if j % 2 else -30), 0, 0)); K(o["legs"][1], "rotation_euler", fr, (R(-30 if j % 2 else 30), 0, 0))
                K(o["root"], "scale", min(N, a + 40) - 1, (0.8,) * 3); K(o["root"], "scale", min(N, a + 40), (0, 0, 0))
            K(dr, "rotation_euler", f(0.62) - 3, (0, 0, R(-100))); K(dr, "rotation_euler", f(0.62), (0, 0, 0)); D["root"].location = (0.5, -1.4, 0); face(D, 30)
            caps3("THE OSTRICHES\nLEAVE WITH HER", "NOT ONE OF\nTHOSE BITCHES", "SAYS GOODBYE", (WHITE, RED, WHITE), cuts=(0.4, 0.68))
            cam_key(c, 1, (1.4, -7.4, 3.0), (2.6, 2, 1.6), lens=28); cam_key(c, N, (2.4, -6.2, 2.6), (3.6, 2, 1.6), lens=28)

    elif name == "sip":
        shop(); D = dale((0, 0, 0), 0); cp = cup(D["hands"][1], (0, -0.12, -0.08), label="DENISE", s=1.3); arms(D, 1, r=(60, 0))
        K(D["arms"][1], "rotation_euler", f(0.12), (R(-60), 0, 0)); K(D["arms"][1], "rotation_euler", f(0.2), (R(-150), R(-30), 0)); K(D["arms"][1], "rotation_euler", f(0.42), (R(-150), R(-30), 0)); K(D["arms"][1], "rotation_euler", f(0.5), (R(-50), 0, 0))
        expr(D, f(0.2), eyes="closed"); expr(D, f(0.45), eyes="wide", mouth="huge"); K(D["torso"], "rotation_euler", f(0.48), (0, 0, 0)); K(D["torso"], "rotation_euler", f(0.55), (R(25), 0, 0)); K(D["torso"], "rotation_euler", f(0.62), (R(-5), 0, 0))
        cdl = empty("candle", None, (1.2, -0.6, 1.6)); cyl(0.25, 0.6, LAV, (0, 0, 0), cdl, verts=10); cyl(0.02, 0.1, INK, (0, 0, 0.35), cdl, verts=4); ball((0.08, 0.08, 0.15), (1, 0.7, 0.1), (0, 0, 0.47), cdl); appear_at(cdl, f(0.62))
        caps3("TAKES A SIP", "LAVENDER\nOAT MILK", "TASTES LIKE A\nCANDLE'S ASS", (WHITE, LAV, RED), cuts=(0.22, 0.6))
        cam_key(c, 1, (0.5, -3.6, 2.4), (0.1, 0, 2.1), lens=30); cam_key(c, N, (0.3, -3.0, 2.3), (0.1, 0, 2.1), lens=30)

    elif name == "line":
        shop(); B = barista(); D = dale((0, -1.2, 0), 0)
        Q = person("q", shirt=(0.3, 0.5, 0.7), hat=None, belly=False, mustache=False); Q["root"].location = (0.1, 0.4, 0); face(Q, 180)
        walk(D, 1, f(0.3), (1.8, -2.0, 0), (0, -1.0, 0), step=6); face(D, 0)
        K(D["neck"], "rotation_euler", f(0.4), (0, 0, 0)); K(D["neck"], "rotation_euler", f(0.46), (R(10), 0, 0))
        talk(D, f(0.5), f(0.95), rate=5)
        caps3("BACK IN LINE", "DALE.", "D. A. L. E.", (WHITE, YEL, RED), cuts=(0.4, 0.68))
        cam_key(c, 1, (2.6, -6.0, 3.0), (0.3, 0, 1.8), lens=28); cam_key(c, N, (0.9, -3.4, 2.6), (0.1, -0.9, 2.2), lens=30)

    h.finalize_caps()
    bpy.context.scene.frame_set(1)
    return N


if __name__ == "__main__":
    k = int(sys.argv[1]); N = int(sys.argv[2]); out = sys.argv[3]
    build(SHOTS[k][1], N)
    from kit import render_frames
    render_frames(out, N)
