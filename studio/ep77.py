"""Episode 77: Coat Check (random pick 2026-12-30-D)."""
import sys, random, math
sys.path.insert(0, "/home/claude/deadhead-dale/studio")

S = [l for l in '''Dale's working the coat check at a fancy winter ball at a country club in Lexington, Kentucky.
Two hundred coats come in, and the second they hit the hangers they start talking shit about each other's linings.
A fur coat says it used to be three raccoons, and it's still pissed about it, mostly at the lady wearing it.
A puffy jacket sheds feathers every time somebody insults it, and the fur coat calls it a garbage bag with goddamn sleeves.
An old man checks a coat with a live chinchilla in the sleeve, and the chinchilla demands hook number one, the entitled little turd.
The paper tickets keep swapping hooks when Dale's not looking, and giggling, because they think it's the funniest shit in the world.
At midnight, two hundred drunk rich people line up at once, all holding the wrong goddamn ticket.
Dale goes in the back for coat 117, and the rack just keeps going, a quarter mile, back into the dark.
Way back there are coats nobody ever picked up, from every party since 1983, and they've built a little town with a leather jacket for mayor.
The mayor says nobody ever comes back for them, and frankly they're sick of that shit.
They've got a church made of umbrellas and a bar where the scarves get hammered, and a tweed blazer behind the bar calls Dale a sweaty peasant.
Coat 117 is a camel-hair overcoat, and it won't go home, because its owner eats chicken wings in it, the sloppy jackass.
Dale works out a deal: the overcoat goes home, but the guy has to take it to dinner once a month somewhere with no goddamn wings.
He comes back out with two hundred coats in his arms, hands them out by smell, and gets every damn one right.
By one a.m. everybody's gone except the chinchilla, who's already calling dibs on hook one for next year, the pushy little bastard.
Then the door swings open, a blast of cold comes in, and somebody hands Dale a fur coat that's already bitching about the drive.'''.split("\n")]

SHOTS = list(enumerate(['coatcheck', 'hangers', 'fur', 'puffy', 'chinchilla', 'tickets', 'midnight', 'longrack',
                        'town', 'mayor', 'bar', 'overcoat', 'deal', 'handout', 'oneam', 'door']))

SFX = {"coatcheck": [(0.05, "gallery", 0.5)],
       "hangers": [(0.05, "hangerslide", 0.8), (0.4, "whispers", 0.4)],
       "fur": [(0.4, "growl", 0.4)],
       "puffy": [(0.1, "featherpoof", 0.8), (0.82, "rimshot", 0.35)],
       "chinchilla": [(0.35, "chinchilla", 0.8)],
       "tickets": [(0.25, "ticketgiggle", 0.8)],
       "midnight": [(0.05, "clockchime", 0.6), (0.35, "party", 0.4)],
       "longrack": [(0.05, "hangerslide", 0.5), (0.3, "steps", 0.4)],
       "town": [(0.3, "churchbell", 0.4)],
       "mayor": [(0.1, "gavel", 0.5)],
       "bar": [(0.1, "jukebox", 0.3), (0.45, "tinybeers", 0.5)],
       "overcoat": [(0.5, "chomp", 0.5), (0.85, "trombone", 0.3)],
       "deal": [(0.6, "stamp", 0.6), (0.85, "tada", 0.3)],
       "handout": [(0.1, "hangerslide", 0.4), (0.6, "applause", 0.5), (0.85, "ding", 0.3)],
       "oneam": [(0.4, "chinchilla", 0.6)],
       "door": [(0.05, "slam", 0.4), (0.1, "coldblast", 0.8)]}

INK = (0.08, 0.08, 0.1); RED = (0.85, 0.1, 0.08); YEL = (0.98, 0.82, 0.15); ORNG = (0.95, 0.5, 0.1)
GOLD = (0.85, 0.68, 0.25); WOOD = (0.45, 0.28, 0.14); CARPET = (0.45, 0.08, 0.1); WALL = (0.9, 0.86, 0.75)
FUR = (0.5, 0.4, 0.32); PUFF = (0.2, 0.55, 0.85); CAMEL = (0.78, 0.6, 0.38); LEATHER = (0.12, 0.1, 0.09)
TWEED = (0.5, 0.45, 0.35); CHIN = (0.7, 0.7, 0.72); TICKET = (0.98, 0.9, 0.55); DARK = (0.06, 0.05, 0.08)

COATCOLS = [(0.15, 0.15, 0.2), (0.55, 0.1, 0.12), (0.2, 0.35, 0.25), CAMEL, (0.35, 0.3, 0.5), (0.6, 0.6, 0.62), (0.1, 0.2, 0.45), (0.45, 0.3, 0.2)]


