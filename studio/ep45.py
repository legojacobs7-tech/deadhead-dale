"""Episode 45: Level Four (random pick 2026-12-06-A)."""
import sys, random, math
sys.path.insert(0, "/home/claude/deadhead-dale/studio")

S = ["Dale walks out of the mall in Knoxville with one shopping bag and no goddamn clue where he parked.",
     "The garage has six levels, and every damn one of them looks exactly the same.",
     "He hits the panic button on his keys, and from somewhere far away, his truck yells, Marco.",
     "Dale yells, Polo. The truck yells back, colder, dumbass.",
     "On level two, every minivan in the row honks at once just to screw with him, the lying little shits.",
     "On level three, a family has been hunting for their Honda since Thanksgiving. They've got a campfire going and a dog they adopted out here.",
     "The dad draws Dale a map on a napkin. It's just a circle that says, fuck it.",
     "So Dale takes the stairs, and the stairs keep going. Level nine. Level forty. Level two hundred, and it's snowing.",
     "At the very top, a bearded old man in a robe sits cross-legged on the hood of a Buick, glowing like hell.",
     "He says, my son, the car is never lost. You are lost. Also, it's on level four, you absolute turd.",
     "Back on level four, Dale's spot is empty except for a note: went to the food court, you took too goddamn long.",
     "He finds his truck in line at the pretzel place, ordering a large, the greedy chrome hog.",
     "They have it out by the fountain. Fifteen years, the truck says, and Dale has never once remembered where the hell he left it.",
     "Dale says sorry. The truck says sorry. The pretzel guy cries into the cheese, and the mall walkers slow-clap like jackasses.",
     "At the exit, the ticket says four hundred bucks for four days, and the gate arm goes up halfway and laughs at him, the skinny little prick.",
     "Ten miles down the road, Dale realizes he left his shopping bag at the pretzel place, goddamn it.",
     "So he drives back, parks without looking at a single sign, and heads inside to get it."]

SHOTS = [(i, n) for i, n in enumerate(['exit', 'levels', 'panic', 'polo', 'minivans', 'family', 'napkin', 'stairs', 'guru',
                                        'lost', 'note', 'pretzel', 'fountain', 'sorry', 'gate', 'road', 'back'])]

SFX = {"exit": [(0.05, "exitdoor", 0.4), (0.4, "steps", 0.35)],
       "levels": [(0.3, "whoosh", 0.25), (0.75, "buzz", 0.25)],
       "panic": [(0.2, "beep", 0.4), (0.4, "panicalarm", 0.9)],
       "polo": [(0.45, "horn", 0.35), (0.8, "scratch", 0.3)],
       "minivans": [(0.1, "vanhonks", 0.9), (0.55, "vanhonks", 0.8)],
       "family": [(0.05, "campfire", 0.9), (0.6, "bark", 0.4)],
       "napkin": [(0.2, "pageflip", 0.4), (0.8, "rimshot", 0.3)],
       "stairs": [(0.05, "steps", 0.4), (0.45, "steps", 0.4), (0.75, "westwind", 0.6)],
       "guru": [(0.1, "choir", 0.9), (0.6, "snowsteps", 0.3)],
       "lost": [(0.2, "organ", 0.3), (0.82, "trombone", 0.3)],
       "note": [(0.1, "snowsteps", 0.0), (0.2, "gasp", 0.35), (0.5, "pageflip", 0.35)],
       "pretzel": [(0.1, "crowd", 0.4), (0.55, "cha", 0.3), (0.8, "burp", 0.3)],
       "fountain": [(0.05, "bottlerain", 0.4), (0.6, "sob", 0.3)],
       "sorry": [(0.3, "sob", 0.4), (0.65, "slowclap", 0.6)],
       "gate": [(0.1, "receipt", 0.5), (0.45, "gatearm", 0.9), (0.6, "laugh", 0.4)],
       "road": [(0.05, "horn", 0.25), (0.6, "ding", 0.25), (0.75, "gasp", 0.35)],
       "back": [(0.1, "whoosh", 0.3), (0.5, "slam", 0.35), (0.8, "steps", 0.35)]}
for _k in list(SFX):
    SFX[_k] = [x for x in SFX[_k] if x[2] > 0]

INK = (0.08, 0.08, 0.1); GOLD = (0.95, 0.75, 0.15); RED = (0.85, 0.12, 0.1); BLUE = (0.2, 0.35, 0.8)
CONC = (0.62, 0.62, 0.6); CONCD = (0.5, 0.5, 0.49); YEL = (0.98, 0.8, 0.1); GREEN = (0.15, 0.55, 0.3)
ORANGE = (0.95, 0.45, 0.05); PINK = (0.95, 0.5, 0.65); SNOW = (0.95, 0.96, 0.98); TAN = (0.85, 0.65, 0.35)
MALLF = (0.86, 0.84, 0.8); TRUCK = (0.75, 0.1, 0.08)


