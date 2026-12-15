"""Episode 49: Trivia Night (random pick 2026-12-12-C)."""
import sys, random, math
sys.path.insert(0, "/home/claude/deadhead-dale/studio")

S = [l for l in '''Dale and Gary are at trivia night at a bar in Missoula, team name: Two Dumbasses and a Pitcher.
The team that wins every Thursday is four raccoons in turtlenecks called Big Brain Garbage, and they've been smug as shit about it for six years.
The quizmaster is a cuckoo clock on the wall that pops out every fifteen minutes to read a question and insult somebody's mother.
Question one, the capital of Australia. Gary writes "Kangaroo," confident as hell.
Question two, how many bones in the human body. Gary writes "depends," and underlines it twice, the stubborn prick.
The raccoons get every answer right and whisper to each other in French just to piss off the whole damn bar.
Music round: the jukebox plays one note, and the raccoons buzz in with the song, the year, and the drummer's mom's maiden name, the showoff little bastards.
Question five: what's in Gary's left pocket? And the whole bar goes quiet, because nobody knows, not even Gary, and he's scared shitless to look.
Gary reaches in, his arm keeps going to the shoulder, and he pulls out a ferret, a fax machine, a wedding ring that isn't his, and a whole live mariachi band, already playing.
The mariachi band plays the Jeopardy song, and the cuckoo clock cries, because it's the first goddamn music he's liked since disco.
The raccoons wrote "lint." First wrong answer in six years, and the biggest one faints face-first into the nachos.
Final round: Dale bets everything, which is eleven points and his truck, like a goddamn idiot.
Final question: what is the meaning of life? Gary writes "Kangaroo" again.
The cuckoo clock pops out, stares at the card for a long time, and says, holy shit, that's correct.
The raccoons flip their table, call Gary a lucky fuckstick, and leave through the ceiling tiles.
Dale and Gary win a forty-dollar bar tab and a bowling pin somebody spray-painted gold, which is the ugliest damn trophy in Montana.
The trophy looks at them and says, you two? Seriously? And goes back to sleep.
Next Thursday the raccoons come back in matching sweaters, and Gary's already got the pen out, writing the team name on a fresh sheet.'''.split("\n")]

SHOTS = list(enumerate(['team', 'raccoons', 'cuckoo', 'kangaroo', 'depends', 'french', 'music', 'pocket', 'reach', 'jeopardy',
                        'lint', 'bet', 'final', 'correct', 'flip', 'win', 'trophy', 'next']))

SFX = {"team": [(0.05, "beercan", 0.5), (0.6, "marker", 0.6)],
       "raccoons": [(0.05, "raccoons", 0.9), (0.6, "slowclap", 0.35)],
       "cuckoo": [(0.1, "cuckoo", 1.0), (0.72, "gasp", 0.5)],
       "kangaroo": [(0.02, "clockchime", 0.4), (0.45, "marker", 0.9), (0.72, "boing", 0.4)],
       "depends": [(0.02, "rattle", 0.4), (0.42, "marker", 0.9), (0.75, "kneepop", 0.5)],
       "french": [(0.02, "ding", 0.35), (0.3, "whispers", 0.8), (0.75, "growl", 0.35)],
       "music": [(0.12, "organ", 0.35), (0.3, "buzz", 0.5), (0.6, "raccoons", 0.6)],
       "pocket": [(0.22, "scratch", 0.6), (0.4, "breathing", 0.5), (0.82, "kneepop", 0.3)],
       "reach": [(0.02, "pocket", 0.9), (0.36, "squeak", 0.5), (0.45, "typing", 0.4), (0.7, "mariachi", 0.9)],
       "jeopardy": [(0.02, "mariachi", 0.8), (0.4, "sob", 0.6), (0.65, "cuckoo", 0.35)],
       "lint": [(0.1, "rodeobuzzer", 0.5), (0.4, "gasp", 0.5), (0.74, "splat", 0.8), (0.86, "mintcrunch", 0.4)],
       "bet": [(0.1, "registerdrop", 0.5), (0.55, "horn", 0.5), (0.8, "laugh", 0.4)],
       "final": [(0.02, "choir", 0.6), (0.62, "marker", 0.9)],
       "correct": [(0.03, "cuckoo", 0.6), (0.3, "westwind", 0.4), (0.75, "tada", 0.6)],
       "flip": [(0.05, "tableflip", 1.0), (0.45, "raccoons", 0.5), (0.72, "ladderrun", 0.4)],
       "win": [(0.03, "applause", 0.5), (0.4, "shaker", 0.35), (0.8, "trombone", 0.35)],
       "trophy": [(0.05, "squeak", 0.35), (0.62, "snore", 0.7)],
       "next": [(0.03, "exitdoor", 0.5), (0.2, "steps", 0.4), (0.6, "marker", 0.9)]}

INK = (0.08, 0.08, 0.1); GOLD = (0.95, 0.75, 0.15); RED = (0.85, 0.12, 0.1); BLUE = (0.2, 0.35, 0.8); YEL = (0.98, 0.8, 0.1)
GREEN = (0.15, 0.55, 0.3); ORANGE = (0.95, 0.45, 0.05); PINK = (0.95, 0.5, 0.65); LBLUE = (0.5, 0.75, 1.0)
NEON = (1.0, 0.3, 0.55); NEONB = (0.3, 0.85, 1.0); NEONG = (0.4, 1.0, 0.5)
WOOD = (0.42, 0.27, 0.16); WOODD = (0.28, 0.17, 0.1); WALLC = (0.22, 0.3, 0.28); GRAY = (0.45, 0.45, 0.48); LGRAY = (0.75, 0.75, 0.77)
TURT = (0.12, 0.12, 0.15); GARYSH = (0.35, 0.5, 0.3); METAL = (0.7, 0.72, 0.75); FUR = (0.62, 0.45, 0.3); CREAMC = (0.92, 0.85, 0.7)