def build(name, N):
    import bpy
    from kit import (reset, person, cam_key, arms, walk, expr, talk, face, hide_from, K, box, ball, cyl, cone, plane, text, empty,
                     R, WHITE, BLACK, SKIN, BROWN, MOUTH, sign, confetti, shake, cry, podium)
    from common import tools
    h = tools(N); f = h.f; appear_at = h.appear_at; caps3 = h.caps3; mouth_go = h.mouth_go; facebits = h.facebits
    hop = h.hop; puff = h.puff; sparks = h.sparks; bubble = h.bubble; drips = h.drips; c = None

    def dale(loc, rot=0, s=1.0):
        D = person("dale"); D["root"].location = loc; D["root"].scale = (s,) * 3; face(D, rot)
        box((0.25, 0.05, 0.12), BLACK, (0, -0.42, 0.68), D["torso"])  # bow tie
        return D

    def coat(loc, col, s=1.0, parent=None, rot=0, faces=True, brow=None, kind=None, label=None):
        g = empty("coat", parent, loc); g.scale = (s,) * 3; g.rotation_euler = (0, 0, R(rot))
        box((0.5, 0.04, 0.04), (0.6, 0.6, 0.62), (0, 0, 0), g); cyl(0.02, 0.2, (0.6, 0.6, 0.62), (0, 0, 0.1), g, verts=4)
        if kind == "puffy":
            for k in range(4): box((0.75 - k * 0.02, 0.35, 0.28), col, (0, 0, -0.2 - k * 0.27), g)
            for x in (-1, 1): box((0.18, 0.3, 0.95), col, (x * 0.45, 0, -0.6), g)
        elif kind == "fur":
            box((0.7, 0.32, 1.2), col, (0, 0, -0.65), g)
            for k in range(3): box((0.72, 0.33, 0.08), (0.2, 0.15, 0.12), (0, 0, -0.4 - k * 0.35), g)
            for x in (-1, 1): box((0.18, 0.28, 1.0), col, (x * 0.44, 0, -0.62), g)
            ball((0.85, 0.4, 0.25), col, (0, 0, -0.02), g)
        else:
            box((0.66, 0.24, 1.25), col, (0, 0, -0.66), g)
            for x in (-1, 1): box((0.16, 0.22, 1.05), col, (x * 0.42, 0, -0.6), g); box((0.18, 0.05, 0.5), tuple(v * 0.8 for v in col), (x * 0.13, -0.13, -0.3), g, rot=(0, R(x * 15), 0))
        m = None
        if faces: m = facebits(g, (0, -0.2 if kind != "puffy" else -0.19, -0.45), s=0.8, brow=brow)
        if label: text(label, 0.12, WHITE, (0, -0.2, -1.0), g, extrude=0.005)
        return g, m

    def ballroom(exp=0.62):
        reset((0.3, 0.25, 0.3)); bpy.context.scene.view_settings.exposure = exp
        plane((80, 80), CARPET)
        for x in range(-30, 31, 3): box((0.05, 80, 0.01), (0.55, 0.15, 0.15), (x, 0, 0.005))
        box((80, 0.3, 10), WALL, (0, 16, 5)); box((80, 0.35, 0.4), GOLD, (0, 15.8, 3.5))
        for x in (-12, -4, 4, 12):
            ch = empty("chand", None, (x, 6, 7.5)); ball((1.4, 1.4, 0.9), GOLD, (0, 0, 0), ch)
            for k in range(8): ball((0.18, 0.18, 0.25), (1.0, 0.95, 0.7), (math.cos(k * 0.785) * 0.8, math.sin(k * 0.785) * 0.8, -0.4), ch)
        box((80, 40, 0.3), (0.9, 0.88, 0.8), (0, 0, 9.0))

    def counter(loc=(0, 0, 0)):
        g = empty("counter", None, loc)
        box((4.0, 1.0, 1.1), WOOD, (0, 0, 0.55), g); box((4.2, 1.1, 0.08), GOLD, (0, 0, 1.12), g)
        sign("COAT CHECK", (0, 0.4, 3.6), size=(2.6, 0.1, 0.6), color=(0.15, 0.1, 0.08), tcol=GOLD, tsize=0.36, parent=g)
        cyl(0.04, 1.0, GOLD, (0, 0.4, 3.0), g); return g

    def rack(x0, x1, y=2.0, z=2.6, n=10, seed=1, faces=True):
        cyl(0.04, x1 - x0, (0.7, 0.7, 0.72), ((x0 + x1) / 2, y, z), rot=(0, R(90), 0), verts=6)
        rnd = random.Random(seed); out = []
        for k in range(n):
            x = x0 + (k + 0.5) * (x1 - x0) / n
            out.append(coat((x, y, z - 0.08), rnd.choice(COATCOLS), 0.9, faces=faces, brow=rnd.choice([None, "angry", "sad"])))
        return out

    def chinchilla(loc, s=1.0, parent=None):
        g = empty("chin", parent, loc); g.scale = (s,) * 3
        ball((0.5, 0.45, 0.45), CHIN, (0, 0, 0.22), g); ball((0.4, 0.38, 0.36), CHIN, (0, -0.15, 0.5), g)
        for x in (-1, 1): ball((0.2, 0.08, 0.25), (0.8, 0.7, 0.72), (x * 0.15, -0.08, 0.75), g)
        for x in (-1, 1): box((0.07, 0.04, 0.08), BLACK, (x * 0.09, -0.33, 0.55), g)
        ball((0.06, 0.05, 0.05), (0.9, 0.5, 0.55), (0, -0.34, 0.47), g)
        for x in (-1, 1): box((0.16, 0.01, 0.01), (0.9, 0.9, 0.9), (x * 0.14, -0.34, 0.46), g)
        m = box((0.08, 0.03, 0.03), MOUTH, (0, -0.33, 0.41), g); m["_s"] = (0.08, 0.03, 0.03)
        return g, m

    def ticket(loc, num, parent=None, s=1.0):
        g = empty("tk", parent, loc); g.scale = (s,) * 3
        box((0.3, 0.02, 0.4), TICKET, (0, 0, 0), g); text(str(num), 0.12, RED, (0, -0.02, 0.05), g, extrude=0.003)
        m = facebits(g, (0, -0.015, -0.08), s=0.35); return g, m

    def guest(k, loc, rot=0, woman=None):
        woman = (k % 2 == 1) if woman is None else woman
        sh = [(0.1, 0.1, 0.12), (0.6, 0.1, 0.3), (0.1, 0.1, 0.12), (0.15, 0.3, 0.6), (0.1, 0.1, 0.12), (0.7, 0.6, 0.2)][k % 6]
        P = person(f"g{k}", shirt=sh, pants=sh if woman else (0.1, 0.1, 0.12), hat=None, belly=k % 3 == 0, mustache=(not woman) and k % 2 == 0,
                   hair=[(0.85, 0.85, 0.85), (0.9, 0.75, 0.3), BROWN, (0.15, 0.1, 0.05)][k % 4], tie=None if woman else BLACK)
        if woman: cone(0.6, 0.35, 1.0, sh, (0, 0, -0.5), P["hips"], verts=8)
        P["root"].location = loc; face(P, rot); return P

    def town_set(exp=0.55):
        reset(DARK); bpy.context.scene.view_settings.exposure = exp
        plane((120, 120), (0.25, 0.2, 0.2))
        for y in (-3, 8):
            cyl(0.04, 60, (0.5, 0.5, 0.52), (0, y, 4.5), rot=(0, R(90), 0), verts=6)
        rnd = random.Random(8)
        for k in range(16):
            box((rnd.uniform(1.2, 2.2), 1.6, rnd.uniform(1.4, 2.6)), rnd.choice([(0.6, 0.45, 0.3), (0.5, 0.5, 0.55), (0.55, 0.35, 0.35), (0.4, 0.45, 0.3)]),
                (-14 + k * 2.2, 6 + rnd.uniform(-0.5, 0.5), 0.9))
            box((0.3, 0.05, 0.3), (1.0, 0.9, 0.5), (-14 + k * 2.2, 5.15, 1.2))
        for k in range(10): ball((0.08, 0.08, 0.08), (1.0, 0.9, 0.5), (-10 + k * 2.2, 3, 3.4))
        sign("COATSVILLE\nEST. 1983", (-4.5, 3.4, 1.4), size=(2.0, 0.1, 0.9), color=(0.3, 0.2, 0.12), tcol=YEL, tsize=0.3)
        cyl(0.06, 1.0, (0.3, 0.2, 0.12), (-4.5, 3.4, 0.5))

    def walker(loc, col, rot=0, s=1.0, kind=None, brow=None, label=None):
        g, m = coat((0, 0, 1.9), col, s, kind=kind, brow=brow, label=label)
        root = empty("walker", None, loc); g.parent = root; root.rotation_euler = (0, 0, R(rot))
        for x in (-0.15, 0.15): box((0.1, 0.1, 0.5), BLACK, (x, 0, 0.25), root)
        return root, g, m

    # ------------------------------------------------------------ shots
    if name == "coatcheck":
        ballroom(); counter((0, 0, 0)); rack(-1.8, 1.8, y=1.6, n=8, faces=False)
        D = dale((0, 0.7, 0), 0)
        for k in range(8): guest(k, (-7 + (k % 4) * 1.6 + (8.5 if k > 3 else 0), -3.5 + (k % 2), 0), (k * 40) % 360)
        caps3("LEXINGTON,\nKENTUCKY", "A FANCY\nWINTER BALL", "THE COAT\nCHECK", (WHITE, GOLD, YEL), cuts=(0.3, 0.6))
        cam_key(c, 1, (0, -10, 3.6), (0, 0, 2.4), lens=24); cam_key(c, N, (0, -6.5, 2.8), (0, 0.6, 2.2), lens=26)

    elif name == "hangers":
        ballroom(); cs = rack(-3, 3, y=1.0, n=8, seed=3)
        lines = ["NICE LINING.\nPOLYESTER?", "SATIN, BITCH.", "IS THAT\nA STAIN?", "THRIFT STORE\nTRASH"]
        for k, (g, m) in enumerate(cs):
            mouth_go(m, f(0.15) + k * 3, N, rate=4)
            K(g, "rotation_euler", 1, (0, 0, R(0)))
            K(g, "rotation_euler", f(0.1), (0, 0, R(25 if k % 2 else -25)))
        for k, ln in enumerate(lines):
            b = bubble(ln, ((-0.75 if k % 2 == 0 else 0.75), 0.3, 3.25 + (k // 2) * 0.6), col=RED if k == 1 else INK, w=1.25, h=0.5, ts=0.12); appear_at(b, f(0.25 + k * 0.12))
        n200 = text("200", 0.6, GOLD, (0, 0.6, 3.8), extrude=0.03); appear_at(n200, f(0.02)); hide_from(n200, f(0.25))
        caps3("TWO HUNDRED\nCOATS COME IN", "ON THE\nHANGERS", "TALKING SHIT ABOUT\nEACH OTHER'S LININGS", (WHITE, GOLD, RED), cuts=(0.25, 0.4))
        cam_key(c, 1, (0, -6.5, 2.6), (0, 1, 2.3), lens=26); cam_key(c, N, (0, -5.2, 2.6), (0, 1, 2.4), lens=26)

    elif name == "fur":
        ballroom(); cyl(0.04, 4, (0.7, 0.7, 0.72), (0, 1.0, 2.6), rot=(0, R(90), 0), verts=6)
        g, m = coat((0, 1.0, 2.52), FUR, 1.2, kind="fur", brow="angry"); mouth_go(m, f(0.05), N, rate=4)
        for x in (-0.5, 0, 0.5): box((0.12, 0.12, 0.6), (0.3, 0.25, 0.2), (x, 1.0, 1.05), rot=(0, R(x * 30), 0))
        rc = text("3 RACCOONS", 0.24, WHITE, (0.6, 0.6, 3.5), extrude=0.02); appear_at(rc, f(0.15))
        L = guest(1, (2.2, -0.4, 0), -40, woman=True)
        for k in range(3): ball((0.08, 0.08, 0.08), WHITE, (-0.15 + k * 0.15, -0.42, -0.1), L["neck"])
        ar = text("\u2192", 0.6, RED, (1.2, 0.6, 2.3), extrude=0.03); appear_at(ar, f(0.6))
        caps3("A FUR COAT", "USED TO BE\nTHREE RACCOONS", "PISSED AT THE\nLADY WEARING IT", (FUR, WHITE, RED), cuts=(0.15, 0.55))
        cam_key(c, 1, (0.4, -4.4, 2.4), (0.4, 1, 2.0), lens=28); cam_key(c, N, (0.9, -4.6, 2.3), (1.0, 0.5, 1.9), lens=26)

    elif name == "puffy":
        ballroom(); cyl(0.04, 5, (0.7, 0.7, 0.72), (0, 1.0, 2.6), rot=(0, R(90), 0), verts=6)
        gp, mp = coat((-1.0, 1.0, 2.52), PUFF, 1.1, kind="puffy", brow="sad")
        gf, mf = coat((1.0, 1.0, 2.52), FUR, 1.1, kind="fur", brow="angry"); mouth_go(mf, f(0.5), N, rate=4)
        for k in range(3): sparks(f(0.08 + k * 0.25), f(0.08 + k * 0.25) + 40, (-1.0, 0.6, 1.8), n=18, seed=k + 1, color=WHITE, spread=1.8, size=0.1)
        for k in range(3):
            fr = f(0.08 + k * 0.25); K(gp, "scale", fr, (1.1,) * 3); K(gp, "scale", fr + 3, (1.25, 1.25, 1.15)); K(gp, "scale", fr + 8, (1.1,) * 3)
        gb = bubble("GARBAGE BAG\nWITH GODDAMN\nSLEEVES.", (0.7, 0.4, 3.6), col=RED, w=1.5, h=0.75, ts=0.13); appear_at(gb, f(0.55))
        caps3("A PUFFY\nJACKET", "SHEDS\nFEATHERS", "A GARBAGE BAG WITH\nGODDAMN SLEEVES", (PUFF, WHITE, RED), cuts=(0.2, 0.5))
        cam_key(c, 1, (0, -5.0, 2.4), (0, 1, 2.1), lens=26); cam_key(c, N, (0.3, -4.4, 2.4), (0.2, 1, 2.2), lens=28)

    elif name == "chinchilla":
        ballroom(); counter((0, 0, 0)); D = dale((0, 0.8, 0), 0)
        O = guest(0, (1.9, -1.0, 0), 120, woman=False)
        gc, mc = coat((0, 0, 0), (0.15, 0.15, 0.2), 0.8, faces=False)
        K(gc, "location", 1, (0.4, -0.65, 2.0)); K(gc, "location", f(0.25), (0.2, -0.2, 2.0))
        ch, cm = chinchilla((0, 0, 0), 0.8)
        K(ch, "location", 1, (0.55, -0.6, 1.1)); K(ch, "location", f(0.3), (0.55, -0.6, 1.1)); K(ch, "location", f(0.38), (0.55, -0.3, 1.2))
        appear_at(ch, f(0.3))
        mouth_go(cm, f(0.4), N, rate=3)
        h1 = bubble("HOOK\nNUMBER ONE.", (0.9, -0.7, 2.3), col=RED, w=1.2, h=0.5, ts=0.15); appear_at(h1, f(0.45))
        caps3("A COAT WITH\nA LIVE CHINCHILLA", "HOOK\nNUMBER ONE", "THE ENTITLED\nLITTLE TURD", (WHITE, YEL, RED), cuts=(0.35, 0.6))
        cam_key(c, 1, (-0.4, -4.6, 2.4), (0.4, 0, 1.7), lens=28); cam_key(c, f(0.4), (-0.2, -3.4, 1.9), (0.5, -0.4, 1.5), lens=30)
        cam_key(c, N, (-0.1, -2.9, 1.8), (0.5, -0.4, 1.5), lens=32)

    elif name == "tickets":
        ballroom(); cyl(0.04, 6, (0.7, 0.7, 0.72), (0, 1.0, 2.6), rot=(0, R(90), 0), verts=6)
        rnd = random.Random(2)
        for k in range(6): coat((-2.5 + k, 1.0, 2.52), rnd.choice(COATCOLS), 0.85, faces=False)
        tks = []
        for k in range(6):
            g, m = ticket((0, 0, 0), [12, 47, 88, 117, 150, 199][k], s=1.2); tks.append(g); mouth_go(m, f(0.25), N, rate=3, amt=4)
            a, b = -2.5 + k, -2.5 + (5 - k)
            K(g, "location", 1, (a, 0.75, 2.2)); K(g, "location", f(0.2), (a, 0.75, 2.2))
            K(g, "location", f(0.32), ((a + b) / 2, 0.6, 2.9 + 0.1 * k)); K(g, "location", f(0.45), (b, 0.75, 2.2))
            hop(g, f(0.5), N, h=0.12, rate=5, phase=k)
        D = dale((-3.9, 0.2, 0), 60); face(D, 60, f(0.15)); face(D, 120, f(0.17)); face(D, 120, f(0.47)); face(D, 60, f(0.49))
        for k in range(5): t = text("HEE", 0.22, YEL, (-2 + k, 0.4, 3.4 + (k % 2) * 0.3), extrude=0.02); appear_at(t, f(0.5 + k * 0.06))
        caps3("THE PAPER TICKETS\nSWAP HOOKS", "AND GIGGLE", "THE FUNNIEST SHIT\nIN THE WORLD", (TICKET, YEL, RED), cuts=(0.3, 0.55))
        cam_key(c, 1, (-0.6, -5.4, 2.6), (-0.6, 1, 2.2), lens=26); cam_key(c, N, (0, -4.4, 2.6), (0, 1, 2.4), lens=26)

    elif name == "midnight":
        ballroom(); counter((0, 0, 0)); D = dale((0, 0.8, 0), 0); expr(D, f(0.3), eyes="wide")
        clk = empty("clock", None, (3.2, 4.0, 4.6)); cyl(0.8, 0.1, WHITE, (0, 0, 0), clk, rot=(R(90), 0, 0), verts=16)
        box((0.06, 0.05, 0.6), BLACK, (0, -0.07, 0.25), clk); box((0.06, 0.05, 0.45), BLACK, (0, -0.08, 0.18), clk)
        text("12:00", 0.3, GOLD, (3.2, 3.9, 3.5), extrude=0.02)
        for k in range(12):
            P = guest(k, (-0.6 + (k % 3) * 0.6, -1.6 - (k // 3) * 1.1, 0), 180 + (k % 3 - 1) * 10)
            K(P["root"], "rotation_euler", 1, (0, R(-6 if k % 2 else 6), R(180)))
            for j, fr in enumerate(range(1 + k, N, 14)): K(P["root"], "rotation_euler", fr, (0, R(-7 if j % 2 else 7), R(180)))
            tk = empty("tkh", P["hands"][1], (0, -0.1, 0)); box((0.2, 0.02, 0.28), TICKET, (0, 0, 0), tk)
            arms(P, 1, r=(110, 0))
        wr = text("WRONG", 0.4, RED, (0, -0.5, 3.4), extrude=0.03); appear_at(wr, f(0.68))
        caps3("MIDNIGHT", "200 DRUNK\nRICH PEOPLE", "ALL HOLDING THE\nWRONG GODDAMN TICKET", (GOLD, WHITE, RED), cuts=(0.2, 0.55))
        cam_key(c, 1, (2.4, 4.5, 3.6), (0, -2, 1.6), lens=22); cam_key(c, N, (1.6, 4.0, 3.2), (0, -2.5, 1.6), lens=22)

    elif name == "longrack":
        reset(DARK); bpy.context.scene.view_settings.exposure = 0.55
        plane((40, 600), (0.3, 0.25, 0.25))
        cyl(0.04, 400, (0.6, 0.6, 0.62), (-1.2, 200, 2.6), rot=(R(90), 0, 0), verts=6)
        cyl(0.04, 400, (0.6, 0.6, 0.62), (1.2, 200, 2.6), rot=(R(90), 0, 0), verts=6)
        rnd = random.Random(4)
        for k in range(110):
            for x in (-1.2, 1.2): coat((x, 1 + k * 1.1, 2.52), rnd.choice(COATCOLS), 0.9, rot=90, faces=False)
        for k in range(12): ball((0.15, 0.15, 0.1), (1.0, 0.95, 0.7), (0, 2 + k * 6, 4.0))
        D = dale((0, 0, 0), 180); walk(D, 1, N, (0, -1, 0), (0, 14, 0), step=8)
        n117 = sign("117?", (0, 0, 0), size=(0.8, 0.08, 0.4), color=WHITE, tcol=RED, tsize=0.26)
        n117.parent = D["root"]; n117.location = (0, 0, 3.4); n117.rotation_euler = (0, 0, R(180))
        qm = text("1/4 MILE", 0.4, YEL, (0, 30, 4.4), extrude=0.03); appear_at(qm, f(0.5))
        caps3("COAT 117", "THE RACK JUST\nKEEPS GOING", "A QUARTER MILE,\nINTO THE DARK", (WHITE, YEL, (0.6, 0.6, 0.9)), cuts=(0.25, 0.55))
        cam_key(c, 1, (0, -6, 3.0), (0, 10, 2.2), lens=26); cam_key(c, N, (0, 6, 3.0), (0, 30, 2.2), lens=26)

    elif name == "town":
        town_set()
        mayor, mg, mm = walker((0.8, 0.5, 0), LEATHER, 0, 1.0, brow="angry")
        sh = box((0.2, 0.36, 1.2), RED, (0, -0.02, -0.5), mg, rot=(0, R(35), 0)); text("MAYOR", 0.09, WHITE, (0.1, -0.22, -0.55), mg, rot=(R(90), R(35), 0), extrude=0.003)
        rnd = random.Random(6)
        for k in range(8):
            w, g, m = walker((rnd.uniform(-5, 4), rnd.uniform(1.2, 4.5), 0), rnd.choice(COATCOLS), rnd.uniform(-40, 40), rnd.uniform(0.7, 0.9))
            hop(w, 1, N, h=0.08, rate=8, phase=k)
        yrs = text("1983", 0.5, GOLD, (-1.6, 2.0, 3.8), extrude=0.03); appear_at(yrs, f(0.25))
        D = dale((3.2, -1.5, 0), 60); expr(D, f(0.3), eyes="wide")
        caps3("COATS NOBODY\nEVER PICKED UP", "SINCE 1983", "A LEATHER JACKET\nFOR MAYOR", (WHITE, GOLD, RED), cuts=(0.25, 0.55))
        cam_key(c, 1, (1, -9, 3.4), (-0.5, 4, 1.8), lens=24); cam_key(c, N, (1.6, -5.5, 2.4), (0.8, 0.5, 1.8), lens=26)

    elif name == "mayor":
        town_set(); pd = podium((0.0, 0.5, 0), label="COATSVILLE")
        mayor, mg, mm = walker((0, 1.1, 0.6), LEATHER, 0, 1.0, brow="angry"); mouth_go(mm, f(0.05), N, rate=4)
        box((0.2, 0.36, 1.2), RED, (0, -0.02, -0.5), mg, rot=(0, R(35), 0))
        rnd = random.Random(9)
        for k in range(7):
            w, g, m = walker(((-3.4 + k * 0.5) if k < 4 else (1.6 + (k - 4) * 0.6), -0.8 + (k % 2) * 0.5, 0), rnd.choice(COATCOLS), 0, 0.7, brow="sad")
        b = bubble("NOBODY EVER\nCOMES BACK\nFOR US.", (-0.9, 0.6, 3.3), col=INK, w=1.4, h=0.75, ts=0.14); appear_at(b, f(0.05))
        caps3("NOBODY EVER\nCOMES BACK", "AND FRANKLY", "THEY'RE SICK\nOF THAT SHIT", (WHITE, YEL, RED), cuts=(0.4, 0.6))
        cam_key(c, 1, (0.6, -5.6, 3.8), (0, 1, 2.3), lens=26); cam_key(c, N, (0.4, -4.6, 3.6), (0, 1, 2.4), lens=28)

    elif name == "bar":
        town_set()
        chu = empty("church", None, (-3.2, 4, 0))
        for k in range(3): cone(1.3 - k * 0.3, 0.05, 0.8, [(0.2, 0.2, 0.6), (0.7, 0.15, 0.2), (0.15, 0.5, 0.3)][k], (0, 0, 1.4 + k * 0.6), chu, verts=8)
        cyl(0.05, 3.0, BLACK, (0, 0, 1.5), chu, verts=6); box((0.6, 0.05, 0.05), GOLD, (0, 0, 3.4), chu); box((0.05, 0.05, 0.6), GOLD, (0, 0, 3.4), chu)
        cs = sign("CHURCH", (-3.2, 2.6, 0.6), size=(1.1, 0.08, 0.35), color=WHITE, tcol=INK, tsize=0.22)
        bar = empty("bar", None, (1.2, 1.0, 0)); box((3.0, 0.8, 1.1), WOOD, (0, 0, 0.55), bar); box((3.1, 0.9, 0.08), GOLD, (0, 0, 1.12), bar)
        sign("BAR", (1.2, 2.2, 3.4), size=(1.2, 0.08, 0.45), color=(0.6, 0.1, 0.1), tcol=YEL, tsize=0.3)
        rnd = random.Random(3)
        for k in range(4):
            sc = empty("scarf", None, (0.0 + k * 0.8, 0.3, 1.2)); box((0.18, 0.08, 0.9), rnd.choice([(0.8, 0.2, 0.2), (0.2, 0.5, 0.8), (0.9, 0.8, 0.3), (0.3, 0.6, 0.3)]), (0, 0, 0), sc, rot=(R(-60), 0, 0))
            facebits(sc, (0, -0.25, 0.2), s=0.3, brow="sad"); K(sc, "rotation_euler", 1, (0, R(-15 + k * 10), 0))
            box((0.12, 0.12, 0.18), (0.9, 0.7, 0.2), (0.2 + k * 0.8, 0.4, 1.25))
        bt, bg, bm = walker((1.4, 1.9, 0.0), TWEED, 0, 0.9, brow="angry"); mouth_go(bm, f(0.6), N, rate=4)
        b = bubble("SWEATY\nPEASANT.", (2.5, 1.4, 3.1), col=RED, w=1.2, h=0.5, ts=0.17); appear_at(b, f(0.62))
        D = dale((-0.9, -0.5, 0), 40)
        caps3("A CHURCH MADE\nOF UMBRELLAS", "THE SCARVES\nGET HAMMERED", "A SWEATY\nPEASANT", ((0.6, 0.6, 1.0), YEL, RED), cuts=(0.3, 0.6))
        cam_key(c, 1, (-2.2, -5.0, 2.6), (-2.8, 3, 2.0), lens=26); cam_key(c, f(0.3), (-1.4, -5.0, 2.6), (-1.0, 2, 1.8), lens=26)
        cam_key(c, N, (0.8, -3.6, 2.2), (1.3, 1, 1.8), lens=26)

    elif name == "overcoat":
        town_set(); oc, og, om = walker((0, 0.6, 0), CAMEL, 0, 1.1, brow="angry"); mouth_go(om, f(0.1), f(0.6), rate=4)
        for k, (x, z) in enumerate([(-0.2, -0.3), (0.15, -0.6), (0.1, -1.0), (-0.15, -0.85)]): box((0.12, 0.02, 0.1), (0.85, 0.35, 0.05), (x, -0.13, z), og)
        lbl = sign("117", (0.6, 0.3, 2.9), size=(0.5, 0.05, 0.3), color=TICKET, tcol=RED, tsize=0.2)
        wing = empty("wing", None, (-1.0, 0.0, 1.6)); box((0.25, 0.12, 0.12), (0.8, 0.35, 0.1), (0, 0, 0), wing); appear_at(wing, f(0.5))
        no = text("NO.", 0.35, RED, (0.6, 0.2, 3.5), extrude=0.02); appear_at(no, f(0.2))
        caps3("A CAMEL-HAIR\nOVERCOAT", "HE EATS CHICKEN\nWINGS IN IT", "THE SLOPPY\nJACKASS", (CAMEL, ORNG, RED), cuts=(0.25, 0.55))
        cam_key(c, 1, (0.2, -4.0, 2.2), (0, 0.6, 1.8), lens=28); cam_key(c, N, (0.2, -3.3, 2.1), (0, 0.6, 1.8), lens=30)

    elif name == "deal":
        town_set(); oc, og, om = walker((0.8, 0.6, 0), CAMEL, -30, 1.0); D = dale((-0.8, 0.3, 0), 50)
        arms(D, f(0.6), r=(70, -30))
        ct = sign("CONTRACT\n1x A MONTH\nNO GODDAMN WINGS", (0, -0.4, 3.0), size=(1.8, 0.05, 1.0), color=(0.97, 0.95, 0.88), tcol=INK, tsize=0.15); appear_at(ct, f(0.1))
        st = text("DEAL", 0.3, RED, (0.4, -0.5, 2.6), rot=(R(90), R(-10), 0), extrude=0.02); appear_at(st, f(0.62))
        caps3("DALE WORKS\nOUT A DEAL", "DINNER ONCE\nA MONTH", "NO GODDAMN\nWINGS", (WHITE, YEL, ORNG), cuts=(0.3, 0.6))
        cam_key(c, 1, (0, -5.0, 2.6), (0, 0.3, 2.2), lens=26); cam_key(c, N, (0, -4.4, 2.6), (0, 0.3, 2.3), lens=28)

    elif name == "handout":
        ballroom(); counter((0, 0, 0)); D = dale((0, 0.8, 0), 0)
        pile = empty("pile", D["torso"], (0, -0.6, 0.6)); rnd = random.Random(5)
        for k in range(14): box((0.9, 0.3, 0.12), rnd.choice(COATCOLS), (rnd.uniform(-0.1, 0.1), 0, k * 0.12), pile)
        arms(D, 1, l=(80, 0), r=(80, 0))
        sn = text("SNIFF", 0.3, WHITE, (-0.9, 0.2, 3.2), extrude=0.02); appear_at(sn, f(0.3)); hide_from(sn, f(0.55))
        for k in range(8):
            gx = (-3.6 + k * 0.6) if k < 4 else (1.8 + (k - 4) * 0.6); P = guest(k, (gx, -1.7 - (k % 2) * 0.6, 0), 180 + 0)
            face(P, 0)
            ck = text("\u2713", 0.4, (0.3, 0.9, 0.3), (gx, -1.8, 2.9), extrude=0.02); appear_at(ck, f(0.45 + k * 0.05))
        caps3("TWO HUNDRED COATS\nIN HIS ARMS", "BY SMELL", "EVERY DAMN\nONE RIGHT", (WHITE, YEL, (0.4, 1.0, 0.4)), cuts=(0.3, 0.5))
        cam_key(c, 1, (0, -8.5, 5.0), (0, 0.4, 1.9), lens=24); cam_key(c, N, (0, -7.5, 4.8), (0, 0.2, 1.9), lens=24)

    elif name == "oneam":
        ballroom(exp=0.5); counter((0, 0, 0)); cyl(0.04, 3.6, (0.7, 0.7, 0.72), (0, 1.6, 2.6), rot=(0, R(90), 0), verts=6)
        for k in range(10): ball((0.4, 0.4, 0.4), (0.9, 0.85, 0.6), (-6 + k * 1.3, -4 + (k % 3), 0.2))
        hk = sign("HOOK 1", (-1.4, 1.5, 3.05), size=(0.6, 0.05, 0.22), color=GOLD, tcol=INK, tsize=0.12)
        ch, cm = chinchilla((-1.4, 1.5, 2.4), 0.9); mouth_go(cm, f(0.3), N, rate=3)
        db = sign("DIBS\nNEXT YEAR", (-0.3, 1.3, 3.3), size=(1.2, 0.05, 0.6), color=WHITE, tcol=RED, tsize=0.17); appear_at(db, f(0.4))
        D = dale((1.2, 0.8, 0), -20); expr(D, 1, eyes="closed")
        clk = text("1:00 AM", 0.3, GOLD, (2.6, 3.0, 4.2), extrude=0.02)
        caps3("1:00 AM,\nEVERYBODY'S GONE", "DIBS ON\nHOOK ONE", "THE PUSHY\nLITTLE BASTARD", (GOLD, WHITE, RED), cuts=(0.3, 0.6))
        cam_key(c, 1, (0, -6.5, 2.8), (0, 1, 2.2), lens=24); cam_key(c, N, (-1.1, -1.4, 2.7), (-1.1, 1.5, 2.75), lens=32)

    elif name == "door":
        ballroom(); counter((0, 0, 0)); D = dale((0, 0.8, 0), 0)
        dr = empty("doorpiv", None, (-1.5, -4.0, 0)); box((1.8, 0.15, 3.2), WOOD, (0.9, 0, 1.6), dr)
        box((3.6, 0.3, 0.4), WALL, (-0.6, -4.0, 3.4)); box((0.3, 0.3, 3.4), WALL, (-1.65, -4.0, 1.7)); box((0.3, 0.3, 3.4), WALL, (0.45, -4.0, 1.7))
        K(dr, "rotation_euler", 1, (0, 0, 0)); K(dr, "rotation_euler", f(0.12), (0, 0, R(-100)))
        rnd = random.Random(2)
        for k in range(40):
            s_ = box((0.08, 0.08, 0.08), WHITE, (0, 0, 0)); x = rnd.uniform(-1.4, 0.3); z = rnd.uniform(0.5, 3)
            t0 = f(0.1) + rnd.randint(0, 30)
            K(s_, "location", 1, (x, -5.0, z)); K(s_, "location", t0, (x, -5.0, z), "LINEAR"); K(s_, "location", t0 + 25, (x + rnd.uniform(-1, 1), 0.2, z - 0.4), "LINEAR")
        expr(D, f(0.15), eyes="wide")
        fc, fm = coat((0, 0, 0), FUR, 0.9, kind="fur", brow="angry")
        K(fc, "location", 1, (-0.6, -4.5, 2.4)); K(fc, "location", f(0.45), (-0.6, -4.5, 2.4)); K(fc, "location", f(0.6), (0, -0.4, 2.4))
        mouth_go(fm, f(0.62), N, rate=4)
        hand = empty("hand", fc, (0, 0, 0.3)); box((0.25, 0.25, 0.25), SKIN, (0, 0, 0), hand)
        b = bubble("THAT DRIVE\nWAS BULLSHIT.", (1.2, -0.6, 3.4), col=RED, w=1.5, h=0.55, ts=0.15); appear_at(b, f(0.65))
        caps3("THE DOOR\nSWINGS OPEN", "A BLAST\nOF COLD", "ALREADY BITCHING\nABOUT THE DRIVE", (WHITE, (0.6, 0.85, 1.0), RED), cuts=(0.25, 0.5))
        cam_key(c, 1, (2.6, -6.5, 3.0), (-0.4, -2.0, 1.9), lens=24); cam_key(c, N, (1.8, -4.2, 2.7), (0, -0.4, 2.2), lens=26)

    h.finalize_caps()
    bpy.context.scene.frame_set(1)
    return N


if __name__ == "__main__":
    k = int(sys.argv[1]); N = int(sys.argv[2]); out = sys.argv[3]
    build(SHOTS[k][1], N)
    from kit import render_frames
    render_frames(out, N)
