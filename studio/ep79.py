"""Episode 79: I Meant to Do This in October (random pick 2026-12-31-D)."""
import sys, random, math
sys.path.insert(0, "/home/claude/deadhead-dale/studio")

S = [l for l in '''Dale's working the counter at a tire shop in Bangor, Maine, the morning after a big snowstorm, and the line's out the door and around the goddamn block.
Every single dumbass in it says the same thing: I meant to do this in October.
The first customer's tires are so bald she's using one as a mirror to put on her lipstick, right there at the counter.
The second customer is a snowman who drove here in a convertible, and nobody in the shop wants to fucking talk about it.
The third guy wants studs, chains and a plow on a Prius, done by lunch, the delusional prick.
The impact gun fires like a machine gun every time anybody says the word estimate, and the whole waiting room hits the deck.
The waiting-room TV only plays the weather channel, and the weather guy keeps leaning out of the screen to say more snow's coming, the smug bastard.
Dale puts a minivan up on the lift, and the lift won't stop, it goes right up through the roof, three hundred feet over Bangor.
The lady's still inside eating Funyuns, and she yells down that she's not coming down till she gets ten percent off, the stubborn old bat.
A bald eagle lands on the hood and asks for a Funyun, and she tells it to buy its own goddamn Funyuns.
Dale climbs the lift in the wind with four tires around his neck, cussing at every single rung.
He changes all four up there in a blizzard, with the eagle holding the lug nuts in its beak, and the dumbass swallows one.
Down below the whole line is chanting his name, and the snowman's crying, which is real bad news for a snowman.
He rides back down and gives her ten percent off, plus the eagle, which won't leave now, so that's her goddamn problem.
By noon the line's gone, and the owner says Dale did more tires in one morning than this whole shit-show did all of November.
Then it snows two more feet overnight, and at seven a.m. Dale unlocks the door and looks out at the lot.'''.split("\n")]

SHOTS = list(enumerate(['line', 'october', 'lipstick', 'snowman', 'prius', 'impact', 'weather', 'lift',
                        'funyuns', 'eagle', 'climb', 'change', 'chant', 'down', 'noon', 'lot']))

SFX = {"line": [(0.05, "crowd", 0.35)],
       "october": [(0.2, "whispers", 0.5)],
       "lipstick": [(0.35, "squeak", 0.35), (0.6, "kiss", 0.5)],
       "snowman": [(0.1, "honk", 0.5), (0.55, "countcrickets", 0.5)],
       "prius": [(0.3, "ratchet", 0.4), (0.85, "trombone", 0.3)],
       "impact": [(0.15, "impactgun", 0.9), (0.5, "thud", 0.5)],
       "weather": [(0.25, "boing", 0.4), (0.5, "intercom", 0.4)],
       "lift": [(0.05, "liftroof", 0.9), (0.45, "crash", 0.4)],
       "funyuns": [(0.05, "highwaywind", 0.3), (0.2, "mintcrunch", 0.5)],
       "eagle": [(0.05, "eaglechip", 0.8), (0.85, "rimshot", 0.3)],
       "climb": [(0.02, "blizzardwind", 0.6), (0.3, "ladderrun", 0.5)],
       "change": [(0.15, "impactgun", 0.5), (0.75, "sackgulp", 0.6)],
       "chant": [(0.05, "dalechant", 0.8), (0.6, "sob", 0.4)],
       "down": [(0.1, "liftroof", 0.4), (0.5, "receipt", 0.5), (0.8, "tada", 0.3)],
       "noon": [(0.05, "clockchime", 0.4), (0.6, "slowclap", 0.5)],
       "lot": [(0.2, "keyjingle", 0.5), (0.5, "snowsteps", 0.5)]}

INK = (0.08, 0.08, 0.1); RED = (0.88, 0.1, 0.08); YEL = (0.98, 0.82, 0.15); ORNG = (0.95, 0.5, 0.1)
CONC = (0.62, 0.62, 0.64); WALLC = (0.78, 0.8, 0.82); RUBBER = (0.1, 0.1, 0.11); SNOW = (0.95, 0.97, 1.0)
BLUE = (0.15, 0.3, 0.7); FUNYUN = (0.95, 0.85, 0.5); EAGLE = (0.32, 0.2, 0.1); BEAK = (0.98, 0.75, 0.1)
VAN = (0.55, 0.6, 0.65); PRIUS = (0.75, 0.85, 0.9); CARROT = (0.98, 0.5, 0.1)


