"""Episode 55: The Old Year Won't Leave (random pick 2026-12-16-E)."""
import sys, random, math
sys.path.insert(0, "/home/claude/deadhead-dale/studio")

S = [l for l in '''It's ten seconds to midnight at a New Year's Eve party in Yakima, and Dale and Gary are counting down with a bunch of drunk-ass strangers.
Three, two, one, and nothing fucking happens.
Everybody looks at the couch. The old year's still sitting there, in a bathrobe, eating all the goddamn shrimp.
He says, what? I'm comfortable.
Out the window, the new year's waiting in the snow. He's a baby in a top hat, and he's pissed as hell.
The clock on the wall says eleven-sixty, and it doesn't want to talk about it.
Dale tries the polite shit. He stretches. He slaps his knees. He says, welp.
The old year says, oh, you guys heading out?
Gary turns on all the lights. Gary vacuums around the guy's feet. Gary does the dishes, and it's not even Gary's fucking house.
By eleven seventy-five, the couple kissing by the fridge has gotten sick of each other and split up the damn furniture.
So Dale sits down on the couch and says, buddy, what the hell's going on?
The old year says, you all hate me. I was in the bathroom. I heard every goddamn word.
Well, shit. So everybody has to go around and say one nice thing.
A lady says, I learned to parallel park. A guy says, my rash cleared up. Gary thinks real hard and says, I found five bucks in a parking lot.
The old year's chin starts going. He says, that was me. I put that there.
Now the whole party's crying their asses off, and he ties his robe, takes the rest of the shrimp, and goes.
On the porch, the baby says, how bad is it in there? The old year hands him the slippers and says, oh, kid, you're fucked.
Midnight hits like a truck. Then the baby walks in, sits down on the couch, puts his feet up, and says, where the hell's the shrimp?
By June he's got a mustache. By Thanksgiving he's got the robe. And Gary looks at the clock and yells, oh, shit, everybody grab a drink.'''.split("\n")]

SHOTS = list(enumerate(['countdown', 'nothing', 'couch', 'comfy', 'baby', 'clock', 'polite', 'heading', 'gary', 'couple', 'buddy', 'hate',
                        'nice', 'rash', 'putthere', 'leaves', 'porch', 'midnight', 'aging']))

SFX = {"countdown": [(0.03, "party", 0.6), (0.5, "glass", 0.4), (0.8, "kazoo", 0.4)],
       "nothing": [(0.0, "countcrickets", 1.0)],
       "couch": [(0.1, "gasp", 0.4), (0.5, "chomp", 0.8), (0.8, "chomp", 0.6)],
       "comfy": [(0.1, "blanketrip", 0.4), (0.6, "burp", 0.6)],
       "baby": [(0.05, "westwind", 0.5), (0.4, "babygrumble", 1.0), (0.8, "snowsteps", 0.5)],
       "clock": [(0.05, "clockchime", 0.6), (0.55, "sob", 0.4), (0.85, "cuckoo", 0.5)],
       "polite": [(0.25, "kneepop", 0.8), (0.55, "handslap", 0.8), (0.82, "trombone", 0.4)],
       "heading": [(0.1, "chomp", 0.5), (0.7, "scratch", 0.5)],
       "gary": [(0.06, "bulbpop", 0.6), (0.3, "vacuum", 1.0), (0.7, "glass", 0.6)],
       "couple": [(0.05, "kiss", 0.7), (0.4, "dresserdrag", 0.8), (0.7, "splinter", 0.7)],
       "buddy": [(0.1, "chairfold", 0.5), (0.6, "breathing", 0.3)],
       "hate": [(0.1, "sob", 0.6), (0.5, "exitdoor", 0.4), (0.8, "gasp", 0.5)],
       "nice": [(0.06, "slowclap", 0.4), (0.5, "chairfold", 0.4)],
       "rash": [(0.06, "beep", 0.4), (0.38, "scratch", 0.3), (0.75, "cha", 0.6)],
       "putthere": [(0.1, "gasp", 0.6), (0.6, "choir", 0.6)],
       "leaves": [(0.05, "tinysobs", 0.8), (0.5, "steps", 0.6), (0.85, "slam", 0.8)],
       "porch": [(0.05, "westwind", 0.5), (0.45, "babygrumble", 0.6), (0.85, "rimshot", 0.4)],
       "midnight": [(0.02, "trucknewyear", 1.0), (0.7, "chairfold", 0.4)],
       "aging": [(0.05, "pageflip", 0.6), (0.38, "pageflip", 0.6), (0.72, "party", 0.6)]}

INK = (0.08, 0.08, 0.1); GOLD = (0.95, 0.75, 0.15); RED = (0.85, 0.12, 0.1); YEL = (0.98, 0.8, 0.1); GREEN = (0.15, 0.5, 0.25); LBLUE = (0.5, 0.78, 1.0); PINK = (0.98, 0.5, 0.7)
WOOD = (0.62, 0.42, 0.24); WOODD = (0.34, 0.21, 0.13); METAL = (0.72, 0.74, 0.78); GRAY = (0.45, 0.45, 0.48); CREAM = (0.95, 0.9, 0.75); WALL = (0.62, 0.55, 0.5); CARPET = (0.38, 0.3, 0.32)
GARYSH = (0.35, 0.5, 0.3); ROBE = (0.55, 0.6, 0.78); COUCH = (0.55, 0.22, 0.2); SHRIMP = (1.0, 0.55, 0.4); SNOW = (0.85, 0.88, 0.95); NIGHT = (0.05, 0.07, 0.16); PURP = (0.55, 0.2, 0.75); CYAN = (0.1, 0.8, 0.85)


