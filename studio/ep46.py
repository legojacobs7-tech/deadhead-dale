"""Episode 46: Eight Seconds (random pick 2026-12-13-E)."""
import sys, random, math
sys.path.insert(0, "/home/claude/deadhead-dale/studio")

S = ["Dale's at a honky-tonk in Billings, Montana, and Gary just paid twenty bucks to put him on the mechanical bull.",
     "The bull's name is Widowmaker, and there's a light-up sign above it that just says SORRY.",
     "Dale climbs on, and the bull turns its head all the way around and says, oh, hell no, not this guy.",
     "The operator is a goat in a cowboy hat with a joystick and no goddamn mercy.",
     "The rule is eight seconds. Second one, the bull bucks so hard Dale's hat lands in a different bar across the street.",
     "Second two, his mustache hangs on with both hands and screams, the brave little bastard.",
     "Second three, time slows way down, and inside that one second Dale lives a whole other life.",
     "He meets a woman at the jukebox, they get married at the pool table, and Gary's best man in a tux made of napkins, the cheap asshole.",
     "They buy a house, have three kids, and the kids all ride mechanical bulls better than Dale, the showoff little shits.",
     "Second four, he gets old, and the kids move to Denver and never call, the ungrateful brats.",
     "Second five, he retires and takes up birdwatching, and every single bird he spots flips him off.",
     "Second six, his wife leaves him for the bull, which, honestly, fair as hell.",
     "Second seven, he's a ninety-year-old man on a mechanical bull in Billings, and he's never been so goddamn calm.",
     "The whole bar's chanting his name, the goat's crying on the joystick, and the SORRY sign switches to OKAY FINE.",
     "Second eight, the buzzer goes off, and Dale's young again, sweaty, shirt ripped clean off, belly out for God and everybody.",
     "The bull stops, turns around, says, respect, and throws him through the jukebox anyway, the sore-losing bitch.",
     "Dale crawls out of the jukebox, and the woman standing there says, you look familiar, and Dale says, lady, you left me for a fucking bull.",
     "Gary hands him a beer and says that was the most beautiful eight seconds he's ever seen, and swears he got it all on video, the lying dumbass.",
     "Then Gary slaps another twenty on the bar and yells, Widowmaker, one more time."]

SHOTS = [(i, n) for i, n in enumerate(['honky', 'widow', 'climb', 'goat', 'sec1', 'sec2', 'sec3', 'wedding', 'kids', 'old',
                                        'birds', 'wife', 'ninety', 'chant', 'eight', 'throw', 'familiar', 'video', 'again'])]

SFX = {"honky": [(0.05, "crowd", 0.45), (0.75, "cha", 0.35)],
       "widow": [(0.15, "buzz", 0.35), (0.7, "bulbpop", 0.4)],
       "climb": [(0.15, "squeak", 0.35), (0.45, "grind", 0.4), (0.8, "scratch", 0.3)],
       "goat": [(0.2, "baa", 0.45), (0.65, "beep", 0.35)],
       "sec1": [(0.02, "ding", 0.3), (0.3, "bullride", 0.9), (0.5, "whoosh", 0.3), (0.82, "glass", 0.4)],
       "sec2": [(0.0, "bullride", 0.7), (0.4, "gasp", 0.4)],
       "sec3": [(0.08, "slowmo", 0.9), (0.6, "choir", 0.5)],
       "wedding": [(0.08, "churchbell", 0.5), (0.45, "kiss", 0.4), (0.8, "applause", 0.4)],
       "kids": [(0.1, "party", 0.3), (0.5, "bullride", 0.6), (0.8, "boing", 0.35)],
       "old": [(0.4, "horn", 0.3), (0.75, "westwind", 0.6)],
       "birds": [(0.15, "crow", 0.6), (0.6, "flock", 0.45)],
       "wife": [(0.3, "moo", 0.45), (0.85, "rimshot", 0.35)],
       "ninety": [(0.1, "organ", 0.35)],
       "chant": [(0.02, "chant", 0.9), (0.45, "sob", 0.4), (0.78, "ding", 0.3)],
       "eight": [(0.03, "rodeobuzzer", 0.9), (0.4, "blanketrip", 0.5), (0.78, "tada", 0.35)],
       "throw": [(0.25, "grind", 0.3), (0.55, "whoosh", 0.3), (0.72, "jukebox", 0.9)],
       "familiar": [(0.05, "glass", 0.35), (0.4, "gasp", 0.35), (0.85, "scratch", 0.35)],
       "video": [(0.08, "beercan", 0.5), (0.45, "camera", 0.4), (0.88, "trombone", 0.35)],
       "again": [(0.2, "slam", 0.45), (0.55, "crowd", 0.45), (0.85, "bullride", 0.5)]}
for _k in list(SFX):
    SFX[_k] = [x for x in SFX[_k] if x[2] > 0]

INK = (0.08, 0.08, 0.1); GOLD = (0.95, 0.75, 0.15); RED = (0.85, 0.12, 0.1); BLUE = (0.2, 0.35, 0.8)
YEL = (0.98, 0.8, 0.1); GREEN = (0.15, 0.55, 0.3); ORANGE = (0.95, 0.45, 0.05); PINK = (0.95, 0.5, 0.65)
WOOD = (0.45, 0.28, 0.15); WOODD = (0.3, 0.18, 0.1); WALLC = (0.35, 0.22, 0.14); NEON = (1.0, 0.3, 0.55); NEONB = (0.3, 0.85, 1.0)
BULLC = (0.32, 0.2, 0.12); HORN = (0.95, 0.92, 0.8); FELT = (0.1, 0.5, 0.25); GARYSH = (0.25, 0.45, 0.25)
GOATC = (0.88, 0.86, 0.8); TANHAT = (0.7, 0.5, 0.25); LBLUE = (0.5, 0.75, 1.0); GRAYH = (0.88, 0.88, 0.88)
WIFESH = (0.85, 0.3, 0.45); WIFEHAIR = (0.85, 0.65, 0.25)


