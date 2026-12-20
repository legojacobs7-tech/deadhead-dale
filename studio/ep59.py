"""Episode 59: Tarp It (random pick 2026-12-17-B)."""
import sys, random, math
sys.path.insert(0, "/home/claude/deadhead-dale/studio")

S = [l for l in '''Dale's tarping a flatbed load at a truck stop outside Pueblo, Colorado, and the wind is blowing sixty goddamn miles an hour.
He gets one corner strapped down, and the tarp says, don't you fucking dare.
It's forty feet of black vinyl, it's got opinions, and it has never been folded right for shit.
It rips out of his hands and slaps a parked cattle hauler so hard the cows inside say sorry, and they didn't do shit.
Dale grabs it again, and now he's flying, ten feet up, hanging on like a big dumbass kite.
A seagull flies alongside him and says, first time? Pueblo's a thousand miles from the ocean, and the seagull won't say why, the weird bastard.
They sail over the fuel island. Every trucker down there looks up, and not one of them helps, the lazy pricks.
Then the tarp takes him up into a cloud, and up there is a whole town of tarps that blew off trucks.
The mayor is a blue tarp named Phyllis, who used to cover a swimming pool in Tucson. She says, we're free up here, Dale. Nobody ratchets our asses down.
Dale says, lady, I got a load of drywall due in Cheyenne by noon, and I'm not getting fired over a goddamn shower curtain.
That's when the tarps see the ratchet strap in his back pocket, and the whole cloud goes real fucking quiet.
They drop him. He lands right back on his flatbed, flat on his ass, and the tarp comes down on top of him like a big sweaty blanket.
And for the first time ever, it lets him fold it. Corners to the middle. A perfect little square. It even says, thanks, man.
Dale's never been prouder in his damn life. He holds it up so the whole fuel island can see that shit.
They start a slow clap. The seagull wipes its eye.
Then the tarp whispers, you know you still have to put me on the load, right?
Dale looks at the perfect little square, looks at the drywall, says, oh, for fuck's sake, and starts unfolding it.'''.split("\n")]

SHOTS = list(enumerate(['wind', 'dare', 'vinyl', 'slap', 'kite', 'gull', 'island', 'cloud', 'phyllis', 'drywall', 'quiet', 'drop', 'fold',
                        'proud', 'clap', 'whisper', 'unfold']))

SFX = {"wind": [(0.02, "windmachine", 0.6), (0.35, "tarpflap", 0.8)],
       "dare": [(0.05, "ratchet", 1.0), (0.85, "scratch", 0.4)],
       "vinyl": [(0.03, "tarpflap", 0.7)],
       "slap": [(0.12, "cowsorry", 1.0)],
       "kite": [(0.05, "whoosh", 0.5), (0.4, "windmachine", 0.5)],
       "gull": [(0.04, "seagull", 1.0), (0.85, "rimshot", 0.3)],
       "island": [(0.1, "horn", 0.4), (0.6, "crowd", 0.3)],
       "cloud": [(0.03, "cloudtown", 1.0), (0.5, "choir", 0.4)],
       "phyllis": [(0.04, "gavel", 0.4), (0.8, "applause", 0.3)],
       "drywall": [(0.9, "rimshot", 0.4)],
       "quiet": [(0.25, "gasp", 0.5), (0.6, "whispers", 0.4)],
       "drop": [(0.03, "whoosh", 0.4), (0.3, "thud", 0.7), (0.62, "splat", 0.4)],
       "fold": [(0.12, "pageflip", 0.5), (0.3, "pageflip", 0.5), (0.82, "tada", 0.4)],
       "proud": [(0.1, "choir", 0.3), (0.5, "crowd", 0.3)],
       "clap": [(0.02, "slowclap", 0.9), (0.6, "sob", 0.3)],
       "whisper": [(0.9, "scratch", 0.4)],
       "unfold": [(0.45, "trombone", 0.3), (0.7, "tarpflap", 0.7)]}
SFX = {k: [x for x in v if x[2] > 0] for k, v in SFX.items()}

INK = (0.08, 0.08, 0.1); GOLD = (0.95, 0.75, 0.15); RED = (0.85, 0.12, 0.1); YEL = (0.98, 0.8, 0.1); GREEN = (0.15, 0.55, 0.3); LBLUE = (0.5, 0.75, 1.0)
SKY = (0.32, 0.55, 0.86); ASPH = (0.22, 0.22, 0.24); GRAY = (0.45, 0.45, 0.48); METAL = (0.72, 0.74, 0.78); DRYW = (0.93, 0.92, 0.86); TARP = (0.06, 0.06, 0.07)
BLUET = (0.15, 0.4, 0.85); ORANGE = (0.95, 0.5, 0.1); SILVER = (0.75, 0.77, 0.8); TGREEN = (0.2, 0.55, 0.3); ALUM = (0.8, 0.8, 0.82); PRAIRIE = (0.62, 0.52, 0.32)
COW = (0.95, 0.95, 0.93); STRAP = (0.98, 0.78, 0.05); CLOUD = (0.97, 0.97, 1.0)


