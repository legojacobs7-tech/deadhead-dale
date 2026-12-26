"""Episode 66: Thirty-Seven Cents (random pick 2026-12-21-D)."""
import sys, random, math
sys.path.insert(0, "/home/claude/deadhead-dale/studio")

S = [l for l in '''Dale's at a home store in Mesa, Arizona, with a gift card that's got exactly thirty-seven goddamn cents on it.
The card is worn soft as an old sock, and it's got a tan line, because it's been in his wallet longer than his license.
He asks the cashier, a sloth in a polo shirt, what costs thirty-seven cents, and it takes the sloth four full minutes to say, nothing, man.
A candle in aisle three says it's three bucks, but for Dale, thirty-seven cents and a kiss, the horny little wax bastard.
A wooden spoon says it'll go for free if Dale tells it it's pretty. He does. It wasn't worth the shit it did to his soul.
The gift card starts sweating. It says, Dale, if you don't spend me, I expire, and if I expire, I go to the place.
The place is the clearance aisle, and at the end of it there's a staircase going down that sure as hell wasn't there yesterday.
Down there is every Christmas gift nobody wanted: foot spas still in the plastic, bread makers crying in a corner, ten thousand singing fish.
One of the fish is Gary's, from the white elephant, and it starts singing Dale's name like it's been waiting all goddamn year.
The fish says everything down here is thirty-seven cents, but nothing down here is allowed to leave, which is a hell of a business model.
Dale grabs a foot spa and runs, and the bread makers chase him up the stairs, beeping like a fire drill from hell.
He slams the clearance door, and the foot spa in his arms is shaking, because it has never seen a goddamn window.
At the register, the sloth rings it up: thirty-seven cents, even. The card hits zero.
The gift card lets out one long sigh, like a man getting into a hot tub, and dies happy, and the sloth sheds one slow-ass tear.
Then the foot spa starts bawling for its friends down in the basement, loud as hell, right there in Dale's arms.
So Dale carries it back to the register, returns it, and the sloth hands him his refund on a brand-new gift card.'''.split("\n")]

SHOTS = list(enumerate(['store', 'card', 'sloth', 'candle', 'spoon', 'sweat', 'clearance', 'basement', 'garysfish', 'fishdeal',
                        'chase', 'slam', 'ringup', 'sigh', 'bawl', 'refund']))

SFX = {"store": [(0.25, "cartroll", 0.4), (0.8, "registerdrop", 0.3)],
       "card": [(0.3, "pocket", 0.5), (0.75, "squeak", 0.3)],
       "sloth": [(0.45, "countcrickets", 0.5), (0.92, "rimshot", 0.3)],
       "candle": [(0.3, "lighter", 0.4), (0.7, "kiss", 0.6)],
       "spoon": [(0.45, "whispers", 0.4), (0.8, "trombone", 0.3)],
       "sweat": [(0.05, "sweatgulp", 0.7), (0.75, "gasp", 0.3)],
       "clearance": [(0.15, "exitdoor", 0.4), (0.5, "creakstairs", 0.7)],
       "basement": [(0.05, "underwater", 0.3), (0.45, "tinysobs", 0.5), (0.75, "singingfish", 0.5)],
       "garysfish": [(0.1, "singingfish", 0.7), (0.8, "organ", 0.3)],
       "fishdeal": [(0.3, "cha", 0.4), (0.75, "gavel", 0.4)],
       "chase": [(0.05, "footspa", 0.5), (0.25, "breadbeeps", 0.8), (0.6, "steps", 0.5)],
       "slam": [(0.05, "slam", 0.7), (0.5, "footspa", 0.4), (0.85, "gasp", 0.3)],
       "ringup": [(0.3, "receipt", 0.6), (0.85, "beep", 0.3)],
       "sigh": [(0.05, "hottubsigh", 0.8), (0.75, "tinysobs", 0.4)],
       "bawl": [(0.05, "sob", 0.6), (0.6, "babygrumble", 0.4)],
       "refund": [(0.3, "steps", 0.3), (0.6, "cha", 0.5), (0.88, "tada", 0.3)]}
SFX = {k: [x for x in v if x[2] > 0] for k, v in SFX.items()}

INK = (0.08, 0.08, 0.1); GOLD = (0.95, 0.75, 0.15); RED = (0.85, 0.1, 0.08); YEL = (0.98, 0.82, 0.15); ORNG = (0.95, 0.45, 0.05)
CARD = (0.95, 0.55, 0.1); CARDW = (0.82, 0.62, 0.45); TAN = (0.55, 0.38, 0.22); FUR = (0.5, 0.4, 0.28); FURL = (0.78, 0.7, 0.55)
POLO = (0.15, 0.4, 0.75); WAX = (0.95, 0.55, 0.7); WOOD = (0.72, 0.52, 0.3); FISHC = (0.45, 0.55, 0.35); PLAQ = (0.55, 0.35, 0.18)
DARK = (0.08, 0.07, 0.1); SPA = (0.55, 0.85, 0.95); SPAW = (0.95, 0.95, 0.97); BREAD = (0.85, 0.85, 0.82); GREEN = (0.25, 0.6, 0.3)
PINK = (0.98, 0.65, 0.75); TEAR = (0.4, 0.7, 1.0)