def build(name, N):
    import bpy
    from kit import (reset, person, cam_key, arms, walk, expr, talk, face, appear_at, hide_from, K, box, ball, mat,
                     cyl, cone, plane, text, empty, R, WHITE, BLACK, SKIN, BOOT, BROWN, MOUTH, PLAID, sign, confetti,
                     outdoor, cry, hat_obj, sparks)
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

    def clap(P, f0, f1, rate=5):
        for k, fr in enumerate(range(f0, f1, rate)):
            a = 18 if k % 2 else 2
            K(P["arms"][0], "rotation_euler", fr, (R(-80), 0, R(-a))); K(P["arms"][1], "rotation_euler", fr, (R(-80), 0, R(a)))

    def cut(fc, a_loc, a_tgt, a_lens, b_loc, b_tgt, b_lens):
        cam_key(c, fc - 1, a_loc, a_tgt, lens=a_lens, kind="CONSTANT"); cam_key(c, fc, b_loc, b_tgt, lens=b_lens)

    # ---------------------------------------------------------------- characters / props
    def dale(loc=(0, 0, 0), rot=0, shirt=PLAID, old=False, hat="dale"):
        D = person("dale", shirt=shirt, hat=hat); D["root"].location = loc; face(D, rot)
        if old:
            box((0.46, 0.08, 0.13), GRAYH, (0, -0.44, 0.2), D["neck"])            # white mustache
            for s in (-1, 1): box((0.12, 0.6, 0.3), GRAYH, (s * 0.42, 0.1, 0.45), D["neck"])   # white sideburns
        if shirt == SKIN:   # shirt ripped off: shreds on the shoulders, belly button
            for s in (-1, 1): box((0.3, 0.62, 0.15), PLAID, (s * 0.5, 0, 0.84), D["torso"], rot=(0, R(s * 20), 0))
            ball((0.08, 0.04, 0.08), (0.6, 0.4, 0.3), (0, -0.57, 0.2), D["torso"])
        return D

    def gary(loc, rot=0, tux=False):
        G = person("gary", shirt=WHITE if tux else GARYSH, pants=BLACK if tux else (0.4, 0.35, 0.3), hat=None, belly=False,
                   mustache=False, hair=(0.6, 0.6, 0.6), tie=BLACK if tux else None)
        box((0.5, 0.05, 0.08), BLACK, (0, -0.42, 0.42), G["neck"])      # glasses
        if tux:
            rnd = random.Random(4)
            for k in range(9):
                box((0.26, 0.03, 0.26), (0.97, 0.97, 0.95), (rnd.uniform(-0.35, 0.35), -0.31, rnd.uniform(0.0, 0.8)), G["torso"],
                    rot=(0, R(rnd.uniform(-30, 30)), 0))
        G["root"].location = loc; face(G, rot); return G

    def woman(loc, rot=0, old=False):
        P = person("wife", shirt=WIFESH, pants=(0.2, 0.25, 0.5), hat=None, belly=False, mustache=False,
                   hair=GRAYH if old else WIFEHAIR)
        box((0.84, 0.2, 0.9), GRAYH if old else WIFEHAIR, (0, 0.38, 0.35), P["neck"])
        P["root"].location = loc; face(P, rot); return P

    def kid(loc, rot=0, seed=0):
        rnd = random.Random(seed)
        P = person("kid%d" % seed, shirt=rnd.choice([(0.3, 0.5, 0.8), (0.9, 0.7, 0.2), (0.4, 0.75, 0.4)]), pants=(0.3, 0.3, 0.4),
                   hat=None, belly=False, mustache=False, hair=rnd.choice([(0.4, 0.25, 0.1), (0.85, 0.65, 0.25)]))
        P["root"].location = loc; P["root"].scale = (0.6, 0.6, 0.6); face(P, rot); return P

    def bull(loc, rot=0, s=1.0, base=True):
        g = empty("bull", None, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s, s, s)
        if base:
            cyl(2.4, 0.35, RED, (0, 0, 0.17), g, verts=16)                       # padded mat
            cyl(0.25, 0.9, (0.5, 0.5, 0.52), (0, 0, 0.75), g, verts=8)           # pole
        body = empty("bbody", g, (0, 0, 1.45))
        box((0.95, 2.0, 0.85), BULLC, (0, 0, 0), body)
        box((1.0, 0.7, 0.12), (0.15, 0.1, 0.06), (0, 0.05, 0.47), body)          # saddle pad
        cyl(0.06, 0.5, BLACK, (0, 0.95, 0.1), body, rot=(R(-60), 0, 0), verts=6)  # tail
        hd = empty("bhead", body, (0, -1.15, 0.15))
        box((0.75, 0.7, 0.7), BULLC, (0, 0, 0), hd)
        box((0.6, 0.25, 0.4), (0.25, 0.15, 0.1), (0, -0.42, -0.12), hd)          # snout
        for x in (-0.13, 0.13): box((0.07, 0.04, 0.07), BLACK, (x, -0.56, -0.08), hd)
        for x in (-1, 1):
            cone(0.12, 0.02, 0.6, HORN, (x * 0.55, 0, 0.3), hd, rot=(0, R(x * 60), 0), verts=6)
            box((0.14, 0.04, 0.16), WHITE, (x * 0.18, -0.36, 0.18), hd); box((0.07, 0.05, 0.1), BLACK, (x * 0.18, -0.39, 0.16), hd)
            box((0.2, 0.04, 0.05), BLACK, (x * 0.18, -0.36, 0.32), hd, rot=(0, R(-x * 20), 0))   # angry brows
        m = box((0.36, 0.05, 0.06), MOUTH, (0, -0.56, -0.25), hd); m["_s"] = (0.36, 0.05, 0.06)
        if not base:
            for x in (-0.3, 0.3):
                for y in (-0.7, 0.7): box((0.22, 0.22, 1.1), BULLC, (x, y, -0.85), body)
        return dict(root=g, body=body, head=hd, mouth=m)

    def buck(B, f0, f1, amp=22, rate=5, yaw=25):
        for k, fr in enumerate(range(f0, f1, rate)):
            sgn = 1 if k % 2 else -1
            K(B["body"], "rotation_euler", fr, (R(sgn * amp), R(-sgn * amp * 0.4), R((k % 4 - 1.5) * yaw)))
        K(B["body"], "rotation_euler", f1, (0, 0, 0))

    def ride(D, B, hold=True):
        D["root"].parent = B["body"]; D["root"].location = (0, 0.15, -0.5); D["root"].rotation_euler = (0, 0, 0)
        for s, lp in zip((-1, 1), D["legs"]): lp.rotation_euler = (R(-20), R(s * 55), 0)
        if hold: arms(D, 1, l=(40, 20), r=(150, 30))

    def goat(loc, rot=0, joystick=True):
        g = empty("goat", None, loc); g.rotation_euler = (0, 0, R(rot))
        for x in (-0.18, 0.18): box((0.18, 0.2, 0.8), GOATC, (x, 0, 0.4), g)
        box((0.18, 0.2, 0.1), (0.25, 0.2, 0.18), (-0.18, -0.02, 0.03), g); box((0.18, 0.2, 0.1), (0.25, 0.2, 0.18), (0.18, -0.02, 0.03), g)
        ball((0.75, 0.6, 1.0), GOATC, (0, 0, 1.25), g)
        arm = []
        for x in (-1, 1):
            a = empty("garm", g, (x * 0.38, -0.05, 1.5)); box((0.16, 0.16, 0.6), GOATC, (0, 0, -0.28), a)
            box((0.17, 0.17, 0.1), (0.25, 0.2, 0.18), (0, 0, -0.6), a); a.rotation_euler = (R(-60), 0, 0); arm.append(a)
        hd = empty("ghead", g, (0, -0.1, 1.95))
        ball((0.5, 0.75, 0.5), GOATC, (0, -0.15, 0), hd)
        for x in (-1, 1):
            box((0.1, 0.04, 0.1), (0.9, 0.75, 0.1), (x * 0.16, -0.48, 0.1), hd); box((0.1, 0.05, 0.03), BLACK, (x * 0.16, -0.5, 0.1), hd)
            box((0.32, 0.12, 0.1), GOATC, (x * 0.36, 0, 0.05), hd, rot=(0, R(x * 25), 0))
            cone(0.06, 0.01, 0.35, (0.5, 0.45, 0.4), (x * 0.12, 0.05, 0.38), hd, rot=(R(30), 0, 0), verts=5)
        box((0.12, 0.08, 0.3), (0.85, 0.85, 0.82), (0, -0.42, -0.35), hd)        # beard
        box((0.1, 0.06, 0.05), (0.3, 0.2, 0.2), (0, -0.53, -0.05), hd)
        hat = empty("ghat", hd, (0, 0, 0.3))
        cyl(0.55, 0.05, TANHAT, (0, 0, 0), hat, verts=12); box((0.5, 0.45, 0.32), TANHAT, (0, 0, 0.18), hat)
        box((0.52, 0.47, 0.06), (0.3, 0.18, 0.1), (0, 0, 0.06), hat)
        tears = []
        for x in (-1, 1):
            for k in range(3): tears.append((box((0.07, 0.07, 0.1), (0.3, 0.65, 1.0), (x * 0.18, -0.5, 0.05), hd), x, k))
        con = None
        if joystick:
            con = empty("console", None, loc)
            box((1.6, 0.8, 1.1), (0.25, 0.25, 0.28), (0, -0.85, 0.55), con)
            box((1.0, 0.04, 0.3), (0.1, 0.9, 0.3), (0, -1.26, 0.8), con)
            stick = empty("stick", con, (0, -0.9, 1.1)); cyl(0.05, 0.5, BLACK, (0, 0, 0.25), stick, verts=6)
            ball((0.18, 0.18, 0.18), RED, (0, 0, 0.52), stick)
            con["stick"] = stick.name
            for x in (-0.5, 0.5): ball((0.12, 0.12, 0.08), [GOLD, RED][x > 0], (x, -1.0, 1.12), con)
        return dict(root=g, head=hd, arms=arm, tears=tears, console=con)

    def goat_cry(G, f0, f1):
        for (t, s, k) in G["tears"]:
            for fr in range(f0, f1, 12):
                ph = fr + k * 4
                K(t, "location", ph, (s * 0.18, -0.5, 0.05), "LINEAR"); K(t, "location", ph + 11, (s * 0.45, -0.8, -0.9), "LINEAR")

    def jukebox(loc, rot=0, broken=False):
        g = empty("juke", None, loc); g.rotation_euler = (0, 0, R(rot))
        box((1.6, 0.9, 2.0), (0.6, 0.1, 0.08), (0, 0, 1.0), g)
        cyl(0.8, 0.9, (0.6, 0.1, 0.08), (0, 0, 2.0), g, rot=(R(90), 0, 0), verts=16)
        cyl(0.62, 0.92, (1.0, 0.75, 0.2), (0, 0, 2.0), g, rot=(R(90), 0, 0), verts=16)
        box((1.1, 0.92, 0.7), (0.35, 0.8, 1.0) if not broken else INK, (0, 0, 1.45), g)
        for k in range(4): box((0.06, 0.94, 1.5), [NEON, NEONB, GOLD, NEON][k], (-0.45 + k * 0.3, 0, 0.8), g)
        if broken:
            rnd = random.Random(2)
            for k in range(10):
                box((0.25, 0.25, 0.08), [(0.6, 0.1, 0.08), (0.35, 0.8, 1.0), GOLD][k % 3],
                    (rnd.uniform(-1.4, 1.4), rnd.uniform(-1.4, -0.4), 0.05), g, rot=(0, 0, rnd.uniform(0, 3)))
        return g

    def pooltable(loc, rot=0):
        g = empty("pool", None, loc); g.rotation_euler = (0, 0, R(rot))
        box((2.4, 4.2, 0.25), WOODD, (0, 0, 0.85), g); box((2.0, 3.8, 0.27), FELT, (0, 0, 0.87), g)
        for x in (-1, 1):
            for y in (-1, 1): box((0.25, 0.25, 0.8), WOODD, (x * 1.0, y * 1.9, 0.4), g)
        rnd = random.Random(5)
        for k in range(7):
            ball((0.12, 0.12, 0.12), [RED, YEL, BLUE, ORANGE, GREEN, WHITE, BLACK][k], (rnd.uniform(-0.8, 0.8), rnd.uniform(-1.6, 1.6), 1.06), g)
        return g

    def honkytonk(bg=(0.12, 0.07, 0.06), juke=True, pool=True, sorry="SORRY", ring=True):
        reset(bg)
        plane((60, 60), WOOD)
        for x in range(-30, 31, 1): box((0.04, 60, 0.01), WOODD, (x, 0, 0.005))
        box((60, 0.3, 9), WALLC, (0, 8, 4.5))
        for x in range(-30, 31, 2): box((0.08, 0.32, 9), (0.28, 0.17, 0.1), (x, 7.9, 4.5))
        text("HONKY TONK", 0.9, NEON, (-6.5, 7.7, 6.3), extrude=0.05); text("COLD BEER", 0.6, NEONB, (6.5, 7.7, 6.4), extrude=0.05)
        # bar counter on the left
        box((1.0, 10, 1.2), WOODD, (-9.0, 0, 0.6)); box((1.3, 10.2, 0.12), (0.2, 0.1, 0.05), (-9.0, 0, 1.25))
        for k in range(6): cyl(0.1, 0.4, [(0.55, 0.3, 0.1), (0.2, 0.55, 0.2)][k % 2], (-9.0, -4 + k * 1.6, 1.5), verts=8)
        for k in range(4): cyl(0.35, 0.08, RED, (-7.9, -3.5 + k * 2.2, 1.0), verts=10)
        if juke: jukebox((6.0, 6.6, 0), 0)
        if pool: pooltable((6.5, -1.0, 0), 90)
        sg = None
        if ring:
            sg = sign(sorry, (0, 6.5, 5.4), size=(3.2, 0.2, 1.1), color=INK, tcol=(1.0, 0.25, 0.2), tsize=0.75)
        return sg

    def crowd(n, seed, y, x0=-5.5, dx=1.4, rot=0):
        rnd = random.Random(seed); out = []
        for k in range(n):
            P = person("c%d" % k, shirt=rnd.choice([(0.3, 0.5, 0.8), (0.7, 0.3, 0.6), (0.85, 0.7, 0.3), (0.3, 0.6, 0.4), PLAID]),
                       pants=(0.25, 0.25, 0.4), hat=None, belly=rnd.random() < 0.5, mustache=rnd.random() < 0.5,
                       hair=rnd.choice([(0.2, 0.12, 0.05), (0.85, 0.7, 0.3), (0.1, 0.1, 0.1)]))
            hat = empty("ch", P["neck"], (0, 0, 0.75))
            if rnd.random() < 0.6:
                col = rnd.choice([TANHAT, (0.15, 0.12, 0.1), WHITE])
                cyl(0.62, 0.05, col, (0, 0, 0), hat, verts=12); box((0.6, 0.55, 0.35), col, (0, 0, 0.18), hat)
            P["root"].location = (x0 + k * dx, y + rnd.uniform(-0.4, 0.4), 0); face(P, rot + rnd.uniform(-15, 15))
            out.append(P)
        return out

    def scoreboard(n, loc=(4.2, 7.6, 4.6), slow=False):
        g = empty("score", None, loc)
        box((2.0, 0.2, 1.3), INK, (0, 0, 0), g)
        text("0:0%d" % n, 0.85, RED, (0, -0.12, -0.05), g, extrude=0.02)
        return g

    def bird(loc, rot=0, col=(0.3, 0.45, 0.8), flip_at=None, s=1.0):
        g = empty("bird", None, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s, s, s)
        ball((0.4, 0.5, 0.4), col, (0, 0, 0.25), g); ball((0.28, 0.28, 0.28), col, (0, -0.25, 0.5), g)
        cone(0.07, 0.0, 0.2, ORANGE, (0, -0.42, 0.5), g, rot=(R(90), 0, 0), verts=5)
        for x in (-0.07, 0.07): box((0.05, 0.03, 0.06), BLACK, (x, -0.38, 0.55), g)
        box((0.18, 0.03, 0.04), BLACK, (0, -0.39, 0.62), g, rot=(0, R(10), 0))
        w = empty("wing", g, (0.2, 0, 0.3)); box((0.08, 0.3, 0.2), col, (0, 0, 0), w)
        fing = box((0.06, 0.06, 0.25), col, (0, -0.05, 0.2), w)
        if flip_at:
            K(w, "rotation_euler", flip_at - 1, (0, R(60), 0), "CONSTANT"); K(w, "rotation_euler", flip_at, (R(-40), R(-10), 0))
        return g

    def house(loc):
        g = empty("house", None, loc)
        box((6, 5, 3.4), (0.85, 0.82, 0.7), (0, 0, 1.7), g)
        cone(4.6, 0, 2.2, (0.55, 0.2, 0.15), (0, 0, 4.5), g, rot=(0, 0, R(45)), verts=4)
        box((1.0, 0.1, 2.0), (0.4, 0.25, 0.15), (0, -2.52, 1.0), g)
        for x in (-1.9, 1.9): box((1.1, 0.1, 1.0), (0.45, 0.7, 0.85), (x, -2.52, 2.0), g)
        return g

    def beer(parent, loc=(0, -0.05, -0.12)):
        b = empty("beer", parent, loc)
        cyl(0.12, 0.35, (0.85, 0.6, 0.1), (0, 0, 0), b, verts=8); cyl(0.125, 0.08, WHITE, (0, 0, 0.2), b, verts=8)
        return b

    def bill(parent, loc=(0, -0.12, -0.1)):
        b = empty("bill", parent, loc); box((0.5, 0.02, 0.22), (0.45, 0.7, 0.4), (0, 0, 0), b)
        text("20", 0.12, (0.1, 0.35, 0.15), (0, -0.02, 0), b, extrude=0.005)
        return b

    # ---------------------------------------------------------------- shots
    if name == "honky":
        honkytonk()
        B = bull((0, 3.5, 0), 0)
        G = gary((-2.6, -1.0, 0), 30)
        D = dale((-1.0, -1.4, 0), -20)
        bl = bill(G["hands"][1]); arms(G, 1, r=(20, 0)); arms(G, f(0.45), r=(80, 0)); arms(G, f(0.75), r=(10, 0))
        K(bl, "location", f(0.74), (0, -0.12, -0.1)); hide_from(bl, f(0.76))
        tw = text("$20", 0.5, (0.45, 0.85, 0.45), (-1.6, -1.6, 3.2), extrude=0.03); appear_at(tw, f(0.5))
        expr(D, f(0.6), eyes="wide")
        crowd(5, 3, 6.0, x0=-6.5, dx=1.6, rot=0)
        caps3("A HONKY-TONK\nIN BILLINGS, MONTANA", "GARY PAID\nTWENTY BUCKS", "TO PUT DALE ON\nTHE MECHANICAL BULL",
              (WHITE, (0.45, 0.85, 0.45), RED), cuts=(0.35, 0.62))
        cam_key(c, 1, (-3.0, -9.0, 3.6), (-0.5, 1.5, 1.8), lens=24); cam_key(c, N, (-1.6, -6.6, 2.8), (-1.0, 0.5, 1.8), lens=28)

    elif name == "widow":
        sg = honkytonk()
        B = bull((0, 3.5, 0), 0)
        sign("WIDOWMAKER", (0, 1.0, 0.6), size=(3.0, 0.12, 0.6), color=(0.2, 0.12, 0.08), tcol=GOLD, tsize=0.38)
        # SORRY sign blinks on
        for k, fr in enumerate(range(f(0.45), f(0.75), 3)):
            K(sg, "scale", fr, (1, 1, 1) if k % 2 else (0.0, 0.0, 0.0), "CONSTANT")
        K(sg, "scale", 1, (0, 0, 0), "CONSTANT"); K(sg, "scale", f(0.75), (1, 1, 1), "CONSTANT")
        caps3("HIS NAME IS\nWIDOWMAKER", "A LIGHT-UP SIGN\nABOVE IT", "JUST SAYS\nSORRY", (GOLD, WHITE, RED), cuts=(0.4, 0.65))
        cam_key(c, 1, (2.0, -4.6, 1.6), (0, 2.6, 1.8), lens=26); cut(f(0.45), (1.0, -3.6, 1.8), (0, 2.6, 2.0), 28, (0.6, -2.6, 2.6), (0, 6.5, 5.0), 30); cam_key(c, N, (0.4, -1.6, 2.8), (0, 6.5, 5.3), lens=32)

    elif name == "climb":
        honkytonk()
        B = bull((0, 3.5, 0), 0)
        D = dale((0, 0, 0), 0)
        ride(D, B)
        K(D["root"], "location", 1, (1.6, 0.15, -1.5)); K(D["root"], "location", f(0.3), (0, 0.15, -0.5))
        hd = B["head"]
        K(hd, "rotation_euler", f(0.35), (0, 0, 0)); K(hd, "rotation_euler", f(0.5), (0, 0, R(180)))
        mouth_go(B["mouth"], f(0.52), f(0.92), rate=4, amt=4)
        expr(D, f(0.5), eyes="wide", mouth="open")
        bb = bubble("OH, HELL NO.\nNOT THIS GUY.", (1.0, 4.5, 3.8), col=RED, w=2.0, h=0.9, ts=0.27, rot=90); appear_at(bb, f(0.53))
        caps3("DALE CLIMBS ON", "THE BULL TURNS\nITS HEAD ALL\nTHE WAY AROUND", "OH, HELL NO.\nNOT THIS GUY.", (WHITE, GOLD, RED), cuts=(0.3, 0.52))
        cam_key(c, 1, (3.0, -3.6, 2.6), (0, 3.5, 2.0), lens=26); cam_key(c, f(0.3), (3.4, -2.8, 2.8), (0, 3.4, 2.3), lens=26)
        cut(f(0.36), (3.4, -2.8, 2.8), (0, 3.4, 2.3), 26, (6.4, 2.6, 3.0), (0, 3.2, 2.5), 28); cam_key(c, N, (5.8, 2.6, 3.0), (0, 3.2, 2.6), lens=30)

    elif name == "goat":
        honkytonk(ring=False)
        B = bull((-4.0, 5.0, 0), 160)
        Gt = goat((0, 0, 0), 0)
        stick = bpy.data.objects[Gt["console"]["stick"]]
        for k, fr in enumerate(range(f(0.5), N, 4)): K(stick, "rotation_euler", fr, (R(25 if k % 2 else -25), R(-20 if k % 3 else 20), 0))
        K(Gt["arms"][1], "rotation_euler", f(0.45), (R(-60), 0, 0)); K(Gt["arms"][1], "rotation_euler", f(0.5), (R(-80), 0, R(10)))
        sign("OPERATOR", (0, -1.32, 0.35), size=(1.4, 0.05, 0.35), color=GOLD, tcol=INK, tsize=0.22)
        caps3("THE OPERATOR\nIS A GOAT", "COWBOY HAT.\nJOYSTICK.", "NO GODDAMN\nMERCY", (WHITE, TANHAT, RED), cuts=(0.3, 0.6))
        cam_key(c, 1, (-1.4, -5.6, 2.6), (0, 0, 2.0), lens=28); cam_key(c, f(0.6), (-0.6, -3.8, 2.4), (0, -0.6, 1.9), lens=30)
        cam_key(c, N, (0.4, -3.2, 2.0), (0, -0.4, 2.1), lens=32)

    elif name == "sec1":
        honkytonk()
        B = bull((0, 3.5, 0), 0)
        D = dale((0, 0, 0), 0); ride(D, B)
        sb = scoreboard(1)
        rl = text("8 SECONDS", 1.0, GOLD, (0, 1.0, 4.4), extrude=0.06); hide_from(rl, f(0.3))
        buck(B, f(0.3), f(0.62), amp=25, rate=4)
        # hat leaves the head and flies out the window
        hide_from(D["hat"], f(0.4))
        fh = hat_obj("dale", None, (0, 0, 0)); fh.location = (0, 3.5, 3.3)
        appear_at(fh, f(0.4), pop=False)
        K(fh, "location", f(0.4), (0, 3.5, 3.3), "LINEAR"); K(fh, "location", f(0.6), (-12.0, 9.5, 6.0), "LINEAR")
        K(fh, "rotation_euler", f(0.4), (0, 0, 0), "LINEAR"); K(fh, "rotation_euler", f(0.6), (R(360), 0, R(720)), "LINEAR")
        box((2.6, 0.4, 2.0), (0.6, 0.8, 0.95), (-12.0, 7.9, 5.0))       # window
        # the other bar across the street
        ob = empty("otherbar", None, (60, 60, 0))
        plane((40, 40), (0.3, 0.3, 0.32), (0, 0, 0.0), parent=ob)
        box((14, 6, 6), (0.55, 0.45, 0.6), (0, 6, 3), ob)
        sign("THE OTHER BAR", (0, 2.8, 5.0), size=(6, 0.2, 1.2), color=(0.15, 0.1, 0.2), tcol=NEONB, tsize=0.7, parent=ob)
        box((2.0, 0.2, 2.6), (0.25, 0.15, 0.1), (0, 2.9, 1.3), ob)
        h2 = hat_obj("dale", None, (0, 0, 0)); h2.location = (58.5, 59.0, 6.0); appear_at(h2, f(0.65), pop=False)
        K(h2, "location", f(0.65), (58.5, 59.0, 7.0), "LINEAR"); K(h2, "location", f(0.82), (60.0, 61.6, -0.6), "LINEAR")
        K(h2, "rotation_euler", f(0.65), (0, 0, 0), "LINEAR"); K(h2, "rotation_euler", f(0.82), (R(20), 0, R(400)), "LINEAR")
        caps3("THE RULE:\nEIGHT SECONDS", "SECOND ONE", "HIS HAT LANDS IN\nA DIFFERENT BAR", (GOLD, WHITE, RED), cuts=(0.28, 0.5))
        cam_key(c, 1, (3.0, -4.0, 3.2), (0, 3.0, 2.6), lens=26); cam_key(c, f(0.6), (2.0, -3.0, 3.4), (-3.0, 4.5, 3.6), lens=24)
        cut(f(0.62), (2.0, -3.0, 3.4), (-3.0, 4.5, 3.6), 24, (60.0, 44.0, 4.0), (60.0, 61.0, 2.6), 26); cam_key(c, N, (60.0, 48.0, 3.4), (60.0, 61.0, 2.2), lens=28)

    elif name == "sec2":
        honkytonk()
        B = bull((0, 3.5, 0), 0)
        D = dale((0, 0, 0), 0, hat=None); ride(D, B)
        scoreboard(2)
        buck(B, 1, N, amp=14, rate=4)
        # little arms on the mustache
        for x in (-1, 1):
            a = empty("marm", D["neck"], (x * 0.2, -0.46, 0.2)); box((0.04, 0.04, 0.25), BROWN, (0, -0.06, 0.1), a, rot=(R(-40), 0, 0))
            box((0.06, 0.06, 0.06), BROWN, (0, -0.14, 0.2), a)
        expr(D, 1, eyes="wide", mouth="huge")
        sc_ = bubble("AAAAAAAH!", (0.9, 2.6, 3.9), col=RED, w=2.4, h=0.7, ts=0.42); appear_at(sc_, f(0.3))
        caps3("SECOND TWO", "HIS MUSTACHE HANGS\nON WITH BOTH HANDS", "THE BRAVE LITTLE\nBASTARD", (WHITE, (0.75, 0.55, 0.35), RED), cuts=(0.2, 0.6))
        cam_key(c, 1, (0.6, 0.4, 3.4), (0, 3.6, 3.0), lens=32); cam_key(c, N, (0.4, 1.2, 3.3), (0, 3.6, 3.05), lens=36)

    elif name == "sec3":
        honkytonk(bg=(0.15, 0.2, 0.35))
        B = bull((0, 3.5, 0), 0)
        D = dale((0, 0, 0), 0, hat=None); ride(D, B)
        B["body"].rotation_euler = (R(20), R(-8), R(15))
        expr(D, 1, eyes="wide", mouth="open")
        sb = scoreboard(3)
        crowd(5, 7, 6.0, x0=-6.5, dx=1.4, rot=0)
        # slow clock, floating dust
        clk = empty("clock", None, (0, 1.0, 5.6)); cyl(1.0, 0.1, WHITE, (0, 0, 0), clk, rot=(R(90), 0, 0), verts=20)
        hand = empty("hand", clk, (0, -0.08, 0)); box((0.08, 0.04, 0.8), INK, (0, 0, 0.35), hand)
        K(hand, "rotation_euler", 1, (0, 0, 0), "LINEAR"); K(hand, "rotation_euler", N, (0, R(30), 0), "LINEAR")
        appear_at(clk, f(0.1))
        rnd = random.Random(8)
        for k in range(40):
            p = box((0.06, 0.06, 0.06), (0.9, 0.85, 0.6), (rnd.uniform(-4, 4), rnd.uniform(0, 6), rnd.uniform(0.5, 5)))
            K(p, "location", 1, tuple(p.location), "LINEAR"); K(p, "location", N, (p.location[0], p.location[1], p.location[2] + 0.3), "LINEAR")
        caps3("SECOND THREE", "TIME SLOWS\nWAY DOWN", "DALE LIVES A\nWHOLE OTHER LIFE", (WHITE, LBLUE, GOLD), cuts=(0.18, 0.5))
        cam_key(c, 1, (4.0, -3.0, 3.0), (0, 3.5, 2.8), lens=28); cam_key(c, N, (-3.0, -3.4, 3.4), (0, 3.5, 3.0), lens=30)

    elif name == "wedding":
        honkytonk(bg=(0.2, 0.12, 0.14), pool=False, ring=False)
        jukebox((-3.0, 6.6, 0), 0)
        pooltable((1.0, 2.0, 0), 90)
        D = dale((-0.4, -0.2, 0), -10, hat=None)
        W = woman((0.9, -0.2, 0), 10)
        Gy = gary((3.0, -0.4, 0), 20, tux=True)
        for x in (-2.2, 4.2):
            cyl(0.08, 3.6, WHITE, (x, 0.6, 1.8), verts=6)
        arch = empty("arch", None, (1.0, 0.6, 3.6))
        for k in range(12):
            a = k / 11 * math.pi
            ball((0.4, 0.4, 0.4), [PINK, WHITE][k % 2], (math.cos(a) * 3.2, 0, math.sin(a) * 0.9), arch)
        appear_at(arch, f(0.3))
        hearts = []
        for k in range(5):
            h = text("<3", 0.5, PINK, (-1.5 + k * 0.9, -0.8, 3.0 + (k % 2) * 0.5), rot=(R(90), 0, R(0)), extrude=0.03)
            appear_at(h, f(0.4) + k * 2)
        ido = bubble("I DO.", (0.3, -0.8, 3.6), col=RED, w=1.4, h=0.6, ts=0.34); appear_at(ido, f(0.35)); hide_from(ido, f(0.62))
        caps3("MEETS A WOMAN\nAT THE JUKEBOX", "MARRIED AT\nTHE POOL TABLE", "GARY: BEST MAN\nIN NAPKINS, THE\nCHEAP ASSHOLE", (WHITE, PINK, RED), cuts=(0.25, 0.55))
        cam_key(c, 1, (-2.0, -7.0, 2.8), (-1.6, 5.0, 1.8), lens=26)
        cut(f(0.25), (-2.0, -6.6, 2.8), (-1.6, 5.0, 1.8), 26, (0.0, -6.4, 2.6), (1.0, 0.0, 2.0), 28)
        cut(f(0.57), (0.6, -5.8, 2.6), (1.2, 0.0, 2.0), 30, (3.4, -3.6, 2.4), (3.0, -0.4, 2.0), 30)
        cam_key(c, N, (3.4, -3.2, 2.4), (3.0, -0.4, 2.1), lens=32)

    elif name == "kids":
        reset((0.6, 0.78, 0.95)); outdoor(asphalt=False)
        house((0, 10, 0))
        box((40, 0.15, 1.0), WHITE, (0, 5.5, 0.5))      # picket fence
        D = dale((-4.0, 0.5, 0), 20, hat=None)
        W = woman((-5.2, 0.8, 0), 20)
        ks = []
        for k, x in enumerate((-0.5, 2.4, 5.3)):
            Bk = bull((x, 1.5, 0), (k - 1) * 15, s=0.55)
            Kd = kid((0, 0, 0), 0, seed=k); ride(Kd, Bk, hold=False); Kd["root"].scale = (1.1, 1.1, 1.1)
            arms(Kd, 1, l=(0, 10), r=(170, 20))
            buck(Bk, f(0.15) + k * 2, N, amp=25, rate=4)
            ks.append(Kd)
        expr(D, f(0.5), eyes="closed")
        th = text("SHOWOFFS.", 0.5, RED, (-4.0, -0.2, 3.4), extrude=0.03); appear_at(th, f(0.65))
        caps3("A HOUSE.\nTHREE KIDS.", "ALL RIDE BULLS\nBETTER THAN DALE", "THE SHOWOFF\nLITTLE SHITS", (WHITE, GOLD, RED), cuts=(0.3, 0.6))
        cam_key(c, 1, (1.6, -7.0, 2.6), (2.0, 1.5, 1.4), lens=22); cam_key(c, N, (2.0, -6.0, 2.2), (2.2, 1.5, 1.3), lens=22)

    elif name == "old":
        reset((0.75, 0.6, 0.5)); outdoor(ground=(0.5, 0.55, 0.3), asphalt=False)
        house((0, 10, 0))
        plane((6, 60), (0.3, 0.3, 0.32), (8.0, 0, 0.01))
        D = dale((-1.5, 1.0, 0), -40, old=True, hat="dale")
        K(D["torso"], "rotation_euler", 1, (R(12), 0, 0))
        W = woman((-2.8, 1.4, 0), -30, old=True)
        cr = empty("kcar", None, (8.0, 2.0, 0))
        from kit import car as _car
        cc = _car((0, 0, 0), 180, color=(0.2, 0.5, 0.7)); cc.parent = cr
        sign("DENVER OR BUST", (0, 2.2, 2.4), size=(2.4, 0.1, 0.5), color=WHITE, tcol=RED, tsize=0.26, parent=cr)
        K(cr, "location", f(0.35), (8.0, 2.0, 0), "LINEAR"); K(cr, "location", f(0.7), (8.0, 40.0, 0), "LINEAR")
        ph = empty("phone", None, (0.9, -0.4, 0.9)); box((0.5, 0.4, 0.2), (0.85, 0.8, 0.7), (0, 0, 0), ph)
        box((0.6, 0.2, 0.15), (0.85, 0.8, 0.7), (0, 0, 0.18), ph)
        nc = text("0 NEW CALLS", 0.26, (0.95, 0.95, 0.95), (0.9, -0.7, 1.45), extrude=0.02); appear_at(nc, f(0.75))
        caps3("SECOND FOUR:\nHE GETS OLD", "THE KIDS MOVE\nTO DENVER", "NEVER CALL. THE\nUNGRATEFUL BRATS", (WHITE, LBLUE, RED), cuts=(0.3, 0.62))
        cam_key(c, 1, (-3.0, -6.0, 2.6), (-1.5, 1.0, 1.8), lens=28); cam_key(c, f(0.35), (-2.6, -5.4, 2.6), (-1.0, 1.0, 1.8), lens=28)
        cut(f(0.4), (-2.6, -5.4, 2.6), (-1.0, 1.0, 1.8), 28, (2.0, -4.0, 2.6), (8.0, 12.0, 1.2), 26); cam_key(c, f(0.72), (2.6, -4.0, 2.6), (8.0, 30.0, 1.2), lens=26)
        cut(f(0.74), (2.6, -4.0, 2.6), (8.0, 30.0, 1.2), 26, (-1.6, -4.4, 1.8), (-1.2, 0.0, 1.4), 28); cam_key(c, N, (-1.6, -4.0, 1.8), (-1.2, 0.0, 1.5), lens=30)

    elif name == "birds":
        reset((0.62, 0.78, 0.95)); outdoor(ground=(0.42, 0.62, 0.3), asphalt=False)
        rnd = random.Random(6)
        for k in range(12):
            x = rnd.uniform(-12, 12); y = rnd.uniform(8, 24)
            cone(1.3, 0, 3.4, (0.15, 0.45, 0.2), (x, y, 2.3), verts=6); cyl(0.2, 1.0, BROWN, (x, y, 0.5), verts=5)
        D = dale((0, -1.0, 0), 180, old=True)
        bino = empty("bino", D["neck"], (0, -0.5, 0.45))
        for x in (-0.12, 0.12): cyl(0.09, 0.3, INK, (x, -0.1, 0), bino, rot=(R(90), 0, 0), verts=8)
        arms(D, 1, l=(150, -10), r=(150, 10))
        branch = box((14, 0.25, 0.25), BROWN, (0, 4.0, 3.0))
        bs = []
        for k in range(6):
            b = bird((-5.0 + k * 2.0, 4.0, 3.12), 0, col=[(0.3, 0.45, 0.8), (0.85, 0.25, 0.2), (0.9, 0.8, 0.2), (0.4, 0.3, 0.2)][k % 4],
                     flip_at=f(0.35) + k * 5, s=1.8)
        sign("RETIRED", (-3.0, -3.0, 1.0), size=(1.6, 0.1, 0.5), color=WHITE, tcol=INK, tsize=0.3)
        caps3("SECOND FIVE:\nBIRDWATCHING", "EVERY SINGLE BIRD", "FLIPS HIM OFF", (WHITE, LBLUE, RED), cuts=(0.3, 0.55))
        cam_key(c, 1, (-2.6, -5.6, 2.8), (0, 3.0, 2.6), lens=24); cam_key(c, N, (-2.0, -4.6, 2.9), (0, 3.5, 2.8), lens=26)

    elif name == "wife":
        reset((0.75, 0.55, 0.45)); outdoor(ground=(0.5, 0.55, 0.3), asphalt=False)
        house((-6, 10, 0))
        D = dale((-3.0, 1.0, 0), -20, old=True)
        W = woman((0.0, 1.0, 0), -90, old=True)
        B = bull((1.4, 1.0, 0), -90, s=0.8, base=False)
        for k, fr in enumerate(range(1, N, 6)): K(B["root"], "location", fr, (1.4 + fr / N * 6, 1.0, 0.15 if k % 2 else 0.0))
        K(W["root"], "location", 1, (0.0, 1.0, 0), "LINEAR"); K(W["root"], "location", N, (6.0, 1.0, 0), "LINEAR")
        sb_ = sign("SUITCASE", (0, 0, 0), size=(0.6, 0.3, 0.45), color=(0.55, 0.2, 0.2), tcol=WHITE, tsize=0.1, parent=W["hands"][0])
        sb_.location = (0, 0, -0.3)
        hr = text("<3", 0.7, PINK, (2.2, 0.8, 3.4), extrude=0.03); appear_at(hr, f(0.35))
        K(hr, "location", f(0.35), (0.7 + f(0.35) / N * 6, 0.8, 3.0), "LINEAR"); K(hr, "location", N, (6.7, 0.8, 3.0), "LINEAR")
        arms(D, f(0.6), l=(20, 50), r=(20, 50))
        caps3("SECOND SIX", "HIS WIFE LEAVES\nHIM FOR THE BULL", "HONESTLY,\nFAIR AS HELL", (WHITE, PINK, GOLD), cuts=(0.15, 0.65))
        cam_key(c, 1, (-0.5, -5.4, 2.2), (0.5, 1.0, 1.5), lens=30); cam_key(c, N, (3.5, -5.4, 2.2), (4.6, 1.0, 1.5), lens=30)

    elif name == "ninety":
        honkytonk(bg=(0.15, 0.2, 0.35))
        B = bull((0, 3.5, 0), 0)
        D = dale((0, 0, 0), 0, old=True); ride(D, B, hold=False)
        arms(D, 1, l=(10, 10), r=(10, 10))
        expr(D, 1, eyes="closed")
        buck(B, 1, N, amp=9, rate=10, yaw=10)
        scoreboard(7)
        ag = text("AGE: 90", 0.5, WHITE, (-2.4, 3.0, 4.2), extrude=0.03); appear_at(ag, f(0.4))
        zen = text("CALM.", 0.6, LBLUE, (2.4, 3.0, 4.2), extrude=0.03); appear_at(zen, f(0.7))
        caps3("SECOND SEVEN", "A NINETY-YEAR-OLD\nMAN ON A BULL", "NEVER BEEN SO\nGODDAMN CALM", (WHITE, GRAYH, LBLUE), cuts=(0.2, 0.62))
        cam_key(c, 1, (0.0, -3.6, 2.8), (0, 3.5, 3.0), lens=28); cam_key(c, N, (0.0, -1.0, 3.2), (0, 3.5, 3.3), lens=32)

    elif name == "chant":
        sg = honkytonk(sorry="SORRY")
        sg2 = sign("OKAY FINE", (0, 6.45, 5.4), size=(3.2, 0.2, 1.1), color=INK, tcol=(0.3, 1.0, 0.4), tsize=0.7)
        hide_from(sg, f(0.78)); appear_at(sg2, f(0.78))
        B = bull((0, 3.5, 0), 0)
        D = dale((0, 0, 0), 0, old=True); ride(D, B, hold=False); expr(D, 1, eyes="closed")
        buck(B, 1, N, amp=9, rate=10, yaw=10)
        C = crowd(7, 11, -1.5, x0=-6.0, dx=1.6, rot=180)
        for k, P in enumerate(C):
            for j, fr in enumerate(range(1 + k, N, 8)): arms(P, fr, l=(170 if j % 2 else 120, 20), r=(170 if j % 2 else 120, 20))
        ch = text("DALE! DALE! DALE!", 0.6, GOLD, (0, 0.5, 5.0), extrude=0.03); appear_at(ch, f(0.05))
        Gt = goat((-4.5, 3.5, 0), 40)
        goat_cry(Gt, f(0.35), N)
        caps3("THE WHOLE BAR\nCHANTS HIS NAME", "THE GOAT CRIES\nON THE JOYSTICK", "SORRY SWITCHES\nTO OKAY FINE", (GOLD, WHITE, (0.3, 1.0, 0.4)), cuts=(0.35, 0.7))
        cam_key(c, 1, (0.0, -8.0, 3.0), (0, 2.0, 2.6), lens=24); cam_key(c, f(0.34), (0.0, -7.0, 3.0), (0, 2.5, 2.8), lens=24)
        cut(f(0.36), (0.0, -7.0, 3.0), (0, 2.5, 2.8), 24, (-2.6, -0.6, 2.4), (-4.5, 3.5, 2.0), 30); cam_key(c, f(0.68), (-2.8, -0.2, 2.4), (-4.5, 3.5, 2.1), lens=32)
        cut(f(0.7), (-2.8, -0.2, 2.4), (-4.5, 3.5, 2.1), 32, (0.4, -1.0, 3.4), (0, 6.5, 5.2), 30); cam_key(c, N, (0.4, -0.4, 3.6), (0, 6.5, 5.3), lens=32)

    elif name == "eight":
        honkytonk()
        B = bull((0, 3.5, 0), 0)
        D = dale((0, 0, 0), 0, shirt=SKIN, hat=None); ride(D, B, hold=False)
        arms(D, f(0.3), l=(170, 30), r=(170, 30))
        expr(D, f(0.3), eyes="wide", mouth="huge")
        scoreboard(8)
        bz = text("BZZZZZT!", 0.9, RED, (0, 1.0, 5.2), extrude=0.05); appear_at(bz, f(0.03)); hide_from(bz, f(0.3))
        for k in range(10):
            sw = box((0.08, 0.08, 0.14), (0.4, 0.7, 1.0), (0, 3.4, 3.2))
            appear_at(sw, f(0.45) + k, pop=False)
            K(sw, "location", f(0.45) + k, ((k - 5) * 0.05, 3.4, 3.3), "LINEAR"); K(sw, "location", f(0.45) + k + 10, ((k - 5) * 0.3, 2.8, 2.2), "LINEAR"); hide_from(sw, f(0.45) + k + 11)
        sparks(f(0.4), f(0.6), (0, 3.0, 3.0), n=16, seed=3, color=(0.85, 0.15, 0.1), spread=3.0)
        gd = text("FOR GOD AND\nEVERYBODY", 0.4, GOLD, (2.6, 2.6, 4.2), extrude=0.03); appear_at(gd, f(0.75))
        caps3("SECOND EIGHT:\nTHE BUZZER", "YOUNG AGAIN.\nSHIRT RIPPED OFF.", "BELLY OUT FOR GOD\nAND EVERYBODY", (RED, WHITE, GOLD), cuts=(0.25, 0.6))
        cam_key(c, 1, (0.0, -4.0, 3.0), (0, 3.5, 3.0), lens=28); cam_key(c, N, (1.2, -1.4, 2.8), (0, 3.5, 3.0), lens=30)

    elif name == "throw":
        honkytonk(pool=False)
        jukebox((5.5, 0.8, 0), -90)
        B = bull((0, 3.5, 0), 0)
        D = dale((0, 0, 0), 0, shirt=SKIN, hat=None)
        hd = B["head"]
        K(hd, "rotation_euler", 1, (0, 0, 0)); K(hd, "rotation_euler", f(0.18), (0, 0, R(180)))
        mouth_go(B["mouth"], f(0.2), f(0.38), rate=4, amt=4)
        rs = bubble("RESPECT.", (0.9, 0.8, 4.4), col=INK, w=1.8, h=0.6, ts=0.36); appear_at(rs, f(0.2)); hide_from(rs, f(0.45))
        ride(D, B, hold=False); expr(D, f(0.2), eyes="wide")
        K(B["body"], "rotation_euler", f(0.5), (0, 0, 0)); K(B["body"], "rotation_euler", f(0.56), (R(-35), R(30), R(-40)))
        K(B["body"], "rotation_euler", f(0.7), (0, 0, 0))
        # Dale leaves the bull and flies into the jukebox
        K(D["root"], "location", f(0.55), (0, 0.15, -0.5), "CONSTANT")
        dfly = dale((0, 0, 0), -90, shirt=SKIN, hat=None)
        appear_at(dfly["root"], f(0.56), pop=False)
        K(dfly["root"], "location", f(0.56), (0.0, 3.5, 1.8), "LINEAR"); K(dfly["root"], "location", f(0.72), (5.4, 0.8, 0.6), "LINEAR")
        K(dfly["root"], "rotation_euler", f(0.56), (0, R(-80), R(-90)), "LINEAR"); K(dfly["root"], "rotation_euler", f(0.72), (0, R(-100), R(-90)), "LINEAR")
        expr(dfly, f(0.56), eyes="wide", mouth="huge")
        hide_from(D["root"], f(0.56))
        sparks(f(0.72), f(0.85), (5.3, 0.8, 1.6), n=22, seed=5, color=(0.35, 0.8, 1.0), spread=3.0)
        cr = text("CRASH!", 0.8, ORANGE, (4.6, -0.4, 3.4), extrude=0.04); appear_at(cr, f(0.73))
        caps3("THE BULL STOPS:\nRESPECT.", "THROWS HIM THROUGH\nTHE JUKEBOX ANYWAY", "THE SORE-LOSING\nBITCH", (WHITE, ORANGE, RED), cuts=(0.4, 0.74))
        cam_key(c, 1, (-1.0, -4.0, 3.0), (0.5, 3.0, 2.8), lens=26); cam_key(c, f(0.5), (-1.0, -4.4, 3.0), (1.0, 3.0, 2.6), lens=26)
        cam_key(c, N, (-1.0, -5.0, 3.0), (3.6, 1.2, 1.6), lens=24)

    elif name == "familiar":
        honkytonk(pool=False, ring=False)
        jukebox((0, 2.6, 0), 0, broken=True)
        D = dale((0, 1.6, 0), 0, shirt=SKIN, hat=None)
        K(D["root"], "location", 1, (0, 2.0, -0.5)); K(D["root"], "location", f(0.2), (0, 0.8, 0))
        K(D["root"], "rotation_euler", 1, (R(50), 0, 0)); K(D["root"], "rotation_euler", f(0.2), (0, 0, 0))
        W = woman((1.8, -0.4, 0), 45)
        talk(W, f(0.25), f(0.45))
        b1 = bubble("YOU LOOK\nFAMILIAR.", (2.0, -1.0, 2.9), col=INK, w=1.8, h=0.9, ts=0.3); appear_at(b1, f(0.25)); hide_from(b1, f(0.5))
        talk(D, f(0.5), f(0.95))
        b2 = bubble("LADY, YOU LEFT ME\nFOR A FUCKING BULL.", (0.2, -1.0, 2.6), col=RED, w=3.0, h=0.9, ts=0.28); appear_at(b2, f(0.52))
        caps3("CRAWLS OUT\nOF THE JUKEBOX", "YOU LOOK\nFAMILIAR", "YOU LEFT ME FOR\nA FUCKING BULL", (WHITE, PINK, RED), cuts=(0.25, 0.5))
        cam_key(c, 1, (0.6, -5.6, 2.4), (0.6, 1.0, 1.4), lens=26); cam_key(c, N, (0.6, -5.0, 2.4), (0.6, 0.4, 1.7), lens=26)

    elif name == "video":
        honkytonk(pool=False)
        D = dale((-0.8, 0, 0), 30, shirt=SKIN, hat=None)
        Gy = gary((0.9, 0, 0), -30)
        bb = beer(Gy["hands"][0]); arms(Gy, 1, l=(70, 0)); arms(Gy, f(0.15), l=(80, -20))
        K(bb, "location", f(0.15), (0, -0.05, -0.12))
        phn = empty("phone", Gy["hands"][1], (0, -0.12, -0.1)); box((0.22, 0.03, 0.4), INK, (0, 0, 0), phn)
        scr = box((0.18, 0.02, 0.34), (0.05, 0.05, 0.05), (0, -0.02, 0), phn)
        arms(Gy, f(0.5), r=(100, 0))
        talk(Gy, f(0.05), f(0.9))
        mb = bubble("MOST BEAUTIFUL\nEIGHT SECONDS\nI EVER SAW.", (2.0, -0.8, 2.9), col=INK, w=2.0, h=1.0, ts=0.2); appear_at(mb, f(0.1)); hide_from(mb, f(0.5))
        gv = bubble("GOT IT ALL\nON VIDEO.", (2.0, -0.8, 2.9), col=INK, w=1.7, h=0.7, ts=0.24); appear_at(gv, f(0.5))
        cap_ = sign("LENS CAP ON", (1.5, -1.0, 1.25), size=(1.2, 0.05, 0.32), color=YEL, tcol=INK, tsize=0.17); appear_at(cap_, f(0.72))
        caps3("GARY HANDS\nHIM A BEER", "SWEARS HE GOT\nIT ALL ON VIDEO", "THE LYING\nDUMBASS", (WHITE, GOLD, RED), cuts=(0.3, 0.7))
        cam_key(c, 1, (0.0, -5.4, 2.4), (0, 0, 1.6), lens=28); cam_key(c, f(0.68), (0.4, -4.4, 2.3), (0.4, 0, 1.7), lens=28); cam_key(c, N, (0.8, -5.0, 2.2), (0.8, 0, 1.7), lens=28)

    elif name == "again":
        honkytonk()
        B = bull((0, 3.5, 0), 0)
        Gy = gary((-6.8, -1.6, 0), -70)
        bl = bill(Gy["hands"][1]); arms(Gy, 1, r=(150, 0)); arms(Gy, f(0.2), r=(70, 0))
        K(bl, "location", f(0.19), (0, -0.12, -0.1))
        tw = text("$20", 0.5, (0.45, 0.85, 0.45), (-8.0, -1.6, 2.4), extrude=0.03); appear_at(tw, f(0.22))
        talk(Gy, f(0.4), f(0.9))
        om = bubble("WIDOWMAKER,\nONE MORE TIME!", (-5.4, -2.2, 3.0), col=RED, w=2.4, h=0.8, ts=0.28); appear_at(om, f(0.42))
        D = dale((-4.6, -1.0, 0), 20, shirt=SKIN, hat=None)
        expr(D, f(0.5), eyes="wide", mouth="open")
        mouth_go(B["mouth"], f(0.75), N, rate=4, amt=3)
        sorry = sign("SORRY", (0, 6.45, 5.4), size=(3.2, 0.2, 1.1), color=INK, tcol=(1.0, 0.25, 0.2), tsize=0.75)
        caps3("GARY SLAPS\nANOTHER TWENTY", "ON THE BAR", "WIDOWMAKER,\nONE MORE TIME", ((0.45, 0.85, 0.45), WHITE, RED), cuts=(0.2, 0.4))
        cam_key(c, 1, (-5.0, -6.6, 2.6), (-6.2, -1.2, 1.6), lens=28); cam_key(c, f(0.7), (-4.0, -7.0, 2.8), (-4.6, -0.6, 2.0), lens=26)
        cam_key(c, N, (-1.0, -6.0, 3.2), (-0.6, 3.0, 2.4), lens=24)

    finalize_caps()
    bpy.context.scene.frame_set(1)
    return N


if __name__ == "__main__":
    import bpy
    k = int(sys.argv[1]); N = int(sys.argv[2]); out = sys.argv[3]
    build(SHOTS[k][1], N)
    from kit import render_frames
    render_frames(out, N)
