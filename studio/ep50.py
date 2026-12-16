"""Episode 50: You Are Here (random pick 2026-12-12-B)."""
import sys, random, math
sys.path.insert(0, "/home/claude/deadhead-dale/studio")

S = [l for l in '''Dale pulls his rig into a rest area outside Elko, Nevada, at four in the morning to check the big map by the bathrooms.
He finds the little red dot that says YOU ARE HERE, and while he's looking right at it, the dot slides two inches to the left.
Then a tiny voice comes out of the map and says, catch me, fatass.
Dale chases it with his finger across half of Nevada, and the dot hides in Lake Tahoe like a slippery little bitch.
Behind him, the vending machine laughs so hard it drops a free bag of Funyuns, the only nice thing it's done in its whole shitty life.
A trucker named Moose walks out of the men's room in a bathrobe and says the dot does this every night, and nobody's ever caught the damn thing.
Dale lunges, trips, and falls face-first into the map, and now he's three inches tall, standing on Interstate 80, which is just red ink and smells like a goddamn marker.
The little picnic-table symbols are real picnic tables, and a family of tiny ink bears is having a barbecue, and they won't share one hot dog, the cheap furry assholes.
He finds the dot in Tahoe, floating on an inner tube with a margarita, and it says, buddy, I've been YOU ARE HERE for thirty years, I need a goddamn vacation.
Dale says he's got a load of eggs due in Sacramento by noon and he doesn't give one tiny shit about its vacation.
The dot cries, and one little red tear rolls all the way down to Death Valley.
So they trade: the dot hauls the eggs, and Dale stands in for YOU ARE HERE, glowing red on the map by the bathrooms.
Out in the lot, the dot climbs into the cab, can't reach the pedals, and drives off anyway, honking like a fucking maniac.
Every trucker who walks by looks at Dale glowing on the map and says, damn, at least I finally know where the hell I am.
Moose taps on the glass and says Dale looks real good up there, very accurate, the sweet dumb bastard.
At hour three, a raccoon uses Dale to find the dumpster and still gets lost, the useless trash goblin.
At sunrise the dot comes back, sunburned and happy, with a signed delivery receipt and somebody's eggs all over the windshield.
Dale climbs out of the map full size, mustache crooked, and shakes the dot's hand, or whatever the hell it's got.
He drives forty minutes down the interstate, realizes he has no fucking idea where he is, and turns around for the rest area.'''.split("\n")]

SHOTS = list(enumerate(['rest', 'slide', 'fatass', 'chase', 'vending', 'moose', 'fall', 'bears', 'tahoe', 'eggs', 'tear', 'trade',
                        'drive', 'truckers', 'tap', 'raccoon', 'sunrise', 'shake', 'next']))

SFX = {"rest": [(0.02, "horn", 0.35), (0.35, "steps", 0.5)],
       "slide": [(0.25, "ding", 0.3), (0.72, "dotslide", 1.0), (0.86, "scratch", 0.5)],
       "fatass": [(0.05, "whispers", 0.3), (0.62, "boing", 0.6)],
       "chase": [(0.05, "dotslide", 0.8), (0.28, "squeak", 0.6), (0.6, "splat", 0.6), (0.75, "gurgle", 0.4)],
       "vending": [(0.08, "vendlaugh", 1.0), (0.88, "rimshot", 0.35)],
       "moose": [(0.03, "exitdoor", 0.6), (0.2, "steps", 0.4), (0.8, "burp", 0.5)],
       "fall": [(0.05, "mapfall", 1.0), (0.38, "bulbpop", 0.3), (0.72, "marker", 0.8)],
       "bears": [(0.1, "sizzle", 0.7), (0.62, "growl", 0.8)],
       "tahoe": [(0.04, "mariachi", 0.4), (0.3, "shaker", 0.35), (0.85, "trombone", 0.3)],
       "eggs": [(0.25, "chick", 0.6), (0.75, "buzz", 0.5)],
       "tear": [(0.02, "tinysobs", 0.8), (0.45, "slide", 0.6)],
       "trade": [(0.05, "keyjingle", 0.8), (0.55, "choir", 0.6)],
       "drive": [(0.03, "slam", 0.5), (0.42, "maniactruck", 1.0)],
       "truckers": [(0.03, "steps", 0.4), (0.35, "gasp", 0.4), (0.7, "applause", 0.3)],
       "tap": [(0.03, "knock", 1.0), (0.75, "laugh", 0.4)],
       "raccoon": [(0.05, "raccoons", 0.8), (0.58, "thud", 0.8), (0.78, "registerdrop", 0.4)],
       "sunrise": [(0.02, "crow", 0.3), (0.45, "receipt", 0.4), (0.7, "eggsplat", 0.8)],
       "shake": [(0.04, "pageflip", 0.9), (0.4, "kneepop", 0.6), (0.65, "squeak", 0.6)],
       "next": [(0.03, "whoosh", 0.3), (0.45, "scratch", 0.5), (0.7, "beep", 0.5)]}

INK = (0.08, 0.08, 0.1); GOLD = (0.95, 0.75, 0.15); RED = (0.85, 0.12, 0.1); DOT = (0.95, 0.1, 0.08); YEL = (0.98, 0.8, 0.1)
GREEN = (0.15, 0.55, 0.3); LBLUE = (0.5, 0.75, 1.0); NIGHT = (0.05, 0.07, 0.18); ASPH = (0.22, 0.22, 0.25); GRAY = (0.45, 0.45, 0.48); LGRAY = (0.75, 0.75, 0.77)
METAL = (0.7, 0.72, 0.75); WALLC = (0.72, 0.62, 0.48); WOODD = (0.35, 0.22, 0.13)
PAPER = (0.93, 0.89, 0.74); NEV = (0.8, 0.88, 0.62); CALI = (0.97, 0.8, 0.6); WATER = (0.3, 0.62, 0.9); ROAD = (0.88, 0.15, 0.12); INKB = (0.16, 0.2, 0.45)
PINK = (0.98, 0.55, 0.5); ROBE = (0.35, 0.55, 0.75)

A = lambda u, v: ((u - 0.5) * 2.3 + 0.3, (v - 0.5) * 3.5)           # Nevada (0..1) -> map art metres
TAHOE = A(0.0, 0.57); ELKO = A(0.7, 0.83); DEATHV = A(0.5, 0.2); SACTO = A(-0.36, 0.5)
MZ = 3.05                                                          # wall map centre height


