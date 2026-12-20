"""Episode 58: The Doggy Bag (random pick 2026-12-18-A)."""
import sys, random, math
sys.path.insert(0, "/home/claude/deadhead-dale/studio")

S = [l for l in '''Dale's finishing dinner at a steakhouse in Valdosta, Georgia, and there's one bite of steak left, so he asks for a damn box.
The waiter brings the box, and the bite of steak looks up and says, buddy, I am not getting in that fucking box.
It's one inch of ribeye in a tiny leather jacket, and it's got a girlfriend, a baked potato two tables over, giving Dale a look like, try it, asshole.
Gary says, just leave it, it's one bite, and Dale says, it's twelve dollars of bite, Gary, shut your cheap-ass mouth.
Dale reaches with his fork, and the piano player stops dead, like it's a goddamn Western.
The steak bolts across the tablecloth, dives into the bread basket, and hides under a roll, the slippery little shit.
Dale chases it through the kitchen, out the back door, and into the dumpster, and in there is every leftover he ever took home and never ate.
Half a burrito. Four cold fries. A whole birthday cake he left in a cab. And they're all pissed at him for shit he did years ago.
The burrito says, you said tomorrow, Dale. You put me behind the mustard for three weeks. You know what that does to a burrito, you heartless bastard?
Dale can't even look at the burrito. He feels like a real piece of shit.
So he eats them. All of them. Right there in the dumpster, like a sad raccoon in a plaid shirt.
The bite of steak watches from the lid with the potato and says, damn, man. That was beautiful.
Dale walks back in covered in frosting, and Gary says, where the hell were you? The check came an hour ago.
Gary paid with Dale's card. Gary ordered three desserts on it. Gary is a freeloading weasel.
Dale's so full he can barely breathe, and he swears to God he's never leaving food on a plate again.
So he loosens his belt, orders the biggest ribeye in Valdosta, and eats every goddamn bite but one.'''.split("\n")]

SHOTS = list(enumerate(['askbox', 'refuse', 'jacket', 'gary', 'western', 'bolt', 'chase', 'leftovers', 'burrito', 'shame', 'eat', 'lid',
                        'back', 'weasel', 'full', 'again']))

SFX = {"askbox": [(0.02, "sizzle", 0.5), (0.8, "ding", 0.3)],
       "refuse": [(0.08, "thud", 0.5), (0.8, "scratch", 0.5)],
       "jacket": [(0.45, "kiss", 0.4), (0.8, "growl", 0.5)],
       "gary": [(0.88, "rimshot", 0.4)],
       "western": [(0.05, "pianostop", 1.0), (0.62, "westwind", 0.6)],
       "bolt": [(0.08, "whoosh", 0.4), (0.4, "breadroll", 1.0), (0.85, "squeak", 0.4)],
       "chase": [(0.03, "steps", 0.5), (0.2, "crash", 0.5), (0.45, "exitdoor", 0.5), (0.62, "dumpsterlid", 1.0)],
       "leftovers": [(0.03, "buzz", 0.3), (0.85, "gasp", 0.4)],
       "burrito": [(0.75, "sob", 0.3)],
       "shame": [(0.1, "tinysobs", 0.5), (0.75, "trombone", 0.3)],
       "eat": [(0.05, "eatfrenzy", 1.0), (0.72, "raccoons", 0.5), (0.93, "burp", 0.6)],
       "lid": [(0.25, "slowclap", 0.5), (0.65, "choir", 0.4)],
       "back": [(0.05, "splat", 0.5), (0.85, "cha", 0.4)],
       "weasel": [(0.05, "receipt", 0.5), (0.4, "chomp", 0.4), (0.85, "squeak", 0.5)],
       "full": [(0.05, "breathing", 0.6), (0.55, "gurgle", 0.5)],
       "again": [(0.03, "beltloosen", 1.0), (0.42, "sizzle", 0.5), (0.7, "chomp", 0.5), (0.95, "ding", 0.3)]}
SFX = {k: [x for x in v if x[2] > 0] for k, v in SFX.items()}

INK = (0.08, 0.08, 0.1); GOLD = (0.95, 0.75, 0.15); RED = (0.85, 0.12, 0.1); YEL = (0.98, 0.8, 0.1); GREEN = (0.15, 0.55, 0.3); LBLUE = (0.5, 0.75, 1.0)
WALLR = (0.45, 0.1, 0.08); FLOOR1 = (0.32, 0.2, 0.12); FLOOR2 = (0.42, 0.27, 0.16); WOOD = (0.55, 0.36, 0.2); WOODD = (0.3, 0.18, 0.1); CLOTH = (0.96, 0.95, 0.92)
METAL = (0.72, 0.74, 0.78); STEAK = (0.45, 0.2, 0.12); GRILL = (0.15, 0.07, 0.04); LEATHER = (0.07, 0.07, 0.08); POT = (0.7, 0.5, 0.3); FOIL = (0.8, 0.82, 0.86)
PINK = (0.98, 0.55, 0.72); GARYSH = (0.35, 0.5, 0.3); TORT = (0.93, 0.82, 0.55); BEAN = (0.4, 0.22, 0.12); FRY = (0.98, 0.82, 0.3); DUMP = (0.12, 0.35, 0.2)
NIGHT = (0.05, 0.07, 0.16); BRICK = (0.5, 0.22, 0.16); BAG = (0.1, 0.1, 0.12); MUST = (0.98, 0.85, 0.1); BREAD = (0.85, 0.6, 0.3); WICKER = (0.6, 0.42, 0.2)
FROST = (1.0, 0.97, 0.95); WEAS = (0.55, 0.35, 0.18); CARD = (0.2, 0.45, 0.85); GRAY = (0.45, 0.45, 0.48)


