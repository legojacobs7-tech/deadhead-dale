"""Episode 68: Out of Hours (random pick 2026-12-26-A)."""
import sys, random, math
sys.path.insert(0, "/home/claude/deadhead-dale/studio")

S = [l for l in '''Dale's on Highway 287 outside Rawlins, Wyoming, eight miles from his own house, when his goddamn logbook clock hits zero.
The ELD on the dash is a little screen with a smug little face, and it says, that's it, cowboy, ten hours off, starting now, dumbass.
From the shoulder he can see his porch light, and his recliner is in the front window, waving at him like a lonely bastard.
Dale asks for personal conveyance, and the ELD says personal conveyance is for personal shit, not for missing your damn chair.
So the recliner gets up, walks out the front door in its slippers and starts hitchhiking down 287 toward the truck.
A moose in a pickup stops for it, then wants forty bucks gas money for eight miles, the cheap antlered prick.
Dale rolls forward one inch to meet them halfway, and the ELD screams like a car alarm and logs a violation, you sneaky fat bastard.
So Dale climbs into the sleeper to wait it out, and the back wall of the sleeper opens into a casino.
It's full of truckers who ran out of hours eight miles from home, some of them years ago, the poor dumb sons of bitches, and one guy's beard is caught in a slot machine.
The blackjack dealer is an ELD with little arms, and every card he flips just says OFF DUTY, the crooked little shithead.
Dale bets his whole goddamn load of garden hoses on red, and it comes up SLEEPER BERTH, which isn't even a fucking color.
He crawls back out into the cab broke, and the recliner and the moose are in the passenger seat eating his beef jerky, the freeloading assholes.
Ten hours later the sun comes up, and the recliner's asleep with the moose's head in its lap, which is cute as shit.
The ELD says morning, sunshine, you've got eleven hours of drive time, don't fuck it up.
Dale drives eight miles, pulls into his driveway, and dispatch calls: hot load in Rock Springs, right goddamn now.
The recliner climbs out at the porch, the moose keeps the seat, and Dale turns that rig right back around.
Eleven hours later he's headed home on 287 with his porch light in sight, and the little screen starts counting: three, two, one.'''.split("\n")]

SHOTS = list(enumerate(['zero', 'smug', 'porch', 'conveyance', 'hitch', 'moose', 'inch', 'sleeper', 'truckers', 'dealer',
                        'roulette', 'jerky', 'sunrise', 'morning', 'driveway', 'turnaround', 'countdown']))

SFX = {"zero": [(0.08, "westwind", 0.3), (0.8, "beep", 0.5)],
       "smug": [(0.35, "tinylaugh", 0.4), (0.85, "rimshot", 0.3)],
       "porch": [(0.05, "countcrickets", 0.0), (0.55, "squeak", 0.4), (0.75, "squeak", 0.3)],
       "conveyance": [(0.15, "typing", 0.3), (0.6, "buzz", 0.5)],
       "hitch": [(0.08, "slam", 0.5), (0.3, "reclinerwalk", 0.7), (0.6, "reclinerwalk", 0.5)],
       "moose": [(0.12, "hornsigh", 0.3), (0.35, "moosegrunt", 0.8), (0.7, "cha", 0.5)],
       "inch": [(0.12, "tirekick", 0.4), (0.3, "eldalarm", 0.9), (0.75, "siren", 0.3)],
       "sleeper": [(0.1, "steps", 0.4), (0.55, "clubopen", 0.5), (0.85, "casino", 0.5)],
       "truckers": [(0.02, "casino", 0.5), (0.72, "grind", 0.5)],
       "dealer": [(0.25, "carddeal", 0.7), (0.5, "carddeal", 0.6), (0.75, "carddeal", 0.5)],
       "roulette": [(0.2, "rattle", 0.4), (0.62, "gasp", 0.4), (0.85, "trombone", 0.4)],
       "jerky": [(0.25, "mintcrunch", 0.5), (0.5, "chomp", 0.6), (0.8, "moosegrunt", 0.4)],
       "sunrise": [(0.1, "crow", 0.3), (0.45, "snore", 0.5), (0.8, "kiss", 0.3)],
       "morning": [(0.15, "ding", 0.4), (0.82, "slide", 0.3)],
       "driveway": [(0.1, "hornsigh", 0.3), (0.5, "ring", 0.7)],
       "turnaround": [(0.12, "reclinerwalk", 0.5), (0.45, "moosegrunt", 0.4), (0.7, "truckstart", 0.5)],
       "countdown": [(0.1, "westwind", 0.3), (0.68, "beep", 0.4), (0.8, "beep", 0.4), (0.92, "beep", 0.5)]}
SFX = {k: [x for x in v if x[2] > 0] for k, v in SFX.items()}

INK = (0.08, 0.08, 0.1); GOLD = (0.95, 0.75, 0.15); RED = (0.85, 0.1, 0.08); YEL = (0.98, 0.82, 0.15); ORNG = (0.95, 0.5, 0.1)
NIGHT = (0.05, 0.07, 0.18); DAWN = (0.98, 0.62, 0.35); SKY = (0.35, 0.55, 0.85); GREEN = (0.25, 0.6, 0.3); LCD = (0.45, 0.85, 0.7)
RECL = (0.45, 0.25, 0.12); SLIP = (0.95, 0.6, 0.75); MOOSE = (0.38, 0.24, 0.12); ANTLER = (0.85, 0.75, 0.55); DASH = (0.18, 0.18, 0.2)
CAB = (0.7, 0.08, 0.06); GLASS = (0.45, 0.6, 0.75); FELT = (0.1, 0.45, 0.22); CASRED = (0.35, 0.04, 0.06); HOSE = (0.2, 0.7, 0.25)
LIGHT = (1.0, 0.85, 0.4); HOUSE = (0.75, 0.7, 0.55); ROOF = (0.35, 0.2, 0.15); PINK = (0.98, 0.55, 0.7); JERKY = (0.45, 0.18, 0.08)


