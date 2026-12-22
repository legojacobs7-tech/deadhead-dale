"""Episode 63: Chili Cook-Off (random pick 2026-12-20-A)."""
import sys, random, math
sys.path.insert(0, "/home/claude/deadhead-dale/studio")

S = [l for l in '''Dale's at the fire hall in Roanoke, Virginia, for the chili cook-off, with one crockpot and a whole lot of goddamn confidence.
The champ is a rattlesnake in a chef's hat, nine years running, and his chili is so hot the crockpot is screaming.
He's got a banner, a trophy case and a fan club of moths, the smug scaly bastard.
Dale's chili is mostly ketchup, and it knows it. It keeps whispering, Dale, I'm not ready, you dumbass.
Round one. The head judge is a fire hydrant. He tastes the snake's chili and sprays water out of every hole he's got.
He tastes Dale's and says, this is spaghetti sauce, you lying sack of shit.
Round two is the spice round. The snake drops in one pepper, and the fire alarm goes off for real.
The whole fire department suits up, hoses down the snake's pot, then sits down and eats it anyway, the hungry idiots.
Dale panics and dumps in every spice on the table, and his crockpot blasts straight up through the roof like a goddamn rocket.
It lands in a cow pasture two counties over, and forty cows take one sip and start line dancing, which cows should not fucking do.
One cow carries the pot all the way back on her head and sets it on the judges' table, because she's a real one.
Final round. The hydrant tastes Dale's chili. The hydrant goes quiet. The hydrant starts to cry.
He says it tastes like his mother's kitchen. Dale says, hydrants don't have mothers. The hydrant says, shut the hell up and let me have this.
Dale wins, and the snake throws his chef's hat on the floor and slithers out the back like a sore-loser little prick.
The trophy is a golden ladle, and Dale's chili climbs out of the pot and holds it over its head like it did all the fucking work.
That night, Dale eats three bowls of victory, and his stomach sounds like a fire truck backing up.
Next fall, he dusts off the crockpot, buys one bottle of ketchup, and signs up to defend his title.'''.split("\n")]

SHOTS = list(enumerate(['hall', 'champ', 'banner', 'ketchup', 'hydrant', 'spaghetti', 'pepper', 'firemen', 'rocket', 'cows', 'cowcarry',
                        'final', 'mother', 'sore', 'ladle', 'stomach', 'nextfall']))

SFX = {"hall": [(0.8, "party", 0.4)],
       "champ": [(0.1, "cathiss", 0.6), (0.45, "potscream", 1.0)],
       "banner": [(0.55, "applause", 0.4)],
       "ketchup": [(0.4, "whispers", 0.6)],
       "hydrant": [(0.25, "slurpgag", 0.5), (0.55, "hydrantspray", 1.0)],
       "spaghetti": [(0.2, "spit", 0.6), (0.85, "scratch", 0.4)],
       "pepper": [(0.3, "splat", 0.5), (0.5, "siren", 0.6)],
       "firemen": [(0.2, "hydrantspray", 0.7), (0.65, "eatfrenzy", 0.7)],
       "rocket": [(0.45, "rocketroof", 1.0)],
       "cows": [(0.05, "thud", 0.7), (0.35, "linedance", 1.0)],
       "cowcarry": [(0.15, "moo", 0.8), (0.45, "hooves", 0.6)],
       "final": [(0.7, "sob", 0.5)],
       "mother": [(0.93, "rimshot", 0.3)],
       "sore": [(0.35, "slide", 0.4), (0.88, "slam", 0.8)],
       "ladle": [(0.1, "tada", 0.5), (0.6, "applause", 0.5)],
       "stomach": [(0.45, "firetruckbelly", 1.0)],
       "nextfall": [(0.4, "squeak", 0.4), (0.7, "marker", 0.6)]}
SFX = {k: [x for x in v if x[2] > 0] for k, v in SFX.items()}

INK = (0.08, 0.08, 0.1); GOLD = (0.95, 0.75, 0.15); RED = (0.85, 0.12, 0.1); YEL = (0.98, 0.82, 0.15); GREEN = (0.25, 0.6, 0.3); LBLUE = (0.5, 0.78, 1.0)
WALL = (0.8, 0.25, 0.2); FLOOR = (0.6, 0.6, 0.62); CLOTH = (0.95, 0.95, 0.92); CHECK = (0.85, 0.2, 0.2); CHILI = (0.55, 0.14, 0.06); KETCH = (0.9, 0.1, 0.06)
SNAKE = (0.62, 0.52, 0.3); SNAKED = (0.36, 0.28, 0.15); HYD = (0.88, 0.12, 0.08); POT = (0.25, 0.25, 0.28); POT2 = (0.75, 0.55, 0.3); METAL = (0.74, 0.76, 0.8)
GRASS = (0.42, 0.68, 0.3); SKY = (0.5, 0.76, 0.98); MOTH = (0.62, 0.58, 0.5); WATER = (0.45, 0.75, 1.0); TAN = (0.8, 0.68, 0.4); PINK = (0.98, 0.65, 0.7)
NIGHT = (0.1, 0.12, 0.25); WOOD = (0.62, 0.42, 0.24)


