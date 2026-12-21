"""Episode 60: The Bouquet (random pick 2026-12-17-E)."""
import sys, random, math
sys.path.insert(0, "/home/claude/deadhead-dale/studio")

S = [l for l in '''Dale's at his cousin's wedding reception in Rapid City, and the bride is about to throw the goddamn bouquet.
Dale is not in the crowd. Dale is at the chocolate fountain with a pretzel, minding his own fucking business.
The bride throws it, and the bouquet sails past forty bridesmaids, turns left in midair, and smacks Dale in the back of the head.
It's a bunch of lilies with a cigarette, and it says, you're next, big boy.
Dale says, I'm not marrying anybody, you pushy-ass salad.
Then the wedding cake rolls over on its little cart and gets down on one knee, which takes a while, because it's five tiers and has no fucking knees.
Dale says no, and the cake cries buttercream all over the dance floor, and the bridesmaids look at Dale like he's a real piece of shit.
Then a folding chair proposes. Then the DJ booth proposes, in the middle of a song, which is a shitty time to propose.
Gary leans over and says, Dale, the DJ booth's got a steady job, and Dale tells him to shut his dumb mouth.
The bouquet drags him out to the parking lot, and every single thing Dale ever said no to is waiting there in a line.
A timeshare in Branson. A free kitten. The extended warranty. A guy from 2003 who wanted to show him a rash.
The extended warranty says, we've been trying to reach you, Dale, and its voice cracks, and honestly, it's sad as hell.
So Dale walks back inside, takes the chocolate fountain by the hand, and says, goddamn it, fine. I do.
Gary's the best man. The cake sits in the back row with its arms crossed and won't clap for shit.
The first dance is slow, and the fountain gets chocolate all over his good shirt, and it's the happiest Dale's been in his whole damn life.
Then the DJ says, all the single ladies, get your asses out here, and somebody hands Dale the lilies.
So Dale's the bride now. He turns his back on the whole room, cocks his arm, and the bouquet lights a fresh cigarette.'''.split("\n")]

SHOTS = list(enumerate(['bride', 'fountain', 'throw', 'lily', 'salad', 'cake', 'no', 'chair', 'gary', 'lot', 'line', 'warranty', 'ido',
                        'vows', 'dance', 'ladies', 'nowbride']))

SFX = {"bride": [(0.02, "gallery", 0.5), (0.75, "crowd", 0.4)],
       "fountain": [(0.03, "chocofountain", 0.8), (0.55, "chomp", 0.5)],
       "throw": [(0.04, "bouquetsmack", 0.6), (0.3, "gasp", 0.4), (0.8, "punch", 1.0)],
       "lily": [(0.05, "lighter", 0.9)],
       "salad": [(0.85, "rimshot", 0.4)],
       "cake": [(0.02, "cakekneel", 1.0), (0.6, "boing", 0.4)],
       "no": [(0.04, "buzz", 0.4), (0.2, "sob", 0.6), (0.42, "splat", 0.6), (0.8, "growl", 0.4)],
       "chair": [(0.04, "chairfold", 0.7), (0.4, "scratch", 0.8)],
       "gary": [(0.85, "handslap", 0.5)],
       "lot": [(0.05, "exitdoor", 0.6), (0.5, "countcrickets", 0.0), (0.6, "westwind", 0.5)],
       "line": [(0.02, "keyjingle", 0.4), (0.22, "kitten", 0.9), (0.45, "ring", 0.4), (0.85, "gasp", 0.4)],
       "warranty": [(0.02, "ring", 0.4), (0.5, "tinysobs", 0.5)],
       "ido": [(0.05, "steps", 0.5), (0.45, "chocofountain", 0.4), (0.8, "choir", 0.5)],
       "vows": [(0.05, "churchbell", 0.5), (0.5, "applause", 0.4), (0.85, "trombone", 0.3)],
       "dance": [(0.05, "organ", 0.6), (0.4, "splat", 0.5), (0.7, "choir", 0.3)],
       "ladies": [(0.03, "scratch", 0.4), (0.3, "hooves", 0.6)],
       "nowbride": [(0.05, "tada", 0.4), (0.45, "drumline", 0.3), (0.8, "lighter", 1.0)]}
SFX = {k: [x for x in v if x[2] > 0] for k, v in SFX.items()}

INK = (0.08, 0.08, 0.1); GOLD = (0.95, 0.75, 0.15); RED = (0.85, 0.12, 0.1); YEL = (0.98, 0.8, 0.1); GREEN = (0.2, 0.55, 0.25); LBLUE = (0.5, 0.75, 1.0)
WALL = (0.42, 0.3, 0.42); FLOOR1 = (0.5, 0.33, 0.2); FLOOR2 = (0.44, 0.28, 0.17); TILE1 = (0.88, 0.84, 0.8); TILE2 = (0.25, 0.2, 0.28); CLOTH = (0.96, 0.95, 0.92); CREAM = (1.0, 0.95, 0.85)
METAL = (0.72, 0.74, 0.78); CHOC = (0.3, 0.14, 0.06); CHOCL = (0.42, 0.21, 0.1); MAUVE = (0.95, 0.55, 0.68); LILY = (1.0, 0.97, 0.97); PRETZ = (0.6, 0.33, 0.12)
GARYSH = (0.35, 0.5, 0.3); NIGHT = (0.05, 0.07, 0.16); ASPH = (0.2, 0.2, 0.23); PURP = (0.45, 0.2, 0.75); CYAN = (0.1, 0.8, 0.85); PAPER = (0.95, 0.92, 0.82); GRAY = (0.45, 0.45, 0.48)


