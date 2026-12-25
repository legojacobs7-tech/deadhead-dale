"""Episode 64: Hurry Hard (random pick 2026-12-22-B)."""
import sys, random, math
sys.path.insert(0, "/home/claude/deadhead-dale/studio")

S = [l for l in '''Dale's at the curling club in Hibbing, Minnesota, for league night, holding a broom like a goddamn janitor.
Gary's the skip, which means he stands at the far end of the ice and screams at everybody like a drill sergeant at a bake sale.
Dale throws the first stone, and the stone screams the whole way down the ice, because the stone is named Bev, and Bev is scared shitless of speed.
Gary yells HURRY HARD. Dale sweeps so hard his broom catches fire, and Bev yells, slow down, you sweaty maniac.
The other team is four penguins from the zoo in Saint Paul, and they're way too fucking good at this.
They don't sweep. They just slide down the ice on their bellies and park every stone on the button, the tuxedoed little show-offs.
So Dale tries sliding on his belly. He does not stop. Through the end boards, through the bar, and out the back door, still sweeping, the dumb bastard.
He slides down Main Street through a hockey game, a funeral and a Dairy Queen, and the Dairy Queen gives him a free cone for effort.
Bev has followed him the whole way, and she's crying, because she has never been this far from home.
They catch a ride back on a snowplow driven by an otter who says curling is shuffleboard for people with frostbite, the ignorant little shit.
Last end, they're down six. Dale throws Bev, and this time Bev isn't scared. Bev is pissed.
She blasts three penguin stones off the sheet like a bowling ball through a china shop, and one penguin has to go lie down in the walk-in freezer.
Bev stops dead on the button. Gary is screaming. Dale is screaming. Bev is screaming, but that's just how she talks.
They still lose by four, because nobody on Dale's team knows how the fucking scoring works.
Winners buy the losers a beer, so the penguins buy a round of beer and raw herring, and it's the worst goddamn thing Dale's ever put in his mouth.
Next Tuesday, Dale shows up early, straps on his gripper shoe and grabs a broom.'''.split("\n")]

SHOTS = list(enumerate(['club', 'skip', 'bev', 'sweep', 'penguins', 'pslide', 'dslide', 'mainst', 'bevcry', 'plow',
                        'lastend', 'takeout', 'scream', 'lose', 'herring', 'nexttue']))

SFX = {"club": [(0.55, "crowd", 0.4)],
       "skip": [(0.25, "growl", 0.35), (0.9, "rimshot", 0.3)],
       "bev": [(0.05, "stonerumble", 0.9), (0.4, "steamscream", 0.6)],
       "sweep": [(0.08, "broomfire", 1.0), (0.72, "gasp", 0.4)],
       "penguins": [(0.25, "penguins", 0.8)],
       "pslide": [(0.15, "dotslide", 0.5), (0.5, "stonerumble", 0.5), (0.88, "tada", 0.4)],
       "dslide": [(0.3, "bellyslide", 1.0)],
       "mainst": [(0.15, "crowd", 0.5), (0.4, "organ", 0.45), (0.78, "cha", 0.5)],
       "bevcry": [(0.25, "tinysobs", 0.6)],
       "plow": [(0.05, "gravelramp", 0.5), (0.9, "scratch", 0.3)],
       "lastend": [(0.75, "growl", 0.6)],
       "takeout": [(0.15, "stonetakeout", 1.0), (0.55, "glass", 0.5), (0.85, "thud", 0.4)],
       "scream": [(0.25, "steamscream", 0.5)],
       "lose": [(0.25, "buzz", 0.5), (0.85, "trombone", 0.4)],
       "herring": [(0.18, "beercan", 0.5), (0.6, "slurpgag", 0.6)],
       "nexttue": [(0.25, "snowsteps", 0.5), (0.55, "ratchet", 0.4), (0.85, "whoosh", 0.3)]}
SFX = {k: [x for x in v if x[2] > 0] for k, v in SFX.items()}

INK = (0.08, 0.08, 0.1); GOLD = (0.95, 0.75, 0.15); RED = (0.85, 0.12, 0.1); YEL = (0.98, 0.82, 0.15); BLUE = (0.15, 0.35, 0.85)
ICE = (0.88, 0.94, 0.99); WOOD = (0.62, 0.42, 0.24); WOODD = (0.4, 0.26, 0.14); GRAN = (0.5, 0.5, 0.54); GRAND = (0.32, 0.32, 0.36)
PBLK = (0.08, 0.09, 0.12); ORNG = (0.98, 0.55, 0.1); SNOW = (0.95, 0.96, 0.98); SKY = (0.62, 0.72, 0.85); OTTER = (0.45, 0.3, 0.18)
GARYSH = (0.25, 0.45, 0.6); CLUBWALL = (0.35, 0.45, 0.62); WATER = (0.5, 0.8, 1.0); FIRE = (1.0, 0.5, 0.08); HERR = (0.75, 0.78, 0.8)
BEER = (0.95, 0.7, 0.15); CONE = (0.85, 0.65, 0.35)


