"""Episode 80: Sticks in the Middle (random pick 2026-12-30-B)."""
import sys, random, math
sys.path.insert(0, "/home/claude/deadhead-dale/studio")

S = [l for l in '''Dale and Gary are at a pond hockey tournament on a frozen lake outside Eagle River, Wisconsin, and first they've got to shovel the goddamn rink.
Gary's shovel is older than Gary, and it hates him, and it keeps flinging the snow right back in his stupid face.
They throw their sticks in the middle to pick teams, and Dale's stick crawls out of the pile and joins the other team, the traitorous little shit.
The other team is four muskrats in matching jerseys who've won this thing eleven years running, the smug slippery bastards.
The nets are a foot tall, there's no goalie, and the boards are snowbanks, so the muskrats keep shooting under them like furry fucking torpedoes.
Gary showed up in figure skates because they were on sale, so he can only go in circles, and every lap he screams, I hate these goddamn things.
Down nine to nothing, Dale winds up a slap shot, and the puck sails over the snowbank and into the woods.
They chase it through the pines, past a deer who says it went thataway, you blind assholes.
Out past the woods, the puck's at a little bar by the boat launch, playing pull-tabs, and it says it's not going back to that shitty pond.
It says the muskrats butter their bellies before every game, and every damn person on that lake knows it.
Gary buys the puck a brandy old fashioned, and it agrees to come back for one more shift, but that's fucking it.
Back on the ice, the muskrats are already doing a little victory dance, the cocky little turds.
Gary spins in his figure skates so fast he drills a hole straight down through two feet of ice.
The muskrats see a walleye down the hole and dive in after it, because they're muskrats, and they can't help their goddamn selves.
Dale slides the puck into the empty foot-tall net, and the muskrats lose by forfeit, so Dale and Gary win the whole damn tournament, nine to one.
The trophy is a dented shovel, and Gary cries on it like it's the Stanley Cup.
That night it snows eight goddamn inches, and at sunrise Gary's standing at the edge of the lake with the trophy, handing Dale the other shovel.'''.split("\n")]

SHOTS = list(enumerate(['shovel', 'gshovel', 'sticks', 'muskrats', 'torpedo', 'figure', 'slapshot', 'deer', 'bar',
                        'butter', 'oldfash', 'dance', 'drill', 'walleye', 'goal', 'trophy', 'sunrise']))

SFX = {"shovel": [(0.05, "snowsteps", 0.4), (0.4, "sanddig", 0.4)],
       "gshovel": [(0.2, "shovelfling", 0.8), (0.75, "snowbank", 0.4)],
       "sticks": [(0.15, "carddeal", 0.4), (0.5, "toycar", 0.3), (0.85, "gasp", 0.35)],
       "muskrats": [(0.1, "muskrats", 0.8), (0.7, "trombone", 0.3)],
       "torpedo": [(0.2, "puck", 0.6), (0.55, "whoosh", 0.3), (0.75, "puck", 0.4)],
       "figure": [(0.05, "skates", 0.5), (0.55, "truckerargue", 0.3)],
       "slapshot": [(0.3, "puck", 0.7), (0.55, "whoosh", 0.35), (0.8, "crow", 0.4)],
       "deer": [(0.05, "snowsteps", 0.5), (0.5, "growl", 0.25)],
       "bar": [(0.0, "pulltabs", 0.8), (0.6, "ticketgiggle", 0.35)],
       "butter": [(0.15, "whispers", 0.5), (0.6, "waffle", 0.35)],
       "oldfash": [(0.2, "tinybeers", 0.5), (0.8, "rimshot", 0.3)],
       "dance": [(0.05, "muskrats", 0.6), (0.4, "linedance", 0.4)],
       "drill": [(0.05, "skatedrill", 0.9), (0.85, "icecrack", 0.5)],
       "walleye": [(0.15, "fishpop", 0.7), (0.6, "funnelflush", 0.4)],
       "goal": [(0.15, "shuffleboard", 0.5), (0.5, "applause", 0.5), (0.85, "tada", 0.3)],
       "trophy": [(0.2, "hammerclang", 0.4), (0.45, "sob", 0.6)],
       "sunrise": [(0.05, "blizzardwind", 0.4), (0.6, "snowsteps", 0.4), (0.85, "ding", 0.25)]}

ICE = (0.78, 0.88, 0.95); SNOW = (0.96, 0.97, 1.0); PINE = (0.12, 0.35, 0.2); BARK = (0.35, 0.22, 0.1)
RED = (0.88, 0.1, 0.08); YEL = (0.98, 0.82, 0.15); BLUE = (0.15, 0.3, 0.7); GARYSH = (0.25, 0.45, 0.6)
MUSK = (0.38, 0.24, 0.13); JERSEY = (0.1, 0.55, 0.25); STICK = (0.72, 0.5, 0.25); STEEL = (0.75, 0.78, 0.82)
WOOD = (0.45, 0.28, 0.12); NEON = (1.0, 0.35, 0.6); AMBER = (0.85, 0.45, 0.1); WALL = (0.55, 0.62, 0.38)
DEER = (0.55, 0.38, 0.2); BUTTER = (0.98, 0.9, 0.4)