def build(name, N):
    import bpy
    from kit import (reset, person, cam_key, arms, walk, expr, talk, face, appear_at, hide_from, K, box, ball, mat,
                     cyl, cone, plane, text, empty, R, WHITE, BLACK, SKIN, BOOT, BROWN, MOUTH, PLAID, sign, confetti,
                     semi, car, outdoor, cry)
    c = None
    f = lambda x: max(1, int(round(1 + x * (N - 1))))

    caps = []
    _appear = appear_at

    def appear_at(o, fr, pop=True):
        o["_fin"] = fr; _appear(o, fr, pop)

    def cap(body, size, col, slot=0):
        w = empty("cap", None, (0, 0, 0))
        t = text(body, 1.0, col, (0, 0, 0), w, rot=(0, 0, 0), extrude=0.05)
        text(body, 1.0, BLACK, (0.06, -0.06, -0.04), t, rot=(0, 0, 0), extrude=0.05)
        lines = body.split("\n")
        caps.append((w, t, max(len(l) for l in lines), size, 0.58 - slot * 0.32))
        return t

    def finalize_caps():
        sc = bpy.context.scene; cam = sc.camera
        for w, t, ml, size, yrel in caps:
            sc.frame_set(int(t.get("_fin", 1))); hh = 18.0 / cam.data.lens
            s = min(0.25 if size >= 0.3 else 0.19, 2.1 / ml) * hh
            w.parent = cam; w.location = (0, yrel * hh, -1.0); w.scale = (s, s, s)
        sc.frame_set(1)

    def capseq(items):
        for body, col, a, b in items:
            t = cap(body, 0.45, col); appear_at(t, f(a))
            if b: hide_from(t, f(b))

    def caps3(a, b, c3, cols, cuts=(0.33, 0.66)):
        it = [(a, cols[0], 0.03, cuts[0] if (b or c3) else None)]
        if b: it.append((b, cols[1], cuts[0] + 0.01, cuts[1] if c3 else None))
        if c3: it.append((c3, cols[2], cuts[1] + 0.01, None))
        capseq(it)

    def big(o, z):
        s_ = tuple(o["_s"]); return (s_[0], s_[1], s_[2] * z)

    def mouth_go(m, f0, f1, rate=4, amt=2.6):
        for fr in range(f0, f1, rate):
            K(m, "scale", fr, big(m, amt) if (fr // rate) % 2 == 0 else big(m, 1), "CONSTANT")
        K(m, "scale", f1, big(m, 1), "CONSTANT")

    def bubble(label, loc, col=INK, w=2.4, h=0.9, ts=0.26, rot=0):
        return sign(label, loc, size=(w, 0.08, h), color=WHITE, tcol=col, tsize=ts, rot=(0, 0, R(rot)))

    # ---------------------------------------------------------------- characters / props
    def dale(loc=(0, 0, 0), rot=0, bag=True):
        D = person("dale"); D["root"].location = loc; face(D, rot)
        if bag:
            b = empty("bag", D["hands"][0], (0, 0, -0.3)); box((0.45, 0.25, 0.5), WHITE, (0, 0, 0), b)
            box((0.3, 0.26, 0.12), (0.2, 0.45, 0.8), (0, 0, 0.05), b); D["bag"] = b
        return D

    def truck(loc, rot=0):
        g = semi(loc, rot=rot, trailer=False)
        fc = empty("tface", g, (0, 0, 0))
        eyes = []
        for x in (-0.55, 0.55):
            box((0.5, 0.05, 0.45), WHITE, (x, -1.37, 2.6), fc); eyes.append(box((0.2, 0.05, 0.22), BLACK, (x, -1.41, 2.55), fc))
        for x in (-0.55, 0.55): box((0.55, 0.05, 0.08), BLACK, (x, -1.38, 2.95), fc)
        m = box((1.2, 0.06, 0.12), MOUTH, (0, -3.07, 1.05), fc); m["_s"] = (1.2, 0.06, 0.12)
        return dict(root=g, mouth=m, eyes=eyes)

    def minivan(loc, rot=0, col=(0.6, 0.6, 0.65)):
        g = empty("van", None, loc); g.rotation_euler = (0, 0, R(rot))
        box((2.1, 4.6, 1.5), col, (0, 0, 1.05), g); box((2.12, 3.2, 0.55), (0.5, 0.7, 0.85), (0, 0.4, 1.45), g)
        for x in (-0.6, 0.6): box((0.4, 0.06, 0.2), (1, 0.95, 0.6), (x, -2.31, 1.0), g)
        for x in (-1.05, 1.05):
            for y in (-1.5, 1.5): cyl(0.4, 0.3, BLACK, (x, y, 0.4), g, rot=(0, R(90), 0))
        return g

    def garage(level=4, bg=(0.3, 0.32, 0.36), lights=True, spots=True):
        reset(bg)
        plane((80, 80), CONC)
        box((80, 80, 0.4), CONCD, (0, 0, 4.6))
        for x in range(-24, 25, 8):
            for y in range(-8, 40, 10):
                box((0.8, 0.8, 4.4), (0.72, 0.72, 0.7), (x, y, 2.2))
                box((0.82, 0.82, 0.6), YEL, (x, y, 0.3))
        if spots:
            for x in range(-20, 21, 3): box((0.12, 5.0, 0.01), WHITE, (x, 4.0, 0.01))
        if lights:
            for x in range(-20, 21, 8):
                for y in range(-4, 40, 8): box((1.6, 0.3, 0.1), (1, 1, 0.9), (x, y, 4.35))
        for x in (-16, 0, 16):
            sign("LEVEL %s" % level, (x, 11.6, 3.6), size=(2.2, 0.12, 0.8), color=BLUE, tcol=WHITE, tsize=0.4)

    def stairwell(level, loc, snow=False):
        g = empty("stair", None, loc)
        for k in range(10): box((2.4, 0.5, 0.3), CONC if not snow else SNOW, (0, k * 0.5, 0.15 + k * 0.3), g)
        box((0.1, 5.0, 3.0), (0.7, 0.7, 0.68), (-1.25, 2.4, 1.6), g)
        sign("LEVEL %s" % level, (1.6, 0.0, 2.6), size=(1.8, 0.1, 0.7), color=BLUE, tcol=WHITE, tsize=0.32, parent=g)
        return g

    def dog(loc, rot=0):
        g = empty("dog", None, loc); g.rotation_euler = (0, 0, R(rot))
        col = (0.6, 0.42, 0.22)
        ball((0.6, 1.1, 0.6), col, (0, 0, 0.75), g)
        for x in (-0.2, 0.2):
            for y in (-0.35, 0.35): box((0.14, 0.14, 0.5), col, (x, y, 0.25), g)
        hd = empty("dhead", g, (0, -0.6, 1.1))
        ball((0.5, 0.55, 0.45), col, (0, 0, 0), hd); box((0.25, 0.35, 0.2), (0.5, 0.33, 0.18), (0, -0.3, -0.08), hd)
        ball((0.1, 0.08, 0.08), BLACK, (0, -0.48, -0.02), hd)
        for x in (-0.12, 0.12): ball((0.07, 0.04, 0.07), BLACK, (x, -0.25, 0.1), hd)
        for x in (-0.22, 0.22): box((0.12, 0.08, 0.3), (0.4, 0.25, 0.12), (x, 0.05, 0.05), hd, rot=(0, R(x * 60), 0))
        cyl(0.05, 0.5, col, (0, 0.6, 0.95), g, rot=(R(-50), 0, 0), verts=6)
        return dict(root=g, head=hd)

    def campfire(loc, f0, f1):
        g = empty("fire", None, loc)
        for k in range(5): cyl(0.08, 1.0, BROWN, (0, 0, 0.1), g, rot=(R(90), 0, R(k * 36)), verts=6)
        fl = []
        for k, (x, y, h) in enumerate(((0, 0, 0.9), (0.2, 0.1, 0.6), (-0.2, -0.1, 0.7))):
            o = cone(0.25, 0, h, ORANGE if k else YEL, (x, y, 0.2 + h / 2), g, verts=6); fl.append(o)
        for k, fr in enumerate(range(f0, f1, 4)):
            for j, o in enumerate(fl): K(o, "scale", fr, (1, 1, 1.25 if (k + j) % 2 else 0.85))
        return g

    def guru(loc, rot=0):
        G = person("guru", shirt=WHITE, pants=WHITE, hat=None, belly=False, mustache=True, hair=(0.85, 0.85, 0.85))
        G["root"].location = loc; face(G, rot)
        box((0.6, 0.2, 0.5), (0.85, 0.85, 0.85), (0, -0.36, -0.02), G["neck"])        # beard
        for lp in G["legs"]: lp.rotation_euler = (R(-90), 0, R(20 if lp.location[0] > 0 else -20))
        arms(G, 1, l=(30, 40), r=(30, 40))
        halo = []
        for k in range(10):
            a = k / 10 * math.tau
            o = box((0.15, 0.15, 0.15), (1.0, 0.95, 0.5), (math.cos(a) * 0.9, 0.2, 2.3 + math.sin(a) * 0.9), G["root"])
            halo.append(o)
        return G

    def buick(loc, rot=0):
        g = car(loc, rot=rot, color=(0.35, 0.3, 0.45))
        text("BUICK", 0.2, (0.8, 0.8, 0.8), (0, -2.02, 0.8), g, extrude=0.01)
        return g

    def snowfall(n=70, seed=3, area=(14, 14), z=(0, 8), center=(0, 0)):
        rnd = random.Random(seed)
        for i in range(n):
            x = center[0] + rnd.uniform(-area[0] / 2, area[0] / 2); y = center[1] + rnd.uniform(-area[1] / 2, area[1] / 2)
            z0 = rnd.uniform(*z)
            o = box((0.08, 0.08, 0.08), SNOW, (x, y, z0))
            K(o, "location", 1, (x, y, z0 + 2), "LINEAR"); K(o, "location", N, (x + rnd.uniform(-0.5, 0.5), y, z0 - 4), "LINEAR")

    def foodcourt():
        reset((0.85, 0.85, 0.82))
        plane((80, 80), (0.88, 0.86, 0.8))
        for x in range(-30, 31, 2): box((0.03, 80, 0.01), (0.8, 0.78, 0.74), (x, 0, 0.005))
        box((80, 0.3, 10), MALLF, (0, 14, 5))
        st = empty("pretz", None, (0, 9, 0))
        box((8, 3, 3.2), (0.6, 0.35, 0.15), (0, 0, 1.6), st)
        box((8.4, 3.4, 0.4), (0.9, 0.7, 0.2), (0, 0, 4.6), st)
        sign("PRETZEL PALACE", (0, -1.8, 5.3), size=(6.0, 0.15, 1.1), color=(0.75, 0.45, 0.12), tcol=WHITE, tsize=0.55, parent=st)
        pz = empty("bigpretzel", st, (2.8, -1.8, 5.3))
        for k in range(3): cyl(0.4, 0.15, TAN, (math.cos(k * 2.1) * 0.35, 0, math.sin(k * 2.1) * 0.35), pz, rot=(R(90), 0, 0), verts=10)
        box((7.6, 0.4, 1.2), (0.95, 0.95, 0.9), (0, -1.6, 0.6), st)
        for x in (-12, 12):
            box((6, 3, 3.2), [(0.2, 0.5, 0.3), (0.7, 0.2, 0.2)][x > 0], (x, 9, 1.6))
            sign(["SUBS", "WOK"][x > 0], (x, 7.4, 3.6), size=(3.0, 0.15, 0.8), color=WHITE, tcol=INK, tsize=0.45)
        for (x, y) in ((-6, -4), (6, -4), (-10, 0), (10, 0)):
            cyl(0.9, 0.1, WHITE, (x, y, 1.0), verts=12); cyl(0.08, 1.0, GRAY_, (x, y, 0.5), verts=6)
        return st

    GRAY_ = (0.6, 0.6, 0.62)

    def pretzel_guy(loc, rot=0):
        P = person("pguy", shirt=(0.95, 0.8, 0.3), pants=(0.25, 0.25, 0.3), hat=None, belly=False, mustache=False,
                   hair=(0.2, 0.15, 0.1), apron=WHITE, tears=True)
        box((0.8, 0.75, 0.3), WHITE, (0, 0, 0.85), P["neck"])
        P["root"].location = loc; face(P, rot)
        return P

    def walkers(n, seed, x0, y0, dx=1.3):
        out = []
        rnd = random.Random(seed)
        for k in range(n):
            P = person("w%d" % k, shirt=rnd.choice([(0.6, 0.3, 0.8), (0.3, 0.7, 0.8), (0.9, 0.5, 0.6), (0.4, 0.8, 0.4)]),
                       pants=(0.3, 0.3, 0.6), hat=None, belly=rnd.random() < 0.5, mustache=False, hair=(0.85, 0.85, 0.85))
            for lp in P["legs"]: box((0.36, 0.48, 0.2), WHITE, (0, -0.06, -0.84), lp)
            P["root"].location = (x0 + k * dx, y0 + rnd.uniform(-0.3, 0.3), 0); face(P, 0)
            out.append(P)
        return out

    def clap(P, f0, f1, rate=5):
        for k, fr in enumerate(range(f0, f1, rate)):
            a = 18 if k % 2 else 2
            K(P["arms"][0], "rotation_euler", fr, (R(-80), 0, R(-a))); K(P["arms"][1], "rotation_euler", fr, (R(-80), 0, R(a)))

    # ---------------------------------------------------------------- shots
    if name == "exit":
        garage(level=1)
        box((14, 0.4, 4.4), MALLF, (0, -6.0, 2.2))
        sign("MALL ENTRANCE", (0, -6.3, 3.4), size=(4.0, 0.1, 0.6), color=(0.3, 0.2, 0.5), tcol=WHITE, tsize=0.32)
        box((2.4, 0.42, 2.6), (0.45, 0.7, 0.85), (0, -6.0, 1.3))
        for k, x in enumerate(range(-9, 10, 3)):
            if x: car((x, 4.0, 0), rot=0, color=[(0.6, 0.6, 0.65), (0.2, 0.3, 0.6), (0.5, 0.1, 0.1), (0.9, 0.9, 0.9)][k % 4])
        D = dale((0, -5.6, 0), 0)
        walk(D, 1, f(0.4), (0, -5.6, 0), (0, -2.6, 0), step=6)
        K(D["root"], "rotation_euler", f(0.45), (0, 0, 0)); K(D["root"], "rotation_euler", f(0.55), (0, 0, R(60)))
        K(D["root"], "rotation_euler", f(0.68), (0, 0, R(-60))); K(D["root"], "rotation_euler", f(0.8), (0, 0, 0))
        q = text("?", 1.0, YEL, (0.3, -2.6, 3.8), extrude=0.05); appear_at(q, f(0.6))
        kx = text("KNOXVILLE MALL", 0.32, WHITE, (0, -6.3, 4.1), extrude=0.02)
        caps3("OUT OF THE MALL", "ONE SHOPPING BAG", "NO GODDAMN CLUE\nWHERE HE PARKED", (WHITE, (0.5, 0.75, 1.0), RED), cuts=(0.3, 0.55))
        cam_key(c, 1, (2.0, 4.0, 2.4), (0, -4.0, 1.8), lens=26); cam_key(c, N, (1.0, 1.6, 2.2), (0, -2.6, 2.0), lens=30)

    elif name == "levels":
        reset((0.62, 0.75, 0.9)); outdoor(asphalt=False)
        gb = empty("garageb", None, (0, 8, 0))
        for k in range(6):
            box((16, 12, 0.5), CONCD, (0, 0, k * 3.0 + 0.25), gb)
            box((16.2, 12.2, 0.9), CONC, (0, 0, k * 3.0 + 0.95), gb)
            for x in range(-7, 8, 2): box((0.4, 0.4, 2.6), (0.72, 0.72, 0.7), (x, -6.0, k * 3.0 + 1.6), gb)
            t = text("LEVEL %d" % (k + 1), 0.6, WHITE, (-5.8, -6.2, k * 3.0 + 0.95), gb, extrude=0.02)
            same = text("SAME", 0.5, RED, (5.0, -6.2, k * 3.0 + 0.95), gb, extrude=0.02); appear_at(same, f(0.45) + k * 6)
        caps3("SIX LEVELS", "EVERY DAMN ONE", "LOOKS EXACTLY\nTHE SAME", (WHITE, RED, GOLD), cuts=(0.35, 0.6))
        cam_key(c, 1, (-3.0, -18.0, 3.0), (0, 8.0, 6.0), lens=22); cam_key(c, N, (3.0, -22.0, 12.0), (0, 8.0, 9.0), lens=22)

    elif name == "panic":
        garage(level=1)
        D = dale((0, -1.0, 0), 0)
        fob = empty("fob", D["hands"][1], (0, -0.1, -0.12)); box((0.12, 0.05, 0.2), INK, (0, 0, 0), fob); box((0.06, 0.06, 0.06), RED, (0, -0.03, 0.03), fob)
        arms(D, 1, r=(70, 0)); arms(D, f(0.15), r=(100, 0))
        for k in range(3):
            w = text(")))", 0.3, RED, (0.4 + k * 0.4, -1.6, 2.4 + k * 0.2), extrude=0.02); appear_at(w, f(0.2) + k * 4)
        mc = bubble("MARCO!", (5.0, 24.0, 2.0), col=RED, w=3.0, h=1.1, ts=0.6); appear_at(mc, f(0.7))
        caps3("THE PANIC BUTTON", "SOMEWHERE\nFAR AWAY...", "HIS TRUCK YELLS,\nMARCO", (WHITE, (0.7, 0.7, 0.75), RED), cuts=(0.25, 0.6))
        cam_key(c, 1, (0.6, -4.0, 2.4), (0.0, -1.0, 2.0), lens=30); cam_key(c, f(0.45), (0.4, -3.2, 2.4), (0.1, -0.8, 2.0), lens=32)
        cam_key(c, f(0.65), (-0.6, -4.6, 2.2), (1.2, 8.0, 2.6), lens=28); cam_key(c, N, (-0.6, -4.8, 2.2), (1.4, 10.0, 2.7), lens=30)

    elif name == "polo":
        garage(level=1)
        D = dale((0, -1.0, 0), 20)
        talk(D, f(0.03), f(0.28), rate=4); arms(D, f(0.05), l=(160, 20), r=(160, 20)); arms(D, f(0.35), l=(0, 10), r=(0, 10))
        po = bubble("POLO!", (0, -1.6, 3.6), col=BLUE, w=1.6, h=0.8, ts=0.5); appear_at(po, f(0.05)); hide_from(po, f(0.4))
        T = truck((4.0, 34.0, 0), 15)
        mouth_go(T["mouth"], f(0.5), f(0.9), rate=4, amt=4)
        cd = bubble("COLDER,\nDUMBASS.", (6.4, 30.4, 3.3), col=(0.3, 0.6, 1.0), w=2.4, h=1.1, ts=0.4); appear_at(cd, f(0.52))
        caps3("DALE YELLS,\nPOLO", "THE TRUCK\nYELLS BACK", "COLDER, DUMBASS", (BLUE if False else (0.5, 0.75, 1.0), WHITE, RED), cuts=(0.4, 0.62))
        cam_key(c, 1, (-0.6, -4.0, 2.3), (0, -1.0, 2.2), lens=30); cam_key(c, f(0.4), (-0.4, -3.4, 2.3), (0, -1.0, 2.3), lens=32)
        cam_key(c, f(0.45), (3.0, 22.0, 2.4), (4.6, 31.0, 2.4), lens=28, kind="CONSTANT"); cam_key(c, N, (3.4, 24.0, 2.4), (4.8, 31.0, 2.5), lens=30)

    elif name == "minivans":
        garage(level=2)
        vans = []
        for k, x in enumerate(range(-12, 13, 3)):
            v = minivan((x, 4.0, 0), 0, col=[(0.6, 0.6, 0.65), (0.75, 0.75, 0.78), (0.25, 0.3, 0.45), (0.55, 0.15, 0.12)][k % 4]); vans.append(v)
            for j, fr in enumerate(range(f(0.1) + k, f(0.85), 4)):
                K(v, "location", fr, (x, 4.0, 0.15 if (j + k) % 2 else 0.0))
            hk = text("HONK", 0.4, YEL, (x, 1.4, 2.6 + (k % 2) * 0.4), extrude=0.03); appear_at(hk, f(0.1) + k * 2)
        D = dale((0, -1.5, 0), 0)
        expr(D, f(0.2), eyes="wide", mouth="open"); arms(D, f(0.2), l=(150, 40), r=(150, 40))
        caps3("LEVEL TWO", "EVERY MINIVAN\nHONKS AT ONCE", "THE LYING\nLITTLE SHITS", (WHITE, YEL, RED), cuts=(0.15, 0.6))
        cam_key(c, 1, (0.0, -7.0, 2.4), (0, 3.0, 1.8), lens=26); cam_key(c, N, (2.0, -8.0, 3.0), (0, 3.0, 1.8), lens=24)

    elif name == "family":
        garage(level=3, spots=False)
        fr_ = campfire((4.0, 4.0, 0), 1, N)
        tent = cone(2.2, 0, 2.6, (0.2, 0.55, 0.35), (1.0, 7.0, 1.3), verts=4)
        fam = []
        for k, (x, y, rot, kid) in enumerate(((-1.6, 3.4, -60, False), (1.6, 3.4, 60, False), (1.0, 5.4, 150, True), (-1.0, 5.5, 210, True))):
            P = person("f%d" % k, shirt=[(0.3, 0.5, 0.7), (0.8, 0.4, 0.5), (0.9, 0.7, 0.2), (0.4, 0.7, 0.4)][k], pants=(0.3, 0.3, 0.35),
                       hat=None, belly=k == 0, mustache=k == 0, hair=[(0.3, 0.2, 0.1), (0.7, 0.5, 0.2), (0.3, 0.2, 0.1), (0.7, 0.5, 0.2)][k])
            P["root"].location = (x + 4.0, y, 0); face(P, rot)
            if kid: P["root"].scale = (0.7, 0.7, 0.7)
            fam.append(P)
        Dg = dog((6.6, 2.4, 0), 30)
        for k, fr in enumerate(range(f(0.6), N, 6)): K(Dg["head"], "rotation_euler", fr, (R(15 if k % 2 else -5), 0, 0))
        hn = sign("HONDA?", (6.4, 6.0, 2.4), size=(1.6, 0.08, 0.7), color=WHITE, tcol=RED, tsize=0.32, rot=(0, 0, R(-20)))
        tg = text("SINCE THANKSGIVING", 0.32, GOLD, (4.0, 1.0, 3.2), extrude=0.02); appear_at(tg, f(0.2)); hide_from(tg, f(0.55))
        caps3("LEVEL THREE", "HUNTING FOR THEIR\nHONDA SINCE\nTHANKSGIVING", "A CAMPFIRE AND\nA DOG THEY ADOPTED", (WHITE, GOLD, ORANGE), cuts=(0.12, 0.5))
        cam_key(c, 1, (2.0, -6.0, 3.0), (4.0, 4.0, 1.4), lens=26); cam_key(c, N, (6.0, -3.6, 2.4), (4.4, 4.0, 1.2), lens=28)

    elif name == "napkin":
        garage(level=3, spots=False)
        campfire((6.0, 5.0, 0), 1, N)
        Dad = person("dad", shirt=(0.3, 0.5, 0.7), pants=(0.3, 0.3, 0.35), hat=None, belly=True, mustache=True, hair=(0.3, 0.2, 0.1))
        Dad["root"].location = (4.9, 0.6, 0); face(Dad, -30)
        D = dale((3.1, 0.4, 0), 30)
        nap = empty("nap", Dad["hands"][1], (0, -0.15, -0.1)); box((0.4, 0.02, 0.4), WHITE, (0, 0, 0), nap)
        arms(Dad, 1, r=(20, 0)); arms(Dad, f(0.25), r=(90, -20))
        mp = empty("map", None, (4.0, -0.4, 2.2)); box((1.6, 0.03, 1.6), WHITE, (0, 0, 0), mp)
        ring = []
        for k in range(16):
            a = k / 16 * math.tau
            ring.append(box((0.12, 0.04, 0.06), INK, (math.cos(a) * 0.55, -0.03, math.sin(a) * 0.55), mp, rot=(0, -a + math.pi / 2, 0)))
        text("FUCK IT", 0.2, RED, (0, -0.04, 0), mp, extrude=0.01)
        appear_at(mp, f(0.45))
        caps3("THE DAD DRAWS\nA MAP", "ON A NAPKIN", "JUST A CIRCLE:\nFUCK IT", (WHITE, (0.9, 0.9, 0.85), RED), cuts=(0.25, 0.45))
        cam_key(c, 1, (4.0, -4.0, 2.4), (4.0, 0.5, 2.0), lens=28); cam_key(c, f(0.42), (4.0, -3.2, 2.4), (4.0, 0.5, 2.0), lens=30)
        cam_key(c, f(0.48), (4.0, -2.6, 2.2), (4.0, -0.4, 2.2), lens=34); cam_key(c, N, (4.0, -2.4, 2.2), (4.0, -0.4, 2.2), lens=36)

    elif name == "stairs":
        reset((0.3, 0.32, 0.36))
        plane((80, 80), CONC)
        cut = [0.0, 0.33, 0.55, 0.75]
        lvls = ["5", "9", "40", "200"]
        for k, lv in enumerate(lvls):
            g = stairwell(lv, (0, k * 40.0, 0), snow=(k == 3))
            if k == 3:
                plane((30, 30), SNOW, (0, k * 40.0 + 5, 0.02))
        D = dale((0, -0.6, 0), 180)
        for k in range(4):
            y0 = k * 40.0
            K(D["root"], "location", f(cut[k]) + (1 if k else 0), (0, y0 - 0.6, 0.0), "CONSTANT")
            K(D["root"], "location", f(cut[k + 1] if k < 3 else 1.0) - 1, (0, y0 + 3.6, 2.7), "LINEAR")
        for k, fr in enumerate(range(1, N, 5)):
            a = 25 if k % 2 else -25
            K(D["legs"][0], "rotation_euler", fr, (R(a), 0, 0)); K(D["legs"][1], "rotation_euler", fr, (R(-a), 0, 0))
        snowfall(80, seed=5, area=(12, 12), z=(0, 8), center=(0, 125.0))
        for k in range(4):
            y0 = k * 40.0
            cam_key(c, f(cut[k]) + (1 if k else 0), (2.6, y0 - 4.6, 2.6), (0, y0 + 1.0, 1.6), lens=26, kind="CONSTANT")
            cam_key(c, f(cut[k + 1] if k < 3 else 1.0) - 1, (2.6, y0 - 2.6, 4.4), (0, y0 + 3.0, 3.0), lens=26, kind="LINEAR")
        caps3("SO HE TAKES\nTHE STAIRS", "LEVEL NINE.\nLEVEL FORTY.", "LEVEL TWO HUNDRED,\nAND IT'S SNOWING", (WHITE, (0.5, 0.75, 1.0), SNOW), cuts=(0.33, 0.6))

    elif name == "guru":
        reset((0.7, 0.75, 0.85))
        plane((80, 80), SNOW)
        b = buick((0, 2.0, 0), 0)
        G = guru((0, 0.5, 1.15), 0)
        for k, fr in enumerate(range(1, N, 6)):
            K(G["root"], "location", fr, (0, 0.5, 1.15 + (0.08 if k % 2 else 0)))
        snowfall(90, seed=7, area=(14, 12), z=(0, 7), center=(0, 1.0))
        D = dale((-2.6, -3.0, 0), -40)
        expr(D, f(0.4), eyes="wide", mouth="open")
        caps3("AT THE VERY TOP", "AN OLD MAN IN A\nROBE ON A BUICK", "GLOWING\nLIKE HELL", (WHITE, (0.75, 0.6, 0.9), GOLD), cuts=(0.25, 0.6))
        cam_key(c, 1, (-4.0, -10.0, 2.4), (0, 1.0, 2.6), lens=26); cam_key(c, N, (-1.2, -6.0, 2.4), (0, 0.5, 2.6), lens=30)

    elif name == "lost":
        reset((0.7, 0.75, 0.85))
        plane((80, 80), SNOW)
        b = buick((0, 2.0, 0), 0)
        G = guru((0, 0.5, 1.15), 0)
        talk(G, f(0.03), f(0.9), rate=4)
        snowfall(70, seed=9, area=(10, 10), z=(0, 6), center=(0, 0.0))
        b1 = bubble("MY SON, THE CAR\nIS NEVER LOST.", (1.5, -0.8, 3.7), col=INK, w=2.0, h=0.8, ts=0.18); appear_at(b1, f(0.04)); hide_from(b1, f(0.3))
        b2 = bubble("YOU ARE LOST.", (1.5, -0.8, 3.7), col=INK, w=2.0, h=0.6, ts=0.172); appear_at(b2, f(0.3)); hide_from(b2, f(0.55))
        b3 = bubble("ALSO, IT'S ON\nLEVEL FOUR,\nYOU ABSOLUTE TURD.", (1.5, -0.8, 3.7), col=RED, w=2.0, h=1.0, ts=0.17); appear_at(b3, f(0.55))
        caps3("THE CAR IS\nNEVER LOST", "YOU ARE LOST", "LEVEL FOUR, YOU\nABSOLUTE TURD", (WHITE, GOLD, RED), cuts=(0.3, 0.55))
        cam_key(c, 1, (1.0, -6.0, 2.8), (0.7, 0.5, 2.9), lens=28); cam_key(c, N, (0.9, -5.0, 2.8), (0.7, 0.5, 2.9), lens=30)

    elif name == "note":
        garage(level=4)
        for x in (-6, -3, 3, 6): car((x, 4.0, 0), 0, color=[(0.6, 0.6, 0.65), (0.2, 0.3, 0.6)][x > 0])
        nt = empty("note", None, (0, 3.0, 0.02)); box((0.6, 0.8, 0.02), YEL, (0, 0, 0), nt)
        D = dale((0, -0.4, 0), 180)
        walk(D, 1, f(0.2), (0, -3.4, 0), (0, 1.6, 0), step=6)
        K(D["root"], "rotation_euler", f(0.22), (R(0), 0, R(180))); K(D["root"], "rotation_euler", f(0.3), (R(0), 0, R(180)))
        bn = empty("bignote", None, (0, -0.9, 2.3)); box((2.4, 0.03, 1.5), YEL, (0, 0, 0), bn)
        text("WENT TO THE FOOD\nCOURT. YOU TOOK TOO\nGODDAMN LONG.\n- TRUCK", 0.17, INK, (0, -0.03, 0), bn, extrude=0.01)
        appear_at(bn, f(0.4))
        caps3("LEVEL FOUR", "THE SPOT\nIS EMPTY", "YOU TOOK TOO\nGODDAMN LONG", (WHITE, (0.7, 0.7, 0.75), RED), cuts=(0.15, 0.4))
        cam_key(c, 1, (2.0, -6.0, 2.6), (0, 3.0, 1.2), lens=26); cam_key(c, f(0.38), (1.0, -3.0, 2.6), (0, 2.0, 1.4), lens=28)
        cam_key(c, f(0.42), (0, -3.6, 2.3), (0, -0.9, 2.3), lens=34, kind="CONSTANT"); cam_key(c, N, (0, -3.3, 2.3), (0, -0.9, 2.3), lens=34)

    elif name == "pretzel":
        foodcourt()
        T = truck((0, 4.4, 0), 0)
        mouth_go(T["mouth"], f(0.5), f(0.8), rate=4, amt=4)
        bl = bubble("LARGE.", (2.6, 2.0, 4.4), col=RED, w=1.6, h=0.6, ts=0.34); appear_at(bl, f(0.5))
        for k, x in enumerate((-2.4, 2.6)):
            P = person("q%d" % k, shirt=[(0.4, 0.6, 0.8), (0.7, 0.3, 0.6)][k], pants=(0.3, 0.3, 0.35), hat=None, belly=False, mustache=False)
            P["root"].location = (x, 5.8, 0); face(P, 0)
        D = dale((-3.0, -6.0, 0), -20)
        walk(D, 1, f(0.4), (-3.0, -6.0, 0), (-2.0, -2.0, 0), step=6)
        expr(D, f(0.45), eyes="wide", mouth="open")
        caps3("HIS TRUCK", "IN LINE AT THE\nPRETZEL PLACE", "THE GREEDY\nCHROME HOG", (WHITE, TAN, RED), cuts=(0.2, 0.6))
        cam_key(c, 1, (-6.0, -12.0, 4.0), (0, 4.0, 2.4), lens=24); cam_key(c, N, (-3.0, -8.0, 3.4), (0, 3.0, 2.6), lens=26)

    elif name == "fountain":
        foodcourt()
        fn = empty("fount", None, (0, 2.0, 0))
        cyl(2.6, 0.6, (0.8, 0.8, 0.82), (0, 0, 0.3), fn, verts=16); cyl(2.3, 0.62, (0.4, 0.65, 0.9), (0, 0, 0.32), fn, verts=16)
        cyl(0.3, 2.0, (0.8, 0.8, 0.82), (0, 0, 1.0), fn, verts=8); cone(0.4, 0.05, 0.9, (0.5, 0.75, 1.0), (0, 0, 2.4), fn, verts=8)
        T = truck((3.6, -1.0, 0), -60)
        D = dale((-1.8, -2.6, 0), 40, bag=False)
        mouth_go(T["mouth"], f(0.05), f(0.85), rate=4, amt=4)
        b1 = bubble("FIFTEEN YEARS.", (3.0, -3.6, 4.6), col=INK, w=2.6, h=0.6, ts=0.3, rot=-20); appear_at(b1, f(0.08)); hide_from(b1, f(0.4))
        b2 = bubble("YOU NEVER ONCE\nREMEMBERED WHERE\nTHE HELL YOU LEFT ME.", (3.0, -3.6, 4.6), col=RED, w=2.9, h=1.1, ts=0.22, rot=-20); appear_at(b2, f(0.4))
        expr(D, f(0.5), eyes="closed")
        caps3("BY THE FOUNTAIN", "FIFTEEN YEARS", "NEVER ONCE\nREMEMBERED", (WHITE, GOLD, RED), cuts=(0.2, 0.45))
        cam_key(c, 1, (-4.0, -9.0, 3.0), (0.8, -1.4, 2.2), lens=26); cam_key(c, N, (-2.6, -7.4, 3.0), (1.0, -1.4, 2.6), lens=28)

    elif name == "sorry":
        foodcourt()
        T = truck((2.8, 0.0, 0), -50)
        D = dale((-1.4, -1.8, 0), 40, bag=False)
        talk(D, f(0.02), f(0.15), rate=4)
        s1 = bubble("SORRY.", (-1.6, -2.4, 3.4), col=INK, w=1.4, h=0.6, ts=0.3); appear_at(s1, f(0.03)); hide_from(s1, f(0.2))
        mouth_go(T["mouth"], f(0.18), f(0.32), rate=4, amt=4)
        s2 = bubble("SORRY.", (2.4, -2.6, 4.4), col=INK, w=1.4, h=0.6, ts=0.3); appear_at(s2, f(0.2)); hide_from(s2, f(0.4))
        P = pretzel_guy((0, 7.6, 0), 0)
        cry(P, f(0.3), N); expr(P, f(0.3), eyes="closed", mouth="open")
        cheese = cyl(0.4, 0.3, (1.0, 0.8, 0.2), (0.0, 6.9, 1.3), verts=10)
        W = walkers(6, 4, -6.0, -4.2, dx=2.2)
        for k, Wk in enumerate(W): clap(Wk, f(0.55) + k, N)
        cl = text("CLAP... CLAP... CLAP...", 0.32, WHITE, (0, -5.4, 2.8), extrude=0.02); appear_at(cl, f(0.62))
        caps3("SORRY.\nSORRY.", "THE PRETZEL GUY\nCRIES INTO THE CHEESE", "SLOW-CLAP LIKE\nJACKASSES", (WHITE, YEL, RED), cuts=(0.3, 0.55))
        cam_key(c, 1, (-1.0, -8.4, 3.0), (0.6, -1.0, 2.4), lens=28); cam_key(c, f(0.3), (-0.4, -3.0, 2.6), (0, 7.0, 2.0), lens=30)
        cam_key(c, f(0.52), (0.0, -1.0, 2.4), (0, 7.4, 2.0), lens=32); cam_key(c, f(0.55), (0.0, -12.0, 3.0), (0, -4.0, 1.6), lens=26, kind="CONSTANT")
        cam_key(c, N, (0.0, -11.0, 2.8), (0, -4.0, 1.6), lens=26)

    elif name == "gate":
        garage(level="EXIT", lights=True, spots=False)
        T = truck((0, 4.0, 0), 0)
        Dr = person("drv"); Dr["root"].location = (0.5, 3.6, 1.3); face(Dr, 0)
        bth = box((1.4, 1.4, 2.6), (0.85, 0.85, 0.8), (3.4, -0.2, 1.3))
        post = box((0.4, 0.4, 1.2), YEL, (1.9, -0.8, 0.6))
        arm = empty("arm", None, (1.9, -0.8, 1.15))
        for k in range(8): box((0.5, 0.12, 0.12), RED if k % 2 else WHITE, (-0.25 - k * 0.5, 0, 0), arm)
        K(arm, "rotation_euler", f(0.45), (0, 0, 0)); K(arm, "rotation_euler", f(0.55), (0, R(-40), 0))
        for k, fr in enumerate(range(f(0.6), N, 4)): K(arm, "rotation_euler", fr, (0, R(-40 + (6 if k % 2 else -6)), 0))
        tk = empty("ticket", None, (-0.6, -2.0, 2.4)); box((1.6, 0.03, 0.9), WHITE, (0, 0, 0), tk)
        text("4 DAYS\n$400.00", 0.22, INK, (0, -0.03, 0), tk, extrude=0.01); appear_at(tk, f(0.05)); hide_from(tk, f(0.4))
        ha = text("HEH HEH HEH", 0.35, RED, (0.0, -1.4, 2.6), extrude=0.02); appear_at(ha, f(0.62))
        caps3("$400 FOR\nFOUR DAYS", "THE GATE GOES UP\nHALFWAY", "THE SKINNY\nLITTLE PRICK", (GOLD, WHITE, RED), cuts=(0.35, 0.62))
        cam_key(c, 1, (-1.4, -6.0, 3.0), (0.0, -1.0, 2.6), lens=28); cam_key(c, N, (-0.6, -5.0, 2.4), (0.6, -0.8, 1.6), lens=30)

    elif name == "road":
        reset((0.62, 0.78, 0.95)); outdoor(ground=(0.42, 0.62, 0.3), asphalt=False)
        plane((10, 400), (0.3, 0.3, 0.32), (0, 100, 0.01))
        for y in range(-20, 300, 8): plane((0.3, 3.0), YEL, (0, y, 0.02))
        rnd = random.Random(3)
        for k in range(40):
            x = rnd.choice([-1, 1]) * rnd.uniform(8, 20); y = rnd.uniform(-10, 300)
            cone(1.2, 0, 3.0, (0.15, 0.45, 0.2), (x, y, 2.0), verts=6); cyl(0.2, 1.0, BROWN, (x, y, 0.5), verts=5)
        sgn = sign("KNOXVILLE MALL\n10 MI", (6.0, 40.0, 2.6), size=(3.2, 0.15, 1.3), color=GREEN, tcol=WHITE, tsize=0.42)
        T = truck((2.2, 0, 0), 0)
        K(T["root"], "location", 1, (2.2, 60.0, 0), "LINEAR"); K(T["root"], "location", f(0.6), (2.2, 30.0, 0), "LINEAR")
        K(T["root"], "location", f(0.65), (2.2, 28.5, 0))
        Dr = person("drv"); Dr["root"].parent = T["root"]; Dr["root"].location = (0.5, -0.4, 1.3); face(Dr, 0)
        expr(Dr, f(0.68), eyes="wide", mouth="huge")
        bg = text("THE BAG!", 0.6, RED, (2.2, 25.0, 4.8), extrude=0.03); appear_at(bg, f(0.7))
        th = empty("thought", None, (4.6, 25.0, 4.6)); appear_at(th, f(0.6))
        caps3("TEN MILES\nDOWN THE ROAD", "THE SHOPPING BAG", "GODDAMN IT", (WHITE, (0.5, 0.75, 1.0), RED), cuts=(0.5, 0.75))
        cam_key(c, 1, (6.0, 66.0, 4.0), (2.2, 52.0, 2.4), lens=26); cam_key(c, f(0.6), (5.0, 22.0, 3.6), (2.2, 30.0, 2.6), lens=28)
        cam_key(c, N, (3.6, 20.0, 3.0), (2.2, 28.5, 2.8), lens=32)

    elif name == "back":
        garage(level=4)
        for x in (-6, -3): car((x, 4.0, 0), 0, color=[(0.6, 0.6, 0.65), (0.2, 0.3, 0.6)][x > -4])
        box((14, 0.4, 4.4), MALLF, (0, -6.0, 2.2))
        sign("MALL ENTRANCE", (0, -6.3, 3.4), size=(4.0, 0.1, 0.6), color=(0.3, 0.2, 0.5), tcol=WHITE, tsize=0.32)
        box((2.4, 0.42, 2.6), (0.45, 0.7, 0.85), (0, -6.0, 1.3))
        T = truck((4.0, 18.0, 0), 180)
        K(T["root"], "location", 1, (4.0, 18.0, 0)); K(T["root"], "location", f(0.35), (4.0, 4.6, 0))
        D = dale((0.0, 2.0, 0), 0, bag=False)
        appear_at(D["root"], f(0.45), pop=False)
        walk(D, f(0.45), N, (5.6, 1.6, 0), (0, -5.6, 0), step=6)
        ns = text("NO SIGNS.\nNO LOOKING.", 0.35, WHITE, (3.0, 0.0, 3.2), extrude=0.02); appear_at(ns, f(0.3)); hide_from(ns, f(0.6))
        caps3("DRIVES BACK", "PARKS WITHOUT\nLOOKING AT A SIGN", "HEADS INSIDE\nTO GET IT", (WHITE, GOLD, (0.5, 0.75, 1.0)), cuts=(0.25, 0.6))
        cam_key(c, 1, (7.0, -3.0, 3.0), (3.0, 8.0, 1.8), lens=26); cam_key(c, f(0.45), (6.6, -2.6, 2.8), (4.4, 2.0, 1.8), lens=26)
        cam_key(c, N, (6.0, -1.5, 3.0), (0.5, -5.0, 1.8), lens=26)

    finalize_caps()
    bpy.context.scene.frame_set(1)
    return N


if __name__ == "__main__":
    import bpy
    k = int(sys.argv[1]); N = int(sys.argv[2]); out = sys.argv[3]
    build(SHOTS[k][1], N)
    from kit import render_frames
    render_frames(out, N)
