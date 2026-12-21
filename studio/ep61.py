"""Episode 61: On Your Head (random pick 2026-12-17-D)."""
import sys, random, math
sys.path.insert(0, "/home/claude/deadhead-dale/studio")

S = [l for l in '''Dale can't find his reading glasses, and he's been looking for forty goddamn minutes.
He just wants to read the back of the cereal box, and the cereal box is tapping its foot like an impatient bitch.
The glasses are on his head. Everybody can see they're on his head.
The couch cushion says, they're on your head, and Dale says, mind your own goddamn business, you lumpy asshole.
The leftover meatloaf in the fridge says, Dale, buddy, look up, and Dale slams the door on that smug-ass meatloaf.
The bathroom mirror shows him the glasses, right there, and does a whole thing with its eyebrows, and Dale says, quit making that face, you shiny prick.
A goose walks in through the cat door with a clipboard. It's from the city. It's here to tell him they're on his head. Dale throws a slipper at the goddamn thing.
So he calls in a search party. Two hundred volunteers walk his yard in a line, holding hands, every one of them staring straight at his head.
A news helicopter circles the house, and the reporter says, Bob, I can see them from up here, and Bob says, holy shit.
Meanwhile, up on top of his head, it's peaceful. The glasses have a little lawn chair and a cooler. They've been on vacation this whole fucking time.
The left lens says, should we tell him? The right lens says, hell no, this is the best week of my life.
Down in the kitchen, Dale's on his knees, crying into the junk drawer, and he finds an old pair of glasses in there under the dead batteries.
He puts them on, and he can finally see, and in the toaster there's a reflection of a man in two pairs of glasses, one on his face and one on his head, like a goddamn idiot.
Dale says, oh, for fuck's sake, and grabs the pair on his head, and the cooler goes flying, and there's tiny beer everywhere.
He reads the cereal box. It says, PART OF A COMPLETE BREAKFAST. Well, shit. That's nice.
The whole search party claps, and the goose signs off on the clipboard.
Then his eyes get tired, so he pushes both pairs up on top of his head and goes to make coffee.'''.split("\n")]

SHOTS = list(enumerate(['search', 'cereal', 'onhead', 'cushion', 'meatloaf', 'mirror', 'goose', 'party', 'copter', 'top', 'lenses',
                        'drawer', 'toaster', 'grab', 'reads', 'claps', 'coffee']))

SFX = {"search": [(0.03, "rattle", 0.7), (0.55, "dresserdrag", 0.4)],
       "cereal": [(0.45, "foottap", 1.0)],
       "onhead": [(0.05, "ding", 0.5), (0.5, "scratch", 0.4)],
       "cushion": [(0.03, "squeak", 0.6), (0.85, "punch", 0.5)],
       "meatloaf": [(0.02, "tinydiner", 0.0), (0.04, "meltgloop", 0.4), (0.66, "slam", 1.0)],
       "mirror": [(0.05, "ding", 0.3), (0.38, "boing", 0.5), (0.52, "boing", 0.4)],
       "goose": [(0.02, "toastpop", 0.0), (0.04, "honk", 0.7), (0.3, "stamp", 0.4), (0.84, "handslap", 0.7), (0.92, "honk", 0.8)],
       "party": [(0.03, "ring", 0.3), (0.3, "steps", 0.5), (0.75, "gasp", 0.4)],
       "copter": [(0.0, "newscopter", 0.7), (0.86, "gasp", 0.4)],
       "top": [(0.05, "tinybeach", 1.0)],
       "lenses": [(0.1, "whispers", 0.4), (0.8, "beercan", 0.6)],
       "drawer": [(0.02, "junkdrawer", 0.8), (0.3, "sob", 0.5), (0.75, "choir", 0.3)],
       "toaster": [(0.08, "tada", 0.3), (0.35, "toastpop", 0.6), (0.9, "trombone", 0.4)],
       "grab": [(0.4, "whoosh", 0.4), (0.55, "tinybeers", 1.0)],
       "reads": [(0.05, "pageflip", 0.4), (0.3, "clockchime", 0.0), (0.6, "choir", 0.4)],
       "claps": [(0.02, "applause", 0.7), (0.7, "marker", 0.6)],
       "coffee": [(0.45, "squeak", 0.4), (0.7, "gurgle", 0.7)]}
SFX = {k: [x for x in v if x[2] > 0] for k, v in SFX.items()}

INK = (0.08, 0.08, 0.1); GOLD = (0.95, 0.75, 0.15); RED = (0.85, 0.12, 0.1); YEL = (0.98, 0.82, 0.15); GREEN = (0.25, 0.6, 0.3); LBLUE = (0.5, 0.78, 1.0); CREAM = (0.97, 0.93, 0.82)
KWALL = (0.55, 0.78, 0.74); LWALL = (0.9, 0.72, 0.45); CAB = (0.95, 0.94, 0.9); COUNTER = (0.6, 0.4, 0.25); TILE1 = (0.93, 0.93, 0.9); TILE2 = (0.78, 0.35, 0.28); CARPET = (0.45, 0.5, 0.58)
METAL = (0.74, 0.76, 0.8); GRAY = (0.45, 0.45, 0.48); COUCH = (0.3, 0.45, 0.35); CUSH = (0.88, 0.5, 0.2); CEREAL = (0.98, 0.6, 0.1); MEAT = (0.45, 0.24, 0.14); LENS = (0.72, 0.9, 1.0); SKYB = (0.5, 0.76, 0.98); GRASS = (0.42, 0.68, 0.3)
WOOD = (0.62, 0.42, 0.24); CAPR = (0.86, 0.07, 0.05); TORT = (0.55, 0.3, 0.12); PINK = (0.98, 0.55, 0.72)