def build(name, N):
    import bpy
    from kit import (reset, person, cam_key, arms, walk, expr, talk, face, hide_from, K, box, ball, cyl, cone, plane, text, empty,
                     R, WHITE, BLACK, SKIN, BROWN, MOUTH, sign, confetti, semi, highway, outdoor, trucker, shake, car)
    from common import tools
    h = tools(N); f = h.f; appear_at = h.appear_at; caps3 = h.caps3; mouth_go = h.mouth_go
    facebits = h.facebits; hop = h.hop; puff = h.puff; sparks = h.sparks; bubble = h.bubble; c = None

    # ------------------------------------------------------------ props
    def world(bg=NIGHT, exp=0.85):
        reset(bg); bpy.context.scene.view_settings.exposure = exp; highway()
        sign("WY 287", (-9, -30, 2.6), size=(1.6, 0.12, 1.0), color=WHITE, tcol=INK, tsize=0.45)
        if bg == NIGHT:
            rnd = random.Random(4)
            for k in range(40): ball((0.25, 0.25, 0.25), (1, 1, 0.9), (rnd.uniform(-80, 80), 90, rnd.uniform(8, 50)))

    def house(loc, rot=0, lit=True, recliner=False):
        g = empty("house", None, loc); g.rotation_euler = (0, 0, R(rot))
        box((8, 6, 4), HOUSE, (0, 0, 2), g); box((8.6, 6.6, 0.4), ROOF, (0, 0, 4.2), g); box((8.6, 3.4, 0.4), ROOF, (0, -1.6, 4.9), g, rot=(R(-30), 0, 0)); box((8.6, 3.4, 0.4), ROOF, (0, 1.6, 4.9), g, rot=(R(30), 0, 0))
        box((1.2, 0.1, 2.2), (0.4, 0.22, 0.1), (-2.2, -3.02, 1.1), g)
        box((2.6, 0.1, 1.6), LIGHT if lit else GLASS, (1.4, -3.02, 2.1), g); box((2.8, 0.12, 0.12), WHITE, (1.4, -3.05, 2.95), g); box((2.8, 0.12, 0.12), WHITE, (1.4, -3.05, 1.25), g)
        box((8, 2.5, 0.3), (0.55, 0.4, 0.3), (0, -4.2, 0.15), g)
        pl = ball((0.35, 0.35, 0.35), (1, 0.95, 0.6), (-3.0, -3.1, 2.6), g)
        box((1.6, 14, 0.02), (0.5, 0.5, 0.52), (-2.2, -11, 0.02), g)
        r = None
        if recliner: r = chair((1.4, -3.4, 0.95), g, 180, s=0.7)
        return g, r

    def chair(loc, parent=None, rot=0, s=1.0, legs=False, face_on=True, sleepy=False):
        """Recliner facing -y. Returns dict(root, arm, mouth, legs)."""
        g = empty("recl", parent, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s,) * 3
        box((1.5, 1.3, 0.7), RECL, (0, 0, 0.35), g); box((1.4, 0.4, 1.5), RECL, (0, 0.5, 1.2), g)
        box((1.2, 0.25, 0.55), (0.55, 0.32, 0.16), (0, -0.75, 0.25), g)
        lst = []
        for x in (-0.75, 0.75):
            a = empty("arm", g, (x, 0.0, 0.8)); box((0.28, 1.2, 0.3), RECL, (0, 0, 0), a); lst.append(a)
        m = None
        if face_on:
            eyes = "closed" if sleepy else None
            m = facebits(g, (0, 0.28, 1.45), s=0.9)
            if sleepy: box((0.5, 0.06, 0.05), BLACK, (0, 0.27, 1.45), g)
        lg = []
        if legs:
            for x in (-0.45, 0.45):
                l = empty("cleg", g, (x, -0.2, 0.05)); box((0.12, 0.12, 0.5), (0.25, 0.15, 0.08), (0, 0, -0.2), l); box((0.32, 0.5, 0.18), SLIP, (0, -0.1, -0.45), l); ball((0.18, 0.18, 0.18), WHITE, (0, -0.32, -0.38), l); lg.append(l)
            g.location = (loc[0], loc[1], loc[2] + 0.5 * s)
        return dict(root=g, arms=lst, mouth=m, legs=lg)

    def chair_walk(C, f0, f1, a, b, rate=5):
        K(C["root"], "location", f0, a, "LINEAR"); K(C["root"], "location", f1, b, "LINEAR")
        for j, fr in enumerate(range(f0, f1, rate)):
            sw = 30 if j % 2 else -30
            if C["legs"]: K(C["legs"][0], "rotation_euler", fr, (R(sw), 0, 0)); K(C["legs"][1], "rotation_euler", fr, (R(-sw), 0, 0))
            K(C["root"], "rotation_euler", fr, (0, R(5 if j % 2 else -5), C["root"].rotation_euler[2]))

    def wave(arm, f0, f1, rate=6, up=True):
        for j, fr in enumerate(range(f0, f1, rate)): K(arm, "rotation_euler", fr, (R(-60 if j % 2 else -100), 0, 0) if up else (R(30 if j % 2 else -10), 0, 0))

    def moose(loc, parent=None, rot=0, s=1.0, body=True):
        g = empty("moose", parent, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s,) * 3
        if body:
            ball((1.2, 2.2, 1.3), MOOSE, (0, 0.4, 1.9), g)
            for x in (-0.4, 0.4):
                for y in (-0.4, 1.2): cyl(0.13, 1.5, MOOSE, (x, y, 0.75), g, verts=6)
        nk = empty("mneck", g, (0, -0.6, 2.3)); box((0.5, 0.6, 0.9), MOOSE, (0, 0, 0.2), nk)
        hd = empty("mhead", nk, (0, -0.3, 0.7)); box((0.55, 1.1, 0.55), MOOSE, (0, -0.35, 0), hd); box((0.6, 0.45, 0.45), (0.3, 0.18, 0.09), (0, -0.85, -0.08), hd)
        for x in (-0.15, 0.15): box((0.09, 0.05, 0.1), BLACK, (x, -0.55, 0.2), hd)
        box((0.15, 0.1, 0.35), (0.3, 0.18, 0.09), (0, -0.4, -0.38), hd)
        for x in (-1, 1):
            box((0.9, 0.5, 0.08), ANTLER, (x * 0.7, 0.05, 0.45), hd, rot=(0, R(x * 25), 0))
            for k in range(3): box((0.08, 0.08, 0.3), ANTLER, (x * (0.45 + k * 0.25), 0.05, 0.68 + k * 0.07), hd, rot=(0, R(x * 25), 0))
        jaw = empty("mjaw", hd, (0, -0.85, -0.3)); box((0.45, 0.4, 0.12), (0.25, 0.14, 0.07), (0, 0, 0), jaw)
        return dict(root=g, neck=nk, head=hd, jaw=jaw)

    def chew(M, f0, f1, rate=4):
        for j, fr in enumerate(range(f0, f1, rate)): K(M["jaw"], "rotation_euler", fr, (R(-18 if j % 2 else 0), 0, 0), "CONSTANT")

    def pickup(loc, rot=0, col=(0.2, 0.35, 0.6)):
        g = empty("pick", None, loc); g.rotation_euler = (0, 0, R(rot))
        box((2.2, 5.0, 0.9), col, (0, 0, 0.9), g); box((2.0, 1.8, 1.0), col, (0, -0.4, 1.85), g); box((1.9, 0.06, 0.8), GLASS, (0, -1.32, 1.9), g)
        for x in (-1.0, 1.0):
            for y in (-1.6, 1.6): cyl(0.45, 0.3, BLACK, (x, y, 0.45), g, rot=(0, R(90), 0), verts=10)
        for x in (-0.6, 0.6): box((0.4, 0.06, 0.2), (1, 0.95, 0.6), (x, -2.52, 1.05), g)
        return g

    def eld(loc, parent=None, s=1.0, brow="angry", little_arms=False, readouts=(), rot=0):
        g = empty("eld", parent, loc); g.scale = (s,) * 3; g.rotation_euler = (0, 0, R(rot))
        box((0.8, 0.14, 0.6), DASH, (0, 0, 0), g); scr = box((0.68, 0.16, 0.48), LCD, (0, -0.01, 0), g)
        alarm = box((0.69, 0.17, 0.49), RED, (0, -0.012, 0), g); alarm.scale = (0, 0, 0)
        m = facebits(g, (0, -0.1, 0.06), s=0.55, brow=brow, mouth_w=0.3)
        ro = []
        for i, lab in enumerate(readouts):
            t = text(lab, 0.12, INK, (0, -0.1, -0.17), g, extrude=0.005); ro.append(t)
        al = []
        if little_arms:
            for x in (-1, 1):
                a = empty("earm", g, (x * 0.42, 0, -0.05)); cyl(0.04, 0.5, (0.6, 0.6, 0.62), (x * 0.12, -0.1, -0.2), a, rot=(0, R(x * 30), 0), verts=6); ball((0.12, 0.12, 0.12), WHITE, (x * 0.25, -0.15, -0.42), a); al.append(a)
        return dict(root=g, scr=scr, alarm=alarm, mouth=m, ro=ro, arms=al)

    def flash(E, f0, f1, rate=4):
        for j, fr in enumerate(range(f0, f1, rate)): K(E["alarm"], "scale", fr, (1, 1, 1) if j % 2 == 0 else (0, 0, 0), "CONSTANT")
        K(E["alarm"], "scale", f1, (0, 0, 0), "CONSTANT")

    def seq(objs, times):
        for k, o in enumerate(objs):
            if k > 0 or times[0] > 1: K(o, "scale", 1, (0, 0, 0), "CONSTANT")
            K(o, "scale", times[k], (1, 1, 1), "CONSTANT")
            if k + 1 < len(objs): K(o, "scale", times[k + 1], (0, 0, 0), "CONSTANT")

    def cab(bg=NIGHT, exp=0.85, home_ahead=False):
        """Dale's cab at world y=-12, forward is +y. Returns (cb, D, eld dict maker anchor)."""
        world(bg, exp)
        if home_ahead: house((-6, 34, 0), 190)
        cb = empty("cabi", None, (0, -12, 0))
        box((3.2, 0.1, 0.4), DASH, (0, 1.2, 1.55), cb); box((3.2, 0.9, 0.8), DASH, (0, 1.0, 1.0), cb)
        for x in (-1.55, 1.55): box((0.12, 0.12, 1.4), CAB, (x, 1.25, 2.4), cb)
        box((3.2, 0.12, 0.25), CAB, (0, 1.25, 3.15), cb); box((3.3, 3.2, 0.1), CAB, (0, -0.3, 3.3), cb)
        box((0.12, 3.0, 2.6), CAB, (-1.62, -0.2, 1.9), cb); box((0.1, 1.6, 0.9), GLASS, (-1.6, -0.2, 2.3), cb)
        box((0.12, 3.0, 2.6), CAB, (1.62, -0.2, 1.9), cb); box((0.1, 1.6, 0.9), GLASS, (1.6, -0.2, 2.3), cb)
        box((3.2, 0.1, 2.6), (0.3, 0.3, 0.33), (0, -1.75, 1.9), cb); box((1.6, 0.12, 1.6), (0.15, 0.12, 0.2), (0, -1.72, 1.6), cb)
        sw = empty("wheel", cb, (-0.6, 0.65, 1.75)); sw.rotation_euler = (R(60), 0, 0); cyl(0.38, 0.06, INK, (0, 0, 0), sw, verts=14); box((0.6, 0.06, 0.06), INK, (0, 0, 0.0), sw)
        for x in (-0.6, 0.7): box((0.9, 0.9, 0.5), (0.45, 0.3, 0.2), (x, -0.35, 0.8), cb); box((0.9, 0.2, 1.2), (0.45, 0.3, 0.2), (x, -0.8, 1.6), cb)
        D = person("dale"); D["root"].parent = cb; D["root"].location = (-0.6, -0.35, 0.18); [K(l, "rotation_euler", 1, (R(-80), 0, 0)) for l in D["legs"]]
        D["root"].rotation_euler = (0, 0, R(180))
        return cb, D

    def hoses(loc, n=8, parent=None):
        g = empty("hoses", parent, loc)
        for k in range(n):
            x = (k % 3) * 0.55 - 0.55; y = (k // 3) * 0.3; z = (k // 3) * 0.08
            cyl(0.28, 0.12, HOSE, (x, y, 0.06 + z), g, verts=12); cyl(0.12, 0.13, (0.1, 0.35, 0.12), (x, y, 0.065 + z), g, verts=8)
        return g

    def slot(loc, rot=0, seed=0):
        g = empty("slot", None, loc); g.rotation_euler = (0, 0, R(rot)); rnd = random.Random(seed)
        box((1.1, 0.9, 2.2), rnd.choice([(0.8, 0.1, 0.1), (0.2, 0.3, 0.8), (0.75, 0.55, 0.1)]), (0, 0, 1.1), g)
        box((0.9, 0.1, 0.5), WHITE, (0, -0.46, 1.5), g)
        for k, s_ in enumerate(rnd.sample(["7", "$", "*", "7"], 3)): text(s_, 0.3, RED, (-0.28 + k * 0.28, -0.52, 1.4), g, extrude=0.01)
        box((0.6, 0.1, 0.2), YEL, (0, -0.46, 2.05), g)
        cyl(0.05, 0.6, (0.8, 0.8, 0.82), (0.62, 0, 1.6), g, verts=6); ball((0.18, 0.18, 0.18), RED, (0.62, 0, 1.95), g)
        return g

    def casino_room(exp=0.9):
        reset((0.12, 0.02, 0.04)); bpy.context.scene.view_settings.exposure = exp
        plane((60, 60), CASRED); rnd = random.Random(1)
        for k in range(60): box((0.5, 0.5, 0.01), (0.8, 0.6, 0.1), (rnd.uniform(-20, 20), rnd.uniform(-10, 30), 0.01), rot=(0, 0, R(45)))
        box((40, 0.4, 10), (0.25, 0.03, 0.05), (0, 14, 5))
        sg = sign("CASINO", (0, 13.6, 6.5), size=(6, 0.2, 1.4), color=(0.1, 0.02, 0.05), tcol=YEL, tsize=1.0)
        for k in range(12): ball((0.3, 0.3, 0.3), LIGHT, (-5.5 + k, 13.4, 7.4))
        sign("8 MILES FROM HOME CLUB", (-9, 13.6, 3.5), size=(6, 0.2, 0.8), color=(0.1, 0.1, 0.12), tcol=GOLD, tsize=0.35)

    def bearded(name_, loc, rot=0, seed=0, beard=0.9):
        P = trucker(name_, seed); P["root"].location = loc; face(P, rot)
        b = box((0.5, 0.15, beard), (0.85, 0.85, 0.85), (0, -0.42, 0.2 - beard / 2), P["neck"])
        return P, b

    # ------------------------------------------------------------ shots
    if name == "zero":
        cb, D = cab(home_ahead=False)
        sign("RAWLINS", (-9, 6, 3.0), size=(3.4, 0.15, 0.9), color=GREEN, tcol=WHITE, tsize=0.55)
        sign("HOME  8", (9, 14, 3.0), size=(3.0, 0.15, 0.9), color=GREEN, tcol=WHITE, tsize=0.55)
        E = eld((0.4, -10.95, 1.95), None, 0.7, rot=180, brow=None, readouts=["0:01", "0:00"])
        hz = f(0.72); seq(E["ro"], [1, hz]); flash(E, hz, hz + 16, 4)
        expr(D, hz + 2, eyes="wide")
        caps3("HIGHWAY 287\nRAWLINS, WY", "8 MILES FROM\nHIS OWN HOUSE", "HIS GODDAMN CLOCK\nHITS ZERO", (WHITE, YEL, RED), cuts=(0.3, 0.6))
        cam_key(c, 1, (0.5, -9.9, 2.6), (-0.3, -12.3, 2.0), lens=24); cam_key(c, N, (0.45, -10.0, 2.5), (-0.2, -12.0, 1.95), lens=26)

    elif name == "smug":
        cb, D = cab()
        E = eld((0.4, -10.95, 1.95), None, 0.7, rot=180, brow="angry", readouts=["OFF 10:00"]); mouth_go(E["mouth"], f(0.3), N, rate=4)
        bu = bubble("THAT'S IT, COWBOY.", (0.4, -11.0, 2.42), col=INK, w=0.9, h=0.22, ts=0.08, rot=180); appear_at(bu, f(0.35))
        caps3("THE ELD", "A SMUG\nLITTLE FACE", "STARTING NOW,\nDUMBASS", (LCD, WHITE, RED), cuts=(0.25, 0.55))
        cam_key(c, 1, (0.45, -10.0, 2.25), (0.4, -10.95, 2.05), lens=24); cam_key(c, N, (0.42, -10.1, 2.2), (0.4, -10.95, 2.05), lens=26)

    elif name == "porch":
        world(NIGHT, 0.85); Se = semi((7, -4, 0), 0)
        Hs, C = house((-10, 16, 0), 15, recliner=True)
        D = person("dale"); D["root"].location = (5.2, -6.2, 0); face(D, 150)
        wave(C["arms"][1], f(0.4), N, rate=5)
        caps3("FROM THE SHOULDER", "HIS PORCH LIGHT,\nHIS RECLINER", "WAVING LIKE A\nLONELY BASTARD", (WHITE, LIGHT, (0.6, 0.7, 1.0)), cuts=(0.25, 0.55))
        cam_key(c, 1, (8.0, -12, 3.2), (-6, 12, 2.0), lens=30); cam_key(c, f(0.45), (2.0, -2, 2.6), (-8.6, 12.2, 1.6), lens=40); cam_key(c, N, (0.5, 2, 2.4), (-8.9, 12.4, 1.6), lens=44)

    elif name == "conveyance":
        cb, D = cab(); talk(D, f(0.05), f(0.35))
        arms(D, f(0.1), l=(60, 20), r=(60, -20))
        E = eld((0.4, -10.95, 1.95), None, 0.7, rot=180, brow="angry"); mouth_go(E["mouth"], f(0.45), N, rate=4)
        b1 = bubble("PERSONAL CONVEYANCE?", (-0.5, -11.6, 2.9), col=INK, w=1.3, h=0.3, ts=0.1, rot=180); appear_at(b1, f(0.06)); hide_from(b1, f(0.4))
        b2 = bubble("NO.", (0.4, -11.0, 2.42), col=RED, w=0.5, h=0.22, ts=0.12, rot=180); appear_at(b2, f(0.5))
        caps3("PERSONAL\nCONVEYANCE?", "IS FOR\nPERSONAL SHIT", "NOT FOR MISSING\nYOUR DAMN CHAIR", (WHITE, LCD, RED), cuts=(0.35, 0.65))
        cam_key(c, 1, (0.5, -9.9, 2.6), (-0.3, -12.3, 2.0), lens=24); cam_key(c, N, (0.45, -10.0, 2.5), (-0.2, -12.0, 1.95), lens=26)

    elif name == "hitch":
        world(NIGHT, 0.85); Hs, _ = house((-10, 6, 0), 90)
        C = chair((0, 0, 0), None, 0, s=0.8, legs=True); C["root"].rotation_euler = (0, 0, R(90))
        a = (-6.5, 8.2, 0.4); b = (-3.4, 0, 0.4); g = (-4.2, -8, 0.4)
        out = f(0.12); appear_at(C["root"], out); chair_walk(C, out, f(0.6), a, b); K(C["root"], "rotation_euler", f(0.62), (0, 0, R(0))); chair_walk(C, f(0.62), N, b, g)
        K(C["arms"][1], "rotation_euler", f(0.7), (R(-90), 0, R(-30)))
        th = text("287", 0.6, WHITE, (-5.8, -9, 0.05), rot=(0, 0, R(90)), extrude=0.01)
        caps3("THE RECLINER\nGETS UP", "OUT THE DOOR\nIN ITS SLIPPERS", "HITCHHIKING\nDOWN 287", (LIGHT, PINK, WHITE), cuts=(0.3, 0.62))
        cam_key(c, 1, (0.0, -2, 2.6), (-6, 6, 1.4), lens=30); cam_key(c, f(0.6), (0.5, -5, 2.2), (-3.6, 0, 1.2), lens=30); cam_key(c, N, (0.0, -14, 2.0), (-4.2, -7.5, 1.1), lens=30)

    elif name == "moose":
        world(NIGHT, 0.85)
        C = chair((-8.2, -4, 0), None, 180, s=0.8, legs=True); K(C["arms"][1], "rotation_euler", 1, (R(-90), 0, R(-30)))
        P = pickup((-4.5, 30, 0), 180); K(P, "location", 1, (-4.5, 30, 0)); K(P, "location", f(0.25), (-4.5, -3, 0))
        M = moose((0, -0.4, 0.2), P, 0, 0.9, body=False); K(M["neck"], "rotation_euler", f(0.3), (0, 0, R(-70)))
        chew(M, f(0.3), f(0.5), 4)
        bu = bubble("$40 GAS MONEY", (-7.0, -2.0, 3.6), col=GREEN, w=2.0, h=0.55, ts=0.28); appear_at(bu, f(0.55))
        caps3("A MOOSE\nIN A PICKUP", "FORTY BUCKS\nFOR EIGHT MILES", "THE CHEAP\nANTLERED PRICK", (ANTLER, GREEN, RED), cuts=(0.3, 0.62))
        cam_key(c, 1, (-1.0, -13, 3.2), (-6, -2, 2.2), lens=28); cam_key(c, N, (-2.2, -10.0, 3.0), (-6.0, -3.0, 2.4), lens=30)

    elif name == "inch":
        world(NIGHT, 0.85); Se = semi((4, 0, 0), 0)
        mv = f(0.12); K(Se, "location", mv, (4, 0, 0)); K(Se, "location", mv + 6, (4, -0.15, 0))
        ar = text("1 INCH", 0.5, YEL, (5.8, -3.6, 2.6), extrude=0.02); appear_at(ar, mv + 4); hide_from(ar, f(0.3))
        E = eld((0, -1.0, 2.6), None, 1.6, brow="angry", readouts=["VIOLATION"]); appear_at(E["root"], f(0.28)); flash(E, f(0.3), N, 4); mouth_go(E["mouth"], f(0.3), N, rate=3)
        for k in range(4):
            w = text("WEE-OO", 0.35, RED, (-1.8 + (k % 2) * 3.6, -1.2, 3.6 - k * 0.5), extrude=0.02); appear_at(w, f(0.32) + k * 5)
        caps3("ROLLS FORWARD\nONE INCH", "IT SCREAMS,\nLOGS A VIOLATION", "YOU SNEAKY\nFAT BASTARD", (YEL, RED, WHITE), cuts=(0.28, 0.62))
        cam_key(c, 1, (9, -14, 3.0), (4, -3, 1.6), lens=28); cam_key(c, f(0.27), (9, -14, 3.0), (4, -3, 1.6), lens=28)
        cam_key(c, f(0.28), (0.5, -6.0, 2.9), (0, -1.0, 2.7), lens=30, kind="CONSTANT"); cam_key(c, N, (0.4, -5.4, 2.85), (0, -1.0, 2.7), lens=30)

    elif name == "sleeper":
        reset((0.12, 0.02, 0.04)); bpy.context.scene.view_settings.exposure = 0.9
        plane((30, 30), (0.3, 0.28, 0.3)); box((3.4, 2.2, 0.6), (0.3, 0.35, 0.6), (0, 0.6, 0.3)); box((3.2, 1.9, 0.25), (0.7, 0.75, 0.9), (0, 0.6, 0.7)); ball((0.9, 0.5, 0.3), WHITE, (-1.1, 0.8, 0.95))
        for x in (-1.8, 1.8): box((0.15, 3.6, 3.0), (0.5, 0.45, 0.4), (x, 0, 1.5))
        box((3.6, 3.6, 0.1), (0.5, 0.45, 0.4), (0, 0, 3.0))
        dl = empty("dl", None, (-1.7, 1.75, 0)); box((1.7, 0.1, 3.0), (0.5, 0.45, 0.4), (0.85, 0, 1.5), dl)
        dr = empty("dr", None, (1.7, 1.75, 0)); box((1.7, 0.1, 3.0), (0.5, 0.45, 0.4), (-0.85, 0, 1.5), dr)
        box((8, 0.1, 6), (0.95, 0.75, 0.25), (0, 6, 2)); sign("CASINO", (0, 5.8, 2.4), size=(3.4, 0.2, 1.0), color=(0.3, 0.02, 0.05), tcol=YEL, tsize=0.7)
        for k in range(8): ball((0.25, 0.25, 0.25), WHITE, (-2.8 + k * 0.8, 5.8, 3.3))
        sl = slot((-2.4, 4.4, 0), 0, 2); sl2 = slot((2.4, 4.4, 0), 0, 3)
        D = person("dale"); D["root"].location = (0, -3.0, 0); walk(D, 1, f(0.35), (0, -3.0, 0), (0, -0.2, 0.6), step=6); face(D, 0)
        op = f(0.55); K(dl, "rotation_euler", op, (0, 0, 0)); K(dl, "rotation_euler", op + 10, (0, 0, R(-100))); K(dr, "rotation_euler", op, (0, 0, 0)); K(dr, "rotation_euler", op + 10, (0, 0, R(100)))
        expr(D, op + 6, eyes="wide", mouth="open")
        caps3("INTO THE SLEEPER\nTO WAIT IT OUT", "THE BACK WALL\nOPENS", "INTO A CASINO", (WHITE, YEL, GOLD), cuts=(0.35, 0.68))
        cam_key(c, 1, (0.8, -5.4, 2.8), (0, 1.0, 1.4), lens=24); cam_key(c, N, (0.4, -4.2, 2.4), (0, 3, 1.8), lens=26)

    elif name == "truckers":
        casino_room()
        for k in range(5):
            x = -6 + k * 3; slot((x, 4, 0), 0, k)
            if k != 2: P, b = bearded("t%d" % k, (x - 0.1, 2.9, 0), 0, k + 3, beard=0.5 + k * 0.25)
        P, b = bearded("stuck", (0.4, 2.5, 0), 0, 11, beard=1.2)
        b.dimensions = (0.5, 1.8, 0.2); b.location = (0, 0.3, 0.05)
        for j, fr in enumerate(range(f(0.6), N, 3)): K(P["root"], "location", fr, (0.4, 2.5 + (0.25 if j % 2 else 0), 0)); arms(P, fr, l=(90 + (20 if j % 2 else 0), 20), r=(90, -20))
        tg = sign("SINCE 1998", (-3.4, 2.0, 3.6), size=(2.2, 0.1, 0.5), color=WHITE, tcol=INK, tsize=0.3); appear_at(tg, f(0.35))
        caps3("TRUCKERS WHO RAN\nOUT OF HOURS", "THE POOR DUMB\nSONS OF BITCHES", "BEARD CAUGHT IN\nA SLOT MACHINE", (WHITE, YEL, RED), cuts=(0.3, 0.6))
        cam_key(c, 1, (-2.0, -9, 3.6), (0, 3, 1.8), lens=26); cam_key(c, f(0.6), (0.0, -6, 3.0), (0.2, 3, 1.8), lens=28); cam_key(c, N, (1.6, -2.4, 2.6), (0.2, 3.2, 1.9), lens=30)

    elif name == "dealer":
        casino_room()
        box((4.2, 2.2, 1.0), FELT, (0, 0.6, 0.5)); box((4.4, 2.4, 0.1), (0.35, 0.2, 0.1), (0, 0.6, 1.0))
        E = eld((0, 1.9, 1.9), None, 1.8, brow="angry", little_arms=True); mouth_go(E["mouth"], f(0.6), N, rate=4)
        for k, t in enumerate([0.22, 0.47, 0.72]):
            a = f(t); cd = empty("card", None, (-1.0 + k * 1.0, 0.3, 1.07)); box((0.55, 0.8, 0.02), WHITE, (0, 0, 0), cd); text("OFF\nDUTY", 0.13, RED, (0, 0, 0.02), cd, rot=(0, 0, 0), extrude=0.005)
            K(cd, "scale", 1, (0, 0, 0), "CONSTANT"); K(cd, "scale", a, (1, 1, 1), "CONSTANT"); K(cd, "location", a, (0, 1.4, 1.3)); K(cd, "location", a + 6, (-1.0 + k * 1.0, 0.3, 1.07))
            K(cd, "rotation_euler", a, (0, R(180), 0)); K(cd, "rotation_euler", a + 6, (0, 0, 0))
            K(E["arms"][k % 2], "rotation_euler", a - 3, (0, 0, 0)); K(E["arms"][k % 2], "rotation_euler", a, (R(-50), 0, 0)); K(E["arms"][k % 2], "rotation_euler", a + 6, (0, 0, 0))
        D = person("dale"); D["root"].location = (0.0, -1.3, 0); face(D, 0); arms(D, 1, l=(70, 10), r=(70, -10))
        caps3("THE DEALER\nIS AN ELD", "EVERY CARD:\nOFF DUTY", "THE CROOKED\nLITTLE SHITHEAD", (LCD, WHITE, RED), cuts=(0.3, 0.6))
        cam_key(c, 1, (2.4, -3.6, 3.6), (0, 1.0, 1.6), lens=26); cam_key(c, N, (1.6, -2.8, 3.4), (0, 1.0, 1.5), lens=28)

    elif name == "roulette":
        casino_room()
        box((4.0, 3.4, 1.0), FELT, (0, 1.0, 0.5))
        wh = empty("wheel", None, (0, 1.6, 1.05)); cyl(1.4, 0.15, (0.35, 0.2, 0.1), (0, 0, 0), wh, verts=24)
        segs = [RED, BLACK] * 6
        for k, col in enumerate(segs):
            a = k * 2 * math.pi / 12; box((0.55, 0.35, 0.05), col, (math.cos(a) * 0.9, math.sin(a) * 0.9, 0.08), wh, rot=(0, 0, a))
        sb = box((0.55, 0.35, 0.051), (0.5, 0.75, 0.95), (math.cos(1.0 * math.pi / 12 * 0) * 0.0 - 0.9, 0, 0.081), wh);
        cyl(0.3, 0.2, GOLD, (0, 0, 0.12), wh, verts=10)
        sp = f(0.12); st = f(0.6)
        for k, fr in enumerate(range(sp, st, 3)): K(wh, "rotation_euler", fr, (0, 0, R(k * 47)), "LINEAR")
        K(wh, "rotation_euler", st, (0, 0, R(180)), "LINEAR")
        ptr = cone(0.15, 0.0, 0.4, YEL, (-1.55, 1.6, 1.3), rot=(0, R(90), 0), verts=4)
        H = hoses((1.2, -0.1, 1.0), 9); K(H, "location", 1, (1.2, -2.4, 1.0)); K(H, "location", f(0.1), (1.2, -0.1, 1.0))
        rd = text("RED", 0.3, RED, (1.2, -0.6, 1.02), rot=(0, 0, 0), extrude=0.01)
        bg = sign("SLEEPER\nBERTH", (0, 2.4, 3.3), size=(3.0, 0.12, 1.3), color=(0.5, 0.75, 0.95), tcol=INK, tsize=0.5); appear_at(bg, st + 2)
        D = person("dale"); D["root"].location = (-2.2, -0.6, 0); face(D, -30); expr(D, st + 4, eyes="wide", mouth="huge")
        caps3("A WHOLE GODDAMN\nLOAD OF HOSES", "ON RED", "NOT EVEN A\nFUCKING COLOR", (HOSE, RED, (0.5, 0.75, 0.95)), cuts=(0.3, 0.62))
        cam_key(c, 1, (0.6, -5.2, 5.0), (0, 0.9, 1.2), lens=26); cam_key(c, N, (0.4, -4.4, 4.6), (0, 1.0, 1.3), lens=28)

    elif name == "jerky":
        cb, D = cab()
        C = chair((0.7, -12.4, 0.75), None, 180, s=0.55, legs=False)
        M = moose((1.35, -12.6, 0.35), None, 160, 0.55, body=False); chew(M, f(0.2), N, 4)
        bag = empty("bag", None, (1.1, -11.5, 1.4)); box((0.35, 0.15, 0.5), (0.85, 0.65, 0.2), (0, 0, 0), bag); text("JERKY", 0.08, RED, (0, -0.08, 0.05), bag, extrude=0.005)
        for k in range(3): j = box((0.06, 0.25, 0.03), JERKY, (1.0 + k * 0.1, -11.6, 1.75), rot=(R(30), 0, R(k * 20))); hop(j, f(0.2) + k * 3, N, h=0.1, rate=8)
        D["root"].location = (-0.6, -2.2, 0.18); K(D["root"], "location", 1, (-0.6, -2.2, 0.6)); K(D["root"], "location", f(0.25), (-0.6, -0.35, 0.18))
        pk = text("$0", 0.25, GREEN, (-0.6, -10.9, 3.0), extrude=0.01); appear_at(pk, f(0.15))
        expr(D, f(0.6), eyes="wide")
        caps3("BACK IN THE CAB,\nBROKE", "EATING HIS\nBEEF JERKY", "THE FREELOADING\nASSHOLES", (WHITE, JERKY, RED), cuts=(0.3, 0.6))
        cam_key(c, 1, (0.0, -9.9, 2.6), (0.6, -12.3, 1.8), lens=24); cam_key(c, N, (0.1, -10.0, 2.5), (0.9, -12.3, 1.7), lens=26)

    elif name == "sunrise":
        cb, D = cab((0.75, 0.42, 0.25), 0.6)
        sun = ball((6, 6, 6), (1.0, 0.85, 0.3), (0, 80, -4)); K(sun, "location", 1, (0, 80, -4)); K(sun, "location", f(0.4), (0, 80, 8))
        C = chair((0.7, -12.4, 0.75), None, 180, s=0.55, face_on=True, sleepy=True)
        M = moose((0.75, -11.9, 0.0), None, 180, 0.45, body=False); K(M["neck"], "rotation_euler", 1, (R(-35), 0, 0))
        expr(D, 1, eyes="closed")
        for k in range(3): z = text("z", 0.25, WHITE, (0.4 + k * 0.2, -11.9, 2.3 + k * 0.3), extrude=0.01); appear_at(z, f(0.3) + k * 8)
        for k in range(3): ht = text("<3", 0.25, PINK, (1.2, -11.9, 2.0 + k * 0.35), extrude=0.02); appear_at(ht, f(0.75) + k * 5)
        caps3("TEN HOURS LATER", "MOOSE'S HEAD\nIN ITS LAP", "CUTE AS SHIT", (ORNG, ANTLER, PINK), cuts=(0.3, 0.68))
        cam_key(c, 1, (0.2, -9.9, 2.6), (0.3, -12.3, 1.8), lens=24); cam_key(c, N, (0.6, -10.1, 2.4), (0.7, -12.4, 1.5), lens=28)

    elif name == "morning":
        cb, D = cab((0.75, 0.42, 0.25), 0.6)
        E = eld((0.4, -10.95, 1.95), None, 0.7, rot=180, brow=None, readouts=["DRIVE 11:00"]); mouth_go(E["mouth"], f(0.1), N, rate=4)
        bu = bubble("MORNING, SUNSHINE", (0.4, -11.0, 2.42), col=ORNG, w=0.9, h=0.22, ts=0.08, rot=180); appear_at(bu, f(0.08))
        b2 = bubble("DON'T FUCK IT UP", (0.4, -11.0, 2.42), col=RED, w=0.9, h=0.22, ts=0.08, rot=180); appear_at(b2, f(0.7)); hide_from(bu, f(0.7))
        caps3("MORNING,\nSUNSHINE", "ELEVEN HOURS\nOF DRIVE TIME", "DON'T FUCK\nIT UP", (ORNG, LCD, RED), cuts=(0.3, 0.65))
        cam_key(c, 1, (0.45, -10.0, 2.25), (0.4, -10.95, 2.05), lens=24); cam_key(c, N, (0.42, -10.1, 2.2), (0.4, -10.95, 2.05), lens=26)

    elif name == "driveway":
        world(SKY, 0.6); Hs, _ = house((-14, 12, 0), 90, lit=False)
        Se = semi((-3.4, 30, 0), 180); K(Se, "location", 1, (-3.4, 30, 0)); K(Se, "location", f(0.35), (-3.4, 10, 0)); K(Se, "rotation_euler", f(0.3), (0, 0, R(180))); K(Se, "rotation_euler", f(0.45), (0, 0, R(110)))
        K(Se, "location", f(0.45), (-7.5, 10.6, 0))
        sg = sign("RAWLINS  8", (6, 22, 3.0), size=(3.4, 0.15, 0.9), color=GREEN, tcol=WHITE, tsize=0.5, rot=(0, 0, R(180)))
        for k in range(3): rg = text("RING", 0.5, YEL, (-2 + k * 0.8, 6, 5.0 + k * 0.6), extrude=0.02); appear_at(rg, f(0.5) + k * 4)
        bu = bubble("HOT LOAD,\nROCK SPRINGS,\nRIGHT NOW", (1.5, 6, 3.2), col=RED, w=2.8, h=1.3, ts=0.32); appear_at(bu, f(0.62))
        caps3("DRIVES EIGHT MILES,\nINTO HIS DRIVEWAY", "DISPATCH CALLS:\nHOT LOAD", "RIGHT\nGODDAMN NOW", (WHITE, YEL, RED), cuts=(0.4, 0.68))
        cam_key(c, 1, (8, -6, 5.0), (-4, 14, 1.8), lens=26); cam_key(c, N, (6, -2, 4.4), (-6, 11, 2.0), lens=28)

    elif name == "turnaround":
        world(SKY, 0.6); Hs, _ = house((-14, 12, 0), 90, lit=False)
        Se = semi((-7.5, 10.6, 0), 110)
        C = chair((-6.0, 8.6, 0), None, 90, s=0.7, legs=True); chair_walk(C, 1, f(0.3), (-6.0, 8.6, 0.35), (-10.5, 9.0, 0.35)); wave(C["arms"][0], f(0.3), f(0.55), 5)
        M = moose((-6.2, 9.4, 1.6), None, 110, 0.6, body=False)
        tu = f(0.6)
        K(Se, "location", tu, (-7.5, 10.6, 0)); K(Se, "rotation_euler", tu, (0, 0, R(110))); K(Se, "location", N, (-1.5, 4, 0)); K(Se, "rotation_euler", N, (0, 0, R(0)))
        K(M["root"], "location", tu, (-6.2, 9.4, 1.6)); K(M["root"], "location", N, (-1.0, 2.2, 1.6)); K(M["root"], "rotation_euler", tu, (0, 0, R(110))); K(M["root"], "rotation_euler", N, (0, 0, R(0)))
        puff((-7, 13, 4.6), tu, n=8, col=(0.3, 0.3, 0.32), size=0.7, gap=4, life=24)
        caps3("THE RECLINER\nGETS OUT", "THE MOOSE\nKEEPS THE SEAT", "RIGHT BACK\nAROUND", (LIGHT, ANTLER, WHITE), cuts=(0.3, 0.6))
        cam_key(c, 1, (2, -6, 4.0), (-8, 10, 1.8), lens=28); cam_key(c, N, (6, -10, 4.4), (-3, 6, 2.0), lens=26)

    elif name == "countdown":
        cb, D = cab(NIGHT, 0.85, home_ahead=True)
        E = eld((0.4, -10.95, 1.95), None, 0.7, rot=180, brow="angry", readouts=["0:04", "0:03", "0:02", "0:01"])
        seq(E["ro"], [1, f(0.66), f(0.78), f(0.9)])
        caps3("ELEVEN HOURS\nLATER", "PORCH LIGHT\nIN SIGHT", "THREE, TWO,\nONE...", (WHITE, LIGHT, RED), cuts=(0.3, 0.62))
        cam_key(c, 1, (0.3, -13.3, 2.8), (-2.5, 20, 1.8), lens=26); cam_key(c, f(0.6), (0.3, -13.0, 2.75), (-2.0, 20, 1.8), lens=28)
        cam_key(c, f(0.62), (0.45, -10.0, 2.25), (0.4, -10.95, 2.05), lens=24, kind="CONSTANT"); cam_key(c, N, (0.42, -10.1, 2.2), (0.4, -10.95, 2.05), lens=26)

    h.finalize_caps()
    bpy.context.scene.frame_set(1)
    return N


if __name__ == "__main__":
    k = int(sys.argv[1]); N = int(sys.argv[2]); out = sys.argv[3]
    build(SHOTS[k][1], N)
    from kit import render_frames
    render_frames(out, N)