def build(name, N):
    import bpy
    from mathutils import Vector
    from common import tools
    from kit import (reset, person, cam_key, arms, walk, expr, talk, face, hide_from, K, box, ball, cyl, cone, plane, text, empty, mat,
                     R, WHITE, BLACK, SKIN, BROWN, MOUTH, PLAID, sign, confetti, car)
    h = tools(N); f = h.f; appear_at = h.appear_at; caps3 = h.caps3; cut = h.cut; mouth_go = h.mouth_go
    facebits = h.facebits; hop = h.hop; puff = h.puff; sparks = h.sparks; bubble = h.bubble; drips = h.drips; c = None

    def bar(p, q, r, col, parent=None, verts=6):
        p, q = Vector(p), Vector(q); o = cyl(r, (q - p).length, col, (p + q) / 2, parent, verts=verts); o.rotation_euler = (q - p).to_track_quat("Z", "Y").to_euler(); return o

    # ------------------------------------------------------------ set: hall. dance floor at origin, back wall y=6.5, DJ corner x=-5, dessert table x=4.5
    def hall(exp=0.95, dj=True):
        reset((0.1, 0.06, 0.12)); bpy.context.scene.view_settings.exposure = exp
        for x in range(-11, 12): box((1, 18, 0.1), FLOOR1 if x % 2 else FLOOR2, (x, 0, -0.06))
        for x in range(-3, 4):
            for y in range(-3, 4): box((1, 1, 0.02), TILE1 if (x + y) % 2 else TILE2, (x, y, 0.0))
        box((24, 0.3, 7), WALL, (0, 6.5, 3.5)); box((24, 0.32, 1.1), CREAM, (0, 6.45, 0.55)); [box((0.3, 18, 7), WALL, (x, 0, 3.5)) for x in (-11, 11)]
        for k in range(8): x = -9 + k * 2.6; ball((1.5, 0.3, 0.9), CREAM, (x, 6.2, 5.6)); ball((0.22,) * 3, YEL, (x + 1.3, 6.1, 5.9))
        for k in range(26): ball((0.12,) * 3, (1, 0.9, 0.5), (-9 + k * 0.72, 5.9, 4.9 - 0.35 * abs(math.sin(k * 0.6))))
        sign("JUST MARRIED", (0, 6.25, 3.2), size=(3.6, 0.08, 0.65), color=CREAM, tcol=MAUVE, tsize=0.46)
        for x, y in ((-7.5, 3.8), (7.8, 4.2), (-7.5, -2.5)):
            cyl(0.9, 1.0, CLOTH, (x, y, 0.5), verts=14); ball((0.4, 0.4, 0.5), MAUVE, (x, y, 1.3)); cyl(0.12, 0.3, LBLUE, (x, y, 1.1))

    def lily(parent, loc, rot, s=1.0):
        g = empty("lil", parent, loc); g.scale = (s,) * 3; g.rotation_euler = rot
        for k in range(5): a = k * 1.2566; o = cone(0.09, 0.0, 0.3, LILY, (0.1 * math.cos(a), 0.1 * math.sin(a), 0.12), g, verts=4); o.rotation_euler = (R(-38) * -math.sin(a), R(38) * math.cos(a), 0)
        cyl(0.03, 0.16, YEL, (0, 0, 0.12), g, verts=5); return g

    def bouquet(loc, parent=None, s=1.0, cig=True, rot=0):
        g = empty("bq", parent, loc); g.scale = (s,) * 3; g.rotation_euler = (0, 0, R(rot))
        cone(0.1, 0.36, 0.75, GREEN, (0, 0, 0.0), g, verts=9); cyl(0.13, 0.12, MAUVE, (0, 0, -0.22), g, verts=9)
        [cone(0.07, 0, 0.3, MAUVE, (x * 0.14, -0.1, -0.22), g, rot=(0, R(90 * x), 0), verts=4) for x in (-1, 1)]
        ball((0.78, 0.66, 0.5), (0.25, 0.62, 0.3), (0, 0, 0.42), g)
        for x, y, z, rx, ry in ((0, 0.05, 0.62, 0, 0), (-0.27, 0, 0.55, 0, -35), (0.27, 0, 0.55, 0, 35), (-0.14, 0.22, 0.6, -25, -15), (0.15, 0.22, 0.6, -25, 15), (-0.4, 0.05, 0.38, 0, -65), (0.4, 0.05, 0.38, 0, 65)):
            lily(g, (x, y, z), (R(rx), R(ry), 0), 1.1)
        m = facebits(g, (0, -0.36, 0.36), s=0.62, brow="angry")
        if cig:
            cg = empty("cig", g, (0.09, -0.42, 0.2)); cg.rotation_euler = (R(80), 0, R(25)); cyl(0.022, 0.24, WHITE, (0, 0, 0.12), cg, verts=6); ball((0.055,) * 3, (1.0, 0.35, 0.05), (0, 0, 0.25), cg)
            g["cig"] = 1
        return g, m

    def smoke(loc, f0, n=8, gap=6): puff(loc, f0, n=n, col=(0.8, 0.8, 0.84), size=0.13, rise=0.9, gap=gap, life=26)

    def fountain(loc, parent=None, s=1.0, arms_=False, table=True):
        g = empty("fnt", parent, loc); g.scale = (s,) * 3; P = dict(root=g)
        cyl(0.42, 0.3, METAL, (0, 0, 0.15), g, verts=16)
        for r, z in ((0.62, 0.36), (0.42, 0.78), (0.26, 1.12)): cyl(r, 0.08, CHOC, (0, 0, z), g, verts=16)
        for r0, r1, z, d in ((0.6, 0.42, 0.57, 0.34), (0.4, 0.26, 0.95, 0.28)): cone(r0, r1, d, CHOCL, (0, 0, z), g, verts=14)
        cyl(0.1, 0.35, CHOC, (0, 0, 1.3), g, verts=10); ball((0.3, 0.3, 0.2), CHOC, (0, 0, 1.46), g)
        P["mouth"] = facebits(g, (0, -0.6, 0.72), s=0.75)
        for x in (-1, 1): [bar((x * 0.22 + dx, -0.63, 0.86), (x * 0.24 + dx * 1.8, -0.66, 0.96), 0.012, BLACK, g) for dx in (-0.05, 0.02, 0.09)]
        for k in range(8):
            a = k * 0.785; d = ball((0.1, 0.1, 0.18), CHOC, (0.6 * math.cos(a), 0.6 * math.sin(a), 0.6), g)
            for fr in range(1 + k % 3 * 4, N, 14): K(d, "location", fr, (0.5 * math.cos(a), 0.5 * math.sin(a), 0.72), "LINEAR"); K(d, "location", fr + 13, (0.62 * math.cos(a), 0.62 * math.sin(a), 0.34), "LINEAR")
        P["arms"] = []
        if arms_:
            for x in (-1, 1): sp = empty("fa", g, (x * 0.5, -0.05, 0.75)); bar((0, 0, 0), (x * 0.6, -0.15, 0.1), 0.06, CHOCL, sp); ball((0.2,) * 3, CHOC, (x * 0.62, -0.15, 0.1), sp); P["arms"].append(sp)
        return P

    def weddingcake(loc, rot=0, s=1.0, arms_=True, crossed=False, brow=None):
        g = empty("wc", None, loc); g.scale = (s,) * 3; g.rotation_euler = (0, 0, R(rot)); W = dict(root=g)
        ct = empty("cart", g, (0, 0, 0)); box((1.7, 1.3, 0.08), METAL, (0, 0, 0.42), ct); box((1.5, 1.1, 0.05), METAL, (0, 0, 0.2), ct); [cyl(0.12, 0.08, BLACK, (x, y, 0.12), ct, rot=(0, R(90), 0)) for x in (-0.7, 0.7) for y in (-0.5, 0.5)]
        b = empty("cb", g, (0, 0, 0.46)); W["body"] = b; W["tiers"] = []
        z = 0
        for k, r in enumerate((0.72, 0.6, 0.48, 0.36, 0.24)):
            t = empty("tier", b, (0, 0, z)); cyl(r, 0.44, WHITE, (0, 0, 0.22), t, verts=18); cyl(r + 0.03, 0.07, MAUVE, (0, 0, 0.05), t, verts=18)
            for j in range(9): a = j * 0.698; ball((0.12, 0.12, 0.1), CREAM, (r * math.cos(a), r * math.sin(a), 0.43), t)
            W["tiers"].append(t); z += 0.44
        for x, col in ((-0.08, INK), (0.08, WHITE)): cyl(0.05, 0.22, col, (x, 0, 0.55), W["tiers"][4], verts=6); ball((0.09,) * 3, SKIN, (x, 0, 0.7), W["tiers"][4])
        W["mouth"] = facebits(W["tiers"][2], (0, -0.5, 0.18), s=0.85, brow=brow)
        W["arms"] = []
        if arms_:
            for x in (-1, 1):
                sp = empty("ca", W["tiers"][1], (x * 0.58, -0.1, 0.25)); W["arms"].append(sp)
                if crossed: bar((0, 0, 0), (x * 0.12, -0.5, -0.05), 0.06, CREAM, sp); bar((x * 0.12, -0.5, -0.05), (-x * 0.7, -0.62, 0.05 * x), 0.06, CREAM, sp); ball((0.17,) * 3, CREAM, (-x * 0.7, -0.62, 0.05 * x), sp)
                else: bar((0, 0, 0), (x * 0.25, -0.55, 0.0), 0.06, CREAM, sp); ball((0.17,) * 3, CREAM, (x * 0.25, -0.55, 0.0), sp)
        return W

    def ringbox(loc, parent=None, s=1.0):
        g = empty("rb", parent, loc); g.scale = (s,) * 3; box((0.34, 0.3, 0.16), (0.12, 0.15, 0.45), (0, 0, 0), g); l = box((0.34, 0.06, 0.3), (0.12, 0.15, 0.45), (0, 0.16, 0.2), g); cyl(0.09, 0.03, GOLD, (0, -0.02, 0.17), g, rot=(R(90), 0, 0), verts=10); ball((0.12,) * 3, LBLUE, (0, -0.02, 0.3), g); return g

    def dale(loc, rot=0, bow=True, veil=False):
        D = person("dale"); D["root"].location = loc; face(D, rot)
        if bow: [cone(0.11, 0.02, 0.18, INK, (x * 0.09, -0.36, 0.78), D["torso"], rot=(0, R(-90 * x), 0), verts=4) for x in (-1, 1)]
        if veil: mkveil(D["neck"], 0.95)
        return D

    def mkveil(neck, z=0.8, panel=True):
        g = empty("veil", neck, (0, 0, 0)); panel and (box((0.95, 0.06, 1.5), (0.97, 0.97, 1.0), (0, 0.48, z - 0.65), g), box((0.95, 0.7, 0.06), (0.97, 0.97, 1.0), (0, 0.15, z + 0.02), g))
        for k in range(5): ball((0.14,) * 3, (LILY, MAUVE)[k % 2], (-0.36 + k * 0.18, -0.2, z + 0.06), g)
        return g

    def skirt(P, col): cone(0.85, 0.42, 1.0, col, (0, 0, -0.42), P["hips"], verts=12)

    def bride(loc, rot=0):
        B = person("bride", shirt=WHITE, pants=WHITE, hat=None, belly=False, mustache=False, hair=(0.55, 0.3, 0.12)); skirt(B, WHITE); mkveil(B["neck"], 0.86)
        box((0.12, 0.05, 0.03), RED, (0, -0.42, 0.14), B["neck"]); B["root"].location = loc; face(B, rot); return B

    def maid(loc, seed=0, rot=0):
        rnd = random.Random(seed); P = person("m%d" % seed, shirt=MAUVE, pants=MAUVE, skin=rnd.choice([SKIN, (0.75, 0.5, 0.35), (0.55, 0.36, 0.24), (0.95, 0.75, 0.6)]), hat=None, belly=False, mustache=False,
                                              hair=rnd.choice([(0.2, 0.12, 0.05), (0.9, 0.75, 0.3), (0.05, 0.05, 0.05), (0.7, 0.2, 0.1)])); skirt(P, MAUVE)
        box((0.8, 0.2, 0.7), P_hair(P), (0, 0.32, 0.42), P["neck"]); P["root"].location = loc; face(P, rot); return P

    def P_hair(P):
        return tuple(P["neck"].children[-2].data.materials[0].diffuse_color)[:3] if False else random.Random(P["root"].name).choice([(0.2, 0.12, 0.05), (0.85, 0.7, 0.3), (0.08, 0.06, 0.05), (0.6, 0.2, 0.1)])

    def gary(loc, rot=0, tux=False):
        G = person("gary", shirt=INK if tux else GARYSH, pants=(0.4, 0.35, 0.3), hat=None, belly=False, mustache=False, hair=(0.6, 0.6, 0.6), tie=MAUVE if tux else None)
        box((0.5, 0.05, 0.05), BLACK, (0, -0.43, 0.5), G["neck"])
        for x in (-0.15, 0.15): box((0.26, 0.05, 0.03), BLACK, (x, -0.43, 0.31), G["neck"]); [box((0.03, 0.05, 0.2), BLACK, (x + dx, -0.43, 0.41), G["neck"]) for dx in (-0.12, 0.12)]
        G["root"].location = loc; face(G, rot); return G

    def pretzel(hand):
        g = empty("prz", hand, (0, -0.12, -0.02)); [bpy.ops.mesh.primitive_torus_add(major_radius=0.12, minor_radius=0.045, major_segments=10, minor_segments=5) and fin(bpy.context.object, g, x) for x in (-0.1, 0.1)]; return g

    def fin(o, g, x): o.parent = g; o.location = (x, 0, 0); o.rotation_euler = (R(90), 0, 0); o.data.materials.append(mat(PRETZ))

    def dessert(loc, fnt=True):
        g = empty("dt", None, loc); box((3.0, 1.3, 1.0), CLOTH, (0, 0, 0.5), g); box((3.1, 1.4, 0.05), WHITE, (0, 0, 1.0), g)
        for x in (-1.1, 1.1): cyl(0.3, 0.05, METAL, (x, 0, 1.05), g, verts=12); [ball((0.16, 0.16, 0.18), RED if k % 2 else MAUVE, (x + 0.13 * math.cos(k * 1.5), 0.13 * math.sin(k * 1.5), 1.14), g) for k in range(4)]
        return fountain((0, 0, 1.02), g, 0.9) if fnt else None

    def djbooth(loc, rot=0):
        g = empty("dj", None, loc); g.rotation_euler = (0, 0, R(rot)); box((2.2, 0.9, 1.3), INK, (0, 0, 0.65), g); box((2.3, 1.0, 0.08), PURP, (0, 0, 1.32), g)
        for x in (-0.6, 0.6): cyl(0.33, 0.06, GRAY, (x, 0, 1.39), g, verts=16); cyl(0.1, 0.07, RED, (x, 0, 1.4), g, verts=10)
        sp = [box((0.7, 0.7, 1.9), (0.13, 0.13, 0.15), (x * 1.6, 0.1, 0.95), g) for x in (-1, 1)]; [cyl(0.25, 0.05, GRAY, (x * 1.6, -0.27, z), g, rot=(R(90), 0, 0), verts=14) for x in (-1, 1) for z in (0.6, 1.3)]
        m = facebits(g, (0, -0.48, 0.85), s=1.2); return g, m

    def foldchair(loc, rot=0):
        g = empty("fc", None, loc); g.rotation_euler = (0, 0, R(rot)); BG = (0.75, 0.7, 0.6)
        b = empty("fcb", g, (0, 0, 0)); box((0.8, 0.8, 0.07), BG, (0, 0, 0.75), b); box((0.8, 0.07, 0.6), BG, (0, 0.38, 1.45), b); L = [bar((x, 0.38, 1.7), (x, -0.4, 0), 0.035, GRAY, b) for x in (-0.38, 0.38)]; [bar((x, -0.3, 0.75), (x, 0.45, 0), 0.035, GRAY, b) for x in (-0.34, 0.34)]
        m = facebits(b, (0, 0.33, 1.48), s=0.85); return g, m, b

    def cam(a, b=None, l=28, la=None):
        """a, b: (loc, target) at the start and end of the shot."""
        cam_key(c, 1, a[0], a[1], lens=la or l); b and cam_key(c, N, b[0], b[1], lens=l)

    # ------------------------------------------------------------ shots
    if name == "bride":
        hall(); B = bride((0, -1.6, 0)); bq, bm = bouquet((0, -0.12, 0.05), B["hands"][1], 0.95); bq.rotation_euler = (R(125), 0, 0)
        for k in range(10): M = maid((-3.2 + (k % 5) * 1.6 + 0.4 * (k // 5), 1.6 + 1.5 * (k // 5), 0), k); [arms(M, fr, l=(150 if (j + k) % 2 else 115, 15), r=(115 if (j + k) % 2 else 150, 15)) for j, fr in enumerate(range(1 + k, N, 11))]
        for j, fr in enumerate(range(1, N, 14)): arms(B, fr, l=(20, 25), r=(150 if j % 2 else 105, -30)); K(B["torso"], "rotation_euler", fr, (0, 0, R(8 if j % 2 else -8)))
        expr(B, 1, mouth="open"); caps3("RAPID CITY", "THE COUSIN'S\nWEDDING", "THE GODDAMN\nBOUQUET", (WHITE, MAUVE, RED), cuts=(0.34, 0.62))
        cam(((0.6, -9.4, 3.4), (0, 0.6, 1.9)), ((0.1, -6.4, 2.6), (0.1, -0.6, 2.0)))

    elif name == "fountain":
        hall(); dessert((0.8, 0, 0)); D = dale((-0.75, -0.5, 0), 25); pr = pretzel(D["hands"][1])
        for k in range(5): maid((-4.6 + k * 0.9, 4.6, 0), k, 0)
        dp = f(0.5); arms(D, 1, l=(5, 5), r=(50, -10)); arms(D, dp - 8, l=(5, 5), r=(80, 40)); arms(D, dp + 6, l=(5, 5), r=(80, 40)); arms(D, dp + 16, l=(5, 5), r=(140, 32)); expr(D, dp + 16, mouth="open"); [expr(D, fr, mouth="flat" if j % 2 else "open") for j, fr in enumerate(range(dp + 20, N, 5))]
        expr(D, 1, eyes="normal"); expr(D, f(0.7), eyes="closed")
        caps3("NOT IN\nTHE CROWD", "CHOCOLATE FOUNTAIN.\nPRETZEL.", "MINDING HIS OWN\nFUCKING BUSINESS", (WHITE, (0.85, 0.55, 0.3), YEL), cuts=(0.25, 0.66))
        cam(((0.4, -6.6, 2.9), (0.1, 0, 1.7)), ((0.1, -4.6, 2.5), (0, 0, 1.75)))

    elif name == "throw":
        hall(); tn = f(0.5); hit = f(0.8); B = bride((-1.4, -1.4, 0), -60); arms(B, 1, l=(30, 20), r=(60, 5)); arms(B, f(0.08), l=(30, 20), r=(165, 10))
        for k in range(10): M = maid((-0.2 + (k % 5) * 1.2 + 0.4 * (k // 5), 0.6 + 1.3 * (k // 5), 0), k); arms(M, 1, l=(150, 15), r=(150, 15)); K(M["neck"], "rotation_euler", f(0.12), (0, 0, R(-20))); K(M["neck"], "rotation_euler", f(0.45), (0, 0, R(35))); expr(M, f(0.42), eyes="wide", mouth="open")
        bq, bm = bouquet((-1.2, -1.6, 2.6), None, 1.2); bq.rotation_euler = (0, 0, 0)
        K(bq, "location", f(0.08), (-1.2, -1.6, 2.5), "LINEAR"); K(bq, "location", f(0.24), (0.8, -0.4, 3.5), "LINEAR"); K(bq, "location", f(0.38), (2.4, -0.4, 3.3), "LINEAR"); K(bq, "location", f(0.46), (2.6, 0.2, 3.3), "LINEAR"); K(bq, "location", tn - 1, (6.5, 6.0, 3.0), "LINEAR")
        K(bq, "rotation_euler", f(0.38), (0, R(25), 0)); K(bq, "rotation_euler", f(0.46), (0, R(-10), R(90)))
        # Dale at the dessert table, far right of the set
        X = 30; box((14, 14, 0.1), FLOOR1, (X, 0, -0.06)); box((14, 0.3, 7), WALL, (X, 6.5, 3.5)); dessert((X + 1.5, 0.3, 0)); D = dale((X, -0.4, 0), 12); pr = pretzel(D["hands"][1]); arms(D, 1, l=(5, 5), r=(130, 28)); arms(D, hit, l=(5, 5), r=(130, 28)); arms(D, hit + 4, l=(60, 40), r=(60, 50))
        K(bq, "location", tn, (X - 0.8, 6.0, 3.4), "CONSTANT"); K(bq, "location", tn + 1, (X - 0.8, 6.0, 3.4), "LINEAR"); K(bq, "location", hit, (X, 0.35, 2.3), "LINEAR"); K(bq, "location", hit + 9, (X - 0.75, 0.4, 3.1), "LINEAR"); K(bq, "location", N, (X - 0.95, -0.2, 2.4))
        K(bq, "rotation_euler", tn, (R(70), 0, 0), "LINEAR"); K(bq, "rotation_euler", hit, (R(70), 0, 0), "LINEAR"); K(bq, "rotation_euler", hit + 9, (0, R(-200), 0)); K(bq, "rotation_euler", N, (0, R(-360), 0))
        K(D["neck"], "rotation_euler", hit, (0, 0, 0)); K(D["neck"], "rotation_euler", hit + 3, (R(45), 0, 0)); K(D["neck"], "rotation_euler", hit + 14, (0, 0, R(-20))); expr(D, hit, eyes="wide", mouth="huge")
        sparks(hit, hit + 14, (X, -0.1, 2.5), n=22, color=LILY, spread=1.8, size=0.1); K(D["hat"], "location", hit, (0, 0, 0)); K(D["hat"], "location", hit + 5, (0, -0.35, 0.35)); K(D["hat"], "location", hit + 14, (0, 0, 0))
        caps3("PAST FORTY\nBRIDESMAIDS", "TURNS LEFT\nIN MIDAIR", "SMACK", (MAUVE, YEL, RED), cuts=(0.4, 0.78))
        cam_key(c, 1, (1.0, -8.4, 3.2), (0.4, 0, 2.2), lens=28); cut(tn, (1.6, -7.4, 3.2), (1.6, 0, 2.4), 28, (X + 0.1, -5.6, 2.5), (X, 0, 1.95), 28); cam_key(c, N, (X, -4.4, 2.4), (X, 0, 2.0), lens=28)

    elif name == "lily":
        hall(); dessert((1.9, 0.9, 0)); box((1.6, 1.2, 1.0), CLOTH, (0, 0, 0.5)); bq, bm = bouquet((0, 0, 1.42), None, 1.35)
        K(bq, "rotation_euler", 1, (0, R(-8), 0)); K(bq, "rotation_euler", f(0.55), (0, R(6), R(8))); K(bq, "rotation_euler", N, (0, R(-6), R(12))); mouth_go(bm, f(0.52), f(0.95), rate=3)
        smoke((0.35, -0.85, 1.75), 4, n=14, gap=max(4, N // 14))
        caps3("A BUNCH\nOF LILIES", "WITH A CIGARETTE", "YOU'RE NEXT,\nBIG BOY", (LILY, YEL, MAUVE), cuts=(0.25, 0.52))
        cam(((0.5, -4.4, 2.2), (0, 0, 2.0)), ((0.2, -3.6, 2.1), (0.05, 0, 2.1)))

    elif name == "salad":
        hall(); dessert((1.9, 0.9, 0)); box((1.6, 1.2, 1.0), CLOTH, (1.0, 0, 0.5)); bq, bm = bouquet((0.85, -0.1, 1.4), None, 1.1, rot=-20); D = dale((-0.65, -0.3, 0), 28); pr = pretzel(D["hands"][0])
        talk(D, 3, f(0.92)); arms(D, 1, l=(40, 0), r=(80, -5)); [arms(D, fr, l=(40, 0), r=(95 if j % 2 else 70, 5)) for j, fr in enumerate(range(f(0.1), N, 9))]; smoke((1.1, -0.75, 1.7), 3, n=10, gap=8)
        [box((0.2, 0.05, 0.05), BLACK, (x * 0.16, -0.42, 0.54), D["neck"], rot=(0, R(22 * x), 0)) for x in (-1, 1)]
        caps3("I'M NOT MARRYING\nANYBODY", "YOU PUSHY-ASS SALAD", None, (WHITE, GREEN, None), cuts=(0.5, 0.9))
        cam(((0.4, -5.0, 2.5), (0.15, 0, 1.9)), ((0.2, -4.2, 2.45), (0.1, 0, 1.95)))

    elif name == "cake":
        hall(); D = dale((-1.35, -0.6, 0), 45); W = weddingcake((6.0, 0.6, 0), -25); g = W["root"]; st = f(0.24); arms(D, 1, l=(5, 5), r=(5, 5))
        K(g, "location", 1, (5.5, 0.6, 0)); K(g, "location", st, (0.75, 0, 0)); [K(t, "rotation_euler", fr, (0, R((3 if j % 2 else -3)), 0)) for t in W["tiers"][1:] for j, fr in enumerate(range(1, st + 8, 6))]; [K(t, "rotation_euler", st + 12, (0, 0, 0)) for t in W["tiers"][1:]]
        # five tiers trying to kneel: jerk down a bit at a time, leaning
        for j, (fr, z, a) in enumerate(((0.36, 0.46, 0), (0.42, 0.36, 8), (0.48, 0.4, -6), (0.56, 0.22, 12), (0.62, 0.28, -9), (0.7, 0.08, 14), (0.78, 0.12, 4), (0.86, 0.0, 9))): K(W["body"], "location", f(fr), (0, -0.5 * (j / 7), z)); K(W["body"], "rotation_euler", f(fr), (R(a * 0.6), R(a), 0))
        rb = ringbox((0, -0.95, 0.3), W["tiers"][1], 1.0); appear_at(rb, f(0.84)); expr(D, f(0.4), eyes="wide"); K(D["neck"], "rotation_euler", f(0.3), (0, 0, 0)); K(D["neck"], "rotation_euler", f(0.86), (R(15), 0, 0)); mouth_go(W["mouth"], f(0.36), f(0.86), rate=6, amt=2.5)
        drips(W["tiers"][3], [(0.36, -0.2, 0.2)], f(0.4), f(0.9), fall=0.6, size=0.06)
        caps3("ON ITS\nLITTLE CART", "ONE KNEE.\nTAKES A WHILE.", "FIVE TIERS.\nNO FUCKING KNEES.", (WHITE, MAUVE, YEL), cuts=(0.28, 0.66))
        cam(((0.3, -7.4, 3.0), (0, 0, 1.7)), ((0.1, -5.6, 2.6), (-0.1, 0, 1.65)))

    elif name == "no":
        hall(); D = dale((-1.35, -0.6, 0), 40); W = weddingcake((0.75, 0, 0), -20, brow="sad"); K(W["body"], "location", 1, (0, -0.4, 0.0)); K(W["body"], "rotation_euler", 1, (R(5), R(8), 0)); rb = ringbox((0, -0.95, 0.3), W["tiers"][1], 1.0); t2 = f(0.64)
        K(D["neck"], "rotation_euler", 1, (0, 0, R(-25))); [K(D["neck"], "rotation_euler", 1 + j * 4, (0, 0, R(25 if j % 2 else -25))) for j in range(5)]; K(D["neck"], "rotation_euler", 24, (0, 0, 0)); arms(D, 1, l=(60, 10), r=(60, 10)); arms(D, f(0.2), l=(5, 5), r=(5, 5))
        mouth_go(W["mouth"], f(0.16), t2, rate=5, amt=5); drips(W["tiers"][2], [(-0.15, -0.55, 0.15), (0.15, -0.55, 0.15)], f(0.14), N, fall=1.3, col=CREAM, size=0.16)
        for k in range(14): rr = random.Random(k); o = ball((0.5 * rr.uniform(0.6, 1.3), 0.4, 0.1), CREAM, (0.7 + rr.uniform(-1.6, 1.3), -1.2 + rr.uniform(-0.8, 0.5), 0.05)); appear_at(o, f(0.2 + 0.03 * k))
        for j, fr in enumerate(range(f(0.16), t2, 4)): K(W["tiers"][0], "rotation_euler", fr, (0, R(3 if j % 2 else -3), 0))
        for k in range(5): M = maid((-2.9 + k * 1.45, 4.2, 0), k); arms(M, 1, l=(70, -45), r=(70, -45)); [box((0.2, 0.05, 0.05), BLACK, (x * 0.16, -0.42, 0.54), M["neck"], rot=(0, R(22 * x), 0)) for x in (-1, 1)]
        caps3("NO.", "CRIES\nBUTTERCREAM", "A REAL\nPIECE OF SHIT", (RED, CREAM, MAUVE), cuts=(0.13, 0.62))
        cam_key(c, 1, (0.1, -6.2, 2.7), (-0.2, 0, 1.6), lens=28); cut(t2, (0.1, -5.4, 2.5), (0, 0, 1.4), 28, (0.0, -1.0, 2.6), (0, 4.2, 2.0), 28); cam_key(c, N, (0.0, 0.0, 2.4), (0, 4.2, 2.05), lens=28)

    elif name == "chair":
        hall(); D = dale((-1.3, -0.4, 0), 40); ch, cm, cb = foldchair((0.8, -0.3, 0), -25); t2 = f(0.27); K(cb, "rotation_euler", f(0.05), (0, 0, 0)); K(cb, "rotation_euler", f(0.14), (R(22), 0, 0)); rb = ringbox((0, -0.5, 1.0), cb, 0.9); appear_at(rb, f(0.12)); mouth_go(cm, 3, t2, rate=4); hide_from(ch, t2)
        dj, dm = djbooth((0, 4.2, 0)); mouth_go(dm, f(0.32), f(0.6), rate=4); rb2 = ringbox((0, -0.75, 1.5), dj, 1.6); appear_at(rb2, f(0.42)); [K(dj, "scale", fr, (1, 1, 1.06 if j % 2 else 0.97)) for j, fr in enumerate(range(1, f(0.5), 5))]; K(dj, "rotation_euler", f(0.5), (0, 0, 0)); K(dj, "rotation_euler", f(0.6), (R(8), 0, 0))
        for k in range(5): nt = text("♪" if False else "la", 0.35, (YEL, CYAN, MAUVE)[k % 3], (-1.6 + k * 0.8, 4.0, 2.4)); hop(nt, 1, f(0.45), h=0.4, rate=6, phase=k); hide_from(nt, f(0.47))
        for k, x in enumerate((-2.4, 2.4)): M = maid((x, 3.0, 0), k + 3, 0); [K(M["torso"], "rotation_euler", fr, (0, R(10 if j % 2 else -10), 0)) for j, fr in enumerate(range(1, f(0.47), 7))]; K(M["torso"], "rotation_euler", f(0.5), (0, 0, 0)); K(M["neck"], "rotation_euler", f(0.5), (0, 0, 0)); K(M["neck"], "rotation_euler", f(0.56), (0, 0, R(-50 if x > 0 else 50))); expr(M, f(0.5), eyes="wide")
        caps3("A FOLDING CHAIR\nPROPOSES", "THE DJ BOOTH\nPROPOSES", "A SHITTY TIME\nTO PROPOSE", (WHITE, CYAN, YEL), cuts=(0.27, 0.66))
        cam_key(c, 1, (0.0, -5.4, 2.4), (-0.2, 0, 1.5), lens=28); cut(t2, (0.0, -5.0, 2.4), (-0.2, 0, 1.5), 28, (0.3, -2.4, 2.6), (0, 4.2, 1.6), 28); cam_key(c, N, (0.1, -0.9, 2.4), (0, 4.2, 1.7), lens=28)

    elif name == "gary":
        hall(); dj, dm = djbooth((0.1, 5.0, 0)); D = dale((-0.65, 0, 0), 12); G = gary((0.95, 0, 0), -15); K(G["torso"], "rotation_euler", 1, (0, 0, 0)); K(G["torso"], "rotation_euler", f(0.15), (0, R(-16), 0)); arms(G, 1, l=(5, 5), r=(125, 32)); arms(G, f(0.15), l=(5, 5), r=(125, 32))
        talk(G, f(0.14), f(0.62)); t2 = f(0.68); K(G["torso"], "rotation_euler", t2, (0, R(-16), 0)); K(G["torso"], "rotation_euler", t2 + 8, (0, 0, 0)); K(D["neck"], "rotation_euler", t2 - 4, (0, 0, 0)); K(D["neck"], "rotation_euler", t2 + 3, (0, 0, R(45))); talk(D, t2, f(0.96)); arms(D, 1, l=(5, 5), r=(5, 5)); arms(D, t2, l=(5, 5), r=(5, 5)); arms(D, t2 + 6, l=(5, 5), r=(85, 40))
        mouth_go(dm, f(0.3), f(0.6), rate=8, amt=2)
        caps3("GARY LEANS OVER", "THE DJ BOOTH'S GOT\nA STEADY JOB", "SHUT YOUR\nDUMB MOUTH", (WHITE, CYAN, RED), cuts=(0.24, 0.68))
        cam(((0.3, -5.2, 2.5), (0.15, 0, 1.95)), ((0.2, -4.3, 2.45), (0.15, 0, 2.0)))

    if name in ("lot", "line", "warranty"):
        reset(NIGHT); bpy.context.scene.view_settings.exposure = 0.75; plane((90, 90), ASPH); X0 = 0
        for x in range(-12, 14, 3): box((0.12, 3.5, 0.02), WHITE, (x, 6.5, 0.01))
        for x, col in ((-7.5, (0.3, 0.4, 0.6)), (1.5, (0.6, 0.2, 0.2)), (7.5, (0.4, 0.45, 0.4))): car((x, 7.6, 0), 180, col)
        for k in range(40): rr = random.Random(k); ball((0.1,) * 3, WHITE, (rr.uniform(-22, 22), 30, rr.uniform(6, 26)))
        for x in (-4, 4): cyl(0.1, 6, GRAY, (x, 5, 3)); box((1.0, 0.5, 0.2), (1, 0.95, 0.6), (x, 4.7, 6))

        def timeshare(loc):
            g = empty("ts", None, loc); box((1.7, 1.0, 1.9), (0.95, 0.75, 0.55), (0, 0, 0.95), g); cone(1.35, 0.3, 0.6, (0.6, 0.25, 0.2), (0, 0, 2.2), g, rot=(0, 0, R(45)), verts=4)
            [box((0.35, 0.05, 0.35), LBLUE, (x, -0.51, z), g) for x in (-0.55, 0, 0.55) for z in (1.6,)]; m = facebits(g, (0, -0.52, 1.1), s=0.9); sign("BRANSON", (0, -0.55, 0.35), size=(1.4, 0.06, 0.4), color=GREEN, tsize=0.3, parent=g); cyl(0.07, 0.9, BROWN, (1.15, 0, 0.45), g); [cone(0.1, 0, 0.7, GREEN, (1.15 + 0.25 * math.cos(k * 1.25), 0.25 * math.sin(k * 1.25), 0.95), g, rot=(R(80) * -math.sin(k * 1.25), R(80) * math.cos(k * 1.25), 0), verts=4) for k in range(5)]; return g, m

        def kitten(loc, s=1.0):
            g = empty("kit", None, loc); g.scale = (s,) * 3; OR = (0.95, 0.6, 0.25); box((0.9, 0.7, 0.45), (0.7, 0.52, 0.32), (0, 0, 0.22), g); text("FREE", 0.24, RED, (0, -0.37, 0.23), g); hd = empty("kh", g, (0, -0.05, 0.72)); ball((0.6, 0.52, 0.5), OR, (0, 0, 0), hd, sub=2); [cone(0.13, 0, 0.24, OR, (x * 0.19, 0, 0.27), hd, verts=4) for x in (-1, 1)]
            [ball((0.15, 0.08, 0.18), BLACK, (x * 0.13, -0.24, 0.03), hd) for x in (-1, 1)]; [ball((0.05, 0.04, 0.06), WHITE, (x * 0.13 + 0.03, -0.29, 0.07), hd) for x in (-1, 1)]; ball((0.07, 0.06, 0.05), MAUVE, (0, -0.27, -0.06), hd); m = box((0.09, 0.03, 0.03), MOUTH, (0, -0.25, -0.12), hd); m["_s"] = (0.09, 0.03, 0.03)
            [ball((0.16, 0.14, 0.12), OR, (x * 0.2, -0.32, 0.46), g) for x in (-1, 1)]; return g, m, hd

        def warranty(loc, s=1.0, brow="sad"):
            g = empty("war", None, loc); g.scale = (s,) * 3; b = empty("wb", g, (0, 0, 0)); box((1.3, 0.08, 1.9), PAPER, (0, 0, 1.25), b); text("EXTENDED\nWARRANTY", 0.24, RED, (0, -0.06, 1.95), b, extrude=0.01); [box((1.0 - 0.15 * (k % 3), 0.02, 0.03), GRAY, (0, -0.05, 0.75 - k * 0.12), b) for k in range(3)]
            [bar((x * 0.3, 0, 0.32), (x * 0.3, 0, 0), 0.05, INK, b) for x in (-1, 1)]; m = facebits(b, (0, -0.07, 1.35), s=1.0, brow=brow); ph = empty("ph", b, (0.8, -0.2, 1.2)); bar((-0.18, 0.15, -0.1), (0.02, 0, 0), 0.05, INK, ph); box((0.16, 0.1, 0.5), RED, (0.05, -0.02, 0.1), ph); [box((0.2, 0.16, 0.14), RED, (0.0, -0.05, z), ph) for z in (-0.13, 0.33)]
            return g, m, b

        def rashguy(loc, rot=0):
            P = person("rg", shirt=(0.9, 0.5, 0.15), pants=(0.5, 0.45, 0.3), hat=None, belly=True, mustache=False, hair=(0.85, 0.75, 0.35)); [cone(0.07, 0, 0.25, (0.95, 0.9, 0.5), (-0.3 + k * 0.15, 0, 0.92), P["neck"], verts=4) for k in range(5)]; text("2003", 0.24, WHITE, (0, -0.6, 0.35), P["torso"], extrude=0.01); P["root"].location = loc; face(P, rot); return P

    if name == "lot":
        dr = f(0.4); D = dale((3, 0, 0)); bq, bm = bouquet((0, 0, 0), None, 1.1)
        box((14, 0.4, 5), WALL, (13.6, 3.0, 2.5)); box((1.6, 0.42, 2.8), (1.0, 0.85, 0.5), (7.6, 2.95, 1.4))
        walk(D, 1, dr, (4.0, -0.8, 0), (-1.35, -0.8, 0), step=5); face(D, -80, 1); K(D["root"], "rotation_euler", dr, (0, 0, R(-80))); K(D["root"], "rotation_euler", dr + 8, (0, 0, R(180))); K(D["torso"], "rotation_euler", 1, (R(14), 0, 0)); K(D["torso"], "rotation_euler", dr + 6, (0, 0, 0))
        K(bq, "location", 1, (3.0, -1.0, 1.7), "LINEAR"); K(bq, "location", dr, (-2.35, -1.0, 1.7), "LINEAR"); K(bq, "location", dr + 14, (-2.0, 0.6, 2.3)); arms(D, 1, l=(90, 5), r=(90, 5)); [arms(D, fr, l=(88, 5), r=(85, -5)) for fr in range(2, dr, 5)]; arms(D, dr + 8, l=(5, 5), r=(5, 5))
        T, tm = timeshare((-1.9, 4.4, 0)); kt, km, _ = kitten((-0.35, 3.6, 0)); wa, wm, _ = warranty((0.85, 3.8, 0)); rg = rashguy((2.2, 3.6, 0), 0); vx = [cone(0.32, 0.2, 0.9, (0.95, 0.5, 0.1), (3.4, 4.0, 0.45)), box((0.8, 0.5, 0.9), GREEN, (4.4, 4.2, 0.45)), box((0.8, 0.5, 1.4), LBLUE, (-3.6, 4.4, 0.7))]
        [arms(rg, fr, l=(5, 5), r=(150, 15 if j % 2 else 35)) for j, fr in enumerate(range(1, N, 9))]
        sg = sign("THINGS DALE\nSAID NO TO", (0.3, 5.0, 3.4), size=(3.2, 0.08, 1.1), color=INK, tcol=YEL, tsize=0.45)
        caps3("OUT TO THE\nPARKING LOT", "EVERYTHING DALE\nEVER SAID NO TO", None, (WHITE, YEL, None), cuts=(0.42, 0.95))
        cam_key(c, 1, (3.4, -7.2, 2.6), (2.6, 0, 1.5), lens=28); cam_key(c, dr, (-0.4, -7.2, 2.7), (-0.9, 0, 1.6), lens=28); cam_key(c, N, (0.5, -6.4, 3.2), (0.3, 2.5, 1.9), lens=26)

    elif name == "line":
        T, tm = timeshare((-6, 0, 0)); kt, km, kh = kitten((-2, 0, 0), 1.5); wa, wm, wb = warranty((2, 0, 0)); rg = rashguy((6, 0, 0)); tt = [1, f(0.21), f(0.4), f(0.6)]
        mouth_go(tm, 2, tt[1], rate=4); mouth_go(km, tt[1], tt[2], rate=5, amt=4); [K(kh, "rotation_euler", fr, (0, R(12 if j % 2 else -12), 0)) for j, fr in enumerate(range(tt[1], tt[2], 8))]; hop(wb, tt[2], tt[3], h=0.08, rate=4); mouth_go(wm, tt[2], tt[3], rate=4); talk(rg, tt[3], f(0.95))
        ls = f(0.75); arms(rg, 1, l=(20, 5), r=(20, 5)); arms(rg, ls, l=(20, 5), r=(20, 5)); arms(rg, ls + 6, l=(75, -35), r=(75, -35)); sh = box((1.02, 0.5, 0.5), SKIN, (0, -0.32, 0.28), rg["torso"]); appear_at(sh, ls + 6, pop=False); sg = box((0.7, 0.05, 0.4), INK, (0, -0.62, 0.28), rg["torso"]); text("CENSORED", 0.14, WHITE, (0, -0.66, 0.28), rg["torso"], extrude=0.005); ct = rg["torso"].children[-1]; appear_at(sg, ls + 6, pop=False); appear_at(ct, ls + 6, pop=False)
        t = h.cap("TIMESHARE\nIN BRANSON", 0.45, WHITE); appear_at(t, 2); hide_from(t, tt[1]); t = h.cap("FREE KITTEN", 0.45, YEL); appear_at(t, tt[1]); hide_from(t, tt[2]); t = h.cap("EXTENDED\nWARRANTY", 0.45, RED); appear_at(t, tt[2]); hide_from(t, tt[3]); t = h.cap("A GUY FROM 2003", 0.45, (0.98, 0.6, 0.2)); appear_at(t, tt[3]); hide_from(t, ls); t = h.cap("HE HAS A RASH", 0.45, RED); appear_at(t, ls + 1)
        for k, (x, z, d) in enumerate(((-6, 1.2, 5.2), (-2, 0.95, 4.0), (2, 1.45, 4.8), (6, 1.7, 5.2))):
            a = tt[k]; b = (tt + [N + 1])[k + 1] - 1; cam_key(c, a, (x + 0.3, -d, z + 0.6), (x, 0, z + 0.15), lens=28); cam_key(c, b, (x + 0.1, -d + 0.7, z + 0.5), (x, 0, z + 0.15), lens=28, kind="CONSTANT")

    elif name == "warranty":
        wa, wm, wb = warranty((0.55, 0, 0), 1.15); D = dale((-1.15, 0.1, 0), 50); mouth_go(wm, 3, f(0.5), rate=4); cr = f(0.48); [K(wb, "rotation_euler", fr, (0, R(3 if j % 2 else -3), 0)) for j, fr in enumerate(range(cr, N, 4))]; drips(wb, [(-0.16, -0.14, 1.25), (0.16, -0.14, 1.25)], cr, N, fall=1.0, size=0.08)
        K(D["neck"], "rotation_euler", f(0.55), (0, 0, 0)); K(D["neck"], "rotation_euler", f(0.68), (R(22), 0, 0)); arms(D, f(0.7), l=(5, 5), r=(5, 5)); arms(D, f(0.8), l=(5, 5), r=(85, 35)); kt, km, kh = kitten((2.2, 1.8, 0))
        caps3("WE'VE BEEN TRYING\nTO REACH YOU", "ITS VOICE\nCRACKS", "SAD AS HELL", (PAPER, LBLUE, RED), cuts=(0.48, 0.7))
        cam(((0.2, -5.4, 2.4), (-0.1, 0, 1.75)), ((0.1, -4.2, 2.3), (-0.1, 0, 1.8)))

    elif name == "ido":
        hall(); F = fountain((0.85, 0, 0.95), None, 1.0, arms_=True); cyl(0.6, 0.95, CLOTH, (0.85, 0, 0.47), verts=14); st = f(0.42); D = dale((-4, 0, 0)); walk(D, 1, st, (-4.4, -0.6, 0), (-0.85, -0.25, 0), step=6); face(D, 80, 1); K(D["root"], "rotation_euler", st, (0, 0, R(80))); K(D["root"], "rotation_euler", st + 8, (0, 0, R(35)))
        arms(D, st + 4, l=(5, 5), r=(5, 5)); arms(D, st + 12, l=(5, 5), r=(75, 30)); K(F["arms"][0], "rotation_euler", st + 4, (0, R(-30), 0)); K(F["arms"][0], "rotation_euler", st + 12, (0, R(8), 0)); talk(D, f(0.6), f(0.96)); [K(F["root"], "rotation_euler", fr, (0, R(5 if j % 2 else -5), 0)) for j, fr in enumerate(range(f(0.82), N, 5))]; mouth_go(F["mouth"], f(0.82), N, rate=5, amt=4)
        for k in range(4): hg = empty("heart", None, (0.5 + 0.25 * k, 0.4, 2.5)); [ball((0.22, 0.1, 0.22), MAUVE, (s * 0.09, 0, 0.05), hg) for s in (-1, 1)]; cone(0.17, 0, 0.24, MAUVE, (0, 0, -0.09), hg, rot=(R(180), 0, 0), verts=4); appear_at(hg, f(0.84) + k * 3); K(hg, "location", f(0.84), tuple(hg.location)); K(hg, "location", N, (0.4 + 0.3 * k, 0.4, 3.2 + 0.1 * k))
        for k in range(4): maid((-3 + 2 * k, 4.4, 0), k)
        caps3("BACK INSIDE", "TAKES THE FOUNTAIN\nBY THE HAND", "GODDAMN IT, FINE.\nI DO.", (WHITE, (0.85, 0.55, 0.3), YEL), cuts=(0.25, 0.62))
        cam(((-0.4, -7.2, 2.8), (-0.4, 0, 1.7)), ((0.1, -4.8, 2.5), (0, 0, 1.8)))

    elif name == "vows":
        hall(); t2 = f(0.3); F = fountain((0.95, 3.2, 0.9), None, 0.95, arms_=True); cyl(0.55, 0.9, CLOTH, (0.95, 3.2, 0.45), verts=14); mkv = empty("fv", F["root"], (0, 0.1, 0.65)); mkveil(mkv, 0.95); D = dale((-0.3, 3.1, 0), 40); G = gary((-1.55, 2.9, 0), 15, tux=True); arms(D, 1, l=(5, 5), r=(75, 30)); arms(G, 1, l=(5, 5), r=(100, -20)); ringbox((0, -0.15, -0.05), G["hands"][1], 0.8).rotation_euler = (R(90), 0, 0); expr(G, 1, mouth="open")
        for x in (-2.4, 2.4): bar((x, 4.2, 0), (x, 4.2, 3.4), 0.09, CREAM); [ball((0.35,) * 3, (LILY, MAUVE)[k % 2], (x, 4.1, 0.6 + k * 0.5)) for k in range(6)]
        [ball((0.4,) * 3, (LILY, MAUVE)[k % 2], (-2.4 + k * 0.48, 4.1, 3.5 + 0.45 * math.sin(k / 10 * math.pi))) for k in range(11)]
        # back rows far left: pews facing camera
        X = -40; box((14, 14, 0.1), FLOOR1, (X, 0, -0.06)); box((14, 0.3, 7), WALL, (X, 4.5, 3.5)); W = weddingcake((X, 1.4, 0), 0, crossed=True, brow="angry"); K(W["tiers"][2], "rotation_euler", f(0.5), (0, 0, 0)); K(W["tiers"][2], "rotation_euler", f(0.6), (0, 0, R(-28))); K(W["tiers"][2], "rotation_euler", f(0.86), (0, 0, R(-28))); K(W["tiers"][2], "rotation_euler", f(0.92), (0, 0, 0))
        for x in (-1.6, 1.6): M = maid((X + x, 1.0, 0), int(x > 0) + 7, 0); [arms(M, fr, l=(75, -10 if j % 2 else -45), r=(75, -10 if j % 2 else -45)) for j, fr in enumerate(range(t2, N, 5))]
        ch, cm, cb = foldchair((X + 2.7, 0.2, 0), -20); ch.scale = (0.9,) * 3
        caps3("GARY'S THE\nBEST MAN", "THE CAKE.\nBACK ROW.", "WON'T CLAP\nFOR SHIT", (WHITE, CREAM, RED), cuts=(0.3, 0.7))
        cam_key(c, 1, (-0.2, -3.4, 2.6), (-0.2, 3, 1.85), lens=28); cut(t2, (-0.2, -2.8, 2.5), (-0.2, 3, 1.85), 28, (X + 0.2, -5.4, 2.6), (X, 1, 1.75), 28); cam_key(c, N, (X, -3.6, 2.4), (X, 1, 1.8), lens=28)

    elif name == "dance":
        hall(0.85); sp = empty("spin", None, (0, 0, 0)); D = dale((-0.62, 0, 0), 90); D["root"].parent = sp; F = fountain((0.72, 0, 0.75), sp, 1.0, arms_=True); F["root"].rotation_euler = (0, 0, R(-90)); box((0.9, 0.9, 0.7), METAL, (0.72, 0, 0.38), sp); [cyl(0.1, 0.08, BLACK, (0.72 + x, y, 0.08), sp, rot=(0, R(90), 0)) for x in (-0.35, 0.35) for y in (-0.35, 0.35)]; mv = empty("fv", F["root"], (0, 0.1, 0.65)); mkveil(mv, 0.95, panel=False)
        K(sp, "rotation_euler", 1, (0, 0, R(22)), "LINEAR"); t2 = f(0.58); K(sp, "rotation_euler", t2 - 1, (0, 0, R(-25)), "CONSTANT"); K(sp, "rotation_euler", t2, (0, 0, R(-5)), "LINEAR"); K(sp, "rotation_euler", N, (0, 0, R(6)), "LINEAR")
        K(D["root"], "rotation_euler", t2 - 1, (0, 0, R(90)), "CONSTANT"); K(D["root"], "rotation_euler", t2, (0, 0, R(14)), "CONSTANT"); K(F["root"], "rotation_euler", t2 - 1, (0, 0, R(-90)), "CONSTANT"); K(F["root"], "rotation_euler", t2, (0, 0, R(-10)), "CONSTANT"); arms(D, t2 - 1, l=(75, 5), r=(75, 5), kind="CONSTANT"); arms(D, t2, l=(10, 5), r=(30, 65), kind="CONSTANT"); arms(D, 1, l=(75, 5), r=(75, 5)); [K(D["torso"], "rotation_euler", fr, (0, R(4 if j % 2 else -4), 0)) for j, fr in enumerate(range(1, N, 16))]; expr(D, f(0.6), eyes="closed", mouth="flat"); sm = box((0.34, 0.04, 0.05), MOUTH, (0, -0.42, 0.08), D["neck"]); [box((0.05, 0.04, 0.1), MOUTH, (x * 0.18, -0.42, 0.12), D["neck"]) for x in (-1, 1)]
        for k in range(12): rr = random.Random(k + 3); o = ball((0.24, 0.12, 0.3), CHOC, (rr.uniform(-0.38, 0.38), -0.42 if k % 3 else -0.52, rr.uniform(0.02, 0.8)), D["torso"]); appear_at(o, f(0.28 + 0.03 * k))
        db = ball((0.9,) * 3, METAL, (0, 1.0, 4.4), sub=2); [box((0.25, 0.25, 0.02), (YEL, CYAN, MAUVE)[k % 3], (random.Random(k).uniform(-3, 3), random.Random(k + 50).uniform(-3, 3), 0.02)) for k in range(18)]
        for k in range(5): maid((-3.2 + k * 1.6, 4.6, 0), k)
        caps3("THE FIRST DANCE", "ALL OVER HIS\nGOOD SHIRT", "HAPPIEST HE'S BEEN IN\nHIS WHOLE DAMN LIFE", (WHITE, (0.85, 0.55, 0.3), MAUVE), cuts=(0.22, 0.58))
        cam_key(c, 1, (0.3, -6.4, 2.8), (0, 0, 1.7), lens=28); cut(t2, (0.1, -5.4, 2.6), (0, 0, 1.75), 28, (0.1, -5.0, 2.5), (0, 0, 1.8), 28); cam_key(c, N, (0.0, -4.0, 2.4), (0, 0, 1.9), lens=28)

    elif name == "ladies":
        hall(); dj, dm = djbooth((0, 4.6, 0)); mouth_go(dm, 3, f(0.55), rate=4); b1 = bubble("ALL THE SINGLE LADIES,\nGET YOUR ASSES OUT HERE!", (0, 4.2, 2.45), w=3.4, h=0.9, ts=0.27); appear_at(b1, f(0.1)); hide_from(b1, f(0.66)); hd = f(0.68)
        for k in range(8): x1 = (-2.7 + (k % 4) * 1.8) * (1.0 if k < 4 else 1.15); M = maid((0, 0, 0), k); a = f(0.3) + k * 2; walk(M, a, f(0.62), ((-7 if k % 2 else 7), 1.4 + (k // 4) * 1.2, 0), (x1, 1.4 + (k // 4) * 1.2, 0), step=4); face(M, 0)
        D = dale((-0.3, -1.0, 0), 0); arms(D, 1, l=(5, 5), r=(5, 5)); [ball((0.22, 0.1, 0.26), CHOC, (random.Random(k).uniform(-0.35, 0.35), -0.46, random.Random(k + 9).uniform(0.1, 0.75)), D["torso"]) for k in range(8)]
        hg = empty("mh", None, (2.6, -1.3, 1.5)); bar((0.0, 0, 0), (1.6, 0.2, -0.1), 0.12, MAUVE, hg); ball((0.26,) * 3, SKIN, (0, 0, 0), hg); bq, bm = bouquet((0, 0, 0.25), hg, 0.95); K(hg, "location", hd - 8, (3.4, -1.5, 1.5)); K(hg, "location", hd + 4, (0.75, -1.5, 1.45)); K(hg, "location", N, (0.7, -1.5, 1.45)); arms(D, hd, l=(5, 5), r=(5, 5)); arms(D, hd + 8, l=(5, 5), r=(75, 12)); expr(D, hd + 4, eyes="wide"); K(D["neck"], "rotation_euler", hd, (0, 0, 0)); K(D["neck"], "rotation_euler", hd + 8, (R(12), 0, R(25)))
        caps3("ALL THE SINGLE\nLADIES", "GET YOUR ASSES\nOUT HERE", "SOMEBODY HANDS\nDALE THE LILIES", (CYAN, YEL, LILY), cuts=(0.3, 0.68))
        cam_key(c, 1, (0.2, -2.6, 2.6), (0, 4.6, 1.7), lens=28); cut(f(0.64), (0.1, -3.4, 2.7), (0, 3.6, 1.8), 28, (0.2, -6.6, 2.7), (0.2, 0, 1.9), 28); cam_key(c, N, (0.2, -5.6, 2.5), (0.2, 0, 1.95), lens=28); K(D['root'], 'location', f(0.64) - 1, (0, -30, 0), 'CONSTANT'); K(D['root'], 'location', f(0.64), (-0.3, -1.0, 0), 'CONSTANT')

    elif name == "nowbride":
        hall(); D = dale((0, -1.6, 0), 180); K(D["root"], "rotation_euler", f(0.22), (0, 0, R(180))); K(D["root"], "rotation_euler", f(0.42), (0, 0, R(0))); mkveil(D["neck"], 0.97); [ball((0.22, 0.1, 0.26), CHOC, (random.Random(k).uniform(-0.35, 0.35), -0.46, random.Random(k + 9).uniform(0.1, 0.75)), D["torso"]) for k in range(8)]
        bq, bm = bouquet((0, -0.12, 0.05), D["hands"][1], 0.95); K(bq, "rotation_euler", f(0.48), (R(70), 0, 0)); K(bq, "rotation_euler", f(0.6), (R(148), 0, 0))
        arms(D, 1, l=(20, 10), r=(70, 0)); arms(D, f(0.48), l=(20, 10), r=(70, 0)); arms(D, f(0.6), l=(20, 25), r=(148, -34)); arms(D, N, l=(20, 25), r=(154, -34)); K(D["torso"], "rotation_euler", f(0.48), (0, 0, 0)); K(D["torso"], "rotation_euler", f(0.62), (0, 0, R(-8)))
        for k in range(10): M = maid((-3.2 + (k % 5) * 1.6 + 0.4 * (k // 5), 1.6 + 1.5 * (k // 5), 0), k); [arms(M, fr, l=(150 if (j + k) % 2 else 115, 15), r=(115 if (j + k) % 2 else 150, 15)) for j, fr in enumerate(range(1 + k, N, 11))]
        lt = f(0.82); bpy.context.scene.frame_set(lt); bpy.context.view_layer.update(); p = bq.matrix_world @ Vector((0.18, -0.68, 0.22)); fl = ball((0.12, 0.12, 0.24), (1.0, 0.6, 0.1), tuple(p)); appear_at(fl, lt); hide_from(fl, lt + 14); smoke(tuple(p), lt + 6, n=8, gap=4); bpy.context.scene.frame_set(1)
        mouth_go(bm, lt, N, rate=6, amt=2); caps3("DALE'S THE\nBRIDE NOW", "COCKS HIS ARM", "A FRESH\nCIGARETTE", (MAUVE, WHITE, YEL), cuts=(0.4, 0.68))
        cam_key(c, 1, (0.2, -7.4, 3.0), (0, 0, 2.0), lens=28); cam_key(c, f(0.6), (0.1, -5.8, 2.6), (0.1, -0.8, 2.1), lens=28); cam_key(c, N, (0.7, -5.0, 2.7), (0.72, -1.6, 2.35), lens=28)

    h.finalize_caps()
    bpy.context.scene.frame_set(1)
    return N


if __name__ == "__main__":
    k = int(sys.argv[1]); N = int(sys.argv[2]); out = sys.argv[3]
    build(SHOTS[k][1], N)
    from kit import render_frames
    render_frames(out, N)
