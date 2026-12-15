"""Episode 48: Rocky Road (random pick 2026-12-08-C)."""
import sys, random, math
sys.path.insert(0, "/home/claude/deadhead-dale/studio")

S = [l for l in '''Dale's hauling forty thousand pounds of ice cream through Yuma, Arizona, and the reefer unit just died with a long sad fart, the useless piece of shit.
It's a hundred and nine degrees, and Dale can hear the ice cream crying through the trailer wall, which is some sad-ass shit.
He opens the doors, and the ice cream is standing there in rows, holding little candles, already planning a funeral.
The first to go is Vanilla. Everybody says he was boring as hell, but he was there for everybody.
Dale gives the eulogy at a rest stop: Vanilla was plain, he was proud of it, and he was never once a dick to anybody.
Then Mint Chip stands up and says Vanilla owed him forty bucks, the cheap bastard, and the funeral turns into a fistfight.
Rocky Road throws the first punch. Rocky Road has always been a goddamn problem.
A hearse pulls up, driven by a melted popsicle in sunglasses who says he does this every summer, and business is fucking great.
He drives them all out into the desert to the ice cream graveyard, where ten thousand wooden sticks poke up out of the sand.
The groundskeeper is a coyote in a paper hat, ringing a little bell, and he says, you didn't keep 'em cold, did you, dumbass?
He charges nine hundred bucks a plot. Dale tells him to go to hell and pays it anyway.
Neapolitan can't decide whose funeral to go to, so it splits into three and goes to all of them, because Neapolitan has never made a damn decision in its life.
Butter Pecan gives the saddest speech anybody's ever heard, and a cactus nearby cries its goddamn spines out.
At sundown, they all hold hands and melt together into one big brown puddle, and honestly, it smells amazing.
Back at the truck, the shipper calls: where the hell is my ice cream? Dale says, it's complicated, you heartless prick.
He gets fired, sunburned, and billed for forty thousand pounds of ice cream, which is a lot of fucking ice cream.
Next week dispatch gives him one more chance, another load of ice cream through Yuma, and the reefer unit already sounds a little gassy.'''.split("\n")]

SHOTS = list(enumerate(['reefer', 'crying', 'candles', 'vanilla', 'eulogy', 'mint', 'rocky', 'hearse', 'graveyard', 'coyote',
                        'plot', 'neapolitan', 'pecan', 'melt', 'shipper', 'fired', 'again']))

SFX = {"reefer": [(0.02, "dieselsnore", 0.5), (0.5, "reeferfart", 1.0)],
       "crying": [(0.05, "bulbpop", 0.3), (0.3, "tinysobs", 0.9), (0.7, "tinysobs", 0.6)],
       "candles": [(0.02, "slam", 0.5), (0.35, "organ", 0.5), (0.75, "gasp", 0.4)],
       "vanilla": [(0.08, "meltgloop", 0.8), (0.7, "choir", 0.45)],
       "eulogy": [(0.02, "churchbell", 0.5), (0.7, "sob", 0.4)],
       "mint": [(0.05, "scratch", 0.5), (0.3, "cha", 0.4), (0.68, "brawl", 0.8)],
       "rocky": [(0.22, "punch", 1.0), (0.4, "glass", 0.4), (0.7, "growl", 0.4)],
       "hearse": [(0.02, "horn", 0.4), (0.22, "squeak", 0.5), (0.75, "party", 0.4)],
       "graveyard": [(0.02, "westwind", 0.8), (0.65, "crow", 0.4)],
       "coyote": [(0.08, "coyotebell", 0.9), (0.3, "coyotebell", 0.8), (0.6, "coyotebell", 0.6), (0.85, "bark", 0.4)],
       "plot": [(0.12, "receipt", 0.5), (0.72, "cha", 0.5)],
       "neapolitan": [(0.1, "boing", 0.5), (0.3, "splinter", 0.5), (0.42, "steps", 0.4), (0.8, "rimshot", 0.4)],
       "pecan": [(0.08, "kazoo", 0.4), (0.6, "sob", 0.6), (0.78, "staple", 0.4)],
       "melt": [(0.1, "mariachi", 0.25), (0.35, "meltgloop", 0.9), (0.8, "kiss", 0.35)],
       "shipper": [(0.0, "ring", 0.6), (0.25, "growl", 0.35), (0.6, "crow", 0.25), (0.88, "slam", 0.4)],
       "fired": [(0.05, "stamp", 0.8), (0.25, "sizzle", 0.5), (0.5, "receipt", 0.5), (0.82, "trombone", 0.4)],
       "again": [(0.05, "dieselsnore", 0.5), (0.35, "whoosh", 0.25), (0.75, "reeferfart", 0.9)]}

INK = (0.08, 0.08, 0.1); GOLD = (0.95, 0.75, 0.15); RED = (0.85, 0.12, 0.1); BLUE = (0.2, 0.35, 0.8)
YEL = (0.98, 0.8, 0.1); GREEN = (0.15, 0.55, 0.3); ORANGE = (0.95, 0.45, 0.05); LBLUE = (0.5, 0.75, 1.0)
VAN = (0.99, 0.94, 0.76); MINT = (0.55, 0.9, 0.7); ROCK = (0.36, 0.2, 0.12); PECAN = (0.85, 0.65, 0.38)
STRAW = (0.97, 0.6, 0.7); CHOC = (0.42, 0.24, 0.14); WAFFLE = (0.85, 0.58, 0.28); WAFD = (0.66, 0.42, 0.18)
SAND = (0.9, 0.72, 0.45); SKYHOT = (0.62, 0.42, 0.22); MESA = (0.75, 0.38, 0.22); CACT = (0.25, 0.5, 0.25)
STICK = (0.88, 0.72, 0.5); COY = (0.68, 0.5, 0.32); COYL = (0.88, 0.76, 0.58); METAL = (0.7, 0.72, 0.75)
PUD = (0.5, 0.3, 0.2)