def build(name, N):
    import bpy
    from common import tools
    from kit import (reset, person, cam_key, arms, walk, expr, talk, face, hide_from, K, box, ball, cyl, cone, plane, text, empty, mat,
                     R, WHITE, BLACK, SKIN, BROWN, MOUTH, PLAID, sign, confetti, semi, trucker)
    h = tools(N); f = h.f; appear_at = h.appear_at; caps3 = h.caps3; cut = h.cut; mouth_go = h.mouth_go
    facebits = h.facebits; hop = h.hop; puff = h.puff; sparks = h.sparks; c = None

    # ------------------------------------------------------------ truck stop: flatbed along +x from x=-0.5 (deck top z=1.55), cab at x<0, fuel island at x=-14, cattle hauler y=9
    def lot(exp=0.8, hauler=True, island=True, truckers=False):
        reset(SKY); bpy.context.scene.view_settings.exposure = exp
        plane((300, 300), ASPH)
        for x in range(-30, 31, 6): box((0.15, 6, 0.01), WHITE, (x, 5, 0.02))
        for k in range(3): box((300, 1, 6), [(0.75, 0.62, 0.45), (0.62, 0.5, 0.42), (0.5, 0.45, 0.48)][k], (0, 90 - k * 0.1, 2 + k * 4))
        g = empty("store", None, (0, 28, 0)); box((22, 6, 4.5), (0.85, 0.8, 0.68), (0, 3, 2.25), g); box((22.5, 6.5, 0.5), RED, (0, 3, 4.7), g)
        box((9, 0.3, 1.6), RED, (0, -0.1, 6.0), g); text("TRUCK STOP", 1.1, WHITE, (0, -0.3, 6.0), g)
        semi((-1.8, 0, 0), -90, trailer=False, label="")
        box((13, 2.6, 0.3), GRAY, (6.0, 0, 1.4)); box((11, 1.6, 1.3), DRYW, (6.4, 0.35, 2.2)); text("DRYWALL", 0.5, (0.5, 0.5, 0.5), (6.4, -0.47, 2.2), extrude=0.01)
        for x in (10.2, 11.5):
            for y in (-1.15, 1.15): cyl(0.55, 0.45, BLACK, (x, y, 0.55), rot=(R(90), 0, 0), verts=12)
        T = []
        if island:
            ig = empty("island", None, (-15, 7, 0)); box((10, 5, 0.3), (0.9, 0.9, 0.9), (0, 0, 5.2), ig); box((10.2, 5.2, 0.6), RED, (0, 0, 5.6), ig)
            for x in (-3, 3): cyl(0.25, 5, METAL, (x, 0, 2.5), ig, verts=8)
            for x in (-3, 0, 3): box((0.8, 0.6, 1.6), (0.85, 0.85, 0.85), (x, 0.8, 0.8), ig); box((0.6, 0.1, 0.4), INK, (x, 0.48, 1.2), ig)
            if truckers:
                for k in range(5): P = trucker("t%d" % k, seed=k + 3); P["root"].location = (-19 + k * 1.9, 4.0 + (k % 2) * 0.6, 0); face(P, -60 + k * 10); T.append(P)
        if hauler:
            hg = empty("hauler", None, (7, 9, 0)); box((12, 2.6, 3.0), ALUM, (0, 0, 2.3), hg)
            for z in (1.6, 2.4, 3.2): box((11.6, 0.05, 0.25), INK, (0, -1.31, z), hg)
            for x in (3.5, 4.8): cyl(0.55, 2.7, BLACK, (x, 0, 0.55), hg, rot=(R(90), 0, 0), verts=12)
        return dict(truckers=T)

    def tarp(loc, w=3.2, hgt=2.4, parent=None, face_on=True, s=1.0, col=TARP):
        g = empty("tarp", parent, loc); g.scale = (s, s, s)
        box((w, 0.06, hgt), col, (0, 0, 0), g)
        for x in (-1, 1):
            for z in (-1, 1): cyl(0.06, 0.08, METAL, (x * (w / 2 - 0.15), -0.04, z * (hgt / 2 - 0.15)), g, rot=(R(90), 0, 0), verts=6)
        m = facebits(g, (0, -0.05, 0.1), s=1.6 if w > 2 else 0.6, brow="angry") if face_on else None
        return g, m

    def flap(o, f0, f1, amp=12, rate=4, axis=0):
        for i, fr in enumerate(range(f0, f1, rate)):
            r = [0, 0, 0]; r[axis] = R(amp if i % 2 else -amp); r[2] += R(amp * 0.5 if i % 3 else -amp * 0.3); K(o, "rotation_euler", fr, tuple(r))

    def dale(loc, rot=0):
        D = person("dale"); D["root"].location = loc; face(D, rot); return D

    def gull(loc, s=1.0, rot=0):
        g = empty("gull", None, loc); g.scale = (s, s, s); g.rotation_euler = (0, 0, R(rot))
        ball((0.4, 0.9, 0.38), WHITE, (0, 0, 0), g); ball((0.32, 0.32, 0.32), WHITE, (0, -0.5, 0.2), g); cone(0.07, 0, 0.25, ORANGE, (0, -0.75, 0.18), g, rot=(R(90), 0, 0), verts=5)
        for x in (-1, 1): box((0.06, 0.04, 0.08), BLACK, (x * 0.12, -0.6, 0.28), g)
        m = box((0.12, 0.04, 0.03), ORANGE, (0, -0.78, 0.1), g); m["_s"] = (0.12, 0.04, 0.03)
        W = []
        for s_ in (-1, 1): w = empty("w", g, (s_ * 0.15, 0, 0.1)); box((1.1, 0.4, 0.05), (0.8, 0.82, 0.86), (s_ * 0.55, 0, 0), w); W.append(w)
        return dict(root=g, wings=W, mouth=m)

    def wings_flap(G, f0, f1, rate=5):
        for j, fr in enumerate(range(f0, f1, rate)):
            for s_, w in zip((-1, 1), G["wings"]): K(w, "rotation_euler", fr, (0, R(-s_ * (30 if j % 2 else -20)), 0))

    def sky(bg=SKY, exp=0.8, ground=True):
        reset(bg); bpy.context.scene.view_settings.exposure = exp
        if ground:
            plane((400, 400), PRAIRIE, (0, 0, -60))
            rnd = random.Random(2)
            for k in range(30): box((rnd.uniform(4, 10), rnd.uniform(4, 10), 0.5), (0.5, 0.45, 0.28), (rnd.uniform(-80, 80), rnd.uniform(-20, 120), -59.6))
        rnd = random.Random(5)
        for k in range(14): ball((rnd.uniform(3, 7), rnd.uniform(2, 4), rnd.uniform(1.5, 2.5)), CLOUD, (rnd.uniform(-40, 40), rnd.uniform(20, 70), rnd.uniform(-5, 20)), sub=1)

    def hanging(loc=(0, 0, 0)):
        """Dale hanging under the tarp kite. Returns (group, Dale, tarp, tarp mouth)."""
        g = empty("kite", None, loc)
        D = dale((0, 0, 0), 0); D["root"].parent = g; arms(D, 1, l=(170, 10), r=(170, -10))
        for lp, a in zip(D["legs"], (15, -10)): lp.rotation_euler = (R(a), 0, 0)
        tg, tm = tarp((0, 0.2, 4.4), 4.2, 2.6, g); tg.rotation_euler = (R(-60), 0, 0)
        return g, D, tg, tm

    def cows(parent_loc=(7, 9, 0)):
        M = []
        for k in range(4):
            hd = empty("cow", None, (parent_loc[0] - 4 + k * 2.6, parent_loc[1] - 1.32, 2.3 + (k % 2) * 0.6)); box((0.7, 0.3, 0.55), COW, (0, 0, 0), hd)
            box((0.25, 0.05, 0.2), BLACK, (0.15, -0.16, 0.1), hd); box((0.4, 0.06, 0.2), (0.95, 0.7, 0.7), (0, -0.17, -0.18), hd)
            M.append(facebits(hd, (0, -0.17, 0.08), s=0.5, brow="sad"))
        return M

    # ------------------------------------------------------------ shots
    if name == "wind":
        lot(); D = dale((2.6, -0.95, 1.55), 0)
        tg, tm = tarp((5.6, -0.4, 3.6), 4.0, 2.4, face_on=False); flap(tg, 1, N, amp=18, rate=3)
        arms(D, 1, l=(80, 10), r=(80, -10)); K(D["torso"], "rotation_euler", 1, (0, R(-8), 0))
        for i, fr in enumerate(range(1, N, 5)): K(D["root"], "location", fr, (2.6 + (0.05 if i % 2 else -0.05), -0.95, 1.55))
        rnd = random.Random(1)
        for k in range(14):
            o = box((0.5, 0.05, 0.05), (0.9, 0.9, 0.95), (0, 0, 0)); y = rnd.uniform(-4, 2); z = rnd.uniform(1, 6); a = rnd.randint(1, 20)
            for fr in range(a, N + 30, 30): K(o, "location", fr, (14, y, z), "LINEAR"); K(o, "location", fr + 29, (-10, y, z), "LINEAR")
        caps3("PUEBLO,\nCOLORADO", "TARPING A\nFLATBED LOAD", "SIXTY GODDAMN\nMILES AN HOUR", (WHITE, YEL, LBLUE), cuts=(0.3, 0.6))
        cam_key(c, 1, (4.5, -15.0, 6.0), (4.5, 0, 2.5), lens=26); cam_key(c, N, (4.0, -9.0, 4.2), (4.0, 0, 2.8), lens=28)

    elif name == "dare":
        lot(); D = dale((2.6, -0.95, 1.55), 30); arms(D, 1, l=(60, 0), r=(60, 0))
        st = empty("strap", None, (3.4, -1.25, 2.0)); box((0.12, 0.03, 1.0), STRAP, (0, 0, 0), st); box((0.25, 0.12, 0.2), METAL, (0, -0.05, -0.55), st)
        for i, fr in enumerate(range(2, f(0.3), 4)): K(D["arms"][1], "rotation_euler", fr, (R(-40 if i % 2 else -70), 0, 0))
        tg, tm = tarp((5.4, -0.6, 3.8), 3.4, 2.4); flap(tg, 1, N, amp=10, rate=4)
        mouth_go(tm, f(0.45), f(0.95), rate=3, amt=5); expr(D, f(0.5), eyes="wide")
        caps3("ONE CORNER\nSTRAPPED DOWN", "THE TARP SAYS:", "DON'T YOU\nFUCKING DARE", (WHITE, WHITE, RED), cuts=(0.35, 0.55))
        cam_key(c, 1, (3.0, -5.6, 2.8), (3.4, 0, 2.3), lens=28); cut(f(0.5), (3.0, -5.6, 2.8), (3.4, 0, 2.3), 28, (5.4, -5.0, 3.8), (5.4, -0.6, 3.8), 30)
        cam_key(c, N, (5.4, -4.2, 3.8), (5.4, -0.6, 3.8), lens=30)

    elif name == "vinyl":
        lot(hauler=False); tg, tm = tarp((5.4, -0.6, 3.8), 3.4, 2.4); flap(tg, 1, N, amp=14, rate=3)
        mouth_go(tm, 2, f(0.3), rate=5, amt=3)
        lb = text("40 FT", 0.5, YEL, (3.2, -1.0, 5.4), extrude=0.03); appear_at(lb, f(0.05)); hide_from(lb, f(0.35))
        for k in range(3): bb = sign("NO.", (3.6 + k * 1.8, -1.2, 5.6 + (k % 2) * 0.4), size=(1.2, 0.06, 0.5), color=WHITE, tcol=RED, tsize=0.3); appear_at(bb, f(0.36) + k * 5); hide_from(bb, f(0.66))
        cr = text("FOLDED\nRIGHT: 0", 0.38, WHITE, (7.4, -1.2, 4.0), extrude=0.03); appear_at(cr, f(0.7))
        caps3("40 FEET OF\nBLACK VINYL", "IT'S GOT\nOPINIONS", "NEVER FOLDED\nRIGHT FOR SHIT", (WHITE, YEL, RED), cuts=(0.35, 0.66))
        cam_key(c, 1, (5.4, -6.2, 4.0), (5.4, -0.6, 3.9), lens=30); cam_key(c, N, (5.6, -7.2, 4.2), (5.6, -0.6, 4.0), lens=28)

    elif name == "slap":
        lot(); D = dale((2.6, -0.95, 1.55), 30); M = cows()
        tg, tm = tarp((5.4, -0.6, 3.8), 3.4, 2.4); a, b = f(0.08), f(0.22)
        K(tg, "location", a, (5.4, -0.6, 3.8)); K(tg, "location", b, (6.0, 7.4, 3.0)); K(tg, "rotation_euler", a, (0, 0, 0)); K(tg, "rotation_euler", b, (0, 0, R(-10)))
        K(tg, "location", b + 8, (6.0, 7.3, 3.0)); K(tg, "location", f(0.5), (3.0, 2.0, 4.5))
        sparks(b, b + 10, (6.0, 7.5, 3.0), n=16, color=WHITE, spread=1.5, size=0.12)
        for i, m in enumerate(M): mouth_go(m, f(0.35) + i * 3, f(0.7), rate=4, amt=3)
        sr = sign("SORRY", (7.0, 7.2, 4.6), size=(2.0, 0.06, 0.6), color=WHITE, tcol=INK, tsize=0.4); appear_at(sr, f(0.38))
        expr(D, a, eyes="wide", mouth="open"); arms(D, a, l=(30, 40), r=(30, 40))
        caps3("SLAPS A\nCATTLE HAULER", "THE COWS\nSAY SORRY", "AND THEY DIDN'T\nDO SHIT", (WHITE, COW, YEL), cuts=(0.35, 0.68))
        cam_key(c, 1, (4.0, -7.0, 3.6), (4.5, 2, 2.8), lens=26); cut(f(0.3), (4.0, -7.0, 3.6), (4.5, 2, 2.8), 26, (6.6, 2.0, 3.0), (6.6, 7.6, 2.7), 28)
        cam_key(c, N, (6.6, 2.8, 2.9), (6.6, 7.6, 2.7), lens=28)

    elif name == "kite":
        sky(); g, D, tg, tm = hanging((0, 0, 0))
        for i, fr in enumerate(range(1, N, 12)): K(g, "rotation_euler", fr, (R(8 if i % 2 else -8), R(6 if i % 2 else -6), 0))
        for i, fr in enumerate(range(1, N, 10)):
            for lp, s_ in zip(D["legs"], (1, -1)): K(lp, "rotation_euler", fr, (R(s_ * (25 if i % 2 else -15)), 0, 0))
        expr(D, f(0.3), eyes="wide"); flap(tg, 1, N, amp=6, rate=5, axis=1)
        tn = text("10 FT", 0.6, YEL, (2.2, 0, -1.5), extrude=0.03); appear_at(tn, f(0.35)); hide_from(tn, f(0.62))
        caps3("NOW HE'S\nFLYING", "TEN FEET UP", "LIKE A BIG\nDUMBASS KITE", (WHITE, YEL, RED), cuts=(0.3, 0.6))
        cam_key(c, 1, (1.5, -9.0, 1.0), (0, 0, 2.2), lens=26); cam_key(c, N, (-2.0, -8.0, -0.5), (0, 0, 2.2), lens=26)

    elif name == "gull":
        sky(); g, D, tg, tm = hanging((0, 0, 0)); G = gull((1.8, -0.6, 1.8), 1.0, 0)
        wings_flap(G, 1, N, rate=5); mouth_go(G["mouth"], 2, f(0.3), rate=3, amt=4)
        for i, fr in enumerate(range(1, N, 12)): K(g, "rotation_euler", fr, (R(6 if i % 2 else -6), R(5 if i % 2 else -5), 0))
        K(D["neck"], "rotation_euler", f(0.1), (0, 0, R(-40)))
        oc = sign("OCEAN: 1,000 MI", (4.0, 3, 0.5), size=(3.4, 0.08, 0.7), color=(0.15, 0.4, 0.7), tcol=WHITE, tsize=0.38); appear_at(oc, f(0.32)); hide_from(oc, f(0.68))
        qm = text("?", 1.0, YEL, (1.9, -0.6, 3.2), extrude=0.04); appear_at(qm, f(0.7))
        caps3("FIRST TIME?", "1,000 MILES\nFROM THE OCEAN", "THE WEIRD\nBASTARD", (WHITE, LBLUE, YEL), cuts=(0.3, 0.68))
        cam_key(c, 1, (1.2, -6.4, 1.8), (1.0, 0, 1.8), lens=28); cam_key(c, N, (1.0, -5.2, 1.6), (1.2, 0, 1.8), lens=30)

    elif name == "island":
        L = lot(island=True, truckers=True, hauler=False)
        g, D, tg, tm = hanging((0, 0, 0)); K(g, "location", 1, (-6, 6, 11), "LINEAR"); K(g, "location", N, (-24, 8, 12), "LINEAR")
        for i, P in enumerate(L["truckers"]):
            K(P["neck"], "rotation_euler", f(0.2) + i * 2, (0, 0, 0)); K(P["neck"], "rotation_euler", f(0.3) + i * 2, (R(-35), 0, 0))
            arms(P, f(0.6), l=(0, 10), r=(0, 10))
            cp = cyl(0.12, 0.25, WHITE, (0, -0.05, -0.1), P["hands"][1], verts=8)
        G = gull((0, 0, 0), 1.0, 90); G["root"].parent = g; G["root"].location = (1.8, -0.4, 1.8); wings_flap(G, 1, N)
        caps3("OVER THE\nFUEL ISLAND", "NOT ONE OF\nTHEM HELPS", "THE LAZY\nPRICKS", (WHITE, YEL, RED), cuts=(0.3, 0.68))
        cam_key(c, 1, (-14, -6.0, 1.6), (-14, 6, 7.5), lens=24); cam_key(c, N, (-17, -5.0, 1.4), (-18, 6, 7.5), lens=24)

    elif name in ("cloud", "phyllis", "drywall", "quiet"):
        reset((0.62, 0.78, 0.98)); bpy.context.scene.view_settings.exposure = 0.85
        rnd = random.Random(3)
        for k in range(60): ball((rnd.uniform(3, 6), rnd.uniform(3, 6), rnd.uniform(1.0, 2.0)), CLOUD, (rnd.uniform(-25, 25), rnd.uniform(-8, 30), rnd.uniform(-1.4, -0.6)), sub=1)
        cols = (ORANGE, SILVER, TGREEN, (0.85, 0.15, 0.15), YEL, SILVER, ORANGE, TGREEN)
        for k in range(7):
            x = -9 + k * 3; tt = empty("tent", None, (x, 9 + (k % 2) * 2, 0)); cone(1.6, 0, 2.6, cols[k], (0, 0, 1.3), tt, verts=4)
        town = []
        for k in range(8):
            x = -5.4 + k * 1.5; tg_, tm_ = tarp((x, 4.0 + (k % 2) * 1.2, 1.3), 1.2, 1.8, face_on=False, col=cols[k])
            mm = facebits(tg_, (0, -0.05, 0.3), s=0.6, brow=None); town.append((tg_, mm))
        PH, phm = tarp((1.2, 1.0, 1.6), 1.6, 2.4, face_on=False, col=BLUET)
        phm = facebits(PH, (0, -0.05, 0.5), s=0.8, brow=None); box((0.4, 0.04, 0.08), (0.9, 0.2, 0.35), (0, -0.07, 0.18), PH)
        box((0.25, 0.08, 2.5), RED, (0, -0.06, -0.1), PH, rot=(0, R(35), 0)); text("MAYOR", 0.16, WHITE, (0.05, -0.12, -0.2), PH, rot=(R(90), R(-35), 0), extrude=0.005)
        D = dale((-1.4, 0.4, 0), -30); bt, btm = tarp((-3.0, 0.6, 1.6), 2.2, 1.8, face_on=True)
        if name == "cloud":
            appear_at(PH, 1, pop=False)
            K(D["root"], "location", 1, (-1.4, 0.4, -6)); K(D["root"], "location", f(0.3), (-1.4, 0.4, 0)); K(bt, "location", 1, (-3.0, 0.6, -4.4)); K(bt, "location", f(0.3), (-3.0, 0.6, 1.6))
            for i, (t_, m_) in enumerate(town): hop(t_, f(0.45) + i * 2, N, h=0.15, rate=7)
            expr(D, f(0.35), eyes="wide")
            caps3("UP INTO\nA CLOUD", "A WHOLE TOWN\nOF TARPS", "THAT BLEW\nOFF TRUCKS", (WHITE, YEL, LBLUE), cuts=(0.33, 0.66))
            cam_key(c, 1, (-1.0, -9.0, 1.4), (-1.0, 3, 1.5), lens=24); cam_key(c, N, (0.0, -10.0, 3.4), (0.0, 4, 1.4), lens=24)
        elif name == "phyllis":
            mouth_go(phm, f(0.4), f(0.95), rate=4, amt=3)
            for i, fr in enumerate(range(1, N, 10)): K(PH, "rotation_euler", fr, (0, 0, R(5 if i % 2 else -5)))
            pool = sign("TUCSON\nPOOL CO.", (3.2, 1.8, 3.4), size=(1.8, 0.06, 0.9), color=LBLUE, tcol=INK, tsize=0.25); appear_at(pool, f(0.2)); hide_from(pool, f(0.45))
            caps3("MAYOR PHYLLIS", "USED TO COVER\nA POOL IN TUCSON", "NOBODY RATCHETS\nOUR ASSES DOWN", (LBLUE, WHITE, YEL), cuts=(0.22, 0.48))
            cam_key(c, 1, (0.6, -5.0, 2.2), (1.2, 1.0, 1.8), lens=28); cam_key(c, N, (1.0, -3.6, 2.0), (1.2, 1.0, 1.9), lens=30)
        elif name == "drywall":
            talk(D, 2, f(0.95), rate=4); face(D, 30)
            for i, fr in enumerate(range(f(0.3), N, 8)): K(D["arms"][1], "rotation_euler", fr, (R(-90 if i % 2 else -60), 0, 0))
            dw = sign("CHEYENNE\nBY NOON", (-3.2, 2.0, 3.6), size=(2.0, 0.06, 1.0), color=DRYW, tcol=INK, tsize=0.3); appear_at(dw, f(0.1)); hide_from(dw, f(0.55))
            sc = empty("curtain", None, (-3.4, 1.5, 3.3)); box((0.05, 0.05, 1.6), METAL, (0, 0, 0.8), sc, rot=(0, R(90), 0)); [box((0.3, 0.05, 1.4), (0.9, 0.85, 0.95) if k % 2 else LBLUE, (-0.6 + k * 0.3, 0, 0), sc) for k in range(5)]; appear_at(sc, f(0.75))
            caps3("DRYWALL DUE IN\nCHEYENNE BY NOON", "NOT GETTING\nFIRED", "OVER A GODDAMN\nSHOWER CURTAIN", (DRYW, WHITE, RED), cuts=(0.4, 0.68))
            cam_key(c, 1, (-2.8, -4.6, 2.4), (-1.6, 0.4, 2.0), lens=28); cam_key(c, N, (-2.2, -3.4, 2.4), (-1.4, 0.4, 2.1), lens=30)
        else:
            face(D, 160)
            st = empty("strap", D["hips"], (0.22, 0.34, 0.0)); box((0.18, 0.12, 0.3), STRAP, (0, 0, 0), st); box((0.12, 0.1, 0.2), METAL, (0, 0.05, 0.2), st); box((0.05, 0.05, 0.25), STRAP, (0, 0.06, -0.25), st)
            for i, (t_, m_) in enumerate(town): K(m_, "scale", f(0.25) + i, tuple(m_["_s"])); K(m_, "scale", f(0.25) + i + 2, (0.12, 0.05, 0.16))
            K(phm, "scale", f(0.25), tuple(phm["_s"])); K(phm, "scale", f(0.27), (0.12, 0.05, 0.16))
            for t_, m_ in town: K(t_, "location", f(0.3), tuple(t_.location)); K(t_, "location", f(0.4), (t_.location[0], t_.location[1] + 0.8, t_.location[2]))
            sq = text("...", 0.8, WHITE, (0, 4, 4.2), extrude=0.03); appear_at(sq, f(0.6))
            caps3("THE RATCHET STRAP\nIN HIS BACK POCKET", "THE WHOLE CLOUD\nGOES REAL", "FUCKING QUIET", (STRAP, WHITE, RED), cuts=(0.4, 0.68))
            cam_key(c, 1, (-1.7, -1.3, 1.2), (-1.4, 0.4, 0.95), lens=32); cut(f(0.3), (-1.7, -1.3, 1.2), (-1.4, 0.4, 0.95), 32, (-0.6, -6.5, 2.6), (-0.6, 3, 1.4), 24)
            cam_key(c, N, (-0.6, -7.5, 2.8), (-0.6, 3, 1.4), lens=24)

    elif name == "drop":
        lot(); D = dale((3.0, -0.95, 14), 0); a = f(0.28)
        K(D["root"], "location", 1, (3.0, -0.95, 14), "LINEAR"); K(D["root"], "location", a, (3.0, -0.95, 1.55 - 0.5), "LINEAR")
        arms(D, 1, l=(150, 30), r=(150, -30)); arms(D, a, l=(20, 60), r=(20, 60)); expr(D, 2, eyes="wide", mouth="huge"); expr(D, a + 2, eyes="closed", mouth="flat")
        for lp in D["legs"]: K(lp, "rotation_euler", a, (R(-85), 0, 0))
        puff((3.0, -0.95, 1.6), a, n=6, col=(0.9, 0.9, 0.88), size=0.6, rise=0.6)
        tg, tm = tarp((3.0, -0.95, 16), 4.0, 3.0, face_on=False); tg.rotation_euler = (R(90), 0, 0)
        K(tg, "location", f(0.45), (3.0, -0.95, 14)); K(tg, "location", f(0.62), (3.0, -0.3, 2.7)); K(tg, "rotation_euler", f(0.45), (R(80), R(10), 0)); K(tg, "rotation_euler", f(0.62), (R(88), 0, 0))
        bump = ball((1.8, 1.4, 1.3), TARP, (3.0, -1.0, 2.0)); appear_at(bump, f(0.62), pop=False)
        caps3("THEY DROP HIM", "FLAT ON HIS ASS", "LIKE A BIG\nSWEATY BLANKET", (WHITE, YEL, (0.7, 0.7, 0.75)), cuts=(0.3, 0.62))
        cam_key(c, 1, (3.5, -9.0, 6.0), (3.0, 0, 6.0), lens=26); cam_key(c, a, (3.5, -8.0, 3.4), (3.0, 0, 2.2), lens=26); cam_key(c, N, (3.2, -6.2, 3.4), (3.0, 0, 2.2), lens=28)

    elif name == "fold":
        lot(hauler=False); D = dale((3.0, -0.95, 1.55), 0)
        tg, tm = tarp((0, 0, 0), 3.0, 2.2, face_on=True); tg.parent = D["torso"]; tg.location = (0, -0.9, 0.9)
        arms(D, 1, l=(80, 20), r=(80, -20))
        sizes = [(1.0, 1.0, 1.0), (0.5, 1, 1.0), (0.5, 1, 0.5), (0.25, 1, 0.5), (0.22, 1, 0.3)]
        for i, s_ in enumerate(sizes): K(tg, "scale", f(0.1) + i * int(N * 0.1), s_, "CONSTANT")
        K(tg, "location", f(0.1), (0, -0.9, 0.9)); K(tg, "location", f(0.5), (0, -0.7, 0.4))
        for i, fr in enumerate(range(f(0.1), f(0.55), 6)): K(D["arms"][0], "rotation_euler", fr, (R(-80 if i % 2 else -60), R(-20), 0)); K(D["arms"][1], "rotation_euler", fr, (R(-60 if i % 2 else -80), R(20), 0))
        mouth_go(tm, f(0.8), f(0.97), rate=4, amt=3); expr(D, f(0.6), eyes="wide")
        caps3("IT LETS HIM\nFOLD IT", "A PERFECT\nLITTLE SQUARE", "THANKS, MAN.", (WHITE, YEL, (0.8, 0.85, 0.9)), cuts=(0.4, 0.78))
        cam_key(c, 1, (3.2, -5.0, 3.2), (3.0, -0.6, 2.8), lens=28); cam_key(c, N, (3.1, -3.4, 3.1), (3.0, -0.6, 2.7), lens=30)

    elif name in ("proud", "clap"):
        L = lot(island=True, truckers=True, hauler=False); D = dale((1.4, -0.95, 1.55), -60)
        sq = empty("sq", D["hands"][1], (0, -0.1, -0.15)); box((0.7, 0.06, 0.55), TARP, (0, 0, 0), sq)
        arms(D, 1, l=(20, 10), r=(175, -10))
        if name == "proud":
            for i, fr in enumerate(range(f(0.3), N, 10)): K(D["root"], "location", fr, (1.4, -0.95, 1.55 + (0.12 if i % 2 else 0)))
            expr(D, 2, eyes="closed"); sparks(f(0.1), f(0.6), (1.4, -1.0, 4.4), n=18, color=GOLD, spread=1.4, size=0.1)
            for i, P in enumerate(L["truckers"]): K(P["root"], "rotation_euler", f(0.5) + i * 3, (0, 0, R(-60 + i * 10))); K(P["root"], "rotation_euler", f(0.6) + i * 3, (0, 0, R(-90)))
            caps3("NEVER BEEN\nPROUDER", "HE HOLDS IT UP", "SO THE WHOLE\nFUEL ISLAND SEES", (WHITE, YEL, RED), cuts=(0.35, 0.6))
            cam_key(c, 1, (3.4, -5.4, 2.2), (1.4, -0.9, 3.2), lens=28); cam_key(c, N, (-8.0, -9.0, 5.0), (0.0, -0.9, 3.4), lens=24)
        else:
            G = gull((-15, 7.8, 1.95), 0.8, 20)
            for i, P in enumerate(L["truckers"]):
                K(P["root"], "rotation_euler", 1, (0, 0, R(-90)))
                for j, fr in enumerate(range(3 + i, f(0.5), 10)): arms(P, fr, l=(70, -15 if j % 2 else 10), r=(70, -15 if j % 2 else 10))
            for j, fr in enumerate(range(f(0.55), N, 6)): K(G["wings"][1], "rotation_euler", fr, (R(-60), R(-60 if j % 2 else -40), 0))
            tr = box((0.05, 0.05, 0.08), LBLUE, (-15.1, 7.2, 2.25)); appear_at(tr, f(0.55))
            caps3("A SLOW CLAP", "THE SEAGULL\nWIPES ITS EYE", "", (WHITE, LBLUE, WHITE), cuts=(0.5, 0.99))
            cam_key(c, 1, (-15.5, -2.0, 2.4), (-16, 6, 1.8), lens=26); cut(f(0.5), (-15.5, -2.0, 2.4), (-16, 6, 1.8), 26, (-15.0, 5.2, 2.5), (-15, 7.8, 2.1), 30)
            cam_key(c, N, (-15.0, 5.7, 2.4), (-15, 7.8, 2.1), lens=30)

    elif name == "whisper":
        lot(hauler=False); D = dale((3.0, -0.95, 1.55), 0)
        tg, tm = tarp((0, 0, 0), 3.0, 2.2, face_on=True); tg.parent = D["torso"]; tg.location = (0, -0.7, 0.4); tg.scale = (0.22, 1, 0.3)
        arms(D, 1, l=(80, 20), r=(80, -20)); mouth_go(tm, f(0.05), f(0.95), rate=5, amt=2)
        expr(D, f(0.6), eyes="wide")
        caps3("YOU STILL HAVE TO", "PUT ME ON\nTHE LOAD,", "RIGHT?", (WHITE, YEL, RED), cuts=(0.3, 0.7))
        cam_key(c, 1, (3.0, -4.4, 3.2), (3.0, -1.0, 2.9), lens=30); cam_key(c, N, (3.0, -3.8, 3.1), (3.0, -1.0, 2.8), lens=30)

    elif name == "unfold":
        lot(); D = dale((3.0, -0.95, 1.55), 0)
        tg, tm = tarp((0, 0, 0), 3.0, 2.2, face_on=False); tg.parent = D["torso"]; tg.location = (0, -0.7, 0.4)
        arms(D, 1, l=(80, 20), r=(80, -20))
        K(D["neck"], "rotation_euler", f(0.2), (R(25), 0, 0)); K(D["neck"], "rotation_euler", f(0.3), (0, 0, R(-70))); K(D["neck"], "rotation_euler", f(0.48), (0, 0, R(-70))); K(D["neck"], "rotation_euler", f(0.55), (0, 0, 0))
        talk(D, f(0.55), f(0.75))
        sizes = [(0.22, 1, 0.3), (0.25, 1, 0.5), (0.5, 1, 0.5), (0.5, 1, 1.0), (1.0, 1, 1.0)]
        for i, s_ in enumerate(sizes): K(tg, "scale", f(0.72) + i * 5, s_, "CONSTANT")
        K(tg, "location", f(0.72), (0, -0.7, 0.4)); K(tg, "location", f(0.9), (0.4, -1.2, 1.4)); flap(tg, f(0.9), N, amp=14, rate=3)
        caps3("A PERFECT\nLITTLE SQUARE", "THE DRYWALL", "OH, FOR\nFUCK'S SAKE", (WHITE, DRYW, RED), cuts=(0.3, 0.55))
        cam_key(c, 1, (3.0, -3.0, 3.0), (3.0, -0.6, 2.6), lens=30); cut(f(0.3), (3.0, -3.0, 3.0), (3.0, -0.6, 2.6), 30, (0.5, -6.0, 3.4), (4.6, 0, 2.6), 26)
        cut(f(0.5), (0.5, -6.0, 3.4), (4.6, 0, 2.6), 26, (3.2, -4.4, 3.2), (3.0, -0.6, 2.8), 28); cam_key(c, N, (4.0, -9.0, 4.0), (4.0, 0, 2.8), lens=28)

    h.finalize_caps()
    bpy.context.scene.frame_set(1)
    return N


if __name__ == "__main__":
    k = int(sys.argv[1]); N = int(sys.argv[2]); out = sys.argv[3]
    build(SHOTS[k][1], N)
    from kit import render_frames
    render_frames(out, N)