def build(name, N):
    import bpy
    from kit import (reset, person, cam_key, arms, walk, expr, talk, face, hide_from, K, box, ball, cyl, cone, plane, text, empty,
                     R, WHITE, BLACK, SKIN, BROWN, MOUTH, sign, confetti, shake, car)
    from common import tools
    h = tools(N); f = h.f; appear_at = h.appear_at; caps3 = h.caps3; mouth_go = h.mouth_go; facebits = h.facebits
    hop = h.hop; puff = h.puff; sparks = h.sparks; bubble = h.bubble; c = None

    def dale(loc=(0, 0, 0), rot=0):
        D = person("dale"); D["root"].location = loc; face(D, rot)
        box((0.72, 0.05, 0.9), (0.2, 0.25, 0.4), (0, -0.55, 0.3), D["torso"])  # shop apron
        return D

    def cust(k, loc, rot=0, woman=None):
        woman = (k % 2 == 1) if woman is None else woman
        sh = [(0.2, 0.3, 0.6), (0.7, 0.2, 0.3), (0.2, 0.5, 0.3), (0.55, 0.35, 0.2), (0.4, 0.4, 0.45), ORNG][k % 6]
        P = person(f"c{k}", shirt=sh, pants=(0.15, 0.15, 0.2), hat=None, belly=k % 3 == 0, mustache=(not woman) and k % 2 == 0,
                   hair=[(0.85, 0.85, 0.85), (0.9, 0.75, 0.3), BROWN, (0.15, 0.1, 0.05)][k % 4])
        box((0.86, 0.8, 0.22), [RED, BLUE, (0.2, 0.5, 0.3), YEL][k % 4], (0, 0.02, 0.74), P["neck"])  # winter hat
        P["root"].location = loc; face(P, rot); return P

    def tire(loc, s=1.0, parent=None, rot=(0, R(90), 0), bald=False):
        g = empty("tire", parent, loc); g.scale = (s,) * 3; g.rotation_euler = rot
        cyl(0.5, 0.32, (0.75, 0.78, 0.8) if bald else RUBBER, (0, 0, 0), g, verts=16)
        cyl(0.28, 0.34, (0.7, 0.7, 0.72), (0, 0, 0), g, verts=10)
        if not bald:
            for k in range(8): box((0.08, 0.34, 0.08), (0.2, 0.2, 0.22), (math.cos(k * 0.785) * 0.5, math.sin(k * 0.785) * 0.5, 0), g, rot=(0, 0, k * 0.785))
        return g

    def shop(exp=0.6, snow_out=True):
        reset((0.75, 0.82, 0.9)); bpy.context.scene.view_settings.exposure = exp
        plane((80, 80), CONC)
        box((30, 0.4, 8), WALLC, (0, 10, 4)); box((0.4, 30, 8), WALLC, (-10, 0, 4)); box((0.4, 30, 8), WALLC, (10, 0, 4))
        box((30, 30, 0.3), (0.7, 0.72, 0.75), (0, 0, 8))
        for x in (-5, 5): box((5, 0.1, 4.5), (0.55, 0.6, 0.65), (x, 9.75, 2.3))  # bay doors
        for k in range(12):
            for row in range(3): tire((-9.5, -3 + k * 0.7, 0.6 + row * 1.1), 0.9, rot=(0, 0, 0))
        sign("BANGOR TIRE", (0, 9.7, 6.3), size=(5, 0.1, 1.0), color=RED, tcol=WHITE, tsize=0.6)

    def counter(loc=(0, 0, 0)):
        g = empty("counter", None, loc); box((4, 1, 1.1), (0.45, 0.3, 0.2), (0, 0, 0.55), g); box((4.2, 1.1, 0.08), (0.3, 0.3, 0.32), (0, 0, 1.12), g)
        box((0.6, 0.4, 0.5), (0.2, 0.2, 0.22), (1.2, 0.1, 1.4), g)  # register
        return g

    def snowman(loc, s=1.0, rot=0, brow=None):
        g = empty("snowman", None, loc); g.scale = (s,) * 3; g.rotation_euler = (0, 0, R(rot))
        ball((1.1, 1.1, 1.0), SNOW, (0, 0, 0.5), g); ball((0.8, 0.8, 0.75), SNOW, (0, 0, 1.3), g); ball((0.6, 0.6, 0.6), SNOW, (0, 0, 1.9), g)
        cone(0.06, 0.01, 0.35, CARROT, (0, -0.42, 1.9), g, rot=(R(90), 0, 0), verts=6)
        cyl(0.25, 0.4, BLACK, (0, 0, 2.35), g, verts=10); cyl(0.38, 0.04, BLACK, (0, 0, 2.17), g, verts=10)
        box((0.7, 0.62, 0.14), RED, (0, 0, 1.62), g)  # scarf
        m = facebits(g, (0, -0.3, 1.95), s=0.55, brow=brow)
        for z in (1.2, 1.4): ball((0.08, 0.05, 0.08), BLACK, (0, -0.4, z), g)
        return g, m

    def eagle(loc, s=1.0, rot=0, parent=None):
        g = empty("eagle", parent, loc); g.scale = (s,) * 3; g.rotation_euler = (0, 0, R(rot))
        ball((0.6, 0.55, 0.8), EAGLE, (0, 0, 0.45), g)
        hd = empty("eh", g, (0, -0.05, 0.95)); ball((0.45, 0.45, 0.42), WHITE, (0, 0, 0), hd)
        for x in (-0.11, 0.11): box((0.06, 0.04, 0.06), BLACK, (x, -0.2, 0.05), hd)
        for x in (-0.11, 0.11): box((0.12, 0.04, 0.03), BLACK, (x, -0.21, 0.1), hd, rot=(0, R(-20 if x < 0 else 20), 0))
        box((0.12, 0.25, 0.1), BEAK, (0, -0.3, -0.03), hd); jaw = empty("ej", hd, (0, -0.2, -0.08)); box((0.1, 0.2, 0.04), BEAK, (0, -0.1, 0), jaw)
        wings = []
        for x in (-1, 1):
            w = empty("ew", g, (x * 0.3, 0, 0.6)); box((0.9, 0.35, 0.08), EAGLE, (x * 0.45, 0, 0), w); wings.append(w)
        for x in (-0.1, 0.1): box((0.06, 0.06, 0.2), BEAK, (x, 0, 0.05), g)
        return dict(root=g, jaw=jaw, wings=wings)

    def yap(P, f0, f1, rate=4):
        for j, fr in enumerate(range(f0, f1, rate)): K(P["jaw"], "rotation_euler", fr, (R(25 if j % 2 else 0), 0, 0), "CONSTANT")
        K(P["jaw"], "rotation_euler", f1, (0, 0, 0), "CONSTANT")

    def flap(E, f0, f1, rate=4):
        for j, fr in enumerate(range(f0, f1, rate)):
            for k, w in enumerate(E["wings"]): K(w, "rotation_euler", fr, (0, R((30 if j % 2 else -30) * (1 if k else -1)), 0))

    def minivan(loc, parent=None, lady=True):
        g = empty("van", parent, loc)
        box((2.0, 4.4, 1.5), VAN, (0, 0, 1.15), g); box((1.9, 3.2, 0.8), (0.55, 0.75, 0.9), (0, 0.3, 2.1), g); box((2.0, 3.3, 0.15), VAN, (0, 0.3, 2.55), g)
        for x in (-1.0, 1.0):
            for y in (-1.4, 1.4): tire((x, y, 0.45), 0.8, g, bald=True)
        L = None
        if lady:
            L = person("lady", shirt=(0.6, 0.2, 0.5), pants=(0.2, 0.2, 0.25), hat=None, belly=True, mustache=False, hair=(0.85, 0.85, 0.88))
            L["root"].parent = g; L["root"].location = (0.35, -0.6, 0.55); L["root"].scale = (0.8,) * 3
            bag = box((0.35, 0.15, 0.45), YEL, (0, -0.2, 0), L["hands"][1])
        return g, L

    def lift(loc, h_=1.0):
        g = empty("lift", None, loc)
        for x in (-1.5, 1.5): box((0.35, 0.35, 4.0 * h_), (0.9, 0.2, 0.15), (x, 0, 2.0 * h_), g)
        return g

    def outside(exp=0.62):
        reset((0.82, 0.86, 0.92)); bpy.context.scene.view_settings.exposure = exp
        plane((300, 300), SNOW)
        sh = empty("shopx", None, (0, 8, 0)); box((16, 10, 7), (0.7, 0.72, 0.75), (0, 0, 3.5), sh); box((17, 11, 0.4), SNOW, (0, 0, 7.2), sh)
        sign("BANGOR TIRE", (0, -5.1, 5.6), size=(6, 0.1, 1.1), color=RED, tcol=WHITE, tsize=0.7, parent=sh)
        box((2, 0.1, 3), (0.55, 0.75, 0.9), (0, -5.05, 1.5), sh)
        return sh

    def flakes(f0, f1, area, n=80, seed=3, drift=1.5):
        rnd = random.Random(seed)
        for k in range(n):
            x, y, z = rnd.uniform(area[0], area[1]), rnd.uniform(area[2], area[3]), rnd.uniform(area[4], area[5])
            o = box((0.07, 0.07, 0.07), WHITE, (x, y, z)); per = rnd.randint(30, 60); off = rnd.randint(0, per)
            for fr in range(f0 - off, f1, per):
                K(o, "location", max(1, fr), (x, y, z), "LINEAR"); K(o, "location", max(1, fr + per - 1), (x + drift, y, z - 3.5), "LINEAR")

    # ------------------------------------------------------------ shots
    if name == "line":
        sh = outside()
        for k in range(24):
            P = cust(k, (0, 0, 0), 0)
            if k < 8: P["root"].location = (0, 2.2 - k * 1.0, 0)
            else: P["root"].location = (1.2 + (k - 8) * 1.0, 2.2 - 8 * 1.0 + 0.2 * math.sin(k), 0); face(P, 90)
            K(P["root"], "rotation_euler", 1, P["root"].rotation_euler[:])
        for k in range(10): box((0.9, 0.9, 0.6 + (k % 3) * 0.3), SNOW, (-6 + k * 1.3, -8, 0.3))
        flakes(1, N, (-10, 10, -10, 6, 2, 9), n=90)
        caps3("BANGOR,\nMAINE", "THE MORNING AFTER\nA BIG SNOWSTORM", "AROUND THE\nGODDAMN BLOCK", (WHITE, (0.6, 0.85, 1.0), YEL), cuts=(0.25, 0.55))
        cam_key(c, 1, (-9, -12, 8), (2, -2, 1.5), lens=22); cam_key(c, N, (-7, -10, 6), (3, -3, 1.2), lens=24)

    elif name == "october":
        shop(); counter((0, 0, 0)); D = dale((0, 0.9, 0), 0)
        lines_ = []
        for k in range(6):
            P = cust(k, (-0.3 + (k % 2) * 0.6, -1.6 - k * 1.3, 0), 180)
        for k in range(4):
            b = bubble("I MEANT TO DO\nTHIS IN OCTOBER", (-1.6 + (k % 2) * 3.0, -2.0 - k * 1.5, 3.0 + (k % 2) * 0.3), col=INK, w=1.9, h=0.6, ts=0.2, rot=60)
            appear_at(b, f(0.12 + k * 0.15))
        expr(D, f(0.7), eyes="closed")
        caps3("EVERY SINGLE\nDUMBASS", "SAYS THE\nSAME THING", "I MEANT TO DO\nTHIS IN OCTOBER", (WHITE, YEL, RED), cuts=(0.2, 0.4))
        cam_key(c, 1, (6.5, -6.5, 4.2), (-0.3, -2.5, 2.2), lens=22); cam_key(c, N, (6.0, -6.0, 4.0), (-0.3, -3.0, 2.2), lens=22)

    elif name == "lipstick":
        shop(); counter((0, 0, 0)); D = dale((0, 0.9, 0), 0)
        L = cust(1, (0.2, -1.2, 0), 180, woman=True)
        t = tire((0, 0, 0), 1.0, bald=True, rot=(R(90), 0, 0)); t.parent = L["hands"][0]; t.location = (0.3, -0.4, -0.2)
        arms(L, 1, l=(90, -20), r=(70, 20))
        lp = box((0.06, 0.06, 0.2), RED, (0, -0.1, 0), L["hands"][1])
        lips = box((0.22, 0.04, 0.08), RED, (0, -0.41, 0.07), L["neck"]); appear_at(lips, f(0.55))
        gl = sparks(f(0.2), f(0.2) + 30, (0.6, -1.9, 2.0), n=14, color=WHITE, spread=1.0)
        tx = text("BALD", 0.35, WHITE, (0.3, -2.2, 3.0), rot=(R(90), 0, R(-70)), extrude=0.02); appear_at(tx, f(0.15))
        caps3("TIRES SO\nBALD", "SHE USES ONE\nAS A MIRROR", "FOR HER\nLIPSTICK", (WHITE, (0.75, 0.8, 0.85), RED), cuts=(0.25, 0.5))
        cam_key(c, 1, (-3.6, -0.2, 2.6), (0.3, -1.0, 2.0), lens=28); cam_key(c, N, (-3.0, -0.4, 2.6), (0.3, -1.0, 2.2), lens=30)

    elif name == "snowman":
        shop(); counter((0, 0, 0)); D = dale((0, 0.9, 0), 0)
        cv = empty("conv", None, (0, 0, 0)); box((2.0, 4.0, 0.9), RED, (0, 0, 0.75), cv); box((1.9, 0.1, 0.5), (0.6, 0.8, 0.95), (0, -0.8, 1.45), cv, rot=(R(-20), 0, 0))
        for x in (-1.0, 1.0):
            for y in (-1.3, 1.3): tire((x, y, 0.45), 0.8, cv)
        sm, smm = snowman((0, 0.4, 0.4), 0.75, 180); sm.parent = cv
        K(cv, "location", 1, (3.5, -9, 0)); K(cv, "location", f(0.25), (3.5, -3.0, 0))
        others = []
        for k in range(5):
            P = cust(k + 2, (-3.2 + k * 0.7, -2.5 - (k % 2) * 0.8, 0), 0); face(P, 0); face(P, 0, f(0.3)); face(P, 180, f(0.35))
        nt = text("NOPE.", 0.45, WHITE, (-2.0, -2.0, 3.0), extrude=0.02); appear_at(nt, f(0.55))
        caps3("A SNOWMAN", "DROVE HERE IN\nA CONVERTIBLE", "NOBODY WANTS TO\nFUCKING TALK ABOUT IT", (WHITE, RED, YEL), cuts=(0.15, 0.45))
        cam_key(c, 1, (-3.8, 3.2, 4.2), (2.0, -4, 1.3), lens=22); cam_key(c, N, (-3.5, 2.8, 3.9), (1.8, -3.5, 1.3), lens=22)

    elif name == "prius":
        shop()
        pr = empty("prius", None, (1.0, 2, 0)); box((1.7, 3.4, 0.8), PRIUS, (0, 0, 0.75), pr); box((1.6, 1.8, 0.55), (0.55, 0.75, 0.9), (0, 0.2, 1.4), pr, rot=(R(-8), 0, 0))
        for x in (-0.85, 0.85):
            for y in (-1.1, 1.1):
                t = tire((x, y, 0.4), 0.75, pr)
                sp = empty("studs", t, (0, 0, 0)); [box((0.06, 0.06, 0.1), (0.85, 0.85, 0.9), (math.cos(j * 0.52) * 0.52, math.sin(j * 0.52) * 0.52, 0.17), sp) for j in range(12)]
                appear_at(sp, f(0.2))
                ch = box((0.1, 0.34, 1.0), (0.6, 0.6, 0.62), (x * 1.0, y, 0.4), pr); appear_at(ch, f(0.3))
        pl = empty("plow", pr, (0, -2.2, 0.5)); box((2.6, 0.2, 0.9), YEL, (0, 0, 0), pl, rot=(R(-15), 0, R(0))); appear_at(pl, f(0.42))
        G = cust(0, (-1.5, 0.5, 0), -60); talk(G, f(0.05), f(0.6)); arms(G, f(0.3), r=(80, 20))
        lt = text("BY LUNCH", 0.45, YEL, (-1.0, 0.5, 3.4), extrude=0.03); appear_at(lt, f(0.55))
        caps3("STUDS, CHAINS\nAND A PLOW", "ON A PRIUS,\nDONE BY LUNCH", "THE DELUSIONAL\nPRICK", (WHITE, YEL, RED), cuts=(0.4, 0.65))
        cam_key(c, 1, (-2.5, -6.5, 3.2), (0.2, 1.2, 1.2), lens=26); cam_key(c, N, (-1.5, -5.6, 3.0), (0.2, 1.2, 1.4), lens=26)

    elif name == "impact":
        shop()
        for k in range(6): box((0.9, 0.9, 0.5), (0.35, 0.35, 0.5), (-4 + k * 1.0, 3.0, 0.25))
        sign("WAITING ROOM", (-1.5, 4.2, 3.0), size=(2.6, 0.08, 0.5), color=BLUE, tcol=WHITE, tsize=0.26)
        G = cust(3, (2.5, 0.5, 0), -60); talk(G, f(0.05), f(0.15))
        eb = bubble("CAN I GET\nAN ESTIMATE?", (2.9, 0.2, 3.0), col=INK, w=1.6, h=0.55, ts=0.15); appear_at(eb, f(0.04)); hide_from(eb, f(0.3))
        D = dale((4.2, 1.4, 0), -60); gun = empty("gun", D["hands"][1], (0, -0.2, 0)); box((0.2, 0.55, 0.25), (0.15, 0.4, 0.8), (0, 0, 0), gun); box((0.08, 0.3, 0.08), (0.5, 0.5, 0.55), (0, -0.4, 0), gun)
        arms(D, 1, r=(80, 0))
        for k in range(8): fl = text("RAT", 0.22, YEL, (3.3 - k * 0.2, 0.2, 2.2 + (k % 2) * 0.3), extrude=0.01); appear_at(fl, f(0.16 + k * 0.03)); hide_from(fl, f(0.42))
        for k in range(6):
            P = cust(k, (-4 + k * 1.0, 3.0, 0.2), 180)
            K(P["root"], "location", f(0.2 + k * 0.02), (-4 + k * 1.0, 3.0, 0.2)); K(P["root"], "location", f(0.3 + k * 0.02), (-4 + k * 1.0, 1.9, 0.3))
            K(P["root"], "rotation_euler", f(0.2 + k * 0.02), (0, 0, R(180))); K(P["root"], "rotation_euler", f(0.3 + k * 0.02), (R(-90), 0, R(180)))
        caps3("THE IMPACT GUN\nFIRES LIKE A MACHINE GUN", "THE WORD\nESTIMATE", "THE WHOLE WAITING\nROOM HITS THE DECK", (WHITE, YEL, RED), cuts=(0.3, 0.5))
        cam_key(c, 1, (3.0, -6.5, 3.6), (0.5, 2.0, 1.2), lens=22)
        for j, fr in enumerate(range(f(0.15), f(0.42), 2)): cam_key(c, fr, (3.0 + (0.08 if j % 2 else -0.08), -6.5, 3.6 + (0.06 if j % 3 else -0.06)), (0.5, 2.0, 1.2), lens=22, kind="CONSTANT")
        cam_key(c, f(0.43), (3.0, -6.5, 3.6), (0.5, 2.0, 1.2), lens=22); cam_key(c, N, (2.2, -6.0, 3.4), (-0.5, 2.2, 1.0), lens=22)

    elif name == "weather":
        shop()
        tv = empty("tv", None, (0, 4, 2.6)); box((2.6, 0.4, 1.6), (0.12, 0.12, 0.14), (0, 0, 0), tv); box((2.4, 0.05, 1.4), (0.35, 0.55, 0.9), (0, -0.21, 0), tv)
        text("WEATHER", 0.18, WHITE, (-0.8, -0.24, 0.55), tv, extrude=0.005)
        for k in range(4): ball((0.25, 0.1, 0.15), WHITE, (-0.5 + k * 0.35, -0.24, 0.1), tv)
        W = person("wx", shirt=(0.2, 0.2, 0.3), pants=(0.2, 0.2, 0.3), hat=None, belly=False, mustache=False, hair=(0.15, 0.1, 0.05), tie=RED)
        W["root"].scale = (0.55,) * 3
        K(W["root"], "location", 1, (0.3, 4.2, 1.6)); K(W["root"], "location", f(0.22), (0.3, 4.2, 1.6)); K(W["root"], "location", f(0.32), (0.3, 3.0, 1.9))
        K(W["root"], "rotation_euler", f(0.22), (0, 0, 0)); K(W["root"], "rotation_euler", f(0.32), (R(-35), 0, 0))
        talk(W, f(0.35), f(0.8)); expr(W, f(0.35), eyes="closed")
        b = bubble("MORE SNOW'S\nCOMING.", (1.6, 2.6, 3.9), col=INK, w=1.5, h=0.55, ts=0.17); appear_at(b, f(0.4))
        for k in range(4):
            P = cust(k, (-1.8 + k * 1.2, 0.5, 0), 180 + 0); face(P, 180)
        caps3("THE WAITING-ROOM TV\nONLY PLAYS WEATHER", "LEANING OUT\nOF THE SCREEN", "THE SMUG\nBASTARD", (WHITE, (0.5, 0.8, 1.0), RED), cuts=(0.3, 0.6))
        cam_key(c, 1, (1.5, -3.5, 4.0), (0.2, 4, 2.6), lens=26); cam_key(c, N, (1.0, -2.2, 3.9), (0.3, 3.5, 2.8), lens=28)

    elif name == "lift":
        # inside the bay, then cut outside: the van bursts through the roof and keeps going
        fc = f(0.45)
        shop(); L = lift((0, 3, 0)); D = dale((2.6, 1.0, 0), -70); arms(D, f(0.05), r=(80, 0))
        van, lady = minivan((0, 0, 0)); van.location = (0, 3, 0.3); K(van, "location", f(0.05), (0, 3, 0.3)); K(van, "location", fc, (0, 3, 9.0))
        expr(D, f(0.2), eyes="wide", mouth="open")
        sh = empty("world2", None, (200, 0, 0))
        plane((300, 300), SNOW, parent=sh)
        bl = empty("bldg", sh, (0, 8, 0)); box((16, 10, 7), (0.7, 0.72, 0.75), (0, 0, 3.5), bl); box((17, 11, 0.4), SNOW, (0, 0, 7.2), bl)
        rnd = random.Random(2)
        for k in range(30): box((rnd.uniform(3, 7), rnd.uniform(3, 7), rnd.uniform(3, 9)), rnd.choice([(0.6, 0.5, 0.45), (0.55, 0.55, 0.6), (0.7, 0.6, 0.5)]), (rnd.uniform(-60, 60), rnd.uniform(25, 90), 0), sh)
        cyl(0.4, 100, (0.9, 0.2, 0.15), (-1.5, 8, 50), sh, verts=8); cyl(0.4, 100, (0.9, 0.2, 0.15), (1.5, 8, 50), sh, verts=8)
        van2, l2 = minivan((0, 0, 0), lady=False); van2.parent = sh
        K(van2, "location", fc, (0, 8, 8), "LINEAR"); K(van2, "location", N, (0, 8, 90), "LINEAR")
        for k in range(14): d = box((0.5, 0.5, 0.2), (0.4, 0.3, 0.25), (0, 0, 0)); d.parent = sh; K(d, "location", fc, (rnd.uniform(-2, 2), 8 + rnd.uniform(-2, 2), 7.5)); K(d, "location", fc + 40, (rnd.uniform(-8, 8), 8 + rnd.uniform(-6, 6), 0.2))
        appear_at(sh, fc, pop=False)
        ft = text("300 FT", 0.8, YEL, (2.8, 6, 76), sh, extrude=0.04); appear_at(ft, f(0.8))
        caps3("A MINIVAN\nUP ON THE LIFT", "THE LIFT\nWON'T STOP", "300 FEET\nOVER BANGOR", (WHITE, RED, YEL), cuts=(0.2, 0.45))
        cam_key(c, 1, (3, -7, 3.0), (0, 3, 2.5), lens=24); cam_key(c, fc - 1, (3, -6.5, 3.0), (0, 3, 6.5), lens=24, kind="CONSTANT")
        for fr in list(range(fc, N, 3)) + [N]:
            t = (fr - fc) / max(1, N - fc); z = 8 + 82 * t
            cam_key(c, fr, (200 + 5, -4, z - 2.5), (200, 8, z + 0.3), lens=24)

    elif name == "funyuns":
        reset((0.75, 0.82, 0.9)); bpy.context.scene.view_settings.exposure = 0.6
        plane((400, 400), SNOW, (0, 0, -300))
        for k in range(40): rnd = random.Random(k); box((rnd.uniform(4, 9),) * 2 + (rnd.uniform(4, 12),), (0.6, 0.55, 0.55), (rnd.uniform(-80, 80), rnd.uniform(-10, 120), -300))
        for x in (-1.5, 1.5): cyl(0.35, 20, (0.9, 0.2, 0.15), (x, 0, -10), verts=8)
        van, lady = minivan((0, 0, 0)); expr(lady, 1, eyes="normal")
        for j, fr in enumerate(range(f(0.1), f(0.4), 6)): arms(lady, fr, r=(120 if j % 2 else 60, 10))
        talk(lady, f(0.45), f(0.85))
        b = bubble("NOT COMING DOWN\nTILL I GET\n10% OFF!", (1.3, -1.8, 3.15), col=RED, w=1.8, h=0.9, ts=0.17); appear_at(b, f(0.45))
        fy = text("FUNYUNS", 0.25, YEL, (0.9, -1.0, 2.0), extrude=0.02); appear_at(fy, f(0.08))
        caps3("STILL INSIDE\nEATING FUNYUNS", "TEN PERCENT\nOFF", "THE STUBBORN\nOLD BAT", (YEL, WHITE, RED), cuts=(0.35, 0.65))
        cam_key(c, 1, (3.5, -6.5, 4.5), (0.3, -0.4, 1.8), lens=26); cam_key(c, N, (2.6, -5.0, 3.5), (0.4, -0.6, 2.0), lens=28)

    elif name == "eagle":
        reset((0.75, 0.82, 0.9)); bpy.context.scene.view_settings.exposure = 0.6
        for x in (-1.5, 1.5): cyl(0.35, 20, (0.9, 0.2, 0.15), (x, 0, -10), verts=8)
        van, lady = minivan((0, 0, 0))
        E = eagle((0, 0, 0), 0.9, 180 + 0)
        K(E["root"], "location", 1, (-4, -6, 6)); K(E["root"], "location", f(0.15), (0, -1.9, 1.95)); K(E["root"], "rotation_euler", 1, (0, 0, R(0)))
        flap(E, 1, f(0.16)); yap(E, f(0.2), f(0.45))
        eb = bubble("CAN I GET\nA FUNYUN?", (-0.45, -2.9, 3.2), col=INK, w=1.3, h=0.55, ts=0.16); appear_at(eb, f(0.22)); hide_from(eb, f(0.5))
        talk(lady, f(0.55), f(0.9))
        lb = bubble("BUY YOUR OWN\nGODDAMN FUNYUNS.", (0.45, -2.7, 3.2), col=RED, w=1.8, h=0.6, ts=0.15); appear_at(lb, f(0.55))
        caps3("A BALD EAGLE\nLANDS ON THE HOOD", "ASKS FOR\nA FUNYUN", "BUY YOUR OWN\nGODDAMN FUNYUNS", (WHITE, YEL, RED), cuts=(0.2, 0.5))
        cam_key(c, 1, (1.5, -7.5, 3.6), (0, -1.2, 2.0), lens=26); cam_key(c, N, (1.0, -6.2, 3.2), (0, -1.2, 2.1), lens=28)

    elif name == "climb":
        reset((0.7, 0.75, 0.82)); bpy.context.scene.view_settings.exposure = 0.58
        post = empty("post", None, (0, 0, 0)); box((0.5, 0.5, 60), (0.9, 0.2, 0.15), (0, 0, 0), post)
        for k in range(60): box((0.9, 0.12, 0.08), (0.5, 0.5, 0.55), (0, -0.3, -28 + k * 1.0), post)
        D = dale((0, -0.6, 0), 180)
        for k in range(4): tire((0, 0, 0), 0.9, D["neck"], rot=(0, 0, 0)).location = (0, 0, 0.1 - k * 0.12)
        for j, fr in enumerate(range(1, N, 8)):
            K(D["root"], "location", fr, (0, -0.6, -2 + j * 0.35)); arms(D, fr, l=(170 if j % 2 else 140, 0), r=(140 if j % 2 else 170, 0))
        for k, sym in enumerate(["#@$%!", "&%#!", "SHIT", "#$@&!"]):
            t = text(sym, 0.35, RED, (0.9 - (k % 2) * 1.8, -1.2, 1.5 + k * 0.6), extrude=0.02); appear_at(t, f(0.2 + k * 0.17))
        flakes(1, N, (-6, 6, -4, 4, -2, 8), n=100, drift=4)
        caps3("DALE CLIMBS\nTHE LIFT", "FOUR TIRES\nAROUND HIS NECK", "CUSSING AT EVERY\nSINGLE RUNG", (WHITE, YEL, RED), cuts=(0.25, 0.55))
        for fr in list(range(1, N, 4)) + [N]:
            z = -2 + 0.35 * (fr - 1) / 8
            cam_key(c, fr, (2.2, -6.0, z + 2.6), (0, 0, z + 1.8), lens=26)

    elif name == "change":
        reset((0.7, 0.75, 0.82)); bpy.context.scene.view_settings.exposure = 0.58
        for x in (-1.5, 1.5): cyl(0.35, 20, (0.9, 0.2, 0.15), (x, 0, -10), verts=8)
        van, lady = minivan((0, 0, 0))
        D = dale((-1.8, -1.3, 0.1), -90); arms(D, 1, r=(80, 0)); arms(D, f(0.2), r=(70, 0))
        E = eagle((-2.0, -2.3, 0.2), 0.8, 20)
        for k in range(4):
            nut = box((0.08, 0.08, 0.06), (0.8, 0.8, 0.85), (0, -0.35 - k * 0.03, -0.08), E["jaw"])
            if k == 0:
                K(nut, "location", f(0.65), (0, -0.35, -0.08)); K(nut, "location", f(0.72), (0, 0.1, -0.2)); hide_from(nut, f(0.73))
        gp = text("GULP.", 0.35, YEL, (-2.6, -2.8, 2.0), extrude=0.02); appear_at(gp, f(0.74))
        t = tire((-1.0, -1.4, 1.0), 0.8, rot=(0, R(90), 0))
        K(t, "location", f(0.15), (-1.0, -1.4, 1.0)); K(t, "location", f(0.35), (-1.0, -1.4, 0.75))
        flakes(1, N, (-6, 6, -5, 4, -1, 7), n=120, drift=5)
        caps3("CHANGES ALL FOUR\nIN A BLIZZARD", "THE EAGLE HOLDS\nTHE LUG NUTS", "THE DUMBASS\nSWALLOWS ONE", (WHITE, YEL, RED), cuts=(0.3, 0.6))
        cam_key(c, 1, (-5.5, -6.5, 3.2), (-1.5, -1.2, 1.2), lens=26); cam_key(c, N, (-4.6, -5.5, 2.8), (-1.6, -1.6, 1.2), lens=28)

    elif name == "chant":
        sh = outside()
        for x in (-1.5, 1.5): cyl(0.35, 100, (0.9, 0.2, 0.15), (x, 8, 50), verts=8)
        for k in range(20):
            P = cust(k, (-6 + (k % 10) * 1.3, -6 - (k // 10) * 1.4, 0), 180 + (k % 3 - 1) * 10)
            arms(P, f(0.05), l=(170, 15), r=(170, 15)); hop(P["root"], f(0.05), f(0.55), h=0.25, rate=6, phase=k % 3)
        for k in range(3):
            t = text("DALE!", 0.5, YEL, (-3 + k * 3, -8.5, 3.6 + (k % 2) * 0.4), rot=(R(90), 0, R(180)), extrude=0.03); appear_at(t, f(0.08 + k * 0.1))
        sm, smm = snowman((3.5, -9.5, 0), 1.0, 0, brow="sad"); mouth_go(smm, f(0.6), N, rate=6)
        for j in range(3):
            tr = box((0.09, 0.09, 0.14), (0.4, 0.7, 1.0), (0, 0, 0))
            for fr in range(f(0.6) + j * 5, N, 15):
                K(tr, "location", fr, (3.5 + (0.12 if j % 2 else -0.12), -9.92, 2.0), "LINEAR"); K(tr, "location", fr + 14, (3.5 + (0.2 if j % 2 else -0.2), -10.1, 1.0), "LINEAR")
        K(sm, "scale", f(0.6), (1.0, 1.0, 1.0)); K(sm, "scale", N, (1.0, 1.0, 0.85))
        caps3("THE WHOLE LINE IS\nCHANTING HIS NAME", "THE SNOWMAN'S\nCRYING", "REAL BAD NEWS\nFOR A SNOWMAN", (YEL, WHITE, (0.5, 0.8, 1.0)), cuts=(0.5, 0.75))
        cam_key(c, 1, (0, -17, 3.5), (0, -6, 3.5), lens=22); cam_key(c, f(0.5), (0, -18, 3.5), (0, -6, 4.5), lens=22)
        cam_key(c, f(0.58), (2.2, -14.5, 2.4), (3.5, -9.5, 1.8), lens=28); cam_key(c, N, (2.5, -13.5, 2.3), (3.5, -9.5, 1.8), lens=30)

    elif name == "down":
        shop(); lift((0, 3, 0)); van, lady = minivan((0, 3, 0.3))
        K(van, "location", 1, (0, 3, 6)); K(van, "location", f(0.25), (0, 3, 0.3))
        E = eagle((0, 0, 0), 0.6, 180); E["root"].parent = lady["neck"]; E["root"].location = (0.0, 0.1, 0.75)
        D = dale((2.6, 1.0, 0), -60)
        rc = bubble("-10%", (2.6, 0.6, 3.3), col=(0.2, 0.6, 0.2), w=0.9, h=0.45, ts=0.28); appear_at(rc, f(0.45))
        pe = text("PLUS\nTHE EAGLE", 0.3, YEL, (-1.6, 1.5, 3.6), extrude=0.02); appear_at(pe, f(0.6))
        caps3("RIDES BACK\nDOWN", "TEN PERCENT OFF,\nPLUS THE EAGLE", "HER GODDAMN\nPROBLEM", (WHITE, YEL, RED), cuts=(0.25, 0.6))
        cam_key(c, 1, (3.5, -6.5, 3.6), (0.5, 2.5, 2.4), lens=24); cam_key(c, N, (3.0, -5.2, 3.2), (0.5, 2.5, 2.2), lens=26)

    elif name == "noon":
        shop(); counter((0, 0, 0)); D = dale((0, 0.9, 0), 0)
        O = person("owner", shirt=(0.3, 0.3, 0.35), pants=(0.2, 0.2, 0.22), hat="hardhat", belly=True, mustache=True, hair=(0.6, 0.6, 0.6))
        O["root"].location = (1.8, 0.6, 0); face(O, -50); talk(O, f(0.2), f(0.8))
        ck = text("12:00", 0.5, RED, (0, 9.6, 5.0), extrude=0.03)
        b = bubble("MORE TIRES THAN THIS\nWHOLE SHIT-SHOW DID\nALL OF NOVEMBER", (0.6, -0.8, 3.3), col=INK, w=2.5, h=0.85, ts=0.15); appear_at(b, f(0.3))
        caps3("BY NOON THE\nLINE'S GONE", "MORE TIRES IN\nONE MORNING", "THAN ALL\nOF NOVEMBER", (WHITE, YEL, RED), cuts=(0.3, 0.6))
        cam_key(c, 1, (0, -6.5, 3.0), (0.5, 0.5, 2.2), lens=26); cam_key(c, N, (0.2, -5.5, 2.9), (0.6, 0.5, 2.4), lens=28)

    elif name == "lot":
        sh = outside(exp=0.66)
        box((40, 20, 2.0), SNOW, (0, -12, 1.0))
        for k in range(6): box((2.0, 4.0, 1.5), SNOW, (-8 + k * 3.2, -8, 2.2))
        for k in range(5):
            P = cust(k, (-3.5 + k * 1.3, -13, 1.9), 0); face(P, 0)
            K(P["root"], "location", 1, (-3.5 + k * 1.3, -20, 1.9)); K(P["root"], "location", f(0.6), (-3.5 + k * 1.3, -13, 1.9))
        D = dale((0, 2.8, 0), 0)
        dr = empty("door", None, (-1.0, 2.95, 0)); box((2.0, 0.1, 3.0), (0.55, 0.75, 0.9), (1.0, 0, 1.5), dr)
        K(dr, "rotation_euler", f(0.25), (0, 0, 0)); K(dr, "rotation_euler", f(0.35), (0, 0, R(-100)))
        K(D["root"], "location", f(0.35), (0, 2.8, 0)); K(D["root"], "location", f(0.5), (0, 1.8, 0)); expr(D, f(0.55), eyes="wide")
        sv = text("+2 FEET", 0.6, WHITE, (3, -6, 5), extrude=0.03); appear_at(sv, f(0.05))
        flakes(1, N, (-10, 10, -14, 4, 2, 9), n=90)
        caps3("TWO MORE FEET\nOVERNIGHT", "7 A.M.", "DALE UNLOCKS\nTHE DOOR", (WHITE, YEL, (0.5, 0.8, 1.0)), cuts=(0.25, 0.45))
        cam_key(c, 1, (3.0, -7.0, 3.4), (0, 2.5, 2.2), lens=24); cam_key(c, f(0.5), (2.6, -6.0, 3.4), (0, 2.0, 2.2), lens=24)
        cam_key(c, f(0.6), (2.6, -6.0, 3.4), (0, 2.0, 2.2), lens=24, kind="CONSTANT"); cam_key(c, f(0.61), (2.5, 2.4, 5.5), (0, -10, 1.6), lens=22); cam_key(c, N, (2.3, 2.2, 5.3), (0, -11, 1.8), lens=22)

    h.finalize_caps()
    bpy.context.scene.frame_set(1)
    return N


if __name__ == "__main__":
    k = int(sys.argv[1]); N = int(sys.argv[2]); out = sys.argv[3]
    build(SHOTS[k][1], N)
    from kit import render_frames
    render_frames(out, N)