def build(name, N):
    import bpy
    from kit import (reset, person, cam_key, arms, walk, expr, talk, face, hide_from, K, box, ball, cyl, cone, plane, text, empty,
                     R, WHITE, BLACK, SKIN, BROWN, MOUTH, sign, confetti, store_interior, shelf_unit)
    from common import tools
    h = tools(N); f = h.f; appear_at = h.appear_at; caps3 = h.caps3; mouth_go = h.mouth_go
    facebits = h.facebits; hop = h.hop; puff = h.puff; sparks = h.sparks; drips = h.drips; bubble = h.bubble; c = None

    # ------------------------------------------------------------ props
    def store(exp=0.95):
        reset((0.9, 0.9, 0.86)); bpy.context.scene.view_settings.exposure = exp; store_interior(empty_aisle=False, label="HOME STORE", accent=ORNG)

    def giftcard(loc, parent=None, s=1.0, amount="$0.37", worn=True, rot=(0, 0, 0), face_=False, brow=None):
        g = empty("card", parent, loc); g.scale = (s,) * 3; g.rotation_euler = rot
        box((0.86, 0.03, 0.54), CARDW if worn else CARD, (0, 0, 0), g)
        box((0.86, 0.035, 0.12), CARD if worn else (0.98, 0.7, 0.2), (0, -0.002, 0.16), g)
        if worn: box((0.25, 0.036, 0.54), TAN, (0.25, -0.003, 0), g)
        t = text(amount, 0.14, WHITE, (-0.12, -0.03, -0.12), g, extrude=0.005)
        text("GIFT CARD", 0.08, WHITE, (-0.1, -0.03, 0.16), g, extrude=0.005)
        m = facebits(g, (-0.12, -0.03, 0.02), s=0.28, brow=brow) if face_ else None
        return dict(root=g, mouth=m, amount=t)

    def sloth(loc, rot=0):
        P = person("sloth", shirt=POLO, pants=(0.3, 0.28, 0.25), skin=FUR, hat=None, belly=True, mustache=False, hair=FUR)
        ball((0.6, 0.1, 0.5), FURL, (0, -0.36, 0.36), P["neck"])
        for x in (-0.15, 0.15): box((0.2, 0.05, 0.12), (0.25, 0.17, 0.1), (x, -0.41, 0.4), P["neck"], rot=(0, R(25 if x > 0 else -25), 0))
        box((0.14, 0.06, 0.08), BLACK, (0, -0.44, 0.28), P["neck"])
        box((0.5, 0.05, 0.18), (0.95, 0.95, 0.95), (0, -0.33, 0.58), P["torso"]); box((0.4, 0.06, 0.12), POLO, (0, -0.34, 0.58), P["torso"])
        for hd in P["hands"]:
            for k in (-1, 0, 1): box((0.04, 0.04, 0.22), (0.85, 0.82, 0.7), (k * 0.07, -0.05, -0.12), hd)
        P["root"].location = loc; face(P, rot); return P

    def register(loc, rot=0, screen="$0.37"):
        g = empty("reg", None, loc); g.rotation_euler = (0, 0, R(rot))
        box((3.2, 1.1, 1.1), (0.3, 0.3, 0.33), (0, 0, 0.55), g); box((3.3, 1.2, 0.08), (0.75, 0.75, 0.78), (0, 0, 1.12), g)
        box((0.8, 0.5, 0.4), BLACK, (0.8, 0, 1.4), g); scr = box((0.7, 0.06, 0.45), (0.2, 0.3, 0.25), (0.8, -0.3, 1.75), g, rot=(R(-12), 0, 0))
        t = text(screen, 0.16, (0.4, 1.0, 0.5), (0.8, -0.36, 1.76), g, extrude=0.005)
        return dict(root=g, screen=t)

    def candle(loc, s=1.0):
        g = empty("candle", None, loc); g.scale = (s,) * 3
        cyl(0.35, 1.0, WAX, (0, 0, 0.5), g, verts=12); cyl(0.36, 0.25, WHITE, (0, 0, 0.45), g, verts=12); text("$3", 0.16, RED, (0, -0.38, 0.45), g, extrude=0.005)
        cyl(0.02, 0.15, BLACK, (0, 0, 1.08), g, verts=4); fl = cone(0.08, 0.0, 0.25, YEL, (0, 0, 1.28), g, verts=6)
        m = facebits(g, (0, -0.36, 0.78), s=0.6); return dict(root=g, mouth=m, flame=fl)

    def spoon(loc, rot=0, s=1.0):
        g = empty("spoon", None, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s,) * 3
        box((0.12, 0.06, 1.3), WOOD, (0, 0, 0.65), g); ball((0.45, 0.12, 0.6), WOOD, (0, 0, 1.55), g)
        m = facebits(g, (0, -0.08, 1.55), s=0.45); return dict(root=g, mouth=m)

    def footspa(loc, parent=None, s=1.0, plastic=True, brow=None):
        g = empty("spa", parent, loc); g.scale = (s,) * 3
        box((1.0, 0.7, 0.45), SPAW, (0, 0, 0.22), g); box((0.9, 0.6, 0.05), SPA, (0, 0, 0.45), g)
        for x in (-0.22, 0.22): box((0.3, 0.45, 0.06), (0.8, 0.8, 0.85), (x, 0, 0.48), g)
        if plastic: box((1.06, 0.76, 0.52), (0.85, 0.92, 0.98), (0, 0, 0.25), g)
        m = facebits(g, (0, -0.4, 0.25), s=0.45, brow=brow); return dict(root=g, mouth=m)

    def breadmaker(loc, rot=0, s=1.0, brow="sad"):
        g = empty("bm", None, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s,) * 3
        box((0.9, 0.8, 1.0), BREAD, (0, 0, 0.5), g); box((0.5, 0.05, 0.3), (0.3, 0.35, 0.4), (0, -0.41, 0.82), g)
        box((0.3, 0.05, 0.12), (0.2, 0.25, 0.2), (0, -0.41, 0.15), g)
        m = facebits(g, (0, -0.42, 0.5), s=0.6, brow=brow); return dict(root=g, mouth=m)

    def fishplaque(loc=(0, 0, 0), parent=None, rot=(0, 0, 0), s=1.0, label=None):
        g = empty("plaque", parent, loc); g.rotation_euler = rot; g.scale = (s, s, s)
        box((1.6, 0.1, 0.9), PLAQ, (0, 0.05, 0), g)
        fb = empty("fishbody", g, (0, -0.15, 0))
        ball((1.1, 0.3, 0.45), FISHC, (0, 0, 0), fb, sub=2); ball((0.8, 0.31, 0.25), (0.85, 0.82, 0.6), (0, -0.01, -0.12), fb)
        tail = cone(0.28, 0.02, 0.35, FISHC, (0.68, 0, 0), fb, rot=(0, R(-90), 0), verts=4)
        box((0.08, 0.05, 0.08), WHITE, (-0.35, -0.16, 0.08), fb); box((0.04, 0.06, 0.04), BLACK, (-0.36, -0.18, 0.08), fb)
        jaw = empty("jaw", fb, (-0.4, -0.05, -0.05)); box((0.2, 0.2, 0.06), MOUTH, (-0.08, 0, -0.04), jaw)
        if label: box((0.6, 0.04, 0.16), GOLD, (0, -0.02, -0.36), g); text(label, 0.1, BLACK, (0, -0.05, -0.36), g, extrude=0.005)
        return dict(root=g, body=fb, jaw=jaw, tail=tail)

    def fish_sing(F, f0, f1, rate=5):
        for fr in range(f0, f1, rate):
            on = (fr // rate) % 2 == 0
            K(F["jaw"], "rotation_euler", fr, (0, R(-35 if on else 0), 0), "CONSTANT")
            K(F["body"], "rotation_euler", fr, (0, 0, R(-25 if (fr // (rate * 4)) % 2 == 0 else 0)), "CONSTANT")
        K(F["jaw"], "rotation_euler", f1, (0, 0, 0), "CONSTANT")

    def notes(f0, f1, origin, n=5, seed=4, col=BLACK):
        rnd = random.Random(seed)
        for k in range(n):
            o = text(rnd.choice(["#", "~", "*"]), 0.35, col, origin, extrude=0.02); a = f0 + k * max(1, (f1 - f0) // (n + 1))
            K(o, "scale", 1, (0, 0, 0), "CONSTANT"); K(o, "scale", a, (1, 1, 1), "CONSTANT"); K(o, "location", a, origin, "LINEAR")
            K(o, "location", min(f1, a + 30), (origin[0] + rnd.uniform(-1, 1), origin[1], origin[2] + 1.5), "LINEAR"); K(o, "scale", min(f1, a + 30), (0, 0, 0), "LINEAR")

    def basement(exp=0.75):
        reset((0.1, 0.09, 0.12)); bpy.context.scene.view_settings.exposure = exp
        plane((60, 60), (0.3, 0.28, 0.3)); box((40, 0.3, 8), (0.35, 0.33, 0.38), (0, 9, 4)); box((0.3, 30, 8), (0.33, 0.31, 0.36), (-9, 0, 4)); box((0.3, 30, 8), (0.33, 0.31, 0.36), (9, 0, 4))
        for x in (-4, 0, 4): cyl(0.12, 0.2, YEL, (x, 2, 6.0), verts=6)

    def wallfish(n_cols=9, n_rows=4, y=8.8, seed=1):
        rnd = random.Random(seed); Fs = []
        for r in range(n_rows):
            for cc in range(n_cols):
                Fs.append(fishplaque((-7.2 + cc * 1.8 + rnd.uniform(-0.1, 0.1), y, 1.4 + r * 1.3), s=0.85))
        return Fs

    def stairs(loc, n=10, down=True, col=(0.45, 0.32, 0.2)):
        g = empty("stairs", None, loc)
        for k in range(n): box((2.0, 0.6, 0.15), col, (0, k * 0.55, (-k if down else k) * 0.35), g)
        return g

    def dale(loc, rot=0):
        D = person("dale"); D["root"].location = loc; face(D, rot); return D

    def hold(D, f_=1):
        arms(D, f_, l=(70, -15), r=(70, 15))

    def soul(f0, loc):
        o = empty("soul", None, loc); ball((0.5, 0.4, 0.6), (0.85, 0.9, 1.0), (0, 0, 0), o); ball((0.2, 0.2, 0.4), (0.85, 0.9, 1.0), (0, 0, -0.45), o)
        for x in (-0.1, 0.1): box((0.06, 0.04, 0.1), BLACK, (x, -0.2, 0.08), o)
        K(o, "scale", 1, (0, 0, 0), "CONSTANT"); K(o, "scale", f0, (1, 1, 1), "CONSTANT"); K(o, "location", f0, loc, "LINEAR"); K(o, "location", N, (loc[0] + 0.6, loc[1], loc[2] + 2.4), "LINEAR")
        return o

    # ------------------------------------------------------------ shots
    if name == "store":
        store(); D = dale((0.0, -2.0, 0), 0); arms(D, 1, l=(5, 5), r=(70, -10))
        C = giftcard((0, -0.25, -0.05), D["hands"][1], 0.7, rot=(R(-20), 0, 0))
        big = giftcard((1.3, -3.6, 2.6), None, 1.1); appear_at(big["root"], f(0.68))
        caps3("A HOME STORE", "MESA, ARIZONA", "THIRTY-SEVEN\nGODDAMN CENTS", (ORNG, WHITE, GOLD), cuts=(0.3, 0.6))
        cam_key(c, 1, (2.4, -9.5, 3.4), (0, 0, 1.8), lens=26); cam_key(c, N, (1.4, -7.2, 3.0), (0.4, -1.5, 2.0), lens=28)

    elif name == "card":
        reset((0.55, 0.4, 0.3)); bpy.context.scene.view_settings.exposure = 0.95; plane((20, 20), (0.45, 0.3, 0.2))
        wl = empty("wallet", None, (0, 0.3, 0)); box((3.2, 0.3, 2.2), (0.3, 0.18, 0.08), (0, 0.2, 1.2), wl)
        lic = empty("lic", wl, (0.8, -0.05, 1.4)); box((1.2, 0.03, 0.8), (0.85, 0.9, 0.95), (0, 0, 0), lic); text("LICENSE", 0.12, (0.2, 0.3, 0.6), (0.15, -0.03, 0.2), lic, extrude=0.005); box((0.35, 0.035, 0.45), SKIN, (-0.35, -0.01, -0.05), lic)
        C = giftcard((-0.6, -0.1, 1.1), None, 1.8); K(C["root"], "location", 1, (-0.6, -0.1, 1.0)); K(C["root"], "location", f(0.25), (-0.6, -0.8, 1.6))
        for j, fr in enumerate(range(f(0.25), f(0.5), 6)): K(C["root"], "rotation_euler", fr, (R(8 if j % 2 else -8), 0, R(4 if j % 2 else -4)))
        ar = text("<- TAN LINE", 0.2, YEL, (1.3, -1.0, 1.0), extrude=0.01); appear_at(ar, f(0.45))
        old = sign("SINCE 1998", (-0.6, -1.2, 2.6), size=(1.8, 0.08, 0.4), color=WHITE, tcol=INK, tsize=0.24); appear_at(old, f(0.7))
        caps3("WORN SOFT AS\nAN OLD SOCK", "IT'S GOT A\nTAN LINE", "OLDER THAN\nHIS LICENSE", (CARDW, TAN, WHITE), cuts=(0.33, 0.62))
        cam_key(c, 1, (0.2, -6.0, 2.0), (0, 0, 1.4), lens=30); cam_key(c, N, (0.2, -5.0, 1.9), (-0.2, 0, 1.5), lens=30)

    elif name == "sloth":
        store(); R_ = register((0.9, 0.4, 0)); Sl = sloth((0.9, 1.6, 0), 0); D = dale((-1.6, -0.6, 0), 40); arms(D, 1, l=(5, 5), r=(60, -10))
        talk(D, f(0.03), f(0.3))
        cl = sign("4:00", (2.8, 0.6, 3.6), size=(1.3, 0.1, 0.6), color=BLACK, tcol=(1, 0.3, 0.2), tsize=0.45); appear_at(cl, f(0.4))
        for k, fr in enumerate(range(f(0.4), f(0.85), 10)):
            K(Sl["neck"], "rotation_euler", fr, (R(3 * (k % 2)), 0, 0))
        talk(Sl, f(0.86), N, rate=8); bu = bubble("nothing...\n...man.", (-0.4, 1.6, 3.6), col=INK, w=2.2, h=0.9, ts=0.3); appear_at(bu, f(0.88))
        ex = text("37¢?", 0.35, GOLD, (-1.2, -1.2, 3.0), extrude=0.02); appear_at(ex, f(0.12)); hide_from(ex, f(0.4))
        caps3("THE CASHIER:\nA SLOTH IN A\nPOLO SHIRT", "FOUR FULL\nMINUTES", "NOTHING, MAN", (YEL, WHITE, (0.6, 0.8, 1.0)), cuts=(0.38, 0.82))
        cam_key(c, 1, (0.6, -7.4, 3.2), (-0.2, 0.6, 2.0), lens=28); cam_key(c, N, (1.2, -5.0, 3.0), (0.4, 1.2, 2.4), lens=30)

    elif name == "candle":
        store(); shelf_unit(0, 3.0, 6, seed=9); Cd = candle((0.3, 2.6, 1.56), 0.8); D = dale((-1.6, -0.6, 0), -30)
        sg = sign("AISLE 3", (-2.4, 2.6, 4.2), size=(1.8, 0.1, 0.6), color=ORNG, tcol=WHITE, tsize=0.36)
        mouth_go(Cd["mouth"], f(0.05), f(0.85))
        for j, fr in enumerate(range(1, N, 4)): K(Cd["flame"], "scale", fr, (1, 1, 1.4 if j % 2 else 0.8))
        bu = bubble("FOR YOU, DALE:\n37¢ AND A KISS", (0.5, 1.8, 3.4), col=RED, w=2.6, h=0.9, ts=0.24); appear_at(bu, f(0.4))
        ht = text("<3", 0.4, RED, (0.3, 2.2, 3.0), extrude=0.03); appear_at(ht, f(0.68)); hop(ht, f(0.68), N, h=0.2)
        expr(D, f(0.7), eyes="wide")
        caps3("A CANDLE IN\nAISLE THREE", "THIRTY-SEVEN CENTS\nAND A KISS", "THE HORNY LITTLE\nWAX BASTARD", (WAX, PINK, RED), cuts=(0.3, 0.68))
        cam_key(c, 1, (-0.6, -4.0, 2.8), (0.0, 2.0, 2.1), lens=28); cam_key(c, N, (0.2, -0.6, 2.5), (0.3, 2.6, 2.3), lens=30)

    elif name == "spoon":
        store(); shelf_unit(0, 3.0, 6, seed=11); Sp = spoon((0.0, 2.55, 1.56), 0, 1.1); D = dale((-1.8, -0.4, 0), -35)
        mouth_go(Sp["mouth"], f(0.03), f(0.35)); bu = bubble("TELL ME\nI'M PRETTY", (1.1, 1.8, 3.9), col=INK, w=2.2, h=0.9, ts=0.28); appear_at(bu, f(0.08)); hide_from(bu, f(0.42))
        talk(D, f(0.42), f(0.52)); b2 = bubble("you're... pretty.", (-1.6, -0.2, 3.3), col=INK, w=2.4, h=0.6, ts=0.24); appear_at(b2, f(0.42)); hide_from(b2, f(0.6))
        soul(f(0.6), (-1.2, -0.4, 2.2)); expr(D, f(0.6), eyes="closed"); K(D["neck"], "rotation_euler", f(0.62), (R(15), 0, 0))
        fr_ = text("FREE", 0.3, GREEN, (0.0, 2.2, 2.9), extrude=0.02); appear_at(fr_, f(0.5))
        caps3("A WOODEN SPOON\nSAYS IT'S FREE", "IF DALE SAYS\nIT'S PRETTY", "NOT WORTH WHAT IT\nDID TO HIS SOUL", (WOOD, WHITE, (0.7, 0.8, 1.0)), cuts=(0.3, 0.58))
        cam_key(c, 1, (0.6, -1.6, 2.9), (-0.2, 2.2, 2.6), lens=28); cam_key(c, N, (0.2, -3.0, 2.9), (-0.7, 1.0, 2.5), lens=28)

    elif name == "sweat":
        store(); D = dale((0.0, 0.0, 0), 0); arms(D, 1, l=(5, 5), r=(75, -5))
        C = giftcard((1.2, -2.2, 2.0), None, 1.6, face_=True, brow="sad")
        drips(C["root"], [(-0.35, -0.05, 0.2), (0.3, -0.05, 0.22), (0.0, -0.05, 0.27)], f(0.05), N, fall=0.6, size=0.05, per=10)
        mouth_go(C["mouth"], f(0.2), f(0.95))
        for j, fr in enumerate(range(1, N, 5)): K(C["root"], "location", fr, (1.2 + (0.03 if j % 2 else -0.03), -2.2, 2.0))
        bu = bubble("IF I EXPIRE, I GO\nTO THE PLACE", (1.0, -2.0, 3.4), col=RED, w=2.6, h=0.8, ts=0.24); appear_at(bu, f(0.7))
        caps3("THE GIFT CARD\nSTARTS SWEATING", "IF YOU DON'T\nSPEND ME, I EXPIRE", "I GO TO\nTHE PLACE", (CARD, WHITE, RED), cuts=(0.3, 0.65))
        cam_key(c, 1, (0.4, -6.8, 2.6), (0.5, -1.0, 2.2), lens=28); cam_key(c, N, (0.5, -6.0, 2.5), (0.6, -1.0, 2.3), lens=28)

    elif name == "clearance":
        reset((0.4, 0.38, 0.36)); bpy.context.scene.view_settings.exposure = 0.85; plane((60, 60), (0.6, 0.58, 0.55))
        for x in (-2.2, 2.2): shelf_unit(x, 6, 14, rot=90, seed=int(x * 3))
        sg = sign("CLEARANCE", (0, 1.0, 4.4), size=(3.6, 0.12, 0.8), color=RED, tcol=YEL, tsize=0.5)
        box((4.4, 0.3, 6), (0.3, 0.28, 0.3), (0, 13.6, 3)); hole = box((1.8, 0.1, 2.6), DARK, (0, 13.4, 1.3))
        st = stairs((0, 13.0, 0.0), n=6); appear_at(hole, f(0.35)); appear_at(st, f(0.35))
        for k in range(4): b = box((0.06, 0.06, 0.06), (0.8, 0.3, 0.3), (0, 13.0, 1.0)); sparks(f(0.4) + k * 6, f(0.4) + k * 6 + 30, (0, 13.2, 1.2), n=3, color=(0.95, 0.4, 0.2), spread=0.8, size=0.08, seed=k)
        D = dale((-0.9, 3.0, 0), 180); walk(D, 1, f(0.3), (-0.9, 0.5, 0), (-0.9, 3.0, 0), step=6); face(D, 180, f(0.3)); K(D["neck"], "rotation_euler", f(0.4), (0, 0, R(180)))
        nw = sign("WASN'T THERE\nYESTERDAY", (1.6, 12.0, 3.4), size=(2.4, 0.1, 0.8), color=WHITE, tcol=RED, tsize=0.28); appear_at(nw, f(0.72))
        caps3("THE PLACE:\nTHE CLEARANCE\nAISLE", "A STAIRCASE\nGOING DOWN", "SURE AS HELL\nWASN'T THERE\nYESTERDAY", (RED, WHITE, YEL), cuts=(0.32, 0.65))
        cam_key(c, 1, (0.8, -4.0, 3.0), (0, 8, 1.8), lens=26); cam_key(c, N, (0.6, 4.5, 2.6), (0, 12, 1.2), lens=26)

    elif name == "basement":
        basement(); Fs = wallfish(); [fish_sing(F, 1 + (i * 7) % 20, N, rate=5 + i % 3) for i, F in enumerate(Fs)]
        for k in range(8): footspa((-7.5 + (k % 4) * 1.3, 4.0 + (k // 4) * 1.0, 0), s=1.0)
        Bm = [breadmaker((4.5 + (k % 3) * 1.1, 6.5 - (k // 3) * 1.1, 0), -20, 1.0) for k in range(6)]
        for i, B in enumerate(Bm): drips(B["root"], [(-0.15, -0.43, 0.5), (0.15, -0.43, 0.5)], f(0.35) + i * 3, N, fall=0.5, size=0.05, per=10)
        D = dale((0, -1.0, 0), 0); expr(D, f(0.2), eyes="wide")
        sg = sign("NOBODY WANTED IT", (0, 7.5, 6.8), size=(5.0, 0.12, 0.8), color=(0.4, 0.1, 0.1), tcol=WHITE, tsize=0.42)
        caps3("EVERY GIFT\nNOBODY WANTED", "BREAD MAKERS\nCRYING IN\nA CORNER", "TEN THOUSAND\nSINGING FISH", (WHITE, (0.6, 0.8, 1.0), FISHC), cuts=(0.32, 0.62))
        cam_key(c, 1, (0, -8.0, 3.6), (0, 4.0, 2.6), lens=24); cam_key(c, f(0.5), (3.0, -4.0, 3.0), (5.0, 6.0, 1.2), lens=26); cam_key(c, N, (0, -3.0, 2.8), (0, 8.8, 3.5), lens=24)

    elif name == "garysfish":
        basement(); Fs = wallfish(seed=2)
        G = fishplaque((0, 7.6, 3.0), s=1.6, label="GARY'S"); fish_sing(G, f(0.05), N, rate=5); notes(f(0.1), N, (0, 7.0, 4.0), n=6, col=YEL)
        bu = bubble("DAAAALE~", (2.0, 7.0, 4.6), col=INK, w=2.2, h=0.7, ts=0.36); appear_at(bu, f(0.4))
        hb = sign("WHITE ELEPHANT\n2026", (-2.3, 7.2, 4.6), size=(2.4, 0.1, 0.8), color=(0.1, 0.4, 0.2), tcol=WHITE, tsize=0.26); appear_at(hb, f(0.22))
        caps3("ONE OF THE FISH\nIS GARY'S", "FROM THE\nWHITE ELEPHANT", "WAITING ALL\nGODDAMN YEAR", (GOLD, WHITE, RED), cuts=(0.25, 0.55))
        cam_key(c, 1, (0.4, 1.5, 3.4), (0, 7.6, 3.2), lens=28); cam_key(c, N, (0.2, 3.5, 3.2), (0, 7.6, 3.2), lens=30)

    elif name == "fishdeal":
        basement(); Fs = wallfish(seed=3); G = fishplaque((0, 7.6, 3.0), s=1.6, label="GARY'S"); fish_sing(G, f(0.03), f(0.95), rate=6)
        s1 = sign("EVERYTHING 37¢", (-2.4, 7.0, 5.2), size=(3.2, 0.1, 0.7), color=GOLD, tcol=INK, tsize=0.36); appear_at(s1, f(0.12))
        s2 = sign("NO EXIT", (2.4, 7.0, 5.2), size=(2.0, 0.1, 0.7), color=RED, tcol=WHITE, tsize=0.4); appear_at(s2, f(0.45))
        D = dale((-1.2, 3.8, 0), 180); K(D["neck"], "rotation_euler", f(0.75), (R(-10), 0, R(-20)))
        caps3("EVERYTHING DOWN\nHERE: 37 CENTS", "NOTHING IS\nALLOWED TO LEAVE", "A HELL OF A\nBUSINESS MODEL", (GOLD, RED, WHITE), cuts=(0.33, 0.66))
        cam_key(c, 1, (1.6, -1.0, 3.6), (0, 7.0, 3.4), lens=26); cam_key(c, N, (0.6, 1.0, 3.6), (0, 7.0, 3.8), lens=26)

    elif name == "chase":
        basement(0.8); stairs((0, 2.0, 0.0), n=12, down=False)
        D = dale((0, 0, 0), 180); hold(D); Fsp = footspa((0, -0.65, -0.35), D["hands"][1], 0.8, plastic=True); Fsp["root"].parent = D["torso"]; Fsp["root"].location = (0, -0.75, 0.25)
        walk(D, 1, N, (0, -2.0, 0), (0, 7.0, 4.0), step=4); hold(D, 2); hold(D, N)
        for k in range(5):
            B = breadmaker((0, -4.5 - k * 1.3, 0), 180, 0.8, brow="angry"); bx = (k % 2) * 0.8 - 0.4
            K(B["root"], "location", 1, (bx, -4.5 - k * 1.3, 0)); K(B["root"], "location", N, (bx, 4.5 - k * 1.3, 2.6 - k * 0.6)); mouth_go(B["mouth"], 1, N, rate=3)
        for j in range(4): ex = text("BEEP", 0.35, RED, (1.0, -5 + j * 1.6, 1.8 + j * 0.3), rot=(R(90), 0, R(90)), extrude=0.02); appear_at(ex, f(0.25) + j * 5)
        caps3("DALE GRABS A\nFOOT SPA AND RUNS", "THE BREAD MAKERS\nCHASE HIM", "LIKE A FIRE DRILL\nFROM HELL", (SPA, WHITE, RED), cuts=(0.3, 0.6))
        cam_key(c, 1, (7.5, -2.0, 3.0), (0, -1.0, 1.4), lens=22); cam_key(c, N, (7.5, 4.0, 5.0), (0, 4.0, 3.0), lens=22)

    elif name == "slam":
        store(); dr = empty("door", None, (0, 2.5, 0)); box((2.0, 0.15, 3.0), (0.6, 0.55, 0.5), (0, 0, 1.5), dr); sign("CLEARANCE", (0, -0.12, 3.4), size=(2.2, 0.08, 0.4), color=RED, tcol=YEL, tsize=0.24, parent=dr)
        K(dr, "rotation_euler", 1, (0, 0, R(80))); K(dr, "rotation_euler", f(0.06), (0, 0, 0))
        D = dale((0.6, 0.2, 0), 180); hold(D); K(D["root"], "rotation_euler", f(0.12), (0, 0, R(180))); K(D["root"], "rotation_euler", f(0.2), (0, 0, R(0)))
        Fsp = footspa((0, 0, 0), D["torso"], 0.8, plastic=True); Fsp["root"].location = (0, -0.75, 0.25)
        for j, fr in enumerate(range(f(0.35), N, 2)): K(Fsp["root"], "rotation_euler", fr, (0, R(5 if j % 2 else -5), 0))
        win = empty("win", None, (-3.5, 3.0, 2.8)); box((2.6, 0.1, 1.8), (0.55, 0.8, 1.0), (0, 0, 0), win); box((2.8, 0.15, 0.1), WHITE, (0, -0.02, 0), win); box((0.1, 0.15, 1.9), WHITE, (0, -0.02, 0), win)
        sun = ball((0.5, 0.1, 0.5), YEL, (-3.0, 2.9, 3.2)); appear_at(sun, f(0.6))
        q = text("!!!", 0.4, YEL, (0.6, -0.6, 2.8), extrude=0.02); appear_at(q, f(0.62))
        caps3("HE SLAMS THE\nCLEARANCE DOOR", "THE FOOT SPA\nIS SHAKING", "NEVER SEEN A\nGODDAMN WINDOW", (RED, SPA, YEL), cuts=(0.3, 0.58))
        cam_key(c, 1, (2.6, -5.0, 2.8), (0, 1.5, 1.6), lens=26); cam_key(c, N, (0.0, -3.2, 2.6), (-0.6, 1.0, 2.0), lens=26)

    elif name == "ringup":
        store(); R_ = register((0, 1.0, 0), 0, screen="$0.37"); Sl = sloth((0, 2.3, 0), 0); arms(Sl, 1, l=(5, 5), r=(5, -5)); arms(Sl, f(0.3), l=(5, 5), r=(60, -10))
        z = text("$0.00", 0.16, (1.0, 0.4, 0.3), (0.8, 0.62, 1.76), extrude=0.005); appear_at(z, f(0.68)); hide_from(R_["screen"], f(0.68))
        C = giftcard((-0.9, 0.2, 1.4), None, 1.0); C2 = giftcard((-0.9, 0.19, 1.4), None, 1.0, amount="$0.00"); hide_from(C["root"], f(0.68)); appear_at(C2["root"], f(0.68))
        ev = sign("EVEN.", (1.9, 0.6, 3.0), size=(1.2, 0.08, 0.5), color=WHITE, tcol=INK, tsize=0.34); appear_at(ev, f(0.45))
        caps3("THE SLOTH\nRINGS IT UP", "THIRTY-SEVEN\nCENTS, EVEN", "THE CARD\nHITS ZERO", (WHITE, GOLD, RED), cuts=(0.3, 0.62))
        cam_key(c, 1, (0.8, -3.8, 3.0), (0, 1.0, 1.9), lens=28); cam_key(c, N, (0.4, -2.4, 2.6), (-0.2, 0.8, 1.7), lens=30)

    elif name == "sigh":
        store(); C = giftcard((0, -1.0, 2.0), None, 1.8, amount="$0.00", face_=True)
        K(C["root"], "rotation_euler", 1, (0, 0, 0)); K(C["root"], "rotation_euler", f(0.35), (R(-12), 0, 0)); K(C["root"], "location", f(0.35), (0, -1.0, 1.85))
        puff((0, -1.4, 2.2), f(0.05), n=6, col=(0.85, 0.9, 0.95), size=0.35, gap=5, life=30, rise=0.9)
        halo = cyl(0.35, 0.05, GOLD, (0, -1.0, 2.75), verts=14); appear_at(halo, f(0.4)); K(halo, "location", f(0.4), (0, -1.0, 2.75)); K(halo, "location", N, (0, -1.0, 3.1))
        Sl = sloth((2.4, 1.6, 0), -20); tr = box((0.07, 0.07, 0.1), TEAR, (0.2, -0.45, 0.32), Sl["neck"]); K(tr, "scale", 1, (0, 0, 0), "CONSTANT"); K(tr, "scale", f(0.72), (0.07, 0.07, 0.1), "CONSTANT")
        K(tr, "location", f(0.72), (0.2, -0.45, 0.32), "LINEAR"); K(tr, "location", N, (0.25, -0.5, -0.3), "LINEAR")
        caps3("ONE LONG SIGH", "DIES HAPPY", "THE SLOTH SHEDS\nONE SLOW-ASS TEAR", ((0.7, 0.85, 1.0), GOLD, TEAR), cuts=(0.35, 0.62))
        cam_key(c, 1, (0.4, -5.2, 2.4), (0, -1.0, 2.1), lens=30); cam_key(c, f(0.62), (0.4, -4.8, 2.4), (0, -1.0, 2.2), lens=30); cam_key(c, N, (1.0, -3.0, 2.8), (2.4, 1.6, 2.6), lens=30)

    elif name == "bawl":
        store(); D = dale((0, 0, 0), 0); hold(D); Fsp = footspa((0, 0, 0), D["torso"], 0.9, plastic=False, brow="sad"); Fsp["root"].location = (0, -0.8, 0.25)
        mouth_go(Fsp["mouth"], f(0.02), N, rate=3, amt=4.0); drips(Fsp["root"], [(-0.12, -0.45, 0.32), (0.12, -0.45, 0.32)], f(0.03), N, fall=0.6, size=0.05, per=8)
        for j, fr in enumerate(range(1, N, 3)): K(Fsp["root"], "rotation_euler", fr, (0, R(4 if j % 2 else -4), 0))
        bu = bubble("I MISS MY\nFRIENDS!", (1.4, -0.6, 3.4), col=TEAR, w=2.0, h=0.8, ts=0.28); appear_at(bu, f(0.35))
        expr(D, f(0.5), eyes="closed"); K(D["neck"], "rotation_euler", f(0.5), (R(-8), 0, 0))
        caps3("THE FOOT SPA\nSTARTS BAWLING", "FOR ITS FRIENDS\nIN THE BASEMENT", "LOUD AS HELL", (SPA, WHITE, RED), cuts=(0.3, 0.62))
        cam_key(c, 1, (0.6, -4.2, 2.4), (0, 0, 1.9), lens=30); cam_key(c, N, (0.4, -3.2, 2.3), (0, -0.5, 1.8), lens=30)

    elif name == "refund":
        store(); R_ = register((0, 1.0, 0), 0, screen="REFUND"); Sl = sloth((0, 2.3, 0), 0)
        D = dale((-1.0, -0.4, 0), 20); walk(D, 1, f(0.3), (-1.8, -3.0, 0), (-1.0, -0.4, 0), step=6); face(D, 20, f(0.3)); hold(D, 2); hold(D, f(0.3))
        Fsp = footspa((0, 0, 0), D["torso"], 0.8, plastic=False); Fsp["root"].location = (0, -0.75, 0.25); hide_from(Fsp["root"], f(0.45))
        Fs2 = footspa((-0.6, 0.9, 1.15), None, 0.8, plastic=False); appear_at(Fs2["root"], f(0.45))
        arms(Sl, f(0.62), l=(5, 5), r=(80, 20)); NC = giftcard((0, -0.2, -0.1), Sl["hands"][1], 0.6, amount="$0.37", worn=False); appear_at(NC["root"], f(0.62))
        big = giftcard((0.9, -1.8, 2.8), None, 1.0, amount="$0.37", worn=False); appear_at(big["root"], f(0.8)); sparks(f(0.8), N, (0.9, -1.9, 2.8), n=14, color=GOLD, spread=1.2, size=0.08)
        caps3("DALE RETURNS IT", "HIS REFUND:", "A BRAND-NEW\nGIFT CARD", (WHITE, YEL, GOLD), cuts=(0.4, 0.7))
        cam_key(c, 1, (0.8, -5.2, 3.0), (-0.4, 0.6, 1.8), lens=26); cam_key(c, N, (0.8, -4.4, 2.8), (0.2, 0, 2.2), lens=28)

    h.finalize_caps()
    bpy.context.scene.frame_set(1)
    return N


if __name__ == "__main__":
    k = int(sys.argv[1]); N = int(sys.argv[2]); out = sys.argv[3]
    build(SHOTS[k][1], N)
    from kit import render_frames
    render_frames(out, N)
