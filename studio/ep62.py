"""Episode 62: Drop and Hook (random pick 2026-12-20-B).
Easter egg: the trailer Dale chases is labelled 5371 on screen the whole time; the captions say 5317 until the gate."""
import sys, random, math
sys.path.insert(0, "/home/claude/deadhead-dale/studio")

S = [l for l in '''Dale pulls into a drop yard outside Laredo, Texas, to hook trailer 5317, and there are four thousand trailers that all look exactly the goddamn same.
He finds 5317 in row one, backs up to it, and it rolls away on its own, like a shy-ass dog at the pound.
The yard jockey is a prairie dog in a hi-vis vest who pops out of a hole and says, oh, that one bites, buddy.
Dale backs up again. 5317 scoots two rows over and hides behind a reefer, giggling, the sneaky tin bitch.
Every trailer in the yard is talking. A tanker hasn't shut the hell up about its divorce since Dale got there.
A dented dry van in row nine asks Dale if he's single, and it's been sitting in this yard way too damn long.
Dale chases 5317 around the yard in his truck at four miles an hour, the slowest, saddest chase in fucking history.
It busts out the back gate, and Dale follows it to a trailer park. An actual park. Retired fifty-three-footers in lawn chairs, grilling hot dogs.
They've got a pool. They've got shuffleboard. One of them is wearing a goddamn visor.
5317 says it's not going to Fresno. Fresno is where trailers go to get their hearts broken, you cold-blooded jackass.
Dale says, it's paper towels, it's two days, you'll be home Friday, you overdramatic tin can.
An old trailer up on cinderblocks rolls over and says, kid, go. I never went anywhere, and look at me. I'm a shed now. I hold a fucking lawnmower.
5317 thinks about it for one second, then backs right up under Dale's fifth wheel. Click. Locked.
Dale's crying. The prairie dog's crying. The shed's leaking, but that's just the shed.
At the gate, the guard looks at the paperwork and says, your bill says 5317, genius. That's 5371.
Dale's been chasing the wrong trailer for six hours, and 5371 knew it the whole damn time.
So he unhooks it at the trailer park, hands it a hot dog, and drives back across town to the drop yard.'''.split("\n")]

SHOTS = list(enumerate(['yard', 'rolls', 'jockey', 'hides', 'tanker', 'dryvan', 'chase', 'park', 'pool', 'fresno', 'towels', 'shed', 'click',
                        'crying', 'gate', 'wrong', 'back']))

SFX = {"yard": [(0.04, "horn", 0.5)],
       "rolls": [(0.05, "beep", 0.5), (0.42, "trailerroll", 1.0)],
       "jockey": [(0.12, "prairiechirp", 0.9)],
       "hides": [(0.05, "beep", 0.4), (0.3, "trailerroll", 0.8), (0.62, "whispers", 0.5)],
       "tanker": [(0.88, "rimshot", 0.3)],
       "dryvan": [(0.45, "kiss", 0.7)],
       "chase": [(0.04, "slowmo", 0.6), (0.82, "hornsigh", 0.6)],
       "park": [(0.03, "gatearm", 0.8), (0.55, "sizzle", 0.6)],
       "pool": [(0.42, "shuffleboard", 1.0), (0.85, "laugh", 0.3)],
       "fresno": [(0.86, "gasp", 0.4)],
       "towels": [(0.86, "tirekick", 0.9)],
       "shed": [(0.06, "trailerroll", 0.5), (0.82, "lawnmower", 0.9)],
       "click": [(0.3, "fifthwheel", 1.0), (0.82, "choir", 0.4)],
       "crying": [(0.04, "sob", 0.6), (0.38, "tinysobs", 0.5)],
       "gate": [(0.25, "stamp", 0.5), (0.9, "rimshot", 0.4)],
       "wrong": [(0.45, "tinylaugh", 0.6), (0.9, "slide", 0.4)],
       "back": [(0.3, "chomp", 0.8), (0.75, "horn", 0.4)]}
SFX = {k: [x for x in v if x[2] > 0] for k, v in SFX.items()}

INK = (0.08, 0.08, 0.1); GOLD = (0.95, 0.75, 0.15); RED = (0.85, 0.12, 0.1); YEL = (0.98, 0.82, 0.15); GREEN = (0.25, 0.6, 0.3); LBLUE = (0.5, 0.78, 1.0)
SKY = (0.45, 0.68, 0.95); DIRT = (0.72, 0.6, 0.42); ASPH = (0.42, 0.4, 0.38); GRAY = (0.45, 0.45, 0.48); METAL = (0.74, 0.76, 0.8); TW = (0.9, 0.9, 0.87)
HIVIS = (0.75, 0.95, 0.1); ORANGE = (0.98, 0.5, 0.1); PD = (0.72, 0.55, 0.33); PDL = (0.86, 0.74, 0.55); GRASS = (0.42, 0.68, 0.3); POOL = (0.25, 0.65, 0.95)
RUST = (0.55, 0.3, 0.15); BEIGE = (0.86, 0.8, 0.66); CHROME = (0.82, 0.84, 0.88); PINK = (0.98, 0.55, 0.72); WOOD = (0.62, 0.42, 0.24); HOTDOG = (0.75, 0.3, 0.18); BUN = (0.92, 0.72, 0.4)
VISOR = (0.15, 0.75, 0.45); TEAL = (0.3, 0.7, 0.7)


