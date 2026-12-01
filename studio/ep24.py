"""Episode 24: The Buffet."""
import sys, random, math
sys.path.insert(0, "/home/claude/deadhead-dale/studio")

S = ["Dale walks into an all-you-can-eat buffet in Shreveport with an empty stomach and bad intentions.",
     "The sneeze guard takes one look at his belly and says, oh, hell no.",
     "The crab legs are running laps around the steam table like they've got somewhere to fucking be.",
     "Plate one: Dale tackles six crab legs and a dinner roll that bites him back, the crusty little bitch.",
     "Plate two: the mac and cheese has a skin so thick Dale has to knock. A voice inside says, we're closed, asshole.",
     "Plate three: the Jell-O wobbles in Morse code. It says, help, I've been out here since 1987.",
     "The carving station guy is a carving knife in a paper hat, and he's twitchy as shit.",
     "Plate four: Dale reaches for the last egg roll, and the soft-serve machine sucks him in headfirst.",
     "Inside the soft-serve machine is a frozen kingdom, and the king is one rainbow sprinkle with a huge goddamn ego.",
     "The sprinkle knights him Sir Fatass of the Chocolate Swirl.",
     "Dale rides out of the nozzle on a waffle cone in a perfect swirl, cold as hell and proud of it.",
     "Plate five: a guy in a visor elbows Dale for the last shrimp. He's built like a fridge and twice as damn mean.",
     "They fight. The shrimp picks the visor guy. Dale's heart breaks in half, and so does his plate.",
     "Plate six: Dale eats the plate.",
     "The manager says that's against the rules. Dale points at the sign: all you can eat. The manager says, well, shit.",
     "Dale eats the sign.",
     "They roll him out to the parking lot like a goddamn bowling ball.",
     "He lies there for four hours, staring at the clouds. Every cloud looks like a dinner roll.",
     "Then his stomach growls, and the buffet doors slide open on their own, like they fucking knew."]

SHOTS = [(0, "arrive"), (1, "guard"), (2, "crabs"), (3, "plate1"), (4, "mac"), (5, "jello"), (6, "carver"),
         (7, "sucked"), (8, "kingdom"), (9, "knight"), (10, "cone"), (11, "visor"), (12, "fight"), (13, "eatplate"),
         (14, "manager"), (15, "eatsign"), (16, "roll"), (17, "clouds"), (18, "doors")]

SFX = {"arrive": [(0.15, "ring", 0.3)], "guard": [(0.5, "buzz", 0.4)], "crabs": [(0.1, "whoosh", 0.3), (0.5, "whoosh", 0.3)],
       "plate1": [(0.35, "cha", 0.3), (0.65, "chomp", 0.7)], "mac": [(0.25, "ring", 0.2), (0.32, "ring", 0.2), (0.7, "buzz", 0.4)],
       "jello": [(0.15, "ding", 0.3), (0.25, "ding", 0.3), (0.35, "ding", 0.3)], "carver": [(0.3, "grind", 0.4)],
       "sucked": [(0.55, "whoosh", 0.6), (0.7, "grind", 0.4)], "kingdom": [(0.05, "party", 0.3), (0.6, "horn", 0.4)],
       "knight": [(0.3, "ding", 0.5), (0.6, "party", 0.4)], "cone": [(0.1, "whoosh", 0.5), (0.7, "cha", 0.3)],
       "visor": [(0.25, "crash", 0.4)], "fight": [(0.05, "crash", 0.5), (0.2, "chomp", 0.4), (0.75, "crash", 0.6), (0.8, "sob", 0.4)],
       "eatplate": [(0.4, "chomp", 0.7)], "manager": [(0.5, "ding", 0.3)], "eatsign": [(0.3, "chomp", 0.6), (0.7, "burp", 0.6)],
       "roll": [(0.1, "grind", 0.4)], "clouds": [(0.1, "whoosh", 0.2)], "doors": [(0.1, "burp", 0.5), (0.55, "whoosh", 0.4), (0.62, "ding", 0.4)]}

GOLD = (0.95, 0.75, 0.15); RED = (0.85, 0.12, 0.1); BLUE = (0.15, 0.35, 0.75); SILVER = (0.82, 0.84, 0.9)
STEEL = (0.65, 0.67, 0.7); ORANGE = (0.98, 0.45, 0.15); ROLL = (0.85, 0.6, 0.3); MAC = (0.98, 0.78, 0.2)
JELLO = (0.2, 0.8, 0.3); TILE = (0.82, 0.78, 0.7); WALL = (0.75, 0.55, 0.35); GLASS = (0.75, 0.9, 0.95)
ICE = (0.75, 0.9, 1.0); VAN = (0.98, 0.95, 0.85); CHOC = (0.4, 0.22, 0.1); CONE = (0.85, 0.6, 0.3)
PINK = (0.98, 0.6, 0.75); SHRIMP = (0.98, 0.55, 0.45); GREEN = (0.2, 0.6, 0.25); HAM = (0.85, 0.4, 0.35)
RAINBOW = [(0.95, 0.2, 0.2), (0.98, 0.6, 0.1), (0.98, 0.9, 0.2), (0.2, 0.8, 0.3), (0.2, 0.5, 0.95), (0.6, 0.3, 0.9)]