def build(name, N):
    import bpy
    from common import tools
    from kit import (reset, person, cam_key, arms, walk, expr, talk, face, hide_from, K, box, ball, cyl, cone, plane, text, empty,
                     R, WHITE, BLACK, SKIN, BROWN, MOUTH, sign, sparks, confetti, semi)
    h = tools(N); f = h.f; appear_at = h.appear_at; caps3 = h.caps3; cut = h.cut; mouth_go = h.mouth_go; bubble = h.bubble
    facebits = h.facebits; drips = h.drips; hop = h.hop; puff = h.puff; sparks = h.sparks; c = None

    # ------------------------------------------------------------ set
    def bar(bg=(0.1, 0.07, 0.06), holes=False, neon=True):
        reset(bg); bpy.context.scene.view_settings.exposure = 0.85
        plane((60, 60), WOOD)
        for x in range(-30, 31): box((0.04, 60, 0.01), WOODD, (x, 0, 0.005))
        box((60, 0.3, 8), WALLC, (0, 7, 4)); box((60, 0.34, 2.0), WOODD, (0, 6.98, 1.0)); box((60, 0.4, 0.12), WOOD, (0, 6.95, 2.05))
        if neon:
            text("TRIVIA", 0.85, NEON, (-2.6, 6.75, 4.3), extrude=0.05); text("THURSDAY", 0.5, NEONB, (-2.6, 6.75, 3.5), extrude=0.05)
            text("BEER", 0.7, NEONG, (3.2, 6.75, 4.0), extrude=0.05)
        for x, w in ((-6, 1.3), (6.2, 1.5)): box((w, 0.1, 1.0), GOLD, (x, 6.8, 3.4)); box((w - 0.2, 0.12, 0.8), (0.3, 0.5, 0.35), (x, 6.8, 3.4))
        if holes: return
        box((60, 40, 0.1), (0.5, 0.48, 0.44), (0, 0, 8.0))

    def table(loc, w=2.8, d=1.3, parent=None):
        g = empty("table", parent, loc)
        box((w, d, 0.12), (0.55, 0.36, 0.2), (0, 0, 1.15), g); cyl(0.12, 1.1, INK, (0, 0, 0.55), g); cyl(0.5, 0.06, INK, (0, 0, 0.04), g)
        return g

    def pitcher(loc, parent=None):
        g = empty("pit", parent, loc)
        cyl(0.24, 0.6, (0.95, 0.65, 0.12), (0, 0, 0.3), g, verts=12); cyl(0.25, 0.14, WHITE, (0, 0, 0.65), g, verts=12)
        box((0.08, 0.08, 0.4), LGRAY, (0.36, 0, 0.35), g); box((0.16, 0.08, 0.07), LGRAY, (0.29, 0, 0.53), g); box((0.16, 0.08, 0.07), LGRAY, (0.29, 0, 0.17), g)
        return g

    def mug(loc, parent=None):
        g = empty("mug", parent, loc); cyl(0.12, 0.3, (0.95, 0.65, 0.12), (0, 0, 0.15), g, verts=8); cyl(0.125, 0.08, WHITE, (0, 0, 0.33), g, verts=8); return g

    def card(label, loc, w=1.7, h_=0.75, ts=0.36, col=INK, parent=None, rot=0):
        g = empty("card", parent, loc); g.rotation_euler = (0, 0, R(rot))
        box((w, 0.05, h_), WHITE, (0, 0, 0), g); t = text(label, ts, col, (0, -0.05, 0), g, extrude=0.01)
        return g, t

    def step(o, keys):
        """Hard on/off scale steps (new keys always interpolate, so pin the old value on the frame before)."""
        prev = None
        for fr, v in keys:
            if prev is not None and fr - 1 > prev[0]: K(o, "scale", fr - 1, (prev[1],) * 3, "LINEAR")
            K(o, "scale", fr, (v,) * 3, "LINEAR"); prev = (fr, v)

    def write_on(t, label, f0, f1):
        """Letters appear one by one: stack of growing strings."""
        par = t.parent; loc = tuple(t.location); size = t.data.size; n = len(label)
        t.data.body = label; bpy.context.view_layer.update(); full = t.dimensions.x
        step(t, [(1, 0), (f1, 1)])
        prev = None
        for i in range(1, n):
            a = f0 + int((f1 - f0) * (i - 1) / (n - 1)); b = f0 + int((f1 - f0) * i / (n - 1))
            s = text(label[:i], size, tuple(t.data.materials[0].diffuse_color[:3]), loc, par, extrude=0.01); s.data.align_x = "LEFT"; s.location.x = loc[0] - full / 2
            step(s, [(1, 0), (a, 1), (b, 0)])

    # ------------------------------------------------------------ characters
    def dale(loc=(0, 0, 0), rot=0):
        D = person("dale"); D["root"].location = loc; face(D, rot); return D

    def gary(loc, rot=0):
        G = person("gary", shirt=GARYSH, pants=(0.4, 0.35, 0.3), hat=None, belly=False, mustache=False, hair=(0.6, 0.6, 0.6))
        box((0.5, 0.05, 0.05), BLACK, (0, -0.43, 0.5), G["neck"])
        for x in (-0.15, 0.15):
            for dx in (-0.12, 0.12): box((0.03, 0.05, 0.2), BLACK, (x + dx, -0.43, 0.41), G["neck"])
            box((0.26, 0.05, 0.03), BLACK, (x, -0.43, 0.31), G["neck"])
        G["root"].location = loc; face(G, rot); return G

    def pen(P):
        g = empty("pen", P["hands"][1], (0, -0.08, -0.02)); cyl(0.045, 0.45, RED, (0, -0.1, 0), g, rot=(R(60), 0, 0), verts=6); return g

    def scribble(P, f0, f1, rate=3):
        for i, fr in enumerate(range(f0, f1, rate)): K(P["arms"][1], "rotation_euler", fr, (R(-62 - (i % 3) * 5), 0, R(-16 + (i % 2) * 16)))

    def raccoon(loc, rot=0, s=1.0, sweater=TURT, beret=False, glasses=False, parent=None, stripes=False):
        g = empty("raccoon", parent, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s, s, s)
        for x in (-0.18, 0.18): box((0.18, 0.2, 0.4), GRAY, (x, 0, 0.2), g); box((0.22, 0.3, 0.08), BLACK, (x, -0.05, 0.03), g)
        ball((0.78, 0.6, 0.95), sweater, (0, 0, 0.78), g, sub=2); cyl(0.2, 0.2, sweater, (0, 0, 1.22), g, verts=10)      # turtleneck
        if stripes:
            for z in (0.62, 0.82, 1.0): cyl(0.385 - abs(z - 0.8) * 0.25, 0.07, WHITE, (0, 0, z), g, verts=14)
        nk = empty("rneck", g, (0, 0, 1.25))
        ball((0.68, 0.56, 0.52), GRAY, (0, 0, 0.2), nk, sub=2); ball((0.3, 0.34, 0.22), LGRAY, (0, -0.26, 0.1), nk); ball((0.1, 0.1, 0.09), BLACK, (0, -0.43, 0.14), nk)
        box((0.62, 0.08, 0.17), BLACK, (0, -0.23, 0.27), nk)
        for x in (-0.14, 0.14):
            box((0.1, 0.04, 0.08), WHITE, (x, -0.28, 0.27), nk); box((0.05, 0.05, 0.07), BLACK, (x, -0.29, 0.265), nk); box((0.13, 0.05, 0.035), GRAY, (x, -0.29, 0.31), nk)   # smug lids
            if glasses: cyl(0.1, 0.02, GOLD, (x, -0.3, 0.27), nk, rot=(R(90), 0, 0), verts=10)
        for x in (-0.23, 0.23): cone(0.12, 0, 0.22, GRAY, (x, 0, 0.5), nk, verts=4)
        if beret:
            b = empty("beret", nk, (0.05, 0, 0.47)); cyl(0.34, 0.1, RED, (0, 0, 0.02), b, rot=(0, R(10), 0), verts=12); cyl(0.03, 0.12, RED, (0, 0, 0.1), b, verts=5)
        m = box((0.16, 0.05, 0.04), MOUTH, (0, -0.42, 0.035), nk); m["_s"] = (0.16, 0.05, 0.04)
        ar = []
        for x in (-1, 1):
            a = empty("ra", g, (x * 0.36, -0.05, 1.05)); box((0.15, 0.15, 0.45), sweater, (0, 0, -0.2), a); ball((0.16, 0.16, 0.16), BLACK, (0, 0, -0.46), a)
            a.rotation_euler = (0, R(-x * 14), 0); ar.append(a)
        tl = empty("tail", g, (0, 0.3, 0.4)); tl.rotation_euler = (R(-50), 0, 0)
        for k in range(6): cyl(0.14, 0.14, BLACK if k % 2 else GRAY, (0, 0, 0.07 + k * 0.14), tl, verts=8)
        return dict(root=g, neck=nk, mouth=m, arms=ar)

    RX4 = [(-1.15, 0.0, 1.0), (-0.4, 0.15, 1.12), (0.42, 0.1, 1.0), (1.2, 0.0, 1.35)]
    def gang(y=1.2, z=0.45, **kw):
        out = []
        for i, (x, dy, s) in enumerate(RX4): out.append(raccoon((x, y + dy, z), rot=x * -6, s=s, glasses=(i == 1), **kw))
        return out

    def cuckoo_clock(loc, s=1.0, out=1.0, tears=None):
        """Returns dict: root, bird (slide y), doors, mouth(beak), hands."""
        g = empty("cuckoo", None, loc); g.scale = (s, s, s); W = (0.5, 0.28, 0.13); L = (0.3, 0.45, 0.2)
        box((1.7, 0.8, 1.7), W, (0, 0, 0), g)
        for x in (-1, 1): box((1.5, 1.1, 0.14), WOODD, (x * 0.55, -0.05, 1.12), g, rot=(0, R(x * 38), 0))
        for x in (-0.85, 0.85):
            for z in (-0.6, 0, 0.6): ball((0.3, 0.2, 0.22), L, (x, -0.38, z), g)
        ball((0.4, 0.2, 0.35), L, (0, -0.5, 1.65), g)
        cyl(0.46, 0.06, (0.97, 0.94, 0.82), (0, -0.43, -0.35), g, rot=(R(90), 0, 0), verts=18)
        for k in range(12): a = k / 12 * 6.283; box((0.04, 0.03, 0.08), INK, (math.sin(a) * 0.38, -0.47, -0.35 + math.cos(a) * 0.38), g, rot=(0, a, 0))
        hm = empty("hm", g, (0, -0.48, -0.35)); box((0.04, 0.02, 0.34), INK, (0, 0, 0.15), hm); hh_ = empty("hh", g, (0, -0.49, -0.35)); box((0.06, 0.02, 0.22), INK, (0, 0, 0.09), hh_)
        for i, fr in enumerate((1, N)): K(hm, "rotation_euler", fr, (0, R(720 * i), 0), "LINEAR")
        box((0.62, 0.05, 0.66), INK, (0, -0.39, 0.5), g)
        doors = []
        for x in (-1, 1): d = empty("d", g, (x * 0.33, -0.43, 0.5)); box((0.32, 0.05, 0.66), (0.62, 0.36, 0.18), (-x * 0.165, 0, 0), d); doors.append((d, x))
        pend = empty("pend", g, (0, -0.2, -0.85)); cyl(0.025, 0.9, GOLD, (0, 0, -0.45), pend, verts=5); cyl(0.2, 0.05, GOLD, (0, 0, -0.95), pend, rot=(R(90), 0, 0), verts=12)
        for i, fr in enumerate(range(1, N, 12)): K(pend, "rotation_euler", fr, (0, R(16 if i % 2 else -16), 0))
        b = empty("bird", g, (0, 0.1, 0.45)); BL = (0.25, 0.5, 0.85)
        box((0.1, 1.2, 0.08), METAL, (0, 0.5, -0.12), b)
        ball((0.5, 0.6, 0.5), BL, (0, 0, 0), b, sub=2); ball((0.36, 0.3, 0.34), CREAMC, (0, -0.2, -0.04), b, sub=2)
        hd = empty("bh", b, (0, -0.16, 0.32)); ball((0.46, 0.46, 0.44), BL, (0, 0, 0.05), hd, sub=2)
        for x in (-0.11, 0.11): box((0.13, 0.04, 0.14), WHITE, (x, -0.21, 0.12), hd); box((0.06, 0.05, 0.08), BLACK, (x, -0.225, 0.11), hd); box((0.16, 0.05, 0.04), INK, (x, -0.22, 0.21), hd, rot=(0, R(x * -120), 0))
        cone(0.1, 0.01, 0.28, ORANGE, (0, -0.34, 0.03), hd, rot=(R(90), 0, 0), verts=5)
        jaw = empty("jaw", hd, (0, -0.2, -0.04)); cone(0.08, 0.01, 0.22, (0.85, 0.35, 0.05), (0, -0.1, 0), jaw, rot=(R(90), 0, 0), verts=5)
        for x in (-1, 1): cone(0.05, 0, 0.25, BL, (x * 0.05, 0.05, 0.32), hd, rot=(R(20), R(x * 15), 0), verts=4)
        if tears: drips(hd, [(-0.13, -0.26, 0.06), (0.13, -0.26, 0.06)], tears[0], tears[1], fall=1.0, size=0.07)
        return dict(root=g, bird=b, head=hd, doors=doors, jaw=jaw)

    def pop(C, fr, back=None):
        for d, x in C["doors"]:
            K(d, "rotation_euler", max(1, fr - 3), (0, 0, 0)); K(d, "rotation_euler", fr + 2, (0, 0, R(x * 115)))
        K(C["bird"], "location", max(1, fr - 1), (0, 0.1, 0.45)); K(C["bird"], "location", fr + 4, (0, -0.95, 0.45)); K(C["bird"], "location", fr + 8, (0, -0.8, 0.45))

    def popped(C):
        for d, x in C["doors"]: d.rotation_euler = (0, 0, R(x * 115))
        C["bird"].location = (0, -0.8, 0.45)

    def beak(C, f0, f1, rate=4):
        for i, fr in enumerate(range(f0, f1, rate)): K(C["jaw"], "rotation_euler", fr, (R(32 if i % 2 == 0 else 0), 0, 0), "CONSTANT")
        K(C["jaw"], "rotation_euler", f1, (0, 0, 0), "CONSTANT")

    def jukebox(loc, rot=0):
        g = empty("juke", None, loc); g.rotation_euler = (0, 0, R(rot))
        box((1.6, 0.9, 2.0), (0.6, 0.1, 0.08), (0, 0, 1.0), g); cyl(0.8, 0.9, (0.6, 0.1, 0.08), (0, 0, 2.0), g, rot=(R(90), 0, 0), verts=16)
        cyl(0.62, 0.92, (1.0, 0.75, 0.2), (0, 0, 2.0), g, rot=(R(90), 0, 0), verts=16); box((1.1, 0.92, 0.7), (0.35, 0.8, 1.0), (0, 0, 1.45), g)
        for k in range(4): box((0.06, 0.94, 1.0), [NEON, NEONB, GOLD, NEON][k], (-0.45 + k * 0.3, 0, 0.55), g)
        return g

    def mariachi(i, loc, rot=0, s=1.0):
        P = person("mar%d" % i, shirt=(0.12, 0.12, 0.16), pants=(0.12, 0.12, 0.16), hat=None, belly=i == 1, mustache=True, hair=(0.08, 0.06, 0.05), skin=(0.75, 0.5, 0.35), tie=RED)
        hat = empty("somb", P["neck"], (0, 0, 0.74)); cyl(0.85, 0.07, (0.85, 0.62, 0.3), (0, 0, 0), hat, verts=16); cyl(0.87, 0.04, RED, (0, 0, 0.0), hat, verts=16); cone(0.4, 0.2, 0.5, (0.85, 0.62, 0.3), (0, 0, 0.28), hat, verts=10)
        for x in (-0.25, 0.25): box((0.06, 0.05, 0.6), GOLD, (x, -0.31, 0.45), P["torso"])
        if i % 2 == 0:
            arms(P, 1, l=(80, -18), r=(80, -18)); tr = empty("tr", P["torso"], (0, -0.85, 0.95)); cyl(0.05, 0.9, GOLD, (0, 0, 0), tr, rot=(R(90), 0, 0), verts=6); cone(0.25, 0.05, 0.3, GOLD, (0, -0.5, 0), tr, rot=(R(-90), 0, 0), verts=10); box((0.06, 0.4, 0.2), GOLD, (0, 0.05, -0.08), tr)
        else:
            arms(P, 1, l=(50, 25), r=(40, -10)); gt = empty("gt", P["torso"], (0, -0.75, 0.25)); gt.rotation_euler = (0, R(60), 0)
            cyl(0.35, 0.16, (0.8, 0.45, 0.15), (0, 0, -0.15), gt, rot=(R(90), 0, 0), verts=12); cyl(0.26, 0.16, (0.8, 0.45, 0.15), (0, 0, 0.25), gt, rot=(R(90), 0, 0), verts=12); cyl(0.1, 0.18, INK, (0, 0, 0.0), gt, rot=(R(90), 0, 0), verts=10); box((0.1, 0.08, 1.0), WOODD, (0, 0, 0.85), gt)
        P["root"].location = loc; P["root"].scale = (s, s, s); face(P, rot); return P

    def ferret(loc, s=1.0, rot=0):
        g = empty("fer", None, loc); g.scale = (s, s, s); g.rotation_euler = (0, 0, R(rot))
        ball((0.4, 0.4, 1.2), FUR, (0, 0, 0.5), g, sub=2); ball((0.45, 0.5, 0.4), FUR, (0, -0.05, 1.15), g, sub=2); ball((0.25, 0.3, 0.18), CREAMC, (0, -0.25, 1.08), g)
        box((0.42, 0.05, 0.1), (0.25, 0.15, 0.1), (0, -0.25, 1.22), g); ball((0.07, 0.07, 0.06), PINK, (0, -0.41, 1.1), g)
        for x in (-1, 1): box((0.06, 0.04, 0.07), WHITE, (x * 0.1, -0.28, 1.22), g); ball((0.14, 0.06, 0.14), FUR, (x * 0.18, 0, 1.36), g); box((0.1, 0.3, 0.1), FUR, (x * 0.2, -0.2, 0.75), g)
        return g

    def fax(loc, s=1.0):
        g = empty("fax", None, loc); g.scale = (s, s, s)
        box((1.2, 0.8, 0.35), CREAMC, (0, 0, 0.17), g); box((0.3, 0.75, 0.12), (0.8, 0.75, 0.6), (-0.42, 0, 0.4), g); box((0.45, 0.3, 0.05), (0.2, 0.3, 0.25), (0.25, -0.15, 0.37), g)
        for k in range(6): box((0.07, 0.06, 0.05), INK, (0.1 + (k % 3) * 0.12, -0.41, 0.12 + (k // 3) * 0.1), g)
        box((0.7, 0.03, 0.8), WHITE, (0.1, 0.2, 0.7), g, rot=(R(-15), 0, 0)); text("FAX", 0.25, INK, (0.1, 0.1, 0.8), g, rot=(R(75), 0, 0), extrude=0.01)
        return g

    def wring(loc, s=1.0):
        g = empty("ring", None, loc); g.scale = (s, s, s)
        for k in range(14): a = k / 14 * 6.283; box((0.14, 0.12, 0.1), GOLD, (math.cos(a) * 0.28, 0, math.sin(a) * 0.28), g, rot=(0, -a + 1.57, 0))
        cone(0.16, 0.0, 0.2, LBLUE, (0, 0, 0.36), g, rot=(R(180), 0, 0), verts=6); cone(0.16, 0.08, 0.08, LBLUE, (0, 0, 0.5), g, verts=6)
        return g

    def goldpin(loc, s=1.0, parent=None, face_=True):
        g = empty("pin", parent, loc); g.scale = (s, s, s); P_ = (0.85, 0.66, 0.1)
        cyl(0.24, 0.1, (0.3, 0.2, 0.12), (0, 0, 0.05), g, verts=10)
        ball((0.62, 0.62, 0.95), P_, (0, 0, 0.55), g, sub=2); cyl(0.14, 0.5, P_, (0, 0, 1.05), g, verts=10); ball((0.42, 0.42, 0.5), P_, (0, 0, 1.4), g, sub=2)
        cyl(0.16, 0.06, RED, (0, 0, 1.05), g, verts=10)
        E = {}
        if face_:
            E["open"] = []; E["shut"] = []
            for x in (-0.09, 0.09):
                e = empty("eo", g, (x, -0.2, 1.45)); box((0.13, 0.04, 0.12), WHITE, (0, 0, 0), e); box((0.06, 0.05, 0.06), BLACK, (0, -0.01, -0.01), e); box((0.15, 0.05, 0.05), P_, (0, -0.01, 0.05), e); E["open"].append(e)
                q = empty("es", g, (x, -0.21, 1.43)); box((0.12, 0.04, 0.025), BLACK, (0, 0, 0), q); E["shut"].append(q)
            m = box((0.14, 0.05, 0.035), MOUTH, (0, -0.2, 1.28), g); m["_s"] = (0.14, 0.05, 0.035); E["mouth"] = m
        return dict(root=g, **E)

    def crowd(n, y, x0, dx, rot=0, seed=3):
        rnd = random.Random(seed); out = []
        for k in range(n):
            P = person("c%d" % k, shirt=rnd.choice([(0.3, 0.5, 0.8), (0.7, 0.3, 0.6), (0.85, 0.7, 0.3), (0.3, 0.6, 0.4), (0.8, 0.45, 0.3)]), pants=(0.25, 0.25, 0.4), hat=None,
                       belly=rnd.random() < 0.5, mustache=rnd.random() < 0.5, hair=rnd.choice([(0.2, 0.12, 0.05), (0.85, 0.7, 0.3), (0.1, 0.1, 0.1)]))
            P["root"].location = (x0 + k * dx, y, 0); face(P, rot + rnd.uniform(-12, 12)); out.append(P)
        return out

    def duo(dy=1.3, dx=0.62, tbl=True):
        D = dale((-dx - 0.1, dy, 0), 8); G = gary((dx + 0.1, dy, 0), -8)
        t = table((0, 0.3, 0)) if tbl else None
        if tbl: pitcher((0.0, 0.35, 1.21)); mug((-0.95, 0.1, 1.21)); mug((1.1, 0.35, 1.21))
        return D, G, t

    # ------------------------------------------------------------ shots
    if name == "team":
        bar(); D, G, t = duo(); crowd(3, 5.2, -3.4, 3.3)
        sg = sign("TWO DUMBASSES\nAND A PITCHER", (0, -0.42, 0.72), size=(2.5, 0.06, 0.8), color=WHITE, tcol=RED, tsize=0.34); appear_at(sg, f(0.56))
        arms(D, 1, l=(0, 10), r=(60, 0)); arms(D, f(0.3), l=(0, 10), r=(110, 5)); arms(D, f(0.5), l=(0, 10), r=(60, 0)); talk(G, f(0.1), f(0.4))
        caps3("TRIVIA NIGHT", "MISSOULA,\nMONTANA", "TEAM NAME:", (NEON, WHITE, GOLD), cuts=(0.28, 0.55))
        cam_key(c, 1, (0.3, -6.6, 2.9), (0, 1.5, 2.3), lens=27); cam_key(c, N, (0.1, -4.7, 2.3), (0, 0.8, 1.75), lens=28)

    elif name == "raccoons":
        bar(); gs = gang(); table((0, 0.1, 0), w=3.3)
        for i, g in enumerate(gs):
            for j, fr in enumerate(range(1 + i * 4, N, 16)): K(g["neck"], "rotation_euler", fr, (R(-10), R(8 if j % 2 else -8), 0))
        for k in range(6):
            x = -1.5 + k * 0.6; cyl(0.1, 0.1, WOODD, (x, -0.25, 1.26), verts=8); cyl(0.05, 0.22, GOLD, (x, -0.25, 1.4), verts=6); cone(0.06, 0.16, 0.22, GOLD, (x, -0.25, 1.58), verts=8)
        sg = sign("BIG BRAIN GARBAGE", (0, -0.6, 0.72), size=(3.0, 0.06, 0.55), color=INK, tcol=GOLD, tsize=0.34)
        ch = sign("CHAMPS\n6 YEARS", (0, 6.6, 3.9), size=(2.6, 0.1, 1.2), color=GOLD, tcol=INK, tsize=0.45)
        caps3("FOUR RACCOONS\nIN TURTLENECKS", "BIG BRAIN GARBAGE", "SMUG AS SHIT.\nSIX YEARS.", (WHITE, GOLD, RED), cuts=(0.36, 0.64))
        cam_key(c, 1, (-1.0, -4.6, 2.1), (-0.3, 0.9, 1.7), lens=27); cam_key(c, N, (0.8, -4.9, 2.2), (0.1, 0.9, 1.75), lens=27)

    elif name == "cuckoo":
        bar(neon=False); C = cuckoo_clock((0, 6.4, 4.0), s=1.3); pop(C, f(0.14)); beak(C, f(0.2), f(0.95))
        crowd(5, 3.2, -2.8, 1.4, rot=180)
        q, t = card("Q1", (0.85, -0.6, 0.15), w=0.7, h_=0.5, ts=0.3, parent=C["bird"]); appear_at(q, f(0.5))
        b = bubble("AND YOUR MOTHER...", (0, 2.5, 2.85), col=RED, w=2.2, h=0.45, ts=0.26); appear_at(b, f(0.75))
        caps3("THE QUIZMASTER IS\nA CUCKOO CLOCK", "READS A QUESTION", "INSULTS SOMEBODY'S\nMOTHER", (WHITE, LBLUE, RED), cuts=(0.48, 0.74))
        cam_key(c, 1, (0.5, -2.8, 2.9), (0, 6.4, 4.0), lens=27); cam_key(c, N, (0.2, -1.2, 3.1), (0, 6.4, 3.9), lens=28)

    elif name in ("kangaroo", "depends"):
        bar(); D, G, t = duo(); pen(G); lab = "KANGAROO" if name == "kangaroo" else "DEPENDS"
        arms(G, 1, l=(50, -10), r=(62, 0)); scribble(G, f(0.42), f(0.66))
        cd, tt = card(lab, (0.1, -0.75, 0.72), w=2.4, h_=0.84, ts=0.46, rot=0); write_on(tt, lab, f(0.45), f(0.66)); appear_at(cd, f(0.4))
        expr(D, f(0.7), eyes="wide" if name == "kangaroo" else "closed")
        if name == "kangaroo":
            qs = sign("Q1: CAPITAL\nOF AUSTRALIA?", (0, -0.4, 0.72), size=(2.4, 0.06, 0.8), color=BLUE, tcol=WHITE, tsize=0.32)
            caps3("QUESTION ONE:\nCAPITAL OF AUSTRALIA", "KANGAROO", "CONFIDENT\nAS HELL", (WHITE, GOLD, RED), cuts=(0.42, 0.76))
        else:
            qs = sign("Q2: HOW MANY\nBONES?", (0, -0.4, 0.72), size=(2.4, 0.06, 0.8), color=BLUE, tcol=WHITE, tsize=0.32)
            for k in range(2):
                u = box((1.5, 0.04, 0.05), RED, (0, -0.06, -0.26 - k * 0.09), cd); u["_s"] = (1.5, 0.04, 0.05); K(u, "scale", 1, (0, 0, 0), "CONSTANT"); K(u, "scale", f(0.7 + k * 0.07), (0.01, 0.04, 0.05), "CONSTANT"); K(u, "scale", f(0.7 + k * 0.07) + 1, (0.05, 0.04, 0.05), "LINEAR"); K(u, "scale", f(0.75 + k * 0.07) + 1, (1.5, 0.04, 0.05), "LINEAR")
            sk = empty("skel", None, (2.1, 3.4, 0)); BN = (0.95, 0.93, 0.85)        # a skeleton customer who has an opinion
            ball((0.6, 0.6, 0.65), BN, (0, 0, 2.5), sk, sub=2); box((0.1, 0.1, 1.1), BN, (0, 0, 1.75), sk)
            for x in (-0.13, 0.13): box((0.14, 0.05, 0.16), INK, (x, -0.29, 2.52), sk)
            box((0.3, 0.05, 0.06), INK, (0, -0.28, 2.3), sk)
            for z in (1.5, 1.7, 1.9): box((0.7, 0.3, 0.07), BN, (0, -0.05, z), sk)
            for x in (-1, 1):
                a = empty("ska", sk, (x * 0.4, 0, 2.0)); box((0.08, 0.08, 0.9), BN, (0, 0, -0.45), a); K(a, "rotation_euler", f(0.66), (0, R(-x * 10), 0)); K(a, "rotation_euler", f(0.76), (R(-40), R(-x * 75), 0)); box((0.1, 0.1, 1.1), BN, (x * 0.18, 0, 0.6), sk)
            caps3("HOW MANY BONES IN\nTHE HUMAN BODY?", "DEPENDS", "THE STUBBORN\nPRICK", (WHITE, GOLD, RED), cuts=(0.4, 0.76))
        cam_key(c, 1, (0.2, -5.4, 2.6), (0.1, 1.0, 2.0), lens=28); cam_key(c, f(0.45), (0.4, -4.6, 2.4), (0.3, 0.6, 2.0), lens=28); cam_key(c, N, (0.4, -4.2, 2.35), (0.3, 0.6, 2.0), lens=28)

    elif name == "french":
        bar(); gs = gang(beret=True); table((0, 0.1, 0), w=3.3)
        for i, g in enumerate(gs):
            sgn = 1 if i % 2 == 0 else -1
            K(g["neck"], "rotation_euler", f(0.22), (0, 0, 0)); K(g["neck"], "rotation_euler", f(0.34), (0, R(sgn * 10), R(sgn * 48))); mouth_go(g["mouth"], f(0.34) + i, f(0.95), rate=4, amt=3)
            a = g["arms"][0 if sgn < 0 else 1]; K(a, "rotation_euler", f(0.22), (0, 0, 0)); K(a, "rotation_euler", f(0.34), (R(-150), R(-sgn * 20), 0))
        ck, _ = card("5 / 5", (0, -0.5, 1.5), w=1.2, h_=0.5, ts=0.34, col=GREEN); appear_at(ck, f(0.06)); hide_from(ck, f(0.3))
        b = bubble("HON HON HON", (0, -0.6, 0.72), col=BLUE, w=2.4, h=0.6, ts=0.42); appear_at(b, f(0.4))
        for k, (x, z) in enumerate(((-1.0, 3.0), (1.1, 3.15), (0.1, 3.35))): t_ = text(["OUI", "BAGUETTE", "MON DIEU"][k], 0.3, LBLUE, (x, 0.6, z), extrude=0.02); appear_at(t_, f(0.45) + k * 8)
        Q = crowd(4, 4.4, -2.4, 1.6); [expr(P, 1, eyes="closed") for P in Q[::2]]
        caps3("EVERY ANSWER\nRIGHT", "WHISPERING\nIN FRENCH", "JUST TO PISS OFF\nTHE WHOLE DAMN BAR", (GREEN, LBLUE, RED), cuts=(0.3, 0.66))
        cam_key(c, 1, (0.6, -4.8, 2.2), (0.1, 0.9, 1.8), lens=27); cam_key(c, N, (-0.4, -4.6, 2.3), (0, 0.9, 1.9), lens=27)

    elif name == "music":
        bar(neon=False); J = jukebox((0, 5.2, 0)); gs = gang(y=0.9); table((0, -0.2, 0), w=3.3)
        nt = empty("note", None, (0, 4.3, 3.4)); ball((0.35, 0.15, 0.28), GOLD, (0, 0, 0), nt); box((0.06, 0.06, 0.8), GOLD, (0.15, 0, 0.4), nt); box((0.3, 0.06, 0.12), GOLD, (0.28, 0, 0.75), nt, rot=(0, R(25), 0))
        appear_at(nt, f(0.12)); K(nt, "location", f(0.12), (0, 4.3, 3.0)); K(nt, "location", f(0.3), (0.6, 3.8, 4.0)); hide_from(nt, f(0.32)) if False else None
        bz = empty("bz", None, (0, -0.5, 1.22)); cyl(0.3, 0.12, INK, (0, 0, 0.05), bz, verts=12); bt = cyl(0.24, 0.16, RED, (0, 0, 0.16), bz, verts=12)
        hit = f(0.28)
        for g in gs:
            for a, x in zip(g["arms"], (-1, 1)): K(a, "rotation_euler", hit - 4, (0, R(-x * 14), 0)); K(a, "rotation_euler", hit, (R(-95), 0, R(x * 10)))
        sparks(hit, hit + 12, (0, -0.6, 1.5), n=16, color=RED, spread=1.6)
        mouth_go(gs[1]["mouth"], f(0.34), f(0.96)); mouth_go(gs[2]["mouth"], f(0.36), f(0.96))
        for k, (tx, a, b_) in enumerate((("THE SONG", 0.36, 0.5), ("THE YEAR", 0.5, 0.62), ("DRUMMER'S MOM", 0.62, None))):
            cd, _ = card(tx, (0, -0.95, 0.72), w=2.2, h_=0.6, ts=0.34); appear_at(cd, f(a)); hide_from(cd, f(b_)) if b_ else None
        caps3("ONE NOTE", "THE SONG. THE YEAR.\nTHE DRUMMER'S MOM'S\nMAIDEN NAME.", "SHOWOFF LITTLE\nBASTARDS", (GOLD, WHITE, RED), cuts=(0.3, 0.78))
        cam_key(c, 1, (0.4, -3.6, 2.9), (0, 4.6, 2.2), lens=28); cam_key(c, f(0.24), (0.4, -4.4, 2.7), (0, 2.5, 2.0), lens=27); cam_key(c, f(0.4), (0.3, -5.0, 2.3), (0, 0.8, 1.8), lens=27); cam_key(c, N, (0.1, -4.6, 2.2), (0, 0.6, 1.8), lens=27)

    elif name == "pocket":
        bar(bg=(0.05, 0.04, 0.05)); G = gary((0, 0.8, 0), 0); D = dale((-1.5, 1.8, 0), 40); crowd(3, 4.2, -2.2, 2.2); gs = [raccoon((1.45, 2.2, 0), -30, 1.1), raccoon((2.1, 3.0, 0), -30, 1.0)]
        pk = empty("pkt", G["hips"], (0.36, -0.2, -0.25)); box((0.26, 0.06, 0.36), (0.5, 0.45, 0.4), (0, 0, 0), pk); box((0.28, 0.08, 0.05), (0.25, 0.2, 0.17), (0, 0, 0.18), pk)
        for j, fr in enumerate(range(f(0.4), N, 3)): K(pk, "scale", fr, (1.12 if j % 2 else 1.0, 1.3 if j % 2 else 1.0, 1.1 if j % 2 else 1.0))
        expr(G, f(0.22), eyes="wide"); expr(D, f(0.3), eyes="wide"); expr(G, f(0.75), eyes="wide", mouth="open")
        K(G["neck"], "rotation_euler", f(0.6), (0, 0, 0)); K(G["neck"], "rotation_euler", f(0.72), (R(22), 0, R(-10)))
        for j, fr in enumerate(range(f(0.74), N, 2)): K(G["root"], "location", fr, (0.02 if j % 2 else -0.02, 0.8, 0), "LINEAR")
        ar = empty("arr", None, (0.8, -0.2, 0.75)); box((0.4, 0.06, 0.14), YEL, (0.2, 0, 0), ar); cone(0.22, 0, 0.3, YEL, (-0.15, 0, 0), ar, rot=(0, R(-90), 0), verts=4); appear_at(ar, f(0.12))
        for j, fr in enumerate(range(f(0.18), N, 7)): K(ar, "location", fr, (0.8 + (0.1 if j % 2 else 0), -0.2, 0.75))
        shh = text("...", 0.8, WHITE, (0, -0.2, 2.85), extrude=0.03); appear_at(shh, f(0.34)); hide_from(shh, f(0.66))
        caps3("WHAT'S IN GARY'S\nLEFT POCKET?", "NOBODY KNOWS.\nNOT EVEN GARY.", "SCARED SHITLESS\nTO LOOK", (YEL, WHITE, RED), cuts=(0.32, 0.72))
        cam_key(c, 1, (0.3, -4.8, 2.0), (0, 0.8, 1.7), lens=28); cam_key(c, f(0.62), (0.2, -4.0, 1.8), (0.05, 0.8, 1.6), lens=28); cam_key(c, N, (0.2, -3.7, 1.9), (0.05, 0.8, 1.75), lens=28)

    elif name == "reach":
        bar(); G = gary((0, 1.0, 0), 0); D = dale((-1.75, 2.6, 0), 30); expr(D, f(0.25), eyes="wide")
        a = G["arms"][1]; K(a, "rotation_euler", 1, (0, 0, 0)); K(G["torso"], "rotation_euler", 1, (0, 0, 0))
        pk = empty("pkt", G["hips"], (0.4, -0.2, -0.25)); box((0.3, 0.08, 0.4), (0.5, 0.45, 0.4), (0, 0, 0), pk); box((0.32, 0.1, 0.05), (0.25, 0.2, 0.17), (0, 0, 0.2), pk)
        K(a, "scale", f(0.06), (1, 1, 1)); K(a, "scale", f(0.22), (1, 1, 0.45)); K(a, "rotation_euler", f(0.22), (R(-12), R(8), 0)); K(G["torso"], "rotation_euler", f(0.22), (R(10), R(22), 0))
        for j, fr in enumerate(range(f(0.22), f(0.36), 3)): K(G["torso"], "rotation_euler", fr, (R(10 + 5 * (j % 2)), R(22), 0))
        K(a, "scale", f(0.36), (1, 1, 0.45)); K(a, "scale", f(0.4), (1, 1, 1)); K(a, "rotation_euler", f(0.4), (R(-95), R(-20), 0)); K(G["torso"], "rotation_euler", f(0.42), (0, 0, 0)); expr(G, f(0.1), eyes="wide"); expr(G, f(0.38), eyes="wide", mouth="open")
        FR = ferret((1.05, 0.2, 0), 1.0, -10); appear_at(FR, f(0.375)); hop(FR, f(0.42), N, h=0.15, rate=6)
        FX = fax((-0.95, 0.0, 0), 1.0); appear_at(FX, f(0.45)); K(FX, "location", f(0.45), (0.4, 0.2, 1.2)); K(FX, "location", f(0.5), (-0.95, 0.0, 0))
        WR = wring((0.35, -0.5, 0.8), 1.0); appear_at(WR, f(0.54)); K(WR, "rotation_euler", f(0.54), (0, 0, 0), "LINEAR"); K(WR, "rotation_euler", N, (0, 0, R(500)), "LINEAR")
        for i, x in enumerate((-1.1, 0.15, 1.35)):
            M = mariachi(i, (x, 2.7 + (i == 1) * 0.3, 0), 0, 1.0); fr0 = f(0.69) + i * 4; appear_at(M["root"], fr0); K(M["root"], "location", fr0, (0.4, 1.4, 0.4)); K(M["root"], "location", fr0 + 7, (x * 1.15, 2.6, 0.5)); K(M["root"], "location", fr0 + 11, (x * 1.15, 2.6, 0))
            for j, fr in enumerate(range(fr0 + 14, N, 6)): K(M["root"], "rotation_euler", fr, (0, 0, R(10 if j % 2 else -10)))
        hide_from(D["root"], f(0.69))
        confetti(f(0.7), N, (0.3, 1.5, 0), n=40, h=9)
        caps3("HIS ARM GOES IN\nTO THE SHOULDER", "A FERRET. A FAX MACHINE.\nSOMEBODY'S WEDDING RING.", "AND A WHOLE LIVE\nMARIACHI BAND", (WHITE, GOLD, NEON), cuts=(0.36, 0.69))
        cam_key(c, 1, (0.3, -4.2, 2.0), (0.1, 1.0, 1.7), lens=28); cam_key(c, f(0.36), (0.4, -4.0, 2.0), (0.1, 1.0, 1.6), lens=28); cam_key(c, f(0.46), (0.2, -5.2, 2.1), (0, 1.0, 1.5), lens=27); cam_key(c, N, (0.2, -5.8, 2.5), (0, 1.2, 1.75), lens=27)

    elif name == "jeopardy":
        bar(neon=False); C = cuckoo_clock((0, 6.4, 4.6), s=1.15, tears=(f(0.36), N)); popped(C)
        K(C["head"], "rotation_euler", f(0.3), (0, 0, 0)); K(C["head"], "rotation_euler", f(0.4), (R(18), 0, 0))
        for j, fr in enumerate(range(f(0.42), N, 8)): K(C["head"], "rotation_euler", fr, (R(18 + (8 if j % 2 else 0)), R(8 if j % 2 else -8), 0))
        for i, x in enumerate((-1.2, 0, 1.2)):
            M = mariachi(i, (x, 2.0 + 0.3 * (i == 1), 0), 0)
            for j, fr in enumerate(range(1, N, 6)): K(M["root"], "rotation_euler", fr, (0, 0, R((10 if (j + i) % 2 else -10)))); K(M["hips"], "location", fr, (0, 0, 0.92 + (0.07 if j % 2 else 0)))
        for k in range(5):
            nt = empty("nt", None, (0, 0, 0)); ball((0.25, 0.1, 0.2), [GOLD, NEON, NEONB][k % 3], (0, 0, 0), nt); box((0.05, 0.05, 0.55), [GOLD, NEON, NEONB][k % 3], (0.1, 0, 0.28), nt)
            x0 = -1.4 + k * 0.7; t0 = 1 + k * 7
            for q in range(t0, N, 40): K(nt, "location", q, (x0, 1.5, 2.6), "LINEAR"); K(nt, "location", min(N + 5, q + 38), (x0 + 0.3, 1.5, 4.2), "LINEAR")
        dk = sign("SINCE DISCO", (0, 6.3, 6.55), size=(2.0, 0.08, 0.45), color=INK, tcol=GOLD, tsize=0.3); appear_at(dk, f(0.76)); dk.location = (0, 5.4, 2.75)
        caps3("THE JEOPARDY\nSONG", "THE CUCKOO\nCLOCK CRIES", "FIRST GODDAMN MUSIC\nHE'S LIKED SINCE DISCO", (NEONB, LBLUE, GOLD), cuts=(0.3, 0.6))
        cam_key(c, 1, (0.3, -5.0, 2.2), (0, 2.2, 2.6), lens=27); cam_key(c, f(0.28), (0.3, -4.6, 2.4), (0, 2.8, 2.9), lens=27)
        cam_key(c, f(0.42), (0.3, 0.4, 4.6), (0, 6.4, 4.75), lens=27); cam_key(c, N, (0.1, 1.2, 4.6), (0, 6.4, 4.8), lens=27)

    elif name == "lint":
        bar(); gs = gang(); table((0, 0.1, 0), w=3.3); big = gs[3]
        cd, _ = card("LINT", (-0.35, -0.75, 1.0), w=1.6, h_=0.7, ts=0.5); appear_at(cd, f(0.04))
        x1 = box((1.7, 0.05, 0.16), RED, (-0.35, -0.9, 1.0), rot=(0, R(24), 0)); x2 = box((1.7, 0.05, 0.16), RED, (-0.35, -0.9, 1.0), rot=(0, R(-24), 0))
        for x in (x1, x2): appear_at(x, f(0.2))
        pl = cyl(0.5, 0.05, WHITE, (1.1, 0.0, 1.24), verts=14); rnd = random.Random(4)
        for k in range(16): cone(0.14, 0, 0.16, YEL, (1.1 + rnd.uniform(-0.32, 0.32), rnd.uniform(-0.3, 0.3), 1.32 + rnd.uniform(0, 0.12)), rot=(rnd.uniform(0, 3), rnd.uniform(0, 3), 0), verts=3)
        for k in range(5): ball((0.12, 0.12, 0.08), [GREEN, RED, (0.4, 0.2, 0.1)][k % 3], (1.1 + rnd.uniform(-0.25, 0.25), rnd.uniform(-0.25, 0.2), 1.44))
        g = big["root"]; hit = f(0.74)
        K(g, "rotation_euler", f(0.5), (0, 0, R(-7))); K(g, "rotation_euler", f(0.58), (R(-8), R(5), R(-7))); K(g, "rotation_euler", f(0.66), (R(-10), R(-5), R(-7))); K(g, "rotation_euler", hit, (R(62), 0, R(-3))); K(g, "location", f(0.66), tuple(g.location)); K(g, "location", hit, (1.15, 1.3, 0.75))
        sparks(hit, hit + 16, (1.1, -0.2, 1.5), n=26, color=YEL, spread=2.0); sparks(hit, hit + 14, (1.1, -0.2, 1.5), n=10, seed=7, color=GREEN)
        for q in gs[:3]: K(q["neck"], "rotation_euler", f(0.76), (0, 0, 0)); K(q["neck"], "rotation_euler", f(0.82), (0, 0, R(50))); mouth_go(q["mouth"], f(0.24), f(0.3), amt=4)
        caps3("THE RACCOONS\nWROTE LINT", "FIRST WRONG ANSWER\nIN SIX YEARS", "FACE-FIRST INTO\nTHE NACHOS", (WHITE, RED, YEL), cuts=(0.26, 0.6))
        cam_key(c, 1, (-0.4, -4.8, 2.2), (-0.1, 0.8, 1.75), lens=27); cam_key(c, f(0.6), (0.3, -4.6, 2.3), (0.2, 0.8, 1.7), lens=27); cam_key(c, N, (0.8, -3.8, 2.6), (0.6, 0.4, 1.6), lens=28)

    elif name == "bet":
        bar(); D, G, t = duo(); expr(G, f(0.4), eyes="wide")
        for k in range(11):
            ch = cyl(0.15, 0.06, [RED, BLUE, GREEN][k % 3], (-0.95 + (k % 2) * 0.35, -0.15, 1.25 + (k // 2) * 0.07), verts=12); appear_at(ch, f(0.08) + k * 2)
        T = semi((0.6, -0.3, 1.21), 0, label="DALE"); T.scale = (0.16, 0.16, 0.16); T.rotation_euler = (0, 0, R(-62)); T.location = (0.2, -0.2, 1.21)
        appear_at(T, f(0.5)); arms(D, 1, l=(0, 10), r=(0, 10)); arms(D, f(0.12), l=(70, 0), r=(70, 0)); arms(D, f(0.46), l=(70, 0), r=(40, 0)); arms(D, f(0.54), l=(70, 0), r=(85, 12))
        sg = sign("ALL IN", (0, -0.42, 0.72), size=(2.0, 0.06, 0.7), color=RED, tcol=WHITE, tsize=0.5); appear_at(sg, f(0.08))
        talk(D, f(0.1), f(0.7))
        caps3("DALE BETS\nEVERYTHING", "ELEVEN POINTS\nAND HIS TRUCK", "LIKE A GODDAMN\nIDIOT", (WHITE, GOLD, RED), cuts=(0.35, 0.72))
        cam_key(c, 1, (0.2, -5.0, 2.7), (0, 1.0, 1.9), lens=28); cam_key(c, N, (0.1, -3.9, 2.8), (0, 0.8, 1.75), lens=28)

    elif name == "final":
        bar(bg=(0.03, 0.02, 0.08)); G = gary((0, 1.4, 0), 0); pen(G); table((0, 0.4, 0)); arms(G, 1, l=(50, -10), r=(62, 0))
        sp = empty("space", None, (0, 6.2, 0)); box((14, 0.1, 9), (0.03, 0.02, 0.1), (0, 0, 4.5), sp); rnd = random.Random(7)
        for k in range(70): s_ = rnd.uniform(0.04, 0.11); box((s_, 0.05, s_), WHITE, (rnd.uniform(-5, 5), -0.1, rnd.uniform(1.5, 8.5)), sp)
        pl = ball((1.3, 1.3, 1.3), ORANGE, (-1.7, -0.6, 3.6), sp, sub=2); cyl(1.0, 0.06, GOLD, (-1.7, -0.6, 3.6), sp, rot=(R(70), R(15), 0), verts=20); ball((0.7, 0.7, 0.7), LBLUE, (1.9, -0.5, 3.0), sp, sub=2)
        hide_from(sp, f(0.56))
        K(G["neck"], "rotation_euler", f(0.1), (0, 0, 0)); K(G["neck"], "rotation_euler", f(0.25), (R(-18), 0, 0)); K(G["neck"], "rotation_euler", f(0.5), (R(-18), 0, 0)); K(G["neck"], "rotation_euler", f(0.58), (R(12), 0, 0))
        cd, tt = card("KANGAROO", (0.0, -0.6, 0.72), w=2.4, h_=0.84, ts=0.46); write_on(tt, "KANGAROO", f(0.62), f(0.84)); appear_at(cd, f(0.57)); scribble(G, f(0.58), f(0.84))
        caps3("WHAT IS THE\nMEANING OF LIFE?", "KANGAROO", "AGAIN", (WHITE, GOLD, RED), cuts=(0.56, 0.86))
        cam_key(c, 1, (0.2, -5.4, 1.9), (0, 1.6, 2.2), lens=27); cam_key(c, f(0.52), (0.2, -4.6, 2.0), (0, 1.6, 2.2), lens=27); cam_key(c, N, (0.2, -3.9, 2.3), (0.05, 0.6, 2.0), lens=28)

    elif name == "correct":
        bar(neon=False); C = cuckoo_clock((0, 4.2, 2.9), s=1.35); pop(C, f(0.06)); beak(C, f(0.6), f(0.96))
        cd, _ = card("KANGAROO", (0.55, 0.9, 1.5), w=1.7, h_=0.65, ts=0.36, rot=-8)
        K(C["head"], "rotation_euler", f(0.12), (0, 0, 0)); K(C["head"], "rotation_euler", f(0.2), (R(28), 0, R(12))); K(C["head"], "rotation_euler", f(0.36), (R(28), R(20), R(12))); K(C["head"], "rotation_euler", f(0.5), (R(28), R(-20), R(12))); K(C["head"], "rotation_euler", f(0.58), (0, 0, 0))
        b = bubble("THAT'S CORRECT.", (0, 1.6, 2.2), col=GREEN, w=2.2, h=0.5, ts=0.32); appear_at(b, f(0.74))
        confetti(f(0.76), N + 10, (0, 1.6, 0), n=45, h=9)
        caps3("STARES AT THE CARD", "FOR A LONG TIME", "HOLY SHIT.", (WHITE, LBLUE, GOLD), cuts=(0.3, 0.6))
        cam_key(c, 1, (0.2, -4.6, 2.5), (0, 3.0, 2.9), lens=28); cam_key(c, f(0.55), (0.2, -3.2, 2.6), (0.05, 3.0, 2.95), lens=28); cam_key(c, N, (0.1, -3.8, 2.6), (0, 3.0, 2.9), lens=28)

    elif name == "flip":
        bar(holes=True); gs = gang(); T = table((0, 0, 0), w=3.3)
        for x in range(-4, 5):
            for y in range(-3, 7):
                if (x, y) in ((-1, 1), (0, 1), (1, 1), (0, 2)): continue
                box((0.96, 0.96, 0.08), (0.72, 0.7, 0.64), (x, y, 5.0))
        box((12, 12, 0.1), INK, (0, 1, 6.6))
        for x, y in ((-1, 1), (1, 1)): tl = box((0.96, 0.96, 0.08), (0.72, 0.7, 0.64), (x, y, 5.0)); K(tl, "location", f(0.58), (x, y, 5.0), "LINEAR"); K(tl, "location", f(0.74), (x * 1.5, y - 1.5, 0.1), "LINEAR"); K(tl, "rotation_euler", f(0.58), (0, 0, 0)); K(tl, "rotation_euler", f(0.74), (2, 3, 0))
        hit = f(0.06); K(T, "location", hit, (0, 0, 0), "LINEAR"); K(T, "location", hit + 10, (0.2, -1.2, 1.6), "LINEAR"); K(T, "location", hit + 22, (0.6, -2.6, -2.0), "LINEAR"); K(T, "rotation_euler", hit, (0, 0, 0), "LINEAR"); K(T, "rotation_euler", hit + 22, (R(260), R(30), 0), "LINEAR")
        sparks(hit + 2, hit + 22, (0, -0.4, 1.6), n=24, color=YEL, spread=2.6); sparks(hit + 2, hit + 20, (0, -0.4, 1.6), n=18, seed=3, color=WHITE, spread=2.4)
        for i, g in enumerate(gs):
            for a, x in zip(g["arms"], (-1, 1)): K(a, "rotation_euler", max(1, hit - 3), (R(-60), 0, 0)); K(a, "rotation_euler", hit + 6, (R(-170), R(-x * 15), 0))
            mouth_go(g["mouth"], f(0.3) + i, f(0.6), amt=5); r_ = g["root"]; l0 = tuple(r_.location); t0 = f(0.64) + i * 8
            K(r_, "location", t0, l0, "LINEAR"); K(r_, "location", t0 + 14, (l0[0] * 0.6, 1.2, 6.2), "LINEAR"); K(r_, "scale", t0 + 14, tuple(r_.scale), "CONSTANT"); K(r_, "scale", t0 + 15, (0, 0, 0), "CONSTANT")
        b = bubble("LUCKY FUCKSTICK!", (0, -0.6, 0.6), col=RED, w=2.7, h=0.6, ts=0.38); appear_at(b, f(0.34)); hide_from(b, f(0.62))
        caps3("THEY FLIP\nTHE TABLE", "LUCKY FUCKSTICK", "OUT THROUGH THE\nCEILING TILES", (WHITE, RED, GOLD), cuts=(0.32, 0.6))
        cam_key(c, 1, (0.3, -5.4, 2.2), (0, 0.8, 1.9), lens=27); cam_key(c, f(0.56), (0.2, -5.2, 2.2), (0, 0.8, 2.0), lens=27); cam_key(c, f(0.74), (0.2, -5.0, 1.5), (0, 1.0, 3.4), lens=26); cam_key(c, N, (0.2, -4.8, 1.4), (0, 1.0, 3.6), lens=26)

    elif name == "win":
        bar(); D = dale((-0.75, 1.0, 0), 10); G = gary((0.75, 1.0, 0), -10); crowd(4, 4.4, -2.5, 1.7)
        arms(D, 1, l=(0, 10), r=(95, -6)); arms(G, 1, l=(95, -6), r=(0, 10)); P = goldpin((0, -0.1, 1.35), 0.95)
        K(P["root"], "rotation_euler", 1, (0, 0, R(-20)), "LINEAR"); K(P["root"], "rotation_euler", N, (0, 0, R(20)), "LINEAR"); [K(e, "scale", 1, (0, 0, 0), "CONSTANT") for e in P["open"]]
        tb = sign("BAR TAB\n$40", (0, -0.5, 0.75), size=(1.6, 0.05, 0.8), color=(0.75, 0.9, 0.7), tcol=GREEN, tsize=0.36); appear_at(tb, f(0.1))
        ar = text("UGLIEST TROPHY\nIN MONTANA", 0.24, RED, (0, -0.95, 1.0), extrude=0.02) if False else None
        expr(D, f(0.6), eyes="wide"); confetti(1, f(0.7), (0, 1.5, 0), n=35, h=7)
        for j, fr in enumerate(range(f(0.6), N, 8)): K(P["root"], "scale", fr, (0.95, 0.95, 0.95 + 0.05 * (j % 2)))
        caps3("A FORTY-DOLLAR\nBAR TAB", "A BOWLING PIN\nSPRAY-PAINTED GOLD", "UGLIEST DAMN TROPHY\nIN MONTANA", (GREEN, GOLD, RED), cuts=(0.28, 0.66))
        cam_key(c, 1, (0.2, -5.0, 2.4), (0, 1.0, 1.9), lens=28); cam_key(c, N, (0.1, -3.6, 2.4), (0, 0.6, 2.05), lens=28)

    elif name == "trophy":
        bar(neon=False); P = goldpin((0, 0, 1.2), 1.5); box((4, 1.6, 0.14), (0.55, 0.36, 0.2), (0, 0, 1.13)); D = dale((-1.25, 2.4, 0), 10); G = gary((1.25, 2.4, 0), -10)
        sh = f(0.62); op = f(0.08)
        for e in P["open"]: step(e, [(1, 0), (op, 1), (sh, 0)])
        for e in P["shut"]: step(e, [(1, 1), (op, 0), (sh, 1)])
        K(P["root"], "rotation_euler", f(0.06), (0, 0, 0)); K(P["root"], "rotation_euler", f(0.18), (0, 0, R(-28))); K(P["root"], "rotation_euler", f(0.3), (0, 0, R(28))); K(P["root"], "rotation_euler", f(0.4), (0, 0, 0)); K(P["root"], "rotation_euler", f(0.64), (0, 0, 0)); K(P["root"], "rotation_euler", f(0.74), (0, R(9), 0))
        mouth_go(P["mouth"], f(0.34), f(0.6), amt=3)
        for k in range(3): z = text("Z", 0.35 + k * 0.1, WHITE, (0.5 + k * 0.3, -0.3, 3.4 + k * 0.3), extrude=0.02); appear_at(z, f(0.7) + k * 5)
        expr(D, f(0.5), eyes="wide"); expr(G, f(0.5), eyes="wide")
        caps3("YOU TWO?", "SERIOUSLY?", "BACK TO SLEEP", (GOLD, RED, LBLUE), cuts=(0.46, 0.64))
        cam_key(c, 1, (0.1, -4.8, 2.9), (0, 0.2, 2.75), lens=29); cam_key(c, N, (0.1, -4.2, 2.9), (0, 0.2, 2.8), lens=29)

    elif name == "next":
        bar(); box((2.0, 0.2, 3.2), INK, (1.4, 6.8, 1.6)); dr = empty("door", None, (0.4, 6.6, 1.6)); box((1.9, 0.12, 3.1), (0.5, 0.2, 0.12), (0.95, 0, 0), dr); K(dr, "rotation_euler", f(0.02), (0, 0, 0)); K(dr, "rotation_euler", f(0.1), (0, 0, R(-100)))
        for i in range(4):
            g = raccoon((1.4, 7.2, 0), 0, [1.0, 1.1, 1.0, 1.3][i], sweater=RED, stripes=True); r_ = g["root"]; t0 = f(0.06) + i * 5; x1 = [-1.3, -0.45, 0.4, 1.35][i]
            for j, fr in enumerate(range(t0, f(0.48) + i * 3, 5)):
                q = min(1, (fr - t0) / max(1, f(0.45) - t0)); K(r_, "location", fr, (1.4 + (x1 - 1.4) * q, 7.2 - 2.9 * q, 0.14 if j % 2 else 0))
            K(r_, "location", f(0.48) + i * 3 + 4, (x1, 4.3, 0))
        G = gary((0.35, 0.0, 0), -6); table((0.1, -1.0, 0), w=2.6); arms(G, 1, l=(50, -10), r=(62, 0)); pen(G); pitcher((-0.85, -0.85, 1.21)); D = dale((-1.15, 0.1, 0), 12)
        for P in (G["root"], D["root"]): pass
        scribble(G, f(0.55), f(0.94)); cd, tt = card("TWO DUMBASSES...", (0.1, -1.8, 0.75), w=2.5, h_=0.8, ts=0.31); write_on(tt, "TWO DUMBASSES...", f(0.62), f(0.95)); appear_at(cd, f(0.55))
        expr(D, f(0.4), eyes="closed"); expr(D, f(0.5), eyes="normal")
        caps3("NEXT THURSDAY", "MATCHING\nSWEATERS", "GARY'S ALREADY GOT\nTHE PEN OUT", (NEONB, RED, GOLD), cuts=(0.26, 0.54))
        cam_key(c, 1, (1.7, 0.6, 2.1), (1.2, 6.0, 1.5), lens=22); cut(f(0.52), (1.35, -0.1, 2.2), (0.1, 4.4, 1.3), 22, (0.2, -6.4, 2.5), (-0.1, 0, 1.95), 28); cam_key(c, N, (0.1, -5.8, 2.4), (-0.1, 0, 1.9), lens=28)

    h.finalize_caps()
    bpy.context.scene.frame_set(1)
    return N


if __name__ == "__main__":
    k = int(sys.argv[1]); N = int(sys.argv[2]); out = sys.argv[3]
    build(SHOTS[k][1], N)
    from kit import render_frames
    render_frames(out, N)