def build(name, N):
    import bpy
    from common import tools
    from kit import (reset, person, cam_key, arms, walk, expr, talk, face, hide_from, K, box, ball, cyl, cone, plane, text, empty,
                     R, WHITE, BLACK, SKIN, BROWN, MOUTH, sign, confetti)
    h = tools(N); f = h.f; appear_at = h.appear_at; caps3 = h.caps3; cut = h.cut; mouth_go = h.mouth_go
    facebits = h.facebits; hop = h.hop; puff = h.puff; sparks = h.sparks; drips = h.drips; bubble = h.bubble; c = None

    # ------------------------------------------------------------ props
    def crock(loc, col=POT, fc=False, parent=None, s=1.0, chili=CHILI, lid=False, brow=None):
        g = empty("crock", parent, loc); g.scale = (s,) * 3
        cyl(0.48, 0.62, col, (0, 0, 0.31), g, verts=16); cyl(0.5, 0.06, INK, (0, 0, 0.02), g, verts=16); cyl(0.42, 0.02, chili, (0, 0, 0.6), g, verts=16)
        for x in (-0.55, 0.55): box((0.14, 0.12, 0.06), INK, (x, 0, 0.5), g)
        L = None
        if lid: L = empty("lid", g, (0, 0, 0.62)); ball((0.48, 0.48, 0.14), (0.8, 0.88, 0.95), (0, 0, 0.02), L); ball((0.08,) * 3, INK, (0, 0, 0.12), L)
        m = facebits(g, (0, -0.47, 0.32), s=0.75, brow=brow) if fc else None
        return dict(root=g, mouth=m, lid=L)

    def snake(loc, rot=0, s=1.0, hat=True):
        g = empty("snake", None, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s,) * 3
        for k in range(22):
            a = k * 0.55; r = 0.75 - k * 0.018; ball((0.36,) * 3, SNAKE if k % 3 else SNAKED, (r * math.cos(a), r * math.sin(a), 0.16 + k * 0.03), g)
        nk = empty("sneck", g, (0, 0, 0.8)); [ball((0.44,) * 3, SNAKE if k % 2 else SNAKED, (0, -0.05 * k, 0.25 * k), nk) for k in range(6)]
        hd = empty("shead", nk, (0, -0.3, 1.55)); ball((0.55, 0.7, 0.42), SNAKE, (0, 0, 0), hd)
        for x in (-0.15, 0.15): box((0.12, 0.05, 0.1), YEL, (x, -0.32, 0.1), hd); box((0.04, 0.06, 0.1), BLACK, (x, -0.34, 0.1), hd); box((0.18, 0.05, 0.04), BLACK, (x, -0.33, 0.2), hd, rot=(0, R(-20 if x < 0 else 20), 0))
        m = box((0.3, 0.05, 0.04), MOUTH, (0, -0.36, -0.08), hd); m["_s"] = (0.3, 0.05, 0.04); tg = box((0.04, 0.3, 0.02), RED, (0, -0.5, -0.1), hd)
        tail = empty("tail", g, (0.8, 0.2, 0.15)); [ball((0.16, 0.12, 0.14), (0.9, 0.85, 0.7), (0, 0, 0.12 * k), tail) for k in range(4)]
        ht = None
        if hat: ht = empty("chef", hd, (0, 0.05, 0.18)); cyl(0.26, 0.3, WHITE, (0, 0, 0.15), ht, verts=12); ball((0.5, 0.5, 0.36), WHITE, (0, 0, 0.42), ht)
        return dict(root=g, head=hd, neck=nk, mouth=m, hat=ht, tail=tail)

    def rattle(S_, f0, f1):
        [K(S_["tail"], "rotation_euler", fr, (0, R(15 if j % 2 else -15), 0)) for j, fr in enumerate(range(f0, f1, 2))]

    def hydrant(loc, rot=0, s=1.0, brow=None, bow=True):
        g = empty("hyd", None, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s,) * 3
        cyl(0.42, 1.3, HYD, (0, 0, 0.65), g, verts=14); cyl(0.52, 0.12, HYD, (0, 0, 0.06), g, verts=14); ball((0.84, 0.84, 0.6), HYD, (0, 0, 1.3), g); cyl(0.1, 0.25, HYD, (0, 0, 1.6), g, verts=8)
        cyl(0.48, 0.1, GOLD, (0, 0, 1.12), g, verts=14)
        for x in (-1, 1): cyl(0.15, 0.3, HYD, (x * 0.5, 0, 0.75), g, rot=(0, R(90), 0), verts=8); cyl(0.12, 0.06, GOLD, (x * 0.66, 0, 0.75), g, rot=(0, R(90), 0), verts=8)
        cyl(0.18, 0.2, HYD, (0, -0.48, 0.55), g, rot=(R(90), 0, 0), verts=8)
        m = facebits(g, (0, -0.42, 1.0), s=0.75, brow=brow)
        if bow: [box((0.16, 0.05, 0.14), INK, (x, -0.42, 0.78), g, rot=(0, R(30 if x > 0 else -30), 0)) for x in (-0.1, 0.1)]
        return dict(root=g, mouth=m, holes=[(-0.7, 0, 0.75), (0.7, 0, 0.75), (0, -0.6, 0.55), (0, 0, 1.75)])

    def spray(H, f0, f1, n=14, spread=1.6):
        r = H["root"]; L = r.location
        for k, (x, y, z) in enumerate(H["holes"]):
            sparks(f0, f1, (L[0] + x * r.scale[0], L[1] + y, L[2] + z * r.scale[2]), n=n, seed=k + 3, color=WATER, spread=spread, size=0.1)

    def cow(loc, rot=0, s=1.0, seed=0):
        g = empty("cow", None, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s,) * 3; rnd = random.Random(seed)
        body = empty("cb", g, (0, 0, 0)); box((1.0, 1.8, 0.9), WHITE, (0, 0, 1.3), body)
        for k in range(4): box((0.3 + rnd.random() * 0.2, 0.4, 0.3), BLACK, (rnd.choice((-0.505, 0.505)), rnd.uniform(-0.6, 0.6), rnd.uniform(1.1, 1.6)), body)
        hd = empty("ch", body, (0, -1.05, 1.75)); box((0.7, 0.6, 0.65), WHITE, (0, 0, 0), hd); box((0.6, 0.15, 0.35), PINK, (0, -0.35, -0.15), hd)
        for x in (-0.22, 0.22): box((0.1, 0.04, 0.12), BLACK, (x, -0.31, 0.14), hd); cone(0.07, 0.01, 0.25, (0.95, 0.9, 0.75), (x * 1.6, 0, 0.38), hd, verts=5)
        for x in (-0.45, 0.45): box((0.25, 0.12, 0.12), WHITE, (x, 0, 0.18), hd)
        legs = []
        for x in (-0.35, 0.35):
            for y in (-0.65, 0.65): l = empty("cl", g, (x, y, 0.9)); box((0.22, 0.22, 0.9), WHITE, (0, 0, -0.45), l); box((0.24, 0.24, 0.12), INK, (0, 0, -0.85), l); legs.append(l)
        return dict(root=g, body=body, head=hd, legs=legs)

    def dance(C, f0, f1, rate=6, ph=0):
        for j, fr in enumerate(range(f0 + ph, f1, rate)):
            a = 1 if j % 2 else -1
            K(C["legs"][0], "rotation_euler", fr, (R(35 * a), 0, 0)); K(C["legs"][3], "rotation_euler", fr, (R(35 * a), 0, 0))
            K(C["legs"][1], "rotation_euler", fr, (R(-25 * a), 0, 0)); K(C["legs"][2], "rotation_euler", fr, (R(-25 * a), 0, 0))
            K(C["body"], "rotation_euler", fr, (0, R(8 * a), 0)); K(C["head"], "rotation_euler", fr, (0, 0, R(15 * a)))

    def fireman(name_, loc, rot=0, seed=0):
        rnd = random.Random(seed)
        P = person(name_, shirt=TAN, pants=TAN, hat=None, belly=rnd.random() < 0.5, mustache=rnd.random() < 0.6, skin=rnd.choice([SKIN, (0.75, 0.5, 0.35), (0.55, 0.36, 0.24)]))
        for z in (0.15, 0.6): box((0.96, 0.64, 0.07), YEL, (0, 0, z), P["torso"])
        hm = empty("helm", P["neck"]); ball((0.95, 1.05, 0.5), RED, (0, 0.06, 0.74), hm); box((0.98, 1.25, 0.05), RED, (0, 0.1, 0.6), hm); box((0.3, 0.05, 0.3), GOLD, (0, -0.52, 0.78), hm)
        P["root"].location = loc; face(P, rot); return P

    def dale(loc, rot=0):
        D = person("dale"); D["root"].location = loc; face(D, rot); return D

    def table(loc, w=6.0, d=1.4):
        g = empty("tab", None, loc); box((w, d, 0.08), CLOTH, (0, 0, 1.0), g); box((w, 0.04, 0.45), CLOTH, (0, -d / 2, 0.8), g)
        for k in range(int(w / 0.5)): box((0.25, 0.05, 0.45), CHECK, (-w / 2 + 0.25 + k * 0.5, -d / 2 - 0.01, 0.8), g)
        [box((0.08, 0.08, 1.0), INK, (x * (w / 2 - 0.2), y * (d / 2 - 0.15), 0.5), g) for x in (-1, 1) for y in (-1, 1)]; return g

    def hall(exp=0.82, banner=False, ceiling=False):
        reset((0.95, 0.9, 0.82)); bpy.context.scene.view_settings.exposure = exp; plane((60, 60), FLOOR)
        box((30, 0.3, 9), WALL, (0, 6, 4.5)); [box((30, 0.32, 0.06), (0.65, 0.2, 0.16), (0, 5.98, z * 0.5)) for z in range(1, 18)]; [box((0.3, 20, 9), WALL, (x, -4, 4.5)) for x in (-12, 12)]
        for x in (-6.5, 6.5): box((4.4, 0.1, 4.6), (0.92, 0.92, 0.9), (x, 5.82, 2.3)); [box((4.4, 0.12, 0.06), (0.7, 0.7, 0.72), (x, 5.78, 0.6 + k * 0.6)) for k in range(7)]
        if banner: sign("CHILI COOK-OFF", (0, 5.7, 4.2), size=(7.5, 0.12, 1.3), color=YEL, tcol=RED, tsize=0.8)
        if ceiling: box((30, 14, 0.3), (0.85, 0.82, 0.78), (0, 0, 9))

    def pasture(exp=0.85):
        reset(SKY); bpy.context.scene.view_settings.exposure = exp; plane((300, 300), GRASS)
        for x in range(-30, 31, 4): box((0.2, 0.2, 1.4), WOOD, (x, 18, 0.7))
        for z in (0.6, 1.2): box((60, 0.1, 0.12), WOOD, (0, 18, z))
        bg = empty("barn", None, (12, 30, 0)); box((8, 6, 5), (0.7, 0.12, 0.1), (0, 0, 2.5), bg); [box((8.4, 3.6, 0.3), INK, (0, y * 1.5, 5.8), bg, rot=(R(-35 * y), 0, 0)) for y in (-1, 1)]; box((2.6, 0.1, 3.0), WHITE, (0, -3.02, 1.5), bg)
        for x, y in ((-14, 28), (-6, 34), (4, 40)): ball((5, 4, 3), (0.35, 0.6, 0.3), (x, y, 0))

    def ladle(loc, parent=None, s=1.0, rot=(0, 0, 0)):
        g = empty("ladle", parent, loc); g.scale = (s,) * 3; g.rotation_euler = rot; box((0.08, 0.08, 1.2), GOLD, (0, 0, 0.6), g); ball((0.4, 0.4, 0.25), GOLD, (0, 0, 0), g); return g

    def chiliman(loc, parent=None, s=1.0):
        g = empty("chm", parent, loc); g.scale = (s,) * 3; ball((0.6, 0.5, 0.65), KETCH, (0, 0, 0.3), g); [ball((0.12,) * 3, CHILI, (x, -0.2, z), g) for x, z in ((-0.2, 0.1), (0.15, 0.45), (0.22, 0.15))]
        A = []
        for x in (-1, 1): a = empty("ca", g, (x * 0.28, 0, 0.42)); box((0.1, 0.1, 0.5), KETCH, (0, 0, 0.22), a); A.append(a)
        m = facebits(g, (0, -0.24, 0.38), s=0.5); return dict(root=g, arms=A, mouth=m)

    def ketchup(loc, s=1.0):
        g = empty("kb", None, loc); g.scale = (s,) * 3; cyl(0.17, 0.6, KETCH, (0, 0, 0.3), g, verts=10); cone(0.17, 0.06, 0.2, KETCH, (0, 0, 0.7), g, verts=10); cyl(0.07, 0.12, WHITE, (0, 0, 0.84), g, verts=8); box((0.3, 0.05, 0.25), WHITE, (0, -0.16, 0.3), g); return g

    def moth(loc, seed):
        g = empty("moth", None, loc); ball((0.08, 0.2, 0.08), MOTH, (0, 0, 0), g); W = []
        for x in (-1, 1): w = empty("mw", g, (0, 0, 0)); box((0.3, 0.22, 0.02), (0.75, 0.72, 0.62), (x * 0.16, 0, 0), w); W.append((w, x))
        return g, W

    def flutter(g, W, f0, f1, center, seed):
        rnd = random.Random(seed)
        for j, fr in enumerate(range(f0, f1, 3)):
            for w, x in W: K(w, "rotation_euler", fr, (0, R(x * (40 if j % 2 else -30)), 0))
        for j, fr in enumerate(range(f0, f1 + 8, 8)):
            a = fr * 0.12 + seed; K(g, "location", fr, (center[0] + 0.9 * math.cos(a), center[1] + 0.5 * math.sin(a), center[2] + 0.3 * math.sin(a * 1.7) + rnd.uniform(-0.1, 0.1)), "LINEAR")

    # ------------------------------------------------------------ shots
    if name == "hall":
        hall(banner=True); table((0, 2.2, 0), 9); [crock((x, 2.2, 1.04), col, lid=True) for x, col in ((-3.5, POT2), (-1.8, (0.3, 0.5, 0.35)), (2.2, (0.8, 0.8, 0.82)), (3.6, POT))]
        rnd = random.Random(4)
        for k in range(5): P = person("p%d" % k, shirt=rnd.choice([(0.3, 0.4, 0.7), (0.5, 0.3, 0.2), GREEN, (0.6, 0.6, 0.62)]), hat=None, belly=rnd.random() < 0.5, mustache=rnd.random() < 0.4, hair=rnd.choice([BROWN, (0.6, 0.6, 0.6), (0.9, 0.75, 0.3)])); P["root"].location = (-5 + k * 2.5 if k != 2 else 5.5, 4.2, 0); face(P, 180 + rnd.uniform(-30, 30))
        D = dale((0, -0.8, 0), 0); cp = crock((0, -0.38, -0.1), POT2, parent=D["hands"][1], s=0.7); arms(D, 1, l=(70, -25), r=(70, 25)); walk(D, 1, f(0.45), (-1.2, -3.0, 0), (0, -0.8, 0), step=7)
        cp["root"].parent = D["torso"]; cp["root"].location = (0, -0.75, 0.3); arms(D, f(0.5), l=(70, -25), r=(70, 25)); K(D["neck"], "rotation_euler", f(0.6), (R(-14), 0, 0)); K(D["torso"], "rotation_euler", f(0.6), (R(-6), 0, 0))
        caps3("THE FIRE HALL,\nROANOKE, VIRGINIA", "ONE CROCKPOT", "A WHOLE LOT OF\nGODDAMN CONFIDENCE", (YEL, WHITE, RED), cuts=(0.4, 0.62))
        cam_key(c, 1, (0.6, -9.0, 3.6), (0, 1.5, 2.6), lens=26); cam_key(c, N, (0.3, -5.6, 2.9), (0, 0, 2.2), lens=26)

    elif name == "champ":
        hall(); table((0, 1.5, 0), 6); Sn = snake((-0.9, 1.6, 1.04), 15, 0.75); C = crock((0.6, 1.2, 1.04), POT, fc=True); rattle(Sn, 1, f(0.3)); mouth_go(Sn["mouth"], f(0.08), f(0.3), rate=4)
        sc_ = f(0.44); mouth_go(C["mouth"], sc_, N, rate=2, amt=5); [K(C["root"], "location", fr, (0.6 + (0.04 if j % 2 else -0.04), 1.2, 1.04 + (0.04 if j % 3 else 0))) for j, fr in enumerate(range(sc_, N, 2))]
        puff((0.6, 1.2, 1.8), sc_, n=12, col=WHITE, size=0.25, gap=4, life=24, rise=1.4); sg = sign("9 YEARS\nRUNNING", (-2.9, 2.0, 3.6), size=(2.0, 0.1, 1.1), color=GOLD, tcol=INK, tsize=0.36); appear_at(sg, f(0.3))
        caps3("THE CHAMP: A\nRATTLESNAKE IN\nA CHEF'S HAT", "NINE YEARS\nRUNNING", "THE CROCKPOT\nIS SCREAMING", (WHITE, GOLD, RED), cuts=(0.3, 0.45))
        cam_key(c, 1, (-0.6, -4.6, 2.9), (-0.4, 1.4, 2.2), lens=28); cam_key(c, N, (0.0, -3.8, 2.6), (0.1, 1.3, 1.9), lens=28)

    elif name == "banner":
        hall(banner=False); sign("9X CHAMPION", (0, 5.6, 4.1), size=(5.0, 0.12, 1.0), color=SNAKED, tcol=GOLD, tsize=0.8)
        tc = empty("tc", None, (2.8, 4.8, 0)); box((2.2, 0.8, 3.2), WOOD, (0, 0, 1.6), tc); box((2.0, 0.05, 2.9), (0.8, 0.9, 0.95), (0, -0.43, 1.7), tc)
        for k in range(9): t = empty("tr", tc, (-0.6 + (k % 3) * 0.6, -0.1, 0.5 + (k // 3) * 0.95)); cyl(0.12, 0.2, GOLD, (0, 0, 0.1), t, verts=8); cone(0.2, 0.08, 0.3, GOLD, (0, 0, 0.35), t, verts=8)
        table((-0.8, 2.2, 0), 4); Sn = snake((-0.8, 2.3, 1.04), 0, 0.75); K(Sn["neck"], "rotation_euler", 1, (0, 0, 0)); K(Sn["neck"], "rotation_euler", f(0.7), (R(-12), 0, R(15)))
        for k in range(9): g, W = moth((0, 0, 0), k); flutter(g, W, 1, N, (-0.8 + (k % 3 - 1) * 0.9, 1.6, 3.2 + (k // 3) * 0.4), k)
        cl = sign("FAN CLUB", (-3.2, 1.2, 4.3), size=(2.0, 0.1, 0.6), color=WHITE, tcol=MOTH, tsize=0.38); appear_at(cl, f(0.4))
        caps3("A BANNER.\nA TROPHY CASE.", "A FAN CLUB\nOF MOTHS", "THE SMUG\nSCALY BASTARD", (GOLD, WHITE, RED), cuts=(0.38, 0.66))
        cam_key(c, 1, (0.8, -4.6, 3.4), (0.4, 2.4, 2.8), lens=26); cam_key(c, N, (-0.4, -3.6, 3.0), (-0.6, 2.2, 2.6), lens=26)

    elif name == "ketchup":
        hall(); table((0, 1.2, 0), 5); C = crock((0, 1.1, 1.04), POT2, fc=True, chili=KETCH, lid=True, brow="sad"); L = C["lid"]; ketchup((1.1, 1.3, 1.04), 1.1)
        K(L, "location", f(0.05), (0, 0, 0.62)); K(L, "location", f(0.12), (0, 0.15, 0.95)); K(L, "rotation_euler", f(0.12), (R(-25), 0, 0)); mouth_go(C["mouth"], f(0.34), N, rate=5)
        D = dale((-1.6, -0.3, 0), 35); K(D["neck"], "rotation_euler", f(0.3), (R(20), 0, R(-20))); K(D["torso"], "rotation_euler", f(0.3), (R(15), 0, 0)); expr(D, f(0.5), eyes="wide")
        caps3("MOSTLY KETCHUP,\nAND IT KNOWS IT", "DALE, I'M\nNOT READY", "YOU DUMBASS", (KETCH, WHITE, RED), cuts=(0.33, 0.72))
        cam_key(c, 1, (0.6, -3.4, 2.4), (0, 1.1, 1.5), lens=28); cam_key(c, N, (0.2, -2.6, 2.1), (0, 1.1, 1.45), lens=28)

    elif name == "hydrant":
        hall(); table((0, 1.6, 0), 6); C = crock((0.6, 1.4, 1.04), POT); H = hydrant((-0.6, 1.3, 1.04), 20, 0.9, bow=True); sign("HEAD JUDGE", (-0.6, 0.5, 0.75), size=(1.6, 0.06, 0.4), color=WHITE, tcol=INK, tsize=0.24)
        sp = empty("sp", None, (0.6, 1.4, 1.7)); box((0.08, 0.5, 0.05), METAL, (0, 0, 0), sp); ts = f(0.22); K(sp, "location", ts - 6, (0.6, 1.4, 1.7)); K(sp, "location", ts, (-0.45, 0.85, 2.0))
        sw = f(0.52); expr  # noqa
        spray(H, sw, sw + 18, n=10); spray(H, sw + 12, sw + 30, n=10); spray(H, sw + 24, N, n=10); mouth_go(H["mouth"], sw, N, rate=3, amt=4); [K(H["root"], "rotation_euler", fr, (0, R(4 if j % 2 else -4), R(20))) for j, fr in enumerate(range(sw, N, 3))]
        caps3("ROUND ONE", "THE HEAD JUDGE:\nA FIRE HYDRANT", "SPRAYS OUT\nEVERY HOLE\nHE'S GOT", (WHITE, HYD, WATER), cuts=(0.14, 0.5))
        cam_key(c, 1, (0.4, -4.6, 2.9), (0, 1.2, 1.9), lens=28); cam_key(c, N, (0.0, -4.0, 2.7), (-0.4, 1.2, 1.9), lens=28)

    elif name == "spaghetti":
        hall(); table((0, 1.6, 0), 6); C = crock((0.6, 1.4, 1.04), POT2, chili=KETCH); H = hydrant((-0.6, 1.3, 1.04), 20, 0.9, brow="angry")
        D = dale((2.2, 0.2, 0), 40); sp = sparks(f(0.18), f(0.3), (-0.6, 0.8, 2.0), n=12, color=KETCH, spread=1.2, size=0.09); mouth_go(H["mouth"], f(0.3), f(0.95), rate=4)
        bu = bubble("SPAGHETTI\nSAUCE", (-1.7, 0.7, 3.6), col=KETCH, w=2.0, h=1.0, ts=0.3); appear_at(bu, f(0.32)); expr(D, f(0.5), eyes="wide")
        caps3("HE TASTES\nDALE'S", "THIS IS\nSPAGHETTI SAUCE", "YOU LYING\nSACK OF SHIT", (WHITE, KETCH, RED), cuts=(0.25, 0.6))
        cam_key(c, 1, (0.4, -5.2, 3.0), (0.2, 1.0, 2.0), lens=28); cam_key(c, N, (0.0, -4.2, 2.8), (0.0, 1.0, 2.0), lens=28)

    elif name == "pepper":
        hall(); table((0, 1.6, 0), 6); Sn = snake((-1.0, 1.7, 1.04), 20, 0.75); C = crock((0.4, 1.3, 1.04), POT)
        pp = empty("pep", None, (0.4, 1.3, 2.9)); cone(0.12, 0.02, 0.45, RED, (0, 0, -0.1), pp, rot=(R(180), 0, 0), verts=6); cyl(0.04, 0.12, GREEN, (0, 0, 0.18), pp, verts=5)
        dp = f(0.28); K(pp, "location", dp - 6, (0.4, 1.3, 2.9)); K(pp, "location", dp, (0.4, 1.3, 1.5)); hide_from(pp, dp + 1); sparks(dp, dp + 12, (0.4, 1.3, 1.7), n=12, color=(1.0, 0.4, 0.05), spread=1.2, size=0.12)
        al = empty("al", None, (2.6, 5.75, 5.0)); box((1.2, 0.2, 0.6), RED, (0, 0, 0), al); ball((0.5, 0.3, 0.5), (1.0, 0.85, 0.2), (0, -0.2, 0.5), al); text("FIRE", 0.3, WHITE, (0, -0.12, 0), al, extrude=0.01)
        a = f(0.5)
        for j, fr in enumerate(range(a, N, 4)): K(bpy.context.scene.view_settings, "exposure", fr, 1.3 if j % 2 else 0.6)
        K(bpy.context.scene.view_settings, "exposure", a - 1, 0.82)
        caps3("ROUND TWO:\nTHE SPICE ROUND", "ONE PEPPER", "THE FIRE ALARM\nGOES OFF", (WHITE, RED, YEL), cuts=(0.2, 0.48))
        cam_key(c, 1, (0.0, -5.4, 3.4), (-0.2, 1.4, 2.4), lens=28); cam_key(c, N, (0.4, -5.8, 3.8), (0.4, 2.4, 3.0), lens=28)

    elif name == "firemen":
        hall(); table((0, 1.6, 0), 7); C = crock((0.0, 1.5, 1.04), POT); F_ = [fireman("f%d" % k, (-3.0 + k * 1.5, -0.8, 0), 0, k) for k in range(5)]
        hs = f(0.2); se = f(0.55)
        for k, P in enumerate(F_):
            arms(P, 1, l=(80, -10), r=(80, 10)); walk(P, 1, hs - 2, (-3.0 + k * 1.5, -2.8, 0), (-3.0 + k * 1.5, -0.8, 0), step=6)
            if k in (1, 3): hz = empty("hose", P["hands"][1], (0, -0.2, -0.1)); cyl(0.09, 0.8, (0.85, 0.75, 0.2), (0, -0.3, 0), hz, rot=(R(90), 0, 0), verts=8)
            K(P["root"], "location", se, (-3.0 + k * 1.5, -0.8, 0)); K(P["hips"], "location", se + 4, (0, 0, 0.55)); [K(l, "rotation_euler", se + 4, (R(80), 0, 0)) for l in P["legs"]]
            [arms(P, fr, l=(80, -10), r=(95 if (j + k) % 2 else 70, 10)) for j, fr in enumerate(range(se + 6, N, 5))]
        sparks(hs, hs + 20, (-1.5, -0.3, 2.0), n=26, color=WATER, spread=2.2, size=0.12); sparks(hs + 8, se, (1.5, -0.3, 2.0), n=26, color=WATER, spread=2.2, size=0.12, seed=4)
        caps3("THE WHOLE FIRE\nDEPARTMENT", "HOSES DOWN\nTHE SNAKE'S POT", "THEN EATS IT,\nTHE HUNGRY IDIOTS", (YEL, WATER, RED), cuts=(0.2, 0.52))
        cam_key(c, 1, (0.4, -9.0, 3.8), (0, 0.6, 2.0), lens=26); cam_key(c, N, (0.2, -7.6, 3.6), (0, 0.6, 1.8), lens=26)

    elif name == "rocket":
        hall(ceiling=False); table((0, 1.4, 0), 6); C = crock((0, 1.2, 1.04), POT2, chili=KETCH, fc=True, brow="sad"); cr = C["root"]; D = dale((-1.4, -0.3, 0), 30)
        for k in range(10):
            rnd = random.Random(k); j_ = cyl(0.1, 0.3, rnd.choice([RED, YEL, GREEN, (0.6, 0.35, 0.15), WHITE]), (0, 0, 0), verts=8); a = 2 + k * 3
            K(j_, "location", 1, (-2.5 + k * 0.5, 2.0, 1.2), "CONSTANT"); K(j_, "location", a, (-2.5 + k * 0.5, 2.0, 1.2), "LINEAR"); K(j_, "location", a + 4, (0, 1.2, 2.2), "LINEAR"); K(j_, "location", a + 8, (rnd.uniform(-1, 1), 1.2 + rnd.uniform(-0.6, 0.4), 1.1), "LINEAR"); K(j_, "rotation_euler", a + 8, (R(rnd.uniform(60, 300)), 0, 0))
        [arms(D, fr, l=(110 if j % 2 else 70, 5), r=(70 if j % 2 else 110, 5)) for j, fr in enumerate(range(1, f(0.42), 5))]
        bl = f(0.45); K(cr, "location", bl, (0, 1.2, 1.04)); K(cr, "location", bl + 12, (0, 1.2, 9.5), "LINEAR"); puff((0, 1.2, 1.1), bl, n=14, col=(0.98, 0.6, 0.15), size=0.5, gap=2, life=18, rise=0.6); sparks(bl, bl + 16, (0, 1.2, 1.3), n=24, color=YEL, spread=2.4, size=0.15)
        expr(D, bl, eyes="wide", mouth="huge"); K(D["neck"], "rotation_euler", bl + 4, (R(-30), 0, 0))
        # roof exterior after the cut
        X = 60; reset_ext = None; plane((60, 60), GRASS, (X, 0, 0.01)); hb = empty("hallx", None, (X, 0, 0)); box((14, 10, 6), WALL, (0, 0, 3), hb); box((14.5, 10.5, 0.4), (0.3, 0.3, 0.32), (0, 0, 6.2), hb); box((2.0, 2.0, 0.5), INK, (0, 0, 6.3), hb)
        sign("FIRE CO. 4", (X, -5.1, 4.6), size=(4.6, 0.12, 0.9), color=WHITE, tcol=RED, tsize=0.6)
        rp = crock((X, 0, 6.4), POT2, chili=KETCH, s=2.4); rr = rp["root"]; ct = f(0.66); K(rr, "location", ct, (X, 0, 6.4), "LINEAR"); K(rr, "location", N, (X, 0, 16), "LINEAR"); puff((X, 0, 6.6), ct, n=16, col=(0.98, 0.6, 0.15), size=0.6, gap=2, life=16, rise=-1.0)
        sparks(ct, ct + 18, (X, 0, 6.6), n=30, color=WOOD, spread=4.0, size=0.25, seed=7)
        caps3("EVERY SPICE\nON THE TABLE", "STRAIGHT UP\nTHROUGH THE ROOF", "LIKE A GODDAMN\nROCKET", (YEL, WHITE, RED), cuts=(0.42, 0.66))
        cut(ct, (0.4, -4.8, 3.0), (0, 1.2, 3.0), 26, (X + 3, -13, 8), (X, 0, 8), 26); cam_key(c, 1, (0.4, -5.4, 2.8), (0, 1.0, 2.0), lens=26); cam_key(c, bl, (0.4, -5.2, 2.8), (0, 1.0, 2.2), lens=26); cam_key(c, N, (X + 3, -14, 9), (X, 0, 10), lens=26)

    elif name == "cows":
        pasture(); C = crock((0, -1.0, 0), POT2, chili=KETCH, s=1.4); cr = C["root"]; ld = f(0.04); K(cr, "location", 1, (0, -1.0, 14), "LINEAR"); K(cr, "location", ld, (0, -1.0, 0)); sparks(ld, ld + 12, (0, -1.0, 0.3), n=18, color=(0.5, 0.35, 0.2), spread=1.8)
        cows_ = []
        for k in range(10): x = -6 + (k % 5) * 3.0; y = 2 + (k // 5) * 3.2; Cw = cow((x, y, 0), 0, 0.9, k); cows_.append(Cw)
        dn = f(0.34)
        for k, Cw in enumerate(cows_): dance(Cw, dn, N, rate=6, ph=0); [K(Cw["root"], "location", fr, (Cw["root"].location[0] + (0.6 if j % 4 in (1, 2) else 0), Cw["root"].location[1], 0)) for j, fr in enumerate(range(dn, N, 12))]
        caps3("TWO COUNTIES\nOVER", "40 COWS TAKE\nONE SIP", "COWS SHOULD NOT\nFUCKING DO THAT", (WHITE, YEL, RED), cuts=(0.2, 0.5))
        cam_key(c, 1, (0.5, -7.5, 3.2), (0, 2, 1.6), lens=26); cam_key(c, N, (0.3, -9.0, 3.6), (0, 3, 1.8), lens=26)

    elif name == "cowcarry":
        hall(); table((0.8, 2.0, 0), 6); H = hydrant((2.4, 2.1, 1.04), 0, 0.8); sign("JUDGES", (0.8, 1.28, 0.8), size=(1.6, 0.06, 0.4), color=WHITE, tcol=INK, tsize=0.26)
        Cw = cow((-4, -0.4, 0), -90, 0.95, 3); cr = crock((0, 0, 0), POT2, chili=KETCH, parent=Cw["head"], s=0.8)["root"]; cr.location = (0, 0, 0.33)
        wk = f(0.62); g = Cw["root"]; K(g, "location", 1, (-6.5, -0.4, 0), "LINEAR"); K(g, "location", wk, (0.6, -0.4, 0), "LINEAR"); K(g, "rotation_euler", wk, (0, 0, R(-90))); K(g, "rotation_euler", wk + 6, (0, 0, 0))
        for j, fr in enumerate(range(1, wk, 5)): a = 1 if j % 2 else -1; [K(l, "rotation_euler", fr, (R(25 * a * (1 if i in (0, 3) else -1)), 0, 0)) for i, l in enumerate(Cw["legs"])]
        [K(l, "rotation_euler", wk + 1, (0, 0, 0)) for l in Cw["legs"]]; K(Cw["head"], "rotation_euler", wk + 6, (0, 0, 0)); K(Cw["head"], "rotation_euler", wk + 12, (R(30), 0, 0))
        K(cr, "location", wk + 12, (0, 0, 0.33)); K(cr, "location", wk + 20, (0, -0.4, -0.65)); sg = sign("A REAL ONE", (-1.6, 0.4, 3.9), size=(2.4, 0.1, 0.7), color=GOLD, tcol=INK, tsize=0.42); appear_at(sg, f(0.78))
        caps3("ONE COW", "ALL THE WAY BACK\nON HER HEAD", "BECAUSE SHE'S\nA REAL ONE", (WHITE, YEL, GOLD), cuts=(0.18, 0.72))
        cam_key(c, 1, (-2.4, -6.0, 3.0), (-2.0, 0.5, 1.9), lens=26); cam_key(c, wk, (0.2, -5.2, 3.0), (0.4, 0.5, 1.9), lens=26); cam_key(c, N, (0.5, -4.6, 2.8), (0.6, 0.8, 1.9), lens=26)

    elif name == "final":
        hall(); table((0, 1.6, 0), 6); C = crock((0.6, 1.4, 1.04), POT2, chili=KETCH); H = hydrant((-0.6, 1.3, 1.04), 20, 0.9, brow="sad")
        sp = empty("sp", None, (0.6, 1.4, 1.7)); box((0.08, 0.5, 0.05), METAL, (0, 0, 0), sp); ts = f(0.25); K(sp, "location", ts - 6, (0.6, 1.4, 1.7)); K(sp, "location", ts, (-0.45, 0.85, 2.0)); K(sp, "location", ts + 10, (0.5, 1.0, 1.8))
        cr_ = f(0.62); drips(H["root"], [(-0.13, -0.48, 1.0), (0.13, -0.48, 1.0)], cr_, N, fall=0.8, size=0.06, per=10)
        caps3("FINAL ROUND", "THE HYDRANT\nGOES QUIET", "THE HYDRANT\nSTARTS TO CRY", (WHITE, HYD, WATER), cuts=(0.25, 0.6))
        cam_key(c, 1, (0.0, -5.0, 2.9), (0, 1.2, 1.9), lens=28); cam_key(c, f(0.4), (-0.3, -3.6, 2.5), (-0.5, 1.2, 1.95), lens=28); cam_key(c, N, (-0.5, -2.8, 2.3), (-0.6, 1.2, 1.95), lens=28)

    elif name == "mother":
        hall(); table((0, 1.6, 0), 6); C = crock((0.6, 1.4, 1.04), POT2, chili=KETCH); H = hydrant((-0.6, 1.3, 1.04), 20, 0.9, brow="sad"); drips(H["root"], [(-0.13, -0.48, 1.0), (0.13, -0.48, 1.0)], 1, N, fall=0.8, size=0.06, per=10)
        D = dale((1.9, -0.2, 0), 40); t2 = f(0.36); t3 = f(0.6); mouth_go(H["mouth"], 3, t2 - 2, rate=4); talk(D, t2, t3 - 2); mouth_go(H["mouth"], t3, N - 2, rate=3, amt=4); arms(D, t2, l=(5, 5), r=(60, -20)); arms(D, t3, l=(5, 5), r=(5, 5))
        hm = sign("MOM", (-2.1, 1.2, 3.4), size=(1.4, 0.1, 0.9), color=PINK, tcol=RED, tsize=0.45); appear_at(hm, f(0.08)); hide_from(hm, t2)
        caps3("TASTES LIKE MY\nMOTHER'S KITCHEN", "HYDRANTS DON'T\nHAVE MOTHERS", "SHUT THE HELL UP\nAND LET ME\nHAVE THIS", (PINK, WHITE, RED), cuts=(0.35, 0.58))
        cam_key(c, 1, (0.4, -5.4, 3.0), (0.4, 1.0, 2.0), lens=28); cam_key(c, N, (0.2, -4.6, 2.9), (0.2, 1.0, 2.0), lens=28)

    elif name == "sore":
        hall(); table((0, 2.4, 0), 6); Sn = snake((-0.4, 1.0, 0), 0, 0.9); g = Sn["root"]; ht = Sn["hat"]; th = f(0.3)
        rattle(Sn, 1, th); K(ht, "location", th - 2, (0, 0.05, 0.18)); K(ht, "location", th + 3, (0.2, -0.6, 0.9)); K(ht, "location", th + 9, (0.4, -1.0, -1.85)); K(ht, "rotation_euler", th + 9, (R(80), 0, R(40)))
        dr = empty("door", None, (6.2, 5.85, 0)); box((1.8, 0.1, 3.2), (0.4, 0.25, 0.15), (-0.9, 0, 1.6), dr); text("EXIT", 0.35, RED, (5.3, 5.7, 3.6), extrude=0.02); box((1.8, 0.08, 3.2), INK, (5.3, 5.92, 1.6))
        sl = f(0.4); K(g, "location", sl, (-0.4, 1.0, 0), "LINEAR"); K(g, "location", f(0.84), (5.3, 5.6, 0), "LINEAR"); K(g, "scale", f(0.82), (0.9,) * 3); K(g, "scale", f(0.86), (0, 0, 0))
        [K(g, "rotation_euler", fr, (0, 0, R(40 + (20 if j % 2 else -20)))) for j, fr in enumerate(range(sl, f(0.84), 5))]; K(dr, "rotation_euler", f(0.8), (0, 0, R(-85))); K(dr, "rotation_euler", f(0.88), (0, 0, 0))
        D = dale((-2.6, 0.2, 0), 20); arms(D, 1, l=(160, 20), r=(160, -20)); expr(D, 1, mouth="open")
        caps3("DALE WINS", "THE SNAKE THROWS\nHIS HAT DOWN", "A SORE-LOSER\nLITTLE PRICK", (GOLD, WHITE, RED), cuts=(0.25, 0.6))
        cam_key(c, 1, (-0.8, -4.6, 2.6), (-0.3, 1.2, 1.7), lens=26); cam_key(c, N, (1.4, -5.6, 3.0), (2.4, 3, 1.8), lens=26)

    elif name == "ladle":
        hall(); table((0, 1.6, 0), 6); C = crock((0, 1.4, 1.04), POT2, chili=KETCH); Ch = chiliman((0, 1.4, 1.3), s=1.0); cm = Ch["root"]; cl = f(0.3)
        K(cm, "location", 1, (0, 1.4, 1.2)); K(cm, "location", cl, (0, 1.4, 1.75)); [K(a, "rotation_euler", 1, (0, 0, 0)) for a in Ch["arms"]]; [K(a, "rotation_euler", cl, (0, R(170 * (1 if i else -1) * -1), 0)) for i, a in enumerate(Ch["arms"])]
        ld = ladle((0, 1.4, 2.6), s=0.8); K(ld, "location", 1, (0.9, 1.2, 1.1)); K(ld, "rotation_euler", 1, (0, R(90), 0)); K(ld, "location", cl, (0, 1.3, 2.75)); K(ld, "rotation_euler", cl, (0, R(90), 0)); hop(cm, cl + 4, N, h=0.12, rate=6)
        mouth_go(Ch["mouth"], cl, N, rate=5); confetti(f(0.5), N, (0, 1.0, 0), n=40, h=5); D = dale((1.8, -0.2, 0), 30); arms(D, f(0.5), l=(5, 5), r=(5, 5)); expr(D, f(0.6), eyes="closed")
        caps3("A GOLDEN LADLE", "THE CHILI HOLDS\nIT OVER ITS HEAD", "LIKE IT DID ALL\nTHE FUCKING WORK", (GOLD, KETCH, RED), cuts=(0.3, 0.6))
        cam_key(c, 1, (0.0, -3.4, 2.5), (0, 1.2, 2.1), lens=28); cam_key(c, N, (0.3, -2.9, 2.5), (0.1, 1.2, 2.3), lens=28)

    elif name == "stomach":
        reset(NIGHT); bpy.context.scene.view_settings.exposure = 0.8; plane((40, 40), (0.45, 0.32, 0.2)); box((20, 0.3, 8), (0.55, 0.6, 0.5), (0, 4, 4)); box((2.4, 0.1, 1.8), (0.15, 0.2, 0.45), (2.6, 3.8, 3.2)); ball((0.4,) * 3, (0.98, 0.95, 0.8), (3.0, 3.7, 3.6))
        tb = empty("tb", None, (0, 1.0, 0)); box((3.0, 1.6, 0.1), WOOD, (0, 0, 1.0), tb); [box((0.1, 0.1, 1.0), WOOD, (x, y, 0.5), tb) for x in (-1.4, 1.4) for y in (-0.7, 0.7)]
        for k in range(3): b = empty("bw", None, (-0.8 + k * 0.8, 0.9, 1.05)); cyl(0.3, 0.18, WHITE, (0, 0, 0.09), b, verts=12); cyl(0.26, 0.02, CHILI, (0, 0, 0.17), b, verts=12)
        ld = ladle((1.2, 0.7, 1.12), s=0.5, rot=(0, R(90), 0)); D = dale((0, -0.4, 0), 0); bl = D["belly"]; rb = f(0.42)
        for j, fr in enumerate(range(rb, N, 3)): K(bl, "scale", fr, (1.0 + (0.12 if j % 2 else -0.05), 1.0 + (0.15 if j % 2 else 0), 1.0))
        K(bl, "scale", rb - 1, (1, 1, 1)); expr(D, rb, eyes="wide"); bp = text("BEEP BEEP", 0.5, YEL, (0, -1.3, 1.4), extrude=0.03); appear_at(bp, f(0.62))
        caps3("THREE BOWLS\nOF VICTORY", "HIS STOMACH", "A FIRE TRUCK\nBACKING UP", (KETCH, WHITE, YEL), cuts=(0.38, 0.6))
        cam_key(c, 1, (0.0, -4.6, 2.8), (0, 0.2, 2.0), lens=28); cam_key(c, N, (0.0, -3.8, 2.4), (0, 0, 1.7), lens=28)

    elif name == "nextfall":
        hall(); D = dale((-0.8, 0.0, 0), 15); cp = crock((0, -0.35, -0.1), POT2, parent=D["hands"][1], s=0.7); arms(D, 1, l=(70, -20), r=(70, 20))
        puff((-0.6, -0.8, 1.9), 3, n=8, col=(0.75, 0.72, 0.65), size=0.35, gap=3, life=20, rise=0.6); kb = ketchup((0.7, -0.6, 0), 1.2); kb.parent = D["hands"][0]; kb.location = (0, -0.2, -0.3)
        bd = empty("bd", None, (1.8, 2.5, 0)); box((3.0, 0.1, 2.2), (0.6, 0.45, 0.3), (0, 0, 2.6), bd); box((2.7, 0.12, 1.9), WHITE, (0, 0, 2.6), bd); text("CHILI COOK-OFF\nSIGN-UP", 0.24, RED, (0, -0.08, 3.2), bd, extrude=0.01)
        for k in range(4): box((2.0, 0.13, 0.03), GRAY if False else (0.6, 0.6, 0.62), (0, 0, 2.6 - k * 0.3), bd)
        nm = text("DALE (CHAMP)", 0.22, INK, (0.1, -0.08, 2.65), bd, extrude=0.01); appear_at(nm, f(0.72), pop=False); walk(D, f(0.55), f(0.7), (-0.8, 0.0, 0), (0.6, 1.4, 0), step=6); K(D["root"], "rotation_euler", f(0.7), (0, 0, R(0)))
        sg = sign("NEXT FALL", (-2.0, 2.0, 4.2), size=(2.6, 0.1, 0.8), color=(0.95, 0.55, 0.15), tsize=0.5)
        caps3("NEXT FALL", "ONE BOTTLE\nOF KETCHUP", "SIGNS UP TO\nDEFEND HIS TITLE", ((0.95, 0.6, 0.2), KETCH, GOLD), cuts=(0.3, 0.55))
        cam_key(c, 1, (-0.6, -5.4, 3.0), (-0.4, 0.4, 2.1), lens=26); cam_key(c, N, (0.6, -5.0, 3.0), (1.2, 1.4, 2.4), lens=26)

    h.finalize_caps()
    bpy.context.scene.frame_set(1)
    return N


if __name__ == "__main__":
    k = int(sys.argv[1]); N = int(sys.argv[2]); out = sys.argv[3]
    build(SHOTS[k][1], N)
    from kit import render_frames
    render_frames(out, N)