def build(name, N):
    import bpy
    from mathutils import Vector
    from common import tools
    from kit import (reset, person, cam_key, arms, walk, expr, talk, face, hide_from, K, box, ball, cyl, cone, plane, text, empty, mat,
                     R, WHITE, BLACK, SKIN, BROWN, BOOT, MOUTH, sign, confetti)
    h = tools(N); f = h.f; appear_at = h.appear_at; caps3 = h.caps3; cut = h.cut; mouth_go = h.mouth_go
    facebits = h.facebits; drips = h.drips; hop = h.hop; puff = h.puff; sparks = h.sparks; bubble = h.bubble; c = None

    def bar(p, q, r, col, parent=None, verts=6):
        p, q = Vector(p), Vector(q); o = cyl(r, (q - p).length, col, (p + q) / 2, parent, verts=verts); o.rotation_euler = (q - p).to_track_quat("Z", "Y").to_euler(); return o

    # ------------------------------------------------------------ set: living room, couch at (0, 1.4), window at x=-3.2, clock at x=2.6, fridge/kitchen at x=5
    def room(lit=False, clock="11:60"):
        reset(NIGHT); sc = bpy.context.scene; sc.view_settings.exposure = 0.6 if lit else 0.2
        plane((40, 40), CARPET)
        for x, w in ((-7.6, 6.8), (2.0, 8.4)): box((w, 0.3, 5), WALL, (x, 3.2, 2.5))
        box((2.2, 0.3, 1.2), WALL, (-3.1, 3.2, 0.6)); box((2.2, 0.3, 1.2), WALL, (-3.1, 3.2, 4.4)); box((2.4, 0.4, 0.12), WHITE, (-3.1, 3.05, 1.24)); [box((0.1, 0.35, 2.6), WHITE, (x, 3.1, 2.5)) for x in (-4.2, -2.0, -3.1)]; box((2.3, 0.35, 0.1), WHITE, (-3.1, 3.1, 2.5))
        box((40, 0.3, 5), WALL, (0, 3.4, 7.0))
        plane((40, 20), SNOW, (0, 14, 0.02)); rnd = random.Random(3)
        for k in range(50): o = ball((0.06,) * 3, WHITE, (0, 0, 0)); x = rnd.uniform(-6, 0); y = rnd.uniform(4, 9); z0 = rnd.uniform(0, 6); K(o, "location", 1, (x, y, z0 + 3), "LINEAR"); K(o, "location", N, (x + 0.6, y, z0 + 3 - N / 24 * 0.8), "LINEAR")
        for x, y in ((-6, 10), (-1, 12)): cone(1.4, 0, 3.4, (0.12, 0.3, 0.2), (x, y, 1.7), verts=7); cone(1.0, 0, 0.6, SNOW, (x, y, 3.2), verts=7)
        cch = empty("couch", None, (0, 1.6, 0)); box((3.4, 1.2, 0.55), COUCH, (0, 0, 0.35), cch); box((3.4, 0.4, 1.3), COUCH, (0, 0.5, 0.85), cch); [box((0.35, 1.2, 0.85), COUCH, (x, 0, 0.5), cch) for x in (-1.7, 1.7)]
        ck = empty("clock", None, (2.6, 3.0, 3.3)); cyl(0.7, 0.1, INK, (0, 0, 0), ck, rot=(R(90), 0, 0), verts=24); cyl(0.62, 0.12, CREAM, (0, -0.01, 0), ck, rot=(R(90), 0, 0), verts=24); text(clock, 0.36, RED, (0, -0.1, 0.12), ck, extrude=0.01)
        cm = facebits(ck, (0, -0.09, -0.2), s=0.7, brow="sad")
        fr = empty("fridge", None, (5.6, 2.4, 0)); box((1.4, 1.2, 3.2), METAL, (0, 0, 1.6), fr); box((0.08, 0.1, 0.9), GRAY, (-0.55, -0.62, 2.0), fr); box((1.4, 0.02, 0.04), GRAY, (0, -0.61, 2.3), fr)
        box((3, 1.0, 1.0), WOOD, (7.6, 2.4, 0.5)); box((3, 1.1, 0.1), CREAM, (7.6, 2.4, 1.02))
        tb = box((1.6, 0.8, 0.45), WOOD, (0, -0.2, 0.25)); plat = empty("plat", None, (0.2, -0.2, 0.5)); cyl(0.5, 0.05, METAL, (0, 0, 0), plat, verts=16); shrimp_pile(plat, 7)
        ban = sign("HAPPY NEW YEAR", (0, 3.0, 5.7), size=(4.2, 0.06, 0.6), color=GOLD, tcol=RED, tsize=0.46)
        for k in range(8): ball((0.3, 0.3, 0.38), (RED, GOLD, LBLUE, PURP)[k % 4], (-6 + k * 1.7, 3.0, 6.4 + 0.1 * (k % 2)))
        return dict(clock=ck, cmouth=cm, plat=plat, couch=cch, fridge=fr, table=tb)

    def shrimp(parent, loc, rot=0, s=1.0):
        g = empty("shr", parent, loc); g.scale = (s,) * 3; g.rotation_euler = (0, 0, R(rot))
        for k in range(4): a = k * 0.5; ball((0.16 - k * 0.025,) * 3, SHRIMP, (0.12 * math.cos(a), 0.12 * math.sin(a), 0.05), g)
        cone(0.06, 0, 0.12, (0.9, 0.3, 0.2), (0.0, -0.2, 0.05), g, rot=(R(90), 0, 0), verts=4); return g

    def shrimp_pile(plat, n):
        rnd = random.Random(n); return [shrimp(plat, (rnd.uniform(-0.3, 0.3), rnd.uniform(-0.3, 0.3), 0.05), rnd.uniform(0, 360), 0.9) for _ in range(n)]

    def hat(P, col=PURP):
        g = empty("phat", P["neck"], (0, 0.05, 0.85)); cone(0.25, 0, 0.6, col, (0, 0, 0.3), g, verts=10); ball((0.12,) * 3, GOLD, (0, 0, 0.62), g); g.rotation_euler = (R(-8), R(12), 0); return g

    def dale(loc=(0, 0, 0), rot=0, phat=True, **kw):
        D = person("dale", **kw); D["root"].location = loc; face(D, rot)
        if phat: hat(D, RED)
        return D

    def gary(loc, rot=0, phat=True, **kw):
        G = person("gary", shirt=GARYSH, pants=(0.4, 0.35, 0.3), hat=None, belly=False, mustache=False, hair=(0.6, 0.6, 0.6), **kw)
        box((0.5, 0.05, 0.05), BLACK, (0, -0.43, 0.5), G["neck"])
        for x in (-0.15, 0.15): box((0.26, 0.05, 0.03), BLACK, (x, -0.43, 0.31), G["neck"]); [box((0.03, 0.05, 0.2), BLACK, (x + dx, -0.43, 0.41), G["neck"]) for dx in (-0.12, 0.12)]
        if phat: hat(G, CYAN)
        G["root"].location = loc; face(G, rot); return G

    def oldyear(loc, rot=0, seated=True):
        O = person("old", shirt=ROBE, pants=ROBE, skin=SKIN, hat=None, belly=True, mustache=True, hair=(0.92, 0.92, 0.95))
        n = O["neck"]; ball((0.7, 0.4, 0.8), (0.95, 0.95, 0.97), (0, -0.3, -0.05), n, sub=2); box((0.86, 0.8, 0.14), (0.92, 0.92, 0.95), (0, 0.08, 0.72), n)
        sh = box((0.2, 0.66, 1.2), GOLD, (0, 0, 0.4), O["torso"], rot=(0, R(38), 0)); text("2026", 0.22, RED, (0.12, -0.5, 0.45), O["torso"], rot=(R(90), R(-38), 0), extrude=0.01)
        for lp in O["legs"]: box((0.36, 0.5, 0.2), PINK, (0, -0.07, -0.84), lp)
        bt = box((0.06, 0.62, 0.06), ROBE, (0, -0.3, 0.05), O["torso"])
        O["root"].location = loc; face(O, rot)
        if seated: sit(O)
        return O

    def baby(loc, rot=0, s=0.62, robe=False, stache=False):
        B = person("baby", shirt=ROBE if robe else WHITE, pants=ROBE if robe else WHITE, skin=(0.98, 0.72, 0.6), hat="tophat", belly=True, mustache=stache, hair=None)
        B["root"].scale = (s,) * 3; sh = box((0.2, 0.66, 1.2), (0.3, 0.6, 0.95), (0, 0, 0.4), B["torso"], rot=(0, R(-38), 0)); text("2027", 0.24, WHITE, (-0.12, -0.5, 0.45), B["torso"], rot=(R(90), R(38), 0), extrude=0.01)
        for x in (-1, 1): box((0.16, 0.04, 0.04), BLACK, (x * 0.15, -0.42, 0.55), B["neck"], rot=(0, R(x * -22), 0))
        B["root"].location = loc; face(B, rot); return B

    def sit(P, z=0.62, knee=-80):
        P["hips"].location = (0, 0, z)
        for lp in P["legs"]: lp.rotation_euler = (R(-knee), 0, 0)

    def guest(loc, seed=0, rot=0, phat=True):
        rnd = random.Random(seed); P = person("g%d" % seed, shirt=rnd.choice([PURP, CYAN, (0.8, 0.3, 0.2), YEL, (0.2, 0.6, 0.3), WHITE, (0.3, 0.3, 0.6)]), pants=rnd.choice([(0.1, 0.1, 0.15), (0.2, 0.25, 0.5), GRAY]),
                                              skin=rnd.choice([SKIN, (0.75, 0.5, 0.35), (0.55, 0.36, 0.24), (0.95, 0.75, 0.6)]), hat=None, belly=rnd.random() < 0.45, mustache=rnd.random() < 0.3,
                                              hair=rnd.choice([(0.2, 0.12, 0.05), (0.9, 0.75, 0.3), (0.05, 0.05, 0.05), (0.7, 0.2, 0.1), (0.6, 0.6, 0.6)]))
        if phat: hat(P, rnd.choice([GOLD, PURP, CYAN, PINK]))
        P["root"].location = loc; face(P, rot); return P

    def crowd(f0, f1, n=7, y=-0.8, sway=True, seed=0, xs=None):
        G = []
        for k in range(n):
            x = xs[k] if xs else -4.6 + k * 1.5; P = guest((x, y + 0.5 * (k % 2), 0), seed=k + seed, rot=random.Random(k + seed).uniform(-25, 25)); G.append(P)
            if sway: [K(P["torso"], "rotation_euler", fr, (0, R(6 if j % 2 else -6), 0)) for j, fr in enumerate(range(f0 + k * 3, f1, 18))]
        return G

    def cry(P, f0, f1, side=0):
        drips(P["neck"], [(-0.2, -0.42, 0.35), (0.2, -0.42, 0.35)], f0, f1, fall=0.9, size=0.07)

    def look(P, f_, deg, tilt=0):
        K(P["neck"], "rotation_euler", f_, (R(tilt), 0, R(deg)))

    def lights(f0, on):
        sc = bpy.context.scene; sc.view_settings.exposure = 0.2; sc.view_settings.keyframe_insert("exposure", frame=f0 - 1); sc.view_settings.exposure = 0.75 if on else 0.2; sc.view_settings.keyframe_insert("exposure", frame=f0)

    # ------------------------------------------------------------ shots
    if name == "countdown":
        rm = room(); D = dale((-0.7, -1.3, 0), 8); G = gary((0.7, -1.3, 0), -8); cr = crowd(1, N, 6, y=0.2, xs=(-4.4, -3.0, -1.6, 1.6, 3.0, 4.4)); O = oldyear((0.0, 1.45, 0))
        for P in (D, G): [arms(P, fr, l=(30, 5), r=(150 if j % 2 else 120, 15)) for j, fr in enumerate(range(1, N, 12))]
        for k, P in enumerate(cr): [arms(P, fr, l=(150 if (j + k) % 2 else 110, 10), r=(40, 5)) for j, fr in enumerate(range(1 + k * 2, N, 14))]
        tm = sign("10", (2.6, 2.9, 2.2), size=(0.9, 0.06, 0.6), color=INK, tcol=YEL, tsize=0.45)
        caps3("10 SECONDS\nTO MIDNIGHT", "YAKIMA", "DRUNK-ASS\nSTRANGERS", (GOLD, WHITE, RED), cuts=(0.4, 0.62))
        cam_key(c, 1, (0.2, -8.4, 3.0), (0, 0.6, 2.0), lens=26); cam_key(c, N, (0.1, -6.4, 2.7), (0, 0.4, 1.9), lens=26)

    elif name == "nothing":
        rm = room(); D = dale((-0.7, -1.3, 0), 8); G = gary((0.7, -1.3, 0), -8); cr = crowd(1, 2, 6, y=0.2, sway=False, xs=(-4.4, -3.0, -1.6, 1.6, 3.0, 4.4)); O = oldyear((0.0, 1.45, 0))
        z = f(0.42)
        for k, (tx, t0) in enumerate((("3", 0.02), ("2", 0.14), ("1", 0.26))): o = text(tx, 1.4, YEL, (0, -2.6, 3.0), extrude=0.05); appear_at(o, f(t0)); hide_from(o, f(t0 + 0.11))
        for P in [D, G] + cr: arms(P, 1, l=(150, 10), r=(150, 10)); arms(P, z, l=(150, 10), r=(150, 10)); arms(P, z + 1, l=(150, 10), r=(150, 10)); expr(P, z, eyes="wide")
        for k, P in enumerate([D, G] + cr): K(P["torso"], "rotation_euler", f(0.8) + k, (0, 0, 0)); K(P["torso"], "rotation_euler", f(0.9) + k, (R(6), 0, 0)); arms(P, f(0.86) + k, l=(10, 5), r=(10, 5))
        cf = []; rnd = random.Random(2)
        for k in range(30): o = box((0.15, 0.02, 0.1), rnd.choice([RED, GOLD, LBLUE, PURP]), (rnd.uniform(-4, 4), rnd.uniform(-2, 1), 4.6), rot=(rnd.random(), rnd.random(), 0)); K(o, "location", z, tuple(o.location), "CONSTANT")
        caps3("3. 2. 1.", "NOTHING\nFUCKING HAPPENS", None, (YEL, RED, None), cuts=(0.38, 0.9))
        cam_key(c, 1, (0.1, -6.4, 2.7), (0, 0.4, 1.9), lens=26); cam_key(c, N, (0.1, -6.0, 2.6), (0, 0.4, 1.9), lens=26)

    elif name == "couch":
        rm = room(); O = oldyear((0.0, 1.45, 0)); D = dale((-1.8, -1.8, 0), 160); G = gary((1.8, -1.8, 0), -160)
        for P in (D, G): look(P, f(0.05), 0)
        arms(O, 1, l=(20, 10), r=(40, 0)); ch = f(0.5)
        for j, fr in enumerate(range(f(0.3), N, 10)): arms(O, fr, l=(20, 10), r=(150 if j % 2 == 0 else 60, -20)); expr(O, fr, mouth="open" if j % 2 == 0 else "flat")
        sp = shrimp(O["hands"][1], (0, -0.1, -0.1), 0, 1.0)
        caps3("THE OLD YEAR", "IN A BATHROBE", "ALL THE\nGODDAMN SHRIMP", (ROBE, WHITE, SHRIMP), cuts=(0.3, 0.55))
        cam_key(c, 1, (0.1, -6.6, 2.8), (0, 1.2, 1.4), lens=28); cam_key(c, N, (0.05, -4.0, 2.4), (0, 1.3, 1.6), lens=28)

    elif name == "comfy":
        rm = room(); O = oldyear((0.0, 1.45, 0)); arms(O, 1, l=(20, 30), r=(20, 30)); K(O["torso"], "rotation_euler", 1, (R(-12), 0, 0))
        for lp in O["legs"]: lp.rotation_euler = (R(60), 0, 0)
        b1 = bubble("WHAT?", (1.0, 0.5, 2.3), w=1.1, h=0.45, ts=0.26); appear_at(b1, f(0.05)); hide_from(b1, f(0.4)); b2 = bubble("I'M\nCOMFORTABLE.", (1.0, 0.5, 2.3), w=1.5, h=0.7, ts=0.22); appear_at(b2, f(0.4)); talk(O, f(0.05), f(0.9))
        caps3("WHAT?", "I'M COMFORTABLE", None, (WHITE, ROBE, None), cuts=(0.4, 0.9))
        cam_key(c, 1, (0.5, -3.8, 2.2), (0.35, 1.4, 1.9), lens=30); cam_key(c, N, (0.4, -3.3, 2.15), (0.35, 1.4, 1.9), lens=30)

    elif name == "baby":
        rm = room(); B = baby((-3.1, 5.0, 0), 0, s=0.7); [arms(B, 1, l=(70, -45), r=(70, -45))]; expr(B, 1, mouth="flat")
        for j, fr in enumerate(range(1, N, 6)): K(B["legs"][1], "rotation_euler", fr, (R(-14 if j % 2 else 0), 0, 0))
        K(B["neck"], "rotation_euler", f(0.6), (0, 0, 0)); K(B["neck"], "rotation_euler", f(0.68), (R(-8), 0, R(-12))); puff((-3.1, 4.6, 1.2), f(0.55), n=5, col=WHITE, size=0.25, rise=0.8, life=20)
        caps3("OUT THE\nWINDOW", "A BABY IN\nA TOP HAT", "PISSED\nAS HELL", (WHITE, LBLUE, RED), cuts=(0.42, 0.68))
        cam_key(c, 1, (-2.4, -3.0, 2.4), (-3.1, 4, 1.7), lens=30); cam_key(c, N, (-2.9, -0.6, 1.9), (-3.1, 5, 1.1), lens=30)

    elif name == "clock":
        rm = room(); ck = rm["clock"]; mouth_go(rm["cmouth"], f(0.4), f(0.55)); K(ck, "rotation_euler", f(0.6), (0, 0, 0)); K(ck, "rotation_euler", f(0.7), (0, 0, R(-35)))
        drips(ck, [(-0.12, -0.12, 0.0), (0.12, -0.12, 0.0)], f(0.6), N, fall=0.6, size=0.05)
        b1 = bubble("NOT NOW.", (1.3, 2.6, 2.3), w=1.3, h=0.45, ts=0.26); appear_at(b1, f(0.72))
        caps3("THE CLOCK", "11:60", "DOESN'T WANT TO\nTALK ABOUT IT", (WHITE, RED, LBLUE), cuts=(0.25, 0.55))
        cam_key(c, 1, (2.0, -1.4, 3.0), (2.6, 3.0, 3.0), lens=32); cam_key(c, N, (2.4, 0.2, 3.1), (2.6, 3.0, 3.1), lens=32)

    elif name == "polite":
        rm = room(); O = oldyear((0.0, 1.45, 0)); D = dale((-1.0, -1.2, 0), 10); st = f(0.2); sl = f(0.45); wp = f(0.72)
        arms(D, 1, l=(10, 5), r=(10, 5)); arms(D, st, l=(170, 10), r=(170, 10)); K(D["torso"], "rotation_euler", st, (R(-10), 0, 0)); K(D["torso"], "rotation_euler", sl - 4, (0, 0, 0))
        for j, fr in enumerate(range(sl - 4, wp, 6)): arms(D, fr, l=(10 if j % 2 else 50, 0), r=(10 if j % 2 else 50, 0)); K(D["torso"], "rotation_euler", fr, (R(18 if j % 2 else 0), 0, 0))
        b1 = bubble("WELP.", (-1.3, -1.6, 3.3), w=1.1, h=0.5, ts=0.3); appear_at(b1, wp); talk(D, wp, wp + 10); arms(O, 1, l=(30, 10), r=(40, 0))
        caps3("THE POLITE SHIT", "STRETCHES.\nSLAPS KNEES.", "WELP.", (WHITE, YEL, GOLD), cuts=(0.2, 0.72))
        cam_key(c, 1, (-0.4, -6.4, 2.6), (-0.4, 0.4, 1.7), lens=28); cam_key(c, N, (-0.6, -5.4, 2.5), (-0.5, 0.4, 1.8), lens=28)

    elif name == "heading":
        rm = room(); O = oldyear((0.0, 1.45, 0)); arms(O, 1, l=(20, 10), r=(80, -10)); sp = shrimp(O["hands"][1], (0, -0.1, -0.1)); talk(O, f(0.1), f(0.8))
        b1 = bubble("OH, YOU GUYS\nHEADING OUT?", (0.9, 0.6, 2.65), w=2.1, h=0.85, ts=0.26); appear_at(b1, f(0.1)); K(O["neck"], "rotation_euler", f(0.1), (0, 0, R(-15)))
        caps3("OH,", "YOU GUYS\nHEADING OUT?", None, (WHITE, ROBE, None), cuts=(0.3, 0.9))
        cam_key(c, 1, (-0.2, -3.0, 2.4), (0.1, 1.4, 1.9), lens=30); cam_key(c, N, (-0.1, -2.6, 2.35), (0.15, 1.4, 1.95), lens=30)

    elif name == "gary":
        lt = f(0.06); vc = f(0.28); ds = f(0.62); rm = room(); lights(lt, True); O = oldyear((0.0, 1.45, 0)); arms(O, 1, l=(20, 10), r=(40, 0))
        G = gary((3.4, -1.0, 0), -40); arms(G, 1, l=(10, 5), r=(90, 0)); sw = box((0.2, 0.1, 0.3), WHITE, (3.9, 3.0, 1.6)); expr(O, lt, eyes="closed")
        vac = empty("vac", None, (0, 0, 0)); box((0.6, 0.5, 0.3), RED, (0, 0, 0.15), vac); bar((0, 0.1, 0.3), (0, 0.4, 1.3), 0.04, METAL, vac); box((0.3, 0.08, 0.1), INK, (0, 0.4, 1.32), vac)
        pts = [(1.4, 0.2), (0.6, 0.3), (-0.6, 0.3), (-1.4, 0.2), (-0.6, 0.0), (0.6, 0.0)]
        for j, (x, y) in enumerate(pts): a = vc + j * 7; K(G["root"], "location", a, (x, y - 0.7, 0)); K(vac, "location", a, (x, y + 0.05, 0)); K(G["root"], "rotation_euler", a, (0, 0, R(180 if j < 3 else 160)))
        K(G["root"], "location", vc - 6, (3.4, -1.0, 0)); appear_at(vac, vc - 6, pop=False); hide_from(vac, ds)
        K(G["root"], "location", ds, (7.0, 1.4, 0)); K(G["root"], "rotation_euler", ds, (0, 0, R(180))); arms(G, ds, l=(60, 0), r=(60, 0))
        for j, fr in enumerate(range(ds, N, 6)): arms(G, fr, l=(70 if j % 2 else 50, 10), r=(50 if j % 2 else 70, -10))
        plate = cyl(0.25, 0.03, WHITE, (0, -0.12, 0), G["hands"][0], rot=(R(90), 0, 0), verts=12); appear_at(plate, ds, pop=False); [K(O["legs"][k], "rotation_euler", vc + 8, (R(140), 0, 0)) for k in (0, 1)]
        caps3("LIGHTS ON.", "VACUUMS AROUND\nHIS FEET", "NOT EVEN GARY'S\nFUCKING HOUSE", (YEL, WHITE, RED), cuts=(0.28, 0.62))
        cam_key(c, 1, (1.0, -7.4, 3.0), (0.8, 0.8, 1.6), lens=26); cam_key(c, ds - 1, (0.4, -6.0, 2.6), (0.2, 0.8, 1.4), lens=26, kind="CONSTANT"); cam_key(c, ds, (4.8, -4.2, 2.6), (6.8, 2.0, 1.6), lens=28); cam_key(c, N, (5.4, -3.2, 2.5), (7.0, 2.0, 1.7), lens=28)

    elif name == "couple":
        rm = room(clock="11:75"); M = guest((4.6, 0.8, 0), seed=31, rot=-50); W = guest((5.4, 0.4, 0), seed=37, rot=50); sp = f(0.38)
        lamp = empty("lamp", None, (5.0, -0.4, 0)); cyl(0.05, 1.6, METAL, (0, 0, 0.8), lamp); cone(0.4, 0.2, 0.45, CREAM, (0, 0, 1.7), lamp, verts=10); cyl(0.3, 0.06, INK, (0, 0, 0.03), lamp)
        ch = [box((0.7, 0.7, 0.9), COUCH, (5.0 + d * 0.38, -1.4, 0.45)) for d in (-1, 1)]
        arms(M, 1, l=(80, -30), r=(80, -30)); arms(W, 1, l=(80, -30), r=(80, -30)); K(M["root"], "location", sp, (4.6, 0.8, 0)); K(W["root"], "location", sp, (5.4, 0.4, 0))
        K(M["root"], "location", f(0.8), (2.6, -0.4, 0)); K(W["root"], "location", f(0.8), (7.4, -0.4, 0)); K(M["root"], "rotation_euler", sp + 4, (0, 0, R(60))); K(W["root"], "rotation_euler", sp + 4, (0, 0, R(-60))); expr(M, sp, eyes="closed"); expr(W, sp, eyes="closed")
        for o, d in zip(ch, (-1, 1)): K(o, "location", sp, (5.0 + d * 0.38, -1.4, 0.45)); K(o, "location", f(0.8), (5.0 + d * 2.0, -1.0, 0.45))
        K(lamp, "rotation_euler", sp, (0, 0, 0)); K(lamp, "rotation_euler", f(0.6), (0, R(-40), 0)); K(lamp, "location", f(0.6), (5.0, -0.4, 0)); K(lamp, "location", f(0.85), (2.9, -0.6, 0.2))
        hp = []
        for k in range(4): hg = empty("heart", None, (5.0, 0.6, 2.4 + k * 0.4)); [ball((0.22, 0.1, 0.22), PINK, (s * 0.09, 0, 0.05), hg) for s in (-1, 1)]; cone(0.17, 0, 0.24, PINK, (0, 0, -0.09), hg, rot=(R(180), 0, 0), verts=4); hide_from(hg, sp + k * 3)
        caps3("11:75", "SICK OF\nEACH OTHER", "SPLIT UP THE\nDAMN FURNITURE", (RED, PINK, WHITE), cuts=(0.3, 0.58))
        cam_key(c, 1, (4.6, -5.6, 2.8), (5.0, 0.4, 1.7), lens=28); cam_key(c, N, (4.9, -6.8, 3.0), (5.0, 0.2, 1.6), lens=28)

    elif name == "buddy":
        rm = room(); O = oldyear((0.6, 1.45, 0)); D = dale((-2.2, -0.6, 0), 30); st = f(0.25)
        walk(D, 1, st, (-2.2, -0.6, 0), (-0.8, 1.1, 0), step=6); K(D["root"], "rotation_euler", st, (0, 0, R(30))); K(D["root"], "rotation_euler", st + 5, (0, 0, R(0)))
        K(D["root"], "location", st + 5, (-0.8, 1.45, 0)); K(D["hips"], "location", st + 4, (0, 0, 0.92)); K(D["hips"], "location", st + 8, (0, 0, 0.62)); [K(lp, "rotation_euler", st + 8, (R(80), 0, 0)) for lp in D["legs"]]
        arms(D, st + 10, l=(30, 10), r=(40, -40)); look(D, st + 10, -35); talk(D, f(0.4), f(0.95)); b1 = bubble("BUDDY, WHAT THE\nHELL'S GOING ON?", (-1.3, 0.4, 2.75), w=2.4, h=0.85, ts=0.25); appear_at(b1, f(0.4))
        caps3("SITS DOWN", "BUDDY,", "WHAT THE HELL'S\nGOING ON?", (WHITE, YEL, RED), cuts=(0.4, 0.6))
        cam_key(c, 1, (-0.4, -5.6, 2.6), (-0.4, 1.0, 1.6), lens=28); cam_key(c, N, (-0.2, -3.6, 2.4), (-0.1, 1.2, 1.7), lens=28)

    elif name == "hate":
        rm = room(); O = oldyear((0.0, 1.45, 0)); arms(O, 1, l=(40, -10), r=(40, -10)); K(O["torso"], "rotation_euler", 1, (R(12), 0, 0)); cry(O, f(0.08), N); talk(O, f(0.05), f(0.95)); look(O, 1, 0, 15)
        for k, (tx, t0, t1) in enumerate((("YOU ALL\nHATE ME.", 0.05, 0.3), ("I WAS IN\nTHE BATHROOM.", 0.32, 0.56), ("I HEARD EVERY\nGODDAMN WORD.", 0.58, 1.1))):
            b = bubble(tx, (1.0, 0.5, 2.3), w=1.6, h=0.7, ts=0.19); appear_at(b, f(t0)); hide_from(b, f(t1)) if t1 < 1 else None
        caps3("YOU ALL\nHATE ME", "IN THE\nBATHROOM", "EVERY\nGODDAMN WORD", (LBLUE, WHITE, RED), cuts=(0.32, 0.58))
        cam_key(c, 1, (0.5, -3.6, 2.3), (0.35, 1.4, 1.85), lens=30); cam_key(c, N, (0.4, -3.0, 2.2), (0.35, 1.4, 1.85), lens=30)

    elif name == "nice":
        rm = room(); O = oldyear((0.0, 1.45, 0)); arms(O, 1, l=(40, -10), r=(40, -10)); cry(O, 1, N)
        ring = []
        for k, a in enumerate((200, 230, 260, 290, 320, 340)): x = 2.6 * math.cos(R(a)); y = 0.4 + 2.0 * math.sin(R(a)); P = guest((x, y, 0), seed=k + 50, rot=-(a - 270) * 0.6); ring.append(P); arms(P, 1, l=(20, 5), r=(20, 5))
        D = dale((-1.1, 1.45, 0), 0); sit(D); G = gary((3.0, 0.6, 0), -40); expr(D, 1, eyes="closed"); expr(D, f(0.1), eyes="normal")
        sg = sign("SAY ONE\nNICE THING", (2.6, 3.0, 2.0), size=(1.6, 0.06, 0.9), color=WHITE, tcol=INK, tsize=0.28); appear_at(sg, f(0.42))
        caps3("WELL, SHIT.", "ONE NICE\nTHING", None, (WHITE, YEL, None), cuts=(0.32, 0.9))
        cam_key(c, 1, (0.4, -6.4, 3.2), (0.4, 0.6, 1.6), lens=26); cam_key(c, N, (0.3, -5.4, 3.0), (0.4, 0.6, 1.7), lens=26)

    elif name == "rash":
        rm = room(); O = oldyear((0.0, 1.45, 0)); arms(O, 1, l=(40, -10), r=(40, -10)); cry(O, 1, N)
        L = guest((-2.3, -0.2, 0), seed=2, rot=30); M = guest((2.0, -0.4, 0), seed=5, rot=-30); G = gary((0.3, -1.4, 0), 0); t1 = f(0.22); t2 = f(0.44)
        for P, a, b, tx, loc, w in ((L, 0.02, t1, "I LEARNED TO\nPARALLEL PARK", (-2.3, -0.6, 3.15), 2.1), (M, None, t2, "MY RASH\nCLEARED UP", (2.0, -0.8, 3.15), 1.8), (G, None, N, "I FOUND FIVE BUCKS\nIN A PARKING LOT", (0.3, -1.8, 3.3), 2.6)):
            st = f(a) if a else None
        b1 = bubble("I LEARNED TO\nPARALLEL PARK", (-2.1, -0.7, 2.85), w=2.1, h=0.8, ts=0.24); appear_at(b1, f(0.02)); hide_from(b1, t1); talk(L, f(0.02), t1)
        b2 = bubble("MY RASH\nCLEARED UP", (1.9, -0.8, 2.85), w=1.8, h=0.8, ts=0.24); appear_at(b2, t1); hide_from(b2, t2); talk(M, t1, t2); arms(M, t1, l=(20, 5), r=(140, -10))
        th = f(0.5); fv = f(0.68); K(G["neck"], "rotation_euler", th, (R(-20), 0, R(15))); arms(G, th, l=(10, 5), r=(140, -40)); expr(G, th, eyes="closed"); K(G["neck"], "rotation_euler", fv, (0, 0, 0)); expr(G, fv, eyes="wide"); arms(G, fv, l=(10, 5), r=(90, 0))
        b3 = bubble("I FOUND FIVE BUCKS\nIN A PARKING LOT", (0.3, -1.9, 3.0), w=2.7, h=0.8, ts=0.24); appear_at(b3, fv); talk(G, fv, N)
        bill = empty("bill", G["hands"][1], (0, -0.1, -0.05)); box((0.5, 0.03, 0.25), (0.45, 0.72, 0.45), (0, 0, 0), bill); text("$5", 0.14, (0.1, 0.4, 0.2), (0, -0.02, 0), bill, extrude=0.003); appear_at(bill, fv)
        caps3("PARALLEL PARK", "RASH\nCLEARED UP", "FIVE BUCKS", (WHITE, PINK, GREEN), cuts=(0.22, 0.44))
        cam_key(c, 1, (-1.4, -6.4, 2.8), (-1.2, 0, 1.9), lens=28); cam_key(c, t1, (1.0, -6.2, 2.8), (1.2, 0, 1.9), lens=28); cam_key(c, t2, (0.6, -6.0, 2.8), (0.4, 0, 1.9), lens=28); cam_key(c, N, (0.3, -5.0, 2.6), (0.3, 0, 1.9), lens=28)

    elif name == "putthere":
        rm = room(); O = oldyear((0.0, 1.45, 0)); arms(O, 1, l=(40, -10), r=(40, -10)); G = gary((1.8, -0.6, 0), -25)
        for j, fr in enumerate(range(1, f(0.3), 3)): K(O["neck"], "rotation_euler", fr, (R(4 if j % 2 else -2), 0, 0)); expr(O, fr, mouth="open" if j % 2 else "flat")
        b1 = bubble("THAT WAS ME.", (-0.2, 0.5, 2.6), w=1.6, h=0.45, ts=0.22); appear_at(b1, f(0.3)); hide_from(b1, f(0.62)); b2 = bubble("I PUT\nTHAT THERE.", (-0.2, 0.5, 2.6), w=1.4, h=0.7, ts=0.22); appear_at(b2, f(0.62)); talk(O, f(0.3), N)
        expr(G, f(0.64), eyes="wide", mouth="huge"); arms(G, f(0.64), l=(10, 5), r=(140, -40)); cry(G, f(0.7), N); cry(O, f(0.3), N)
        caps3("HIS CHIN\nSTARTS GOING", "THAT WAS ME", "I PUT\nTHAT THERE", (WHITE, LBLUE, GOLD), cuts=(0.3, 0.62))
        cam_key(c, 1, (0.8, -3.6, 2.4), (0.6, 1.0, 1.85), lens=28); cam_key(c, N, (0.7, -2.9, 2.3), (0.6, 1.0, 1.9), lens=28)

    elif name == "leaves":
        rm = room(); O = oldyear((0.0, 1.45, 0), seated=False); r_ = O["root"]; sit(O); st = f(0.35); D = dale((-1.8, -0.8, 0), 20); G = gary((1.9, -0.8, 0), -20); cr = crowd(1, N, 4, y=-1.8, xs=(-4.0, -2.6, 2.8, 4.2))
        for P in [D, G] + cr: cry(P, 1, N); arms(P, 1, l=(70, -20), r=(70, -20)); [K(P["torso"], "rotation_euler", fr, (R(10 if j % 2 else 0), 0, 0)) for j, fr in enumerate(range(1, N, 5))]
        arms(O, f(0.2), l=(60, -30), r=(60, -30)); K(O["hips"], "location", st - 3, (0, 0, 0.62)); K(O["hips"], "location", st + 3, (0, 0, 0.92)); [K(lp, "rotation_euler", st + 3, (0, 0, 0)) for lp in O["legs"]]
        pl = rm["plat"]; K(pl, "location", st, (0.2, -0.2, 0.5)); pl.parent = None
        walk(O, st + 4, f(0.86), (0.0, 1.45, 0), (-3.1, 3.6, 0), step=6); K(r_, "rotation_euler", st + 4, (0, 0, 0)); K(r_, "rotation_euler", st + 10, (0, 0, R(150))); arms(O, st + 6, l=(60, -10), r=(80, 10))
        K(pl, "location", st + 4, (0.0, 1.0, 1.5)); K(pl, "location", f(0.86), (-3.1, 3.2, 1.5)); hide_from(pl, f(0.86)); hide_from(O["root"], f(0.87))
        caps3("CRYING THEIR\nASSES OFF", "TIES HIS ROBE", "TAKES THE\nSHRIMP. GOES.", (LBLUE, ROBE, SHRIMP), cuts=(0.3, 0.55))
        cam_key(c, 1, (0.1, -7.2, 3.0), (-0.6, 1.0, 1.7), lens=26); cam_key(c, N, (-0.6, -6.4, 2.9), (-1.4, 1.6, 1.7), lens=26)

    elif name == "porch":
        reset(NIGHT); bpy.context.scene.view_settings.exposure = 0.3; plane((60, 60), SNOW); box((7, 3, 0.3), WOOD, (0, 0.5, 0.15)); box((12, 0.3, 5), WALL, (0, 2.2, 2.5)); box((1.4, 0.32, 2.6), WOODD, (0, 2.05, 1.6)); box((1.6, 0.4, 1.0), (1.0, 0.85, 0.4), (2.6, 2.05, 2.2))
        rnd = random.Random(4)
        for k in range(60): o = ball((0.06,) * 3, WHITE, (0, 0, 0)); x = rnd.uniform(-5, 5); y = rnd.uniform(-3, 2); z0 = rnd.uniform(0, 5); K(o, "location", 1, (x, y, z0 + 2), "LINEAR"); K(o, "location", N, (x + 0.6, y, z0 + 2 - N / 24 * 0.8), "LINEAR")
        O = oldyear((-0.9, 0.6, 0.3), 25, seated=False); B = baby((0.9, 0.3, 0.3), -25, s=0.62); pl = empty("plat", O["hands"][0], (0, -0.2, 0)); pl.rotation_euler = (R(90), 0, 0); cyl(0.5, 0.05, METAL, (0, 0, 0), pl, verts=16); shrimp_pile(pl, 4); arms(O, 1, l=(80, -10), r=(10, 5))
        hs = f(0.5); sl = empty("slp", None, (0, 0, 0)); [box((0.36, 0.5, 0.2), PINK, (x, 0, 0), sl) for x in (-0.25, 0.25)]; K(sl, "location", hs, (-0.5, 0.1, 1.2)); K(sl, "location", hs + 10, (0.5, -0.1, 0.8)); K(sl, "location", hs + 20, (0.8, -0.3, 0.45))
        arms(O, hs, l=(80, -10), r=(70, -30)); arms(O, hs + 12, l=(80, -10), r=(10, 5)); talk(B, f(0.05), f(0.35)); talk(O, f(0.62), N); arms(B, 1, l=(70, -45), r=(70, -45))
        b1 = bubble("HOW BAD IS\nIT IN THERE?", (1.3, -0.2, 2.6), w=2.0, h=0.8, ts=0.25); appear_at(b1, f(0.04)); hide_from(b1, f(0.42)); b2 = bubble("OH, KID,\nYOU'RE FUCKED.", (-1.3, -0.2, 2.8), w=2.1, h=0.8, ts=0.26); appear_at(b2, f(0.64))
        expr(B, f(0.75), eyes="wide")
        caps3("ON THE PORCH", "HANDS HIM\nTHE SLIPPERS", "OH, KID,\nYOU'RE FUCKED", (WHITE, PINK, RED), cuts=(0.42, 0.64))
        cam_key(c, 1, (0.2, -5.4, 2.2), (0, 0.6, 1.5), lens=28); cam_key(c, N, (0.1, -4.4, 2.1), (0, 0.6, 1.6), lens=28)

    elif name == "midnight":
        rm = room(); hit = f(0.02); lights(hit, True); sh = sign("2027", (0, -1.0, 3.2), size=(2.6, 0.06, 1.0), color=GOLD, tcol=RED, tsize=0.85); appear_at(sh, hit); hide_from(sh, f(0.3))
        confetti(hit, f(0.4), (0, -0.5, 0), n=60, h=5); sparks(hit, hit + 20, (0, -1.0, 2.5), n=30, color=YEL, spread=3.0, size=0.12)
        cr = crowd(1, N, 6, y=-1.4, xs=(-4.4, -3.0, -1.6, 1.6, 3.0, 4.4))
        for k, P in enumerate(cr): [arms(P, fr, l=(150, 20), r=(150, 20)) for fr in (hit,)]; arms(P, f(0.35) + k, l=(20, 5), r=(20, 5))
        B = baby((-3.1, 3.4, 0), 0, s=0.62); en = f(0.36); walk(B, en, f(0.58), (-3.1, 3.4, 0), (0.0, 1.0, 0), step=4); K(B["root"], "location", f(0.6), (0.0, 1.45, 0.0)); sit(B, 0.62); [K(lp, "rotation_euler", f(0.58), (0, 0, 0)) for lp in B["legs"]]; [K(lp, "rotation_euler", f(0.62), (R(80), 0, 0)) for lp in B["legs"]]
        [K(lp, "rotation_euler", f(0.68), (R(60), 0, 0)) for lp in B["legs"]]; arms(B, f(0.64), l=(160, 60), r=(160, 60)); K(B["hips"], "location", f(0.58), (0, 0, 0.92)); K(B["hips"], "location", f(0.62), (0, 0, 0.62))
        bt = bubble("WHERE THE HELL'S\nTHE SHRIMP?", (0.8, 0.4, 2.6), w=2.4, h=0.8, ts=0.24); appear_at(bt, f(0.72)); talk(B, f(0.72), N); rm["plat"].scale = (0, 0, 0)
        caps3("MIDNIGHT HITS\nLIKE A TRUCK", "FEET UP", "WHERE THE HELL'S\nTHE SHRIMP?", (GOLD, WHITE, SHRIMP), cuts=(0.34, 0.7))
        cam_key(c, 1, (0.1, -6.4, 2.9), (0, 0.4, 2.0), lens=24); cam_key(c, f(0.34), (0.1, -6.4, 2.9), (0, 0.4, 2.0), lens=24); cam_key(c, N, (0.1, -3.4, 2.2), (0, 1.3, 1.3), lens=28)

    elif name == "aging":
        m1 = f(0.3); m2 = f(0.55); rm = room(); B = baby((0, 1.45, 0), 0, s=0.62); sit(B, 0.62); arms(B, 1, l=(30, 20), r=(30, 20))
        st_ = box((0.42, 0.07, 0.11), BROWN, (0, -0.42, 0.2), B["neck"]); appear_at(st_, m1)
        rb = empty("rb", B["torso"], (0, 0, 0)); box((1.0, 0.68, 0.95), (0.55, 0.6, 0.78), (0, 0, 0.38), rb); ball((1.05, 0.82, 0.9), (0.55, 0.6, 0.78), (0, -0.16, 0.24), rb); appear_at(rb, m2)
        K(B["root"], "scale", m1 - 1, (0.62,) * 3, "CONSTANT"); K(B["root"], "scale", m1, (0.8,) * 3, "CONSTANT"); K(B["root"], "scale", m2 - 1, (0.8,) * 3, "CONSTANT"); K(B["root"], "scale", m2, (1.0,) * 3, "CONSTANT")
        for tx, t0, t1 in (("JUNE", 0.02, 0.3), ("THANKSGIVING", 0.32, 0.55)): sg = sign(tx, (-2.2, 2.9, 3.4), size=(2.3, 0.06, 0.55), color=WHITE, tcol=INK, tsize=0.4); appear_at(sg, f(t0)); hide_from(sg, f(t1))
        G = gary((2.4, -0.6, 0), -30); yl = f(0.66); look(G, yl - 6, -40, -15); expr(G, yl, eyes="wide", mouth="huge"); arms(G, yl, l=(150, 20), r=(150, 20)); bb = bubble("OH, SHIT!\nEVERYBODY\nGRAB A DRINK!", (2.6, -1.0, 2.9), w=2.2, h=1.1, ts=0.24); appear_at(bb, yl)
        ck = rm["clock"]; K(ck, "rotation_euler", yl, (0, 0, 0)); [K(ck, "rotation_euler", fr, (0, R(10 if j % 2 else -10), 0)) for j, fr in enumerate(range(yl, N, 4))]
        caps3("BY JUNE:\nA MUSTACHE", "THANKSGIVING:\nTHE ROBE", "GRAB A DRINK", (WHITE, ROBE, GOLD), cuts=(0.3, 0.66))
        cam_key(c, 1, (0.1, -3.4, 2.2), (0, 1.3, 1.3), lens=28); cam_key(c, f(0.6), (0.3, -4.6, 2.5), (0.4, 1.3, 1.7), lens=28); cam_key(c, yl, (1.4, -5.4, 3.0), (2.0, 1.2, 2.2), lens=26); cam_key(c, N, (1.6, -5.0, 3.0), (2.2, 1.6, 2.6), lens=26)

    h.finalize_caps()
    bpy.context.scene.frame_set(1)
    return N


if __name__ == "__main__":
    k = int(sys.argv[1]); N = int(sys.argv[2]); out = sys.argv[3]
    build(SHOTS[k][1], N)
    from kit import render_frames
    render_frames(out, N)
# composed with cap_y=1300