def build(name, N):
    import bpy
    from kit import (reset, person, cam_key, arms, walk, expr, talk, face, hide_from, K, box, ball, cyl, cone, plane, text, empty,
                     R, WHITE, BLACK, SKIN, BROWN, MOUTH, sign, confetti)
    h = tools_ = None
    from common import tools
    h = tools(N); f = h.f; appear_at = h.appear_at; caps3 = h.caps3; cut = h.cut; mouth_go = h.mouth_go
    facebits = h.facebits; hop = h.hop; puff = h.puff; sparks = h.sparks; drips = h.drips; bubble = h.bubble; c = None

    # ------------------------------------------------------------ props
    def sheet(exp=0.85, house_y=16.0, boards=True, wall=True):
        reset(CLUBWALL); bpy.context.scene.view_settings.exposure = exp
        plane((80, 80), (0.3, 0.3, 0.34)); plane((5.0, 70), ICE, (0, 10, 0.01))
        for x in (-2.6, 2.6): box((0.2, 70, 0.35), WOOD, (x, 10, 0.17))
        house(house_y)
        if wall: box((30, 0.3, 10), CLUBWALL, (0, 30, 5)); [box((30, 0.32, 0.08), (0.28, 0.36, 0.5), (0, 29.98, 1 + k)) for k in range(9)]
        for x in (-8, 8): box((0.3, 60, 10), CLUBWALL, (x, 5, 5))
        for y in range(-4, 30, 6): box((1.4, 0.6, 0.1), (1.0, 1.0, 0.92), (0, y, 7.0))

    def house(y):
        for r, col, z in ((1.83, BLUE, 0.012), (1.22, WHITE, 0.014), (0.61, RED, 0.016), (0.15, WHITE, 0.018)):
            cyl(r, 0.004, col, (0, y, z), verts=28)

    def stone(loc, handle=RED, fc=False, brow=None, s=1.0, rot=0, parent=None):
        g = empty("stone", parent, loc); g.scale = (s,) * 3; g.rotation_euler = (0, 0, R(rot))
        cyl(0.42, 0.2, GRAN, (0, 0, 0.1), g, verts=16); cyl(0.45, 0.06, GRAND, (0, 0, 0.2), g, verts=16); cyl(0.38, 0.12, GRAN, (0, 0, 0.27), g, verts=16)
        box((0.12, 0.12, 0.14), handle, (0, 0.1, 0.38), g); box((0.12, 0.4, 0.08), handle, (0, -0.06, 0.45), g)
        m = facebits(g, (0, -0.43, 0.2), s=0.55, brow=brow) if fc else None
        return dict(root=g, mouth=m)

    def broom(parent, loc=(0, 0, 0), rot=(0, 0, 0), s=1.0):
        g = empty("broom", parent, loc); g.rotation_euler = rot; g.scale = (s,) * 3
        cyl(0.04, 1.4, (0.85, 0.85, 0.2), (0, 0, -0.5), g, verts=6); box((0.5, 0.14, 0.12), INK, (0, 0, -1.2), g); box((0.48, 0.12, 0.06), (0.75, 0.15, 0.15), (0, 0, -1.28), g)
        return g

    def penguin(loc, rot=0, s=1.0):
        g = empty("peng", None, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s,) * 3
        body = empty("pb", g, (0, 0, 0)); ball((0.7, 0.62, 1.05), PBLK, (0, 0, 0.6), body); ball((0.5, 0.3, 0.8), WHITE, (0, -0.2, 0.55), body)
        hd = empty("ph", body, (0, 0, 1.18)); ball((0.48, 0.45, 0.45), PBLK, (0, 0, 0), hd); cone(0.08, 0.0, 0.22, ORNG, (0, -0.28, -0.02), hd, rot=(R(90), 0, 0), verts=5)
        for x in (-0.11, 0.11): box((0.08, 0.04, 0.08), WHITE, (x, -0.21, 0.07), hd); box((0.04, 0.05, 0.05), BLACK, (x, -0.23, 0.07), hd)
        box((0.14, 0.04, 0.06), (0.8, 0.1, 0.1), (0, -0.33, 0.85), body)  # bow tie
        F = []
        for x in (-1, 1): fl = empty("pf", body, (x * 0.33, 0, 0.85)); box((0.08, 0.2, 0.5), PBLK, (0, 0, -0.25), fl, rot=(0, R(x * 12), 0)); F.append(fl)
        for x in (-0.14, 0.14): box((0.16, 0.24, 0.05), ORNG, (x, -0.12, 0.03), g)
        return dict(root=g, body=body, head=hd, flip=F)

    def flap(P, f0, f1, rate=4, amt=40):
        for j, fr in enumerate(range(f0, f1, rate)):
            for i, fl in enumerate(P["flip"]): K(fl, "rotation_euler", fr, (0, R((amt if j % 2 else 5) * (1 if i else -1)), 0))

    def dale(loc, rot=0, belly=True):
        D = person("dale"); D["root"].location = loc; face(D, rot); return D

    def gary(loc, rot=0):
        G = person("gary", shirt=GARYSH, pants=(0.4, 0.35, 0.3), hat=None, belly=False, mustache=False, hair=(0.6, 0.6, 0.6)); G["root"].location = loc; face(G, rot); return G

    def lie(P, loc, zrot=180):  # belly down, head toward the direction given by zrot (180: +y, 90: +x)
        P["root"].location = loc; P["root"].rotation_euler = (R(90), 0, R(zrot)); arms(P, 1, l=(170, 5), r=(170, -5))

    def street(exp=0.9):
        reset(SKY); bpy.context.scene.view_settings.exposure = exp; plane((200, 200), SNOW); plane((7, 200), (0.82, 0.85, 0.9), (0, 0, 0.01))
        for k in range(24): box((0.6, 0.04, 0.05), YEL, (0, -50 + k * 4.5, 0.02))

    def shop(loc, label, col, tcol=WHITE, w=6.0, rot=0):
        g = empty("shop", None, loc); g.rotation_euler = (0, 0, R(rot)); box((w, 5, 4.5), col, (0, 0, 2.25), g); box((w + 0.3, 5.3, 0.3), INK, (0, 0, 4.6), g)
        box((1.4, 0.1, 2.4), (0.25, 0.18, 0.1), (0, -2.52, 1.2), g); [box((1.2, 0.1, 1.2), (0.6, 0.8, 0.95), (x, -2.52, 2.3), g) for x in (-w / 3, w / 3)]
        sign(label, (loc[0], loc[1] - 2.65, 3.7), size=(w * 0.9, 0.12, 1.1), color=WHITE, tcol=tcol, tsize=0.8); return g

    def plowtruck(loc, rot=0):
        g = empty("plow", None, loc); g.rotation_euler = (0, 0, R(rot))
        box((2.4, 5.5, 1.0), ORNG, (0, 0.5, 1.2), g); box((2.4, 2.0, 1.6), ORNG, (0, -1.2, 2.4), g); box((2.2, 0.08, 1.0), (0.6, 0.8, 0.95), (0, -2.22, 2.6), g)
        box((3.6, 0.3, 1.2), (0.85, 0.75, 0.1), (0, -3.2, 0.7), g, rot=(R(-15), 0, R(12))); box((1.0, 0.2, 0.2), YEL, (0, -1.2, 3.3), g)
        for x in (-1.25, 1.25):
            for y in (-1.3, 1.8): cyl(0.55, 0.4, INK, (x, y, 0.55), g, rot=(0, R(90), 0), verts=12)
        return g

    def otter(loc, parent=None, s=1.0):
        g = empty("otter", parent, loc); g.scale = (s,) * 3; ball((0.55, 0.5, 0.7), OTTER, (0, 0, 0.35), g); hd = empty("oh", g, (0, 0, 0.85)); ball((0.45, 0.42, 0.4), OTTER, (0, 0, 0), hd)
        ball((0.28, 0.12, 0.18), (0.85, 0.75, 0.6), (0, -0.2, -0.05), hd); box((0.08, 0.04, 0.06), BLACK, (0, -0.27, 0.0), hd)
        for x in (-0.12, 0.12): box((0.06, 0.04, 0.07), BLACK, (x, -0.19, 0.09), hd); ball((0.1, 0.06, 0.1), OTTER, (x * 1.6, 0, 0.18), hd)
        m = box((0.12, 0.04, 0.03), MOUTH, (0, -0.27, -0.1), hd); m["_s"] = (0.12, 0.04, 0.03)
        return dict(root=g, head=hd, mouth=m)

    def scoreboard(loc, top, bot, col=RED):
        g = empty("sb", None, loc); box((4.2, 0.2, 2.2), INK, (0, 0, 0), g); text(top, 0.42, WHITE, (0, -0.13, 0.5), g, extrude=0.02); text(bot, 0.7, col, (0, -0.13, -0.35), g, extrude=0.02); return g

    def cone_ice(parent, loc):
        g = empty("icecone", parent, loc); cone(0.12, 0.01, 0.4, CONE, (0, 0, -0.2), g, rot=(R(180), 0, 0), verts=8); ball((0.26, 0.26, 0.26), (1.0, 0.98, 0.9), (0, 0, 0.05), g); return g

    def sweepanim(P, f0, f1, rate=4):
        for j, fr in enumerate(range(f0, f1, rate)):
            a = 1 if j % 2 else -1
            arms(P, fr, l=(55, 10 + 14 * a), r=(55, -10 + 14 * a)); K(P["torso"], "rotation_euler", fr, (R(20), 0, R(8 * a)))

    # ------------------------------------------------------------ shots
    if name == "club":
        sheet(); sign("HIBBING CURLING CLUB", (0, 29.8, 6.5), size=(9, 0.12, 1.2), color=RED, tcol=WHITE, tsize=0.75); sign("LEAGUE NIGHT", (5.2, 29.8, 4.4), size=(4.0, 0.1, 0.8), color=YEL, tcol=INK, tsize=0.45)
        for k, (x, y) in enumerate(((-1.0, 16.5), (0.6, 15.4), (1.2, 17.2))): stone((x, y, 0), RED if k % 2 else YEL, s=0.9)
        G = gary((0.2, 18.6, 0), 180)
        D = dale((0.3, 0.2, 0), 0); b = broom(D["hands"][1], (0, -0.1, 0), rot=(R(-20), 0, 0)); arms(D, 1, l=(30, 15), r=(30, -10))
        for j, fr in enumerate(range(f(0.45), N, 8)): arms(D, fr, l=(30 + (10 if j % 2 else 0), 15), r=(30 + (14 if j % 2 else -4), -10)); K(D["torso"], "rotation_euler", fr, (R(6 if j % 2 else 0), 0, 0))
        caps3("HIBBING CURLING CLUB,\nMINNESOTA", "LEAGUE NIGHT", "HOLDING A BROOM\nLIKE A GODDAMN\nJANITOR", (WHITE, YEL, RED), cuts=(0.35, 0.55))
        cam_key(c, 1, (1.5, -5.5, 3.4), (0, 6.0, 1.4), lens=26); cam_key(c, N, (0.9, -3.4, 2.6), (0.2, 1.5, 1.6), lens=26)

    elif name == "skip":
        sheet(); G = gary((0, 16.0, 0), 0); broom(G["hands"][1], (0, -0.1, 0), rot=(R(-10), 0, 0)); expr(G, 1, mouth="huge"); expr(G, 1, eyes="wide")
        for j, fr in enumerate(range(1, N, 5)): arms(G, fr, l=(100 + (40 if j % 2 else 0), 30), r=(80 + (0 if j % 2 else 50), -40)); K(G["neck"], "rotation_euler", fr, (R(-8 if j % 2 else 4), 0, 0))
        sg = sign("SKIP", (-2.0, 16.5, 3.6), size=(1.6, 0.1, 0.6), color=YEL, tcol=INK, tsize=0.4); appear_at(sg, f(0.08))
        bk = sign("BAKE SALE", (2.4, 17.0, 1.2), size=(2.0, 0.1, 0.6), color=(0.98, 0.7, 0.8), tcol=RED, tsize=0.34); appear_at(bk, f(0.62))
        tb = empty("tb", None, (2.4, 16.6, 0)); box((1.8, 0.8, 0.08), WHITE, (0, 0, 0.9), tb); [box((0.08, 0.08, 0.9), INK, (x, y, 0.45), tb) for x in (-0.8, 0.8) for y in (-0.3, 0.3)]
        for k in range(4): ball((0.28, 0.28, 0.14), (0.7, 0.45, 0.2), (-0.6 + k * 0.4, 0, 1.0), tb)
        appear_at(tb, f(0.62))
        caps3("GARY'S THE SKIP", "SCREAMS AT\nEVERYBODY", "LIKE A DRILL\nSERGEANT AT A\nBAKE SALE", (GARYSH, WHITE, RED), cuts=(0.3, 0.55))
        cam_key(c, 1, (0.4, 8.5, 2.6), (0, 16.0, 1.8), lens=28); cam_key(c, N, (0.2, 11.0, 2.4), (0, 16.0, 1.9), lens=28)

    elif name == "bev":
        sheet(); B = stone((0, 3.0, 0), YEL, fc=True, brow="sad", s=1.1); g = B["root"]; mouth_go(B["mouth"], f(0.2), N, rate=2, amt=6)
        K(g, "location", 1, (0, 1.0, 0), "LINEAR"); K(g, "location", N, (0, 14.0, 0), "LINEAR"); K(g, "rotation_euler", N, (0, 0, R(160)), "LINEAR")
        D = dale((0, -0.4, 0), 0); D["root"].location = (0.2, -0.4, -0.35); arms(D, 1, l=(20, 10), r=(75, -5)); K(D["torso"], "rotation_euler", 1, (R(25), 0, 0)); [K(l, "rotation_euler", 1, (R(60 if i else -70), 0, 0)) for i, l in enumerate(D["legs"])]
        nm = sign("BEV", (0, 8, 2.6), size=(1.4, 0.1, 0.6), color=WHITE, tcol=YEL, tsize=0.45); K(nm, "location", f(0.35), (0, 8, 2.6)); appear_at(nm, f(0.45)); K(nm, "location", N, (0, 14, 2.4), "LINEAR")
        caps3("THE STONE\nSCREAMS", "HER NAME\nIS BEV", "SCARED SHITLESS\nOF SPEED", (WHITE, YEL, RED), cuts=(0.4, 0.65))
        cam_key(c, 1, (1.6, -3.4, 2.0), (0, 2.0, 0.6), lens=26); cam_key(c, f(0.4), (1.4, 3.0, 1.6), (0, 8.0, 0.4), lens=26); cam_key(c, N, (1.3, 9.5, 1.5), (0, 14.0, 0.3), lens=26)

    elif name == "sweep":
        sheet(); B = stone((0, 6.0, 0), YEL, fc=True, brow="angry", s=1.1); g = B["root"]; K(g, "location", 1, (0, 5.0, 0), "LINEAR"); K(g, "location", N, (0, 9.0, 0), "LINEAR"); K(g, "rotation_euler", N, (0, 0, R(30)), "LINEAR")
        D = dale((0.9, 4.4, 0), 0); K(D["root"], "location", 1, (0.9, 4.4, 0), "LINEAR"); K(D["root"], "location", N, (0.9, 8.4, 0), "LINEAR"); face(D, 165)
        bm = broom(D["hands"][1], (0, -0.1, 0), rot=(R(-10), 0, 0)); sweepanim(D, 1, N, rate=3); expr(D, f(0.2), eyes="wide", mouth="open")
        fi = f(0.38)
        for k in range(10):
            o = cone(0.15, 0.0, 0.5, random.Random(k).choice([FIRE, YEL, RED]), (0, 0, -1.1), bm, verts=6); o.location = (random.Random(k + 9).uniform(-0.25, 0.25), 0, -1.0)
            K(o, "scale", fi - 1, (0, 0, 0), "CONSTANT"); [K(o, "scale", fr, (1, 1, 0.6 + ((fr // 3 + k) % 4) * 0.35), "LINEAR") for fr in range(fi, N, 3)]
        puff((0.9, 7.0, 1.2), fi, n=8, col=(0.4, 0.4, 0.42), size=0.4, gap=5, life=22, rise=1.6)
        hy = bubble("HURRY\nHARD!", (1.0, 3.0, 3.0), col=RED, w=2.0, h=1.0, ts=0.38, rot=180); appear_at(hy, f(0.04)); hide_from(hy, f(0.35))
        bu = bubble("SLOW DOWN!", (-1.0, 7.0, 1.8), col=YEL, w=2.2, h=0.6, ts=0.32, rot=180); appear_at(bu, f(0.68)); mouth_go(B["mouth"], f(0.66), N, rate=3)
        caps3("HURRY HARD!", "HIS BROOM\nCATCHES FIRE", "SLOW DOWN, YOU\nSWEATY MANIAC", (RED, FIRE, YEL), cuts=(0.33, 0.66))
        cam_key(c, 1, (-2.2, 11.5, 2.6), (0.5, 5.2, 1.0), lens=26); cam_key(c, N, (-2.2, 14.5, 2.6), (0.5, 8.6, 1.0), lens=26)

    elif name == "penguins":
        sheet(); sign("ST. PAUL ZOO", (0, 29.8, 4.6), size=(5.0, 0.1, 0.9), color=(0.2, 0.55, 0.3), tcol=WHITE, tsize=0.55)
        P = [penguin((-2.0 + k * 1.3, 4.0, 0), 0, 1.0) for k in range(4)]
        for k, Pg in enumerate(P):
            broom(Pg["flip"][1], (0, -0.1, -0.4), rot=(R(-15), 0, 0), s=0.6); hop(Pg["root"], 1 + k * 2, f(0.6), h=0.12, rate=8)
            [K(Pg["head"], "rotation_euler", fr, (0, 0, R(18 if (j + k) % 2 else -18))) for j, fr in enumerate(range(f(0.6), N, 10))]
        sm = sign("4 - 0", (3.2, 6.0, 3.4), size=(1.8, 0.1, 0.8), color=INK, tcol=GOLD, tsize=0.5); appear_at(sm, f(0.6))
        caps3("THE OTHER TEAM", "FOUR PENGUINS\nFROM THE ZOO\nIN SAINT PAUL", "WAY TOO FUCKING\nGOOD AT THIS", (WHITE, (0.5, 0.85, 1.0), RED), cuts=(0.2, 0.55))
        cam_key(c, 1, (0.2, -3.6, 2.2), (0, 4.0, 1.2), lens=28); cam_key(c, N, (0.2, -1.6, 1.8), (0, 4.0, 1.0), lens=28)

    elif name == "pslide":
        sheet()
        for k in range(3): stone(((k - 1) * 0.5, 16.0 + (k % 2) * 0.35, 0), YEL, s=0.9)
        Pg = penguin((0, 4.0, 0.35), 0, 1.0); r = Pg["root"]; r.rotation_euler = (R(-80), 0, R(180)); sl = f(0.25)
        K(r, "location", sl - 1, (0, 2.0, 0.35)); K(r, "location", f(0.8), (0, 14.6, 0.35)); flap(Pg, 1, N, rate=5, amt=30)
        st = stone((0, 2.8, 0), YEL, s=0.9)["root"]; K(st, "location", sl - 1, (0, 2.8, 0)); K(st, "location", f(0.82), (0, 15.6, 0))
        brk = f(0.82); K(r, "rotation_euler", brk, (R(-80), 0, R(180))); K(r, "rotation_euler", brk + 8, (0, 0, R(180)))
        caps3("THEY DON'T\nSWEEP", "BELLY-SLIDE\nTO THE BUTTON", "TUXEDOED LITTLE\nSHOW-OFFS", (WHITE, (0.5, 0.85, 1.0), RED), cuts=(0.25, 0.6))
        cam_key(c, 1, (2.6, -0.4, 2.0), (0, 4.0, 0.6), lens=26); cam_key(c, f(0.6), (2.6, 8.0, 2.4), (0, 13.0, 0.5), lens=26); cam_key(c, N, (2.0, 11.6, 2.4), (0, 16.0, 0.4), lens=26)

    elif name == "dslide":
        sheet(); D = dale((0, 0, 0)); lie(D, (0, 2.0, 0.45), 180); broom(D["hands"][1], (0, -0.1, 0), rot=(R(-10), 0, 0)); r = D["root"]
        K(r, "location", 1, (0, 2.0, 0.45), "LINEAR"); K(r, "location", f(0.4), (0, 22.0, 0.45), "LINEAR"); expr(D, 1, eyes="wide", mouth="huge")
        bd = empty("boards", None, (0, 24.0, 0)); [box((0.5, 0.15, 1.2), WOOD, (x, 0, 0.6), bd) for x in (-2.0, -1.0, 0.0, 1.0, 2.0)]
        hit = f(0.33); sparks(hit, hit + 16, (0, 24.0, 0.8), n=22, color=WOOD, spread=3.0, size=0.25, seed=3)
        X = 70  # bar + back door set, cut in
        plane((40, 40), (0.35, 0.22, 0.12), (X, 0, 0.02)); box((30, 0.3, 8), (0.5, 0.18, 0.15), (X, 8, 4)); bar = empty("bar", None, (X - 2.5, 2.5, 0)); box((1.2, 10, 1.2), WOODD, (0, 0, 0.6), bar)
        for k in range(8): cyl(0.1, 0.3, (0.8, 0.9, 0.95), (0, -4 + k * 1.1, 1.35), bar, verts=8)
        ex = sign("EXIT", (X + 0.0, 7.8, 4.0), size=(1.6, 0.1, 0.6), color=RED, tcol=WHITE, tsize=0.4); dr = empty("door", None, (X - 0.9, 7.85, 0)); box((1.8, 0.1, 3.0), (0.3, 0.3, 0.32), (0.9, 0, 1.5), dr)
        D2 = dale((0, 0, 0)); lie(D2, (X, -8, 0.45), 180); broom(D2["hands"][1], (0, -0.1, 0), rot=(R(-10), 0, 0)); expr(D2, 1, eyes="wide", mouth="huge"); r2 = D2["root"]
        ct = f(0.42); K(r2, "location", ct, (X, -6, 0.45), "LINEAR"); K(r2, "location", f(0.85), (X, 9.5, 0.45), "LINEAR"); sweepanim(D2, ct, N, rate=4)
        K(dr, "rotation_euler", f(0.78), (0, 0, 0)); K(dr, "rotation_euler", f(0.82), (0, 0, R(100)))
        gl = f(0.55); sparks(gl, gl + 14, (X - 1.6, 1.0, 1.4), n=20, color=(0.8, 0.9, 0.95), spread=2.5, size=0.12, seed=5)
        sg = sign("SO DALE TRIES\nSLIDING ON HIS BELLY", (0, 12, 2.8), size=(4.2, 0.1, 1.2), color=WHITE, tcol=INK, tsize=0.38); hide_from(sg, f(0.12))
        caps3("DALE TRIES IT", "HE DOES\nNOT STOP", "STILL SWEEPING,\nTHE DUMB BASTARD", (WHITE, YEL, RED), cuts=(0.15, 0.45))
        cut(ct, (0.8, 18.0, 2.4), (0, 24, 0.8), 26, (X + 4.5, -3.0, 2.6), (X, 4.0, 1.0), 24)
        cam_key(c, 1, (1.2, -2.0, 2.2), (0, 3.0, 0.6), lens=26); cam_key(c, ct - 2, (0.8, 18.0, 2.4), (0, 24, 0.8), lens=26); cam_key(c, N, (X + 4.0, 2.0, 2.6), (X, 8.0, 1.0), lens=24)

    elif name == "mainst":
        street()
        for k, (lab, col, tcol) in enumerate((("HOCKEY RINK", (0.3, 0.45, 0.7), BLUE), ("FUNERAL HOME", (0.35, 0.32, 0.38), INK), ("DAIRY QUEEN", (0.92, 0.9, 0.88), RED))):
            shop((-14 + k * 14, 7.5, 0), lab, col, tcol=tcol, w=7.0)
        sb = empty("hock", None, (-14, 2.5, 0)); [person("h%d" % i, shirt=random.Random(i).choice([RED, BLUE]), hat="hardhat" if i % 2 else None, belly=False, mustache=False) for i in range(0)]
        for i in range(3): P = person("h%d" % i, shirt=(RED if i % 2 else BLUE), hat=None, belly=False, mustache=False); P["root"].location = (-16 + i * 2, 2.2, 0); face(P, 180); arms(P, 1, l=(60, 10), r=(60, -10))
        cf = empty("coffin", None, (0, 2.8, 0)); box((2.4, 0.9, 0.7), WOODD, (0, 0, 0.9), cf); [box((0.1, 0.1, 0.6), INK, (x, 0, 0.3), cf) for x in (-1.0, 1.0)]
        for i in range(2): P = person("m%d" % i, shirt=INK, hat=None, belly=False, mustache=False, hair=(0.3, 0.3, 0.3)); P["root"].location = (-1.6 + i * 3.2, 3.4, 0); face(P, 180)
        D = dale((0, 0, 0)); lie(D, (-24, 0.5, 0.45), 90); broom(D["hands"][1], (0, -0.1, 0), rot=(R(-10), 0, 0)); r = D["root"]; expr(D, 1, eyes="wide")
        K(r, "location", 1, (-24, 0.5, 0.45), "LINEAR"); K(r, "location", N, (18, 0.5, 0.45), "LINEAR"); sweepanim(D, 1, N, rate=5)
        ic = cone_ice(D["hands"][0], (0, -0.2, -0.1)); K(ic, "scale", f(0.72), (0, 0, 0), "CONSTANT"); K(ic, "scale", f(0.74), (1.5, 1.5, 1.5), "CONSTANT")
        pk = empty("puck", None, (-14, 1.2, 0.05)); cyl(0.15, 0.08, INK, (0, 0, 0), pk, verts=10)
        caps3("DOWN MAIN STREET", "A HOCKEY GAME,\nA FUNERAL,\nA DAIRY QUEEN", "FREE CONE\nFOR EFFORT", (WHITE, YEL, RED), cuts=(0.15, 0.68))
        cam_key(c, 1, (-22, -7.0, 3.2), (-19, 3, 1.4), lens=24); cam_key(c, f(0.5), (-2, -7.6, 3.2), (0, 3, 1.4), lens=24); cam_key(c, N, (17, -7.0, 3.2), (17.5, 3, 1.2), lens=24)

    elif name == "bevcry":
        street(); shop((-3, 14, 0), "DAIRY QUEEN", (0.92, 0.9, 0.88), tcol=RED, w=7.0); shop((6, 14, 0), "HIBBING HARDWARE", (0.6, 0.35, 0.25), w=7.0)
        B = stone((0, 0.6, 0), YEL, fc=True, brow="sad", s=1.3); drips(B["root"], [(-0.1, -0.46, 0.24), (0.1, -0.46, 0.24)], 1, N, fall=0.3, size=0.05, per=10)
        K(B["root"], "location", 1, (-4.0, 0.6, 0)); K(B["root"], "location", f(0.35), (0, 0.6, 0)); mouth_go(B["mouth"], f(0.4), N, rate=6)
        mp = sign("YOU ARE\nHERE", (2.6, 2.0, 1.6), size=(1.4, 0.1, 0.9), color=YEL, tcol=INK, tsize=0.3); appear_at(mp, f(0.65))
        caps3("BEV FOLLOWED\nHIM THE WHOLE WAY", "SHE'S CRYING", "NEVER BEEN THIS\nFAR FROM HOME", (YEL, (0.5, 0.8, 1.0), WHITE), cuts=(0.35, 0.6))
        cam_key(c, 1, (0.3, -4.6, 1.5), (0, 1.0, 0.6), lens=28); cam_key(c, N, (0.2, -2.8, 1.0), (0, 0.6, 0.45), lens=28)

    elif name == "plow":
        street(); g = plowtruck((0, 0, 0), 0); O = otter((0.3, -1.3, 2.2), g, 0.9); mouth_go(O["mouth"], f(0.3), N - 4, rate=4)
        D = dale((0, 0, 0)); D["root"].parent = g; D["root"].location = (-0.4, 1.6, 1.7); face(D, 180); D["root"].rotation_euler = (0, 0, R(160)); arms(D, 1, l=(40, 20), r=(40, -20))
        B = stone((0.7, 2.4, 1.7), YEL, fc=True, s=0.9, parent=g)
        K(g, "location", 1, (0, -30, 0), "LINEAR"); K(g, "location", N, (0, 4, 0), "LINEAR"); [K(g, "rotation_euler", fr, (0, 0, R(180))) for fr in (1,)]
        sp_ = [sparks(fr, fr + 12, (0, 0, 0.5), n=4, color=SNOW, spread=2.0, size=0.2, seed=fr) for fr in ()]
        bu = bubble("SHUFFLEBOARD FOR\nFROSTBITE PEOPLE", (-2.6, 0, 4.2), col=OTTER, w=3.4, h=1.0, ts=0.3); bu.parent = g; appear_at(bu, f(0.38))
        caps3("A SNOWPLOW\nDRIVEN BY\nAN OTTER", "CURLING IS\nSHUFFLEBOARD FOR\nPEOPLE WITH\nFROSTBITE", "THE IGNORANT\nLITTLE SHIT", (ORNG, WHITE, RED), cuts=(0.35, 0.78))
        cam_key(c, 1, (5.0, -36.0, 3.6), (0, -28, 2.2), lens=26); cam_key(c, N, (5.5, -4.0, 3.6), (0, 3, 2.2), lens=26)

    elif name == "lastend":
        sheet(); sbd = scoreboard((-4.5, 29.6, 5.5), "LAST END", "DOWN 6"); G = gary((0, 16.0, 0), 0); expr(G, 1, mouth="open")
        B = stone((0, 1.2, 0), YEL, fc=True, brow="angry", s=1.3); g = B["root"]; D = dale((1.9, 0.6, 0), -30); arms(D, 1, l=(10, 10), r=(60, -10))
        pi = f(0.72); [K(g, "location", fr, ((0.04 if j % 2 else -0.04), 1.2, 0)) for j, fr in enumerate(range(pi, N, 2))]
        for k in range(6): o = box((0.25, 0.04, 0.06), RED, (0, 0, 0)); o.parent = g; o.location = (-0.3 + (k % 3) * 0.3, -0.5, 0.48 + (k // 3) * 0.1); o.rotation_euler = (0, R(40 if k % 2 else -40), 0); appear_at(o, pi)
        puff((0, 1.2, 0.7), pi, n=6, col=(0.95, 0.95, 0.95), size=0.25, gap=4, life=20, rise=1.0)
        caps3("LAST END.\nDOWN SIX.", "BEV ISN'T\nSCARED", "BEV IS\nPISSED", (WHITE, YEL, RED), cuts=(0.4, 0.66))
        cam_key(c, 1, (0.8, -3.6, 2.4), (0, 4.0, 1.4), lens=26); cam_key(c, f(0.6), (0.4, -2.0, 1.4), (0, 1.2, 0.5), lens=28); cam_key(c, N, (0.3, -1.2, 1.0), (0, 1.2, 0.45), lens=28)

    elif name == "takeout":
        sheet(); B = stone((0, 10, 0), YEL, fc=True, brow="angry", s=1.1); g = B["root"]; hit = f(0.15)
        K(g, "location", 1, (0, 11.0, 0), "LINEAR"); K(g, "location", hit, (0, 15.2, 0), "LINEAR"); K(g, "location", hit + 6, (0, 15.6, 0))
        for k, (x, y, dx, dy) in enumerate(((-0.6, 16.0, -9, 6), (0.0, 16.2, 2, 12), (0.6, 15.9, 9, 5))):
            s_ = stone((x, y, 0), RED, s=0.9)["root"]; K(s_, "location", hit, (x, y, 0)); K(s_, "location", hit + 14, (x + dx, y + dy, 2.0 + k), "LINEAR"); K(s_, "rotation_euler", hit + 14, (R(200), R(90 * k), 0), "LINEAR")
        sparks(hit, hit + 12, (0, 16, 0.4), n=20, color=(0.85, 0.85, 0.9), spread=2.0, size=0.12)
        Pg = penguin((2.0, 17.6, 0), -20, 1.0); hw = f(0.62); K(Pg["root"], "location", hw, (2.0, 17.6, 0), "LINEAR"); K(Pg["root"], "location", N, (5.5, 24.0, 0), "LINEAR"); K(Pg["root"], "rotation_euler", hw, (0, 0, R(-30)))
        flap(Pg, hw, N, rate=6, amt=15); K(Pg["head"], "rotation_euler", hw, (R(25), 0, 0))
        fz = sign("WALK-IN\nFREEZER", (6.0, 26, 2.2), size=(2.4, 0.1, 1.2), color=(0.7, 0.85, 0.95), tcol=INK, tsize=0.4); appear_at(fz, f(0.66))
        caps3("THREE PENGUIN\nSTONES", "LIKE A BOWLING\nBALL THROUGH A\nCHINA SHOP", "ONE PENGUIN HAS\nTO GO LIE DOWN", (WHITE, YEL, (0.5, 0.85, 1.0)), cuts=(0.2, 0.55))
        cam_key(c, 1, (2.6, 9.0, 2.6), (0, 15.4, 0.8), lens=26); cam_key(c, N, (3.4, 11.0, 3.0), (2.6, 19.0, 1.0), lens=26)

    elif name == "scream":
        sheet(); B = stone((0, 16.0, 0), YEL, fc=True, brow="angry", s=1.3); G = gary((-1.6, 17.0, 0), 25); D = dale((1.6, 17.0, 0), -25)
        bb = f(0.3); dd = f(0.45); vv = f(0.62)
        expr(G, bb, eyes="wide", mouth="huge"); arms(G, bb, l=(150, 20), r=(150, -20)); expr(D, dd, eyes="wide", mouth="huge"); arms(D, dd, l=(150, 20), r=(150, -20))
        mouth_go(B["mouth"], vv, N, rate=2, amt=6); [hop(P["root"], s0, N, h=0.15, rate=5) for P, s0 in ((G, bb), (D, dd))]
        caps3("BEV STOPS DEAD\nON THE BUTTON", "EVERYBODY IS\nSCREAMING", "THAT'S JUST\nHOW SHE TALKS", (YEL, WHITE, RED), cuts=(0.3, 0.62))
        cam_key(c, 1, (0.4, 9.6, 3.0), (0, 16.5, 1.3), lens=26); cam_key(c, N, (0.2, 11.4, 2.4), (0, 16.4, 1.2), lens=26)

    elif name == "lose":
        sheet(); sbd = scoreboard((0, 29.6, 5.2), "FINAL", "LOST BY 4"); D = dale((-0.9, 20.0, 0), 0); G = gary((0.9, 20.0, 0), 0)
        for P in (D, G): arms(P, 1, l=(5, 5), r=(160, -40)); K(P["neck"], "rotation_euler", 1, (0, R(12), 0))
        for j, fr in enumerate(range(f(0.3), N, 6)): [arms(P, fr, l=(5, 5), r=(150 + (15 if j % 2 else 0), -40)) for P in (D, G)]
        qs = [text("?", 0.8, YEL, (-1.6 + k * 1.1, 21.0, 3.2), extrude=0.04) for k in range(4)]; [appear_at(q, f(0.5) + k * 4) for k, q in enumerate(qs)]
        bk = sign("RULE BOOK", (2.6, 20.6, 1.0), size=(1.2, 0.3, 0.8), color=RED, tcol=WHITE, tsize=0.22); K(bk, "rotation_euler", 1, (0, 0, 0)); K(bk, "location", f(0.8), (2.6, 20.6, 1.0)); K(bk, "location", N, (6, 24, 0.3), "LINEAR"); K(bk, "rotation_euler", N, (R(180), 0, R(200)), "LINEAR")
        caps3("THEY STILL LOSE\nBY FOUR", "NOBODY KNOWS", "HOW THE FUCKING\nSCORING WORKS", (WHITE, YEL, RED), cuts=(0.35, 0.55))
        cam_key(c, 1, (0.4, 13.0, 3.2), (0, 22.0, 2.6), lens=26); cam_key(c, N, (0.2, 15.0, 2.8), (0, 21.0, 2.0), lens=26)

    elif name == "herring":
        reset((0.4, 0.22, 0.15)); bpy.context.scene.view_settings.exposure = 0.85; plane((40, 40), (0.35, 0.22, 0.12)); box((30, 0.3, 8), (0.5, 0.18, 0.15), (0, 4, 4))
        sign("CLUB BAR", (0, 3.8, 4.4), size=(3.2, 0.1, 0.8), color=GOLD, tcol=INK, tsize=0.5); tb = empty("tb", None, (0, 1.2, 0)); box((3.6, 1.4, 0.1), WOOD, (0, 0, 1.0), tb); [box((0.1, 0.1, 1.0), WOODD, (x, y, 0.5), tb) for x in (-1.6, 1.6) for y in (-0.6, 0.6)]
        for k in range(4): cyl(0.13, 0.35, BEER, (-1.3 + k * 0.85, 1.0, 1.23), verts=8)
        pl = empty("plate", None, (0, 0.8, 1.06)); cyl(0.4, 0.04, WHITE, (0, 0, 0), pl, verts=14); [ball((0.5, 0.14, 0.1), HERR, (0, -0.15 + k * 0.15, 0.06), pl) for k in range(3)]
        P = [penguin((-2.6 + k * 1.6, 2.4, 0), 180 + (k - 1.5) * 10, 0.9) for k in (0, 1, 3)]
        for k, Pg in enumerate(P): flap(Pg, 1 + k * 3, f(0.4), rate=6, amt=50)
        D = dale((0.2, -0.4, 0), 0); hf = empty("hf", D["hands"][1], (0, -0.15, -0.1)); ball((0.4, 0.12, 0.1), HERR, (0, 0, 0), hf); appear_at(hf, f(0.5))
        arms(D, f(0.48), l=(10, 10), r=(10, -10)); arms(D, f(0.56), l=(10, 10), r=(150, -5)); gg = f(0.66); expr(D, gg, eyes="closed", mouth="huge"); K(D["torso"], "rotation_euler", gg, (0, 0, 0)); K(D["torso"], "rotation_euler", gg + 6, (R(-12), 0, 0))
        [K(D["neck"], "rotation_euler", fr, (0, 0, R(10 if j % 2 else -10))) for j, fr in enumerate(range(gg, N, 3))]
        caps3("WINNERS BUY\nTHE LOSERS A BEER", "BEER AND\nRAW HERRING", "THE WORST\nGODDAMN THING", (GOLD, (0.75, 0.85, 0.95), RED), cuts=(0.35, 0.66))
        cam_key(c, 1, (0.3, -4.6, 2.9), (0, 1.0, 1.8), lens=28); cam_key(c, N, (0.3, -3.2, 2.7), (0.1, 0.4, 2.2), lens=28)

    elif name == "nexttue":
        sheet(); sg = sign("NEXT TUESDAY", (0, 29.8, 5.0), size=(5.6, 0.1, 1.0), color=(0.95, 0.55, 0.15), tcol=WHITE, tsize=0.6)
        bn = empty("bench", None, (-1.6, 1.6, 0)); box((2.4, 0.6, 0.1), WOOD, (0, 0, 0.55), bn); [box((0.1, 0.5, 0.55), WOODD, (x, 0, 0.27), bn) for x in (-1.0, 1.0)]
        rack = empty("rack", None, (1.6, 2.2, 0)); box((1.2, 0.2, 1.8), WOODD, (0, 0, 0.9), rack); bm = broom(None, (1.6, 2.0, 1.9), rot=(0, 0, 0))
        D = dale((-3.8, -1.0, 0), 90); walk(D, 1, f(0.3), (-3.8, -1.0, 0), (-1.2, 0.9, 0), step=6); face(D, 30, f(0.3))
        sh = f(0.4); K(D["torso"], "rotation_euler", sh, (0, 0, 0)); K(D["torso"], "rotation_euler", sh + 6, (R(40), 0, 0)); arms(D, sh + 6, l=(80, 5), r=(80, -5)); K(D["torso"], "rotation_euler", f(0.68), (R(40), 0, 0)); K(D["torso"], "rotation_euler", f(0.72), (0, 0, 0))
        gs = box((0.38, 0.5, 0.06), (0.1, 0.1, 0.1), (0, -0.06, -0.12), D["legs"][0]); appear_at(gs, f(0.58))
        walk(D, f(0.74), f(0.88), (-1.2, 0.9, 0), (1.0, 1.6, 0), step=6); gb = f(0.9); bm.parent = None
        K(bm, "location", gb - 1, (1.6, 2.0, 1.9)); K(bm, "location", gb, (1.35, 1.25, 1.55)); arms(D, gb, l=(5, 5), r=(40, -10))
        caps3("NEXT TUESDAY,\nDALE SHOWS UP EARLY", "STRAPS ON HIS\nGRIPPER SHOE", "AND GRABS\nA BROOM", ((0.95, 0.6, 0.2), WHITE, YEL), cuts=(0.4, 0.74))
        cam_key(c, 1, (-0.4, -6.4, 2.8), (-1.2, 1.0, 1.4), lens=26); cam_key(c, N, (0.2, -4.6, 2.6), (0.4, 1.4, 1.5), lens=26)

    h.finalize_caps()
    bpy.context.scene.frame_set(1)
    return N


if __name__ == "__main__":
    k = int(sys.argv[1]); N = int(sys.argv[2]); out = sys.argv[3]
    build(SHOTS[k][1], N)
    from kit import render_frames
    render_frames(out, N)