def build(name, N):
    import bpy
    from common import tools
    from kit import (reset, person, cam_key, arms, walk, expr, talk, face, hide_from, K, box, ball, cyl, cone, plane, text, empty, mat,
                     R, WHITE, BLACK, SKIN, BROWN, MOUTH, PLAID, sign, confetti)
    h = tools(N); f = h.f; appear_at = h.appear_at; caps3 = h.caps3; cut = h.cut; mouth_go = h.mouth_go
    facebits = h.facebits; hop = h.hop; puff = h.puff; sparks = h.sparks; c = None

    # ------------------------------------------------------------ set: Dale's table at origin (top z=1.0), back wall y=5, piano back-left
    def table(loc, w=2.2, d=1.4, candle=True):
        g = empty("tbl", None, loc); box((w, d, 1.0), CLOTH, (0, 0, 0.5), g); box((w + 0.04, d + 0.04, 0.04), WHITE, (0, 0, 1.0), g)
        if candle: cyl(0.06, 0.2, (0.9, 0.85, 0.7), (0.0, 0.35, 1.12), g, verts=6); ball((0.05, 0.05, 0.09), (1, 0.6, 0.1), (0.0, 0.35, 1.27), g)
        return g

    def chair(loc):
        g = empty("ch", None, loc); box((0.6, 0.6, 0.08), WOODD, (0, 0, 0.5), g); box((0.6, 0.08, 1.0), WOODD, (0, 0.3, 1.0), g); return g

    def house(exp=0.85, others=True):
        reset((0.12, 0.06, 0.05)); bpy.context.scene.view_settings.exposure = exp
        for x in range(-10, 11): box((1, 16, 0.1), FLOOR1 if x % 2 else FLOOR2, (x, -1, -0.05))
        box((22, 0.3, 6), WALLR, (0, 5, 3)); box((22, 0.32, 1.2), WOODD, (0, 4.95, 0.6)); box((0.3, 14, 6), WALLR, (-10, -1, 3)); box((0.3, 14, 6), WALLR, (10, -1, 3))
        sign("PRIME CUTS", (0, 4.8, 4.4), size=(4.4, 0.1, 1.0), color=WOODD, tcol=GOLD, tsize=0.6)
        for x in (-6, 6): box((1.6, 0.1, 1.1), GOLD, (x, 4.82, 3.2)); box((1.4, 0.12, 0.9), (0.35, 0.45, 0.3), (x, 4.8, 3.2))
        # piano + player back-left
        pn = empty("piano", None, (-5.5, 3.3, 0)); box((2.4, 0.9, 1.3), INK, (0, 0, 0.65), pn); box((2.2, 0.3, 0.08), WHITE, (0, -0.55, 1.0), pn); box((2.4, 0.1, 1.0), INK, (0, 0.4, 1.8), pn)
        PL = person("player", shirt=WHITE, pants=INK, hat=None, belly=False, mustache=True, hair=(0.15, 0.1, 0.08), tie=RED); PL["root"].location = (-5.5, 2.3, -0.3); face(PL, 180)
        box((0.6, 0.4, 0.1), RED, (0, 0, 0.98), PL["neck"])  # bowler-ish
        T = table((0, 0, 0)); chair((-1.55, 0, 0)); chair((1.55, 0, 0))
        if others:
            for (x, y) in ((4.6, 2.6), (-4.0, -2.4), (5.0, -2.8)): table((x, y, 0), 1.6, 1.2)
        return dict(piano=PL)

    def plate(loc, parent=None, r=0.38):
        return cyl(r, 0.04, WHITE, loc, parent, verts=14)

    def steak(loc, s=1.0, parent=None, jacket=True, brow="angry"):
        g = empty("steak", parent, loc); g.scale = (s, s, s)
        box((0.4, 0.32, 0.24), STEAK, (0, 0, 0.12), g)
        for x in (-0.1, 0.08): box((0.04, 0.33, 0.01), GRILL, (x, 0, 0.245), g, rot=(0, 0, R(30)))
        if jacket:
            box((0.44, 0.36, 0.13), LEATHER, (0, 0, 0.065), g); [box((0.09, 0.1, 0.14), LEATHER, (x * 0.25, 0, 0.09), g) for x in (-1, 1)]
            box((0.03, 0.37, 0.12), METAL, (0.06, 0, 0.065), g)
        m = facebits(g, (0, -0.17, 0.15), s=0.42, brow=brow)
        return g, m

    def potato(loc, s=1.0, parent=None, brow="angry"):
        g = empty("pot", parent, loc); g.scale = (s, s, s)
        ball((0.8, 0.5, 0.5), POT, (0, 0, 0.27), g); box((0.86, 0.56, 0.22), FOIL, (0, 0, 0.1), g); ball((0.3, 0.25, 0.14), WHITE, (0, 0, 0.52), g)
        for k in range(4): box((0.05, 0.05, 0.03), GREEN, (-0.08 + k * 0.05, 0.02 * (k % 2), 0.6), g)
        bw = empty("bow", g, (0.28, -0.05, 0.48)); [cone(0.08, 0.01, 0.14, PINK, (sx * 0.07, 0, 0), bw, rot=(0, R(-90 * sx), 0), verts=5) for sx in (-1, 1)]
        m = facebits(g, (0, -0.25, 0.3), s=0.5, brow=brow)
        return g, m

    def dale(loc, rot=0, sit=False):
        D = person("dale"); D["root"].location = (loc[0], loc[1], -0.38 if sit else loc[2]); face(D, rot)
        if sit:
            for lp in D["legs"]: lp.rotation_euler = (R(-80), 0, 0)
        return D

    def gary(loc, rot=0, sit=False):
        G = person("gary", shirt=GARYSH, pants=(0.4, 0.35, 0.3), hat=None, belly=False, mustache=False, hair=(0.6, 0.6, 0.6))
        G["root"].location = (loc[0], loc[1], -0.38 if sit else loc[2]); face(G, rot)
        if sit:
            for lp in G["legs"]: lp.rotation_euler = (R(-80), 0, 0)
        return G

    def waiter(loc, rot=0):
        W = person("waiter", shirt=WHITE, pants=INK, hat=None, belly=False, mustache=False, hair=(0.1, 0.08, 0.06), tie=INK, apron=INK)
        W["root"].location = loc; face(W, rot); return W

    def togo(loc, parent=None, open_=True, s=1.0):
        g = empty("togo", parent, loc); g.scale = (s, s, s); box((0.5, 0.4, 0.18), WHITE, (0, 0, 0.09), g)
        lid = empty("lid", g, (0, 0.2, 0.18)); box((0.5, 0.4, 0.06), WHITE, (0, -0.2, 0.03), lid)
        if open_: lid.rotation_euler = (R(-110), 0, 0)
        return g, lid

    def burrito(loc, s=1.0, parent=None):
        g = empty("bur", parent, loc); g.scale = (s, s, s)
        cyl(0.32, 0.9, TORT, (0, 0, 0.32), g, rot=(0, R(90), 0), verts=12); cyl(0.3, 0.02, BEAN, (0.46, 0, 0.32), g, rot=(0, R(90), 0), verts=12)
        for k in range(5): box((0.08, 0.08, 0.08), (GREEN, RED, YEL, WHITE, GREEN)[k], (0.47, -0.15 + k * 0.07, 0.25 + (k % 2) * 0.1), g)
        m = facebits(g, (-0.05, -0.33, 0.36), s=0.6, brow="angry")
        return g, m

    def fries(loc, parent=None):
        g = empty("fries", parent, loc); M = []
        for k in range(4):
            fr = empty("fry", g, (-0.45 + k * 0.3, 0, 0)); box((0.14, 0.14, 0.75), FRY, (0, 0, 0.37), fr); fr.rotation_euler = (0, R((-12, 5, -4, 14)[k]), 0)
            M.append(facebits(fr, (0, -0.08, 0.55), s=0.28, brow="angry"))
        return g, M

    def cake(loc, parent=None, s=1.0):
        g = empty("cake", parent, loc); g.scale = (s, s, s)
        cyl(0.6, 0.45, PINK, (0, 0, 0.22), g, verts=14); cyl(0.62, 0.08, WHITE, (0, 0, 0.47), g, verts=14)
        for k in range(5): a = k * 1.256; cyl(0.03, 0.22, LBLUE, (0.35 * math.cos(a), 0.35 * math.sin(a), 0.62), g, verts=5)
        text("HAPPY B-DAY", 0.11, RED, (0, -0.62, 0.3), g, extrude=0.01)
        m = facebits(g, (0, -0.6, 0.15), s=0.4, brow="angry")
        return g, m

    def mustard(loc, parent=None, s=1.0):
        g = empty("must", parent, loc); g.scale = (s, s, s); cyl(0.16, 0.6, MUST, (0, 0, 0.3), g, verts=10); cone(0.12, 0.02, 0.25, RED, (0, 0, 0.72), g, verts=8)
        text("MUSTARD", 0.07, RED, (0, -0.17, 0.3), g, extrude=0.005); return g

    def dumpster_inside(exp=0.8):
        reset((0.05, 0.08, 0.06)); bpy.context.scene.view_settings.exposure = exp
        box((8, 6, 0.1), DUMP, (0, 0, -0.05)); box((8, 0.2, 4), DUMP, (0, 3, 2)); box((0.2, 6, 4), DUMP, (-4, 0, 2)); box((0.2, 6, 4), DUMP, (4, 0, 2))
        for k in range(7): x = -3.2 + k * 1.05; ball((1.1, 0.9, 0.9), BAG, (x, 2.2 + (k % 2) * 0.3, 0.45 + (k % 3) * 0.15))
        for k in range(9): r_ = random.Random(k); box((0.2, 0.2, 0.2), (0.4, 0.35, 0.3), (r_.uniform(-3.5, 3.5), r_.uniform(0.5, 2.5), 0.1), rot=(0, 0, r_.uniform(0, 3)))
        return None

    # ------------------------------------------------------------ shots
    if name == "askbox":
        house(); D = dale((-1.55, 0, 0), 90, sit=True); G = gary((1.55, 0, 0), -90, sit=True)
        plate((-0.5, -0.1, 1.04)); st, sm = steak((-0.5, -0.1, 1.07), 0.45, jacket=True, brow=None)
        plate((0.6, 0.0, 1.04)); [box((0.05, 0.3, 0.02), METAL, (x, -0.4, 1.04)) for x in (-0.95, 0.95)]
        K(D["arms"][1], "rotation_euler", f(0.6), (0, 0, 0)); K(D["arms"][1], "rotation_euler", f(0.7), (R(-160), R(-15), 0)); talk(D, f(0.7), f(0.95))
        caps3("VALDOSTA,\nGEORGIA", "ONE BITE\nOF STEAK LEFT", "A DAMN BOX", (WHITE, YEL, (0.9, 0.85, 0.75)), cuts=(0.28, 0.62))
        cam_key(c, 1, (0.4, -7.6, 3.6), (0, 0.5, 1.4), lens=28); cam_key(c, f(0.55), (0.0, -4.4, 2.6), (-0.3, 0, 1.3), lens=30); cam_key(c, N, (-0.4, -2.2, 1.8), (-0.5, -0.1, 1.15), lens=32)

    elif name == "refuse":
        house(0.85); D = dale((-1.55, 0, 0), 90, sit=True); W = waiter((-0.6, 1.4, 0), 180)
        plate((-0.5, -0.1, 1.04)); st, sm = steak((-0.5, -0.1, 1.07), 0.45)
        tg, lid = togo((-0.05, -0.3, 1.04), s=0.9); appear_at(tg, f(0.08))
        K(st, "rotation_euler", f(0.2), (0, 0, 0)); K(st, "rotation_euler", f(0.28), (R(-15), 0, R(-25)))
        mouth_go(sm, f(0.32), f(0.95), rate=3, amt=4)
        caps3("THE WAITER\nBRINGS THE BOX", "BUDDY, I AM NOT\nGETTING IN", "THAT FUCKING BOX", (WHITE, YEL, RED), cuts=(0.3, 0.68))
        cam_key(c, 1, (0.4, -3.4, 2.4), (-0.3, 0.2, 1.3), lens=30); cut(f(0.3), (0.4, -3.4, 2.4), (-0.3, 0.2, 1.3), 30, (-0.35, -1.5, 1.35), (-0.5, -0.1, 1.15), 34)
        cam_key(c, N, (-0.4, -1.2, 1.32), (-0.5, -0.1, 1.15), lens=34)

    elif name == "jacket":
        house(0.85); plate((-0.5, -0.1, 1.04)); st, sm = steak((-0.5, -0.1, 1.07), 0.45)
        pg, pm = potato((4.6, 2.6, 1.02), 0.75); K(pg, "rotation_euler", 1, (0, 0, R(-35)))
        mouth_go(sm, 2, f(0.2), rate=4, amt=3)
        hrt = text("<3", 0.25, PINK, (2.0, 1.2, 1.6), extrude=0.02); appear_at(hrt, f(0.42)); hide_from(hrt, f(0.62))
        caps3("ONE INCH OF RIBEYE\nIN A LEATHER JACKET", "GIRLFRIEND:\nA BAKED POTATO", "TRY IT, ASSHOLE", (WHITE, PINK, RED), cuts=(0.35, 0.65))
        cam_key(c, 1, (-0.2, -1.3, 1.4), (-0.5, -0.1, 1.15), lens=34); cam_key(c, f(0.34), (-0.25, -1.1, 1.38), (-0.5, -0.1, 1.15), lens=34)
        cut(f(0.36), (-0.25, -1.1, 1.38), (-0.5, -0.1, 1.15), 34, (3.9, 0.6, 1.7), (4.6, 2.6, 1.3), 30); cam_key(c, N, (4.2, 1.3, 1.55), (4.6, 2.6, 1.3), lens=32)

    elif name == "gary":
        house(); D = dale((-1.55, 0, 0), 90, sit=True); G = gary((1.55, 0, 0), -90, sit=True)
        plate((-0.5, -0.1, 1.04)); st, sm = steak((-0.5, -0.1, 1.07), 0.45)
        talk(G, 2, f(0.3)); K(G["arms"][0], "rotation_euler", 2, (R(-40), 0, 0)); talk(D, f(0.38), f(0.95))
        for i, fr in enumerate(range(f(0.75), N, 6)): K(D["arms"][1], "rotation_euler", fr, (R(-70 if i % 2 else -100), 0, 0))
        caps3("JUST LEAVE IT", "TWELVE DOLLARS\nOF BITE, GARY", "SHUT YOUR\nCHEAP-ASS MOUTH", (WHITE, YEL, RED), cuts=(0.35, 0.68))
        cam_key(c, 1, (2.6, -3.6, 2.4), (1.3, 0, 1.7), lens=30); cut(f(0.36), (2.6, -3.6, 2.4), (1.3, 0, 1.7), 30, (-2.6, -3.4, 2.4), (-1.3, 0, 1.7), 30)
        cam_key(c, N, (-2.2, -2.8, 2.3), (-1.3, 0, 1.7), lens=30)

    elif name == "western":
        H = house(0.8); D = dale((-1.55, 0, 0), 90, sit=True); G = gary((1.55, 0, 0), -90, sit=True)
        plate((-0.5, -0.1, 1.04)); st, sm = steak((-0.5, -0.1, 1.07), 0.45)
        fk = empty("fork", D["hands"][1], (0, -0.05, -0.08)); box((0.04, 0.04, 0.5), METAL, (0, 0, -0.2), fk); [box((0.015, 0.015, 0.12), METAL, (x, 0, -0.5), fk) for x in (-0.03, 0, 0.03)]
        K(D["arms"][1], "rotation_euler", 2, (R(-30), 0, 0)); K(D["arms"][1], "rotation_euler", f(0.3), (R(-75), R(-10), 0))
        PL = H["piano"]
        for i, fr in enumerate(range(1, f(0.32), 4)): K(PL["arms"][0], "rotation_euler", fr, (R(-70 if i % 2 else -55), 0, 0)); K(PL["arms"][1], "rotation_euler", fr, (R(-55 if i % 2 else -70), 0, 0))
        K(PL["root"], "rotation_euler", f(0.36), (0, 0, R(180))); K(PL["root"], "rotation_euler", f(0.42), (0, 0, R(110)))
        tw = empty("tumble", None, (6, -1, 0.4)); ball((0.6, 0.6, 0.6), (0.6, 0.45, 0.25), (0, 0, 0), tw)
        K(tw, "location", f(0.6), (6, -1.5, 0.4), "LINEAR"); K(tw, "location", N, (-3, -1.5, 0.4), "LINEAR"); K(tw, "rotation_euler", f(0.6), (0, 0, 0), "LINEAR"); K(tw, "rotation_euler", N, (0, R(-720), 0), "LINEAR")
        expr(D, f(0.6), eyes="closed"); expr(D, f(0.65), eyes="normal")
        caps3("DALE REACHES\nWITH HIS FORK", "THE PIANO\nSTOPS DEAD", "LIKE IT'S A\nGODDAMN WESTERN", (WHITE, YEL, (0.95, 0.65, 0.3)), cuts=(0.3, 0.6))
        cam_key(c, 1, (-0.9, -2.6, 1.9), (-0.7, 0, 1.3), lens=30); cut(f(0.32), (-0.9, -2.6, 1.9), (-0.7, 0, 1.3), 30, (-4.0, -1.0, 2.6), (-5.5, 3, 2.0), 30)
        cut(f(0.6), (-4.0, -1.0, 2.6), (-5.5, 3, 2.0), 30, (0.2, -6.8, 1.2), (0, 0, 1.3), 24); cam_key(c, N, (0.2, -6.4, 1.2), (0, 0, 1.3), lens=24)

    elif name == "bolt":
        house(0.85); D = dale((-1.55, 0, 0), 90, sit=True)
        plate((-0.5, -0.1, 1.04)); st, sm = steak((-0.5, -0.1, 1.07), 0.45)
        bk = empty("basket", None, (0.6, 0.15, 1.02)); cyl(0.38, 0.22, WICKER, (0, 0, 0.11), bk, verts=10); box((0.6, 0.6, 0.02), (0.9, 0.2, 0.2), (0, 0, 0.23), bk, rot=(0, 0, R(45)))
        rolls = [ball((0.26, 0.2, 0.18), BREAD, (x, y, 0.28), bk) for x, y in ((-0.12, -0.05), (0.12, 0.05), (0.0, 0.12))]
        a, b = f(0.1), f(0.38)
        K(st, "location", a, (-0.5, -0.1, 1.07), "LINEAR"); K(st, "location", (a + b) // 2, (0.1, 0.0, 1.35)); K(st, "location", b, (0.62, 0.15, 1.18))
        K(st, "scale", b + 1, (0.45,) * 3); K(st, "scale", b + 4, (0.32,) * 3)
        r0 = rolls[0]; K(r0, "location", b, tuple(r0.location)); K(r0, "location", b + 6, (-0.02, -0.04, 0.33))
        for i, fr in enumerate(range(b + 6, N, 5)): K(r0, "rotation_euler", fr, (0, R(5 if i % 2 else -5), 0))
        sparks(a, a + 12, (-0.5, -0.1, 1.2), n=10, color=WHITE, spread=0.5, size=0.04)
        K(D["arms"][1], "rotation_euler", a, (R(-60), 0, 0)); K(D["arms"][1], "rotation_euler", b, (R(-80), R(-30), 0)); expr(D, a + 2, eyes="wide")
        caps3("THE STEAK BOLTS", "HIDES UNDER\nA ROLL", "THE SLIPPERY\nLITTLE SHIT", (WHITE, BREAD, RED), cuts=(0.35, 0.68))
        cam_key(c, 1, (0.0, -2.6, 2.0), (0.0, 0, 1.2), lens=30); cam_key(c, N, (0.55, -1.6, 1.7), (0.6, 0.15, 1.25), lens=32)

    elif name == "chase":
        sw = f(0.42)
        # part 1: kitchen
        reset((0.1, 0.1, 0.12)); bpy.context.scene.view_settings.exposure = 0.85
        kg = empty("kitchen", None, (0, 0, 0))
        box((16, 8, 0.1), (0.75, 0.75, 0.72), (0, 0, -0.05), kg); box((16, 0.2, 5), (0.85, 0.85, 0.82), (0, 3.2, 2.5), kg)
        box((10, 1.0, 1.0), METAL, (0, 2.0, 0.5), kg); [cyl(0.25, 0.08, INK, (x, 2.0, 1.04), kg, verts=10) for x in (-3, -1.5, 1.5, 3)]
        for x in (-3, -1, 1, 3): cyl(0.35, 0.06, INK, (x, 2.8, 3.0), kg, rot=(R(90), 0, 0), verts=10)
        ex = empty("exit", kg, (5.5, 3.05, 0)); box((1.4, 0.1, 2.6), (0.5, 0.5, 0.52), (0, 0, 1.3), ex); sign("EXIT", (5.5, 3.0, 2.9), size=(0.9, 0.06, 0.35), color=RED, tcol=WHITE, tsize=0.25, parent=kg)
        CH = person("chef", shirt=WHITE, pants=(0.3, 0.3, 0.32), hat=None, belly=True, mustache=True, hair=None); CH["root"].location = (-1.5, 1.2, 0); CH["root"].parent = kg; face(CH, 0)
        cyl(0.4, 0.6, WHITE, (0, 0, 0.98), CH["neck"], verts=10)
        pans = [cyl(0.3, 0.05, INK, (0.4 + k * 0.6, 0.0, 1.0), None, verts=10) for k in range(3)]
        D = dale((-5, -0.4, 0), -90); walk(D, 1, sw - 2, (-5.5, -0.4, 0), (5.3, 1.8, 0), step=4)
        for k, p in enumerate(pans):
            t0 = f(0.12) + k * 3; K(p, "location", t0, tuple(p.location)); K(p, "location", t0 + 10, (p.location[0] + 0.6, -2.0, 2.4 - k * 0.6))
        expr(CH, f(0.12), eyes="wide", mouth="open")
        K(kg, "scale", sw - 1, (1, 1, 1), "CONSTANT"); K(kg, "scale", sw, (0, 0, 0), "CONSTANT")
        for p in pans: K(p, "scale", sw - 1, (1, 1, 1), "CONSTANT"); K(p, "scale", sw, (0, 0, 0), "CONSTANT")
        # part 2: alley (far away along x=40)
        ag = empty("alley", None, (40, 0, 0))
        box((16, 10, 0.1), (0.22, 0.22, 0.25), (0, 0, -0.05), ag); box((16, 0.3, 6), BRICK, (0, 3.5, 3), ag)
        for z in range(1, 12):
            for x in range(-8, 8, 2): box((1.9, 0.05, 0.03), (0.35, 0.15, 0.1), (x + (z % 2), 3.33, z * 0.5), ag)
        dm = empty("dumpster", ag, (1.0, 1.8, 0)); box((3.2, 1.8, 1.8), DUMP, (0, 0, 0.9), dm)
        dl = empty("dlid", dm, (0, 0.9, 1.8)); box((3.3, 1.9, 0.1), (0.1, 0.28, 0.16), (0, -0.95, 0.05), dl)
        text("NO LEFTOVERS\nBEYOND THIS POINT", 0.16, WHITE, (0, -0.92, 1.1), dm, extrude=0.01)
        ball((0.4, 0.4, 0.4), (1, 0.85, 0.4), (-4.5, 3.0, 4.6), ag)
        D2 = dale((0, 0, 0), 0); D2["root"].parent = ag; walk(D2, sw, f(0.62), (-6, -0.6, 0), (0.6, 0.5, 0), step=4)
        K(D2["root"], "scale", sw - 1, (0, 0, 0), "CONSTANT"); K(D2["root"], "scale", sw, (1, 1, 1), "CONSTANT")
        K(dl, "rotation_euler", f(0.6), (0, 0, 0)); K(dl, "rotation_euler", f(0.66), (R(-115), 0, 0))
        K(D2["root"], "location", f(0.66), (0.6, 0.5, 0)); K(D2["root"], "location", f(0.72), (1.0, 1.6, 2.6)); K(D2["root"], "location", f(0.8), (1.0, 1.8, -1.2))
        glow = ball((2.4, 1.2, 0.3), (1, 0.85, 0.3), (1.0, 1.8, 1.82), ag); appear_at(glow, f(0.8))
        caps3("THROUGH THE KITCHEN", "INTO THE DUMPSTER", "EVERY LEFTOVER\nHE NEVER ATE", (WHITE, (0.5, 0.9, 0.5), YEL), cuts=(0.42, 0.78))
        cam_key(c, 1, (-4.5, -6.5, 3.0), (-3, 0.5, 1.4), lens=26); cam_key(c, sw - 1, (3.5, -6.0, 3.0), (4.5, 1.5, 1.4), lens=26)
        cut(sw, (3.5, -6.0, 3.0), (4.5, 1.5, 1.4), 26, (38.0, -7.0, 3.4), (40.5, 1.2, 1.4), 26); cam_key(c, f(0.7), (39.0, -5.6, 4.2), (41.0, 1.5, 1.6), lens=26)
        cam_key(c, N, (40.8, -1.6, 5.4), (41.0, 1.8, 1.0), lens=26)

    elif name == "leftovers":
        dumpster_inside(); bg, bm = burrito((-1.5, 0.6, 0), 1.0); fg, fm = fries((0.2, 0.8, 0)); cg, cm = cake((1.8, 0.7, 0), s=1.0)
        appear_at(bg, f(0.02)); appear_at(fg, f(0.12)); appear_at(cg, f(0.3))
        for i, m in enumerate([bm, cm] + fm): mouth_go(m, f(0.55) + i * 2, f(0.95), rate=4, amt=3)
        for k in range(6): fl = box((0.06, 0.06, 0.06), INK, (random.Random(k).uniform(-3, 3), 0.5, 2.0)); hop(fl, 1, N, h=0.4, rate=3 + k % 3)
        caps3("HALF A BURRITO.\nFOUR COLD FRIES.", "A CAKE HE\nLEFT IN A CAB", "ALL PISSED\nAT HIM", (TORT, PINK, RED), cuts=(0.3, 0.55))
        cam_key(c, 1, (-1.2, -2.6, 1.4), (-1.4, 0.6, 0.5), lens=26); cam_key(c, f(0.3), (0.6, -2.8, 1.4), (0.6, 0.7, 0.5), lens=26); cam_key(c, N, (0.2, -4.4, 1.8), (0.2, 0.7, 0.6), lens=24)

    elif name == "burrito":
        dumpster_inside(); bg, bm = burrito((0, 0.6, 0), 1.3); mg = mustard((0.4, 2.2, 0), s=2.2)
        mouth_go(bm, 2, f(0.95), rate=3, amt=4)
        t3 = text("3 WEEKS", 0.35, RED, (0.4, 1.8, 2.4), extrude=0.02); appear_at(t3, f(0.3)); hide_from(t3, f(0.65))
        for i, fr in enumerate(range(f(0.7), N, 4)): K(bg, "rotation_euler", fr, (0, 0, R(4 if i % 2 else -4)))
        caps3("YOU SAID\nTOMORROW, DALE", "BEHIND THE MUSTARD\nFOR THREE WEEKS", "YOU HEARTLESS\nBASTARD", (WHITE, MUST, RED), cuts=(0.25, 0.65))
        cam_key(c, 1, (0.3, -3.6, 1.2), (0.1, 0.6, 0.8), lens=28); cam_key(c, N, (0.2, -2.6, 1.0), (0.0, 0.6, 0.6), lens=30)

    elif name == "shame":
        dumpster_inside(0.75); D = dale((0, -0.6, 0), 0); bg, bm = burrito((-1.6, 0.6, 0), 1.0)
        fg, fm = fries((1.4, 1.0, 0)); cg, cm = cake((2.6, 0.9, 0), s=0.8)
        face(D, 20); K(D["neck"], "rotation_euler", f(0.1), (0, 0, 0)); K(D["neck"], "rotation_euler", f(0.25), (R(25), 0, R(30)))
        expr(D, f(0.2), eyes="closed"); K(D["arms"][0], "rotation_euler", f(0.3), (R(-150), R(10), 0))
        for i, fr in enumerate(range(f(0.6), N, 6)): K(D["torso"], "rotation_euler", fr, (R(6), R(2 if i % 2 else -2), 0))
        caps3("CAN'T EVEN LOOK\nAT THE BURRITO", "HE FEELS LIKE", "A REAL\nPIECE OF SHIT", (WHITE, WHITE, BROWN if False else (0.7, 0.5, 0.3)), cuts=(0.45, 0.62))
        cam_key(c, 1, (-1.0, -4.8, 2.4), (-0.4, 0, 1.6), lens=28); cam_key(c, N, (-0.4, -3.4, 2.2), (0, -0.3, 1.8), lens=30)

    elif name == "eat":
        dumpster_inside(0.8); D = dale((0, -0.8, 0), 0); bg, bm = burrito((-1.4, 0.4, 0), 0.9); fg, fm = fries((1.4, 0.6, 0)); cg, cm = cake((0.0, 1.2, 0), s=0.8)
        items = [bg, fg, cg]
        for k, it in enumerate(items):
            t0 = f(0.08) + k * int(N * 0.15); sc = tuple(it.scale)
            K(it, "location", t0, tuple(it.location)); K(it, "location", t0 + 10, (0, -1.1, 2.2)); K(it, "scale", t0 + 8, sc); K(it, "scale", t0 + 11, (0, 0, 0))
        for i, fr in enumerate(range(f(0.06), f(0.6), 3)): expr(D, fr, mouth="huge" if i % 2 else "flat")
        for i, fr in enumerate(range(f(0.06), f(0.6), 5)):
            K(D["arms"][0], "rotation_euler", fr, (R(-130 if i % 2 else -60), 0, 0)); K(D["arms"][1], "rotation_euler", fr, (R(-60 if i % 2 else -130), 0, 0))
        mask = box((0.9, 0.02, 0.2), INK, (0, -0.37, 0.41), D["neck"]); appear_at(mask, f(0.6))
        ears = [cone(0.14, 0.02, 0.22, GRAY, (x, 0, 1.08), D["neck"], verts=4) for x in (-0.3, 0.3)]; [appear_at(e, f(0.6)) for e in ears]
        tl = empty("tail", D["hips"], (0, 0.4, 0.1)); [cyl(0.13, 0.22, (GRAY if k % 2 else INK), (0, 0.15 + k * 0.2, -0.05 * k), tl, rot=(R(70), 0, 0), verts=8) for k in range(5)]; appear_at(tl, f(0.6))
        for i, fr in enumerate(range(f(0.62), N, 5)): K(D["torso"], "rotation_euler", fr, (R(10), 0, R(3 if i % 2 else -3)))
        caps3("SO HE EATS THEM", "ALL OF THEM", "LIKE A SAD RACCOON\nIN A PLAID SHIRT", (WHITE, YEL, GRAY), cuts=(0.25, 0.58))
        cam_key(c, 1, (0.4, -5.2, 2.4), (0, 0, 1.6), lens=28); cam_key(c, f(0.58), (0.4, -4.6, 2.4), (0, 0, 1.7), lens=28); cam_key(c, N, (-1.6, -3.4, 2.6), (0, 0, 1.8), lens=28)

    elif name == "lid":
        reset((0.05, 0.07, 0.15)); bpy.context.scene.view_settings.exposure = 0.85
        box((16, 10, 0.1), (0.22, 0.22, 0.25), (0, 0, -0.05)); box((16, 0.3, 6), BRICK, (0, 3.5, 3))
        dm = empty("dumpster", None, (0, 1.6, 0)); box((3.2, 1.8, 1.8), DUMP, (0, 0, 0.9), dm); dl = box((3.3, 0.1, 1.9), (0.1, 0.28, 0.16), (0, 0.9, 2.75), dm)
        st, sm = steak((-0.4, 1.5, 3.7), 0.7); pg, pm = potato((0.4, 1.5, 3.7), 0.6, brow="sad")
        mouth_go(sm, f(0.15), f(0.9), rate=4, amt=3)
        for i, fr in enumerate(range(f(0.5), N, 8)): K(pg, "location", fr, (0.4, 1.5, 3.7 + (0.06 if i % 2 else 0)))
        tear = box((0.05, 0.05, 0.08), LBLUE, (0.3, 1.32, 3.85)); appear_at(tear, f(0.55)); K(tear, "location", f(0.55), (0.3, 1.32, 3.85)); K(tear, "location", N, (0.3, 1.3, 3.6))
        hd = empty("dhand", None, (1.0, 1.5, 1.8)); box((0.22, 0.22, 0.22), SKIN, (0, 0, 0), hd); box((0.24, 0.26, 0.5), PLAID, (0, 0, -0.35), hd); appear_at(hd, f(0.75))
        caps3("WATCHING\nFROM THE LID", "DAMN, MAN.", "THAT WAS\nBEAUTIFUL", (WHITE, YEL, PINK), cuts=(0.3, 0.6))
        cam_key(c, 1, (0.0, -0.6, 4.0), (0, 1.5, 3.85), lens=30); cam_key(c, N, (0.0, -0.1, 4.0), (0, 1.5, 3.9), lens=32)

    elif name == "back":
        house(0.85); G = gary((1.55, 0, 0), -90, sit=True); D = dale((0, 0, 0), 0)
        walk(D, 1, f(0.4), (-5.5, -2.0, 0), (-2.4, -0.8, 0), step=6); face(D, -60, 1); face(D, -60, f(0.4)); K(D["root"], "rotation_euler", f(0.45), (0, 0, R(-20)))
        rnd = random.Random(4)
        for k in range(12):
            par = (D["torso"], D["neck"])[k % 2]; ball((0.18, 0.12, 0.15), (FROST, PINK)[k % 3 == 0], (rnd.uniform(-0.4, 0.4), -0.42 if par is D["torso"] else -0.36, rnd.uniform(0.2, 0.8)), par)
        ball((0.3, 0.3, 0.12), PINK, (0, 0, 1.05), D["neck"]); cyl(0.03, 0.22, LBLUE, (0.05, 0, 1.2), D["neck"], verts=5)
        talk(G, f(0.42), f(0.95)); K(G["root"], "rotation_euler", f(0.4), (0, 0, R(-90))); K(G["root"], "rotation_euler", f(0.45), (0, 0, R(-120)))
        ck = empty("check", None, (0.7, -0.3, 1.04)); box((0.3, 0.5, 0.03), INK, (0, 0, 0), ck); box((0.24, 0.42, 0.01), WHITE, (0, 0, 0.02), ck); appear_at(ck, f(0.75))
        caps3("COVERED\nIN FROSTING", "WHERE THE HELL\nWERE YOU?", "THE CHECK CAME\nAN HOUR AGO", (FROST, WHITE, YEL), cuts=(0.4, 0.7))
        cam_key(c, 1, (-5.0, -6.8, 2.8), (-5.0, -1.5, 1.6), lens=28); cam_key(c, f(0.4), (-1.2, -5.6, 2.6), (-1.0, 0, 1.6), lens=28); cam_key(c, N, (0.2, -5.0, 2.5), (0.3, 0, 1.5), lens=28)

    elif name == "weasel":
        house(0.85, others=False); G = gary((1.55, 0, 0), -90, sit=True)
        cd = empty("card", G["hands"][0], (0, -0.1, -0.1)); box((0.34, 0.03, 0.22), CARD, (0, 0, 0), cd); text("DALE", 0.06, WHITE, (0, -0.02, -0.04), cd, extrude=0.003)
        K(G["arms"][0], "rotation_euler", 2, (R(-100), 0, 0))
        for k in range(3):
            sd = empty("sundae", None, (-0.6 + k * 0.5, -0.2, 1.04)); cone(0.1, 0.2, 0.3, (0.85, 0.92, 0.95), (0, 0, 0.15), sd, verts=8)
            ball((0.32, 0.32, 0.28), (PINK, (0.95, 0.9, 0.75), (0.45, 0.25, 0.15))[k], (0, 0, 0.38), sd); ball((0.08, 0.08, 0.08), RED, (0, 0, 0.55), sd); appear_at(sd, f(0.3) + k * 5)
        talk(G, f(0.35), f(0.6))
        ws = empty("weasel", G["torso"], (0.2, -0.4, 0.5)); ball((0.22, 0.2, 0.5), WEAS, (0, 0, 0.2), ws); ball((0.2, 0.22, 0.18), WEAS, (0, -0.06, 0.48), ws)
        [box((0.04, 0.03, 0.05), BLACK, (x * 0.05, -0.17, 0.52), ws) for x in (-1, 1)]; box((0.04, 0.03, 0.03), BLACK, (0, -0.18, 0.46), ws)
        K(ws, "scale", f(0.66) - 1, (0, 0, 0), "CONSTANT"); K(ws, "scale", f(0.66), (1, 1, 1)); K(ws, "location", f(0.66), (0.2, -0.4, 0.2)); K(ws, "location", f(0.72), (0.2, -0.4, 0.55))
        caps3("PAID WITH\nDALE'S CARD", "THREE DESSERTS", "A FREELOADING\nWEASEL", (LBLUE, PINK, WEAS if False else (0.85, 0.6, 0.35)), cuts=(0.3, 0.64))
        cam_key(c, 1, (0.4, -3.6, 2.3), (0.6, 0, 1.5), lens=30); cam_key(c, N, (1.0, -2.6, 2.1), (1.2, 0, 1.6), lens=32)

    elif name == "full":
        house(0.85, others=False); D = dale((0, -0.4, 0), 0)
        rnd = random.Random(4)
        for k in range(8): ball((0.16, 0.1, 0.13), FROST, (rnd.uniform(-0.4, 0.4), -0.42, rnd.uniform(0.2, 0.8)), D["torso"])
        bl = D["belly"]; K(bl, "scale", 1, (1, 1, 1)); K(bl, "scale", f(0.25), (1.35, 1.6, 1.25))
        for i, fr in enumerate(range(f(0.25), N, 10)): K(bl, "scale", fr, (1.35, 1.6, 1.25) if i % 2 else (1.45, 1.75, 1.3))
        expr(D, 2, eyes="closed", mouth="open"); expr(D, f(0.55), eyes="normal", mouth="flat"); K(D["arms"][1], "rotation_euler", f(0.55), (0, 0, 0)); K(D["arms"][1], "rotation_euler", f(0.62), (R(-170), R(-10), 0))
        talk(D, f(0.62), f(0.95)); pl = plate((0.9, -0.3, 1.04)); appear_at(pl, f(0.75))
        caps3("SO FULL", "CAN BARELY\nBREATHE", "NEVER LEAVING FOOD\nON A PLATE AGAIN", (WHITE, YEL, (0.9, 0.85, 0.75)), cuts=(0.25, 0.5))
        cam_key(c, 1, (0.6, -4.8, 2.2), (0, 0, 1.5), lens=28); cam_key(c, N, (0.3, -3.4, 2.3), (0, 0, 1.8), lens=30)

    elif name == "again":
        house(0.85); D = dale((-1.55, 0, 0), 90, sit=True); W = waiter((0.2, 1.6, 0), 180)
        bt = empty("belt", D["torso"], (0, 0, 0.0)); box((1.0, 0.8, 0.1), INK, (0, 0, 0), bt); box((0.16, 0.05, 0.14), GOLD, (0, -0.42, 0), bt)
        K(bt, "location", f(0.08), (0, 0, 0)); K(bt, "location", f(0.16), (0, -0.4, -0.5)); K(bt, "scale", f(0.16), (1, 1, 1)); K(bt, "scale", f(0.2), (0, 0, 0))
        bp = plate((-0.4, -0.1, 1.04), r=0.75); bs, bm = steak((-0.4, -0.1, 1.07), 2.2, jacket=False, brow=None)
        K(bs, "scale", f(0.3) - 1, (0, 0, 0), "CONSTANT"); K(bs, "scale", f(0.3), (2.2,) * 3)
        steps_ = [2.2, 1.7, 1.25, 0.85, 0.45]
        for i, s_ in enumerate(steps_): K(bs, "scale", f(0.52) + i * int(N * 0.08), (s_,) * 3, "CONSTANT")
        for i, fr in enumerate(range(f(0.52), f(0.9), 4)): expr(D, fr, mouth="huge" if i % 2 else "flat"); K(D["arms"][1], "rotation_euler", fr, (R(-120 if i % 2 else -70), 0, 0))
        expr(D, f(0.92), eyes="normal", mouth="flat")
        sign("THE BIG ONE  $89", (0, 4.75, 3.2), size=(3.2, 0.08, 0.6), color=GOLD, tcol=INK, tsize=0.35)
        caps3("LOOSENS HIS BELT", "THE BIGGEST\nRIBEYE IN VALDOSTA", "EVERY GODDAMN BITE\nBUT ONE", (WHITE, (0.95, 0.6, 0.4), YEL), cuts=(0.28, 0.55))
        cam_key(c, 1, (-2.4, -3.4, 2.0), (-1.5, 0, 1.3), lens=30); cut(f(0.28), (-2.4, -3.4, 2.0), (-1.5, 0, 1.3), 30, (0.4, -4.6, 2.6), (-0.3, 0.3, 1.3), 28)
        cam_key(c, f(0.85), (-0.2, -3.0, 2.2), (-0.4, 0, 1.2), lens=30); cam_key(c, N, (-0.4, -2.2, 1.8), (-0.4, -0.1, 1.15), lens=32)

    h.finalize_caps()
    bpy.context.scene.frame_set(1)
    return N


if __name__ == "__main__":
    k = int(sys.argv[1]); N = int(sys.argv[2]); out = sys.argv[3]
    build(SHOTS[k][1], N)
    from kit import render_frames
    render_frames(out, N)