def build(name, N):
    import bpy
    from common import tools
    from kit import (reset, person, cam_key, arms, walk, expr, talk, face, hide_from, K, box, ball, cyl, cone, plane, text, empty,
                     R, WHITE, BLACK, SKIN, BROWN, PLAID, sign, semi, podium, sparks, phone, dup, car)
    h = tools(N); f = h.f; appear_at = h.appear_at; caps3 = h.caps3; cut = h.cut; mouth_go = h.mouth_go; bubble = h.bubble
    facebits = h.facebits; drips = h.drips; hop = h.hop; puff = h.puff; sparks = h.sparks; c = None

    # ------------------------------------------------------------ sets
    def desert(bg=SKYHOT, sun=True, road=False, sand=SAND, cacti=True):
        reset(bg); bpy.context.scene.view_settings.exposure = 0.55     # bright desert sun
        plane((200, 200), sand)
        for x, y, w, hh in ((-16, 55, 14, 9), (4, 70, 20, 6), (22, 58, 12, 11)):
            box((w, 8, hh), MESA, (x, y, hh / 2)); box((w * 0.7, 6, hh * 0.35), (0.65, 0.3, 0.18), (x, y, hh * 1.1))
        if sun:
            g = empty("sun", None, (11, 64, 14)); ball((7, 1, 7), (1.0, 0.9, 0.3), (0, 0, 0), g, sub=2)
        if road:
            plane((9, 200), (0.3, 0.3, 0.32), (0, 0, 0.01))
            for y in range(-40, 100, 8): box((0.2, 3.5, 0.01), WHITE, (0, y, 0.02))
        rnd = random.Random(8)
        for k in range(14):
            s = rnd.uniform(0.2, 0.6); ball((s * 1.5, s, s), (0.7, 0.5, 0.33), (rnd.choice([-1, 1]) * rnd.uniform(6, 16), rnd.uniform(4, 30), 0.1))
        if cacti:
            for x, y, s in ((-7, 16, 1.6), (8, 20, 2.0), (11, 12, 1.3), (-12, 24, 2.2)): cactus((x, y, 0), s, face_on=False)

    def cactus(loc, s=1.0, face_on=True):
        g = empty("cactus", None, loc); g.scale = (s, s, s)
        cyl(0.35, 2.0, CACT, (0, 0, 1.0), g, verts=10); ball((0.7, 0.7, 0.5), CACT, (0, 0, 2.0), g)
        for sx in (-1, 1):
            cyl(0.13, 0.45, CACT, (sx * 0.5, 0, 1.0 + sx * 0.15), g, rot=(0, R(90), 0), verts=8)
            cyl(0.13, 0.6, CACT, (sx * 0.7, 0, 1.25 + sx * 0.15), g, verts=8)
        C = dict(root=g, spines=[])
        if face_on:
            C["mouth"] = facebits(g, (0, -0.38, 1.6), s=1.1, brow="sad")
            rnd = random.Random(5)
            for k in range(46):
                a = rnd.uniform(math.pi, 2 * math.pi) if k % 3 else rnd.uniform(0, 6.28); z = rnd.uniform(0.15, 1.95)
                sp = box((0.025, 0.14, 0.025), (0.98, 0.98, 0.85), (0.37 * math.cos(a), 0.37 * math.sin(a), z), g, rot=(0, 0, a + math.pi / 2))
                C["spines"].append((sp, a, z))
        return C

    # ------------------------------------------------------------ ice cream people
    def cream(col, loc, rot=0, s=1.0, label=None, brow=None, bits=None, candle=False, shades=False):
        g = empty("cream", None, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s, s, s)
        for x in (-0.14, 0.14):
            box((0.1, 0.12, 0.34), WAFD, (x, 0, 0.17), g); box((0.15, 0.24, 0.08), WHITE, (x, -0.05, 0.04), g)
        body = empty("cbody", g, (0, 0, 0.3))
        cone(0.14, 0.42, 0.85, WAFFLE, (0, 0, 0.42), body, verts=12)
        for k in range(3): cyl(0.22 + k * 0.1, 0.03, WAFD, (0, 0, 0.2 + k * 0.24), body, verts=12)
        sc = empty("scoop", body, (0, 0, 0.82))
        ball((1.02, 1.0, 0.95), col, (0, 0, 0.32), sc, sub=2)
        cyl(0.5, 0.14, col, (0, 0, 0.04), sc, verts=12)
        rnd = random.Random(3)
        if bits:
            for k in range(16):
                a = rnd.uniform(0, 6.28); e = rnd.uniform(0.15, 1.3)
                x, y, z = 0.5 * math.cos(a) * math.cos(e), 0.5 * math.sin(a) * math.cos(e), 0.32 + 0.46 * math.sin(e)
                ball((0.14, 0.12, 0.12), bits[k % len(bits)], (x, y, z), sc)
        m = facebits(sc, (0, -0.52, 0.34), s=1.0, brow=brow, shades=shades)
        if label: text(label, 0.15, INK, (0, -0.4, 0.62), body, extrude=0.01)
        ar = []
        for x in (-1, 1):
            a = empty("ca", body, (x * 0.4, 0, 0.68)); box((0.1, 0.1, 0.5), col, (0, 0, -0.22), a); ball((0.16, 0.16, 0.16), col, (0, 0, -0.48), a)
            a.rotation_euler = (0, R(-x * 18), 0); ar.append(a)
        if candle:
            ar[0].rotation_euler = (R(-75), 0, R(-12)); ar[1].rotation_euler = (R(-75), 0, R(12))
            cd = empty("cand", body, (0, -0.56, 0.62)); cyl(0.05, 0.3, WHITE, (0, 0, 0.1), cd, verts=6); cone(0.05, 0, 0.16, YEL, (0, 0, 0.34), cd, verts=5)
        return dict(root=g, body=body, scoop=sc, mouth=m, arms=ar)

    CAST = dict(van=(VAN, "VANILLA", None, None), mint=(MINT, "MINT CHIP", "angry", [CHOC]), rock=(ROCK, "ROCKY ROAD", "angry", [WHITE, (0.75, 0.5, 0.3)]),
                pec=(PECAN, "BUTTER PECAN", "sad", [(0.5, 0.28, 0.12)]), straw=(STRAW, None, "sad", [(0.85, 0.2, 0.3)]), choc=(CHOC, None, "sad", None))

    def who(k, loc, rot=0, s=1.0, candle=False, brow=0):
        col, lab, br, bits = CAST[k]
        return cream(col, loc, rot, s, lab, br if brow == 0 else brow, bits, candle)

    def flail(C, f0, f1, rate=4, seed=0):
        rnd = random.Random(seed)
        for fr in range(f0, f1, rate):
            for x, a in zip((-1, 1), C["arms"]): K(a, "rotation_euler", fr, (R(rnd.uniform(-150, 0)), R(-x * rnd.uniform(0, 70)), 0))
            K(C["body"], "rotation_euler", fr, (R(rnd.uniform(-15, 15)), R(rnd.uniform(-20, 20)), 0))

    def melt(C, f0, f1, flat=0.12, col=None, spread=1.6):
        K(C["scoop"], "scale", f0, (1, 1, 1)); K(C["scoop"], "scale", f1, (spread, spread, flat))
        K(C["body"], "scale", f0, (1, 1, 1)); K(C["body"], "scale", f1, (1, 1, 0.12))

    def dale(loc=(0, 0, 0), rot=0, skin=SKIN):
        D = person("dale", skin=skin); D["root"].location = loc; face(D, rot); return D

    def reefer_truck(loc=(0, 0, 0), face_on=True):
        T = semi(loc, 0)
        u = empty("unit", T, (0, 0.75, 4.35)); box((2.0, 0.7, 1.5), (0.88, 0.88, 0.9), (0, 0, 0), u)
        for k in range(4): box((1.5, 0.04, 0.06), (0.4, 0.4, 0.43), (0, -0.37, -0.35 - k * 0.1), u)
        m = facebits(u, (0, -0.38, 0.25), s=1.5, brow="sad") if face_on else None
        return T, u, m

    def popsicle(loc, parent=None, s=1.0):
        g = empty("pop", parent, loc); g.scale = (s, s, s)
        box((0.22, 0.1, 0.8), STICK, (0, 0, -0.2), g)
        box((0.75, 0.34, 0.75), (0.95, 0.25, 0.3), (0, 0, 0.5), g); box((0.75, 0.34, 0.35), (0.98, 0.6, 0.2), (0, 0, 1.0), g)
        ball((0.75, 0.34, 0.45), (0.3, 0.5, 0.95), (0, 0, 1.2), g, sub=2)
        for x, z in ((-0.3, 0.05), (0.1, -0.05), (0.32, 0.08)): ball((0.18, 0.2, 0.4), (0.95, 0.25, 0.3), (x, -0.05, z), g)   # melting drips
        m = facebits(g, (0, -0.2, 0.9), s=1.05, shades=True)
        return dict(root=g, mouth=m)

    def hearse(loc, rot=0):
        g = empty("hearse", None, loc); g.rotation_euler = (0, 0, R(rot)); K_ = (0.07, 0.07, 0.09)
        box((2.1, 6.2, 0.9), K_, (0, 0.4, 0.8), g)                     # long body
        box((2.0, 3.2, 1.1), K_, (0, 1.8, 1.8), g); box((2.04, 2.4, 0.6), (0.55, 0.6, 0.7), (0, 1.8, 1.85), g)
        box((2.1, 3.4, 0.1), METAL, (0, 1.8, 2.4), g)
        box((1.5, 0.08, 0.5), METAL, (0, -2.72, 0.85), g)
        for x in (-0.8, 0.8): ball((0.35, 0.15, 0.35), (1, 0.95, 0.7), (x, -2.72, 0.95), g)
        for x in (-1.02, 1.02):
            for y in (-1.6, 2.2): cyl(0.45, 0.3, BLACK, (x, y, 0.45), g, rot=(0, R(90), 0), verts=12); cyl(0.22, 0.32, METAL, (x, y, 0.45), g, rot=(0, R(90), 0), verts=10)
        sign("R.I.POP", (0, 0.3, 2.85), size=(1.7, 0.1, 0.55), color=WHITE, tcol=RED, tsize=0.38, parent=g)
        P = popsicle((0, -0.5, 1.2), g, s=1.0)
        cyl(0.3, 0.04, BLACK, (0, -1.05, 1.35), g, rot=(R(65), 0, 0))
        return dict(root=g, pop=P)

    def coyote(loc, rot=0, s=1.0):
        g = empty("coy", None, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s, s, s)
        for x in (-0.2, 0.2): box((0.2, 0.24, 0.8), COY, (x, 0, 0.4), g); box((0.24, 0.4, 0.12), COYL, (x, -0.08, 0.06), g)
        ball((0.85, 0.65, 1.2), COY, (0, 0, 1.3), g, sub=2); ball((0.55, 0.35, 0.9), COYL, (0, -0.2, 1.25), g, sub=2)
        tail = empty("ct", g, (0, 0.3, 0.9)); ball((0.25, 0.9, 0.25), COY, (0, 0.4, -0.1), tail, rot=(R(-30), 0, 0))
        hd = empty("chead", g, (0, -0.08, 2.15))
        ball((0.75, 0.65, 0.65), COY, (0, 0, 0), hd, sub=2)
        cone(0.22, 0.09, 0.6, COYL, (0, -0.5, -0.1), hd, rot=(R(90), 0, 0), verts=8); ball((0.14, 0.14, 0.12), BLACK, (0, -0.8, -0.06), hd)
        for x in (-1, 1):
            cone(0.16, 0.0, 0.5, COY, (x * 0.27, 0.02, 0.45), hd, verts=4)
            box((0.13, 0.04, 0.12), YEL, (x * 0.17, -0.31, 0.1), hd); box((0.05, 0.05, 0.1), BLACK, (x * 0.17, -0.33, 0.1), hd)
            box((0.2, 0.05, 0.06), BLACK, (x * 0.17, -0.32, 0.2), hd, rot=(0, R(-x * 18), 0))
        box((0.62, 0.5, 0.24), WHITE, (0, -0.05, 0.42), hd); box((0.64, 0.52, 0.06), RED, (0, -0.05, 0.34), hd)      # paper hat
        m = box((0.2, 0.3, 0.06), (0.35, 0.05, 0.05), (0, -0.5, -0.24), hd); m["_s"] = (0.2, 0.3, 0.06)
        ar = []
        for x in (-1, 1):
            a = empty("ca", g, (x * 0.42, -0.05, 1.7)); box((0.17, 0.17, 0.7), COY, (0, 0, -0.3), a); ar.append(a)
        bell = empty("bell", ar[1], (0, -0.02, -0.72)); cyl(0.04, 0.25, BROWN, (0, 0, 0.02), bell, verts=6); cone(0.2, 0.08, 0.26, GOLD, (0, 0, -0.2), bell, verts=10)
        ar[1].rotation_euler = (R(-100), 0, 0)
        return dict(root=g, head=hd, mouth=m, arms=ar, bell=bell)

    def ring(C, f0, f1, rate=4):
        for i, fr in enumerate(range(f0, f1, rate)): K(C["arms"][1], "rotation_euler", fr, (R(-100), 0, R(18 if i % 2 else -18)))

    def sticks(n=26, rows=24, y0=3.0, seed=3, gap=0):
        rnd = random.Random(seed); base = box((0.16, 0.06, 0.7), STICK, (0, 0, -5))
        for r in range(rows):
            y = y0 + r * 1.15 + r * r * 0.02
            for i in range(n):
                x = (i - n / 2 + 0.5) * (0.85 + r * 0.03) + rnd.uniform(-0.12, 0.12)
                if abs(x) < gap and r < 5: continue
                o = dup(base, (x, y + rnd.uniform(-0.2, 0.2), 0.3)); o.rotation_euler = (R(rnd.uniform(-8, 8)), R(rnd.uniform(-9, 9)), 0)

    def coffin(loc, col=(0.45, 0.26, 0.13), s=1.0, flower=True):
        g = empty("cof", None, loc); g.scale = (s, s, s)
        box((0.9, 1.6, 0.5), col, (0, 0, 0.25), g); box((0.96, 1.66, 0.08), (0.3, 0.17, 0.08), (0, 0, 0.52), g)
        if flower:
            for k in range(5): ball((0.16, 0.16, 0.14), [RED, WHITE, STRAW][k % 3], (-0.3 + k * 0.15, -0.2 + 0.1 * (k % 2), 0.6), g)
        return g

    def rest_stop():
        desert(road=False)
        plane((30, 14), (0.45, 0.45, 0.47), (0, 4, 0.01))
        box((7, 3, 3.2), (0.8, 0.7, 0.55), (0, 11, 1.6)); box((7.8, 3.8, 0.35), (0.5, 0.25, 0.15), (0, 11, 3.4))
        for x in (-1.8, 1.8): box((0.9, 0.1, 2.0), (0.35, 0.4, 0.5), (x, 9.46, 1.0))
        sign("REST AREA", (0, 9.35, 2.65), size=(3.6, 0.15, 0.75), color=(0.1, 0.25, 0.6), tcol=WHITE, tsize=0.55)

    # ------------------------------------------------------------ shots
    if name == "reefer":
        desert(road=True)
        T, u, m = reefer_truck((0, 2, 0))
        D = dale((2.5, -3.2, 0), -10)
        for k, fr in enumerate(range(1, f(0.5), 3)): K(u, "rotation_euler", fr, (0, R(1.5 if k % 2 else -1.5), 0), "LINEAR")
        K(u, "rotation_euler", f(0.5), (0, 0, 0)); K(u, "rotation_euler", f(0.62), (R(14), 0, 0)); K(u, "scale", f(0.5), (1, 1, 1)); K(u, "scale", f(0.64), (1.12, 1.1, 0.72))
        mouth_go(m, f(0.5), f(0.75), rate=3, amt=4)
        puff((0, 1.6, 5.4), f(0.5), n=14, gap=3, size=1.3, rise=3.0, life=44, drift=(1.2, 0))
        sg = sign("YUMA\nARIZONA", (-3.3, -0.5, 2.6), size=(2.0, 0.12, 1.2), color=GREEN, tcol=WHITE, tsize=0.45); cyl(0.07, 2.0, METAL, (-3.3, -0.4, 1.0), verts=6)
        expr(D, f(0.55), eyes="wide"); face(D, -10, f(0.45)); face(D, 150, f(0.58))
        caps3("40,000 POUNDS\nOF ICE CREAM", "THE REEFER UNIT\nJUST DIED", "USELESS PIECE\nOF SHIT", (WHITE, LBLUE, RED), cuts=(0.4, 0.78))
        cam_key(c, 1, (2.6, -13.0, 3.4), (0.1, 1.0, 2.9), lens=28); cam_key(c, f(0.48), (2.0, -11.0, 3.6), (0.2, 1.0, 3.0), lens=28)
        cam_key(c, f(0.62), (2.2, -10.2, 4.6), (0.8, 1.0, 3.5), lens=29); cam_key(c, N, (2.1, -9.6, 4.6), (0.8, 1.0, 3.6), lens=29)

    elif name == "crying":
        desert()
        box((14, 2.6, 3.4), WHITE, (0, 2.6, 2.7)); text("DALE FREIGHT", 0.75, RED, (0.2, 1.27, 3.0)); box((14, 2.4, 0.3), (0.3, 0.3, 0.32), (0, 2.6, 0.9))
        for x in (-4.5, -3.2, 4.0): cyl(0.55, 0.45, BLACK, (x, 1.5, 0.55), rot=(R(90), 0, 0), verts=12)
        D = dale((0.1, 0.62, 0), 70); arms(D, 1, l=(70, 0), r=(60, 0))
        K(D["torso"], "rotation_euler", 1, (0, 0, 0)); K(D["torso"], "rotation_euler", f(0.35), (0, R(14), 0))
        expr(D, f(0.55), eyes="wide")
        th = empty("therm", None, (-1.9, -0.6, 0)); box((0.6, 0.12, 2.6), WHITE, (0, 0, 1.6), th); ball((0.5, 0.2, 0.5), RED, (0, -0.1, 0.45), th, sub=2)
        mer = empty("mer", th, (0, -0.1, 0.5)); box((0.16, 0.08, 1.0), RED, (0, 0, 0.5), mer)
        K(mer, "scale", 1, (1, 1, 0.8)); K(mer, "scale", f(0.2), (1, 1, 2.3)); t9 = text("109", 0.5, RED, (0, -0.15, 3.15), th, extrude=0.03); appear_at(t9, f(0.12))
        for k, (x, z) in enumerate(((1.3, 2.9), (2.0, 2.1), (1.0, 1.7), (1.9, 3.3))):
            w = text(["BOO HOO", "WAAAH", "SNIFF", "WHY"][k], 0.46, BLUE, (x, 1.15, z), extrude=0.03); w.rotation_euler = (R(90), R([-8, 10, -5, 6][k]), 0); appear_at(w, f(0.32) + k * 9)
        drips(None, [(-0.9 + i * 0.55, 1.2, 0.95) for i in range(7)], f(0.3), N, fall=0.85, size=0.1)
        caps3("109 DEGREES", "THE ICE CREAM\nIS CRYING", "THAT'S SOME\nSAD-ASS SHIT", (ORANGE, LBLUE, WHITE), cuts=(0.24, 0.66))
        cam_key(c, 1, (-1.4, -6.2, 2.3), (-0.8, 1.0, 2.0), lens=27); cam_key(c, N, (0.6, -4.6, 2.2), (0.5, 1.0, 2.1), lens=28)

    elif name == "candles":
        desert(sun=False)
        box((6.6, 12, 0.2), (0.35, 0.35, 0.4), (0, 8.5, 1.1)); box((6.6, 0.2, 5), (0.22, 0.25, 0.35), (0, 14, 3.4))
        for x in (-3.3, 3.3): box((0.2, 12, 5), (0.5, 0.55, 0.65), (x, 8.5, 3.5))
        box((6.8, 12, 0.2), WHITE, (0, 8.5, 6.0)); box((6.6, 0.3, 0.8), (0.25, 0.25, 0.28), (0, 2.5, 0.7))
        for x in (-1, 1):
            d = empty("door", None, (x * 3.35, 2.4, 3.5)); box((3.25, 0.15, 4.9), (0.92, 0.92, 0.94), (-x * 1.63, 0, 0), d)
            K(d, "rotation_euler", f(0.04), (0, 0, 0)); K(d, "rotation_euler", f(0.2), (0, 0, R(x * 118)))
        ks = ["van", "mint", "rock", "pec", "straw", "choc"]
        for r in range(4):
            for i in range(4):
                k = ks[(r * 2 + i * 3) % 6]; C = who(k, (-2.2 + i * 1.45 + (r % 2) * 0.2, 4.0 + r * 1.7, 1.2 + r * 0.35), s=1.0, candle=True, brow="sad")
                for j, fr in enumerate(range(1, N, 22)): K(C["body"], "rotation_euler", fr, (0, R(6 if (j + i) % 2 else -6), 0))
        sg = sign("FUNERAL\nPLANNING", (0, 12.8, 4.9), size=(3.2, 0.1, 1.2), color=INK, tcol=WHITE, tsize=0.45)
        D = dale((-1.2, 0.4, 0), 180); expr(D, 1, eyes="wide")
        caps3("HE OPENS\nTHE DOORS", "LITTLE CANDLES", "ALREADY PLANNING\nA FUNERAL", (WHITE, GOLD, RED), cuts=(0.26, 0.6))
        cam_key(c, 1, (0.6, -6.0, 3.0), (0, 4, 2.9), lens=27); cam_key(c, N, (0.5, -1.0, 3.2), (0, 6, 2.9), lens=26)

    elif name == "vanilla":
        desert()
        box((2.0, 1.4, 0.5), (0.55, 0.42, 0.3), (0, 0, 0.25))
        V = who("van", (0, 0, 0.5), s=1.35); melt(V, f(0.06), f(0.36), flat=0.14, spread=1.7)
        pd = cyl(1.0, 0.05, VAN, (0, -0.1, 0.53), verts=18); pd.scale = (0.05, 0.05, 1); K(pd, "scale", f(0.08), (0.05, 0.05, 1)); K(pd, "scale", f(0.4), (1.3, 0.9, 1)); K(V["root"], "location", f(0.1), (0, 0, 0.5)); K(V["root"], "location", f(0.36), (0, 0, 0.05))
        for k, (x, y) in zip(("mint", "pec", "rock", "straw"), ((-1.7, 0.9), (1.6, 1.0), (-0.8, 2.2), (0.8, 2.3))):
            W = who(k, (x, y, 0), rot=-x * 22, s=1.1, candle=True, brow="sad"); hop(W["body"], f(0.45), N, h=0.06, rate=10, phase=int(abs(x) * 3))
        A = cream(VAN, (0, 0.2, 1.0), s=0.9); hl = cyl(0.35, 0.05, GOLD, (0, 0, 2.25), A["root"], verts=14)
        for x in (-1, 1): box((0.75, 0.06, 0.4), WHITE, (x * 0.75, 0.25, 1.0), A["root"], rot=(0, R(x * -25), 0))
        appear_at(A["root"], f(0.46)); K(A["root"], "location", f(0.46), (0, 0.2, 1.0)); K(A["root"], "location", N, (0, 0.2, 2.1))
        sg = sign("VANILLA\nBORING AS HELL", (0, -0.9, 0.3), size=(1.9, 0.08, 0.6), color=WHITE, tcol=INK, tsize=0.24); appear_at(sg, f(0.4))
        caps3("FIRST TO GO:\nVANILLA", "BORING AS HELL", "BUT HE WAS THERE\nFOR EVERYBODY", (VAN, WHITE, GOLD), cuts=(0.32, 0.66))
        cam_key(c, 1, (0.5, -5.2, 2.2), (0, 0.4, 1.5), lens=28); cam_key(c, N, (0, -6.0, 2.5), (0, 0.4, 2.2), lens=28)

    elif name == "eulogy":
        rest_stop()
        podium((0.6, 4.6, 0), label="R.I.P.")
        D = dale((0.6, 5.5, 0.35), 0); talk(D, f(0.05), f(0.95))
        fr_ = empty("photo", None, (-1.4, 5.2, 1.7)); box((1.4, 0.1, 1.7), GOLD, (0, 0, 0), fr_); box((1.2, 0.12, 1.5), LBLUE, (0, 0, 0), fr_)
        ball((0.85, 0.12, 0.75), VAN, (0, -0.06, 0.15), fr_, sub=2); cone(0.06, 0.34, 0.5, WAFFLE, (0, -0.08, -0.45), fr_)
        for x in (-0.14, 0.14): box((0.07, 0.04, 0.1), BLACK, (x, -0.14, 0.2), fr_)
        box((0.2, 0.04, 0.04), BLACK, (0, -0.14, 0.0), fr_)
        for k in range(9): ball((0.24, 0.2, 0.24), [RED, WHITE, STRAW][k % 3], (math.cos(k / 9 * 6.28) * 0.85, -0.05, math.sin(k / 9 * 6.28) * 1.0), fr_)
        coffin((-1.4, 3.6, 0.0), s=0.95)
        for k, (x, y) in zip(("mint", "pec", "rock", "straw", "choc"), ((-1.7, 1.6), (-0.2, 1.7), (1.4, 1.6), (-0.9, 0.2), (0.7, 0.2))):
            W = who(k, (x, y, 0), rot=180, s=1.0); hop(W["body"], 1, N, h=0.05, rate=12, phase=int(abs(x * 5)))
        caps3("VANILLA WAS PLAIN", "AND HE WAS\nPROUD OF IT", "NEVER ONCE A DICK\nTO ANYBODY", (VAN, WHITE, GOLD), cuts=(0.42, 0.66))
        cam_key(c, 1, (0.2, -4.6, 3.4), (-0.3, 4.6, 1.9), lens=27); cam_key(c, N, (0.2, -3.0, 3.4), (-0.2, 5.0, 2.0), lens=29)

    elif name == "mint":
        rest_stop()
        coffin((0, 4.6, 0), s=1.0)
        M = who("mint", (0, 1.0, 0), s=1.5); mouth_go(M["mouth"], f(0.08), f(0.6))
        K(M["root"], "location", 1, (0, 1.0, -0.6)); K(M["root"], "location", f(0.08), (0, 1.0, 0.15)); K(M["root"], "location", f(0.14), (0, 1.0, 0))
        K(M["arms"][1], "rotation_euler", f(0.1), (0, 0, 0)); K(M["arms"][1], "rotation_euler", f(0.2), (R(-150), R(-20), 0))
        b = bubble("HE OWED ME\n40 BUCKS!", (0.95, 0.2, 1.2), col=RED, w=1.15, h=0.6, ts=0.23); appear_at(b, f(0.2)); hide_from(b, f(0.62))
        oth = []
        for i, (k, x, y) in enumerate((("pec", -1.8, 2.4), ("rock", 1.7, 2.3), ("straw", -0.9, 3.4), ("choc", 0.9, 3.4))):
            W = who(k, (x, y, 0), rot=-x * 12, s=1.05); oth.append(W); W["xy"] = (x, y)
        ff = f(0.64)
        rnd = random.Random(6)
        for i, W in enumerate(oth + [M]):
            flail(W, ff, N, seed=i)
            x0, y0 = W.get("xy", (0, 1.0)); K(W["root"], "location", ff, (x0, y0, 0))
            for j, fr in enumerate(range(ff + 5, N, 6)): K(W["root"], "location", fr, (x0 * 0.5 + rnd.uniform(-0.6, 0.6), 1.8 + rnd.uniform(-0.6, 0.7), 0.7 if j % 2 else 0))
        puff((0, 1.6, 0.4), ff, n=16, col=(0.85, 0.75, 0.6), size=1.0, rise=1.2, gap=3, life=24)
        caps3("MINT CHIP\nSTANDS UP", "THE CHEAP BASTARD\nOWED HIM $40", "FISTFIGHT", (MINT, WHITE, RED), cuts=(0.2, 0.64))
        cam_key(c, 1, (0.2, -4.6, 2.5), (0.1, 1.0, 2.0), lens=28); cam_key(c, f(0.6), (0.2, -4.2, 2.4), (0.2, 1.0, 2.1), lens=28); cam_key(c, N, (0.4, -5.2, 2.4), (0, 1.6, 1.5), lens=28)

    elif name == "rocky":
        rest_stop()
        Q = who("rock", (-0.9, 0.5, 0), rot=35, s=1.6); V = who("straw", (1.0, 0.2, 0), rot=-40, s=1.2)
        hit = f(0.2)
        K(Q["arms"][1], "rotation_euler", 1, (R(50), 0, 0)); K(Q["arms"][1], "rotation_euler", hit - 4, (R(70), 0, 0)); K(Q["arms"][1], "rotation_euler", hit, (R(-95), 0, 0)); K(Q["arms"][1], "rotation_euler", f(0.4), (R(-20), 0, 0))
        K(Q["body"], "rotation_euler", hit - 4, (0, 0, R(-25))); K(Q["body"], "rotation_euler", hit, (R(12), 0, R(25))); K(Q["body"], "rotation_euler", f(0.4), (0, 0, 0))
        K(V["root"], "location", hit, (1.0, 0.2, 0), "LINEAR"); K(V["root"], "location", hit + 12, (2.6, 6.0, 4.5), "LINEAR"); K(V["root"], "location", hit + 22, (3.0, 9.0, 0.3), "LINEAR")
        K(V["root"], "rotation_euler", hit, (0, 0, R(-40)), "LINEAR"); K(V["root"], "rotation_euler", hit + 22, (R(-500), R(80), 0), "LINEAR")
        sparks(hit, hit + 16, (0.7, 0.0, 1.8), n=26, color=STRAW, spread=2.2); sparks(hit, hit + 12, (0.7, 0.0, 1.8), n=10, seed=4)
        K(Q["root"], "rotation_euler", f(0.42), (0, 0, R(35))); K(Q["root"], "rotation_euler", f(0.52), (0, 0, 0)); K(Q["root"], "location", f(0.42), (-0.9, 0.5, 0)); K(Q["root"], "location", f(0.55), (0, 0, 0))
        mg = sign("ROCKY ROAD\nPRIORS: 14", (0, 0, 0), size=(1.5, 0.06, 0.6), color=WHITE, tcol=INK, tsize=0.22); mg.location = (0, -0.95, 0.95); appear_at(mg, f(0.56))
        for k in range(3):
            fl = plane((40, 40), WHITE, (0, 30, 0)) if False else None
        caps3("ROCKY ROAD", "THROWS THE\nFIRST PUNCH", "ALWAYS BEEN A\nGODDAMN PROBLEM", (WAFFLE, WHITE, RED), cuts=(0.2, 0.5))
        cam_key(c, 1, (0.2, -6.0, 2.2), (0.0, 0.3, 1.7), lens=28); cam_key(c, f(0.42), (0.4, -6.0, 2.4), (0.4, 0.6, 1.8), lens=28)
        cam_key(c, f(0.58), (0.2, -5.0, 2.1), (0, 0, 1.75), lens=28); cam_key(c, N, (0.1, -4.5, 2.2), (0, 0, 1.85), lens=28)

    elif name == "hearse":
        rest_stop()
        H = hearse((0, 0, 0), 0)
        K(H["root"], "location", 1, (3.5, 9.0, 0)); K(H["root"], "location", f(0.22), (0, 1.6, 0)); K(H["root"], "rotation_euler", 1, (0, 0, R(-30))); K(H["root"], "rotation_euler", f(0.22), (0, 0, R(18)))
        mouth_go(H["pop"]["mouth"], f(0.32), f(0.95))
        for j, fr in enumerate(range(f(0.3), N, 9)): K(H["pop"]["root"], "rotation_euler", fr, (0, R(7 if j % 2 else -7), 0))
        drips(H["root"], [(-0.3, -0.75, 1.3), (0.32, -0.75, 1.3)], f(0.2), N, fall=0.5, col=(0.95, 0.25, 0.3), size=0.1)
        for k, x in (("mint", -2.0), ("rock", 2.2)): who(k, (x, 4.6, 0), rot=-x * 10, s=1.0)
        D = dale((-2.0, 0.3, 0), 40); expr(D, f(0.3), eyes="wide")
        b = bubble("EVERY\nSUMMER, BABY", (0.95, -1.4, 2.6), w=1.15, h=0.6, ts=0.22); appear_at(b, f(0.52)); hide_from(b, f(0.76))
        for k in range(6):
            m_ = box((0.5, 0.03, 0.24), (0.4, 0.7, 0.4), (-1.2 + k * 0.5, -0.6, 4.6)); appear_at(m_, f(0.78) + k); K(m_, "location", f(0.78), (-1.2 + k * 0.5, -0.6, 4.6)); K(m_, "location", N, (-1.4 + k * 0.6, -0.8, 1.0 + (k % 3) * 0.5)); K(m_, "rotation_euler", f(0.78), (0, 0, 0)); K(m_, "rotation_euler", N, (3, 2 + k, 1))
        caps3("A HEARSE\nPULLS UP", "THE DRIVER IS A\nMELTED POPSICLE", "BUSINESS IS\nFUCKING GREAT", (WHITE, STRAW, GOLD), cuts=(0.22, 0.72))
        cam_key(c, 1, (0.4, -8.0, 3.0), (0.6, 4, 1.6), lens=27); cam_key(c, f(0.24), (0.2, -6.2, 2.6), (0, 0.4, 1.8), lens=28); cam_key(c, N, (0.3, -4.9, 2.6), (0.2, 0.4, 2.1), lens=28)

    elif name == "graveyard":
        desert(bg=(0.62, 0.34, 0.17), cacti=False)
        sticks(n=26, rows=26, y0=4.0)
        H = hearse((0, 0, 0), 0); K(H["root"], "location", 1, (-5.5, 1.6, 0), "LINEAR"); K(H["root"], "location", f(0.6), (0.7, 1.6, 0)); H["root"].rotation_euler = (0, 0, R(90))
        for i, (k, x) in enumerate((("mint", 0.9), ("rock", 1.9), ("pec", 2.9))):
            C = who(k, (x, 1.3, 1.1), s=0.8, candle=True, brow="sad"); C["root"].parent = H["root"]; C["root"].location = (0, 0.6 + i * 1.1, 2.45); C["root"].rotation_euler = (0, 0, R(-90)); hop(C["body"], 1, N, h=0.1, rate=7, phase=i * 2)
        for x in (-2.6, 2.6): box((0.4, 0.2, 4.2), STICK, (x, 3.2, 1.9))
        sign("ICE CREAM\nGRAVEYARD", (0, 3.1, 4.3), size=(6.2, 0.2, 1.6), color=(0.55, 0.35, 0.2), tcol=VAN, tsize=0.62)
        caps3("INTO THE DESERT", "THE ICE CREAM\nGRAVEYARD", "10,000 WOODEN\nSTICKS", (WHITE, STRAW, STICK), cuts=(0.26, 0.6))
        cam_key(c, 1, (-1.0, -8.5, 2.6), (-0.6, 4, 2.6), lens=26); cam_key(c, f(0.5), (0.0, -8.0, 3.4), (0, 4, 2.8), lens=26); cam_key(c, N, (0.2, -5.0, 8.0), (0, 11, 1.2), lens=26)

    elif name == "coyote":
        desert(bg=(0.62, 0.34, 0.17), cacti=False); sticks(n=20, rows=18, y0=2.6)
        C = coyote((0.5, 0.4, 0), -8, s=1.15); ring(C, f(0.03), f(0.5)); mouth_go(C["mouth"], f(0.5), f(0.95), amt=3.5)
        K(C["arms"][0], "rotation_euler", f(0.5), (0, 0, 0)); K(C["arms"][0], "rotation_euler", f(0.6), (R(-85), 0, R(10))); K(C["arms"][1], "rotation_euler", f(0.56), (R(-45), R(-35), 0))
        sh = empty("shov", None, (1.9, 0.6, 0)); cyl(0.05, 1.9, BROWN, (0, 0, 1.2), sh, verts=6); box((0.4, 0.08, 0.5), METAL, (0, 0, 0.2), sh)
        D = dale((-1.3, -0.8, 0), 110); expr(D, f(0.86), eyes="closed")
        dl = text("TING!", 0.4, GOLD, (1.7, -0.6, 3.1), extrude=0.03); appear_at(dl, f(0.06)); hide_from(dl, f(0.48))
        b = bubble("DIDN'T KEEP 'EM\nCOLD, DID YOU?", (0.4, -0.6, 3.75), w=2.4, h=0.8, ts=0.3); appear_at(b, f(0.54))
        caps3("THE GROUNDSKEEPER\nIS A COYOTE", "PAPER HAT.\nLITTLE BELL.", "DUMBASS", (WHITE, GOLD, RED), cuts=(0.26, 0.54))
        cam_key(c, 1, (0.9, -5.2, 2.2), (0.2, 0.4, 2.0), lens=27); cam_key(c, f(0.5), (0.4, -5.8, 2.4), (0.1, 0.2, 2.4), lens=27); cam_key(c, N, (0.3, -5.6, 2.5), (0.1, 0.2, 2.55), lens=27)

    elif name == "plot":
        desert(bg=(0.62, 0.34, 0.17), cacti=False); sticks(n=20, rows=16, y0=3.4)
        C = coyote((1.0, 0.6, 0), -20, s=1.1); arms_ = C["arms"]
        K(arms_[0], "rotation_euler", f(0.5), (0, 0, 0)); K(arms_[0], "rotation_euler", f(0.64), (R(-80), 0, R(-15)))
        sg = sign("PLOTS\n$900", (-0.1, 2.2, 2.95), size=(2.6, 0.12, 1.5), color=WHITE, tcol=RED, tsize=0.62); cyl(0.07, 2.6, STICK, (-0.1, 2.3, 1.3), verts=6); appear_at(sg, f(0.06))
        D = dale((-1.0, 0.2, 0), 40); talk(D, f(0.36), f(0.6)); arms(D, f(0.36), l=(0, 10), r=(0, 10)); arms(D, f(0.42), l=(0, 10), r=(150, 10)); arms(D, f(0.6), l=(0, 10), r=(150, 10)); arms(D, f(0.7), l=(0, 10), r=(80, -10))
        cash = empty("cash", D["hands"][1], (0, -0.1, -0.05))
        for k in range(4): box((0.26, 0.05, 0.55), (0.42, 0.72, 0.42), (-0.12 + k * 0.08, -0.02 * k, -0.1), cash, rot=(0, R(-20 + k * 13), 0))
        appear_at(cash, f(0.68))
        caps3("900 BUCKS\nA PLOT", "GO TO HELL", "PAYS IT ANYWAY", (RED, WHITE, GOLD), cuts=(0.34, 0.66))
        cam_key(c, 1, (0.2, -5.6, 2.4), (0, 0.6, 2.2), lens=27); cam_key(c, N, (0.2, -4.6, 2.2), (0.1, 0.6, 2.0), lens=28)

    elif name == "neapolitan":
        desert(bg=(0.62, 0.36, 0.18)); sticks(n=18, rows=10, y0=9.0)
        for i, x in enumerate((-1.9, 0, 1.9)):
            coffin((x, 4.6, 0), col=[CHOC, (0.8, 0.75, 0.6), (0.7, 0.35, 0.42)][i], s=0.9)
            box((0.9, 0.14, 1.3), (0.7, 0.7, 0.72), (x, 6.0, 0.65)); text(["PLOT A", "PLOT B", "PLOT C"][i], 0.24, INK, (x, 5.9, 0.95))
        parts = []
        for i, col in enumerate((CHOC, VAN, STRAW)):
            g = empty("nea", None, (0, 0, 0)); box((0.55, 0.8, 1.3), col, (0, 0, 1.05), g)
            for x in (-0.13, 0.13): box((0.12, 0.14, 0.42), WAFD, (x, 0, 0.21), g); box((0.16, 0.26, 0.08), WHITE, (x, -0.05, 0.04), g)
            m = facebits(g, (0, -0.42, 1.25), s=0.85, brow="sad"); parts.append((g, m))
            x0 = (i - 1) * 0.55
            K(g, "location", 1, (x0, 0.2, 0)); K(g, "location", f(0.3), (x0, 0.2, 0)); K(g, "location", f(0.36), ((i - 1) * 1.1, 0.2, 0)); K(g, "location", f(0.42), ((i - 1) * 1.1, 0.2, 0))
            for j, fr in enumerate(range(f(0.42), f(0.66), 5)):
                q = (fr - f(0.42)) / max(1, f(0.66) - f(0.42)); K(g, "location", fr, ((i - 1) * (1.1 + 0.8 * q), 0.2 + 3.0 * q, 0.16 if j % 2 else 0))
            K(g, "location", f(0.67), ((i - 1) * 1.9, 3.2, 0))
            K(g, "rotation_euler", f(0.4), (0, 0, 0)); K(g, "rotation_euler", f(0.45), (0, 0, R(180))); K(g, "rotation_euler", f(0.74), (0, 0, R(180))); K(g, "rotation_euler", f(0.8), (0, 0, 0))
            mouth_go(m, f(0.05) + i * 2, f(0.28))
            for j, fr in enumerate(range(1, f(0.28), 10)): K(g, "rotation_euler", fr, (0, 0, R(14 if j % 2 else -14)))
        sparks(f(0.3), f(0.4), (0.28, -0.2, 1.2), n=14, color=VAN); sparks(f(0.3), f(0.4), (-0.28, -0.2, 1.2), n=14, seed=5, color=CHOC)
        q_ = [text("?", 0.7, RED, (x, 0, 2.5), extrude=0.04) for x in (-0.7, 0, 0.7)]
        for k, t in enumerate(q_): appear_at(t, f(0.06) + k * 5); hide_from(t, f(0.29))
        caps3("NEAPOLITAN\nCAN'T DECIDE", "SO IT SPLITS\nINTO THREE", "NEVER MADE A DAMN\nDECISION IN ITS LIFE", (STRAW, WHITE, RED), cuts=(0.29, 0.66))
        cam_key(c, 1, (0.2, -4.6, 2.0), (0, 0.2, 1.5), lens=28); cam_key(c, f(0.36), (0.2, -5.2, 2.3), (0, 0.6, 1.5), lens=28); cam_key(c, N, (0.2, -3.0, 3.0), (0, 4.0, 1.5), lens=27)

    elif name == "pecan":
        desert(bg=(0.6, 0.3, 0.16), cacti=False); sticks(n=18, rows=12, y0=6.0)
        P = who("pec", (-0.75, 0.4, 0.5), rot=8, s=1.35); box((1.5, 1.1, 0.5), STICK, (-0.75, 0.4, 0.25)); mouth_go(P["mouth"], f(0.04), f(0.95))
        mc = empty("mic", None, (-0.6, -0.6, 0)); cyl(0.03, 1.8, INK, (0, 0, 0.9), mc, verts=6); ball((0.16, 0.16, 0.2), METAL, (0, 0, 1.85), mc)
        drips(P["scoop"], [(-0.2, -0.58, 0.25), (0.2, -0.58, 0.25)], f(0.1), N, fall=0.8)
        C = cactus((1.2, 1.2, 0), 1.25); mouth_go(C["mouth"], f(0.5), f(0.97), rate=5, amt=5)
        drips(C["root"], [(-0.17, -0.45, 1.5), (0.17, -0.45, 1.5)], f(0.48), N, fall=1.0, size=0.1)
        rnd = random.Random(9)
        for i, (sp, a, z) in enumerate(C["spines"]):
            t0 = f(0.64) + int(rnd.uniform(0, 0.28) * N); p0 = tuple(sp.location)
            K(sp, "location", t0, p0, "LINEAR"); K(sp, "location", t0 + 10, (2.2 * math.cos(a), 2.2 * math.sin(a), z + 0.3), "LINEAR"); K(sp, "location", t0 + 20, (2.9 * math.cos(a), 2.9 * math.sin(a), 0.02), "LINEAR")
        for j, fr in enumerate(range(f(0.5), N, 4)): K(C["root"], "rotation_euler", fr, (0, R(3 if j % 2 else -3), 0))
        who("mint", (-2.0, 2.4, 0), 20, 1.0, brow="sad"); who("rock", (0.1, 2.8, 0), 0, 1.0, brow="sad")
        caps3("BUTTER PECAN", "THE SADDEST\nSPEECH EVER", "CRIES ITS GODDAMN\nSPINES OUT", (PECAN, LBLUE, (0.5, 0.85, 0.45)), cuts=(0.2, 0.6))
        cam_key(c, 1, (-0.6, -4.4, 2.4), (-0.6, 0.4, 2.0), lens=28); cam_key(c, f(0.5), (0.0, -5.0, 2.4), (0.0, 0.6, 1.9), lens=27); cam_key(c, N, (0.8, -4.6, 2.2), (0.7, 1.0, 1.9), lens=28)

    elif name == "melt":
        desert(bg=(0.58, 0.2, 0.12), sun=False, sand=(0.8, 0.52, 0.36), cacti=True)
        sn = ball((11, 1, 11), (1.0, 0.75, 0.25), (0, 62, 9), sub=3); K(sn, "location", 1, (0, 62, 11)); K(sn, "location", N, (0, 62, 2.0))
        cs = []
        for i, k in enumerate(("mint", "rock", "pec", "straw", "choc")):
            C = who(k, ((i - 2) * 0.95, 1.0 + abs(i - 2) * 0.12, 0), s=1.15, brow=None)
            for x, a in zip((-1, 1), C["arms"]): a.rotation_euler = (0, R(-x * 62), 0)
            for j, fr in enumerate(range(1, f(0.32), 12)): K(C["body"], "rotation_euler", fr, (0, R(7 if j % 2 else -7), 0))
            K(C["body"], "rotation_euler", f(0.36), (0, 0, 0)); melt(C, f(0.36) + i * 2, f(0.62) + i * 2, flat=0.06, spread=1.9)
            K(C["root"], "location", f(0.62), tuple(C["root"].location)); K(C["root"], "location", f(0.7), (C["root"].location[0], 1.0, -1.2))
        pd = empty("pud", None, (0, 0.9, 0.02)); rnd = random.Random(2)
        cyl(1.0, 0.05, PUD, (0, 0, 0), pd, verts=26)
        for k in range(7): cyl(rnd.uniform(0.25, 0.45), 0.05, PUD, (math.cos(k) * 0.85, math.sin(k) * 0.85, 0), pd, verts=14)
        for k, col in enumerate((MINT, STRAW, VAN, WHITE, CHOC)): cyl(0.16, 0.06, col, (math.cos(k * 1.3) * 0.5, math.sin(k * 1.3) * 0.45, 0), pd, verts=12)
        K(pd, "scale", f(0.36), (0.02, 0.02, 1)); K(pd, "scale", f(0.72), (2.5, 1.7, 1))
        D = dale((1.9, 3.4, 0), 0); K(D["root"], "location", f(0.7), (1.9, 3.4, 0)); walk(D, f(0.7), f(0.8), (1.9, 3.4, 0), (1.0, 2.9, 0), step=4); expr(D, f(0.82), eyes="closed")
        for k in range(5):
            w = text("~", 0.8, WHITE, (-1.2 + k * 0.6, 0.8, 0.5), extrude=0.02); appear_at(w, f(0.78) + k * 3); K(w, "location", f(0.78) + k * 3, (-1.2 + k * 0.6, 0.8, 0.5)); K(w, "location", N, (-1.2 + k * 0.6, 0.8, 1.9))
        caps3("THEY HOLD\nHANDS", "AND MELT INTO ONE\nBIG BROWN PUDDLE", "IT SMELLS\nAMAZING", (WHITE, WAFFLE, GOLD), cuts=(0.33, 0.74))
        cam_key(c, 1, (0.1, -6.6, 1.9), (0, 1.2, 1.7), lens=28); cam_key(c, f(0.55), (0.1, -5.8, 2.6), (0, 1.2, 1.1), lens=27); cam_key(c, N, (0.1, -4.8, 3.2), (0.2, 1.6, 1.1), lens=27)

    elif name == "shipper":
        desert(road=False)
        T = semi((0.3, 16.5, 0), 180); box((2.4, 0.05, 3.2), INK, (0.3, 2.35, 2.6)) ; box((2.6, 0.2, 3.4), WHITE, (0.3, 2.5, 2.6))
        box((2.3, 0.1, 3.1), (0.12, 0.13, 0.17), (0.3, 2.36, 2.6)); text("EMPTY", 0.6, LBLUE, (0.3, 2.28, 3.4))
        drips(None, [(-0.5, 2.2, 1.0), (0.4, 2.2, 1.0), (1.1, 2.2, 1.0)], 1, N, fall=0.9, col=PUD, size=0.1)
        D = dale((0.2, 0, 0), -8); arms(D, 1, l=(0, 10), r=(135, -18)); phone(D["hands"][1], (0, 0, -0.05))
        talk(D, f(0.56), f(0.95)); expr(D, f(0.2), eyes="wide"); expr(D, f(0.55), eyes="normal")
        of = empty("of", None, (40, 0, 0)); box((14, 0.2, 10), (0.55, 0.6, 0.68), (40, 3, 4)); box((14, 10, 0.1), (0.35, 0.35, 0.4), (40, 0, -0.05))
        sign("COLD FREIGHT INC.", (40, 2.8, 5.6), size=(3.8, 0.1, 0.7), color=BLUE, tcol=WHITE, tsize=0.42)
        B = person("ship", shirt=WHITE, skin=(0.95, 0.4, 0.32), hat=None, belly=True, mustache=False, hair=None, tie=RED); B["root"].location = (40, 1.0, 0)
        box((3.4, 1.0, 1.1), (0.4, 0.25, 0.15), (40, -0.2, 0.55)); arms(B, 1, l=(60, 10), r=(140, -18)); phone(B["hands"][1], (0, 0, -0.05)); expr(B, 1, eyes="wide")
        for j, fr in enumerate(range(f(0.18), f(0.5), 4)): expr(B, fr, mouth="huge" if j % 2 == 0 else "flat")
        puff((39.5, 1.0, 2.9), f(0.18), n=6, col=WHITE, size=0.4, rise=0.9, life=24); puff((40.5, 1.0, 2.9), f(0.2), n=6, col=WHITE, size=0.4, rise=0.9, life=24, seed=4)
        caps3("THE SHIPPER\nCALLS", "WHERE THE HELL\nIS MY ICE CREAM?", "IT'S COMPLICATED,\nYOU HEARTLESS PRICK", (WHITE, RED, GOLD), cuts=(0.17, 0.53))
        cam_key(c, 1, (0.2, -5.0, 2.3), (0.2, 0.4, 2.0), lens=28)
        cut(f(0.17), (0.2, -4.8, 2.3), (0.2, 0.4, 2.0), 28, (40, -4.6, 2.3), (40, 1.0, 2.1), 28)
        cut(f(0.53), (40, -3.6, 2.3), (40, 1.0, 2.1), 28, (0.2, -4.4, 2.3), (0.2, 0.4, 2.0), 28); cam_key(c, N, (0.2, -3.6, 2.3), (0.2, 0.2, 2.0), lens=28)

    elif name == "fired":
        desert()
        D = dale((0, 0, 0), 0); D2 = dale((0, 0, 0), 0, skin=(0.95, 0.22, 0.14)); hide_from(D["root"], f(0.24)); appear_at(D2["root"], f(0.24), pop=False)
        expr(D2, f(0.26), eyes="wide"); expr(D2, f(0.8), eyes="closed")
        puff((0, 0, 2.6), f(0.24), n=10, col=(0.9, 0.9, 0.9), size=0.45, rise=1.3, life=30)
        st = sign("FIRED", (0, -0.95, 1.3), size=(1.7, 0.06, 0.75), color=WHITE, tcol=RED, tsize=0.6, rot=(0, R(-12), 0)); appear_at(st, f(0.04)); hide_from(st, f(0.24))
        inv = empty("inv", None, (0, -0.75, 1.0)); box((2.3, 0.06, 6), WHITE, (0, 0, -3), inv)
        text("INVOICE", 0.42, INK, (0, -0.05, -0.35), inv, extrude=0.01); text("ICE CREAM", 0.26, INK, (0, -0.05, -0.8), inv, extrude=0.01); text("40,000 LBS", 0.4, RED, (0, -0.05, -1.2), inv, extrude=0.01)
        K(inv, "location", 1, (0, -0.75, -0.2), "CONSTANT"); K(inv, "location", f(0.44), (0, -0.75, -0.2)); K(inv, "location", f(0.62), (0, -0.75, 1.75))
        arms(D2, f(0.44), l=(0, 10), r=(0, 10)); arms(D2, f(0.6), l=(40, 12), r=(40, 12))
        for k in range(3):
            fl = cream([MINT, STRAW, CHOC][k], (-1.6 + k * 1.6, 2.2, 0), s=0.9); appear_at(fl["root"], f(0.78) + k * 4)
            for x in (-1, 1): box((0.75, 0.06, 0.4), WHITE, (x * 0.75, 0.25, 1.0), fl["root"], rot=(0, R(x * -25), 0))
            cyl(0.35, 0.05, GOLD, (0, 0, 2.2), fl["root"], verts=14); K(fl["root"], "location", f(0.78), (-1.6 + k * 1.6, 2.2, 1.0)); K(fl["root"], "location", N, (-1.6 + k * 1.6, 2.2, 2.6))
        caps3("FIRED.\nSUNBURNED.", "BILLED FOR\n40,000 POUNDS", "A LOT OF FUCKING\nICE CREAM", (RED, WHITE, GOLD), cuts=(0.42, 0.72))
        cam_key(c, 1, (0.2, -4.4, 2.3), (0, 0, 1.9), lens=28); cam_key(c, f(0.42), (0.2, -4.0, 2.3), (0, 0, 1.9), lens=28); cam_key(c, N, (0.2, -5.2, 2.3), (0, 0, 1.9), lens=28)

    elif name == "again":
        desert(road=True)
        T, u, m = reefer_truck((0, 0, 0))
        K(T, "location", 1, (0, 26, 0), "LINEAR"); K(T, "location", f(0.5), (0, 2, 0))
        sg = sign("YUMA\nAGAIN", (3.4, -0.5, 2.7), size=(2.0, 0.12, 1.2), color=GREEN, tcol=WHITE, tsize=0.45); cyl(0.07, 2.0, METAL, (3.4, -0.4, 1.0), verts=6)
        D = person("dale"); D["root"].parent = T; D["root"].location = (0.55, -0.3, 1.35); D["root"].scale = (0.75, 0.75, 0.75)   # behind the windshield
        ws = box((2.3, 0.06, 1.1), (0.62, 0.82, 0.92), (0, -1.36, 2.55), T); 
        hd = empty("hd", T, (0.5, -1.42, 2.5)); ball((0.62, 0.1, 0.7), SKIN, (0, 0, 0), hd, sub=2); box((0.66, 0.12, 0.2), RED, (0, -0.02, 0.32), hd); box((0.3, 0.12, 0.08), BROWN, (0, -0.04, -0.12), hd)
        for x in (-0.12, 0.12): box((0.06, 0.12, 0.09), BLACK, (x, -0.04, 0.06), hd)
        mouth_go(m, f(0.74), f(0.95), rate=3, amt=4)
        K(u, "scale", f(0.62), (1, 1, 1)); K(u, "scale", f(0.72), (1.12, 1.1, 1.15)); K(u, "scale", f(0.78), (1.1, 1.1, 0.85)); K(u, "scale", f(0.9), (1, 1, 1))
        K(hd, "rotation_euler", f(0.78), (0, 0, 0)); K(hd, "rotation_euler", f(0.86), (0, R(-14), 0))
        puff((0, 1.6, 5.4), f(0.75), n=7, gap=3, size=0.9, rise=1.8, life=34, drift=(0.8, 0))
        pf = text("pfft", 0.5, (0.45, 0.6, 0.2), (1.5, 0.6, 5.7), extrude=0.03); appear_at(pf, f(0.78))
        caps3("ONE MORE\nCHANCE", "ANOTHER LOAD.\nTHROUGH YUMA.", "SOUNDS A LITTLE\nGASSY", (WHITE, LBLUE, (0.65, 0.85, 0.35)), cuts=(0.3, 0.64))
        cam_key(c, 1, (2.2, -13.0, 3.0), (0, 4.0, 3.0), lens=28); cam_key(c, f(0.5), (1.6, -11.0, 3.6), (0.2, 1.0, 3.0), lens=28); cam_key(c, f(0.72), (1.0, -7.5, 4.2), (0.2, 2.0, 4.0), lens=28); cam_key(c, N, (1.0, -7.2, 4.2), (0.2, 2.0, 4.0), lens=28)

    h.finalize_caps()
    bpy.context.scene.frame_set(1)
    return N


if __name__ == "__main__":
    k = int(sys.argv[1]); N = int(sys.argv[2]); out = sys.argv[3]
    build(SHOTS[k][1], N)
    from kit import render_frames
    render_frames(out, N)