def build(name, N):
    import bpy
    from common import tools
    from kit import (reset, person, cam_key, arms, walk, expr, talk, face, hide_from, K, box, ball, cyl, cone, plane, text, empty, mat, link,
                     R, WHITE, BLACK, SKIN, BROWN, MOUTH, PLAID, sign, semi, trucker, confetti)
    h = tools(N); f = h.f; appear_at = h.appear_at; caps3 = h.caps3; cut = h.cut; mouth_go = h.mouth_go; bubble = h.bubble
    facebits = h.facebits; drips = h.drips; hop = h.hop; puff = h.puff; sparks = h.sparks; c = None

    # ------------------------------------------------------------ the map
    def poly(pts, col, parent, z=0.0):
        me = bpy.data.meshes.new("poly"); me.from_pydata([(x, y, 0) for x, y in pts], [], [list(range(len(pts)))[::-1 if area(pts) < 0 else 1]]); me.update()
        o = link(bpy.data.objects.new("poly", me)); me.materials.append(mat(col)); o.parent = parent; o.location = (0, 0, z); return o

    def area(p): return sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))

    def seg(a, b, w, col, parent, z, hh=0.008):
        d = math.hypot(b[0] - a[0], b[1] - a[1]); box((d + w * 0.6, w, hh), col, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, z), parent, rot=(0, 0, math.atan2(b[1] - a[1], b[0] - a[0])))

    def art(parent, rw=0.07, icons=True, lab=1.0):
        """Map drawn in the parent's local XY plane, +z toward the viewer."""
        W, H = 2.35, 2.05
        poly([(-W, -H), (W, -H), (W, H), (-W, H)], PAPER, parent, 0)
        nv = [A(0, 1), A(1, 1), A(1, 0.16), A(0.91, 0.15), A(0.88, 0), A(0, 0.57)]
        poly([(-W, -H), (A(0.88, 0)[0], -H), A(0.88, 0), A(0, 0.57), A(0, 1), (-W, A(0, 1)[1])], CALI, parent, 0.004)
        poly(nv, NEV, parent, 0.008)
        for i in range(len(nv)): seg(nv[i], nv[(i + 1) % len(nv)], 0.03, INKB, parent, 0.012)
        for k in range(1, 8): seg((-W, -H + k * 0.512), (W, -H + k * 0.512), 0.008, (0.7, 0.72, 0.6), parent, 0.010, 0.002)
        for k in range(1, 9): seg((-W + k * 0.522, -H), (-W + k * 0.522, H), 0.008, (0.7, 0.72, 0.6), parent, 0.010, 0.002)
        i80 = [(W, A(1, 0.82)[1]), A(1, 0.82), ELKO, A(0.38, 0.86), A(0.22, 0.71), A(0.03, 0.66), A(-0.12, 0.6), SACTO, (-W, A(0, 0.44)[1])]
        for a, b in zip(i80, i80[1:]): seg(a, b, rw, ROAD, parent, 0.016)
        i15 = [A(1, 0.22), A(0.8, 0.12), A(0.62, -0.06)]
        for a, b in zip(i15, i15[1:]): seg(a, b, rw * 0.7, INKB, parent, 0.015)
        lk = [(TAHOE[0] + 0.02 + 0.19 * math.cos(t * 0.5236) * (1 + 0.15 * (t % 2)), TAHOE[1] - 0.03 + 0.26 * math.sin(t * 0.5236)) for t in range(12)]
        poly(lk, WATER, parent, 0.020)
        fl = lambda s, sz, col, p, rz=0: text(s, sz * lab, col, (p[0], p[1], 0.022), parent, rot=(0, 0, rz), extrude=0.002)
        fl("NEVADA", 0.34, (0.42, 0.55, 0.32), A(0.6, 0.55)); fl("CALIFORNIA", 0.2, (0.75, 0.5, 0.3), (-1.2, -0.95))
        fl("LAKE TAHOE", 0.11, INKB, (TAHOE[0] - 0.55, TAHOE[1] - 0.22)); fl("ELKO", 0.12, INK, (ELKO[0] + 0.05, ELKO[1] - 0.17)); fl("DEATH VALLEY", 0.12, RED, (DEATHV[0] - 0.25, DEATHV[1] - 0.15))
        fl("SACRAMENTO", 0.11, INK, (SACTO[0] - 0.1, SACTO[1] - 0.14)); fl("80", 0.13, RED, (A(0.42, 0.93)))
        for p in (ELKO, SACTO, A(0.03, 0.655), A(0.82, 0.14)): cyl(0.045, 0.01, INK, (p[0], p[1], 0.022), parent, verts=10)
        if icons:
            for u, v in ((0.2, 0.9), (0.85, 0.65), (0.15, 0.5), (0.75, 0.35), (-0.35, 0.85), (-0.5, 0.25)):
                x, y = A(u, v); poly([(x - 0.07, y), (x + 0.07, y), (x, y + 0.2)], GREEN, parent, 0.018)
            for u, v in ((0.55, 0.72), (0.4, 0.45)):
                x, y = A(u, v); box((0.2, 0.035, 0.006), WOODD, (x, y + 0.05, 0.02), parent); box((0.035, 0.12, 0.006), WOODD, (x - 0.05, y, 0.02), parent); box((0.035, 0.12, 0.006), WOODD, (x + 0.05, y, 0.02), parent)

    def wallpos(p, y=-0.16): return (p[0], y, MZ + p[1])

    def dotman(loc, s=0.3, parent=None, limbs=False, shades=False, brow=None, label=True, burnt=False):
        g = empty("dot", parent, loc); g.scale = (s, s, s); col = DOT if not burnt else (1.0, 0.32, 0.22)
        ball((1.0, 0.6, 1.0), col, (0, 0, 0), g, sub=3)
        m = facebits(g, (0, -0.31, 0.08), s=1.15, brow=brow, shades=shades)
        if burnt:
            for x, z in ((-0.3, 0.3), (0.32, -0.05), (0.12, 0.4)): box((0.14, 0.03, 0.08), PINK, (x, -0.27, z), g, rot=(0, R(x * 90), 0))
        G = dict(root=g, mouth=m, arms=[], legs=[])
        if limbs:
            for x in (-1, 1):
                a = empty("da", g, (x * 0.46, 0, 0.0)); box((0.09, 0.09, 0.42), INK, (0, 0, -0.2), a); ball((0.2, 0.2, 0.2), WHITE, (0, 0, -0.45), a); a.rotation_euler = (0, R(-x * 35), 0); G["arms"].append(a)
                l = empty("dl", g, (x * 0.2, 0, -0.42)); box((0.09, 0.09, 0.4), INK, (0, 0, -0.18), l); box((0.18, 0.3, 0.1), WHITE, (0, -0.07, -0.4), l); G["legs"].append(l)
        if label:
            G["label"] = lb = empty("lb", g, (0, 0, 0.85)); box((2.3, 0.1, 0.42), WHITE, (0, 0, 0), lb); text("YOU ARE HERE", 0.34, RED, (0, -0.07, 0), lb, extrude=0.01)
        return G

    def legs_go(G, f0, f1, rate=4):
        for i, fr in enumerate(range(f0, f1, rate)):
            for k, l in enumerate(G["legs"]): K(l, "rotation_euler", fr, (R(35 if (i + k) % 2 else -35), 0, 0))

    # ------------------------------------------------------------ sets
    def vend(loc, rot=0, happy=True):
        g = empty("vend", None, loc); g.rotation_euler = (0, 0, R(rot))
        box((1.9, 1.1, 3.6), (0.15, 0.35, 0.75), (0, 0, 1.8), g); box((1.3, 0.06, 1.5), (0.75, 0.88, 0.95), (-0.18, -0.55, 1.75), g)
        rnd = random.Random(3)
        for r in range(3):
            for k in range(4): box((0.22, 0.05, 0.32), rnd.choice([RED, GOLD, GREEN, (0.9, 0.5, 0.1), (0.6, 0.3, 0.7)]), (-0.66 + k * 0.32, -0.59, 1.25 + r * 0.48), g)
        box((0.3, 0.06, 0.7), INK, (0.7, -0.55, 1.8), g); box((1.2, 0.08, 0.4), INK, (-0.15, -0.55, 0.5), g); box((1.9, 0.08, 0.16), YEL, (0, -0.55, 3.5), g)
        m = facebits(g, (0, -0.58, 3.02), s=1.25, mouth_w=0.5)
        return g, m

    def rest(sky=NIGHT, bldg=True, stars=True, mapped=True, vending=True):
        reset(sky); bpy.context.scene.view_settings.exposure = 0.85
        plane((160, 160), ASPH); plane((60, 5.5), (0.62, 0.61, 0.58), (0, -2.0, 0.01))
        for x in range(-20, 21, 4): box((0.15, 5, 0.01), WHITE, (x, -9, 0.02))
        if stars:
            rnd = random.Random(2)
            for i in range(70): box((0.3, 0.3, 0.3), (1, 1, 0.9), (rnd.uniform(-60, 60), 90, rnd.uniform(14, 70)))
        box((26, 6, 6.0), WALLC, (0, 3.1, 3.0)); box((27, 7.4, 0.5), WOODD, (0, 2.8, 6.2))
        for k in range(5): box((26, 0.02, 0.03), (0.6, 0.5, 0.38), (0, 0.09, 0.6 + k * 1.1))
        for x, l in ((-4.6, "MEN"), (6.6, "WOMEN")):
            box((1.7, 0.1, 3.3), (0.25, 0.4, 0.38), (x, 0.06, 1.65)); box((1.2, 0.1, 0.5), INKB, (x, 0.02, 3.75)); text(l, 0.36, WHITE, (x, -0.05, 3.75))
        if mapped:
            box((5.0, 0.16, 4.4), WOODD, (0, 0.04, MZ)); g = empty("map", None, (0, -0.06, MZ)); g.rotation_euler = (R(90), 0, 0); art(g)
            box((4.6, 0.3, 0.1), (1, 1, 0.9), (0, -0.25, MZ + 2.38))
        if vending: return vend((3.95, -0.6, 0))

    def flat(S=9.0, rw=0.16, bg=(0.5, 0.45, 0.3)):
        """Standing ON the map: the art, laid on the floor and blown up."""
        reset(bg); bpy.context.scene.view_settings.exposure = 0.7
        plane((300, 300), PAPER, (0, 0, -0.05)); g = empty("map", None, (0, 0, 0)); g.scale = (S, S, 1.0); art(g, rw=rw, icons=False)
        return lambda p: (p[0] * S, p[1] * S)

    def tree(x, y, s=1.0):      # flat cut-out map symbol tree
        g = empty("tr", None, (x, y, 0)); g.scale = (s, s, s)
        box((0.2, 0.06, 0.6), INKB, (0, 0, 0.3), g)
        for k in range(3): cone(0.9 - k * 0.22, 0.02, 0.9, GREEN, (0, 0, 1.0 + k * 0.6), g, verts=4).scale = (1, 0.1, 1)

    def table(x, y):
        g = empty("pt", None, (x, y, 0)); box((2.2, 0.8, 0.12), INKB, (0, 0, 1.0), g)
        for sy in (-0.75, 0.75): box((2.2, 0.35, 0.1), INKB, (0, sy, 0.55), g)
        for sx in (-0.8, 0.8): box((0.1, 1.5, 0.1), INKB, (sx, 0, 0.5), g); box((0.1, 0.1, 1.0), INKB, (sx, 0, 0.5), g)
        return g

    # ------------------------------------------------------------ characters
    def dale(loc=(0, 0, 0), rot=0, **kw):
        D = person("dale", **kw); D["root"].location = loc; face(D, rot); return D

    def glow_dale(p=(0.2, -0.1), s=0.62, y=-0.22, loc=None):
        RD = (1.0, 0.22, 0.15)
        D = person("glow", shirt=RD, pants=(0.85, 0.1, 0.08), skin=(1.0, 0.5, 0.4)); D["root"].scale = (s, s * 0.45, s)
        D["root"].location = loc or (p[0], y, MZ + p[1] - 1.1 * s)
        cz = D["root"].location.z + 1.15 * s
        for k, (r, col) in enumerate(((1.35, (1.0, 0.75, 0.65)), (1.05, (1.0, 0.55, 0.45)))):
            o = cyl(r * s, 0.01, col, (D["root"].location.x, y + 0.13 - k * 0.012, cz), rot=(R(90), 0, 0), verts=24)
            for i, fr in enumerate(range(1, N, 10)): K(o, "scale", fr, (1, 1, 1) if i % 2 else (1.14, 1.14, 1))
        lb = empty("lb", None, (D["root"].location.x, y - 0.1, cz + 1.86 * s)); box((2.2 * s, 0.05, 0.42 * s), WHITE, (0, 0, 0), lb); text("YOU ARE HERE", 0.34 * s, RED, (0, -0.04, 0), lb, extrude=0.01)
        return D

    def moose(loc, rot=0):
        M = person("moose", shirt=ROBE, pants=SKIN, hat=None, belly=True, mustache=False, hair=(0.45, 0.28, 0.15))
        M["root"].scale = (1.22, 1.22, 1.22); M["root"].location = loc; face(M, rot)
        box((1.02, 0.74, 0.62), ROBE, (0, 0, -0.22), M["torso"]); box((0.98, 0.9, 0.1), WHITE, (0, -0.03, 0.08), M["torso"])
        for x in (-1, 1): box((0.12, 0.05, 0.8), WHITE, (x * 0.17, -0.5, 0.48), M["torso"], rot=(0, R(x * 20), 0))
        box((0.1, 0.08, 0.35), WHITE, (0.1, -0.52, -0.12), M["torso"])
        ball((0.7, 0.4, 0.55), (0.45, 0.28, 0.15), (0, -0.28, 0.02), M["neck"])                       # beard
        box((0.2, 0.06, 0.05), MOUTH, (0, -0.49, 0.1), M["neck"])
        cyl(0.13, 0.28, WHITE, (0, -0.1, 0.0), M["hands"][1], verts=8)                                 # mug
        return M

    def raccoon(loc, rot=0, s=1.0):
        g = empty("raccoon", None, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s, s, s)
        for x in (-0.18, 0.18): box((0.18, 0.2, 0.4), GRAY, (x, 0, 0.2), g); box((0.22, 0.3, 0.08), BLACK, (x, -0.05, 0.03), g)
        ball((0.78, 0.6, 0.95), GRAY, (0, 0, 0.78), g, sub=2); ball((0.5, 0.3, 0.7), LGRAY, (0, -0.2, 0.75), g, sub=2)
        nk = empty("rneck", g, (0, 0, 1.25))
        ball((0.68, 0.56, 0.52), GRAY, (0, 0, 0.2), nk, sub=2); ball((0.3, 0.34, 0.22), LGRAY, (0, -0.26, 0.1), nk); ball((0.1, 0.1, 0.09), BLACK, (0, -0.43, 0.14), nk)
        box((0.62, 0.08, 0.17), BLACK, (0, -0.23, 0.27), nk)
        for x in (-0.14, 0.14): box((0.12, 0.04, 0.13), WHITE, (x, -0.28, 0.27), nk); box((0.05, 0.05, 0.07), BLACK, (x, -0.29, 0.265), nk)
        for x in (-0.23, 0.23): cone(0.12, 0, 0.22, GRAY, (x, 0, 0.5), nk, verts=4)
        ar = []
        for x in (-1, 1): a = empty("ra", g, (x * 0.36, -0.05, 1.05)); box((0.15, 0.15, 0.45), GRAY, (0, 0, -0.2), a); ball((0.16, 0.16, 0.16), BLACK, (0, 0, -0.46), a); ar.append(a)
        tl = empty("tail", g, (0, 0.3, 0.4)); tl.rotation_euler = (R(-50), 0, 0)
        for k in range(6): cyl(0.14, 0.14, BLACK if k % 2 else GRAY, (0, 0, 0.07 + k * 0.14), tl, verts=8)
        return dict(root=g, neck=nk, arms=ar)

    def bear(loc, rot=0, s=1.0, apron=False, hold=False):
        g = empty("bear", None, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s, s, s); B = INKB; L = (0.55, 0.6, 0.82)
        for x in (-0.22, 0.22): box((0.26, 0.3, 0.45), B, (x, 0, 0.22), g)
        ball((1.0, 0.8, 1.15), B, (0, 0, 0.95), g, sub=2); ball((0.65, 0.3, 0.75), L if not apron else WHITE, (0, -0.31, 0.9), g, sub=2)
        hd = empty("bh", g, (0, -0.05, 1.65)); ball((0.8, 0.7, 0.7), B, (0, 0, 0.08), hd, sub=2); ball((0.4, 0.3, 0.28), L, (0, -0.32, -0.02), hd); ball((0.13, 0.1, 0.1), BLACK, (0, -0.48, 0.05), hd)
        for x in (-1, 1): ball((0.24, 0.14, 0.24), B, (x * 0.3, 0, 0.42), hd); box((0.11, 0.04, 0.13), WHITE, (x * 0.16, -0.33, 0.2), hd); box((0.05, 0.05, 0.08), BLACK, (x * 0.16, -0.35, 0.19), hd); box((0.2, 0.05, 0.05), BLACK, (x * 0.16, -0.35, 0.3), hd, rot=(0, R(x * 20), 0))
        if apron: cyl(0.2, 0.3, WHITE, (0, 0, 0.55), hd, verts=8); ball((0.6, 0.5, 0.3), WHITE, (0, 0, 0.75), hd)
        ar = []
        for x in (-1, 1): a = empty("ba", g, (x * 0.46, -0.05, 1.3)); box((0.2, 0.2, 0.6), B, (0, 0, -0.26), a); a.rotation_euler = (0, R(-x * 20), 0); ar.append(a)
        if hold: hotdog((0, -0.1, -0.62), ar[1], 1.1); ar[1].rotation_euler = (R(-70), 0, R(15))
        return dict(root=g, head=hd, arms=ar)

    def hotdog(loc, parent=None, s=1.0):
        g = empty("hd", parent, loc); g.scale = (s, s, s); ball((0.6, 0.28, 0.2), (0.88, 0.62, 0.3), (0, 0, 0), g, sub=2); cyl(0.07, 0.72, (0.75, 0.22, 0.12), (0, 0, 0.09), g, rot=(0, R(90), 0), verts=8); box((0.5, 0.03, 0.03), YEL, (0, 0, 0.16), g); return g

    def eggs(loc, parent=None, s=1.0):
        g = empty("eggs", parent, loc); g.scale = (s, s, s); box((1.2, 0.7, 0.3), (0.6, 0.6, 0.58), (0, 0, 0.15), g)
        for x in range(4):
            for y in range(2): ball((0.24, 0.24, 0.32), WHITE, (-0.42 + x * 0.28, -0.16 + y * 0.32, 0.36), g)
        return g

    def incab(T, kind, fr=None):
        """Driver seen through the windshield."""
        if kind == "dot": return dotman((0, -1.42, 2.3), 0.85, T, label=False)
        D = person("drv"); D["root"].parent = T; D["root"].location = (0, -1.15, 1.0); return D

    def egged(T):
        for k, (x, z) in enumerate(((-0.7, 2.75), (0.3, 2.95), (0.75, 2.35), (-0.2, 2.2), (-0.8, 1.6), (0.5, 1.4))):
            y = -1.42 if z > 2.05 else -3.1
            ball((0.55, 0.06, 0.5), WHITE, (x, y, z), T, sub=2); ball((0.2, 0.14, 0.2), YEL, (x, y - 0.02, z), T); box((0.1, 0.04, 0.4), WHITE, (x + 0.1, y, z - 0.35), T)

    # ------------------------------------------------------------ shots
    if name == "rest":
        rest(); T = semi((-7.5, -13, 0), 0, label="DALE'S EGGS")
        K(T, "location", 1, (-5.6, -3.4, 0)); K(T, "location", f(0.22), (-5.6, -8.4, 0))
        D = dale((-1.2, -9, 0), 180); walk(D, f(0.22), f(0.72), (-3.0, -8.6, 0), (-1.0, -2.4, 0)); face(D, 165)
        sg = sign("REST AREA", (0, -0.2, 6.1), size=(4.4, 0.2, 0.8), color=(0.1, 0.25, 0.6), tcol=WHITE, tsize=0.6)
        for x in (-2.0, 2.0): cyl(0.05, 0.3, YEL, (x, -0.3, 5.5), verts=6)
        dotman(wallpos(ELKO), 0.2)
        caps3("ELKO, NEVADA", "4 AM", "THE BIG MAP BY\nTHE BATHROOMS", (WHITE, LBLUE, GOLD), cuts=(0.42, 0.66))
        cam_key(c, 1, (-0.6, -21.0, 5.2), (-1.4, 0, 2.9), lens=27); cam_key(c, f(0.35), (-0.4, -18.0, 4.6), (-1.0, 0, 2.9), lens=27); cam_key(c, N, (0.1, -9.2, 2.9), (0, 0, 3.0), lens=27)

    elif name == "slide":
        rest(); G = dotman(wallpos(ELKO), 0.27); r_ = G["root"]; p0 = wallpos(ELKO); p1 = wallpos((ELKO[0] - 0.75, ELKO[1] + 0.02))
        K(r_, "location", f(0.72), p0); K(r_, "location", f(0.79), p1)
        D = dale((-0.55, -1.75, 0), 180); K(D["neck"], "rotation_euler", f(0.72), (R(-12), 0, R(-18))); K(D["neck"], "rotation_euler", f(0.86), (R(-12), 0, R(8)))
        ar = text("?!", 0.5, YEL, (0.1, -1.9, 2.95), extrude=0.03); appear_at(ar, f(0.86))
        caps3("YOU ARE HERE", "...IT MOVED", "", (RED, YEL, WHITE), cuts=(0.74, 0.99))
        cam_key(c, 1, (0.2, -7.4, 3.0), (0.1, 0, 3.0), lens=28); cam_key(c, f(0.6), (0.5, -4.4, 3.3), (0.35, 0, 3.75), lens=28); cam_key(c, N, (0.4, -4.2, 3.3), (0.25, 0, 3.75), lens=28)

    elif name == "fatass":
        rest(); p = wallpos((ELKO[0] - 0.75, ELKO[1] + 0.02)); G = dotman(p, 0.42, limbs=True); mouth_go(G["mouth"], f(0.3), f(0.92), amt=4)
        hop(G["root"], f(0.3), N, h=0.06, rate=5)
        for i, fr in enumerate(range(f(0.35), N, 6)): K(G["arms"][1], "rotation_euler", fr, (0, R(-120 if i % 2 else -155), 0))
        caps3("A TINY VOICE", "CATCH ME,\nFATASS", "", (WHITE, RED, WHITE), cuts=(0.5, 0.99))
        cam_key(c, 1, (p[0] + 0.2, -3.2, p[2] - 0.1), (p[0], 0, p[2] + 0.1), lens=30); cam_key(c, N, (p[0] + 0.05, -2.3, p[2] - 0.1), (p[0], 0, p[2] + 0.05), lens=30)

    elif name == "chase":
        rest(); G = dotman(wallpos((ELKO[0] - 0.75, ELKO[1])), 0.27, limbs=True); r_ = G["root"]
        path = [(0.0, 1.17), (1.1, 0.75), (0.1, 0.45), (0.95, -0.35), (0.45, -0.75), (0.2, 0.75), (-0.3, 0.1), (TAHOE[0] + 0.02, TAHOE[1] + 0.1)]
        hd = empty("hand", None, (0, 0, 0)); box((0.2, 0.2, 0.6), SKIN, (0, 0, -0.3), hd); box((0.62, 0.4, 0.55), SKIN, (0.1, 0, -0.8), hd); box((0.2, 0.26, 0.4), SKIN, (-0.3, -0.05, -0.75), hd, rot=(0, R(-25), 0)); box((0.72, 0.55, 1.8), PLAID, (0.1, 0, -1.9), hd)
        for k in range(3): box((0.74, 0.57, 0.07), INK, (0.1, 0, -1.3 - k * 0.5), hd)
        hd.rotation_euler = (R(14), R(-16), 0); hd.scale = (0.75, 0.75, 0.75)
        for i, p in enumerate(path):
            fr = f(0.03 + 0.085 * i); K(r_, "location", fr, wallpos(p))
            K(hd, "location", min(N, fr + 4), wallpos((p[0] + 0.05, p[1] - 0.22), -0.42))
        e = f(0.03 + 0.085 * 7); K(r_, "location", e + 5, wallpos((TAHOE[0] + 0.02, TAHOE[1] - 0.14), -0.09)); K(G["label"], "scale", e, (1, 1, 1)); K(G["label"], "scale", e + 4, (0, 0, 0))
        K(hd, "location", f(0.78), wallpos((-0.55, -0.35), -0.5)); K(hd, "location", N, wallpos((-0.5, -0.45), -0.5))
        lk = ball((0.48, 0.16, 0.42), WATER, wallpos((TAHOE[0] + 0.02, TAHOE[1] - 0.22), -0.2), sub=2); appear_at(lk, e + 3)
        sparks(e + 2, e + 18, wallpos(TAHOE, -0.3), n=16, color=WATER, spread=0.9, size=0.07)
        for i, fr in enumerate(range(e + 10, N, 9)): K(r_, "location", fr, wallpos((TAHOE[0] + 0.02, TAHOE[1] + (0.06 if i % 2 else -0.04)), -0.09))
        caps3("ACROSS HALF\nOF NEVADA", "HIDING IN\nLAKE TAHOE", "SLIPPERY\nLITTLE BITCH", (WHITE, LBLUE, RED), cuts=(0.5, 0.76))
        cam_key(c, 1, (0.2, -6.0, 3.2), (0.15, 0, 3.3), lens=28); cam_key(c, f(0.52), (0.1, -5.4, 3.2), (0, 0, 3.3), lens=28); cam_key(c, f(0.72), (-0.6, -2.9, 3.35), (-0.75, 0, 3.45), lens=28); cam_key(c, N, (-0.65, -2.6, 3.35), (-0.78, 0, 3.45), lens=28)

    elif name == "vending":
        g, m = rest(); D = dale((1.75, -1.0, 0), 150); face(D, 150, 1); face(D, 150, f(0.06)); face(D, 75, f(0.16)); expr(D, f(0.14), eyes="wide")
        mouth_go(m, f(0.05), f(0.95), rate=4, amt=7)
        for i, fr in enumerate(range(1, f(0.9), 4)): K(g, "rotation_euler", fr, (0, R(4 if i % 2 else -4), 0)); K(g, "location", fr, (3.95, -0.6, 0.12 if i % 2 else 0))
        bag = empty("bag", None, (3.8, -1.35, 0.5)); box((0.62, 0.2, 0.8), YEL, (0, 0, 0), bag); box((0.64, 0.1, 0.1), GREEN, (0, 0, 0.42), bag); box((0.64, 0.1, 0.1), GREEN, (0, 0, -0.42), bag)
        text("ONION\nRINGS", 0.2, GREEN, (0, -0.13, 0.12), bag, extrude=0.01); bpy.ops.mesh.primitive_torus_add(major_radius=0.12, minor_radius=0.04, major_segments=10, minor_segments=5, location=(0, -0.13, -0.24), rotation=(R(90), 0, 0)); o = bpy.context.object; o.data.materials.append(mat((0.85, 0.55, 0.15))); o.parent = bag
        K(bag, "location", f(0.38), (3.8, -0.9, 0.5), "CONSTANT"); K(bag, "location", f(0.40), (3.8, -1.2, 0.6)); K(bag, "location", f(0.46), (3.6, -1.7, 1.2)); K(bag, "location", f(0.52), (3.5, -2.1, 0.45)); K(bag, "rotation_euler", f(0.4), (0, 0, 0)); K(bag, "rotation_euler", f(0.52), (R(-12), R(370), 0))
        for k, (x, z) in enumerate(((2.5, 3.5), (2.75, 2.95), (2.35, 2.5))): t = text("HA", 0.5, YEL, (x, -1.0, z), extrude=0.04); t.rotation_euler = (R(90), R((-15, 12, 5)[k]), 0); appear_at(t, f(0.1) + k * 7)
        fr_ = sign("FREE!", (4.5, -2.0, 0.9), size=(0.9, 0.06, 0.4), color=WHITE, tcol=RED, tsize=0.32); appear_at(fr_, f(0.52))
        caps3("THE VENDING MACHINE\nLAUGHS", "A FREE BAG", "ONLY NICE THING IT'S DONE\nIN ITS SHITTY LIFE", (LBLUE, YEL, WHITE), cuts=(0.38, 0.62))
        cam_key(c, 1, (2.9, -7.4, 2.4), (3.1, 0, 2.4), lens=28); cam_key(c, N, (3.1, -5.9, 2.3), (3.3, 0, 2.1), lens=28)

    elif name == "moose":
        rest(); dr = empty("door", None, (-5.45, -0.02, 1.65)); box((1.7, 0.1, 3.3), (0.3, 0.5, 0.46), (0.85, 0, 0), dr); box((1.6, 0.06, 3.2), (1.0, 0.95, 0.7), (-4.6, 0.0, 1.65))
        K(dr, "rotation_euler", 1, (0, 0, 0)); K(dr, "rotation_euler", f(0.08), (0, 0, R(-110)))
        M = moose((-4.6, 0.2, 0)); walk(M, f(0.06), f(0.3), (-4.6, 0.6, 0), (-3.5, -2.0, 0), step=7); K(M["root"], "rotation_euler", f(0.3), (0, 0, 0)); K(M["root"], "rotation_euler", f(0.36), (0, 0, R(18)))
        puff((-4.6, -0.2, 1.0), f(0.06), n=9, col=(0.92, 0.94, 0.97), size=0.9, rise=2.4, gap=4, life=40)
        arms(M, f(0.4), r=(80, -10)); arms(M, f(0.42), l=(0, 10)); arms(M, f(0.5), l=(60, 45)); arms(M, f(0.62), l=(20, 20)); arms(M, f(0.74), l=(60, 45))
        D = dale((-1.9, -1.8, 0), -70); G = dotman(wallpos(TAHOE), 0.3); mouth_go(G["mouth"], f(0.6), N, amt=3)
        nm = sign("MOOSE", (0, -0.62, 0.62), size=(0.6, 0.04, 0.22), color=WHITE, tcol=INK, tsize=0.18, parent=M["torso"])
        caps3("A TRUCKER\nNAMED MOOSE", "IT DOES THIS\nEVERY NIGHT", "NOBODY'S EVER CAUGHT\nTHE DAMN THING", (LBLUE, WHITE, RED), cuts=(0.4, 0.66))
        cam_key(c, 1, (-3.6, -8.4, 2.5), (-3.9, 0, 2.4), lens=28); cam_key(c, f(0.36), (-2.8, -7.6, 2.4), (-3.0, -1, 2.2), lens=28); cam_key(c, N, (-2.6, -6.4, 2.4), (-2.7, -1, 2.2), lens=28)

    elif name == "fall":
        # two sets in one scene: the wall (y=0) and, far away, the blown-up map floor
        rest(); D = dale((0.4, -3.4, 0), 180); ht = f(0.14)
        arms(D, 1, l=(120, 20), r=(120, 20)); K(D["root"], "location", 1, (0.2, -4.4, 0), "LINEAR"); K(D["root"], "location", f(0.07), (0.2, -2.9, 0), "LINEAR"); K(D["root"], "location", ht, (0.3, -0.7, 2.2), "LINEAR"); K(D["root"], "location", f(0.21), (0.3, -0.12, 3.0), "LINEAR")
        K(D["root"], "rotation_euler", f(0.07), (0, 0, R(180)), "LINEAR"); K(D["root"], "rotation_euler", ht, (R(-75), 0, R(180)), "LINEAR"); K(D["root"], "scale", ht, (1, 1, 1), "LINEAR"); K(D["root"], "scale", f(0.21), (0.02, 0.02, 0.02), "LINEAR")
        sparks(ht, ht + 16, (0.3, -0.4, 3.0), n=26, color=PAPER, spread=2.4)
        for k in range(3):
            rg = cyl(1.0, 0.01, [WHITE, LBLUE, NEV][k], (0.3, -0.12 - k * 0.01, 3.0), rot=(R(90), 0, 0), verts=24); K(rg, "scale", 1, (0, 0, 1), "LINEAR"); K(rg, "scale", ht + k * 3, (0, 0, 1), "LINEAR"); K(rg, "scale", ht + 8 + k * 3, (1.2 - k * 0.3,) * 2 + (1,), "LINEAR"); K(rg, "scale", ht + 16 + k * 3, (0, 0, 1), "LINEAR")
        O = 400.0; S_ = 9.0; plane((300, 300), PAPER, (0, O, -0.05)); box((300, 1, 200), (0.97, 0.94, 0.84), (0, O + 130, 60))
        g = empty("m2", None, (0, O, 0)); g.scale = (S_, S_, 1); art(g, rw=0.2, icons=False)
        ex, ey = ELKO[0] * S_, O + ELKO[1] * S_
        T = dale((ex - 2.6, ey + 0.1, 0), 0); tl = f(0.34); K(T["root"], "location", f(0.27), (ex - 2.6, ey + 0.1, 5)); K(T["root"], "location", tl, (ex - 2.6, ey + 0.1, 0)); K(T["root"], "location", tl + 4, (ex - 2.6, ey + 0.1, 0.3)); K(T["root"], "location", tl + 8, (ex - 2.6, ey + 0.1, 0))
        expr(T, f(0.36), eyes="wide"); K(T["neck"], "rotation_euler", f(0.6), (0, 0, 0)); K(T["neck"], "rotation_euler", f(0.7), (R(30), 0, 0))
        rl = empty("ruler", None, (ex - 3.9, ey, 0)); box((0.4, 0.06, 2.6), YEL, (0, 0, 1.3), rl); [box((0.2, 0.07, 0.03), INK, (0.1, -0.01, 0.2 + k * 0.2), rl) for k in range(12)]; text("3 IN", 0.28, INK, (0, -0.06, 2.35), rl); appear_at(rl, f(0.38))
        pn = empty("pen", None, (ex - 0.75, ey + 1.2, 0)); cyl(0.5, 3.6, WHITE, (0, 0, 3.4), pn, verts=14); cyl(0.52, 1.2, RED, (0, 0, 5.4), pn, verts=14); cone(0.14, 0.45, 1.0, RED, (0, 0, 1.0), pn, verts=12); cone(0.02, 0.14, 0.5, RED, (0, 0, 0.3), pn); pn.rotation_euler = (R(-8), R(18), 0); appear_at(pn, f(0.7))
        for x, y in ((-8, 8), (6, 9), (3.5, 12), (-5, 13), (0, 16)): tree(ex + x, ey + y, 1.5)
        caps3("FACE-FIRST\nINTO THE MAP", "THREE INCHES TALL\nON INTERSTATE 80", "SMELLS LIKE A\nGODDAMN MARKER", (WHITE, YEL, RED), cuts=(0.3, 0.7))
        cut(f(0.25), (1.6, -8.0, 2.9), (0.2, 0, 2.8), 27, (ex - 2.2, ey - 7.5, 3.2), (ex - 2.4, ey, 1.9), 28)
        cam_key(c, 1, (1.9, -8.4, 2.9), (0.2, 0, 2.8), lens=27); cam_key(c, N, (ex - 1.9, ey - 5.8, 2.7), (ex - 2.0, ey, 1.8), lens=28)

    elif name == "bears":
        P = flat(); x0, y0 = P(A(0.5, 0.72))
        table(x0 + 0.5, y0 + 2.2); [hotdog((x0 - 0.2 + k * 0.6, y0 + 2.1, 1.16)) for k in range(3)]
        B1 = bear((x0 - 0.1, y0 + 3.3, 0), 0, 1.0); B2 = bear((x0 + 1.4, y0 + 3.4, 0), -5, 0.85); B3 = bear((x0 + 2.05, y0 + 0.6, 0), -25, 1.3, apron=True); B4 = bear((x0 + 0.75, y0 + 0.5, 0), -20, 0.6, hold=True)
        gr = empty("grill", None, (x0 + 2.0, y0 - 0.7, 0)); ball((0.9, 0.9, 0.5), RED, (0, 0, 0.75), gr, sub=2); cyl(0.43, 0.05, INK, (0, 0, 0.95), gr, verts=12); [box((0.05, 0.05, 0.7), METAL, (a * 0.25, b * 0.2, 0.35), gr) for a in (-1, 1) for b in (-1, 1)]; [hotdog((0, -0.15 + k * 0.25, 1.02), gr, 0.6) for k in range(2)]
        puff((x0 + 2.0, y0 - 0.6, 1.2), 1, n=14, col=(0.8, 0.8, 0.82), size=0.5, rise=2.2, gap=9, life=40)
        D = dale((x0 - 0.95, y0 - 0.1, 0), 40); arms(D, 1, l=(0, 10), r=(0, 10)); arms(D, f(0.5), r=(0, 10)); arms(D, f(0.58), r=(85, -10)); arms(D, f(0.85), r=(85, -10)); arms(D, N, r=(10, 5))
        for B, s in ((B1, 1), (B2, -1), (B3, 1), (B4, -1)):
            for i, fr in enumerate(range(f(0.62), f(0.95), 6)): K(B["head"], "rotation_euler", fr, (0, 0, R(22 if i % 2 else -22)))
        b = bubble("NO.", (x0 + 1.6, y0 - 0.9, 3.15), col=RED, w=0.9, h=0.5, ts=0.4); appear_at(b, f(0.66))
        for x, y in ((-3.5, 5), (-5, 8), (4.5, 7), (2.2, 10), (-1, 11), (7, 10)): tree(x0 + x, y0 + y, 1.4)
        caps3("REAL PICNIC\nTABLES", "TINY INK BEARS", "CHEAP FURRY\nASSHOLES", (WHITE, LBLUE, RED), cuts=(0.28, 0.66))
        cam_key(c, 1, (x0 + 0.2, y0 - 8.2, 3.4), (x0 + 0.6, y0 + 1, 1.8), lens=28); cam_key(c, N, (x0 + 0.5, y0 - 6.4, 2.9), (x0 + 0.6, y0 + 1, 1.7), lens=28)

    elif name in ("tahoe", "eggs"):
        P = flat(S=14.0, rw=0.1); x0, y0 = P((TAHOE[0] + 0.02, TAHOE[1] - 0.03))
        rn = random.Random(1)
        for k in range(16): w = box((rn.uniform(0.5, 1.0), 0.07, 0.02), WHITE, (x0 + rn.uniform(-2, 2), y0 + rn.uniform(-2.4, 2.6), 0.06)); L = tuple(w.location); K(w, "location", 1, L); K(w, "location", N // 2, (L[0] + 0.4, L[1], L[2])); K(w, "location", N, L)
        tb = empty("tube", None, (x0 + 0.2, y0 - 0.5, 0.35))
        bpy.ops.mesh.primitive_torus_add(major_radius=0.85, minor_radius=0.3, major_segments=18, minor_segments=8); o = bpy.context.object; o.parent = tb; o.data.materials.append(mat(YEL))
        for k in range(6): a = k * 1.047; box((0.34, 0.66, 0.66), WHITE, (0.85 * math.cos(a), 0.85 * math.sin(a), 0), tb, rot=(0, 0, a)).scale = (0.64, 0.22, 0.64)
        G = dotman((0, 0, 0.75), 1.25, tb, limbs=True, shades=(name == "tahoe"), brow=None if name == "tahoe" else "sad", label=False)
        for l, x in zip(G["legs"], (-1, 1)): l.rotation_euler = (R(-80), 0, R(x * 15))
        ds = empty("drink", G["arms"][1], (0, -0.05, -0.5)); dr = empty("dk", ds, (0, 0, 0)); dr.rotation_euler = (0, 0, 0)
        a1 = G["arms"][1]; a1.rotation_euler = (0, R(-110), 0); ds.rotation_euler = (0, R(110), 0)
        cone(0.02, 0.24, 0.3, (0.7, 0.95, 0.4), (0, 0, 0.35), ds, verts=12); cyl(0.02, 0.3, WHITE, (0, 0, 0.08), ds, verts=5); cyl(0.25, 0.03, WHITE, (0, 0, 0.5), ds, verts=12); cone(0.2, 0.01, 0.1, PINK, (0.14, 0, 0.72), ds, verts=8); cyl(0.01, 0.35, WOODD, (0.14, 0, 0.55), ds, verts=4)
        for i, fr in enumerate(range(1, N + 12, 14)): K(tb, "location", fr, (x0 + 0.2, y0 - 0.5, 0.35 + (0.09 if i % 2 else 0))); K(tb, "rotation_euler", fr, (0, R(4 if i % 2 else -4), R(-6)))
        for x, y in ((-5, 6), (-3, 7.5), (4.5, 6.5), (2, 8), (6, 9), (-7, 9), (0, 10)): tree(x0 + x, y0 + y, 1.5)
        if name == "tahoe":
            mouth_go(G["mouth"], f(0.4), f(0.97), amt=3)
            D = dale((x0 - 1.5, y0 + 1.9, 0), 35); K(D["neck"], "rotation_euler", 1, (R(8), 0, 0))
            lb = sign("30 YEARS OF\nYOU ARE HERE", (x0 + 0.25, y0 - 1.9, 0.5), size=(2.0, 0.06, 0.75), color=WHITE, tcol=RED, tsize=0.3); appear_at(lb, f(0.52)); hide_from(lb, f(0.82))
            caps3("FLOATING IN TAHOE\nWITH A MARGARITA", "30 YEARS", "I NEED A GODDAMN\nVACATION", (LBLUE, WHITE, RED), cuts=(0.42, 0.78))
            cam_key(c, 1, (x0 + 0.2, y0 - 9.0, 3.6), (x0, y0, 1.5), lens=28); cam_key(c, N, (x0 + 0.2, y0 - 6.2, 2.7), (x0 - 0.1, y0, 1.45), lens=28)
        else:
            D = dale((x0 - 1.15, y0 - 3.0, 0), 25); talk(D, f(0.04), f(0.93)); arms(D, 1, r=(20, 5)); arms(D, f(0.25), r=(95, 5)); arms(D, f(0.6), r=(95, 5)); arms(D, f(0.72), r=(30, 55)); arms(D, f(0.72), l=(30, 55)); arms(D, 1, l=(0, 10))
            E_ = eggs((x0 + 1.0, y0 - 3.6, 0), s=1.0); appear_at(E_, f(0.14)); ck = sign("DUE:\nSACRAMENTO\nNOON", (x0 + 1.05, y0 - 3.4, 1.15), size=(1.4, 0.06, 0.85), color=WHITE, tcol=INK, tsize=0.22); appear_at(ck, f(0.28))
            caps3("A LOAD OF EGGS", "SACRAMENTO\nBY NOON", "DOESN'T GIVE ONE\nTINY SHIT", (WHITE, YEL, RED), cuts=(0.3, 0.6))
            cam_key(c, 1, (x0 + 0.3, y0 - 9.8, 2.9), (x0 + 0.0, y0 - 2, 1.75), lens=28); cam_key(c, N, (x0 + 0.1, y0 - 8.2, 2.6), (x0 - 0.1, y0 - 2, 1.75), lens=28)

    elif name == "tear":
        rest(); p = (TAHOE[0] + 0.02, TAHOE[1] + 0.02); G = dotman(wallpos(p), 0.42, brow="sad", label=False); mouth_go(G["mouth"], 1, f(0.4), rate=4, amt=3)
        drips(G["root"], [(-0.2, -0.36, 0.0), (0.2, -0.36, 0.0)], 1, f(0.42), fall=0.7, col=(1.0, 0.4, 0.35), size=0.09)
        tr = empty("tear", None, wallpos(p, -0.34)); ball((0.15, 0.1, 0.15), DOT, (0, 0, 0), tr, sub=2); cone(0.07, 0, 0.14, DOT, (0, 0, 0.1), tr); ball((0.04, 0.03, 0.04), WHITE, (-0.03, -0.05, 0.02), tr)
        pts = [(p[0] + 0.12, p[1] - 0.18), (-0.5, -0.18), (-0.38, -0.5), (0.0, -0.55), (0.02, -0.85), (DEATHV[0], DEATHV[1] + 0.03)]
        K(tr, "scale", 1, (0, 0, 0), "CONSTANT"); K(tr, "scale", f(0.3), (1, 1, 1), "CONSTANT")
        for i, q in enumerate(pts): K(tr, "location", f(0.32 + 0.1 * i), wallpos(q, -0.2))
        for a, b, k in zip(pts, pts[1:], range(9)):
            s = empty("s", None, (0, -0.1, MZ)); s.rotation_euler = (R(90), 0, 0); seg(a, b, 0.05, DOT, s, 0.0); appear_at(s, f(0.32 + 0.1 * (k + 1)), pop=False)
        sparks(f(0.83), f(0.96), wallpos(DEATHV, -0.25), n=12, color=DOT, spread=0.5, size=0.05)
        caps3("THE DOT CRIES", "ONE LITTLE\nRED TEAR", "DEATH VALLEY", (WHITE, RED, YEL), cuts=(0.32, 0.8))
        cam_key(c, 1, (-0.7, -2.6, 3.3), (-0.78, 0, 3.35), lens=29); cam_key(c, f(0.34), (-0.65, -2.7, 3.2), (-0.72, 0, 3.25), lens=29); cam_key(c, f(0.82), (0.1, -3.2, 2.2), (0.05, 0, 2.25), lens=29); cam_key(c, N, (0.1, -2.9, 2.15), (0.1, 0, 2.2), lens=29)

    elif name == "trade":
        rest(); D = glow_dale((0.25, -0.45), s=0.95, y=-0.35); expr(D, f(0.6), eyes="wide"); expr(D, f(0.8), eyes="normal"); arms(D, f(0.55), l=(0, 10), r=(0, 10)); arms(D, f(0.62), l=(0, 70), r=(0, 70))
        G = dotman((-1.2, -2.6, 0.85), 1.0, limbs=True, label=False); r_ = G["root"]; E_ = eggs((0, -0.75, -0.35), r_, 0.75)
        for a, x in zip(G["arms"], (-1, 1)): a.rotation_euler = (R(-70), 0, R(x * -20))
        legs_go(G, 1, f(0.5)); K(r_, "location", 1, (0.6, -2.6, 0.85), "LINEAR"); K(r_, "location", f(0.5), (-3.6, -3.2, 0.85), "LINEAR"); K(r_, "rotation_euler", 1, (0, 0, R(-35)))
        hide_from(r_, f(0.55))
        caps3("THEY TRADE", "THE DOT HAULS\nTHE EGGS", "DALE IS\nYOU ARE HERE", (WHITE, YEL, RED), cuts=(0.18, 0.46))
        cam_key(c, 1, (0.0, -8.6, 2.9), (0, 0, 2.6), lens=28); cam_key(c, f(0.4), (-0.4, -8.2, 2.9), (-0.2, 0, 2.6), lens=28); cam_key(c, f(0.6), (0.2, -5.8, 3.0), (0.2, 0, 3.2), lens=28); cam_key(c, N, (0.2, -5.2, 2.9), (0.25, 0, 3.05), lens=28)

    elif name == "drive":
        rest(); T = semi((0, -14, 0), 0, label="DALE'S EGGS"); T.location = (0, -20, 0)
        G = incab(T, "dot"); lg = G["root"]
        mouth_go(G["mouth"], f(0.45), N, rate=3, amt=6)
        K(lg, "location", 1, (2.6, -1.9, 1.0)); K(lg, "location", f(0.12), (2.0, -1.8, 3.4)); K(lg, "location", f(0.2), (0, -1.45, 2.35)); hop(lg, f(0.22), f(0.4), h=0.25, rate=5)
        st = f(0.46); K(T, "location", st, (0, -20, 0), "LINEAR"); K(T, "rotation_euler", st, (0, 0, 0))
        for i, fr in enumerate(range(st, N, 9)):
            q = (fr - st) / (N - st); K(T, "location", fr, (math.sin(i * 1.6) * 0.8 - q * 0.5, -20 - q * 15, 0.12 * (i % 2))); K(T, "rotation_euler", fr, (0, R(5 if i % 2 else -5), R(9 * math.sin(i * 1.6 + 0.8))))
        for k, (x, z) in enumerate(((-1.9, 4.9), (1.6, 5.4), (-0.9, 6.3), (1.9, 6.8))): t = text("HONK", 0.75, [YEL, RED][k % 2], (x, -2.6, z), T, extrude=0.05); t.rotation_euler = (R(90), R((-14, 10, 6, -8)[k]), 0); appear_at(t, f(0.5) + k * 7)
        eg = [ball((0.35, 0.35, 0.45), WHITE, (0, 0, -5)) for _ in range(9)]
        for i, e in enumerate(eg): a = st + 8 + i * 7; K(e, "location", a - 1, (0, 0, -5), "CONSTANT"); K(e, "location", a, (T.location.x, -15, 4.4), "LINEAR"); K(e, "location", a + 22, (3.0 * (-1) ** i + i * 0.2, -19, 0.2), "LINEAR")
        puff((0, -12, 1), st, n=12, col=(0.6, 0.6, 0.62), size=1.6, rise=3, gap=4, life=34)
        ps = sign("PEDALS:\nWAY DOWN THERE", (0, -3.4, 0.9), size=(2.4, 0.08, 0.8), color=WHITE, tcol=INK, tsize=0.28, parent=T); appear_at(ps, f(0.22)); hide_from(ps, f(0.45))
        caps3("OUT IN THE LOT", "CAN'T REACH\nTHE PEDALS", "FUCKING MANIAC", (WHITE, LBLUE, RED), cuts=(0.2, 0.5))
        cam_key(c, 1, (2.6, -33.0, 3.4), (0.4, -21, 3.0), lens=28); cam_key(c, f(0.42), (1.6, -31.5, 3.2), (0.1, -21, 3.1), lens=28); cam_key(c, N, (3.4, -47.0, 4.0), (0.0, -33, 3.4), lens=28)

    elif name == "truckers":
        rest(); D = glow_dale((0.2, 0.35), s=0.85, y=-0.35); arms(D, 1, l=(0, 70), r=(0, 70))
        for i, (x, t0, sd) in enumerate(((-1.55, 0.02, 3), (0.2, 0.2, 5), (1.75, 0.38, 8))):
            P = trucker("t%d" % i, seed=sd); walk(P, f(t0), f(t0 + 0.22), (x - 4.5, -3.8, 0), (x, -2.3, 0)); face(P, 90, 1); face(P, 90, f(t0 + 0.2)); face(P, 180, f(t0 + 0.26)); K(P["neck"], "rotation_euler", f(t0 + 0.26), (0, 0, 0)); K(P["neck"], "rotation_euler", f(t0 + 0.32), (R(-18), 0, 0))
            for j, fr in enumerate(range(f(0.7), N, 7)): K(P["neck"], "rotation_euler", fr, (R(-18 if j % 2 else 6), 0, 0))
        for j, fr in enumerate(range(f(0.45), N, 12)): expr(D, fr, eyes="closed" if j % 3 == 2 else "normal")
        caps3("EVERY TRUCKER\nWHO WALKS BY", "DAMN", "I FINALLY KNOW\nWHERE THE HELL I AM", (WHITE, YEL, GREEN), cuts=(0.5, 0.64))
        cam_key(c, 1, (-0.2, -9.4, 3.3), (0, 0, 2.8), lens=28); cam_key(c, N, (0.2, -8.6, 3.5), (0.1, 0, 2.8), lens=28)

    elif name == "tap":
        rest(); D = glow_dale((0.35, -0.55), s=0.95, y=-0.35); M = moose((-1.55, -1.5, 0), 125)
        arms(M, 1, r=(50, 0), l=(88, 0))
        for i, fr in enumerate(range(1, f(0.22), 4)): K(M["arms"][0], "rotation_euler", fr, (R(-95 if i % 2 else -78), 0, 0))
        K(M["arms"][0], "rotation_euler", f(0.3), (R(-40), 0, 0)); face(M, 125, f(0.28)); face(M, 40, f(0.4)); face(M, 40, f(0.94))
        expr(D, f(0.08), eyes="wide"); expr(D, f(0.3), eyes="normal"); K(D["neck"], "rotation_euler", f(0.06), (0, 0, 0)); K(D["neck"], "rotation_euler", f(0.14), (0, 0, R(-30))); arms(D, f(0.6), l=(0, 10), r=(0, 10)); arms(D, f(0.7), l=(0, 40), r=(150, 10))
        st = empty("star", None, (1.55, -0.6, 2.0)); cyl(0.55, 0.05, GOLD, (0, 0, 0), st, rot=(R(90), 0, 0), verts=10); text("VERY\nACCURATE", 0.2, INK, (0, -0.05, 0), st, extrude=0.01); appear_at(st, f(0.5))
        caps3("*TAP TAP TAP*", "VERY ACCURATE", "SWEET DUMB\nBASTARD", (WHITE, GOLD, RED), cuts=(0.3, 0.72))
        cam_key(c, 1, (-0.4, -8.2, 2.7), (-0.4, 0, 2.6), lens=28); cam_key(c, N, (-0.4, -7.2, 2.7), (-0.35, 0, 2.6), lens=28)

    elif name == "raccoon":
        rest(vending=False); D = glow_dale((0.3, 0.0), s=0.8, y=-0.35)
        g = empty("dump", None, (4.6, -1.3, 0)); box((2.6, 1.5, 1.6), GREEN, (0, 0, 0.95), g); box((2.7, 1.6, 0.14), INK, (0, 0.1, 1.85), g, rot=(R(6), 0, 0)); text("DUMPSTER", 0.45, WHITE, (0, -0.78, 1.0), g); box((0.5, 0.5, 0.3), LGRAY, (-0.7, -0.2, 1.95), g)
        Q = raccoon((0.2, -2.6, 0), 180, 1.15); r_ = Q["root"]; K(Q["arms"][1], "rotation_euler", 1, (R(-150), 0, 0)); K(Q["arms"][1], "rotation_euler", f(0.26), (R(-150), 0, 0)); K(Q["arms"][1], "rotation_euler", f(0.32), (0, 0, 0))
        K(D["arms"][1], "rotation_euler", f(0.06), (0, 0, 0)); K(D["arms"][1], "rotation_euler", f(0.14), (0, R(-92), 0))
        w0, w1 = f(0.3), f(0.58); K(r_, "rotation_euler", f(0.26), (0, 0, R(180))); K(r_, "rotation_euler", w0, (0, 0, R(-90)))
        for i, fr in enumerate(range(w0, w1, 5)): q = (fr - w0) / (w1 - w0); K(r_, "location", fr, (0.2 - 2.45 * q, -2.6 + 0.6 * q, 0.12 if i % 2 else 0), "LINEAR")
        K(r_, "location", w1, (-2.3, -2.0, 0), "LINEAR")
        pl = cyl(0.14, 6.0, METAL, (-2.95, -2.0, 3.0), verts=8); box((0.4, 0.4, 0.2), INK, (-2.95, -2.0, 0.1))
        K(r_, "rotation_euler", w1 + 1, (0, 0, R(-90)), "LINEAR"); K(r_, "rotation_euler", w1 + 10, (0, R(80), R(-90)), "LINEAR"); K(r_, "location", w1 + 10, (-1.9, -2.2, 0.3), "LINEAR")
        sparks(w1, w1 + 14, (-2.75, -2.2, 1.6), n=14, color=YEL, spread=1.2)
        ar = empty("arrow", None, (2.5, -0.8, 1.0)); box((0.7, 0.06, 0.18), YEL, (0, 0, 0), ar); cone(0.25, 0, 0.35, YEL, (0.5, 0, 0), ar, rot=(0, R(90), 0), verts=4); appear_at(ar, f(0.16))
        caps3("HOUR THREE", "STILL GETS LOST", "USELESS TRASH\nGOBLIN", (LBLUE, WHITE, RED), cuts=(0.34, 0.68))
        cam_key(c, 1, (1.4, -9.6, 2.8), (1.4, 0, 2.5), lens=28); cam_key(c, f(0.3), (1.3, -9.2, 2.8), (1.2, 0, 2.5), lens=28); cam_key(c, f(0.55), (-1.0, -8.2, 2.6), (-1.1, 0, 2.4), lens=28); cam_key(c, N, (-1.1, -7.4, 2.4), (-1.3, 0, 2.2), lens=28)

    elif name == "sunrise":
        rest(sky=(0.75, 0.36, 0.2), stars=False); T = semi((0.9, -17, 0), 0, label="DALE'S EGGS"); egged(T)
        K(T, "location", 1, (0.9, -13, 0)); K(T, "location", f(0.2), (0.9, -17.5, 0))
        for k in range(5): box((14 - k * 2, 0.5, 0.35), (1.0, 0.8, 0.5), ((-1) ** k * 12, 70, 16 + k * 4))
        G = dotman((-1.15, -21.6, 0.95), 1.1, limbs=True, shades=True, label=False, burnt=True); r_ = G["root"]; hop(r_, f(0.2), N, h=0.14, rate=7); mouth_go(G["mouth"], f(0.24), f(0.9), amt=3)
        hw = empty("lei", r_, (0, 0, -0.18)); [ball((0.16, 0.14, 0.16), [PINK, YEL, WHITE][k % 3], (0.46 * math.cos(k * 0.6283), 0.36 * math.sin(k * 0.6283), 0), hw) for k in range(10)]
        G["arms"][1].rotation_euler = (0, R(-130), 0); rc = empty("rc", G["arms"][1], (0, -0.05, -0.75)); rc.rotation_euler = (0, R(130), 0); box((0.75, 0.03, 0.95), WHITE, (0, 0, 0.1), rc); text("DELIVERED", 0.15, GREEN, (0, -0.03, 0.42), rc, extrude=0.005); [box((0.5, 0.035, 0.03), GRAY, (0, 0, 0.25 - k * 0.12), rc) for k in range(3)]; text("X Steve", 0.15, INKB, (0, -0.03, -0.22), rc, extrude=0.005)
        wp = []
        for x in (-0.5, 0.5):
            w = empty("wp", T, (x, -1.5, 2.05)); box((0.07, 0.05, 0.85), INK, (0, 0, 0.42), w); [K(w, "rotation_euler", fr, (0, R(50 if i % 2 else -50), 0)) for i, fr in enumerate(range(1, N, 12))]
        caps3("SUNRISE", "SUNBURNED\nAND HAPPY", "SOMEBODY'S EGGS\nALL OVER THE WINDSHIELD", (YEL, WHITE, RED), cuts=(0.22, 0.6))
        cam_key(c, 1, (0.2, -29.0, 3.0), (0.3, -18, 2.6), lens=28); cam_key(c, f(0.58), (-0.4, -27.0, 2.5), (-0.2, -19, 2.2), lens=28); cam_key(c, N, (-0.1, -28.0, 3.1), (0.0, -19, 2.4), lens=28)

    elif name == "shake":
        rest(sky=(0.75, 0.36, 0.2), stars=False); D = dale((0, -2, 0), 25, mustache=False); ms = box((0.42, 0.07, 0.11), BROWN, (0.04, -0.42, 0.2), D["neck"], rot=(0, R(38), 0))
        r_ = D["root"]; K(r_, "location", 1, (0.2, -0.3, 2.6), "LINEAR"); K(r_, "scale", 1, (0.3, 0.1, 0.3), "LINEAR"); K(r_, "location", f(0.16), (-0.2, -1.6, 1.6), "LINEAR"); K(r_, "scale", f(0.16), (1, 1, 1), "LINEAR"); K(r_, "location", f(0.22), (-0.9, -2.2, 0), "LINEAR"); K(r_, "location", f(0.26), (-0.9, -2.2, 0))
        sparks(2, 20, (0.2, -0.4, 3.2), n=24, color=PAPER, spread=2.0)
        G = dotman((1.05, -2.4, 0.95), 1.1, limbs=True, shades=True, label=False, burnt=True); G["root"].rotation_euler = (0, 0, R(-25)); face(D, 35)
        aD = D["arms"][1]; aG = G["arms"][0]
        K(aD, "rotation_euler", f(0.45), (0, 0, 0)); K(aG, "rotation_euler", f(0.45), (0, R(35), 0))
        for i, fr in enumerate(range(f(0.53), N, 5)): K(aD, "rotation_euler", fr, (R(-58 if i % 2 else -44), 0, R(12))); K(aG, "rotation_euler", fr, (R(-18), R(96 if i % 2 else 72), 0))
        mouth_go(G["mouth"], f(0.55), f(0.95), amt=3); expr(D, f(0.6), eyes="wide"); expr(D, f(0.85), eyes="normal")
        q = text("HAND?", 0.3, YEL, (0.15, -3.3, 0.72), extrude=0.02); appear_at(q, f(0.74))
        caps3("FULL SIZE AGAIN", "MUSTACHE\nCROOKED", "OR WHATEVER THE\nHELL IT'S GOT", (WHITE, YEL, RED), cuts=(0.28, 0.6))
        cam_key(c, 1, (0.2, -8.4, 2.5), (0, 0, 2.7), lens=28); cam_key(c, f(0.3), (-0.2, -6.6, 2.4), (-0.3, -1, 2.0), lens=28); cam_key(c, f(0.5), (0.1, -7.2, 2.4), (0.1, -1, 1.95), lens=28); cam_key(c, N, (0.15, -6.9, 2.3), (0.12, -1, 1.9), lens=28)

    elif name == "next":
        reset((0.3, 0.46, 0.66)); bpy.context.scene.view_settings.exposure = 0.6
        plane((300, 300), (0.82, 0.7, 0.48)); plane((14, 300), (0.3, 0.3, 0.32), (0, 0, 0.01))
        for y in range(-120, 130, 8): box((0.25, 3.5, 0.01), YEL, (0, y, 0.02))
        rnd = random.Random(4)
        for k in range(40): x = rnd.choice([-1, 1]) * rnd.uniform(9, 34); ball((1.2, 1.0, 0.8), (0.45, 0.52, 0.3), (x, rnd.uniform(-60, 90), 0.2))
        for x, w, hh in ((-30, 40, 12), (10, 50, 9), (45, 36, 15)): cone(w / 2, 2, hh, (0.6, 0.48, 0.42), (x, 110, hh / 2), verts=6)
        T = semi((-3.4, 10, 0), 0, label="DALE FREIGHT"); D = incab(T, "dale"); 
        sg = sign("REST AREA\n40 MILES\nBEHIND YOU", (4.6, -5, 4.0), size=(3.6, 0.2, 2.3), color=(0.1, 0.25, 0.6), tcol=WHITE, tsize=0.58); [cyl(0.1, 3, METAL, (x, -4.9, 1.5), verts=6) for x in (3.4, 5.8)]
        t1 = f(0.46); K(T, "location", 1, (-3.4, 26, 0), "LINEAR"); K(T, "location", t1, (-3.4, 2, 0)); K(T, "rotation_euler", f(0.62), (0, 0, 0)); K(T, "location", f(0.62), (-3.4, 1, 0))
        K(T, "rotation_euler", f(0.8), (0, 0, R(95))); K(T, "location", f(0.8), (0.5, -2.0, 0)); K(T, "rotation_euler", N, (0, 0, R(178))); K(T, "location", N, (4.2, 9, 0))
        q = text("?", 2.2, YEL, (-0.7, -1.4, 3.6), extrude=0.15); appear_at(q, f(0.46)); hide_from(q, f(0.64))
        expr(D, f(0.44), eyes="wide")
        caps3("40 MINUTES\nLATER", "NO FUCKING IDEA\nWHERE HE IS", "BACK TO THE\nREST AREA", (WHITE, RED, GOLD), cuts=(0.4, 0.66))
        cam_key(c, 1, (-0.4, -15.0, 4.6), (-1.6, 10, 3.2), lens=27); cam_key(c, f(0.5), (-1.4, -13.0, 4.2), (-2.0, 2, 3.2), lens=27); cam_key(c, f(0.62), (-1.4, -13.0, 4.2), (-2.0, 2, 3.2), lens=27); cam_key(c, N, (2.0, -20.0, 7.5), (1.8, 4, 2.6), lens=27)

    h.finalize_caps()
    bpy.context.scene.frame_set(1)
    return N


if __name__ == "__main__":
    k = int(sys.argv[1]); N = int(sys.argv[2]); out = sys.argv[3]
    build(SHOTS[k][1], N)
    from kit import render_frames
    render_frames(out, N)