def build(name, N):
    import bpy
    from kit import (reset, person, cam_key, arms, walk, expr, talk, face, hide_from, K, box, ball, cyl, cone, plane, text, empty,
                     R, WHITE, BLACK, SKIN, BROWN, MOUTH, sign, confetti, shake, cry)
    from common import tools
    h = tools(N); f = h.f; appear_at = h.appear_at; caps3 = h.caps3; mouth_go = h.mouth_go; facebits = h.facebits
    hop = h.hop; puff = h.puff; sparks = h.sparks; bubble = h.bubble; c = None

    def blades(P, col=STEEL, toe=False):
        for lp in P["legs"]:
            box((0.06, 0.55, 0.06), col, (0, -0.06, -0.97), lp)
            if toe: box((0.08, 0.08, 0.08), col, (0, -0.36, -0.93), lp)
        P["root"].location.z += 0.1

    def dale(loc, rot=0, skates=True):
        D = person("dale"); D["root"].location = loc; face(D, rot)
        if skates: blades(D)
        return D

    def gary(loc, rot=0, skates=True, tears=False):
        G = person("gary", shirt=GARYSH, pants=(0.4, 0.35, 0.3), hat=None, belly=False, mustache=False, hair=(0.6, 0.6, 0.6), tears=tears)
        box((0.86, 0.82, 0.22), (0.9, 0.5, 0.1), (0, 0.02, 0.76), G["neck"]); ball((0.2, 0.2, 0.2), WHITE, (0, 0.02, 0.92), G["neck"])  # toque
        G["root"].location = loc; face(G, rot)
        if skates: blades(G, WHITE, toe=True)
        return G

    def hstick(parent, loc=(0, -0.2, -0.1), rot=(R(20), 0, 0), col=STICK):
        s = empty("stick", parent, loc); s.rotation_euler = rot
        box((0.06, 0.06, 1.6), col, (0, 0, -0.5), s); box((0.08, 0.45, 0.1), col, (0, -0.18, -1.28), s)
        return s

    def shovel(parent=None, loc=(0, 0, 0), rot=(0, 0, 0), col=(0.2, 0.35, 0.75), dented=False):
        s = empty("shovel", parent, loc); s.rotation_euler = rot
        cyl(0.04, 1.4, WOOD, (0, 0, 0.7), s, verts=6)
        b = box((0.7, 0.06, 0.5), col, (0, -0.05, -0.05), s, rot=(R(15), R(12) if dented else 0, R(8) if dented else 0))
        return s

    def muskrat(loc, rot=0, s=1.0, num="1", parent=None):
        g = empty("musk", parent, loc); g.scale = (s,) * 3; g.rotation_euler = (0, 0, R(rot))
        ball((0.6, 0.75, 0.6), MUSK, (0, 0, 0.35), g)
        box((0.62, 0.5, 0.42), JERSEY, (0, 0, 0.42), g)
        text(num, 0.22, WHITE, (0, -0.26, 0.42), g, extrude=0.01)
        hd = empty("mh", g, (0, -0.25, 0.75)); ball((0.42, 0.45, 0.38), MUSK, (0, 0, 0), hd)
        for x in (-0.1, 0.1): box((0.06, 0.04, 0.07), BLACK, (x, -0.2, 0.06), hd)
        ball((0.1, 0.08, 0.08), BLACK, (0, -0.25, -0.02), hd)
        for x in (-0.14, 0.14): box((0.04, 0.02, 0.1), (0.9, 0.8, 0.3), (x * 0.3, -0.24, -0.1), hd)  # buck teeth
        for x in (-0.16, 0.16): ball((0.1, 0.06, 0.1), MUSK, (x, 0, 0.2), hd)
        box((0.12, 0.7, 0.04), (0.2, 0.14, 0.08), (0, 0.6, 0.12), g, rot=(R(-10), 0, 0))  # flat tail
        return dict(root=g, head=hd)

    def puck(loc, s=1.0, parent=None, brow=None):
        g = empty("puck", parent, loc); g.scale = (s,) * 3
        cyl(0.35, 0.22, (0.05, 0.05, 0.06), (0, 0, 0), g, rot=(R(90), 0, 0), verts=14)
        m = facebits(g, (0, -0.13, 0.03), s=0.55, brow=brow)
        return g, m

    def pine(loc, s=1.0, parent=None):
        g = empty("pine", parent, loc); g.scale = (s,) * 3
        cyl(0.2, 1.2, BARK, (0, 0, 0.6), g, verts=6)
        for k in range(3): cone(1.3 - k * 0.35, 0.1, 1.6, PINE, (0, 0, 1.4 + k * 1.0), g, verts=7)
        cone(1.0 - 0.2, 0.05, 0.4, SNOW, (0, 0, 3.6), g, verts=7)
        return g

    def net(loc, rot=0, s=1.0):
        g = empty("net", None, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s,) * 3
        for x in (-0.6, 0.6): box((0.06, 0.06, 0.32), RED, (x, 0, 0.16), g)
        box((1.26, 0.06, 0.06), RED, (0, 0, 0.32), g); box((1.2, 0.5, 0.3), (0.9, 0.9, 0.92), (0, 0.25, 0.15), g)
        return g

    def lake(exp=0.62, sky=(0.72, 0.8, 0.9), rink=True, banks=True):
        reset(sky); bpy.context.scene.view_settings.exposure = exp
        plane((300, 300), ICE)
        rnd = random.Random(4)
        for k in range(26):
            a = k / 26 * 6.283; r = rnd.uniform(38, 55)
            pine((math.cos(a) * r, math.sin(a) * r + 20, 0), rnd.uniform(2.0, 3.2))
        if banks:
            for x in (-9, 9): box((1.2, 20, 0.9), SNOW, (x, 0, 0.45))
            for y in (-10, 10): box((19, 1.2, 0.9), SNOW, (0, y, 0.45))
        for k in range(6): box((rnd.uniform(1, 3), rnd.uniform(1, 3), 0.5), SNOW, (rnd.uniform(-30, 30), rnd.uniform(14, 30), 0.2))

    def flakes(f0, f1, area, n=80, seed=3, drift=1.5):
        rnd = random.Random(seed)
        for k in range(n):
            x, y, z = rnd.uniform(area[0], area[1]), rnd.uniform(area[2], area[3]), rnd.uniform(area[4], area[5])
            o = box((0.07, 0.07, 0.07), WHITE, (x, y, z)); per = rnd.randint(30, 60); off = rnd.randint(0, per)
            for fr in range(f0 - off, f1, per):
                K(o, "location", max(1, fr), (x, y, z), "LINEAR"); K(o, "location", max(1, fr + per - 1), (x + drift, y, z - 3.5), "LINEAR")

    def scoreboard(txt, loc, col=YEL):
        return sign(txt, loc, size=(2.4, 0.1, 0.9), color=(0.1, 0.1, 0.12), tcol=col, tsize=0.42)

    # ------------------------------------------------------------ shots
    if name == "shovel":
        lake(banks=False)
        box((19, 20, 0.5), SNOW, (3, 0, 0.25))  # unshoveled snow
        box((6, 20, 0.02), ICE, (-6.5, 0, 0.51))
        D = dale((-3.2, -1.0, 0.5), -90, skates=False); G = gary((-5.2, 1.0, 0.5), -90, skates=False)
        for P in (D, G):
            sh = shovel(P["hands"][1], (0, -0.2, -0.1), (R(60), 0, 0)); arms(P, 1, l=(60, 0), r=(60, 0))
            for j, fr in enumerate(range(1, N, 14)): arms(P, fr, l=(70 if j % 2 else 45, 0), r=(70 if j % 2 else 45, 0))
        sign("POND HOCKEY\nCLASSIC", (-2, 11, 2.6), size=(4.5, 0.1, 1.6), color=BLUE, tcol=WHITE, tsize=0.5)
        flakes(1, N, (-12, 10, -8, 8, 1, 8), n=70)
        caps3("EAGLE RIVER,\nWISCONSIN", "POND HOCKEY\nTOURNAMENT", "SHOVEL THE\nGODDAMN RINK", (WHITE, (0.6, 0.85, 1.0), YEL), cuts=(0.3, 0.6))
        cam_key(c, 1, (-1.2, -7.5, 3.0), (-4.2, 0, 1.4), lens=28); cam_key(c, N, (-1.6, -6.5, 2.8), (-4.2, 0, 1.5), lens=30)

    elif name == "gshovel":
        lake(banks=False); box((19, 20, 0.5), SNOW, (3, 0, 0.25))
        G = gary((0, 0, 0.5), 0, skates=False); arms(G, 1, l=(50, 0), r=(50, 0))
        sh = shovel(G["hands"][1], (0, -0.3, -0.2), (R(60), 0, 0), col=(0.45, 0.42, 0.3))
        m = facebits(sh, (0, -0.15, 0.0), s=0.5, brow="angry"); mouth_go(m, f(0.05), f(0.5))
        for j, fr in enumerate(range(f(0.1), N, 22)):
            arms(G, fr, l=(45, 0), r=(45, 0)); arms(G, fr + 8, l=(80, 0), r=(80, 0))
            s = box((0.5, 0.5, 0.4), SNOW, (0, -1.2, 1.6))
            K(s, "scale", 1, (0, 0, 0), "CONSTANT"); K(s, "scale", fr + 8, (0.5, 0.5, 0.4), "CONSTANT"); K(s, "scale", fr + 16, (0, 0, 0), "CONSTANT")
            K(s, "location", fr + 8, (0, -1.5, 1.5)); K(s, "location", fr + 14, (0, -0.5, 2.3))
            fc = box((0.9, 0.2, 0.8), SNOW, (0, -0.42, 0.36), G["neck"]); K(fc, "scale", 1, (0, 0, 0), "CONSTANT"); K(fc, "scale", fr + 14, (0.9, 0.2, 0.8), "CONSTANT"); K(fc, "scale", fr + 20, (0, 0, 0), "CONSTANT")
        old = text("EST. 1931", 0.25, YEL, (0.8, -1.0, 1.0), extrude=0.01); appear_at(old, f(0.1))
        caps3("GARY'S SHOVEL IS\nOLDER THAN GARY", "IT HATES HIM", "RIGHT BACK IN HIS\nSTUPID FACE", (WHITE, RED, YEL), cuts=(0.3, 0.5))
        cam_key(c, 1, (2.2, -5.5, 2.6), (0, 0, 1.8), lens=28); cam_key(c, N, (1.8, -4.6, 2.5), (0, 0, 1.9), lens=30)

    elif name == "sticks":
        lake()
        rnd = random.Random(7)
        for k in range(8):
            s = empty("st", None, (rnd.uniform(-0.6, 0.6), rnd.uniform(-0.6, 0.6), 0.08)); s.rotation_euler = (R(90), 0, R(rnd.uniform(0, 180)))
            box((0.06, 0.06, 1.6), STICK if k else (0.85, 0.15, 0.1), (0, 0, 0), s)
            if k == 0:
                m = facebits(s, (0, -0.06, 0.5), s=0.35, brow="angry"); ms = s
        K(ms, "location", f(0.35), (0, 0, 0.08)); K(ms, "location", f(0.75), (1.9, 0.2, 0.08))
        for j, fr in enumerate(range(f(0.35), f(0.75), 5)): K(ms, "rotation_euler", fr, (R(90), R(8 if j % 2 else -8), R(90)))
        D = dale((-1.7, -1.2, 0), -60); G = gary((-2.0, 0.6, 0), -100)
        expr(D, f(0.6), eyes="wide")
        for k in range(4): muskrat((2.5 + (k % 2) * 0.7, -1 + k * 0.7, 0), 90, 0.8, str(k + 1))
        tr = text("TRAITOR", 0.35, RED, (1.0, -0.5, 1.4), extrude=0.02); appear_at(tr, f(0.75))
        caps3("STICKS IN THE\nMIDDLE", "DALE'S STICK\nJOINS THE OTHER TEAM", "THE TRAITOROUS\nLITTLE SHIT", (WHITE, YEL, RED), cuts=(0.3, 0.7))
        cam_key(c, 1, (0.3, -7.5, 3.6), (0.3, 0, 0.6), lens=22); cam_key(c, N, (0.4, -7.0, 3.4), (0.5, 0, 0.7), lens=22)

    elif name == "muskrats":
        lake()
        for k in range(4):
            M = muskrat((-1.8 + k * 1.2, 0, 0), 0, 1.0, str([7, 11, 22, 99][k]))
            for j, fr in enumerate(range(f(0.1) + k * 2, N, 10)): K(M["head"], "rotation_euler", fr, (0, R(8 if j % 2 else -8), 0))
        bn = sign("11 YEARS\nRUNNING", (0, 3.0, 1.5), size=(3.0, 0.1, 1.1), color=JERSEY, tcol=YEL, tsize=0.45); appear_at(bn, f(0.35))
        for k in range(11): t = cyl(0.12, 0.3, YEL, (-2.5 + k * 0.5, 1.6, 0.15), verts=8)
        caps3("FOUR MUSKRATS", "IN MATCHING\nJERSEYS", "THE SMUG SLIPPERY\nBASTARDS", (WHITE, (0.5, 1.0, 0.6), RED), cuts=(0.25, 0.6))
        cam_key(c, 1, (0, -8.0, 1.8), (0, 0, 1.0), lens=28); cam_key(c, N, (0, -7.0, 1.7), (0, 0, 1.0), lens=28)

    elif name == "torpedo":
        lake()
        n1 = net((0, 7.5, 0), 180); n2 = net((0, -7.5, 0), 0)
        D = dale((-3.0, 2.5, 0), 20); hstick(D["hands"][1]); expr(D, f(0.3), eyes="wide")
        for k in range(3):
            p = ball((0.5, 0.9, 0.35), MUSK, (0, 0, 0.2)); t0 = f(0.1 + k * 0.25); t1 = t0 + 12
            K(p, "location", t0, (-5, -3 + k * 2, 0.2), "LINEAR"); K(p, "location", t1, (-9, -3 + k * 2, 0.2), "LINEAR"); K(p, "location", t1 + 10, (-14, -3 + k * 2, 0.2), "LINEAR")
            K(p, "rotation_euler", t0, (0, 0, R(90)))
            pk = cyl(0.15, 0.08, BLACK, (0, 0, 0.05), verts=10)
            K(pk, "location", t0 - 6, (-2, -3 + k * 2, 0.05), "LINEAR"); K(pk, "location", t0 + 4, (-9, -3 + k * 2, 0.05), "LINEAR"); K(pk, "location", t0 + 12, (-14, -3 + k * 2, 0.05), "LINEAR")
        ft = text("1 FT", 0.3, YEL, (0.9, 7.3, 0.6), extrude=0.02)
        caps3("NETS A FOOT TALL,\nNO GOALIE", "THE BOARDS\nARE SNOWBANKS", "FURRY FUCKING\nTORPEDOES", (WHITE, (0.6, 0.85, 1.0), RED), cuts=(0.3, 0.55))
        cam_key(c, 1, (2.5, -5.5, 2.6), (-3, 0.5, 0.5), lens=24); cam_key(c, f(0.5), (1.5, -5, 2.4), (-6, 0, 0.4), lens=24); cam_key(c, N, (1.0, -4.5, 2.2), (-6, 0, 0.4), lens=24)

    elif name == "figure":
        lake()
        G = gary((0, 0, 0), 0); arms(G, 1, l=(10, 70), r=(10, 70))
        rig = empty("rig", None, (0, 0, 0)); G["root"].parent = rig; G["root"].location = (2.2, 0, 0.1)
        K(rig, "rotation_euler", 1, (0, 0, 0), "LINEAR"); K(rig, "rotation_euler", N, (0, 0, R(-720)), "LINEAR")
        expr(G, f(0.5), mouth="huge"); talk(G, f(0.5), f(0.9), rate=3)
        tg = text("$9.99\nON SALE", 0.3, YEL, (-2.5, 1, 2.6), extrude=0.02); appear_at(tg, f(0.1))
        b = bubble("I HATE THESE\nGODDAMN THINGS!", (0, 0, 3.4), col=RED, w=2.2, h=0.7, ts=0.2); appear_at(b, f(0.55))
        for k in range(20):
            a = k / 20 * 6.283; box((0.35, 0.05, 0.01), (0.9, 0.95, 1.0), (math.cos(a) * 2.2, math.sin(a) * 2.2, 0.01), rot=(0, 0, a + 1.57))
        caps3("GARY'S IN\nFIGURE SKATES", "HE CAN ONLY\nGO IN CIRCLES", "I HATE THESE\nGODDAMN THINGS", (WHITE, YEL, RED), cuts=(0.25, 0.5))
        cam_key(c, 1, (0, -8.5, 4.2), (0, 0, 1.2), lens=26); cam_key(c, N, (0, -7.5, 3.8), (0, 0, 1.4), lens=26)

    elif name == "slapshot":
        lake()
        sb = scoreboard("0 - 9", (-3, 9, 2.5), RED)
        D = dale((0, 0, 0), -90); st = hstick(D["hands"][1], rot=(R(20), 0, 0))
        arms(D, 1, r=(20, 10)); arms(D, f(0.2), r=(160, 10), l=(150, 10)); arms(D, f(0.32), r=(30, 10), l=(30, 10))
        pk = cyl(0.15, 0.08, BLACK, (0.9, -0.5, 0.05), verts=10)
        K(pk, "location", f(0.32), (0.9, -0.5, 0.05)); K(pk, "location", f(0.5), (6, 4, 6)); K(pk, "location", f(0.75), (20, 18, 3))
        sparks(f(0.32), f(0.32) + 14, (0.9, -0.5, 0.3), n=10, color=WHITE, spread=1.0)
        expr(D, f(0.55), eyes="wide", mouth="open")
        caps3("DOWN NINE\nTO NOTHING", "SLAP SHOT", "OVER THE SNOWBANK\nINTO THE WOODS", (RED, WHITE, YEL), cuts=(0.25, 0.45))
        cam_key(c, 1, (-3.5, -5.5, 2.6), (0.5, 0, 1.2), lens=26); cam_key(c, f(0.4), (-3.5, -5.5, 2.6), (1, 0, 1.6), lens=26)
        cam_key(c, N, (-4, -6, 3.2), (10, 8, 3.5), lens=22)

    elif name == "deer":
        reset((0.7, 0.78, 0.88)); bpy.context.scene.view_settings.exposure = 0.6
        plane((300, 300), SNOW)
        rnd = random.Random(9)
        for k in range(40): pine((rnd.uniform(-20, 20), rnd.uniform(-4, 40), 0), rnd.uniform(1.6, 2.8))
        for x in (-1.6, 1.6):
            P = dale((x - 6, -8, 0), 0, skates=False) if x < 0 else gary((x - 6, -8, 0), 0, skates=False)
            walk(P, 1, f(0.45), (x - 4, -12, 0), (x, -6, 0)); face(P, 0)
            if x < 0: D = P
            else: G = P
        dr = empty("deer", None, (3.2, -4.5, 0)); dr.rotation_euler = (0, 0, R(40))
        box((0.7, 1.6, 0.7), DEER, (0, 0, 1.3), dr)
        for x in (-0.25, 0.25):
            for y in (-0.6, 0.6): box((0.14, 0.14, 1.0), DEER, (x, y, 0.5), dr)
        nk = empty("dn", dr, (0, -0.8, 1.6)); box((0.3, 0.3, 0.7), DEER, (0, 0, 0.3), nk)
        hd = empty("dh", nk, (0, -0.15, 0.75)); box((0.4, 0.6, 0.4), DEER, (0, -0.1, 0), hd); box((0.18, 0.12, 0.14), BLACK, (0, -0.42, -0.04), hd)
        for x in (-0.12, 0.12): box((0.06, 0.04, 0.08), BLACK, (x, -0.33, 0.1), hd)
        for s_ in (-1, 1):
            a = empty("ant", hd, (s_ * 0.15, 0.05, 0.2)); box((0.05, 0.05, 0.5), (0.85, 0.78, 0.6), (0, 0, 0.25), a, rot=(0, R(s_ * 25), 0))
            box((0.04, 0.3, 0.04), (0.85, 0.78, 0.6), (s_ * 0.15, -0.1, 0.4), a)
        K(hd, "rotation_euler", f(0.45), (0, 0, 0)); K(hd, "rotation_euler", f(0.55), (0, 0, R(-60)))
        b = bubble("IT WENT THATAWAY,\nYOU BLIND ASSHOLES.", (2.2, -5.8, 3.0), col=RED, w=2.6, h=0.7, ts=0.18); appear_at(b, f(0.5))
        ar = cone(0.35, 0.0, 0.8, YEL, (5.2, -4.5, 2.4), rot=(0, R(90), 0), verts=3)
        appear_at(ar, f(0.55))
        caps3("THROUGH\nTHE PINES", "PAST A DEER", "YOU BLIND\nASSHOLES", (WHITE, YEL, RED), cuts=(0.35, 0.55))
        cam_key(c, 1, (-3, -16, 3.2), (-1, -6, 1.8), lens=26); cam_key(c, f(0.45), (0, -13, 3.0), (1, -6, 2.0), lens=28); cam_key(c, N, (0.5, -12, 3.0), (2, -5.5, 2.4), lens=28)

    elif name == "bar":
        reset((0.15, 0.1, 0.1)); bpy.context.scene.view_settings.exposure = 0.55
        plane((60, 60), WOOD)
        box((20, 0.3, 6), WALL, (0, 4, 3)); box((0.3, 20, 6), WALL, (-6, 0, 3))
        sign("BOAT LAUNCH BAR", (0, 3.8, 4.4), size=(5.5, 0.1, 0.8), color=(0.1, 0.1, 0.12), tcol=NEON, tsize=0.45)
        box((8, 1.0, 1.2), (0.35, 0.2, 0.1), (0, 1.5, 0.6)); box((8.2, 1.2, 0.1), (0.25, 0.14, 0.07), (0, 1.5, 1.25))
        for k in range(10): cyl(0.12, 0.5, [AMBER, (0.2, 0.5, 0.2), (0.6, 0.15, 0.1)][k % 3], (-3.5 + k * 0.8, 3.6, 2.2), verts=8)
        stool = cyl(0.35, 0.8, (0.6, 0.1, 0.1), (0.5, 0.4, 0.4), verts=10)
        pg, pm = puck((0.5, 0.4, 1.05), 1.0); mouth_go(pm, f(0.55), f(0.95))
        rnd = random.Random(3)
        for k in range(14):
            t = box((0.22, 0.02, 0.34), [YEL, (0.3, 0.7, 1.0), NEON][k % 3], (rnd.uniform(-0.5, 1.6), 1.2 + rnd.uniform(-0.2, 0.2), 1.31), rot=(R(90), 0, R(rnd.uniform(-40, 40))))
            appear_at(t, f(0.1 + k * 0.03))
        D = dale((-2.0, -1.2, 0), -50, skates=False); G = gary((-3.0, -0.6, 0), -60, skates=False)
        b = bubble("NOT GOING BACK TO\nTHAT SHITTY POND.", (0.9, -0.2, 2.0), col=RED, w=2.0, h=0.7, ts=0.17)
        appear_at(b, f(0.55))
        caps3("A LITTLE BAR BY\nTHE BOAT LAUNCH", "PLAYING\nPULL-TABS", "THAT SHITTY\nPOND", (AMBER, YEL, RED), cuts=(0.3, 0.55))
        cam_key(c, 1, (-0.5, -5.5, 2.4), (0.6, 0.8, 1.4), lens=26); cam_key(c, N, (-0.2, -4.2, 2.1), (0.7, 0.6, 1.5), lens=30)

    elif name == "butter":
        reset((0.15, 0.1, 0.1)); bpy.context.scene.view_settings.exposure = 0.55
        plane((60, 60), WOOD); box((20, 0.3, 6), WALL, (0, 4, 3))
        pg, pm = puck((-1.8, 0, 1.0), 1.2); mouth_go(pm, f(0.02), f(0.5))
        cyl(0.35, 0.8, (0.6, 0.1, 0.1), (-1.8, 0, 0.4), verts=10)
        tv = empty("tv", None, (1.4, 1.5, 2.0)); box((2.8, 0.2, 2.2), (0.1, 0.1, 0.12), (0, 0, 0), tv); box((2.6, 0.05, 2.0), ICE, (0, -0.12, 0), tv)
        M = muskrat((0, 0, 0), 0, 0.9, "11", parent=tv); M["root"].location = (0, -0.3, -0.9)
        bt = box((0.35, 0.2, 0.18), BUTTER, (0, -0.2, 0), M["head"])
        for j, fr in enumerate(range(f(0.1), N, 8)): K(bt, "location", fr, (0.15 if j % 2 else -0.15, -0.45, -0.55))
        sh = box((0.6, 0.02, 0.5), BUTTER, (0, -0.31, 0.35), M["root"]); appear_at(sh, f(0.2))
        text("GREASED", 0.2, RED, (0, -0.2, 0.9), tv, extrude=0.01)
        for k in range(5):
            P = person(f"loc{k}", shirt=[(0.3, 0.3, 0.5), (0.5, 0.2, 0.2), (0.2, 0.4, 0.3)][k % 3], hat=None, belly=k % 2 == 0, mustache=k % 2 == 0)
            P["root"].location = ([-4.4, -3.3, 3.6, 4.7, -5.5][k], 0.8, 0); face(P, 0)
            for j, fr in enumerate(range(f(0.6), N, 12)): K(P["neck"], "rotation_euler", fr, (R(20 if j % 2 else 0), 0, 0))
        kn = text("EVERYBODY KNOWS", 0.32, YEL, (-2.0, -1.6, 3.4), extrude=0.02); appear_at(kn, f(0.6))
        caps3("THE MUSKRATS\nBUTTER THEIR BELLIES", "BEFORE\nEVERY GAME", "EVERY DAMN PERSON\nKNOWS IT", (BUTTER, WHITE, YEL), cuts=(0.3, 0.55))
        cam_key(c, 1, (0.2, -7.0, 2.8), (0.2, 0.8, 1.8), lens=24); cam_key(c, N, (0.2, -6.4, 2.8), (0.3, 0.8, 1.9), lens=25)

    elif name == "oldfash":
        reset((0.15, 0.1, 0.1)); bpy.context.scene.view_settings.exposure = 0.55
        plane((60, 60), WOOD); box((20, 0.3, 6), WALL, (0, 4, 3))
        box((8, 1.0, 1.2), (0.35, 0.2, 0.1), (0, 1.5, 0.6)); box((8.2, 1.2, 0.1), (0.25, 0.14, 0.07), (0, 1.5, 1.25))
        pg, pm = puck((0.3, 0.6, 1.5), 0.9)
        G = gary((-1.3, 0.3, 0), -70, skates=False); arms(G, f(0.15), r=(80, 0)); talk(G, f(0.05), f(0.3))
        gl = empty("glass", None, (-0.4, 1.3, 1.3))
        cyl(0.16, 0.35, (0.85, 0.45, 0.15), (0, 0, 0.18), gl, verts=10); ball((0.12, 0.12, 0.12), (0.9, 0.1, 0.15), (0, 0, 0.42), gl)
        box((0.14, 0.03, 0.08), (1.0, 0.6, 0.1), (0.1, 0, 0.34), gl)
        K(gl, "location", f(0.15), (-0.6, 1.3, 1.31)); K(gl, "location", f(0.3), (0.05, 1.2, 1.31))
        mouth_go(pm, f(0.5), f(0.9))
        sg = text("BRANDY\nOLD FASHIONED", 0.22, AMBER, (-0.5, 1.0, 2.4), extrude=0.01); appear_at(sg, f(0.2))
        b = bubble("ONE MORE SHIFT.\nTHAT'S FUCKING IT.", (1.4, 0.2, 2.5), col=RED, w=2.3, h=0.7, ts=0.17); appear_at(b, f(0.55))
        caps3("GARY BUYS\nTHE PUCK", "A BRANDY\nOLD FASHIONED", "THAT'S\nFUCKING IT", (WHITE, AMBER, RED), cuts=(0.25, 0.55))
        cam_key(c, 1, (-0.6, -4.5, 2.2), (0, 0.8, 1.6), lens=28); cam_key(c, N, (-0.4, -3.6, 2.2), (0.1, 0.8, 1.7), lens=30)

    elif name == "dance":
        lake()
        for k in range(4):
            M = muskrat((-1.8 + k * 1.2, 0, 0), 0, 1.0, str([7, 11, 22, 99][k]))
            hop(M["root"], f(0.05), N, h=0.3, rate=6, phase=k % 2)
            for j, fr in enumerate(range(f(0.05), N, 6)): K(M["root"], "rotation_euler", fr, (0, 0, R(25 if (j + k) % 2 else -25)))
        confetti(f(0.1), N, (0, 0, 2.5), n=40, h=3)
        D = dale((-3.5, -2.5, 0), -40); G = gary((3.5, -2.5, 0), 40)
        arms(D, 1, l=(0, 0), r=(0, 0)); expr(D, f(0.3), eyes="closed")
        caps3("BACK ON\nTHE ICE", "A LITTLE\nVICTORY DANCE", "THE COCKY\nLITTLE TURDS", (WHITE, YEL, RED), cuts=(0.25, 0.55))
        cam_key(c, 1, (0, -6.2, 1.8), (0, 0, 0.8), lens=28); cam_key(c, N, (0, -5.4, 1.7), (0, 0, 0.8), lens=28)

    elif name == "drill":
        lake()
        G = gary((0, 0, 0), 0); arms(G, 1, l=(170, 5), r=(170, 5))
        K(G["root"], "rotation_euler", 1, (0, 0, 0), "LINEAR"); K(G["root"], "rotation_euler", N, (0, 0, R(360 * 14)), "LINEAR")
        K(G["root"], "location", f(0.2), (0, 0, 0.1), "LINEAR"); K(G["root"], "location", f(0.8), (0, 0, -1.9), "LINEAR")
        hole = cyl(0.75, 0.02, (0.05, 0.12, 0.2), (0, 0, 0.01), verts=16); appear_at(hole, f(0.25))
        for k in range(4): sparks(f(0.2 + k * 0.15), f(0.2 + k * 0.15) + 18, (0, 0, 0.3), n=14, seed=k, color=ICE, spread=2.2, size=0.2)
        ft = text("2 FEET", 0.45, YEL, (1.6, 0, 1.2), extrude=0.02); appear_at(ft, f(0.7))
        caps3("GARY SPINS\nSO FAST", "HE DRILLS\nA HOLE", "STRAIGHT THROUGH\nTWO FEET OF ICE", (WHITE, YEL, (0.6, 0.85, 1.0)), cuts=(0.3, 0.55))
        cam_key(c, 1, (0, -6, 3.0), (0, 0, 1.3), lens=26); cam_key(c, N, (0, -5, 4.0), (0, 0, -0.5), lens=26)

    elif name == "walleye":
        lake()
        hole = cyl(0.75, 0.02, (0.05, 0.12, 0.2), (0, 0, 0.01), verts=16)
        fish = empty("walleye", None, (0, 0, 0)); ball((0.35, 1.2, 0.4), (0.7, 0.65, 0.2), (0, 0, 0), fish)
        cone(0.3, 0.02, 0.5, (0.6, 0.55, 0.2), (0, 0.75, 0), fish, rot=(R(-90), 0, 0), verts=4)
        for x in (-0.15, 0.15): ball((0.15, 0.15, 0.15), WHITE, (x, -0.45, 0.1), fish); ball((0.07, 0.07, 0.07), BLACK, (x * 1.15, -0.5, 0.1), fish)
        K(fish, "location", f(0.08), (0, 0, -2)); K(fish, "location", f(0.2), (0, 0, 1.4)); K(fish, "location", f(0.35), (0, 0, 1.2)); K(fish, "location", f(0.42), (0, 0, -3))
        K(fish, "rotation_euler", f(0.08), (R(-80), 0, 0))
        for k in range(4):
            M = muskrat((-3 + k * 0.6, -1.5 - k * 0.3, 0), 60, 0.9, str([7, 11, 22, 99][k]))
            t0 = f(0.45 + k * 0.07)
            K(M["root"], "location", t0 - 6, (-3 + k * 0.6, -1.5 - k * 0.3, 0)); K(M["root"], "location", t0 + 4, (0, 0, 1.4)); K(M["root"], "location", t0 + 10, (0, 0, -3))
            K(M["root"], "rotation_euler", t0, (0, 0, R(60))); K(M["root"], "rotation_euler", t0 + 6, (R(-90), 0, R(60)))
        drops = [h.puff((0, 0, 0.2), f(0.45 + k * 0.07) + 8, n=3, col=(0.6, 0.85, 1.0), seed=k, rise=1.2, size=0.5, gap=2, life=18) for k in range(4)]
        D = dale((2.6, -1.2, 0), 60); G = gary((3.6, 0.4, 0), 80); expr(D, f(0.5), eyes="wide")
        caps3("A WALLEYE\nDOWN THE HOLE", "THE MUSKRATS\nDIVE IN", "CAN'T HELP THEIR\nGODDAMN SELVES", ((0.9, 0.85, 0.3), WHITE, RED), cuts=(0.3, 0.55))
        cam_key(c, 1, (1.5, -7, 3.2), (0, 0, 0.8), lens=26); cam_key(c, N, (1.0, -6, 3.0), (-0.5, -0.5, 0.6), lens=26)

    elif name == "goal":
        lake()
        n1 = net((0, 6, 0), 180)
        D = dale((0, -1.5, 0), 180); hstick(D["hands"][1])
        K(D["root"], "location", 1, (0, -2.5, 0.1)); K(D["root"], "location", f(0.2), (0, 0.5, 0.1))
        pk = cyl(0.15, 0.08, BLACK, (0, 0, 0.05), verts=10)
        K(pk, "location", 1, (0.3, -1.8, 0.05)); K(pk, "location", f(0.2), (0.3, 1.2, 0.05)); K(pk, "location", f(0.4), (0, 6.2, 0.1), "LINEAR")
        sb = scoreboard("9 - 1", (-3.5, 9, 2.5), YEL); appear_at(sb, f(0.5))
        ff = text("FORFEIT", 0.5, RED, (2.6, 7, 2.2), extrude=0.03); appear_at(ff, f(0.42))
        G = gary((-2.5, 1.5, 0), 160); arms(G, f(0.45), l=(170, 20), r=(170, 20)); hop(G["root"], f(0.45), N, h=0.3)
        confetti(f(0.5), N, (0, 3, 3), n=40, h=3)
        caps3("INTO THE EMPTY\nFOOT-TALL NET", "LOSE BY\nFORFEIT", "THE WHOLE DAMN\nTOURNAMENT, 9 TO 1", (WHITE, RED, YEL), cuts=(0.3, 0.55))
        cam_key(c, 1, (5.5, -3.0, 2.4), (0, 2.5, 0.8), lens=24); cam_key(c, N, (5.0, 0.5, 2.6), (-0.5, 6, 1.0), lens=24)

    elif name == "trophy":
        lake()
        G = gary((0, 0, 0), 0, tears=True); cry(G, f(0.3), N)
        sh = shovel(None, (0, -0.6, 1.2), (0, R(-15), R(0)), col=(0.85, 0.7, 0.2), dented=True)
        arms(G, 1, l=(60, -10), r=(60, -10)); expr(G, f(0.3), eyes="closed", mouth="huge")
        K(G["neck"], "rotation_euler", f(0.3), (R(25), 0, 0))
        sparks(f(0.1), f(0.1) + 30, (0, -0.8, 2.0), n=14, color=YEL, spread=1.6)
        lb = text("CHAMPS", 0.3, (0.2, 0.2, 0.2), (0, -0.66, 1.15), extrude=0.01)
        D = dale((2.0, -0.5, 0), 30); expr(D, f(0.5), eyes="closed")
        sc_ = text("STANLEY CUP?", 0.3, YEL, (-2.2, 0, 3.0), extrude=0.02); appear_at(sc_, f(0.55))
        caps3("THE TROPHY IS\nA DENTED SHOVEL", "GARY CRIES\nON IT", "LIKE IT'S THE\nSTANLEY CUP", (WHITE, (0.6, 0.85, 1.0), YEL), cuts=(0.3, 0.55))
        cam_key(c, 1, (0.5, -5.5, 2.4), (0.3, 0, 1.7), lens=28); cam_key(c, N, (0.3, -4.4, 2.3), (0.3, 0, 1.8), lens=30)

    elif name == "sunrise":
        lake(exp=0.55, sky=(0.98, 0.7, 0.55), banks=False)
        ball((6, 6, 6), (1.0, 0.75, 0.3), (10, 80, 3))
        box((60, 60, 0.6), SNOW, (0, 10, 0.3))
        flakes(1, f(0.35), (-10, 10, -8, 8, 1, 8), n=90)
        nt = text("+8 INCHES", 0.55, WHITE, (0, 4, 3.2), extrude=0.03); appear_at(nt, f(0.1)); hide_from(nt, f(0.4))
        G = gary((1.2, 0, 0.6), -140, skates=False)
        tr = shovel(G["hands"][0], (0, -0.2, -0.1), (R(60), 0, 0), col=(0.85, 0.7, 0.2), dented=True)
        sh = shovel(G["hands"][1], (0, -0.2, -0.1), (R(0), 0, 0))
        arms(G, 1, l=(40, 0), r=(20, 0)); arms(G, f(0.65), r=(90, 0))
        D = dale((-1.2, -1.0, 0.6), 40, skates=False)
        K(D["root"], "location", f(0.4), (-5.0, -1.0, 0.6)); K(D["root"], "location", f(0.62), (-0.9, -0.9, 0.6))
        expr(D, f(0.7), eyes="closed")
        caps3("EIGHT GODDAMN\nINCHES", "SUNRISE", "HANDING DALE\nTHE OTHER SHOVEL", (WHITE, (1.0, 0.7, 0.3), YEL), cuts=(0.35, 0.55))
        cam_key(c, 1, (-1, -8, 3.0), (0, 2, 1.8), lens=24); cam_key(c, N, (0.2, -6.5, 2.4), (0.2, -0.3, 1.6), lens=28)

    h.finalize_caps()
    bpy.context.scene.frame_set(1)
    return N


if __name__ == "__main__":
    k = int(sys.argv[1]); N = int(sys.argv[2]); out = sys.argv[3]
    build(SHOTS[k][1], N)
    from kit import render_frames
    render_frames(out, N)