def build(name, N):
    import bpy
    from common import tools
    from kit import (reset, person, cam_key, arms, walk, expr, talk, face, hide_from, K, box, ball, cyl, cone, plane, text, empty,
                     R, WHITE, BLACK, SKIN, BROWN, MOUTH, sign, confetti, semi, mower)
    h = tools(N); f = h.f; appear_at = h.appear_at; caps3 = h.caps3; cut = h.cut; mouth_go = h.mouth_go
    facebits = h.facebits; hop = h.hop; puff = h.puff; sparks = h.sparks; drips = h.drips; bubble = h.bubble; c = None

    # ------------------------------------------------------------ props
    def trl(loc, num="", col=TW, fc=False, rot=0, L=10.0, brow=None, ncol=INK, side=True):
        """Dry van, nose toward -y (front face at y=-L/2). Box z 0.9..4.1. fc: face on the nose."""
        g = empty("trl", None, loc); g.rotation_euler = (0, 0, R(rot))
        box((2.6, L, 3.2), col, (0, 0, 2.5), g); box((2.62, 0.12, 3.22), GRAY, (0, L / 2 - 0.05, 2.5), g)
        for x in (-0.9, 0.9): box((0.14, 0.14, 0.95), GRAY, (x, -L / 2 + 1.6, 0.47), g)
        for y in (L / 2 - 1.3, L / 2 - 2.5):
            for x in (-1.05, 1.05): cyl(0.48, 0.42, BLACK, (x, y, 0.48), g, rot=(0, R(90), 0), verts=12)
        if num: text(num, 0.5, ncol, (0, -L / 2 - 0.04, 3.75), g, extrude=0.02)
        if num and side: text(num, 0.9, ncol, (1.32, -1.0, 3.3), g, rot=(R(90), 0, R(90)), extrude=0.02)
        m = facebits(g, (0, -L / 2 - 0.06, 2.35), s=2.3, brow=brow) if fc else None
        return dict(root=g, mouth=m)

    def bg_rows(y0=12, rows=3, xs=range(-27, 28, 3), seed=1, skip=()):
        rnd = random.Random(seed)
        for r in range(rows):
            for i, x in enumerate(xs):
                if (r, i) in skip: continue
                y = y0 + r * 13; g = empty("bt", None, (x, y, 0)); box((2.6, 10, 3.2), TW, (0, 0, 2.5), g); box((2.62, 0.1, 3.22), GRAY, (0, 5, 2.5), g)
                for xx in (-0.9, 0.9): box((0.14, 0.14, 0.95), GRAY, (xx, -3.4, 0.47), g)
                if r == 0: text(str(rnd.randint(1000, 9999)), 0.5, INK, (0, -5.04, 3.75), g, extrude=0.02)

    def lot(exp=0.8, bg=True, **kw):
        reset(SKY); bpy.context.scene.view_settings.exposure = exp; plane((400, 400), DIRT)
        for k in range(3): box((400, 1, 5), [(0.82, 0.7, 0.5), (0.75, 0.6, 0.45), (0.68, 0.56, 0.5)][k], (0, 110 - k * 0.1, 1.5 + k * 3))
        if bg: bg_rows(**kw)

    def rig(loc, rot=0, trailer=False, label=""):
        return semi(loc, rot, trailer=trailer, label=label)

    def dale(loc, rot=0, tears=False):
        D = person("dale", tears=tears); D["root"].location = loc; face(D, rot); return D

    def pdog(loc, rot=0, s=1.0, vest=True):
        g = empty("pd", None, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s,) * 3
        ball((0.62, 0.55, 0.85), PD, (0, 0, 0.45), g); ball((0.4, 0.2, 0.55), PDL, (0, -0.2, 0.42), g)
        hd = empty("pdh", g, (0, -0.05, 0.98)); ball((0.48, 0.44, 0.42), PD, (0, 0, 0), hd); ball((0.22, 0.16, 0.15), PDL, (0, -0.2, -0.06), hd); ball((0.07,) * 3, BLACK, (0, -0.28, -0.02), hd)
        for x in (-0.17, 0.17): ball((0.1, 0.05, 0.1), PD, (x, 0, 0.2), hd); box((0.07, 0.04, 0.09), BLACK, (x * 0.75, -0.2, 0.07), hd)
        m = box((0.12, 0.04, 0.035), MOUTH, (0, -0.27, -0.14), hd); m["_s"] = (0.12, 0.04, 0.035)
        for x in (-0.22, 0.22): box((0.1, 0.1, 0.32), PD, (x, -0.22, 0.55), g)
        if vest:
            box((0.66, 0.5, 0.42), HIVIS, (0, -0.04, 0.55), g); [box((0.68, 0.52, 0.05), ORANGE, (0, -0.04, z), g) for z in (0.45, 0.62)]
        return dict(root=g, head=hd, mouth=m)

    def hole(loc):
        cyl(0.55, 0.02, (0.2, 0.15, 0.1), (loc[0], loc[1], 0.01), verts=14); cyl(0.75, 0.12, (0.6, 0.48, 0.32), (loc[0], loc[1], 0.0), verts=14)

    def tanker(loc, rot=0):
        g = empty("tk", None, loc); g.rotation_euler = (0, 0, R(rot))
        cyl(1.45, 10, CHROME, (0, 0, 2.4), g, rot=(R(90), 0, 0), verts=18); ball((1.45, 0.5, 1.45), CHROME, (0, -5, 2.4), g); ball((1.45, 0.5, 1.45), CHROME, (0, 5, 2.4), g)
        box((0.3, 9, 0.25), GRAY, (0, 0, 3.9), g)
        for x in (-0.9, 0.9): box((0.14, 0.14, 0.95), GRAY, (x, -3.4, 0.47), g)
        for y in (3.2, 4.3):
            for x in (-1.05, 1.05): cyl(0.48, 0.42, BLACK, (x, y, 0.48), g, rot=(0, R(90), 0), verts=12)
        m = facebits(g, (0, -5.45, 2.45), s=2.0, brow="sad"); return dict(root=g, mouth=m)

    def lawnchair(loc, s=3.2, rot=0):
        g = empty("lc", None, loc); g.scale = (s,) * 3; g.rotation_euler = (0, 0, R(rot))
        for k in range(6): box((1.0, 0.12, 0.03), (LBLUE, WHITE)[k % 2], (0, -0.35 + k * 0.13, 0.42), g)
        for k in range(6): box((1.0, 0.03, 0.12), (LBLUE, WHITE)[k % 2], (0, 0.38 + k * 0.04, 0.5 + k * 0.12), g, rot=(R(-18), 0, 0))
        for x in (-0.5, 0.5): box((0.04, 0.8, 0.04), METAL, (x, 0, 0.4), g); box((0.04, 0.04, 0.42), METAL, (x, -0.38, 0.2), g); box((0.04, 0.04, 0.42), METAL, (x, 0.38, 0.2), g)
        return g

    def hotdog(loc, parent=None, s=1.0, rot=(0, 0, 0)):
        g = empty("hd", parent, loc); g.scale = (s,) * 3; g.rotation_euler = rot
        cyl(0.07, 0.42, HOTDOG, (0, 0, 0), g, rot=(0, R(90), 0), verts=8); box((0.36, 0.16, 0.07), BUN, (0, 0, -0.05), g); box((0.3, 0.02, 0.02), YEL, (0, -0.06, 0.06), g)
        return g

    def grill(loc):
        g = empty("gr", None, loc); cyl(0.05, 1.0, INK, (0, 0, 0.5), g); box((1.3, 0.8, 0.35), INK, (0, 0, 1.15), g); box((1.25, 0.75, 0.03), GRAY, (0, 0, 1.33), g)
        for k in range(4): hotdog((-0.42 + k * 0.28, 0, 1.38), g, rot=(0, 0, R(90)))
        return g

    def park(exp=0.85, pool=True, sign_=True):
        reset((0.5, 0.75, 1.0)); bpy.context.scene.view_settings.exposure = exp; plane((400, 400), GRASS)
        for x, y in ((-14, 18), (12, 20), (-20, 8), (20, 10), (0, 26)): cyl(0.3, 2.2, WOOD, (x, y, 1.1)); ball((3.4, 3.4, 3.4), GREEN, (x, y, 3.6))
        for x in range(-30, 31, 2): box((1.4, 0.12, 1.0), WHITE, (x, 30, 0.5))
        if sign_: sign("SUNSET ACRES\nTRAILER PARK", (-9, 14, 4.0), size=(6, 0.15, 2.2), color=(0.35, 0.2, 0.1), tcol=YEL, tsize=0.7); [cyl(0.12, 3.2, WOOD, (-9 + x, 14, 1.6)) for x in (-2.6, 2.6)]
        if pool: box((8, 5, 0.1), POOL, (10, 6, 0.06)); [box((8.6, 0.3, 0.16), WHITE, (10, 6 + y, 0.08)) for y in (-2.65, 2.65)]; [box((0.3, 5.6, 0.16), WHITE, (10 + x, 6, 0.08)) for x in (-4.15, 4.15)]

    def retired(loc, rot=0, chair=True, num="", col=BEIGE, brow=None):
        """Retired trailer reclining in a giant lawn chair, nose toward -y."""
        g = empty("ret", None, loc); g.rotation_euler = (0, 0, R(rot))
        if chair: lc = lawnchair((0, 0, 0), 3.3); lc.parent = g
        T = trl((0, 0, 0), num, col, fc=True, L=7.0, brow=brow, side=False); t = T["root"]; t.parent = g
        t.location = (0, 0.6, 0.7 if chair else 0); t.rotation_euler = (R(-24) if chair else 0, 0, 0)
        return dict(root=g, trl=t, mouth=T["mouth"])

    def booth(loc):
        g = empty("booth", None, loc); box((2.4, 2.4, 2.8), (0.85, 0.85, 0.8), (0, 0, 1.4), g); box((2.0, 0.08, 1.0), LBLUE, (0, -1.22, 1.9), g); box((2.7, 2.7, 0.25), RED, (0, 0, 2.9), g)
        text("GATE", 0.4, WHITE, (0, -1.38, 2.9), g, extrude=0.02); return g

    def guard(loc, rot=0):
        P = person("guard", shirt=(0.25, 0.35, 0.6), pants=INK, hat="police", belly=True, mustache=False, hair=(0.3, 0.2, 0.1)); P["root"].location = loc; face(P, rot)
        pp = box((0.5, 0.04, 0.66), WHITE, (0, -0.15, -0.05), P["hands"][1]); [box((0.36, 0.05, 0.03), GRAY, (0, -0.18, 0.12 - k * 0.1), P["hands"][1]) for k in range(4)]
        return P

    # ------------------------------------------------------------ shots
    if name == "yard":
        lot()
        sg = sign("DROP YARD", (-6, 4, 3.4), size=(4.6, 0.12, 1.0), color=(0.15, 0.25, 0.55), tsize=0.7); cyl(0.12, 3.0, GRAY, (-7.8, 4, 1.5)); cyl(0.12, 3.0, GRAY, (-4.2, 4, 1.5))
        g = rig((3, -16, 0), 180); K(g, "location", 1, (3, -18, 0)); K(g, "location", f(0.8), (3, -5, 0)); puff((3.6, -15.5, 4.6), 2, n=8, col=(0.35, 0.35, 0.38), size=0.5, gap=8, life=30, rise=1.5)
        caps3("A DROP YARD\nOUTSIDE LAREDO", "HOOK TRAILER\n5317", "4,000 TRAILERS,\nALL THE GODDAMN\nSAME", (WHITE, YEL, RED), cuts=(0.3, 0.6))
        cam_key(c, 1, (-6, -26, 9), (2, 8, 2), lens=26); cam_key(c, N, (-4, -22, 7.5), (2, 9, 2.2), lens=26)

    elif name == "rolls":
        lot(bg=True, skip=((0, 9),)); T = trl((0, 12, 0), "5371", fc=True); t = T["root"]; g = rig((0, -6, 0), 0); bp = f(0.36)
        K(g, "location", 1, (0, -9, 0)); K(g, "location", bp, (0, 4.6, 0)); rl = bp - 2; K(t, "location", rl, (0, 12, 0), "LINEAR"); K(t, "location", N, (0, 24, 0), "LINEAR")
        [K(t, "rotation_euler", fr, (0, R(2 if j % 2 else -2), 0)) for j, fr in enumerate(range(rl, N, 5))]
        sign("ROW 1", (-3.0, 5.5, 3.0), size=(1.6, 0.1, 0.7), color=YEL, tcol=INK, tsize=0.45); cyl(0.08, 2.6, GRAY, (-3.0, 5.5, 1.3))
        caps3("ROW ONE", "IT ROLLS AWAY", "LIKE A SHY-ASS\nDOG AT THE POUND", (YEL, WHITE, RED), cuts=(0.33, 0.62))
        cam_key(c, 1, (1.5, -17, 8.5), (0, 10, 2.5), lens=26); cam_key(c, N, (1.0, -11, 7.5), (0, 16, 2.6), lens=32)

    elif name == "jockey":
        lot(); hole((0, 0)); P = pdog((0, 0, -1.4), 0, 1.1); p = P["root"]; up = f(0.12); K(p, "location", up - 1, (0, 0, -1.4)); K(p, "location", up + 4, (0, 0, 0.15)); K(p, "location", up + 8, (0, 0, 0.0))
        mouth_go(P["mouth"], f(0.42), f(0.95), rate=3); [K(P["head"], "rotation_euler", fr, (0, R(6 if j % 2 else -6), 0)) for j, fr in enumerate(range(f(0.42), N, 10))]
        D = dale((1.5, 2.6, 0), 210); expr(D, f(0.2), eyes="wide"); T = trl((-3, 9, 0), "5371")
        caps3("THE YARD JOCKEY", "A PRAIRIE DOG\nIN A HI-VIS VEST", "OH, THAT ONE\nBITES, BUDDY", (WHITE, HIVIS, YEL), cuts=(0.22, 0.6))
        cam_key(c, 1, (0.4, -4.2, 1.5), (0.2, 1.0, 1.2), lens=28); cam_key(c, N, (0.3, -3.4, 1.3), (0.1, 0.5, 1.05), lens=28)

    elif name == "hides":
        lot(skip=((0, 9), (0, 7), (1, 7), (1, 8))); T = trl((0, 12, 0), "5371", fc=True); t = T["root"]; R_ = trl((-6, 18, 0), "7710", col=WHITE); box((2.0, 0.9, 1.3), GRAY, (-6, 12.6, 3.3))
        text("REEFER", 0.4, (0.2, 0.45, 0.8), (-6, 12.9, 2.0), extrude=0.02)
        s1 = f(0.28); s2 = f(0.5); K(t, "location", s1, (0, 12, 0), "LINEAR"); K(t, "location", s2, (-6, 30, 0)); K(t, "location", f(0.62), (-6, 30, 0)); K(t, "location", f(0.7), (-3.4, 30, 0))
        hop(t, f(0.7), N, h=0.35, rate=4); mouth_go(T["mouth"], f(0.7), N, rate=4)
        g = rig((0, 3, 0), 0); K(g, "location", 1, (0, -2, 0)); K(g, "location", s1, (0, 3, 0)); expr  # Dale's rig backs up again
        caps3("BACKS UP AGAIN", "HIDES BEHIND\nA REEFER, GIGGLING", "THE SNEAKY\nTIN BITCH", (WHITE, LBLUE, RED), cuts=(0.25, 0.66))
        cam_key(c, 1, (6, -12, 6), (-1, 8, 2), lens=26); cam_key(c, f(0.6), (5, -3, 9), (-3, 22, 2.2), lens=26); cam_key(c, N, (0, 14, 4.5), (-4, 28, 2.6), lens=26)

    elif name == "tanker":
        lot(bg=True, y0=18); TK = tanker((0.5, 8, 0)); mouth_go(TK["mouth"], 2, N - 2, rate=3); T1 = trl((-4.2, 10, 0), "2290", fc=True); T2 = trl((5.2, 10, 0), "6614", fc=True)
        mouth_go(T1["mouth"], 3, f(0.4), rate=4); mouth_go(T2["mouth"], 5, f(0.45), rate=4)
        D = dale((-1.4, 0.8, 0), 20); expr(D, 1, eyes="closed"); arms(D, 1, l=(60, -35), r=(60, -35))
        hb = sign("SO SHE TOOK\nTHE HITCH...", (1.5, 1.5, 4.7), size=(2.4, 0.08, 1.0), color=WHITE, tcol=INK, tsize=0.32); appear_at(hb, f(0.45))
        caps3("EVERY TRAILER\nIS TALKING", "A TANKER", "WON'T SHUT THE\nHELL UP ABOUT\nITS DIVORCE", (WHITE, CHROME, RED), cuts=(0.4, 0.55))
        cam_key(c, 1, (-1.0, -9, 4.0), (0.2, 4, 2.4), lens=26); cam_key(c, N, (-0.6, -7.4, 3.8), (0.2, 4, 2.4), lens=26)

    elif name == "dryvan":
        lot(bg=True, y0=18); T = trl((0.6, 8, 0), "ROW 9", col=BEIGE, fc=True); t = T["root"]
        for x, z in ((-0.8, 3.4), (0.9, 1.4), (0.3, 3.0), (-0.9, 1.3)): ball((0.5, 0.1, 0.4), (0.68, 0.62, 0.5), (0.6 + x, 2.96, z))
        for x in (-0.35, 0.35):
            for k in range(3): box((0.05, 0.04, 0.2), BLACK, (0.6 + x + (k - 1) * 0.12, 2.9, 3.05), rot=(0, R((k - 1) * 25), 0))
        mouth_go(T["mouth"], f(0.1), f(0.5), rate=4); hop(t, f(0.42), f(0.52), h=0.15, rate=3)
        hb = bubble("U SINGLE?", (1.9, 2.4, 4.8), col=PINK, w=2.6, h=0.9, ts=0.4); appear_at(hb, f(0.2))
        D = dale((-1.6, 0.4, 0), 30); expr(D, f(0.3), eyes="wide"); K(D["root"], "location", f(0.5), (-1.6, 0.4, 0)); K(D["root"], "location", f(0.65), (-2.4, -0.6, 0)); arms(D, f(0.5), l=(70, 10), r=(70, -10))
        caps3("A DENTED\nDRY VAN", "ARE YOU SINGLE?", "WAY TOO DAMN LONG\nIN THIS YARD", (BEIGE, PINK, WHITE), cuts=(0.2, 0.55))
        cam_key(c, 1, (-1.4, -8.4, 3.6), (0.0, 4, 2.6), lens=26); cam_key(c, N, (-1.6, -7.0, 3.3), (-0.4, 4, 2.4), lens=26)

    elif name == "chase":
        lot(bg=False); [trl((x, 0, 0), "", rot=0) for x in (-3, 0, 3)]
        T = trl((0, 0, 0), "5371", side=False); t = T["root"]; g = rig((0, 0, 0), 0); r = 9.0
        for j, fr in enumerate(range(1, N + 6, 6)):
            a = -0.4 + fr / N * 2.0
            for o, da in ((t, 0.0), (g, -0.7)):
                b = a + da; K(o, "location", fr, (r * math.cos(b), r * 0.8 * math.sin(b), 0), "LINEAR"); K(o, "rotation_euler", fr, (0, 0, b + math.pi), "LINEAR")
        sp = sign("4 MPH", (-6, -8, 1.6), size=(3.2, 0.2, 1.4), color=WHITE, tcol=RED, tsize=0.9); appear_at(sp, f(0.15))
        caps3("THE CHASE", "4 MILES AN HOUR", "SLOWEST, SADDEST\nCHASE IN\nFUCKING HISTORY", (WHITE, YEL, RED), cuts=(0.2, 0.48))
        cam_key(c, 1, (0, -27, 19), (0, 0, 0), lens=26); cam_key(c, N, (0, -25, 17), (0, 0, 0), lens=26)

    elif name == "park":
        # part 1: the back gate (x=0); part 2: the trailer park (x=80)
        lot(bg=False); box((40, 0.3, 2.4), (0.6, 0.6, 0.62), (0, 6, 1.2)); [box((0.15, 0.4, 2.5), GRAY, (x, 6, 1.25)) for x in range(-20, 21, 3)]
        sign("BACK GATE", (0, 6.3, 4.2), size=(4.2, 0.15, 0.9), color=RED, tsize=0.6); arm = empty("arm", None, (-2.2, 4.5, 1.4)); box((4.4, 0.15, 0.18), WHITE, (2.2, 0, 0), arm); [box((0.4, 0.17, 0.2), RED, (0.4 + k * 0.9, 0, 0), arm) for k in range(5)]
        T = trl((0, -2, 0), "5371", side=False, rot=180); t = T["root"]; sw = f(0.3); bz = f(0.12); K(t, "location", 1, (0, -4, 0), "LINEAR"); K(t, "location", sw, (0, 12, 0), "LINEAR")
        K(arm, "rotation_euler", bz, (0, 0, 0)); K(arm, "rotation_euler", bz + 5, (0, R(-80), R(40))); sparks(bz, bz + 14, (0, 4.5, 1.6), n=16, color=WHITE, spread=2.4, size=0.2)
        X = 80; box((80, 80, 0.02), GRASS, (X, 0, 0.01)); [(cyl(0.3, 2.2, WOOD, (X + x, y, 1.1)), ball((3.4,) * 3, GREEN, (X + x, y, 3.6))) for x, y in ((-12, 16), (12, 18), (0, 24))]
        sign("SUNSET ACRES\nTRAILER PARK", (X - 7, 12, 4.4), size=(6, 0.15, 2.2), color=(0.35, 0.2, 0.1), tcol=YEL, tsize=0.7); [cyl(0.12, 3.4, WOOD, (X - 7 + x, 12, 1.7)) for x in (-2.6, 2.6)]
        A = retired((X - 3.6, 5, 0), 10); B = retired((X + 3.6, 6, 0), -12, col=(0.8, 0.85, 0.9)); gr = grill((X + 0.2, 0.5, 0)); puff((X + 0.2, 0.5, 1.6), sw, n=10, col=(0.8, 0.8, 0.8), size=0.35, gap=6, life=30, rise=1.6)
        for o in (A, B): [K(o["root"], "rotation_euler", fr, (0, 0, o["root"].rotation_euler[2] + R(3 if j % 2 else -3))) for j, fr in enumerate(range(sw, N, 18))]
        cg = empty("cig", None, (0, 0, 0)); hotdog((0, 0, 0), cg, s=1.0); cg.parent = A["trl"]; cg.location = (0.6, -3.65, 1.9)
        caps3("BUSTS OUT\nTHE BACK GATE", "AN ACTUAL\nTRAILER PARK", "RETIRED 53-FOOTERS,\nGRILLING HOT DOGS", (RED, YEL, WHITE), cuts=(0.3, 0.6))
        cut(sw, (5, -10, 5), (0, 6, 2), 26, (X + 0.5, -12, 4.2), (X, 4, 2.6), 26); cam_key(c, 1, (7, -14, 6), (0, 4, 2), lens=26); cam_key(c, N, (X + 0.3, -10, 4.0), (X, 4, 2.6), lens=26)

    elif name == "pool":
        park(); P1 = trl((10, 6, -2.2), "", col=(0.95, 0.75, 0.5), fc=True, L=7.0, side=False); P1["root"].rotation_euler = (R(-8), 0, R(-20)); ring = cyl(1.8, 0.5, PINK, (10, 6, 0.1), verts=16)
        box((2.4, 12, 0.04), (0.7, 0.72, 0.75), (-3, 4, 0.02)); [box((1.6, 0.06, 0.05), WHITE, (-3, 4 + y, 0.06)) for y in (-4, 4)]
        pk = cyl(0.25, 0.08, RED, (-3, -1.5, 0.08), verts=12); pk2 = cyl(0.25, 0.08, YEL, (-3, 8.5, 0.08), verts=12); a = f(0.3); K(pk, "location", a, (-3, -1.5, 0.08), "LINEAR"); K(pk, "location", f(0.42), (-3.05, 8.0, 0.08)); K(pk2, "location", f(0.42), (-3, 8.5, 0.08)); K(pk2, "location", f(0.5), (-2.4, 10.0, 0.08))
        V = retired((4, 16, 0), 0, col=(0.85, 0.9, 0.95)); vt = V["trl"]; box((2.7, 1.6, 0.06), VISOR, (0, -4.0, 4.2), vt, rot=(R(10), 0, 0)); box((2.8, 0.1, 0.3), WHITE, (0, -3.55, 4.15), vt)
        caps3("A POOL", "SHUFFLEBOARD", "A GODDAMN\nVISOR", (POOL, WHITE, VISOR), cuts=(0.28, 0.6))
        cam_key(c, 1, (12, -6, 4.0), (10, 6, 1.0), lens=26); cam_key(c, f(0.27), (11, -5, 4.0), (10, 6, 1.0), lens=26, kind="CONSTANT"); cam_key(c, f(0.28), (-2, -6, 3.4), (-3, 4, 0.2), lens=26); cam_key(c, f(0.58), (-2, -5, 3.4), (-3, 5, 0.3), lens=26, kind="CONSTANT")
        cam_key(c, f(0.59), (4.5, 1, 3.6), (4, 14, 3.0), lens=26); cam_key(c, N, (4.3, 3, 3.6), (4, 14, 3.1), lens=26)

    elif name == "fresno":
        park(pool=False); T = trl((0, 6, 0), "5371", fc=True, brow="angry", side=False); t = T["root"]; mouth_go(T["mouth"], 3, f(0.96), rate=4); [K(t, "rotation_euler", fr, (0, R(2 if j % 2 else -2), 0)) for j, fr in enumerate(range(1, N, 8))]
        fs = sign("FRESNO", (4.2, 1.2, 2.2), size=(2.4, 0.12, 0.8), color=GREEN, tsize=0.55); cyl(0.08, 1.8, GRAY, (4.2, 1.2, 0.9))
        ht = empty("heart", None, (-1.6, 1.6, 1.0)); appear_at(ht, f(0.36))
        for s_ in (-1, 1): hh = empty("hh", ht, (0, 0, 0)); ball((0.45, 0.25, 0.45), RED, (s_ * 0.3, 0, 0.2), hh); cone(0.45, 0, 0.7, RED, (s_ * 0.18, 0, -0.3), hh, rot=(R(180), 0, 0), verts=4); K(hh, "location", f(0.5), (0, 0, 0)); K(hh, "location", f(0.6), (s_ * 0.5, 0, -0.2)); K(hh, "rotation_euler", f(0.6), (0, R(s_ * 25), 0))
        caps3("NOT GOING\nTO FRESNO", "WHERE TRAILERS GET\nTHEIR HEARTS BROKEN", "YOU COLD-BLOODED\nJACKASS", (WHITE, PINK, RED), cuts=(0.33, 0.66))
        cam_key(c, 1, (0.5, -6.0, 3.0), (0, 1.0, 2.5), lens=26); cam_key(c, N, (0.3, -4.6, 2.9), (0, 1.0, 2.45), lens=26)

    elif name == "towels":
        park(pool=False); T = trl((1.6, 8, 0), "5371", fc=True, brow="sad", side=False); D = dale((-0.6, 1.2, 0), 30); talk(D, 2, f(0.8)); kk = f(0.84)
        roll = empty("roll", D["hands"][1], (0, -0.2, -0.1)); cyl(0.2, 0.55, WHITE, (0, 0, 0), roll, verts=12); cyl(0.07, 0.57, (0.6, 0.45, 0.3), (0, 0, 0), roll, verts=8)
        [arms(D, fr, l=(20 if j % 2 else 50, 10), r=(80 if j % 2 else 105, -10)) for j, fr in enumerate(range(2, kk - 4, 9))]
        K(D["legs"][1], "rotation_euler", kk - 3, (0, 0, 0)); K(D["legs"][1], "rotation_euler", kk, (R(-60), 0, 0)); K(D["legs"][1], "rotation_euler", kk + 6, (0, 0, 0)); K(T["root"], "location", kk, (1.6, 8, 0)); K(T["root"], "location", kk + 2, (1.6, 8, 0.15)); K(T["root"], "location", kk + 5, (1.6, 8, 0))
        caps3("IT'S PAPER TOWELS.\nTWO DAYS.", "HOME BY FRIDAY", "YOU OVERDRAMATIC\nTIN CAN", (WHITE, YEL, RED), cuts=(0.36, 0.6))
        cam_key(c, 1, (-2.4, -4.6, 3.0), (0.4, 3, 2.2), lens=26); cam_key(c, N, (-2.0, -3.8, 2.9), (0.2, 3, 2.2), lens=26)

    elif name == "shed":
        park(pool=False); O = trl((0, 0, 0), "", col=RUST, fc=True, L=6.0, brow="sad", side=False); o = O["root"]; [box((0.5, 0.4, 0.4), GRAY, (x, y, 0.2), o) for x in (-1, 1) for y in (-2, 2)]
        for k in range(6): box((0.5, 0.05, 0.4), (0.4, 0.2, 0.1), (random.Random(k).uniform(-1, 1), -3.05, random.Random(k + 9).uniform(1.2, 3.8)), o)
        dr = empty("door", o, (1.3, 3.0, 0.9)); box((1.3, 0.08, 3.2), RUST, (-0.65, 0, 1.6), dr); dr.rotation_euler = (0, 0, R(100)); mw = mower((0.3, 3.9, 0), 160); mw.parent = o
        K(o, "location", 1, (5, 6, 0), "LINEAR"); K(o, "location", f(0.16), (1.2, 5, 0)); [K(o, "rotation_euler", fr, (0, R(3 if j % 2 else -3), 0)) for j, fr in enumerate(range(1, f(0.16), 4))]
        mouth_go(O["mouth"], f(0.18), f(0.95), rate=4); T = trl((-4.0, 9, 0), "5371", fc=True, side=False); D = dale((-1.6, 0.5, 0), 60); expr(D, f(0.6), eyes="wide")
        ar = sign("SHED", (3.6, 3.4, 4.6), size=(1.6, 0.1, 0.7), color=YEL, tcol=INK, tsize=0.45); appear_at(ar, f(0.6))
        caps3("KID, GO.", "I'M A SHED NOW", "I HOLD A FUCKING\nLAWNMOWER", (WHITE, RUST, RED), cuts=(0.3, 0.72))
        cam_key(c, 1, (0.6, -9, 3.6), (0.4, 3, 2.2), lens=26); cam_key(c, f(0.7), (1.0, -7.6, 3.4), (0.6, 3, 2.2), lens=26, kind="CONSTANT"); cam_key(c, f(0.71), (4.8, 14.5, 2.8), (1.4, 8.2, 1.4), lens=26); cam_key(c, N, (4.4, 13.5, 2.7), (1.4, 8.2, 1.4), lens=26)

    elif name == "click":
        park(pool=False, sign_=False); g = rig((0, -4, 0), 0); T = trl((0, 14, 0), "5371", side=True); t = T["root"]; thk = f(0.12); lk = f(0.34)
        K(t, "location", thk, (0, 14, 0)); K(t, "location", lk, (0, 3.6, 0)); K(t, "location", lk + 2, (0, 3.5, 0.08)); K(t, "location", lk + 5, (0, 3.6, 0)); sparks(lk, lk + 12, (0, -2.6, 1.6), n=18, color=YEL, spread=2.0, size=0.15)
        ck = text("CLICK.", 1.4, WHITE, (-6.2, -9.0, 5.0), extrude=0.08); appear_at(ck, lk); lkd = text("LOCKED.", 1.4, YEL, (-6.0, -9.0, 3.9), extrude=0.08); appear_at(lkd, f(0.55))
        D = dale((-3.0, -6.4, 0), 20); arms(D, f(0.6), l=(160, 20), r=(160, -20)); expr(D, f(0.6), eyes="wide", mouth="open")
        caps3("ONE SECOND", "BACKS RIGHT UP\nUNDER HIS FIFTH WHEEL", None, (WHITE, YEL, None), cuts=(0.24, 0.95))
        cam_key(c, 1, (-11, -14, 5), (0, 0, 2), lens=26); cam_key(c, N, (-9, -12, 4.6), (0, -1, 2.2), lens=26)

    elif name == "crying":
        park(pool=False, sign_=False); D = dale((-1.4, 0.4, 0), 15, tears=False); expr(D, 1, eyes="closed", mouth="open"); drips(D["neck"], [(-0.18, -0.42, 0.36), (0.18, -0.42, 0.36)], 1, N, fall=0.9, size=0.08)
        P = pdog((0.9, -0.6, 0), -15, 1.0); drips(P["head"], [(-0.13, -0.22, 0.05), (0.13, -0.22, 0.05)], f(0.3), N, fall=0.6, size=0.05); expr  # noqa
        O = trl((3.4, 6, 0), "", col=RUST, fc=True, L=6.0, brow="sad", side=False); [box((0.5, 0.4, 0.4), GRAY, (3.4 + x, 6 + y, 0.2)) for x in (-1, 1) for y in (-2, 2)]
        drips(O["root"], [(-0.6, -1, 0.85), (0.5, 1.5, 0.85), (0.1, 0.2, 0.85)], f(0.62), N, fall=0.8, col=(0.45, 0.35, 0.2), size=0.12)
        hp = sign("JUST LEAKING", (5.6, 2.6, 4.9), size=(2.6, 0.1, 0.7), color=WHITE, tcol=(0.45, 0.35, 0.2), tsize=0.36); appear_at(hp, f(0.7))
        caps3("DALE'S CRYING", "THE PRAIRIE DOG'S\nCRYING", "THE SHED'S\nJUST LEAKING", (LBLUE, PDL, (0.75, 0.55, 0.35)), cuts=(0.28, 0.6))
        cam_key(c, 1, (-0.6, -5.0, 2.4), (-0.4, 0, 1.8), lens=26); cam_key(c, f(0.58), (-0.2, -6.2, 2.6), (0.2, 1, 1.8), lens=26, kind="CONSTANT"); cam_key(c, f(0.59), (1.0, -5.0, 3.0), (2.6, 4, 2.2), lens=26); cam_key(c, N, (1.4, -4.2, 2.9), (2.8, 4, 2.0), lens=26)

    elif name == "gate":
        lot(bg=True, y0=26); bo = booth((-3.2, 2, 0)); G = guard((-3.2, 0.2, 0), 30); g = rig((3.0, -3, 0), 0, trailer=True, label="5371"); talk(G, f(0.15), f(0.95)); arms(G, 1, l=(5, 10), r=(80, -10))
        aw = empty("aw", None, (6.2, 3.2, 5.6)); box((0.18, 0.18, 1.2), YEL, (0, 0, 0.6), aw); cone(0.35, 0, 0.5, YEL, (0, 0, -0.2), aw, rot=(R(180), 0, 0), verts=4); appear_at(aw, f(0.72)); [K(aw, "location", fr, (6.2, 3.2, 5.6 + (0.3 if j % 2 else 0))) for j, fr in enumerate(range(f(0.74), N, 5))]
        caps3("YOUR BILL\nSAYS 5317", "GENIUS", "THAT'S 5371.", (WHITE, YEL, RED), cuts=(0.55, 0.7))
        cam_key(c, 1, (-6.4, -6.8, 3.2), (-1.0, 1.5, 2.4), lens=26); cam_key(c, f(0.7), (-5.6, -6.0, 3.2), (-1.2, 1.5, 2.4), lens=26, kind="CONSTANT"); cam_key(c, f(0.71), (12.5, -3.0, 4.6), (4.0, 4.5, 3.6), lens=26); cam_key(c, N, (11.8, -2.4, 4.6), (4.0, 4.5, 3.6), lens=26)

    elif name == "wrong":
        lot(bg=True, y0=22); T = trl((0, 6, 0), "5371", fc=True, brow="angry", side=False); t = T["root"]; hop(t, f(0.4), N, h=0.25, rate=4); mouth_go(T["mouth"], f(0.4), N, rate=3)
        sh = empty("sh", t, (0, -5.08, 2.98)); box((1.7, 0.05, 0.5), BLACK, (0, 0, 0), sh); appear_at(sh, f(0.4))
        D = dale((-2.4, -0.2, 0), 35); arms(D, f(0.2), l=(5, 5), r=(5, 5)); arms(D, f(0.3), l=(5, 5), r=(150, -55)); expr(D, f(0.3), eyes="closed")
        cl = sign("6 HOURS", (1.2, -1.0, 4.3), size=(1.6, 0.1, 0.6), color=WHITE, tcol=RED, tsize=0.38); appear_at(cl, f(0.05))
        caps3("SIX HOURS", "THE WRONG\nTRAILER", "5371 KNEW IT THE\nWHOLE DAMN TIME", (WHITE, YEL, RED), cuts=(0.24, 0.48))
        cam_key(c, 1, (-0.6, -7.4, 3.0), (0, 1.5, 2.6), lens=26); cam_key(c, N, (-0.4, -5.8, 3.0), (0, 1.5, 2.6), lens=26)

    elif name == "back":
        park(pool=False); T = trl((1.4, 7, 0), "5371", fc=True, side=False); grill((4.4, 1.2, 0)); D = dale((-0.9, 1.0, 0), 30); hd_ = hotdog((0, -0.15, -0.05), D["hands"][1], s=1.6, rot=(0, 0, R(90))); gv = f(0.3)
        arms(D, 1, l=(5, 5), r=(30, 0)); arms(D, gv - 6, l=(5, 5), r=(30, 0)); arms(D, gv, l=(5, 5), r=(95, -30)); hide_from(hd_, gv + 4); mouth_go(T["mouth"], gv + 2, gv + 16, rate=3); hop(T["root"], gv + 4, gv + 30, h=0.12, rate=5)
        X = 80; box((80, 80, 0.02), DIRT, (X, 0, 0.01)); [box((0.25, 8, 0.02), YEL, (X, y, 0.03)) for y in range(-60, 80, 14)]; g = rig((X, 0, 0), 180); dv = f(0.62); K(g, "location", dv, (X, -2, 0), "LINEAR"); K(g, "location", N, (X, 18, 0), "LINEAR")
        sign("DROP YARD", (X, 28, 4.4), size=(5, 0.15, 1.1), color=(0.15, 0.25, 0.55), tsize=0.75); puff((X + 0.6, -1.5, 4.6), dv, n=8, col=(0.35, 0.35, 0.38), size=0.5, gap=6, life=30)
        caps3("UNHOOKS IT", "HANDS IT A HOT DOG", "BACK ACROSS TOWN\nTO THE DROP YARD", (WHITE, YEL, (0.6, 0.8, 1.0)), cuts=(0.22, 0.6))
        cut(dv, (-2.2, -4.0, 2.9), (0.6, 3, 2.1), 26, (X - 4, -12, 4.5), (X, 10, 2.2), 26); cam_key(c, 1, (-2.6, -4.6, 3.0), (0.6, 3, 2.1), lens=26); cam_key(c, N, (X - 3, -9, 4.4), (X, 14, 2.2), lens=26)

    h.finalize_caps()
    bpy.context.scene.frame_set(1)
    return N


if __name__ == "__main__":
    k = int(sys.argv[1]); N = int(sys.argv[2]); out = sys.argv[3]
    build(SHOTS[k][1], N)
    from kit import render_frames
    render_frames(out, N)
