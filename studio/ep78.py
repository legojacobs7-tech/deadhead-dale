"""Episode 78: Winter Break (random pick 2026-12-28-D)."""
import sys, random, math
sys.path.insert(0, "/home/claude/deadhead-dale/studio")

S = [l for l in '''Dale's working a shift as a lifeguard at an indoor waterpark in Pigeon Forge, Tennessee, on the busiest goddamn day of winter break.
He's got a red tank top two sizes too small, a whistle, and a tall white chair it took three teenagers to push him up into.
The wave pool is alive, and every ten minutes it gets bored and throws a bunch of screaming dads at the snack bar like a pissed-off bouncer.
The lazy river is so lazy it just stops and lies there watching TV, the worthless bastard.
A grown man goes down the big slide in blue jeans, the jeans fill up with water, and now he weighs four hundred damn pounds.
Dale blows his whistle, and the whistle blows back, harder, the mouthy little shit.
The big funnel slide has a deep voice and keeps saying, flush, flush, like a goddamn threat.
At two o'clock the wave pool makes one huge wave, and it carries Dale's chair out the emergency exit, down the parkway, and up into the Smoky Mountains.
He floats past a black bear on a pool noodle, who looks at the tank top and says, oh honey, no.
The wave drops him on a ski hill, where a family in snow tubes asks if this is the line for the funnel slide, the dumbasses.
Dale paddles the chair back down the mountain with the whistle, which bitches the whole damn way.
He surfs back in the front doors and lands in the wave pool, and four hundred people cheer like he's the goddamn Coast Guard.
The jeans guy is still stuck at the bottom of the slide, so Dale does one real rescue, and it takes a rope, both hands and a forklift.
The manager, a pelican in khakis, says that's the worst shift he's ever seen, and Dale's employee of the month, because nobody else showed up, the cheap son of a gun.
At six Dale takes off the whistle, and the whistle says, see you tomorrow, fatass.
Next morning, three teenagers are waiting by the tall white chair, ready to push.'''.split("\n")]

SHOTS = list(enumerate(['intro', 'chair', 'wavepool', 'lazyriver', 'jeans', 'whistle', 'funnel', 'bigwave',
                        'bear', 'skihill', 'paddle', 'surf', 'rescue', 'manager', 'six', 'morning']))

SFX = {"intro": [(0.02, "waterpark", 0.6)],
       "chair": [(0.45, "thud", 0.5), (0.6, "squeak", 0.5), (0.75, "thud", 0.5)],
       "wavepool": [(0.2, "wavesurge", 0.8), (0.55, "splat", 0.5)],
       "lazyriver": [(0.2, "snore", 0.5), (0.8, "trombone", 0.3)],
       "jeans": [(0.1, "whoosh", 0.4), (0.4, "wetjeans", 0.8)],
       "whistle": [(0.05, "whistleback", 0.9)],
       "funnel": [(0.35, "funnelflush", 0.8)],
       "bigwave": [(0.15, "wavesurge", 0.8), (0.35, "alarm", 0.35), (0.6, "whoosh", 0.4)],
       "bear": [(0.3, "growl", 0.4), (0.85, "rimshot", 0.35)],
       "skihill": [(0.05, "snowbank", 0.6), (0.6, "crowd", 0.3)],
       "paddle": [(0.1, "bellyslide", 0.6), (0.5, "whistleback", 0.4)],
       "surf": [(0.05, "wavesurge", 0.6), (0.45, "applause", 0.6), (0.5, "crowd", 0.4)],
       "rescue": [(0.2, "ratchet", 0.5), (0.5, "forklift", 0.7), (0.8, "wetjeans", 0.6)],
       "manager": [(0.1, "pelicangulp", 0.5), (0.6, "stamp", 0.6), (0.88, "tada", 0.3)],
       "six": [(0.05, "clockchime", 0.5), (0.55, "whistleback", 0.4)],
       "morning": [(0.05, "waterpark", 0.4), (0.7, "ding", 0.3)]}

INK = (0.08, 0.08, 0.1); RED = (0.88, 0.1, 0.08); YEL = (0.98, 0.82, 0.15); ORNG = (0.95, 0.5, 0.1)
TILE = (0.86, 0.9, 0.92); WATER = (0.15, 0.58, 0.88); DEEP = (0.08, 0.38, 0.75); FOAM = (0.85, 0.95, 1.0)
WALLC = (0.95, 0.88, 0.7); SLIDE1 = (0.98, 0.45, 0.15); SLIDE2 = (0.2, 0.75, 0.45); JEAN = (0.2, 0.32, 0.62)
PEL = (0.92, 0.9, 0.85); BEAK = (0.98, 0.65, 0.2); KHAKI = (0.78, 0.68, 0.45); BEARC = (0.08, 0.07, 0.07)
PINE = (0.12, 0.38, 0.2); SNOW = (0.95, 0.97, 1.0); ROAD = (0.25, 0.25, 0.27); NOODLE = (0.98, 0.4, 0.7)