def build(name, N):
    import bpy
    from kit import (reset, person, cam_key, shake, arms, walk, expr, talk, face, appear_at, hide_from, K, box, ball,
                     cyl, cone, plane, text, empty, R, WHITE, BLACK, SKIN, BOOT, BROWN, MOUTH, sign, confetti, outdoor, cry)
    c = None
    pending = []
    shk = lambda *a, **k: pending.append((a, k))
    f = lambda x: max(1, int(round(1 + x * (N - 1))))

    # ------------------------------------------------------------ helpers
    def room(bg=(0.85, 0.75, 0.6)):
        reset(bg)
        plane((40, 40), TILE)
        for x in range(-20, 21, 2): box((0.04, 40, 0.01), (0.7, 0.66, 0.58), (x, 0, 0.005))
        for y in range(-20, 21, 2): box((40, 0.04, 0.01), (0.7, 0.66, 0.58), (0, y, 0.005))
        box((40, 0.3, 8), WALL, (0, 5, 4)); box((40, 0.32, 0.6), (0.2, 0.38, 0.32), (0, 4.98, 2.6))
        sg = sign("ALL YOU CAN EAT", (-5.5, 4.8, 6.4), size=(5.0, 0.1, 1.0), color=(0.55, 0.12, 0.1), tcol=GOLD, tsize=0.55)

    def steam(loc, n=4, guard=True):
        g = empty("steam", None, loc)
        box((n * 1.0 + 0.4, 1.3, 0.95), STEEL, (0, 0, 0.48), g)
        trays = []
        for i in range(n):
            x = -n / 2 + 0.5 + i
            t = box((0.9, 1.0, 0.12), (0.5, 0.5, 0.52), (x, 0, 0.98), g); trays.append((x, g))
        G = dict(root=g, trays=trays)
        if guard:
            gd = empty("guard", g, (0, -0.2, 1.65))
            box((n * 1.0 + 0.2, 0.04, 0.9), GLASS, (0, 0, 0), gd, rot=(R(-25), 0, 0))
            for x in (-n / 2, n / 2): box((0.06, 0.06, 0.95), STEEL, (x, 0.1, -0.15), gd)
            G["guard"] = gd
        return G

    def food(x, y, z, col, n=8, seed=0, size=0.18, parent=None):
        rnd = random.Random(seed)
        for i in range(n): ball((size, size, size * 0.7), col, (x + rnd.uniform(-0.3, 0.3), y + rnd.uniform(-0.3, 0.3), z), parent)

    def facebits(parent, loc, s=1.0, mouth_w=0.2):
        x0, y0, z0 = loc
        for x in (-0.1, 0.1): box((0.07 * s, 0.03, 0.1 * s), BLACK, (x0 + x * s, y0, z0 + 0.08 * s), parent)
        flat = box((mouth_w * s, 0.03, 0.035 * s), BLACK, (x0, y0, z0 - 0.08 * s), parent)
        op = box((mouth_w * 0.9 * s, 0.03, 0.12 * s), MOUTH, (x0, y0, z0 - 0.09 * s), parent); op["_s"] = tuple(op.scale); flat["_s"] = tuple(flat.scale)
        op.scale = (0, 0, 0)
        return dict(flat=flat, open=op)

    def ftalk(Fc, f0, f1, rate=4):
        on = True
        so = tuple(Fc["open"]["_s"]); sf = tuple(Fc["flat"]["_s"])
        for fr in range(f0, f1, rate):
            K(Fc["open"], "scale", fr, so if on else (0, 0, 0), "CONSTANT"); K(Fc["flat"], "scale", fr, (0, 0, 0) if on else sf, "CONSTANT"); on = not on
        K(Fc["open"], "scale", f1, (0, 0, 0), "CONSTANT"); K(Fc["flat"], "scale", f1, sf, "CONSTANT")

    def dale(loc=(0, 0, 0), rot=0, tears=False, plate=False):
        D = person("dale", tears=tears)
        D["root"].location = loc; face(D, rot)
        if plate:
            D["plate"] = empty("plate", D["hands"][1], (0, -0.35, -0.05))
            cyl(0.42, 0.05, WHITE, (0, 0, 0), D["plate"], verts=16)
        return D

    def crab(loc, rot=0, s=1.0, parent=None):
        g = empty("crab", parent, loc); g.scale = (s, s, s); g.rotation_euler = (0, 0, R(rot))
        cyl(0.07, 0.7, ORANGE, (0, 0, 0.25), g, rot=(0, R(90), 0), verts=6)
        legs = []
        for i, x in enumerate((-0.2, 0.0, 0.2)):
            lg = empty("cl", g, (x, 0, 0.22)); box((0.03, 0.03, 0.22), ORANGE, (0, 0, -0.11), lg); legs.append(lg)
        return g, legs

    def scurry(legs, f0, f1, rate=3):
        for k, fr in enumerate(range(f0, f1, rate)):
            for i, lg in enumerate(legs): K(lg, "rotation_euler", fr, (R(35 if (k + i) % 2 else -35), 0, 0))

    def roll_obj(loc, s=1.0, parent=None, teeth=False):
        g = empty("roll", parent, loc); g.scale = (s, s, s)
        ball((0.5, 0.45, 0.35), ROLL, (0, 0, 0.17), g, sub=2); ball((0.42, 0.38, 0.12), (0.7, 0.45, 0.2), (0, 0, 0.3), g)
        if teeth:
            box((0.36, 0.1, 0.1), MOUTH, (0, -0.22, 0.12), g)
            for x in (-0.12, -0.04, 0.04, 0.12): cone(0.03, 0, 0.07, WHITE, (x, -0.26, 0.17), g, rot=(R(180), 0, 0), verts=4)
            for x in (-0.15, 0.15): box((0.06, 0.03, 0.08), BLACK, (x, -0.22, 0.26), g)
        return g

    def visor_guy(loc, rot=0):
        P = person("visor", shirt=(0.3, 0.55, 0.85), pants=(0.85, 0.8, 0.6), hat=None, belly=True, mustache=True, hair=(0.3, 0.25, 0.2),
                   skin=(0.85, 0.55, 0.4))
        box((0.92, 0.88, 0.1), (0.98, 0.98, 0.98), (0, 0.02, 0.62), P["neck"]); box((0.8, 0.55, 0.04), (0.1, 0.5, 0.3), (0, -0.5, 0.6), P["neck"])
        box((0.62, 0.07, 0.07), BLACK, (0, -0.42, 0.52), P["neck"], rot=(0, 0, 0))  # angry brow
        P["root"].location = loc; P["root"].scale = (1.35, 1.35, 1.2); face(P, rot); return P

    def shrimp_obj(loc, s=1.0, parent=None):
        g = empty("shrimp", parent, loc); g.scale = (s, s, s)
        for i in range(5):
            a = i * 0.6
            ball((0.2 - i * 0.02, 0.2 - i * 0.02, 0.2 - i * 0.02), SHRIMP, (0.25 * math.cos(a), 0, 0.25 * math.sin(a) + 0.25), g)
        for x in (-0.06, 0.06): box((0.04, 0.03, 0.05), BLACK, (0.26 + x * 0.3, -0.1, 0.3), g)
        return g

    def manager(loc, rot=0):
        P = person("mgr", shirt=WHITE, pants=(0.2, 0.2, 0.25), hat=None, belly=False, mustache=False, tie=RED, hair=(0.2, 0.15, 0.1))
        box((0.3, 0.05, 0.12), GOLD, (0.25, -0.31, 0.65), P["torso"])
        P["root"].location = loc; face(P, rot); return P

    def machine(loc, s=1.0):
        g = empty("softserve", None, loc); g.scale = (s, s, s)
        box((1.6, 1.2, 2.2), SILVER, (0, 0, 1.1), g); box((1.62, 1.22, 0.3), (0.3, 0.55, 0.9), (0, 0, 2.3), g)
        text("SOFT SERVE", 0.22, WHITE, (0, -0.63, 2.3), g)
        noz = empty("noz", g, (0, -0.75, 1.0)); cone(0.25, 0.08, 0.4, STEEL, (0, 0, 0), noz, rot=(0, 0, 0), verts=10)
        box((0.5, 0.4, 0.2), STEEL, (0, 0.15, 0.25), noz)
        Fc = facebits(g, (0, -0.62, 1.7), s=2.2)
        return dict(root=g, noz=noz, face=Fc)

    def swirl(loc, s=1.0, col=VAN, parent=None):
        g = empty("swirl", parent, loc); g.scale = (s, s, s)
        for i, (r, z) in enumerate(((0.45, 0.15), (0.36, 0.42), (0.26, 0.66), (0.15, 0.86))):
            cyl(r, 0.28, col, (0, 0, z), g, verts=10, rot=(0, 0, R(i * 20)))
        cone(0.08, 0, 0.2, col, (0, 0, 1.05), g)
        return g

    def cloud_roll(loc, s=1.0):
        g = empty("cloud", None, loc); g.scale = (s, s, s)
        ball((2.2, 1.6, 0.9), (0.98, 0.93, 0.8), (0, 0, 0), g, sub=2); ball((1.7, 1.3, 0.6), (0.9, 0.72, 0.45), (0, 0, -0.25), g, sub=2)
        for x in (-0.5, 0, 0.5): box((0.08, 1.2, 0.1), (0.8, 0.6, 0.35), (x, 0, -0.5), g)
        return g

    def building(loc=(0, 6, 0), doors_open_f=None):
        g = empty("bld", None, loc)
        box((16, 6, 5), (0.9, 0.82, 0.6), (0, 3, 2.5), g); box((16.4, 6.4, 0.5), (0.55, 0.12, 0.1), (0, 3, 5.1), g)
        box((9, 0.2, 1.5), (0.55, 0.12, 0.1), (0, -0.1, 4.2), g); text("BIG HANK'S BUFFET", 0.75, GOLD, (0, -0.25, 4.2), g)
        text("ALL YOU CAN EAT", 0.4, WHITE, (0, -0.1, 3.2), g, extrude=0.02)
        for x in (-5, 5): box((3, 0.15, 1.8), (0.45, 0.7, 0.85), (x, -0.05, 1.6), g)
        box((3.4, 0.1, 2.8), (0.12, 0.12, 0.14), (0, -0.02, 1.4), g)  # dark interior behind doors
        doors = []
        for sgn in (-1, 1):
            d = box((1.6, 0.12, 2.7), (0.55, 0.78, 0.9), (sgn * 0.82, -0.12, 1.4), g); doors.append((d, sgn))
            if doors_open_f:
                K(d, "location", doors_open_f[0], (sgn * 0.82, -0.12, 1.4)); K(d, "location", doors_open_f[1], (sgn * 2.5, -0.12, 1.4))
        return g

    # ------------------------------------------------------------ shots
    if name == "arrive":
        reset((0.98, 0.8, 0.55)); outdoor(ground=(0.5, 0.65, 0.35))
        building((0, 6, 0))
        sn = sign("SHREVEPORT, LA", (-6.0, 2.0, 1.6), size=(3.2, 0.12, 0.8), color=(0.1, 0.4, 0.2), tsize=0.38)
        cyl(0.08, 1.6, (0.5, 0.5, 0.5), (-6.0, 2.05, 0.6))
        D = dale((2.5, -4.0, 0), 200); walk(D, 1, f(0.85), (2.5, -4.0, 0), (0.0, 4.8, 0))
        K(D["root"], "rotation_euler", f(0.85), (0, 0, R(180)))
        t1 = text("EMPTY STOMACH", 0.7, WHITE, (0, -3.0, 5.6)); appear_at(t1, f(0.35))
        t2 = text("BAD INTENTIONS", 0.8, RED, (0, -3.0, 4.9)); appear_at(t2, f(0.62))
        cam_key(c, 1, (1.5, -12, 3.6), (0, 3, 3.2), lens=26); cam_key(c, N, (0.8, -9.5, 3.4), (0, 3, 3.4), lens=28)

    elif name == "guard":
        room()
        G = steam((0, 1.2, 0), n=4)
        for i, (x, g) in enumerate(G["trays"]): food(x, 0, 1.1, [MAC, HAM, (0.3, 0.6, 0.2), ROLL][i], n=6, seed=i, parent=g)
        Fc = facebits(G["guard"], (0, -0.05, 0.0), s=2.2, mouth_w=0.3)
        ftalk(Fc, f(0.45), f(0.9))
        for x in (-0.22, 0.22): box((0.28, 0.03, 0.05), BLACK, (x * 2.2 / 2, -0.06, 0.35), G["guard"], rot=(0, R(-15 if x < 0 else 15), 0))
        D = dale((0, -0.4, 0), 0)
        K(D["root"], "location", 1, (0, -1.2, 0)); K(D["root"], "location", f(0.3), (0, -0.45, 0))
        K(D["root"], "rotation_euler", 1, (0, 0, R(180)))
        t1 = text("OH, HELL NO", 0.5, RED, (0.6, -0.6, 3.1)); appear_at(t1, f(0.5))
        cam_key(c, 1, (2.4, -3.6, 2.6), (0, 1.0, 1.6), lens=26); cam_key(c, N, (2.0, -3.0, 2.6), (0, 1.0, 1.6), lens=27)

    elif name == "crabs":
        room()
        G = steam((0, 1.5, 0), n=4, guard=False)
        crabs = []
        for i in range(6):
            cg, legs = crab((0, 0, 0), s=2.2); crabs.append(cg); scurry(legs, 1, N)
            ph = i / 6 * 2 * math.pi
            for k, fr in enumerate(range(1, N + 1, 3)):
                a = ph + (fr / 24.0) * 2.2
                x = 3.0 * math.cos(a); y = 1.5 + 1.3 * math.sin(a)
                K(cg, "location", fr, (x, y, 0.0), "LINEAR"); K(cg, "rotation_euler", fr, (0, 0, a + math.pi / 2), "LINEAR")
        t1 = text("LAPS", 0.5, ORANGE, (0, -1.5, 3.4)); appear_at(t1, f(0.1)); hide_from(t1, f(0.55))
        t2 = text("SOMEWHERE TO\nFUCKING BE", 0.45, RED, (0, -1.5, 3.3)); appear_at(t2, f(0.6))
        cam_key(c, 1, (0.0, -6.0, 4.2), (0, 1.0, 1.4), lens=26); cam_key(c, N, (0.4, -5.6, 4.0), (0, 1.0, 1.4), lens=27)

    elif name == "plate1":
        room()
        D = dale((0, 1.2, 0), 0, plate=True); arms(D, 1, r=(70, 0))
        for i in range(6):
            cg, legs = crab((-0.25 + (i % 3) * 0.12, -0.05 + (i // 3) * 0.12, 0.02), s=0.45, parent=D["plate"])
            cg.rotation_euler = (0, 0, R(i * 30)); scurry(legs, 1, f(0.4), rate=4)
        rl = roll_obj((0.6, 0.6, 2.2), s=1.4, teeth=True)
        K(rl, "location", f(0.5), (1.1, 0.6, 2.0)); K(rl, "location", f(0.62), (0.75, 0.75, 1.75), "LINEAR")
        arms(D, f(0.6), l=(10, 10)); arms(D, f(0.64), l=(60, 40))
        for k, fr in enumerate(range(f(0.62), N, 3)): K(rl, "rotation_euler", fr, (0, R(10 if k % 2 else -10), 0))
        expr(D, f(0.62), eyes="wide", mouth="huge")
        t0 = text("PLATE 1", 0.5, GOLD, (0, 0.2, 3.8)); appear_at(t0, f(0.02)); hide_from(t0, f(0.55))
        t1 = text("CRUSTY LITTLE\nBITCH", 0.42, RED, (0, 0.2, 3.7)); appear_at(t1, f(0.7))
        shk(f(0.62), f(0.75), amp=0.05)
        cam_key(c, 1, (0.4, -3.4, 2.8), (0.2, 1.2, 2.2), lens=28); cam_key(c, N, (0.4, -2.9, 2.8), (0.2, 1.2, 2.2), lens=29)

    elif name == "mac":
        room()
        G = steam((0, 1.6, 0), n=3, guard=False)
        x0, g = G["trays"][1]
        sk = box((0.86, 0.96, 0.08), (0.95, 0.65, 0.15), (x0, 0, 1.1), g)
        Fc = facebits(G["root"], (0, -0.5, 1.35), s=0.0001)  # placeholder (voice from inside)
        D = dale((1.1, 0.7, 0), -50)
        arms(D, 1, r=(10, 10))
        for k, fr in enumerate([f(0.2), f(0.25), f(0.3), f(0.35)]):
            arms(D, fr, r=(55 if k % 2 == 0 else 40, 15), l=(10, 10))
        t0 = text("PLATE 2", 0.5, GOLD, (-0.2, 0.4, 2.8)); appear_at(t0, f(0.02)); hide_from(t0, f(0.18))
        t1 = text("KNOCK KNOCK", 0.32, WHITE, (-0.3, 0.8, 2.1)); appear_at(t1, f(0.22)); hide_from(t1, f(0.55))
        t2 = text("WE'RE CLOSED,\nASSHOLE", 0.36, RED, (-0.2, 0.4, 2.75)); appear_at(t2, f(0.62))
        expr(D, f(0.62), eyes="wide")
        cam_key(c, 1, (0.1, -3.2, 3.2), (0.5, 1.4, 1.7), lens=26); cam_key(c, N, (0.1, -2.8, 3.1), (0.5, 1.4, 1.8), lens=27)

    elif name == "jello":
        room()
        G = steam((0, 1.6, 0), n=3, guard=False)
        jl = empty("jello", None, (0, 1.6, 1.05))
        body = box((0.8, 0.8, 0.6), JELLO, (0, 0, 0.3), jl)
        for x in (-0.15, 0.15): box((0.08, 0.03, 0.1), BLACK, (x, -0.41, 0.42), jl)
        Fc = facebits(jl, (0, -0.41, 0.25), s=1.0)
        ftalk(Fc, f(0.45), f(0.95))
        for k, fr in enumerate(range(1, N, 3)):
            K(jl, "scale", fr, (1.1, 1.1, 0.85) if k % 2 else (0.92, 0.92, 1.12))
        rnd = random.Random(2); morse = "... --- ..."
        t0 = text("PLATE 3", 0.45, GOLD, (0, 0.5, 2.6)); appear_at(t0, f(0.02)); hide_from(t0, f(0.18))
        tm = text(morse, 0.45, JELLO, (0, 0.5, 2.5)); appear_at(tm, f(0.2)); hide_from(tm, f(0.45))
        t1 = text("HELP", 0.45, WHITE, (0, 0.5, 2.85)); appear_at(t1, f(0.47))
        t2 = text("OUT HERE\nSINCE 1987", 0.3, RED, (0, 0.5, 2.25)); appear_at(t2, f(0.7))
        cam_key(c, 1, (0.0, -2.8, 2.5), (0, 1.6, 1.9), lens=27); cam_key(c, N, (0.0, -2.4, 2.5), (0, 1.6, 1.95), lens=28)

    elif name == "carver":
        room()
        box((2.6, 1.2, 1.0), (0.5, 0.3, 0.15), (0, 1.5, 0.5))
        hm = ball((1.0, 0.8, 0.7), HAM, (-0.5, 1.4, 1.3), sub=2)
        lamp = empty("lamp", None, (-0.5, 1.4, 2.6)); cone(0.4, 0.1, 0.3, (0.6, 0.6, 0.6), (0, 0, 0), lamp); ball((0.25, 0.25, 0.15), (1, 0.6, 0.2), (0, 0, -0.15), lamp)
        kn = empty("knife", None, (0.6, 1.3, 1.0))
        box((0.4, 0.14, 0.9), (0.35, 0.2, 0.1), (0, 0, 0.45), kn)  # handle
        box((0.55, 0.05, 1.6), SILVER, (0, 0, 1.7), kn)
        hat = empty("phat", kn, (0, 0, 2.5)); box((0.62, 0.3, 0.4), WHITE, (0, 0, 0.12), hat); box((0.68, 0.36, 0.07), (0.8, 0.2, 0.2), (0, 0, -0.06), hat)
        for x in (-0.12, 0.12):
            box((0.13, 0.03, 0.16), WHITE, (x, -0.04, 2.15), kn); box((0.06, 0.04, 0.08), BLACK, (x, -0.05, 2.14), kn)
        box((0.2, 0.03, 0.04), BLACK, (0, -0.04, 1.9), kn)
        for k, fr in enumerate(range(1, N, 2)):
            K(kn, "location", fr, (0.6 + (0.04 if k % 2 else -0.04), 1.3, 1.0 + (0.03 if k % 3 == 0 else 0)), "LINEAR")
        t1 = text("CARVING KNIFE\nIN A PAPER HAT", 0.3, WHITE, (0, 0.0, 3.55)); appear_at(t1, f(0.05)); hide_from(t1, f(0.62))
        t2 = text("TWITCHY AS SHIT", 0.4, RED, (0, 0.0, 3.55)); appear_at(t2, f(0.65))
        cam_key(c, 1, (0.2, -3.6, 2.8), (0.1, 1.4, 2.3), lens=28); cam_key(c, N, (0.2, -3.0, 2.8), (0.1, 1.4, 2.4), lens=29)

    elif name == "sucked":
        room()
        Mc = machine((1.3, 2.4, 0), s=1.2)
        ftalk(Mc["face"], f(0.5), f(0.65), rate=3)
        er = empty("eggroll", None, (0.0, 1.5, 1.0)); box((0.9, 0.5, 0.06), WHITE, (0, 0, 0), er)
        cyl(0.11, 0.45, (0.85, 0.6, 0.25), (0, 0, 0.12), er, rot=(0, R(90), 0), verts=8)
        box((1.4, 0.8, 1.0), STEEL, (0.0, 1.5, 0.48))
        D = dale((-0.7, 0.4, 0), -30, plate=True)
        arms(D, 1, l=(10, 10), r=(40, 0)); arms(D, f(0.3), l=(75, -10))
        noz = (1.3, 2.4 - 0.75 * 1.2, 1.0 * 1.2)
        K(D["root"], "location", f(0.52), (-0.7, 0.4, 0)); K(D["root"], "rotation_euler", f(0.52), (0, 0, R(-30)))
        K(D["root"], "location", f(0.58), (0.4, 1.2, 1.8)); K(D["root"], "rotation_euler", f(0.58), (R(0), R(-110), R(-30)))
        K(D["root"], "location", f(0.72), (noz[0] + 0.7, noz[1], noz[2] + 0.2), "LINEAR"); K(D["root"], "scale", f(0.6), (1, 1, 1))
        K(D["root"], "scale", f(0.72), (0.05, 0.05, 0.05), "LINEAR")
        expr(D, f(0.55), eyes="wide", mouth="huge")
        t0 = text("PLATE 4", 0.5, GOLD, (0, 0.0, 4.0)); appear_at(t0, f(0.02)); hide_from(t0, f(0.48))
        t1 = text("HEADFIRST", 0.55, RED, (0, 0.0, 4.0)); appear_at(t1, f(0.62))
        shk(f(0.55), f(0.72), amp=0.06)
        cam_key(c, 1, (-0.3, -4.2, 3.0), (0.3, 1.6, 2.0), lens=26); cam_key(c, N, (-0.2, -3.6, 3.0), (0.4, 1.6, 2.1), lens=27)

    elif name in ("kingdom", "knight"):
        reset((0.6, 0.8, 0.98)); plane((200, 200), ICE)
        rnd = random.Random(4)
        for i in range(14):
            x = rnd.uniform(-14, 14); y = rnd.uniform(8, 25)
            swirl((x, y, 0), s=rnd.uniform(2.0, 4.5), col=rnd.choice([VAN, CHOC, PINK]))
        cs = empty("castle", None, (0, 9, 0))
        box((8, 3, 4), VAN, (0, 0, 2), cs)
        for x in (-4, 4, -1.5, 1.5):
            cyl(0.9, 6, CHOC if abs(x) > 2 else PINK, (x, 0, 3), cs, verts=10); cone(1.1, 0, 2.0, CONE, (x, 0, 7), cs, verts=10)
        box((2, 0.2, 2.6), CHOC, (0, -1.55, 1.3), cs)
        # the king: one rainbow sprinkle
        kg = empty("king", None, (0.6, 1.0, 0.0))
        body = empty("kb", kg, (0, 0, 0))
        for i, col in enumerate(RAINBOW): cyl(0.22, 0.32, col, (0, 0, 0.3 + i * 0.3), body, verts=10)
        ball((0.44, 0.44, 0.3), RAINBOW[-1], (0, 0, 2.1), body)
        cr = empty("crown", body, (0, 0, 2.3)); cyl(0.26, 0.2, GOLD, (0, 0, 0), cr, verts=8)
        for j in range(5): cone(0.06, 0, 0.18, GOLD, (0.2 * math.cos(j * 1.256), 0.2 * math.sin(j * 1.256), 0.17), cr, verts=4)
        for x in (-0.09, 0.09): box((0.06, 0.04, 0.09), BLACK, (x, -0.22, 1.55), body)
        Fc = facebits(body, (0, -0.23, 1.25), s=0.9, mouth_w=0.22)
        swd = empty("sword", kg, (0.3, -0.1, 1.1)); box((0.05, 0.05, 1.2), SILVER, (0, 0, 0.6), swd); box((0.3, 0.06, 0.06), GOLD, (0, 0, 0.05), swd)
        if name == "kingdom":
            D = dale((-1.4, 0.0, 0), 30)
            expr(D, f(0.3), eyes="wide")
            ftalk(Fc, f(0.55), f(0.95))
            for k, fr in enumerate(range(f(0.6), N, 8)): K(body, "scale", fr, (1.0, 1.0, 1.0) if k % 2 else (1.08, 1.08, 1.1))
            t1 = text("FROZEN KINGDOM", 0.45, BLUE, (0, -0.5, 4.2)); appear_at(t1, f(0.05)); hide_from(t1, f(0.5))
            t2 = text("HUGE\nGODDAMN EGO", 0.48, RED, (0, -0.5, 4.0)); appear_at(t2, f(0.7))
            cam_key(c, 1, (-0.5, -6.5, 3.2), (-0.3, 4, 3.4), lens=24); cam_key(c, f(0.5), (-0.3, -5.8, 2.8), (-0.3, 3, 2.6), lens=25)
            cam_key(c, N, (0.4, -2.6, 2.0), (0.5, 1.0, 1.6), lens=28)
        else:
            D = dale((-0.8, 0.4, 0), -20)
            K(D["root"], "location", 1, (-0.8, 0.4, 0)); K(D["root"], "location", f(0.15), (-0.8, 0.4, -0.55))
            K(D["neck"], "rotation_euler", f(0.15), (R(20), 0, 0))
            swd.rotation_euler = (0, R(-30), 0)
            K(swd, "rotation_euler", f(0.2), (0, R(-30), 0)); K(swd, "rotation_euler", f(0.3), (0, R(-85), 0))
            K(swd, "rotation_euler", f(0.4), (0, R(-60), 0)); K(swd, "rotation_euler", f(0.5), (0, R(-85), 0))
            ftalk(Fc, f(0.1), f(0.9))
            confetti(f(0.55), N, (0, 0, 0), n=40, h=5)
            t1 = text("SIR FATASS", 0.55, GOLD, (-0.2, -0.6, 3.9)); appear_at(t1, f(0.3))
            t2 = text("OF THE CHOCOLATE SWIRL", 0.3, CHOC, (-0.2, -0.6, 3.3)); appear_at(t2, f(0.55))
            cam_key(c, 1, (0.2, -4.6, 2.6), (-0.1, 1.0, 2.0), lens=26); cam_key(c, N, (0.2, -4.0, 2.6), (-0.1, 1.0, 2.1), lens=27)

    elif name == "cone":
        room()
        Mc = machine((0, 2.6, 0), s=1.4)
        noz = (0, 2.6 - 0.75 * 1.4, 1.0 * 1.4)
        rd = empty("rider", None, noz)
        cw = empty("cw", rd, (0, 0, 0)); cone(0.35, 0.05, 1.1, CONE, (0, 0, -0.55), cw, rot=(R(180), 0, 0), verts=10)
        sw = swirl((0, 0, 0), s=0.75, col=CHOC, parent=cw)
        D = dale((0, 0, 0.35), 0); D["root"].parent = rd; D["root"].scale = (0.55, 0.55, 0.55)
        arms(D, 1, l=(150, 30), r=(150, -30))
        for i in range(4):
            ic = cone(0.04, 0, 0.18, ICE, (-0.15 + i * 0.1, -0.44, 0.08), D["neck"], rot=(R(180), 0, 0), verts=4)
        K(rd, "location", 1, noz); K(rd, "scale", 1, (0.1, 0.1, 0.1)); K(rd, "scale", f(0.15), (1, 1, 1))
        K(rd, "location", f(0.2), (noz[0], noz[1] - 0.6, noz[2] - 0.3))
        pts = []
        for k in range(0, 21):
            a = k / 20 * 4 * math.pi; r = 1.6 - k * 0.05
            pts.append((r * math.cos(a), -0.8 + r * math.sin(a) * 0.6, 0.6 + k * 0.12))
        for k, p in enumerate(pts):
            fr = f(0.2 + 0.6 * k / 20)
            K(rd, "location", fr, p, "LINEAR"); K(rd, "rotation_euler", fr, (0, 0, k / 20 * 4 * math.pi), "LINEAR")
        K(rd, "rotation_euler", N, (0, 0, 4 * math.pi))
        t1 = text("COLD AS HELL", 0.45, BLUE, (0, -1.5, 4.6)); appear_at(t1, f(0.5))
        t2 = text("PROUD OF IT", 0.45, GOLD, (0, -1.5, 4.0)); appear_at(t2, f(0.75))
        cam_key(c, 1, (0.4, -6.5, 3.6), (0, 0.6, 2.4), lens=25); cam_key(c, N, (0.4, -6.0, 3.8), (0, 0.0, 2.8), lens=26)

    elif name == "visor":
        room()
        G = steam((0, 2.2, 0), n=3, guard=False)
        x0, g = G["trays"][1]
        sh = shrimp_obj((x0, 0, 1.05), s=0.9, parent=g)
        D = dale((-0.9, 0.9, 0), 20, plate=True); arms(D, 1, r=(60, 0))
        V = visor_guy((1.6, 0.6, 0), -25)
        arms(V, 1, l=(10, 10)); arms(V, f(0.2), l=(80, 80)); arms(V, f(0.3), l=(10, 10))
        K(V["root"], "location", f(0.15), (1.6, 0.6, 0)); K(V["root"], "location", f(0.25), (0.6, 0.7, 0))
        K(D["root"], "location", f(0.24), (-0.9, 0.9, 0)); K(D["root"], "location", f(0.32), (-1.8, 0.6, 0))
        K(D["root"], "rotation_euler", f(0.32), (0, R(-12), R(20))); K(D["root"], "rotation_euler", f(0.4), (0, 0, R(20)))
        expr(D, f(0.26), eyes="wide", mouth="open")
        t0 = text("PLATE 5", 0.5, GOLD, (0, 0.2, 4.4)); appear_at(t0, f(0.02)); hide_from(t0, f(0.45))
        t1 = text("BUILT LIKE\nA FRIDGE", 0.4, WHITE, (0, 0.2, 4.4)); appear_at(t1, f(0.5)); hide_from(t1, f(0.75))
        t2 = text("TWICE AS\nDAMN MEAN", 0.44, RED, (0, 0.2, 4.4)); appear_at(t2, f(0.77))
        shk(f(0.24), f(0.34), amp=0.07)
        cam_key(c, 1, (0.0, -5.0, 3.2), (0, 1.2, 2.4), lens=26); cam_key(c, N, (0.0, -4.4, 3.2), (0, 1.2, 2.5), lens=27)

    elif name == "fight":
        room()
        D = dale((-0.9, 0.8, 0), 40)
        V = visor_guy((0.9, 0.8, 0), -40)
        for k, fr in enumerate(range(1, f(0.35), 4)):
            arms(D, fr, l=(90 if k % 2 else 30, 20), r=(30 if k % 2 else 90, 20))
            arms(V, fr, l=(30 if k % 2 else 90, 20), r=(90 if k % 2 else 30, 20))
            K(D["root"], "location", fr, (-0.9 + (0.1 if k % 2 else 0), 0.8, 0)); K(V["root"], "location", fr, (0.9 - (0.1 if k % 2 else 0), 0.8, 0))
        sh = shrimp_obj((0, 0.5, 0), s=1.3)
        K(sh, "location", f(0.35), (0, 0.4, 0)); K(sh, "location", f(0.45), (0.3, 0.4, 1.6)); K(sh, "location", f(0.55), (0.75, 0.4, 2.3))
        appear_at(sh, f(0.32))
        arms(V, f(0.45), l=(10, 10), r=(70, -20)); arms(D, f(0.4), l=(10, 10), r=(10, 10))
        hl = empty("heartL", None, (-0.9, -0.4, 3.6)); hr = empty("heartR", None, (-0.9, -0.4, 3.6))
        for h, sgn in ((hl, -1), (hr, 1)):
            ball((0.45, 0.2, 0.45), RED, (sgn * 0.18, 0, 0.1), h); cone(0.32, 0, 0.5, RED, (sgn * 0.12, 0, -0.25), h, rot=(R(180), 0, 0), verts=4)
            appear_at(h, f(0.62)); K(h, "location", f(0.72), (-0.9, -0.4, 3.6)); K(h, "location", f(0.8), (-0.9 + sgn * 0.5, -0.4, 3.3))
            K(h, "rotation_euler", f(0.8), (0, R(sgn * 25), 0))
        pl = []
        for sgn in (-1, 1):
            p = empty("ph", None, (-0.9 + sgn * 0.12, 0.0, 1.0)); box((0.42, 0.42, 0.05), WHITE, (0, 0, 0), p); pl.append((p, sgn))
            K(p, "location", f(0.74), (-0.9 + sgn * 0.12, 0.0, 1.0)); K(p, "location", f(0.84), (-0.9 + sgn * 0.6, -0.2, 0.05))
            K(p, "rotation_euler", f(0.84), (R(60), R(sgn * 40), 0))
        cry(D, f(0.6), N) if D.get("tears") else None
        expr(D, f(0.6), eyes="closed")
        t0 = text("THEY FIGHT", 0.45, WHITE, (0, -0.3, 4.4)); appear_at(t0, f(0.02)); hide_from(t0, f(0.3))
        t1 = text("THE SHRIMP\nPICKS HIM", 0.38, (0.98, 0.5, 0.4), (0.4, -0.3, 4.3)); appear_at(t1, f(0.38)); hide_from(t1, f(0.6))
        shk(f(0.02), f(0.3), amp=0.05)
        cam_key(c, 1, (0.0, -4.4, 2.8), (0, 0.8, 2.3), lens=26); cam_key(c, N, (0.0, -3.8, 2.8), (0, 0.8, 2.4), lens=27)

    elif name == "eatplate":
        room()
        D = dale((0, 1.0, 0), 0)
        pt = empty("plate6", None, (0.4, 0.3, 1.5)); cyl(0.45, 0.05, WHITE, (0, 0, 0), pt, rot=(R(90), 0, 0), verts=16)
        K(pt, "location", f(0.2), (0.4, 0.3, 1.5)); K(pt, "location", f(0.4), (0.0, 0.5, 2.15))
        K(pt, "scale", f(0.4), (1, 1, 1)); K(pt, "scale", f(0.8), (0.0, 0.0, 0.0), "LINEAR")
        arms(D, f(0.2), r=(50, 0)); arms(D, f(0.4), r=(120, 0))
        for k, fr in enumerate(range(f(0.4), f(0.85), 3)): expr(D, fr, mouth="huge" if k % 2 else "flat")
        t0 = text("PLATE 6", 0.5, GOLD, (0, 0.0, 3.2)); appear_at(t0, f(0.02))
        cam_key(c, 1, (0.0, -2.6, 2.6), (0, 1.0, 2.2), lens=28); cam_key(c, N, (0.0, -2.1, 2.6), (0, 1.0, 2.3), lens=30)

    elif name in ("manager", "eatsign"):
        room()
        M = manager((1.3, 0.8, 0), -30)
        sg = empty("bigsign", None, (-1.6, 2.6, 0)); cyl(0.07, 2.2, (0.4, 0.4, 0.4), (0, 0, 1.1), sg)
        sgn = sign("ALL YOU\nCAN EAT", (0, 0, 2.6), size=(1.8, 0.1, 1.2), color=(0.55, 0.12, 0.1), tcol=GOLD, tsize=0.38, parent=sg)
        if name == "manager":
            D = dale((-0.3, 0.5, 0), 20)
            talk(M, f(0.02), f(0.3)); arms(M, f(0.05), r=(80, 0)); arms(M, f(0.35), r=(10, 10))
            arms(D, f(0.35), l=(85, 50)); talk(D, f(0.4), f(0.55))
            talk(M, f(0.75), f(0.9)); expr(M, f(0.72), eyes="wide")
            t1 = text("AGAINST\nTHE RULES", 0.36, WHITE, (0.9, 0.0, 3.7)); appear_at(t1, f(0.05)); hide_from(t1, f(0.35))
            t2 = text("WELL, SHIT", 0.5, RED, (0.6, 0.0, 3.8)); appear_at(t2, f(0.75))
            cam_key(c, 1, (0.0, -4.6, 2.8), (-0.2, 1.4, 2.2), lens=26); cam_key(c, N, (0.0, -4.0, 2.8), (-0.2, 1.4, 2.3), lens=27)
        else:
            D = dale((-1.6, 1.7, 0), 0)
            K(sg, "location", f(0.1), (-1.6, 2.6, 0)); K(sg, "location", f(0.25), (-1.6, 1.4, -0.6))
            K(sg, "scale", f(0.25), (1, 1, 1)); K(sg, "scale", f(0.55), (0, 0, 0), "LINEAR")
            for k, fr in enumerate(range(f(0.25), f(0.6), 3)): expr(D, fr, mouth="huge" if k % 2 else "flat")
            K(D["belly"], "scale", f(0.6), (0.95, 0.75, 0.85)); K(D["belly"], "scale", f(0.7), (1.25, 1.1, 1.1))
            expr(M, f(0.3), eyes="wide", mouth="open")
            t1 = text("*BURP*", 0.5, GREEN, (-1.0, 0.4, 3.6)); appear_at(t1, f(0.7))
            cam_key(c, 1, (-0.6, -4.2, 2.8), (-0.6, 1.4, 2.2), lens=26); cam_key(c, N, (-0.6, -3.7, 2.8), (-0.6, 1.4, 2.3), lens=27)

    elif name == "roll":
        reset((0.98, 0.8, 0.55)); outdoor(ground=(0.5, 0.65, 0.35))
        building((0, 8, 0))
        D = dale((0, 4.0, 0.8), 0)
        arms(D, 1, l=(40, 20), r=(40, 20))
        K(D["root"], "location", 1, (0, 4.0, 1.1), "LINEAR"); K(D["root"], "location", N, (0, -6.0, 1.1), "LINEAR")
        K(D["root"], "rotation_euler", 1, (R(90), 0, 0), "LINEAR"); K(D["root"], "rotation_euler", N, (R(90 - 720), 0, 0), "LINEAR")
        for i, x in enumerate((-1.2, 1.2)):
            P = person("busboy%d" % i, shirt=WHITE, pants=BLACK, hat=None, belly=False, mustache=bool(i), hair=(0.2, 0.15, 0.1))
            walk(P, 1, f(0.5), (x, 6.5, 0), (x * 1.2, 3.0, 0)); face(P, 180)
            arms(P, f(0.5), l=(80, 0), r=(80, 0))
        t1 = text("LIKE A GODDAMN\nBOWLING BALL", 0.42, RED, (0, -2.0, 4.4)); appear_at(t1, f(0.4))
        cam_key(c, 1, (5.0, -8.0, 3.6), (0, 1.5, 1.2), lens=26); cam_key(c, N, (4.0, -10.0, 3.6), (0, -3.5, 1.2), lens=26)

    elif name == "clouds":
        reset((0.55, 0.78, 0.98)); plane((60, 60), (0.28, 0.28, 0.3))
        for x in range(-12, 13, 3): box((0.12, 3.5, 0.01), WHITE, (x, 0, 0.02))
        D = dale((0, 0, 0.45), 0)
        D["root"].rotation_euler = (R(-90), 0, 0)
        expr(D, 1, eyes="wide")
        for k, fr in enumerate(range(1, N, 30)): expr(D, fr + 26, eyes="closed"); expr(D, fr + 29, eyes="wide")
        # sky dome of clouds far above, seen from Dale's POV in the second half
        for i, (x, y) in enumerate(((-6, 4), (5, 7), (0, 11), (-3, 15), (7, 14))):
            cl = cloud_roll((x, y, 22), s=2.2 + (i % 2) * 0.6)
        clk = text("4 HOURS", 0.6, WHITE, (1.6, 0.5, 1.6)); appear_at(clk, f(0.1)); hide_from(clk, f(0.5))
        t2 = text("DINNER ROLLS", 0.9, GOLD, (0, 3.6, 9.6), rot=(R(156), 0, 0)); appear_at(t2, f(0.68))
        cam_key(c, 1, (0.0, -3.0, 4.0), (0, 0.6, 0.4), lens=26, kind="LINEAR")
        cam_key(c, f(0.5) - 1, (0.0, -2.0, 5.2), (0, 0.6, 0.4), lens=26, kind="CONSTANT")
        cam_key(c, f(0.5), (0.0, 0.0, 1.3), (0, 9, 22), lens=20, kind="LINEAR")
        cam_key(c, N, (0.0, 0.0, 1.3), (0.5, 9, 22), lens=21)

    elif name == "doors":
        reset((0.98, 0.7, 0.45)); outdoor(ground=(0.5, 0.65, 0.35))
        building((0, 6, 0), doors_open_f=(f(0.5), f(0.62)))
        D = dale((0, 0.5, 0.45), 0); D["root"].rotation_euler = (R(-90), 0, 0)
        for k, fr in enumerate(range(f(0.05), f(0.4), 3)): K(D["belly"], "scale", fr, (1.1, 0.85, 1.0) if k % 2 else (0.95, 0.75, 0.85))
        t0 = text("GRRRRRRR", 0.6, (0.6, 0.35, 0.15), (0.0, -1.0, 2.8)); appear_at(t0, f(0.05)); hide_from(t0, f(0.45))
        t1 = text("LIKE THEY\nFUCKING KNEW", 0.48, RED, (0.0, 2.0, 6.6)); appear_at(t1, f(0.7))
        lt = empty("glow", None, (0, 5.8, 1.4)); box((3.2, 0.05, 2.6), (1.0, 0.9, 0.55), (0, 0, 0), lt); appear_at(lt, f(0.55), pop=False)
        cam_key(c, 1, (2.2, -4.0, 2.4), (0, 1.5, 1.0), lens=26); cam_key(c, f(0.45), (1.6, -4.5, 2.6), (0, 3, 1.5), lens=26)
        cam_key(c, N, (0.5, -6.5, 3.2), (0, 4, 2.6), lens=26)

    for a, k in pending: shake(c, *a, **k)
    return N


if __name__ == "__main__":
    import bpy
    k = int(sys.argv[1]); N = int(sys.argv[2]); out = sys.argv[3]
    build(SHOTS[k][1], N)
    from kit import render_frames
    render_frames(out, N)