def build(name, N):
    import bpy
    from mathutils import Vector
    from common import tools
    from kit import (reset, person, cam_key, arms, walk, expr, talk, face, hide_from, K, box, ball, cyl, cone, plane, text, empty, mat, goose, honk,
                     R, WHITE, BLACK, SKIN, BROWN, MOUTH, PLAID, sign, confetti)
    h = tools(N); f = h.f; appear_at = h.appear_at; caps3 = h.caps3; cut = h.cut; mouth_go = h.mouth_go
    facebits = h.facebits; hop = h.hop; puff = h.puff; sparks = h.sparks; drips = h.drips; c = None

    def bar(p, q, r, col, parent=None, verts=6):
        p, q = Vector(p), Vector(q); o = cyl(r, (q - p).length, col, (p + q) / 2, parent, verts=verts); o.rotation_euler = (q - p).to_track_quat("Z", "Y").to_euler(); return o

    # ------------------------------------------------------------ props
    def glasses(parent, loc, s=1.0, col=INK, faces=False, rot=(0, 0, 0), temples=True, lens=LENS):
        """Reading glasses facing -y, about 0.8 wide at s=1. faces: a pair of eyes and a mouth on each lens."""
        g = empty("gl", parent, loc); g.scale = (s,) * 3; g.rotation_euler = rot; M = []
        for x in (-0.21, 0.21):
            cyl(0.2, 0.05, col, (x, 0, 0), g, rot=(R(90), 0, 0), verts=16); cyl(0.155, 0.07, lens, (x, 0, 0), g, rot=(R(90), 0, 0), verts=16)
            if temples: box((0.035, 0.42, 0.035), col, (x * 1.9, 0.2, 0.03), g)
            if faces: M.append(facebits(g, (x, -0.045, 0.03), s=0.36))
        box((0.08, 0.05, 0.04), col, (0, 0, 0.04), g); return g, M

    def dale(loc=(0, 0, 0), rot=0, up=True, old=False, tears=False):
        D = person("dale"); D["root"].location = loc; face(D, rot)
        if up: D["up"], _ = glasses(D["neck"], (0, -0.3, 1.0), 1.0, rot=(R(-20), 0, 0))
        if old: D["old"], _ = glasses(D["neck"], (0, -0.44, 0.4), 0.86, col=TORT)
        return D

    def mad(D): [box((0.2, 0.05, 0.05), BLACK, (x * 0.16, -0.42, 0.55), D["neck"], rot=(0, R(22 * x), 0)) for x in (-1, 1)]

    def cereal(loc, s=1.0, rot=0, legs=True, back=False):
        g = empty("cer", None, loc); g.scale = (s,) * 3; g.rotation_euler = (0, 0, R(rot)); b = empty("cb", g, (0, 0, 0.35 if legs else 0)); box((0.85, 0.32, 1.25), CEREAL if not back else CREAM, (0, 0, 0.625), b)
        if back: text("PART OF A\nCOMPLETE\nBREAKFAST", 0.15, RED, (0, -0.18, 0.85), b, extrude=0.008); [box((0.6, 0.02, 0.025), GRAY, (0, -0.165, 0.4 - k * 0.09), b) for k in range(4)]; m = None
        else: text("OAT-ISH", 0.2, WHITE, (0, -0.18, 1.08), b, extrude=0.012); m = facebits(b, (0, -0.17, 0.68), s=0.95, brow="angry"); [ball((0.1, 0.05, 0.1), YEL, (-0.28 + k * 0.14, -0.17, 0.2 + 0.05 * (k % 2)), b) for k in range(5)]
        L = []
        if legs:
            for x in (-0.22, 0.22): l = empty("cl", g, (x, 0, 0)); bar((0, 0, 0.36), (0, 0, 0.05), 0.04, INK, l); box((0.2, 0.36, 0.09), RED, (0, -0.09, 0.045), l); L.append(l)
        return dict(root=g, mouth=m, legs=L, body=b)

    def cushion(loc, s=1.0, rot=0):
        g = empty("cu", None, loc); g.scale = (s,) * 3; g.rotation_euler = (0, 0, R(rot)); ball((1.15, 0.55, 1.0), CUSH, (0, 0, 0.5), g); [ball((0.35,) * 3, CUSH, (x, 0, z), g) for x in (-0.42, 0.42) for z in (0.15, 0.85)]; m = facebits(g, (0, -0.28, 0.58), s=0.9); return g, m

    def goose_clip(loc, rot=0, s=1.25):
        G = goose(loc, rot, s); g = G["root"]; ball((0.24, 0.3, 0.16), YEL, (0, -0.04, 0.66), G["neck"]); box((0.26, 0.2, 0.02), YEL, (0, -0.2, 0.62), G["neck"])
        cb = empty("clip", g, (0.36, -0.35, 0.5)); box((0.34, 0.04, 0.46), WOOD, (0, 0, 0), cb); box((0.28, 0.05, 0.36), WHITE, (0, -0.005, -0.02), cb); box((0.14, 0.07, 0.05), METAL, (0, 0, 0.22), cb); [box((0.2, 0.055, 0.02), INK, (0, -0.005, 0.08 - k * 0.08), cb) for k in range(3)]; G["clip"] = cb
        G["wing"] = ball((0.12, 0.5, 0.3), (0.38, 0.33, 0.27), (0.27, -0.02, 0.48), g); box((0.2, 0.03, 0.14), (0.2, 0.35, 0.8), (-0.2, -0.32, 0.5), g); return G

    def toaster(loc, s=1.0, parent=None):
        g = empty("to", parent, loc); g.scale = (s,) * 3; box((1.0, 0.5, 0.62), METAL, (0, 0, 0.36), g); box((1.04, 0.54, 0.08), INK, (0, 0, 0.04), g); [box((0.7, 0.08, 0.02), INK, (0, y, 0.68), g) for y in (-0.1, 0.1)]; box((0.06, 0.12, 0.08), INK, (0.53, 0, 0.45), g); return g

    # ------------------------------------------------------------ sets
    def kitchen(exp=0.8, counter=True):
        reset(KWALL); bpy.context.scene.view_settings.exposure = exp
        for x in range(-7, 8):
            for y in range(-6, 4): box((1, 1, 0.04), TILE1 if (x + y) % 2 else TILE2, (x, y, -0.02))
        box((16, 0.3, 7), KWALL, (0, 3.4, 3.5)); [box((0.3, 12, 7), KWALL, (x, -2, 3.5)) for x in (-7.5, 7.5)]
        box((2.4, 0.1, 1.7), WHITE, (-2.4, 3.2, 3.2)); box((2.1, 0.12, 1.4), SKYB, (-2.4, 3.18, 3.2)); box((0.08, 0.14, 1.4), WHITE, (-2.4, 3.16, 3.2)); [box((0.6, 0.12, 1.9), (0.98, 0.85, 0.4), (-2.4 + x * 1.25, 3.1, 3.2)) for x in (-1, 1)]
        for x in (1.6, 3.4): box((1.6, 0.7, 1.5), CAB, (x, 3.0, 4.3)); ball((0.1,) * 3, GOLD, (x + 0.55, 2.62, 3.8))
        if counter:
            box((9, 1.1, 1.1), CAB, (-1.2, 2.6, 0.55)); box((9.1, 1.2, 0.1), COUNTER, (-1.2, 2.6, 1.15)); [box((1.3, 0.05, 0.75), (0.88, 0.87, 0.82), (-4.8 + k * 1.5, 2.03, 0.5)) for k in range(6)]
            toaster((0.6, 2.5, 1.2), 0.9); cm = empty("cm", None, (-0.8, 2.55, 1.2)); box((0.55, 0.5, 0.9), INK, (0, 0.05, 0.45), cm); cyl(0.2, 0.3, (0.3, 0.16, 0.08), (0, -0.25, 0.25), cm, verts=10)

    def living(exp=0.8):
        reset(LWALL); bpy.context.scene.view_settings.exposure = exp; plane((30, 30), CARPET); box((20, 0.3, 7), LWALL, (0, 3.4, 3.5)); box((20, 0.32, 0.3), WHITE, (0, 3.38, 0.15)); [box((0.3, 14, 7), LWALL, (x, -2, 3.5)) for x in (-8, 8)]
        g = empty("couch", None, (0, 2.0, 0)); box((3.8, 1.2, 0.6), COUCH, (0, 0, 0.35), g); box((3.8, 0.4, 1.4), COUCH, (0, 0.5, 0.9), g); [box((0.4, 1.3, 0.95), COUCH, (x, 0, 0.5), g) for x in (-1.95, 1.95)]
        box((1.7, 0.06, 1.1), WOOD, (0, 3.2, 2.95)); box((1.5, 0.08, 0.9), SKYB, (0, 3.18, 2.95)); cone(0.45, 0, 0.6, GREEN, (0.2, 3.12, 2.85), verts=3); cyl(0.05, 1.9, METAL, (3.0, 2.2, 0.95)); cone(0.5, 0.25, 0.55, CREAM, (3.0, 2.2, 2.1), verts=10)

    def house_ext(loc=(0, 7, 0)):
        g = empty("house", None, loc); box((7, 4, 3), (0.95, 0.88, 0.7), (0, 0, 1.5), g); [box((7.6, 2.7, 0.2), (0.5, 0.25, 0.2), (0, y * 1.15, 3.75), g, rot=(R(-38 * y), 0, 0)) for y in (-1, 1)]; box((1.1, 0.1, 2.1), (0.3, 0.45, 0.6), (0, -2.02, 1.05), g); [box((1.2, 0.1, 1.0), SKYB, (x, -2.02, 1.8), g) for x in (-2.2, 2.2)]; return g

    def yard(exp=0.8):
        reset((0.2, 0.44, 0.75)); bpy.context.scene.view_settings.exposure = exp; plane((90, 90), GRASS)
        for x, y in ((-9, 12), (9, 13), (-13, 6), (13, 8)): cyl(0.25, 1.6, WOOD, (x, y, 0.8)); ball((3, 3, 3), GREEN, (x, y, 3))
        for x in range(-16, 17): box((0.7, 0.1, 1.3), WHITE, (x, 15, 0.65))

    def vol(loc, seed=0, rot=0):
        rnd = random.Random(seed); P = person("v%d" % seed, shirt=(0.98, 0.55, 0.1), pants=rnd.choice([(0.2, 0.25, 0.5), GRAY, (0.4, 0.35, 0.25)]), skin=rnd.choice([SKIN, (0.75, 0.5, 0.35), (0.55, 0.36, 0.24), (0.95, 0.75, 0.6)]), hat=None, belly=rnd.random() < 0.4, mustache=rnd.random() < 0.3,
                                          hair=rnd.choice([(0.2, 0.12, 0.05), (0.9, 0.75, 0.3), (0.05, 0.05, 0.05), (0.7, 0.2, 0.1), (0.6, 0.6, 0.6)]))
        [box((0.12, 0.62, 0.92), YEL, (x, 0, 0.38), P["torso"]) for x in (-0.28, 0.28)]; P["root"].location = loc; face(P, rot); return P

    def headtop(exp=0.85):
        """Macro set: the crown of the cap as a red island, sky all around."""
        reset((0.2, 0.44, 0.75)); bpy.context.scene.view_settings.exposure = exp; box((9, 7, 1.0), CAPR, (0, 0, -0.5)); box((7, 6, 0.3), CAPR, (0, -5.5, -1.3)); box((5, 0.1, 0.9), WHITE, (0, -3.52, -0.5)); text("DALE", 0.8, CAPR, (0, -3.6, -0.5)); ball((0.7, 0.7, 0.25), CAPR, (0, 2.4, 0.05))
        for k in range(6): x = -7 + k * 2.8; [ball((1.9, 1.0, 0.9), WHITE, (x + d, 12, 2.4 + (k % 3) * 1.2 + e)) for d, e in ((-0.8, 0), (0, 0.35), (0.8, 0))]
        ball((1.4,) * 3, YEL, (4.6, 14, 4.4))
        pl = empty("palm", None, (2.3, 1.6, 0)); bar((0, 0, 0), (0.1, 0, 2.2), 0.09, WOOD, pl); [cone(0.18, 0, 1.2, GREEN, (0.1 + 0.5 * math.cos(k * 1.05), 0.5 * math.sin(k * 1.05), 2.15), pl, rot=(R(100) * -math.sin(k * 1.05), R(100) * math.cos(k * 1.05), 0), verts=4) for k in range(6)]
        um = empty("um", None, (-1.7, 0.9, 0)); bar((0, 0, 0), (0, 0, 2.7), 0.05, WHITE, um); cone(1.3, 0.05, 0.6, YEL, (0, 0, 2.8), um, verts=8)
        lc = empty("lc", None, (-0.1, 0.6, 0)); [box((1.7, 0.16, 0.05), (LBLUE, WHITE)[k % 2], (0, -0.5 + k * 0.18, 0.5), lc) for k in range(6)]; [box((1.7, 0.05, 0.16), (LBLUE, WHITE)[k % 2], (0, 0.5 + k * 0.07, 0.62 + k * 0.17), lc) for k in range(7)]; [bar((x, -0.55, 0), (x, 0.5, 0.95), 0.04, METAL, lc) for x in (-0.88, 0.88)]; [bar((x, 0.55, 0), (x, -0.5, 0.6), 0.04, METAL, lc) for x in (-0.88, 0.88)]
        co = empty("co", None, (1.55, -0.3, 0)); box((0.9, 0.6, 0.5), RED, (0, 0, 0.27), co); box((0.94, 0.64, 0.12), WHITE, (0, 0, 0.58), co); beer((-0.15, 0, 0.64), 0.9, co); beer((0.15, 0.05, 0.64), 0.9, co)
        return co

    def beer(loc, s=1.0, parent=None):
        g = empty("beer", parent, loc); g.scale = (s,) * 3; cyl(0.11, 0.32, GOLD, (0, 0, 0.16), g, verts=10); cyl(0.09, 0.02, METAL, (0, 0, 0.33), g, verts=10); box((0.14, 0.02, 0.1), WHITE, (0, -0.105, 0.17), g); return g

    # ------------------------------------------------------------ shots
    if name == "search":
        living(); D = dale((0, -0.4, 0), 0); mad(D)
        for j, fr in enumerate(range(1, N, 12)): K(D["torso"], "rotation_euler", fr, (R(12), 0, R(35 if j % 2 else -35))); arms(D, fr, l=(95 if j % 2 else 30, 10), r=(30 if j % 2 else 95, 10)); K(D["neck"], "rotation_euler", fr, (R(10), 0, R(25 if j % 2 else -25)))
        its = [cushion((0, 0, 0), 0.7)[0], box((0.5, 0.35, 0.1), (0.3, 0.3, 0.7), (0, 0, 0)), box((0.25, 0.08, 0.6), INK, (0, 0, 0)), ball((0.4,) * 3, YEL, (0, 0, 0)), box((0.6, 0.5, 0.08), CREAM, (0, 0, 0))]
        for k, o in enumerate(its):
            a = 2 + int(k * N * 0.17); d = -1 if k % 2 else 1; K(o, "location", 1, (d * 0.5, 0.6, -2), "CONSTANT"); K(o, "location", a, (d * 0.6, 0.3, 1.2), "LINEAR"); K(o, "location", a + 7, (d * 1.2, 0.2, 2.9), "LINEAR"); K(o, "location", a + 15, (d * (1.4 + 0.12 * k), -0.4 - 0.25 * k, 0.1)); K(o, "rotation_euler", a, (0, 0, 0)); K(o, "rotation_euler", a + 15, (R(80), R(200 * d), 0))
        caps3("CAN'T FIND HIS\nREADING GLASSES", "FORTY\nGODDAMN MINUTES", None, (WHITE, RED, None), cuts=(0.52, 0.95))
        cam_key(c, 1, (0.3, -7.0, 2.8), (0, 0, 1.75), lens=28); cam_key(c, N, (0.1, -4.8, 2.7), (0, 0, 1.95), lens=28)

    elif name == "cereal":
        kitchen(); D = dale((-0.95, 0.2, 0), 35); C = cereal((0.8, -0.1, 0), 1.25, -15); expr(D, 1, eyes="closed"); K(D["neck"], "rotation_euler", 1, (R(10), 0, 0)); K(D["neck"], "rotation_euler", f(0.4), (R(18), 0, 0)); arms(D, 1, l=(10, 5), r=(55, 0))
        for j, fr in enumerate(range(f(0.42), N, 4)): K(C["legs"][1], "rotation_euler", fr, (R(-28 if j % 2 else 0), 0, 0))
        [bar((x * 0.42, -0.1, 0.6), (x * 0.72, -0.2, 0.42), 0.04, INK, C["body"]) or bar((x * 0.72, -0.2, 0.42), (x * 0.4, -0.22, 0.3), 0.04, INK, C["body"]) for x in (-1, 1)]; K(C["body"], "rotation_euler", f(0.4), (0, 0, 0)); K(C["body"], "rotation_euler", f(0.5), (0, R(-6), 0))
        caps3("THE BACK OF\nTHE CEREAL BOX", "TAPPING ITS FOOT", "LIKE AN\nIMPATIENT BITCH", (CEREAL, WHITE, RED), cuts=(0.42, 0.7))
        cam_key(c, 1, (0.4, -6.0, 2.5), (0, 0, 1.6), lens=28); cam_key(c, N, (0.2, -4.6, 2.2), (0.1, 0, 1.55), lens=28)

    elif name == "onhead":
        living(); D = dale((0, -0.6, 0), 0); C = cereal((-1.6, 0.6, 0), 1.0, 25); cu, cm = cushion((1.5, 1.6, 0.6), 0.9, -20); expr(D, 1, eyes="normal"); t2 = f(0.42)
        for x in (-1, 1):
            g = empty("arr", None, (x * 0.72, -0.8, 2.98)); box((0.5, 0.05, 0.14), YEL, (x * 0.2, 0, 0), g); cone(0.2, 0, 0.26, YEL, (-x * 0.16, 0, 0), g, rot=(0, R(-90 * x), 0), verts=3); appear_at(g, f(0.08)); [K(g, "location", fr, (x * (0.82 if j % 2 else 0.66), -0.8, 2.98)) for j, fr in enumerate(range(f(0.12), N, 6))]
        [K(D["neck"], "rotation_euler", fr, (0, 0, R(30 if j % 2 else -30))) for j, fr in enumerate(range(1, N, 16))]
        caps3("THE GLASSES", "EVERYBODY\nCAN SEE THEM", None, (YEL, WHITE, None), cuts=(0.42, 0.95))
        cam_key(c, 1, (0.1, -3.4, 3.1), (0, -0.6, 2.75), lens=30); cam_key(c, t2, (0.1, -3.2, 3.1), (0, -0.6, 2.75), lens=30, kind="CONSTANT"); cam_key(c, t2 + 1, (0.0, -5.6, 2.7), (0, 0, 2.0), lens=28); cam_key(c, N, (0.0, -5.0, 2.7), (0, 0, 2.0), lens=28)

    elif name == "cushion":
        living(); D = dale((-0.85, 0.2, 0), 45); mad(D); cu, cm = cushion((0.75, 1.5, 0.62), 1.1, -20); t2 = f(0.36); mouth_go(cm, 3, t2, rate=4); hop(cu, 1, t2, h=0.08, rate=5); talk(D, t2 + 3, f(0.95)); arms(D, 1, l=(5, 5), r=(5, 5)); arms(D, t2, l=(5, 5), r=(5, 5)); [arms(D, fr, l=(5, 5), r=(95 if j % 2 else 72, 5)) for j, fr in enumerate(range(t2 + 6, f(0.84), 8))]
        a = f(0.86); arms(D, a, l=(5, 5), r=(60, 5)); arms(D, a + 5, l=(5, 5), r=(100, 15)); K(cu, "scale", a + 2, (1.1,) * 3); K(cu, "scale", a + 6, (1.25, 1.1, 0.75)); K(cu, "scale", a + 12, (1.1,) * 3)
        caps3("THEY'RE ON\nYOUR HEAD", "MIND YOUR OWN\nGODDAMN BUSINESS", "YOU LUMPY\nASSHOLE", (CUSH, WHITE, RED), cuts=(0.36, 0.76))
        cam_key(c, 1, (0.4, -4.0, 2.4), (0.0, 1.2, 1.6), lens=28); cam_key(c, N, (0.1, -4.6, 2.5), (-0.15, 0.6, 1.75), lens=28)

    elif name == "meatloaf":
        kitchen(counter=False); fr_ = empty("fridge", None, (0.7, 1.9, 0)); box((2.0, 0.1, 3.9), METAL, (0, 0.75, 1.95), fr_); [box((0.1, 1.5, 3.9), METAL, (x, 0, 1.95), fr_) for x in (-1.0, 1.0)]; [box((2.0, 1.5, 0.1), METAL, (0, 0, z), fr_) for z in (0.05, 3.9)]; box((1.85, 0.05, 3.7), (0.92, 0.97, 1.0), (0, 0.68, 1.95), fr_); [box((1.9, 1.3, 0.05), (0.8, 0.9, 0.95), (0, 0.05, z), fr_) for z in (0.95, 1.6, 2.75)]
        for x, z, col, r in ((-0.6, 2.95, GREEN, 0.14), (-0.3, 2.95, RED, 0.12), (0.5, 2.95, WHITE, 0.2), (-0.5, 1.15, YEL, 0.18), (0.4, 1.15, LBLUE, 0.2)): cyl(r, 0.45, col, (x, 0.2, z + 0.05), fr_, verts=10)
        ml = empty("ml", fr_, (0, -0.25, 1.63)); box((1.35, 0.7, 0.06), WHITE, (0, 0, 0.03), ml); box((1.15, 0.55, 0.55), MEAT, (0, 0, 0.33), ml); box((1.17, 0.4, 0.12), RED, (0, 0, 0.62), ml); [ball((0.18, 0.1, 0.24), RED, (x, -0.26, 0.55), ml) for x in (-0.42, 0.46)]; mm = facebits(ml, (0, -0.29, 0.36), s=0.8); [box((0.2, 0.03, 0.04), BLACK, (x * 0.14, -0.31, 0.52 + (0.03 if x > 0 else 0)), ml, rot=(0, R(-12), 0)) for x in (-1, 1)]
        dr = empty("door", fr_, (1.05, -0.8, 0)); box((2.1, 0.14, 3.9), METAL, (-1.05, 0, 1.95), dr); box((0.08, 0.12, 1.0), GRAY, (-1.9, -0.12, 2.2), dr); [box((0.35, 0.03, 0.35), (YEL, PINK, LBLUE)[k], (-1.3 + k * 0.45, -0.09, 2.6 - 0.2 * k), dr) for k in range(3)]
        sl = f(0.66); K(dr, "rotation_euler", 1, (0, 0, R(120))); K(dr, "rotation_euler", sl - 4, (0, 0, R(120))); K(dr, "rotation_euler", sl + 1, (0, 0, 0)); [K(fr_, "rotation_euler", sl + 1 + j * 2, (0, R((2, -2, 1, 0)[j]), 0)) for j in range(4)]
        D = dale((-1.15, 0.0, 0), 55); arms(D, 1, l=(5, 5), r=(20, 10)); arms(D, sl - 8, l=(5, 5), r=(20, 10)); arms(D, sl, l=(5, 5), r=(100, 20)); arms(D, N, l=(5, 5), r=(90, 10)); mouth_go(mm, f(0.24), f(0.52), rate=4); hop(ml, f(0.42), f(0.56), h=0.1, rate=5)
        caps3("LEFTOVER\nMEATLOAF", "BUDDY,\nLOOK UP", "SMUG-ASS\nMEATLOAF", (MEAT if False else (0.85, 0.5, 0.35), WHITE, RED), cuts=(0.25, 0.6))
        cam_key(c, 1, (0.0, -5.2, 2.7), (-0.15, 1.0, 1.9), lens=28); cam_key(c, sl - 6, (0.1, -4.4, 2.6), (-0.05, 1.2, 1.95), lens=28); cam_key(c, N, (0.1, -4.8, 2.7), (0, 1.0, 1.95), lens=28)

    elif name == "mirror":
        reset((0.6, 0.72, 0.85)); bpy.context.scene.view_settings.exposure = 0.85; BW = (0.72, 0.84, 0.9); box((14, 0.2, 9), BW, (0, 2, 3)); [box((14, 0.04, 0.03), WHITE, (0, 1.89, z * 0.6)) for z in range(0, 12)]; [box((0.03, 0.04, 9), WHITE, (x * 0.7, 1.89, 3)) for x in range(-9, 10)]
        box((3.4, 1.0, 0.25), WHITE, (0, 1.4, 1.05)); cyl(0.06, 0.4, METAL, (0, 1.6, 1.35)); cyl(0.12, 0.35, RED, (1.2, 1.4, 1.35)); [box((0.03, 0.03, 0.35), col, (1.2 + d, 1.4, 1.6)) for d, col in ((-0.05, LBLUE), (0.05, PINK))]
        mr = empty("mir", None, (0, 1.8, 2.5)); box((2.5, 0.1, 2.7), GOLD, (0, 0, 0), mr); box((2.25, 0.12, 2.45), (0.82, 0.92, 0.97), (0, 0, 0), mr)
        rf = dale((0, 1.65, 0.27), 0); rf["root"].scale = (0.9, 0.12, 0.9); [K(l, "scale", 1, (0, 0, 0)) for l in rf["legs"]]
        D = dale((0.0, -2.3, 0), 180); D["root"].location = (-0.55, -1.0, 0); face(D, 160)
        br = [box((0.55, 0.12, 0.13), BROWN, (x * 0.6, -0.12, 1.5), mr) for x in (-1, 1)]; a = f(0.33); b = f(0.64)
        for j, fr in enumerate(range(a, b, 7)): [K(o, "location", fr, (x * 0.6, -0.12, 1.5 + (0.22 if (j + (x > 0)) % 2 else 0))) for o, x in zip(br, (-1, 1))]; [K(o, "rotation_euler", fr, (0, R(x * (18 if j % 2 else -18)), 0)) for o, x in zip(br, (-1, 1))]
        ar = empty("arr", None, (0.95, 1.55, 2.97)); box((0.4, 0.05, 0.12), YEL, (0.18, 0, 0), ar); cone(0.18, 0, 0.24, YEL, (-0.12, 0, 0), ar, rot=(0, R(-90), 0), verts=3); appear_at(ar, f(0.12)); hide_from(ar, f(0.34)); talk(rf, b + 4, f(0.96)); arms(D, b, l=(5, 5), r=(5, 5)); [arms(D, fr, l=(5, 5), r=(95 if j % 2 else 75, 0)) for j, fr in enumerate(range(b + 6, N, 8))]
        caps3("RIGHT THERE", "A WHOLE THING WITH\nITS EYEBROWS", "YOU SHINY PRICK", (YEL, WHITE, RED), cuts=(0.33, 0.66))
        cam_key(c, 1, (0.9, -4.8, 3.0), (0.0, 1.6, 2.5), lens=28); cam_key(c, N, (0.6, -3.9, 3.0), (0.0, 1.6, 2.6), lens=28)

    elif name == "goose":
        kitchen(counter=False); dw = f(0.12); box((2.0, 0.1, 3.6), (0.5, 0.3, 0.2), (0.9, 3.2, 1.8)); box((0.95, 0.12, 1.15), INK, (0.9, 3.16, 0.6)); fl = empty("flap", None, (0.9, 3.05, 1.15)); box((0.9, 0.05, 1.05), CREAM, (0, 0, -0.52), fl); text("CAT", 0.25, RED, (0, -0.04, -0.4), fl); ball((0.14,) * 3, GOLD, (0.2, 3.1, 1.8))
        G = goose_clip((0.9, 3.6, 0), 0, 1.5); g = G["root"]; st = f(0.2); K(g, "location", 1, (0.9, 3.7, 0), "LINEAR"); K(g, "location", st, (0.75, 0.4, 0), "LINEAR"); [K(g, "rotation_euler", fr, (0, R(7 if j % 2 else -7), 0)) for j, fr in enumerate(range(1, st, 4))]; K(g, "rotation_euler", st + 1, (0, 0, R(-20)))
        K(fl, "rotation_euler", 1, (R(-10), 0, 0)); K(fl, "rotation_euler", 6, (R(-75), 0, 0)); K(fl, "rotation_euler", st, (R(20), 0, 0)); K(fl, "rotation_euler", st + 8, (0, 0, 0)); honk(G, f(0.45), f(0.72), rate=5); K(G["clip"], "location", f(0.24), (0.36, -0.35, 0.5)); K(G["clip"], "location", f(0.32), (0.3, -0.45, 0.72))
        bd = sign("CITY OF\nON YOUR HEAD", (0.8, 0.3, 2.35), size=(1.9, 0.06, 0.7), color=WHITE, tcol=INK, tsize=0.26); appear_at(bd, f(0.45)); hide_from(bd, f(0.74))
        D = dale((-1.0, -0.2, 0), 40); th = f(0.84); arms(D, 1, l=(5, 5), r=(5, 5)); arms(D, th - 10, l=(5, 5), r=(5, 5)); arms(D, th - 3, l=(5, 5), r=(170, -10)); arms(D, th + 2, l=(5, 5), r=(80, 0))
        sp = empty("slip", None, (0, 0, 0)); box((0.3, 0.6, 0.12), PINK, (0, 0, 0), sp); box((0.32, 0.3, 0.2), PINK, (0, -0.15, 0.1), sp); K(sp, "location", 1, (-0.4, -0.3, -3), "CONSTANT"); K(sp, "location", th - 3, (-0.5, -0.2, 2.9), "LINEAR"); K(sp, "location", th + 5, (0.7, 0.1, 1.3), "LINEAR"); K(sp, "location", N, (1.6, 0.2, 0.1), "LINEAR"); K(sp, "rotation_euler", th - 3, (0, 0, 0)); K(sp, "rotation_euler", N, (R(400), 0, R(200)))
        K(g, "location", th + 4, (0.75, 0.4, 0), "LINEAR"); K(g, "location", th + 9, (1.0, 0.8, 0.8), "LINEAR"); K(g, "location", N, (1.1, 1.0, 0), "LINEAR"); sparks(th + 5, th + 18, (0.75, 0.2, 1.3), n=14, color=WHITE, spread=1.4, size=0.1)
        caps3("A GOOSE WITH\nA CLIPBOARD", "FROM THE CITY", "THROWS A\nSLIPPER", (WHITE, LBLUE, PINK), cuts=(0.33, 0.8))
        cam_key(c, 1, (0.9, -3.6, 2.0), (0.7, 2.0, 1.1), lens=28); cam_key(c, st, (0.0, -5.0, 2.3), (-0.15, 0.4, 1.55), lens=28); cam_key(c, N, (0.0, -4.9, 2.4), (-0.1, 0.4, 1.6), lens=28)

    elif name == "party":
        yard(); house_ext((0, 11, 0)); t2 = f(0.27); D = dale((0, -1.5, 0), 180); D["root"].location = (0, -2.2, 0); V = []
        for k in range(14): row = k // 7; P = vol((-4.2 + (k % 7) * 1.4 + 0.5 * row, 5.0 + 1.6 * row, 0), k); V.append(P); walk(P, 1, N, tuple(P["root"].location), (P["root"].location[0], 1.4 + 1.6 * row, 0), step=8); arms(P, 1, l=(5, 38), r=(5, 38)); [K(P["arms"][s], "rotation_euler", fr, (0, R(38 if s == 0 else -38), 0)) for s in (0, 1) for fr in range(1, N + 8, 8)]
        for k, P in enumerate(V): x = P["root"].location[0]; K(P["neck"], "rotation_euler", f(0.7), (0, 0, 0)); K(P["neck"], "rotation_euler", f(0.76), (R(-6), 0, R(max(-35, min(35, -x * 9))))); expr(P, f(0.74), eyes="wide")
        sign("SEARCH PARTY", (0, 10.0 - 1.2, 3.4), size=(4.6, 0.1, 0.8), color=(0.98, 0.55, 0.1), tcol=WHITE, tsize=0.6)
        arms(D, 1, l=(5, 5), r=(5, 5)); K(D["neck"], "rotation_euler", 1, (0, 0, R(-20))); K(D["neck"], "rotation_euler", f(0.4), (0, 0, R(20))); K(D["root"], "rotation_euler", f(0.68), (0, 0, R(180))); K(D["root"], "rotation_euler", f(0.78), (0, 0, R(360)))
        caps3("A SEARCH PARTY", "200 VOLUNTEERS,\nHOLDING HANDS", "ALL STARING\nAT HIS HEAD", ((0.98, 0.6, 0.15), WHITE, YEL), cuts=(0.24, 0.62))
        cam_key(c, 1, (0.3, -9.4, 3.8), (0, 2, 1.9), lens=28); cam_key(c, f(0.68), (0.2, -8.2, 3.4), (0, 1, 1.9), lens=28); cam_key(c, N, (0.0, -6.4, 2.8), (0, -1, 2.05), lens=28)

    elif name == "copter":
        yard(0.85); house_ext((0, 6, 0)); D = dale((-0.4, 1.5, 0), 0); [K(D["root"], "rotation_euler", fr, (0, 0, R(50 if j % 2 else -50))) for j, fr in enumerate(range(1, N, 16))]; hc = empty("hc", None, (0, 0, 0)); HB = (0.2, 0.35, 0.8); ball((2.4, 1.6, 1.5), HB, (0, 0, 0), hc, sub=2); ball((1.2, 1.5, 1.1), LENS, (-0.75, -0.05, 0.12), hc, sub=2); box((2.6, 0.25, 0.3), HB, (2.1, 0, 0.25), hc); box((0.4, 0.1, 0.9), WHITE, (3.3, 0, 0.55), hc); text("NEWS 9", 0.42, WHITE, (0.55, -0.82, 0.0), hc); cyl(0.07, 0.5, INK, (0, 0, 0.9), hc); rt = empty("rt", hc, (0, 0, 1.15)); [box((4.6, 0.18, 0.04), INK, (0, 0, 0), rt, rot=(0, 0, R(a))) for a in (0, 90)]; [bar((-1, y, -0.95), (1, y, -0.95), 0.05, METAL, hc) for y in (-0.6, 0.6)]
        K(rt, "rotation_euler", 1, (0, 0, 0), "LINEAR"); K(rt, "rotation_euler", N, (0, 0, R(55 * N)), "LINEAR"); RP = person("rep", shirt=WHITE, pants=INK, hat=None, belly=False, mustache=False, hair=(0.85, 0.7, 0.3), tie=RED); RP["root"].parent = hc; RP["root"].location = (0.0, -0.75, -1.25); RP["root"].scale = (0.72,) * 3; [K(l, "scale", 1, (0, 0, 0)) for l in RP["legs"]]; mc = empty("mic", RP["hands"][0], (0, -0.1, -0.05)); bar((0, 0, -0.15), (0, 0, 0.1), 0.05, INK, mc); arms(RP, 1, l=(115, 25), r=(60, -20)); talk(RP, f(0.28), f(0.68))
        ht = f(0.76)
        for j in range(9): a = j / 8 * 1.3 + 0.2; K(hc, "location", 1 + int(j * (ht - 2) / 8), (1.9 * math.cos(a * 2.2 + 1.2), 1.2 + 1.2 * math.sin(a * 2.2), 4.3 + 0.12 * (j % 2)), "LINEAR"); K(hc, "rotation_euler", 1 + int(j * (ht - 2) / 8), (0, R(-6), R(10 * math.sin(j))))
        X = 60; box((9, 0.2, 7), (0.12, 0.18, 0.45), (X, 3, 3)); sign("NEWS 9", (X, 2.8, 3.05), size=(2.6, 0.08, 0.8), color=RED, tsize=0.6); box((3.6, 1.0, 1.3), (0.3, 0.32, 0.4), (X, 0, 0.65)); box((3.7, 1.1, 0.08), WHITE, (X, 0, 1.33)); B = person("bob", shirt=(0.2, 0.2, 0.28), pants=INK, hat=None, belly=False, mustache=True, hair=(0.6, 0.6, 0.62), tie=GOLD); B["root"].location = (X, 0.8, 0); sign("BOB", (X, -0.56, 0.75), size=(1.0, 0.06, 0.4), color=GOLD, tcol=INK, tsize=0.32); expr(B, ht, eyes="wide"); talk(B, ht + 6, f(0.96)); arms(B, 1, l=(60, 10), r=(60, 10)); [box((0.5, 0.3, 0.02), WHITE, (X + d, -0.1, 1.39)) for d in (-0.5, 0.4)]
        caps3("NEWS HELICOPTER", "BOB, I CAN SEE THEM\nFROM UP HERE", "HOLY SHIT", (WHITE, YEL, RED), cuts=(0.28, 0.76))
        cam_key(c, 1, (0.6, -8.6, 3.0), (0.2, 2, 3.0), lens=26); cam_key(c, ht - 1, (0.2, -7.0, 3.6), (0.2, 2, 3.2), lens=26, kind="CONSTANT"); cam_key(c, ht, (X, -4.4, 2.4), (X, 0.6, 1.9), lens=28); cam_key(c, N, (X, -3.4, 2.4), (X, 0.6, 2.05), lens=28)

    elif name == "top":
        headtop(); g, M = glasses(None, (-0.1, 0.42, 1.0), 2.0, faces=True, rot=(R(-22), 0, 0), temples=False); beer((0.75, 0.05, 0.62), 0.9)
        [K(g, "location", fr, (-0.1, 0.42, 1.0 + (0.04 if j % 2 else 0))) for j, fr in enumerate(range(1, N, 18))]; [bar((x * 0.45 - 0.1, 0.1, 0.66), (x * 0.45 - 0.1, -0.75, 0.6), 0.05, INK) for x in (-1, 1)]; [box((0.22, 0.14, 0.32), PINK, (x * 0.45 - 0.1, -0.8, 0.7)) for x in (-1, 1)]
        caps3("ON TOP OF\nHIS HEAD", "A LAWN CHAIR.\nA COOLER.", "ON VACATION THIS\nWHOLE FUCKING TIME", (WHITE, LBLUE, YEL), cuts=(0.36, 0.64))
        cam_key(c, 1, (0.6, -13.0, 4.6), (0, 0, 1.2), lens=28); cam_key(c, f(0.4), (0.4, -7.6, 3.0), (0.1, 0.3, 1.5), lens=28); cam_key(c, N, (0.2, -5.2, 2.3), (0.2, 0.3, 1.5), lens=28)

    elif name == "lenses":
        headtop(); g, M = glasses(None, (-0.1, 0.42, 1.0), 2.0, faces=True, rot=(R(-22), 0, 0), temples=False); t2 = f(0.36); mouth_go(M[0], 3, t2, rate=4); mouth_go(M[1], t2 + 2, f(0.94), rate=4); K(g, "rotation_euler", 1, (R(-22), R(4), 0)); K(g, "rotation_euler", t2, (R(-22), R(4), 0)); K(g, "rotation_euler", t2 + 6, (R(-22), R(-5), 0)); [K(g, "location", fr, (-0.1, 0.42, 1.0 + (0.05 if j % 2 else 0))) for j, fr in enumerate(range(1, N, 6))]
        [bar((x * 0.45 - 0.1, 0.1, 0.66), (x * 0.45 - 0.1, -0.75, 0.6), 0.05, INK) for x in (-1, 1)]; [box((0.22, 0.14, 0.32), PINK, (x * 0.45 - 0.1, -0.8, 0.7)) for x in (-1, 1)]; b_ = beer((0.95, -0.1, 0.65), 1.0); K(b_, "location", f(0.6), (0.95, -0.1, 0.65)); K(b_, "location", f(0.72), (0.8, -0.1, 1.05)); K(b_, "rotation_euler", f(0.6), (0, 0, 0)); K(b_, "rotation_euler", f(0.74), (0, R(-60), 0))
        caps3("SHOULD WE\nTELL HIM?", "HELL NO", "BEST WEEK\nOF MY LIFE", (LBLUE, RED, YEL), cuts=(0.36, 0.58))
        cam_key(c, 1, (0.1, -4.4, 1.9), (0.0, 0.3, 1.35), lens=28); cam_key(c, N, (0.0, -3.4, 1.75), (0.0, 0.3, 1.3), lens=28)

    elif name == "drawer":
        kitchen(); D = dale((-0.55, 0.15, -0.55), 25); [setattr(l, "rotation_euler", (R(70), 0, 0)) for l in D["legs"]]; db = empty("db", None, (0.75, 0.35, 0)); box((1.7, 1.2, 1.2), CAB, (0, 0.6, 0.6), db); box((1.8, 1.3, 0.1), COUNTER, (0, 0.6, 1.25), db); dw = empty("dw", db, (0, -0.35, 0.85)); box((1.4, 0.9, 0.04), WOOD, (0, 0, -0.12), dw); [box((0.05, 0.9, 0.3), WOOD, (x, 0, 0), dw) for x in (-0.7, 0.7)]; box((1.5, 0.07, 0.4), CAB, (0, -0.47, 0.02), dw); cyl(0.05, 0.4, GOLD, (0, -0.54, 0.02), dw, rot=(0, R(90), 0)); text("JUNK", 0.17, INK, (0.45, -0.52, 0.02), dw, extrude=0.005)
        for k in range(24): rr = random.Random(k); cyl(0.05, 0.24, (INK, GOLD, RED)[k % 3], (rr.uniform(-0.6, 0.6), rr.uniform(-0.35, 0.35), rr.uniform(-0.05, 0.12)), dw, rot=(R(90), 0, rr.uniform(0, 3)), verts=8)
        drips(D["neck"], [(-0.18, -0.42, 0.36), (0.18, -0.42, 0.36)], 1, f(0.6), fall=0.8, size=0.08); fd = f(0.62); K(D["neck"], "rotation_euler", 1, (R(28), 0, 0)); [arms(D, fr, l=(60 if j % 2 else 80, -5), r=(85 if j % 2 else 60, 5)) for j, fr in enumerate(range(1, fd, 6))]; arms(D, fd + 6, l=(50, -5), r=(120, 5)); K(D["neck"], "rotation_euler", fd, (R(28), 0, 0)); K(D["neck"], "rotation_euler", fd + 8, (0, 0, R(5))); expr(D, 1, eyes="closed", mouth="open"); expr(D, fd, eyes="wide")
        og, _ = glasses(None, (0, 0, 0), 1.1, col=TORT); K(og, "location", 1, (0.6, 0.0, 0.7), "CONSTANT"); K(og, "location", fd, (0.6, -0.1, 1.0)); K(og, "location", fd + 10, (0.42, -0.55, 1.95)); K(og, "rotation_euler", fd, (0, R(40), 0)); K(og, "rotation_euler", fd + 10, (0, R(-8), R(10))); [box((0.02, 0.05, 0.16), WHITE, (0.21 + 0.03 * k, -0.04, 0.02 * k), og, rot=(0, R(40), 0)) for k in (0, 1)]; sparks(fd + 8, fd + 22, (0.42, -0.6, 2.0), n=12, color=YEL, spread=1.0, size=0.07)
        caps3("CRYING INTO THE\nJUNK DRAWER", "AN OLD PAIR", "UNDER THE DEAD\nBATTERIES", (LBLUE, YEL, WHITE), cuts=(0.52, 0.76))
        cam_key(c, 1, (0.5, -4.8, 2.5), (0.1, 0, 1.25), lens=28); cam_key(c, N, (0.3, -3.8, 2.4), (0.1, 0, 1.45), lens=28)

    elif name == "toaster":
        t2 = f(0.3); kitchen(); D = dale((0, -0.8, 0), 0, old=True); og = D["old"]; K(og, "location", 1, (0.3, -0.9, -0.1)); K(og, "location", f(0.1), (0, -0.44, 0.4)); arms(D, 1, l=(70, -10), r=(70, -10)); arms(D, f(0.08), l=(125, 25), r=(125, 25)); arms(D, f(0.18), l=(10, 5), r=(10, 5)); expr(D, f(0.14), eyes="wide")
        # toaster close-up, far from the kitchen
        X = 50; box((8, 5, 0.2), COUNTER, (X, 0, -0.1)); box((8, 0.2, 7), KWALL, (X, 2.4, 3)); tg = toaster((X, 0.6, 0), 3.0); box((2.7, 0.06, 1.5), (0.86, 0.9, 0.94), (X, -0.17, 1.12)); rf = dale((X, -0.22, -1.5), 0, old=True); rf["root"].scale = (1.45, 0.06, 1.2); box((3.1, 0.3, 0.4), INK, (X, -0.32, 0.18)); box((8, 0.2, 5), CAB, (X, -2.5, -2.6)); [K(l, "scale", 1, (0, 0, 0)) for l in rf["legs"]]; rf["hips"].location = (0, 0, 0.9); expr(rf, 1, eyes="wide"); pt = f(0.38)
        for d in (-0.3, 0.3): t_ = box((1.5, 0.22, 0.9), (0.85, 0.6, 0.3), (X, 0.6 + d, 1.6)); K(t_, "location", pt, (X, 0.6 + d, 1.4)); K(t_, "location", pt + 4, (X, 0.6 + d, 2.6)); K(t_, "location", pt + 9, (X, 0.6 + d, 2.2))
        for k, (z, tx) in enumerate(((1.08, "ONE"), (1.72, "TWO"))): ag = empty("ag", None, (X + 0.92, -0.5, z)); box((0.3, 0.05, 0.1), YEL, (0.12, 0, 0), ag); cone(0.14, 0, 0.2, YEL, (-0.12, 0, 0), ag, rot=(0, R(-90), 0), verts=3); text(tx, 0.2, YEL, (0.12, 0, 0.2), ag); appear_at(ag, f(0.62 + 0.14 * k))
        [K(rf["neck"], "rotation_euler", fr, (0, R(5 if j % 2 else -5), 0)) for j, fr in enumerate(range(t2, N, 14))]
        caps3("HE CAN\nFINALLY SEE", "A MAN IN TWO\nPAIRS OF GLASSES", "LIKE A\nGODDAMN IDIOT", (WHITE, YEL, RED), cuts=(0.3, 0.84))
        cam_key(c, 1, (0.2, -5.0, 2.6), (0, -0.6, 2.0), lens=28); cam_key(c, t2 - 1, (0.1, -4.0, 2.5), (0, -0.6, 2.1), lens=28, kind="CONSTANT"); cam_key(c, t2, (X + 0.2, -6.2, 2.2), (X, 0, 1.5), lens=28); cam_key(c, N, (X + 0.1, -4.6, 1.8), (X, 0, 1.45), lens=28)

    elif name == "grab":
        kitchen(); D = dale((0, -0.6, 0), 0, old=True); gr = f(0.42); talk(D, 3, f(0.3)); arms(D, 1, l=(10, 5), r=(10, 5)); arms(D, gr - 7, l=(10, 5), r=(10, 5)); arms(D, gr, l=(10, 5), r=(165, 30)); arms(D, gr + 8, l=(10, 5), r=(95, -20)); u = D["up"]; K(u, "location", gr, (0, -0.3, 1.0)); K(u, "location", gr + 8, (0.65, -0.95, 0.55)); K(D["neck"], "rotation_euler", 1, (0, 0, 0)); K(D["neck"], "rotation_euler", f(0.1), (R(-14), 0, 0)); K(D["neck"], "rotation_euler", f(0.3), (0, 0, 0)); expr(D, 1, eyes="closed"); expr(D, f(0.3), eyes="normal")
        z0 = 2.8; lc = empty("lc", None, (-0.2, -0.6, z0)); box((0.22, 0.2, 0.03), LBLUE, (0, 0, 0.08), lc); box((0.22, 0.03, 0.2), LBLUE, (0, 0.1, 0.17), lc); co = empty("co", None, (0.18, -0.6, z0)); box((0.24, 0.16, 0.14), RED, (0, 0, 0.07), co); box((0.25, 0.17, 0.04), WHITE, (0, 0, 0.16), co); um = empty("um", None, (-0.35, -0.5, z0)); bar((0, 0, 0), (0, 0, 0.4), 0.012, WHITE, um); cone(0.2, 0.01, 0.1, YEL, (0, 0, 0.42), um, verts=8)
        for o, e, z1 in ((lc, (-1.2, -1.2, 0.1), 3.5), (co, (0.85, -1.6, 0.15), 3.7), (um, (-1.0, -0.4, 0.1), 3.6)):
            p = tuple(o.location); K(o, "location", gr, p, "LINEAR"); K(o, "location", gr + 9, ((p[0] + e[0]) / 2, (p[1] + e[1]) / 2, z1)); K(o, "location", gr + 22, e); K(o, "rotation_euler", gr, (0, 0, 0), "LINEAR"); K(o, "rotation_euler", gr + 22, (R(200), R(320), 0), "LINEAR")
        for k in range(34):
            rr = random.Random(k); b_ = beer((0.2, -0.6, z0), 0.42); a = gr + 4 + k // 4; ex, ey = rr.uniform(-1.7, 1.7), rr.uniform(-2.4, -0.6); K(b_, "scale", a - 1, (0, 0, 0), "CONSTANT"); K(b_, "scale", a, (0.42,) * 3, "CONSTANT"); K(b_, "location", a, (0.2, -0.7, z0 + 0.3), "LINEAR"); K(b_, "location", a + 8, (ex * 0.6, ey, z0 + rr.uniform(0.2, 0.9)), "LINEAR"); K(b_, "location", a + 20, (ex, ey, 0.06), "LINEAR"); K(b_, "rotation_euler", a, (0, 0, 0), "LINEAR"); K(b_, "rotation_euler", a + 20, (R(90), R(rr.uniform(200, 600)), rr.uniform(0, 3)), "LINEAR")
        caps3("OH, FOR\nFUCK'S SAKE", "GRABS THEM", "TINY BEER\nEVERYWHERE", (RED, WHITE, GOLD), cuts=(0.36, 0.72))
        cam_key(c, 1, (0.1, -4.6, 2.7), (0, -0.6, 2.1), lens=28); cam_key(c, gr, (0.1, -4.8, 2.7), (0, -0.6, 2.1), lens=28); cam_key(c, N, (0.1, -5.8, 2.9), (0, -0.8, 1.7), lens=28)

    elif name == "reads":
        kitchen(); D = dale((0, -0.2, 0), 0, up=False, old=True); C = cereal((0.0, 0, 0), 0.75, 0, legs=False); C["root"].parent = D["torso"]; C["root"].location = (0, -0.98, 0.0); box((0.64, 0.02, 0.94), YEL, (0, 0, 0)).scale = (0, 0, 0); arms(D, 1, l=(72, -12), r=(72, -12)); K(D["neck"], "rotation_euler", 1, (R(16), 0, 0)); [K(D["neck"], "rotation_euler", fr, (R(18), 0, R(6 if j % 2 else -6))) for j, fr in enumerate(range(4, f(0.62), 12))]; K(D["neck"], "rotation_euler", f(0.72), (0, 0, 0)); t2 = f(0.24); t3 = f(0.64)
        X = 40; box((8, 0.2, 8), KWALL, (X, 3, 3)); box((8, 5, 0.2), COUNTER, (X, 0.4, 0.2)); box((8, 0.2, 5), CAB, (X, -2.1, -2.3)); C2 = cereal((X, 0, 0.3), 2.0, -6, legs=False, back=True); [ball((0.32,) * 3, SKIN, (X + x * 0.92, -0.3, 1.2)) for x in (-1, 1)]
        sm = [box((0.05, 0.04, 0.1), MOUTH, (x * 0.13, -0.42, 0.1), D["neck"]) for x in (-1, 1)]; [appear_at(o, f(0.74), pop=False) for o in sm]
        caps3("READS THE BOX", "PART OF A\nCOMPLETE BREAKFAST", "WELL, SHIT.\nTHAT'S NICE.", (WHITE, CEREAL, YEL), cuts=(0.24, 0.64))
        cam_key(c, 1, (0.2, -4.8, 2.5), (0, -0.2, 1.9), lens=28); cut(t2, (0.2, -4.6, 2.5), (0, -0.2, 1.9), 28, (X, -4.6, 1.9), (X, 0, 1.7), 28); cut(t3, (X, -3.7, 1.8), (X, 0, 1.6), 28, (0.1, -4.2, 2.5), (0, -0.2, 2.0), 28); cam_key(c, N, (0.0, -3.6, 2.5), (0, -0.2, 2.05), lens=28)

    elif name == "claps":
        kitchen(counter=False); D = dale((-0.1, 0.4, 0), 0, up=False, old=True); G = goose_clip((0.9, -0.9, 0), -15, 1.4); V = [vol((-3.0 + (k % 5) * 1.5 + 0.4 * (k // 5), 1.7 + 0.9 * (k // 5), 0), k) for k in range(8)]
        for k, P in enumerate(V): [arms(P, fr, l=(78, -8 if (j + k) % 2 else -38), r=(78, -8 if (j + k) % 2 else -38)) for j, fr in enumerate(range(1 + k % 3, N, 5))]; expr(P, 1, mouth="open")
        arms(D, 1, l=(10, 5), r=(75, -20)); u, _ = glasses(D["hands"][1], (0, -0.1, -0.05), 0.8, rot=(R(80), 0, 0)); w = G["wing"]; sg = f(0.6); K(G["neck"], "rotation_euler", sg - 6, (0, 0, 0)); K(G["neck"], "rotation_euler", sg, (R(28), 0, R(30))); pn = bar((0, 0, 0), (0.12, -0.1, 0.3), 0.02, RED, G["clip"]); [K(pn, "location", fr, (0.05 + 0.08 * (j % 2), -0.1, -0.02 - 0.01 * j)) for j, fr in enumerate(range(sg, f(0.9), 3))]
        st = text("OK", 0.22, RED, (0, -0.05, -0.1), G["clip"], rot=(R(90), R(-15), 0), extrude=0.01); appear_at(st, f(0.86)); confetti(2, N, (0, 0.5, 0), n=40, h=4.5)
        caps3("THE SEARCH PARTY\nCLAPS", "THE GOOSE\nSIGNS OFF", None, ((0.98, 0.6, 0.15), WHITE, None), cuts=(0.44, 0.95))
        cam_key(c, 1, (0.2, -6.0, 2.8), (0, 0.8, 1.8), lens=28); cam_key(c, f(0.45), (0.2, -5.4, 2.7), (0, 0.6, 1.75), lens=28); cam_key(c, N, (0.9, -4.7, 2.1), (0.65, -0.6, 1.5), lens=28)

    elif name == "coffee":
        kitchen(); D = dale((0, -0.6, 0), 0, up=True, old=True); u, o = D["up"], D["old"]; K(u, "location", 1, (0.62, -1.0, 0.0)); K(u, "location", f(0.22), (0.62, -1.0, 0.0)); K(u, "location", f(0.4), (0, -0.3, 1.0)); K(o, "location", 1, (0, -0.44, 0.4)); K(o, "location", f(0.28), (0, -0.44, 0.4)); K(o, "location", f(0.42), (0, -0.44, 0.84)); K(o, "rotation_euler", f(0.28), (0, 0, 0)); K(o, "rotation_euler", f(0.42), (R(-14), 0, 0))
        arms(D, 1, l=(10, 5), r=(75, 0)); arms(D, f(0.22), l=(10, 5), r=(75, 0)); arms(D, f(0.32), l=(130, 25), r=(130, 25)); arms(D, f(0.44), l=(165, 25), r=(165, 25)); arms(D, f(0.54), l=(10, 5), r=(10, 5)); expr(D, 1, eyes="closed"); K(D["torso"], "rotation_euler", 1, (R(5), 0, 0)); K(D["torso"], "rotation_euler", f(0.5), (0, 0, 0))
        K(D["root"], "rotation_euler", f(0.55), (0, 0, 0)); K(D["root"], "rotation_euler", f(0.63), (0, 0, R(195))); s_ = f(0.6); [K(l, 'rotation_euler', fr, (0, 0, 0)) for l in D['legs'] for fr in (1, s_ - 3)]; walk(D, s_, f(0.88), (0, -0.6, 0), (-0.7, 1.3, 0), step=6); steam = puff((-0.8, 2.2, 1.9), f(0.7), n=7, col=WHITE, size=0.2, rise=1.2, gap=5, life=24)
        C = cereal((1.5, 1.2, 0), 1.0, -20); K(C["body"], "rotation_euler", f(0.7), (0, 0, 0)); K(C["body"], "rotation_euler", f(0.8), (R(12), 0, R(30)))
        caps3("HIS EYES\nGET TIRED", "BOTH PAIRS UP", "GOES TO\nMAKE COFFEE", (WHITE, YEL, (0.8, 0.5, 0.3)), cuts=(0.27, 0.6))
        cam_key(c, 1, (0.1, -4.2, 2.6), (0, -0.6, 2.05), lens=28); cam_key(c, f(0.5), (0.1, -4.2, 2.7), (0, -0.6, 2.15), lens=28); cam_key(c, N, (0.2, -4.8, 2.7), (-0.1, 0.6, 1.95), lens=28)

    h.finalize_caps()
    bpy.context.scene.frame_set(1)
    return N


if __name__ == "__main__":
    k = int(sys.argv[1]); N = int(sys.argv[2]); out = sys.argv[3]
    build(SHOTS[k][1], N)
    from kit import render_frames
    render_frames(out, N)