def build(name, N):
    import bpy
    from kit import (reset, person, cam_key, arms, walk, expr, talk, face, hide_from, K, box, ball, cyl, cone, plane, text, empty,
                     R, WHITE, BLACK, SKIN, BROWN, MOUTH, sign, confetti, shake, forklift)
    from common import tools
    h = tools(N); f = h.f; appear_at = h.appear_at; caps3 = h.caps3; mouth_go = h.mouth_go; facebits = h.facebits
    hop = h.hop; puff = h.puff; sparks = h.sparks; bubble = h.bubble; c = None

    def dale(loc=(0, 0, 0), rot=0, sit=False, parent=None, whistle=True):
        D = person("dale", shirt=RED); D["root"].location = loc; face(D, rot)
        if parent: D["root"].parent = parent
        for sp in D["arms"]: box((0.25, 0.27, 0.58), SKIN, (0, 0, -0.5), sp)
        ball((0.78, 0.6, 0.34), SKIN, (0, -0.2, -0.02), D["torso"])  # belly out the bottom of the tank top
        if whistle:
            box((0.03, 0.03, 0.42), BLACK, (0.12, -0.55, 0.78), D["torso"], rot=(R(-20), 0, 0))
            D["whistle"] = box((0.12, 0.22, 0.1), ORNG, (0.14, -0.62, 0.56), D["torso"])
        if sit:
            for lp in D["legs"]: lp.rotation_euler = (R(85), 0, 0)
        return D

    def chair(loc, rot=0, parent=None, with_dale=True, s=1.0):
        g = empty("chair", parent, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s,) * 3
        for x in (-0.6, 0.6):
            for y in (-0.5, 0.5): box((0.12, 0.12, 3.0), WHITE, (x * (1.2 if y > 0 else 1.0), y, 1.5), g)
        for z in (0.8, 1.6, 2.4): box((1.3, 0.08, 0.08), WHITE, (0, -0.5, z), g)
        box((1.5, 1.2, 0.14), WHITE, (0, 0, 3.05), g); box((1.5, 0.12, 1.0), WHITE, (0, 0.6, 3.6), g)
        sign("LIFEGUARD", (0, 0.66, 3.55), size=(1.2, 0.05, 0.3), color=RED, tcol=WHITE, tsize=0.17, parent=g, rot=(0, 0, R(180)))
        D = None
        if with_dale: D = dale((0, 0.1, 2.2), 0, sit=True, parent=g)
        return g, D

    def whistle(loc, s=1.0, parent=None, rot=0, brow="angry"):
        g = empty("whistle", parent, loc); g.scale = (s,) * 3; g.rotation_euler = (0, 0, R(rot))
        cyl(0.45, 0.6, ORNG, (0, 0, 0), g, rot=(0, R(90), 0), verts=16); box((0.9, 0.6, 0.35), ORNG, (-0.55, 0, 0.2), g)
        cyl(0.12, 0.1, BLACK, (0.32, -0.02, 0.35), g, verts=8)
        m = facebits(g, (0.05, -0.47, 0.02), s=0.75, brow=brow)
        return g, m

    def pool_hall(exp=0.62, pool=True):
        reset((0.55, 0.78, 0.95)); bpy.context.scene.view_settings.exposure = exp
        plane((80, 80), TILE)
        for x in range(-30, 31, 2): box((0.04, 80, 0.005), (0.7, 0.78, 0.82), (x, 0, 0.003))
        if pool:
            box((16, 9, 0.1), WATER, (0, 5.5, 0.05)); box((16.4, 0.3, 0.25), WHITE, (0, 0.9, 0.1))
        box((80, 0.4, 14), WALLC, (0, 14, 7))
        for x in range(-14, 15, 4): box((2.4, 0.1, 3), (0.6, 0.85, 1.0), (x, 13.75, 8))
        box((80, 30, 0.3), (0.85, 0.9, 0.95), (0, 0, 14))
        for x in (-11, 11):  # palm trees
            cyl(0.25, 5, (0.5, 0.35, 0.2), (x, 10, 2.5), verts=8)
            for k in range(5): box((2.2, 0.5, 0.08), SLIDE2, (x + math.cos(k * 1.25) * 1.0, 10 + math.sin(k * 1.25) * 1.0, 5.0), rot=(0, R(-20), R(k * 72)))

    def slide_tower(loc=(8, 9, 0)):
        g = empty("tower", None, loc)
        for x in (-1, 1):
            for y in (-1, 1): box((0.25, 0.25, 8), (0.6, 0.6, 0.65), (x, y, 4), g)
        box((2.6, 2.6, 0.2), (0.6, 0.6, 0.65), (0, 0, 8), g)
        for k in range(6):
            cyl(0.9, 2.4, SLIDE1 if k % 2 else YEL, (-1.6 - k * 1.2, -1.0 - k * 0.9, 7.2 - k * 1.25), g, rot=(R(35), R(-20), R(50)), verts=12)
        return g

    def dad(k, loc, rot=0):
        P = person(f"dad{k}", shirt=SKIN, pants=[(0.2, 0.5, 0.9), (0.9, 0.3, 0.2), (0.3, 0.7, 0.3), YEL][k % 4], hat=None, belly=True,
                   mustache=k % 2 == 0, hair=[(0.5, 0.5, 0.5), BROWN, (0.15, 0.1, 0.05)][k % 3])
        for lp in P["legs"]: box((0.31, 0.33, 0.5), SKIN, (0, 0, -0.62), lp)
        P["root"].location = loc; face(P, rot); expr(P, 1, eyes="wide", mouth="huge"); return P

    def teen(k, loc, rot=0):
        P = person(f"teen{k}", shirt=[RED, (0.2, 0.2, 0.25), WHITE][k % 3], pants=(0.15, 0.15, 0.2), hat=None, belly=False, mustache=False,
                   hair=[(0.15, 0.1, 0.05), (0.9, 0.75, 0.3), BROWN][k % 3])
        P["root"].location = loc; P["root"].scale = (0.9,) * 3; face(P, rot); return P

    def pelican(loc, rot=0, s=1.0):
        g = empty("pel", None, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s,) * 3
        for x in (-0.22, 0.22): box((0.28, 0.3, 1.0), KHAKI, (x, 0, 0.5), g); box((0.3, 0.42, 0.12), BLACK, (x, -0.06, 0.04), g)
        box((0.8, 0.6, 0.25), KHAKI, (0, 0, 1.05), g)
        b = empty("pb", g, (0, 0, 1.6)); ball((0.8, 0.9, 0.9), PEL, (0, 0, 0), b)
        box((0.2, 0.05, 0.3), (0.2, 0.3, 0.6), (0, -0.45, 0.0), b)  # name tag
        nk = empty("pn", b, (0, -0.15, 0.35)); [ball((0.24, 0.24, 0.26), PEL, (0, 0, 0.15 * k), nk) for k in range(3)]
        hd = empty("ph", nk, (0, -0.1, 0.5)); ball((0.38, 0.42, 0.36), PEL, (0, 0, 0), hd)
        for x in (-0.12, 0.12): box((0.05, 0.05, 0.06), BLACK, (x, -0.18, 0.06), hd)
        box((0.14, 0.75, 0.06), BEAK, (0, -0.55, -0.02), hd); jaw = empty("jaw", hd, (0, -0.15, -0.06)); ball((0.18, 0.75, 0.3), (0.95, 0.75, 0.45), (0, -0.4, -0.08), jaw)
        for x in (-1, 1): box((0.12, 0.5, 0.6), PEL, (x * 0.42, 0, -0.1), b)
        return dict(root=g, jaw=jaw)

    def yap(P, f0, f1, rate=4):
        for j, fr in enumerate(range(f0, f1, rate)): K(P["jaw"], "rotation_euler", fr, (R(22 if j % 2 else 0), 0, 0), "CONSTANT")
        K(P["jaw"], "rotation_euler", f1, (0, 0, 0), "CONSTANT")

    def bear(loc, rot=0, s=1.0):
        g = empty("bear", None, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s,) * 3
        ball((1.5, 1.2, 1.3), BEARC, (0, 0, 0.75), g)
        hd = empty("bh", g, (0, -0.35, 1.6)); ball((0.9, 0.85, 0.8), BEARC, (0, 0, 0), hd)
        for x in (-0.33, 0.33): ball((0.26, 0.12, 0.26), BEARC, (x, 0.05, 0.42), hd)
        ball((0.42, 0.35, 0.28), (0.6, 0.45, 0.3), (0, -0.42, -0.08), hd); ball((0.15, 0.1, 0.1), INK, (0, -0.6, -0.02), hd)
        for x in (-0.18, 0.18): box((0.09, 0.04, 0.1), WHITE, (x, -0.4, 0.15), hd)
        m = box((0.2, 0.04, 0.04), MOUTH, (0, -0.55, -0.22), hd); m["_s"] = (0.2, 0.04, 0.04)
        for x in (-1, 1): box((0.3, 0.3, 0.8), BEARC, (x * 0.65, -0.35, 1.0), g, rot=(R(-50), 0, 0))
        return g, m

    def mountains(snow=False, exp=0.62):
        reset((0.6, 0.8, 0.98)); bpy.context.scene.view_settings.exposure = exp
        plane((200, 200), SNOW if snow else (0.35, 0.5, 0.3))
        rnd = random.Random(4)
        for k in range(9):
            x = -40 + k * 10 + rnd.uniform(-3, 3)
            cone(12 + rnd.uniform(0, 5), 0.5, 14 + rnd.uniform(0, 8), (0.3, 0.42, 0.5), (x, 60, 7), verts=6)
            cone(4, 0.3, 4, SNOW, (x, 60, 14 + 2), verts=6)

    def trees(n, xr, yr, seed=1, scale=1.0):
        rnd = random.Random(seed)
        for k in range(n):
            x, y = rnd.uniform(*xr), rnd.uniform(*yr); s = rnd.uniform(0.7, 1.3) * scale
            cyl(0.15 * s, 0.8 * s, (0.4, 0.25, 0.12), (x, y, 0.4 * s), verts=6); cone(0.9 * s, 0.05, 2.6 * s, PINE, (x, y, 2.0 * s), verts=6)

    # ------------------------------------------------------------ shots
    if name == "intro":
        pool_hall(); slide_tower((7, 9, 0)); g, D = chair((0, 0, 0), 0)
        rnd = random.Random(3)
        for k in range(10):
            b = ball((0.35, 0.35, 0.35), [SKIN, (0.9, 0.75, 0.6), (0.6, 0.4, 0.3)][k % 3], (rnd.uniform(-7, 7), rnd.uniform(2, 9), 0.2))
            hop(b, 1 + k, N, h=0.15, rate=7)
        caps3("PIGEON FORGE,\nTENNESSEE", "INDOOR\nWATERPARK", "BUSIEST GODDAMN DAY\nOF WINTER BREAK", (WHITE, (0.5, 0.85, 1.0), YEL), cuts=(0.25, 0.55))
        cam_key(c, 1, (0, -14, 6.5), (0, 2, 3.5), lens=22); cam_key(c, N, (0, -7.5, 4.6), (0, 0, 4.2), lens=26)

    elif name == "chair":
        pool_hall(); g, _ = chair((0, 1.5, 0), 0, with_dale=False)
        D = dale((0, 0, 0), 0, sit=False)
        K(D["root"], "location", 1, (0, -0.3, 0)); K(D["root"], "location", f(0.4), (0, -0.3, 0)); K(D["root"], "location", f(0.55), (0, 0.6, 2.0))
        K(D["root"], "location", f(0.7), (0, 1.6, 3.6)); K(D["root"], "location", f(0.78), (0, 1.6, 3.35))
        K(D["root"], "rotation_euler", f(0.4), (R(-40), 0, 0)); K(D["root"], "rotation_euler", f(0.78), (0, 0, 0))
        for lp in D["legs"]: K(lp, "rotation_euler", f(0.72), (0, 0, 0)); K(lp, "rotation_euler", f(0.78), (R(85), 0, 0))
        for k in range(3):
            T = teen(k, (-0.7 + k * 0.7, -1.2, 0), 0); arms(T, 1, l=(80, 0), r=(80, 0))
            K(T["root"], "location", f(0.4), (-0.7 + k * 0.7, -1.2, 0)); K(T["root"], "location", f(0.6), (-0.7 + k * 0.7, -0.2, 0.4 + k * 0.2))
            expr(T, f(0.45), eyes="closed", mouth="open")
        tt = text("2 SIZES\nTOO SMALL", 0.26, RED, (1.3, -0.6, 2.5), extrude=0.02); appear_at(tt, f(0.08)); hide_from(tt, f(0.4))
        caps3("A RED TANK TOP\nTWO SIZES TOO SMALL", "A TALL\nWHITE CHAIR", "THREE TEENAGERS\nTO PUSH HIM UP", (RED, WHITE, YEL), cuts=(0.3, 0.45))
        cam_key(c, 1, (1.2, -7.5, 3.0), (0.3, 0, 1.8), lens=26); cam_key(c, f(0.4), (1.0, -8.0, 3.2), (0.2, 0, 2.0), lens=26)
        cam_key(c, N, (2.5, -7.5, 3.8), (0, 1.0, 3.2), lens=24)

    elif name == "wavepool":
        pool_hall(pool=True)
        wv = empty("wave", None, (0, 7, 0)); box((14, 2.0, 2.2), DEEP, (0, 0, 1.0), wv); box((14, 0.6, 0.35), FOAM, (0, -0.9, 2.2), wv)
        m = facebits(wv, (0, -1.02, 1.2), s=2.2, brow="angry")
        K(wv, "location", 1, (0, 7, -1.5)); K(wv, "location", f(0.18), (0, 7, 0)); K(wv, "location", f(0.35), (0, 5.5, 0.4))
        mouth_go(m, f(0.2), f(0.5), rate=5)
        snk = empty("snack", None, (-5.5, -2.5, 0)); box((3.2, 1.2, 1.2), (0.9, 0.3, 0.25), (0, 0, 0.6), snk); box((3.4, 1.5, 0.12), YEL, (0, 0, 2.8), snk)
        for x in (-1.5, 1.5): box((0.1, 0.1, 2.2), WHITE, (x, 0, 1.7), snk)
        sign("SNACK BAR", (0, 0, 3.2), size=(2.4, 0.1, 0.5), color=WHITE, tcol=RED, tsize=0.3, parent=snk)
        for k in range(5):
            P = dad(k, (0, 0, 0), 160 + k * 15)
            st = (-3 + k * 1.6, 6.2, 1.5); en = (-6.4 + k * 0.7, -2.3, 1.2)
            K(P["root"], "location", 1, st); K(P["root"], "location", f(0.35), st)
            K(P["root"], "location", f(0.5), ((st[0] + en[0]) / 2, 2.0, 6.0)); K(P["root"], "location", f(0.65), en)
            K(P["root"], "rotation_euler", f(0.35), (0, 0, R(180))); K(P["root"], "rotation_euler", f(0.6), (R(360), R(40), R(180)))
        caps3("THE WAVE POOL\nIS ALIVE", "IT GETS\nBORED", "LIKE A PISSED-OFF\nBOUNCER", ((0.5, 0.85, 1.0), WHITE, RED), cuts=(0.2, 0.45))
        cam_key(c, 1, (3, -9, 4.5), (0, 5, 1.5), lens=22); cam_key(c, N, (2, -8.5, 4.5), (-3, 1, 2.0), lens=22)

    elif name == "lazyriver":
        pool_hall(pool=False)
        rv = empty("river", None, (0, 3, 0))
        for k in range(5): box((2.4, 1.6, 0.25), WATER, (-5 + k * 2.3, 0.2 * math.sin(k), 0.12), rv, rot=(0, 0, R(8 * math.sin(k))))
        for k in range(5): box((2.4, 0.2, 0.5), (0.7, 0.7, 0.72), (-5 + k * 2.3, 0.9, 0.25), rv)
        m = facebits(rv, (0.2, -0.85, 0.45), s=1.6, brow="sad")
        expr_lid = box((0.9, 0.06, 0.1), BLACK, (0.2, -0.9, 0.62), rv)
        for k in range(4):
            tb = cyl(0.45, 0.2, [YEL, SLIDE1, SLIDE2, (0.9, 0.3, 0.6)][k], (-4 + k * 2.4, 3.2, 0.35), verts=12)
        tv = empty("tv", None, (3.4, 5.0, 0)); box((0.1, 0.1, 0.8), BLACK, (0, 0, 0.4), tv)
        box((1.5, 0.3, 1.0), (0.15, 0.15, 0.18), (0, 0, 1.3), tv); scr = box((1.3, 0.05, 0.8), (0.4, 0.7, 0.95), (0, -0.16, 1.3), tv)
        text("ZZZ", 0.4, WHITE, (1.6, 3.0, 1.6), extrude=0.02)
        caps3("THE LAZY\nRIVER", "JUST STOPS AND\nWATCHES TV", "THE WORTHLESS\nBASTARD", (WATER, WHITE, RED), cuts=(0.25, 0.6))
        cam_key(c, 1, (-1.5, -5.5, 3.0), (0.2, 2.5, 0.6), lens=26); cam_key(c, N, (0.5, -4.5, 2.4), (0.3, 2.5, 0.6), lens=28)

    elif name == "jeans":
        pool_hall(pool=False); slide_tower((5, 7, 0))
        box((5, 4, 0.1), WATER, (0, 0.5, 0.05))
        P = person("jeans", shirt=(0.9, 0.9, 0.92), pants=JEAN, hat=None, belly=True, mustache=True)
        blob = ball((1.0, 1.0, 1.0), JEAN, (0, 0, -0.3), P["hips"]); expr(P, f(0.45), eyes="wide", mouth="open")
        K(P["root"], "location", 1, (3.2, 4.0, 4.8)); K(P["root"], "location", f(0.25), (0.5, 1.2, 0.6))
        K(blob, "scale", f(0.25), (1.0, 1.0, 0.7)); K(blob, "scale", f(0.55), (2.6, 2.4, 1.8))
        for lp in P["legs"]: K(lp, "rotation_euler", f(0.25), (R(85), 0, 0))
        w = text("400 LBS", 0.5, YEL, (-1.3, 0.4, 2.3), extrude=0.03); appear_at(w, f(0.62))
        sparks(f(0.25), f(0.25) + 30, (0.5, 1.2, 0.5), n=25, color=FOAM, spread=2.2)
        caps3("DOWN THE SLIDE\nIN BLUE JEANS", "THE JEANS FILL\nUP WITH WATER", "FOUR HUNDRED\nDAMN POUNDS", (JEAN, (0.5, 0.85, 1.0), YEL), cuts=(0.25, 0.55))
        cam_key(c, 1, (-1.0, -6.5, 3.6), (1.5, 2.5, 2.4), lens=24); cam_key(c, N, (-0.4, -5.0, 2.6), (0.4, 1.2, 1.5), lens=26)

    elif name == "whistle":
        pool_hall(); g, D = chair((0, 0, 0), 0)
        wg, wm = whistle((0, 0, 0), 0.35)
        wg.parent = D["hands"][1]; wg.location = (0, -0.1, -0.05)
        arms(D, 1, r=(0, 10)); arms(D, f(0.05), r=(150, 0)); expr(D, f(0.08), eyes="closed")
        K(wg, "scale", f(0.3), (0.35,) * 3); K(wg, "scale", f(0.38), (0.6,) * 3)
        expr(D, f(0.32), eyes="wide"); mouth_go(wm, f(0.32), f(0.7), rate=3)
        K(D["root"], "rotation_euler", f(0.32), (0, 0, 0)); K(D["root"], "rotation_euler", f(0.4), (R(-20), 0, 0))
        for k in range(4):
            wl = text(")", 0.5, WHITE, (0.4 + k * 0.3, -1.2, 5.6), rot=(R(90), 0, 0), extrude=0.02); appear_at(wl, f(0.34 + k * 0.03)); hide_from(wl, f(0.7))
        b = bubble("TWEEEEEET,\nBITCH.", (-0.35, -1.2, 5.95), col=RED, w=1.2, h=0.5, ts=0.16); appear_at(b, f(0.4))
        caps3("DALE BLOWS\nHIS WHISTLE", "THE WHISTLE\nBLOWS BACK", "THE MOUTHY\nLITTLE SHIT", (WHITE, ORNG, RED), cuts=(0.3, 0.6))
        cam_key(c, 1, (0.5, -5.0, 5.4), (0.2, 0, 5.2), lens=30); cam_key(c, N, (0.3, -4.0, 5.6), (0.1, 0, 5.5), lens=30)

    elif name == "funnel":
        pool_hall(pool=False, exp=0.58)
        fn = empty("funnel", None, (0, 5, 0)); cone(4.5, 1.0, 4.0, YEL, (0, 0, 4.5), fn, rot=(R(-70), 0, 0), verts=16)
        cyl(1.0, 3, YEL, (0, 1.5, 2.0), fn, verts=12)
        m = facebits(fn, (0, -2.6, 5.4), s=5.0, brow="angry", mouth_w=0.35)
        mouth_go(m, f(0.2), f(0.8), rate=10, amt=5)
        sw = empty("swirl", None, (0, 3.5, 5.5))
        for k in range(8): box((0.4, 0.05, 0.1), FOAM, (math.cos(k * 0.78) * 1.5, 0, math.sin(k * 0.78) * 1.5), sw)
        K(sw, "rotation_euler", 1, (0, 0, 0), "LINEAR"); K(sw, "rotation_euler", N, (0, R(720), 0), "LINEAR")
        for k in range(2):
            t = text("FLUSH.", 0.7, (0.2, 0.45, 1.0), (-1.4 + k * 2.6, -3.5, 7.6 - k * 4.4), extrude=0.04); appear_at(t, f(0.3 + k * 0.2))
        caps3("THE BIG\nFUNNEL SLIDE", "FLUSH,\nFLUSH", "LIKE A\nGODDAMN THREAT", (YEL, (0.4, 0.7, 1.0), RED), cuts=(0.25, 0.6))
        cam_key(c, 1, (0, -10, 3.0), (0, 3, 5.5), lens=22); cam_key(c, N, (0, -7, 3.5), (0, 3, 5.8), lens=22)

    elif name == "bigwave":
        # first half: indoors, huge wave shoves the chair out the EXIT; second half: out on the parkway toward the mountains
        fc = f(0.45)
        pool_hall(pool=True)
        box((3, 0.5, 4), WALLC, (-10, -6, 2)); box((3, 0.5, 4), WALLC, (-4.5, -6, 2)); box((8.5, 0.5, 1.5), WALLC, (-7.25, -6, 4.75))
        sign("EMERGENCY\nEXIT", (-7.25, -5.6, 4.4), size=(2.2, 0.05, 0.7), color=RED, tcol=WHITE, tsize=0.24)
        clk = text("2:00", 0.6, RED, (4, 13.5, 8.5), extrude=0.03)
        wv = empty("wave", None, (0, 9, 0)); box((20, 3, 7), DEEP, (0, 0, 3.5), wv); box((20, 1.5, 1.0), FOAM, (0, -1.2, 7.0), wv)
        K(wv, "location", 1, (0, 12, -6)); K(wv, "location", f(0.12), (0, 10, 0)); K(wv, "location", fc - 2, (0, 1, 0))
        g, D = chair((0, 0, 0), 0); expr(D, f(0.1), eyes="wide", mouth="huge")
        K(g, "location", 1, (-3, 2, 0)); K(g, "location", f(0.15), (-3, 2, 0)); K(g, "location", f(0.3), (-7.25, -3, 1.5)); K(g, "location", fc - 2, (-7.25, -9, 1.5))
        K(g, "rotation_euler", f(0.15), (0, 0, 0)); K(g, "rotation_euler", fc - 2, (R(-15), R(10), 0))
        # outside
        road = empty("outside", None, (200, 200, 0))
        box((8, 400, 0.05), ROAD, (0, 0, 0.02), road); plane((300, 400), (0.35, 0.5, 0.3), (0, 0, 0), parent=road)
        for k in range(40): box((0.15, 1.5, 0.03), YEL, (0, -190 + k * 10, 0.05), road)
        sign("PARKWAY", (5.5, -180, 3), size=(2.6, 0.1, 0.8), color=(0.1, 0.45, 0.2), tcol=WHITE, tsize=0.4, parent=road)
        for k in range(8):
            box((2.5, 2, 2 + (k % 3)), [(0.9, 0.4, 0.3), (0.4, 0.5, 0.9), YEL][k % 3], (-8 if k % 2 else 8, -170 + k * 12, 1.2), road)
        for k in range(6): cone(25, 1, 30, (0.3, 0.42, 0.5), (-60 + k * 25, 120, 15), road, verts=6)
        w2 = empty("w2", None, (0, 0, 0)); box((10, 4, 5), DEEP, (0, 0, 2.5), w2); box((10, 2, 1), FOAM, (0, -1.5, 5), w2)
        K(w2, "location", fc, (200, 30, 0), "LINEAR"); K(w2, "location", N, (200, 110, 0), "LINEAR")
        g2, D2 = chair((0, 0, 0), 180); expr(D2, 1, eyes="wide", mouth="huge"); g2.parent = w2; g2.location = (0, 0.5, 5.0)
        appear_at(road, fc, pop=False); appear_at(w2, fc, pop=False)
        caps3("TWO O'CLOCK,\nONE HUGE WAVE", "OUT THE\nEMERGENCY EXIT", "UP INTO THE\nSMOKY MOUNTAINS", (WHITE, RED, (0.6, 0.8, 1.0)), cuts=(0.2, 0.5))
        cam_key(c, 1, (6, -1, 6), (-5, -2, 2.5), lens=22); cam_key(c, fc - 1, (5, -2, 6), (-7, -6, 2.5), lens=22, kind="CONSTANT")
        for fr in list(range(fc, N, 3)) + [N]:
            t = (fr - fc) / max(1, N - fc); yy = 30 + 80 * t; cam_key(c, fr, (210, yy - 18, 7), (200, yy + 8, 5), lens=24)

    elif name == "bear":
        mountains(); plane((200, 200), (0.3, 0.55, 0.8), (0, 0, 0.6))
        trees(50, (-30, 30), (8, 50), seed=2)
        g, D = chair((0, 0, 0), 20, s=0.9); K(g, "location", 1, (-2.5, 2, 0.3)); K(g, "location", N, (1.0, 3, 0.3))
        nd = empty("noodle", None, (2.5, -0.5, 0.7)); cyl(0.2, 3.2, NOODLE, (0, 0, 0), nd, rot=(0, R(90), 0), verts=10)
        bg, bm = bear((0, 0, 0.1), 200, 0.9); bg.parent = nd
        hop(nd, 1, N, h=0.08, rate=14)
        mouth_go(bm, f(0.55), f(0.85), rate=4)
        b = bubble("OH HONEY,\nNO.", (1.8, -2.0, 3.6), col=(0.8, 0.1, 0.5), w=1.6, h=0.75, ts=0.28); appear_at(b, f(0.6))
        caps3("A BLACK BEAR ON\nA POOL NOODLE", "LOOKS AT\nTHE TANK TOP", "OH HONEY,\nNO", (WHITE, RED, NOODLE), cuts=(0.3, 0.55))
        cam_key(c, 1, (0.5, -9, 4.0), (0.5, 2, 2.6), lens=26); cam_key(c, N, (2.0, -7.5, 3.5), (2.0, 1, 2.4), lens=28)

    elif name == "skihill":
        mountains(snow=True)
        hill = empty("hill", None, (0, 10, 0)); box((60, 40, 0.5), SNOW, (0, 0, 0), hill, rot=(R(-14), 0, 0))
        trees(18, (-20, -6), (4, 30), seed=5); trees(18, (6, 20), (4, 30), seed=6)
        g, D = chair((0, 0, 0), -20, s=0.9); K(g, "location", 1, (-1.5, 1.0, 8)); K(g, "location", f(0.08), (-1.5, 1.0, 0.0))
        K(g, "rotation_euler", f(0.08), (0, R(-8), R(-20)))
        puff((-1.5, 0.5, 0.3), f(0.08), n=8, col=SNOW, size=0.8)
        fam = []
        for k in range(4):
            x = 1.3 + k * 1.1; tb = cyl(0.55, 0.3, [(0.1, 0.1, 0.12), RED, (0.2, 0.4, 0.9), YEL][k], (x, -0.6 + k * 0.2, 0.15), verts=14)
            P = person(f"fam{k}", shirt=[(0.2, 0.3, 0.7), (0.8, 0.2, 0.5), (0.3, 0.7, 0.4), ORNG][k], pants=(0.15, 0.15, 0.2), hat=None,
                       belly=k == 0, mustache=k == 0, hair=[BROWN, (0.9, 0.75, 0.3), BROWN, (0.15, 0.1, 0.05)][k])
            for lp in P["legs"]: lp.rotation_euler = (R(80), 0, 0)
            sc = 1.0 if k < 2 else 0.7; P["root"].scale = (sc,) * 3; P["root"].location = (x, -0.6 + k * 0.2, -0.45 * sc); face(P, -30)
            box((0.9 * sc, 0.62 * sc, 0.3 * sc), [(0.9, 0.2, 0.2), (0.2, 0.5, 0.9), (0.9, 0.2, 0.2), YEL][k], (0, 0, 0.9 * sc + 0.36 * sc), P["neck"])
            fam.append(P)
        talk(fam[0], f(0.35), f(0.75))
        b = bubble("IS THIS THE LINE\nFOR THE FUNNEL SLIDE?", (1.6, -1.6, 3.0), col=INK, w=2.2, h=0.6, ts=0.14); appear_at(b, f(0.38))
        caps3("DROPPED ON\nA SKI HILL", "A FAMILY IN\nSNOW TUBES", "THE\nDUMBASSES", (WHITE, (0.5, 0.8, 1.0), RED), cuts=(0.25, 0.6))
        cam_key(c, 1, (0.5, -8, 3.2), (0.5, 1, 2.4), lens=24); cam_key(c, N, (1.5, -7, 2.6), (1.6, 0, 1.6), lens=26)

    elif name == "paddle":
        mountains(snow=True)
        slope = empty("slope", None, (0, 0, 0)); box((30, 400, 0.5), SNOW, (0, 0, 0), slope)
        for k in range(40): x = (-6 if k % 2 else 6) + random.Random(k).uniform(-3, 3); cyl(0.15, 0.8, (0.4, 0.25, 0.12), (x, -150 + k * 8, 0.6), verts=6); cone(0.9, 0.05, 2.6, PINE, (x, -150 + k * 8, 2.0), verts=6)
        g, D = chair((0, 0, 0), 0)
        for fr in list(range(1, N, 3)) + [N]: K(g, "location", fr, (0, 40 - 80 * (fr - 1) / (N - 1), 0.2))
        wg, wm = whistle((0, 0, 0), 0.6); wg.parent = D["hands"][1]; wg.location = (0, -0.2, -0.5)
        for k, fr in enumerate(range(1, N, 12)): arms(D, fr, r=(60 if k % 2 else 10, 20))
        mouth_go(wm, f(0.1), N, rate=4)
        b = bubble("THIS IS\nBULLSHIT, DALE.", (0, 0, 0), col=RED, w=1.8, h=0.7, ts=0.2); b.parent = g; b.location = (-1.4, -0.3, 4.4)
        caps3("DALE PADDLES\nDOWN THE MOUNTAIN", "WITH THE\nWHISTLE", "IT BITCHES THE\nWHOLE DAMN WAY", (WHITE, ORNG, RED), cuts=(0.3, 0.55))
        for fr in list(range(1, N, 3)) + [N]:
            yy = 40 - 80 * (fr - 1) / (N - 1); cam_key(c, fr, (1.8, yy - 6, 4.6), (0, yy, 3.9), lens=26)

    elif name == "surf":
        pool_hall(pool=True)
        box((12, 0.5, 6), WALLC, (-9, -8, 3)); box((12, 0.5, 6), WALLC, (9, -8, 3)); box((6, 0.5, 2.5), WALLC, (0, -8, 4.75))
        sign("FRONT DOORS", (0, -7.6, 4.4), size=(3, 0.05, 0.5), color=(0.1, 0.3, 0.7), tcol=WHITE, tsize=0.25, rot=(0, 0, R(180)))
        for x in (-1, 1):
            dr = empty("door", None, (x * 3, -8, 0)); box((1.5, 0.1, 3.4), (0.6, 0.85, 1.0), (-x * 0.75, 0, 1.7), dr)
            K(dr, "rotation_euler", f(0.12), (0, 0, 0)); K(dr, "rotation_euler", f(0.18), (0, 0, R(x * 95)))
        wv = empty("wave", None, (0, -9, 0)); box((6, 2.5, 3.5), DEEP, (0, 0, 1.75), wv); box((6, 1.2, 0.6), FOAM, (0, 0.6, 3.6), wv)
        K(wv, "location", 1, (0, -14, 0)); K(wv, "location", f(0.4), (0, 4, -2.5))
        g, D = chair((0, 0, 0), 180); expr(D, 1, eyes="wide")
        K(g, "location", 1, (0, -14, 3.5)); K(g, "location", f(0.4), (0, 4, 0.0)); K(g, "rotation_euler", 1, (R(20), 0, R(180))); K(g, "rotation_euler", f(0.4), (0, 0, R(180)))
        arms(D, f(0.42), l=(170, 20), r=(170, 20)); expr(D, f(0.45), eyes="normal", mouth="open")
        for k in range(16):
            sx = -1 if k % 2 else 1; P = dad(k, (sx * (6 + (k // 2) % 3 * 1.3), -2 + (k // 6) * 2.5 + (k % 3) * 0.6, 0), 90 * sx)
            hop(P["root"], f(0.45), N, h=0.35, rate=6, phase=k % 4); arms(P, f(0.45), l=(160, 20), r=(160, 20))
        confetti(f(0.45), N, (0, 3, 6), n=60)
        cg = text("COAST GUARD", 0.5, YEL, (0, 1, 6.2), rot=(R(90), 0, R(180)), extrude=0.03); appear_at(cg, f(0.6))
        caps3("SURFS BACK IN\nTHE FRONT DOORS", "400 PEOPLE\nCHEER", "THE GODDAMN\nCOAST GUARD", (WHITE, YEL, RED), cuts=(0.35, 0.6))
        cam_key(c, 1, (2, 14, 6.5), (0, -5, 2.5), lens=22); cam_key(c, N, (1, 12, 5.5), (0, 1, 3.2), lens=22)

    elif name == "rescue":
        pool_hall(pool=False); slide_tower((10, 12, 0)); box((5, 4, 0.1), WATER, (2.5, 3.5, 0.05))
        P = person("jeans", shirt=(0.9, 0.9, 0.92), pants=JEAN, hat=None, belly=True, mustache=True)
        ball((1.0, 1.0, 1.0), JEAN, (0, 0, -0.3), P["hips"]).scale = (2.6, 2.4, 1.8)
        for lp in P["legs"]: lp.rotation_euler = (R(85), 0, 0)
        P["root"].location = (2.5, 3.5, 0.6); expr(P, 1, eyes="wide")
        fk = forklift((0, 0, 0), 90); K(fk, "location", 1, (-6, 0.5, 0)); K(fk, "location", f(0.35), (-6, 0.5, 0)); K(fk, "location", N, (-8.5, 0.5, 0))
        D = dale((-1.2, 1.5, 0), -90); arms(D, 1, l=(80, 0), r=(80, 0)); K(D["root"], "rotation_euler", f(0.2), (R(-20), 0, R(-90)))
        K(D["root"], "location", f(0.35), (-1.2, 1.5, 0)); K(D["root"], "location", N, (-3.6, 1.2, 0))
        rope = box((1, 0.06, 0.06), (0.85, 0.75, 0.4), (0, 0, 0))
        K(rope, "location", 1, (-2.0, 1.2, 1.3)); K(rope, "scale", 1, (9.0, 0.06, 0.06)); K(rope, "location", f(0.35), (-2.0, 1.2, 1.3))
        K(rope, "location", N, (-3.0, 1.2, 1.2)); K(rope, "scale", N, (11.0, 0.06, 0.06))
        K(P["root"], "location", f(0.35), (2.5, 3.5, 0.6)); K(P["root"], "location", f(0.6), (2.5, 3.3, 0.6)); K(P["root"], "location", N, (0.8, 1.6, 0.0))
        t = text("HEAVE", 0.4, YEL, (-2.0, 1.0, 3.6), extrude=0.02); appear_at(t, f(0.25))
        caps3("ONE REAL\nRESCUE", "A ROPE,\nBOTH HANDS", "AND A\nFORKLIFT", (WHITE, YEL, (0.98, 0.75, 0.05)), cuts=(0.3, 0.6))
        cam_key(c, 1, (-2.5, -12, 4.5), (-2.5, 1.5, 1.6), lens=22); cam_key(c, N, (-3.5, -12.5, 4.5), (-3.5, 1.5, 1.6), lens=22)

    elif name == "manager":
        pool_hall(pool=False)
        P = pelican((1.0, 0.5, 0), 20); yap(P, f(0.05), f(0.7))
        D = dale((-1.2, 0.0, 0), -30, whistle=True)
        pl = sign("EMPLOYEE\nOF THE MONTH", (0, 0, 0), size=(1.6, 0.08, 1.0), color=(0.95, 0.85, 0.35), tcol=INK, tsize=0.2)
        K(pl, "location", 1, (0.2, -0.4, -2)); K(pl, "location", f(0.55), (0.2, -0.4, -2)); K(pl, "location", f(0.6), (0.2, -0.4, 3.4))
        b = bubble("WORST SHIFT\nI'VE EVER SEEN.", (0.7, -0.8, 3.4), col=RED, w=1.9, h=0.7, ts=0.2); appear_at(b, f(0.15)); hide_from(b, f(0.55))
        nb = text("NOBODY ELSE\nSHOWED UP", 0.25, WHITE, (-1.6, 0.6, 4.2), extrude=0.02); appear_at(nb, f(0.72))
        caps3("THE MANAGER,\nA PELICAN IN KHAKIS", "EMPLOYEE OF\nTHE MONTH", "THE CHEAP\nSON OF A GUN", (WHITE, YEL, RED), cuts=(0.3, 0.6))
        cam_key(c, 1, (0, -6.5, 2.8), (0, 0, 2.2), lens=26); cam_key(c, N, (0, -5.5, 2.8), (0, 0, 2.5), lens=26)

    elif name == "six":
        pool_hall(pool=True, exp=0.5)
        clk = text("6:00 PM", 0.7, (1.0, 0.6, 0.2), (0, 13.5, 9), extrude=0.03)
        D = dale((0, 0, 0), 0); wg, wm = whistle((0, 0, 0), 0.5)
        wg.parent = D["hands"][1]; wg.location = (0, -0.2, -0.3)
        arms(D, 1, r=(0, 10)); arms(D, f(0.2), r=(80, -10))
        mouth_go(wm, f(0.45), f(0.75), rate=4)
        b = bubble("SEE YOU TOMORROW,\nFATASS.", (0.5, -0.9, 3.2), col=RED, w=2.2, h=0.6, ts=0.18); appear_at(b, f(0.45))
        expr(D, f(0.5), eyes="closed")
        caps3("AT SIX", "DALE TAKES OFF\nTHE WHISTLE", "SEE YOU\nTOMORROW, FATASS", ((1.0, 0.6, 0.2), WHITE, RED), cuts=(0.15, 0.45))
        cam_key(c, 1, (0, -6.5, 2.8), (0, 0, 2.2), lens=26); cam_key(c, N, (0.3, -4.2, 2.6), (0.3, 0, 2.5), lens=28)

    elif name == "morning":
        pool_hall(pool=True, exp=0.66); g, _ = chair((0, 1.0, 0), 0, with_dale=False)
        sun = text("7:00 AM", 0.6, YEL, (0, 13.5, 9), extrude=0.03)
        for k in range(3):
            T = teen(k, (-0.9 + k * 0.9, -0.6, 0), 0); arms(T, f(0.3), l=(80, 0), r=(80, 0))
            K(T["root"], "rotation_euler", f(0.3), (0, 0, 0)); K(T["root"], "rotation_euler", f(0.4), (R(-15), 0, 0))
        caps3("NEXT\nMORNING", "THREE\nTEENAGERS", "READY\nTO PUSH", (YEL, WHITE, RED), cuts=(0.3, 0.55))
        cam_key(c, 1, (0, -9, 3.5), (0, 0.5, 2.5), lens=24); cam_key(c, N, (0, -6.5, 3.0), (0, 0.5, 2.6), lens=26)

    h.finalize_caps()
    bpy.context.scene.frame_set(1)
    return N


if __name__ == "__main__":
    k = int(sys.argv[1]); N = int(sys.argv[2]); out = sys.argv[3]
    build(SHOTS[k][1], N)
    from kit import render_frames
    render_frames(out, N)
