"""Episode 51: Pre-Trip (random pick 2026-12-13-B)."""
import sys, random, math
sys.path.insert(0, "/home/claude/deadhead-dale/studio")

S = [l for l in '''Dale's doing his pre-trip inspection in a truck-stop lot outside Lubbock, flashlight in one hand, gas-station coffee in the other.
He kicks the left front tire, and the tire says, kick me one more time and I'll blow on the next goddamn bridge, you big plaid bully.
Headlights: the left one's on, and the right one's wearing little sunglasses and says it's off today, the lazy bastard.
Under the trailer there's a big orange cat on a tiny mattress, and it hisses, get your own damn spot, before the air brakes can.
The chrome lady on the mudflap stands up, stretches, and says she's been sitting like that for eleven years and her back is fucked.
She quits on the spot and walks off across the lot to start a new life as a hood ornament, the ungrateful bitch.
The wipers are slow dancing on the windshield to no music, and they say, one minute, Dale, Jesus Christ, this is our song.
Inside the fifth wheel something's ringing like a phone, and when Dale answers, it's his ex-wife asking for the crockpot back, for shit's sake.
Then he pops the hood, and there's no engine. There's a tiny diner, with a tiny waitress pouring coffee for a row of pistons at the counter.
The whole diner goes quiet and stares at him, and the alternator, who's the fry cook, says, we're closed, you big nosy asshole.
Dale orders anyway and gets a pancake the size of a quarter, and it's the best goddamn pancake in Texas.
Back at the clipboard, the checklist is filling itself out, and next to brakes it just wrote, eh.
He tests the horn, and it doesn't honk, it just sighs, like it's tired of everybody's shit.
The left front tire is crying now, and the other seventeen tires are all mad at Dale on its behalf, the whole damn family.
So he apologizes to every tire, one at a time, on his knees in a puddle of God-knows-what, for an hour and a half.
The mudflap lady walks back, says being a hood ornament is cold as shit, and sits back down in her pose without a word.
The trucker in the next spot has watched the whole thing and says, buddy, I just kick the tires and go, what the hell is wrong with you.
Dale climbs in, turns the key, the dash lights up CHECK ENGINE, and the whole diner under the hood laughs at him.
So he sighs, pours a fresh coffee, grabs the flashlight and climbs back down out of the cab.'''.split("\n")]

SHOTS = list(enumerate(['pretrip', 'kick', 'lights', 'cat', 'lady', 'quits', 'wipers', 'fifth', 'hood', 'closed', 'pancake', 'clip',
                        'horn', 'crying', 'sorry', 'back', 'neighbor', 'check', 'again']))

SFX = {"pretrip": [(0.02, "steps", 0.5), (0.55, "dieselsnore", 0.4)],
       "kick": [(0.13, "tirekick", 1.0), (0.4, "growl", 0.5)],
       "lights": [(0.05, "ding", 0.3), (0.35, "bulbpop", 0.5), (0.8, "snore", 0.4)],
       "cat": [(0.1, "squeak", 0.3), (0.42, "cathiss", 1.0)],
       "lady": [(0.2, "kneepop", 0.9), (0.45, "kneepop", 0.7), (0.8, "gasp", 0.3)],
       "quits": [(0.03, "hooves", 0.3), (0.5, "whoosh", 0.3), (0.6, "tada", 0.5)],
       "wipers": [(0.02, "wiperwaltz", 1.0), (0.72, "scratch", 0.4)],
       "fifth": [(0.02, "ring", 0.8), (0.2, "ring", 0.8), (0.6, "buzz", 0.4), (0.8, "trombone", 0.3)],
       "hood": [(0.05, "tinydiner", 1.0), (0.7, "gurgle", 0.5)],
       "closed": [(0.02, "scratch", 0.7), (0.3, "westwind", 0.4), (0.6, "spatclang", 0.5)],
       "pancake": [(0.1, "cha", 0.4), (0.5, "chomp", 0.7), (0.66, "choir", 0.6)],
       "clip": [(0.1, "marker", 0.9), (0.6, "marker", 0.7), (0.88, "rimshot", 0.4)],
       "horn": [(0.03, "slam", 0.35), (0.28, "hornsigh", 1.0)],
       "crying": [(0.02, "sob", 0.7), (0.5, "growl", 0.7)],
       "sorry": [(0.04, "splat", 0.6), (0.35, "squeak", 0.3), (0.72, "clockchime", 0.7)],
       "back": [(0.02, "snowsteps", 0.5), (0.3, "icecrack", 0.4), (0.85, "kneepop", 0.5)],
       "neighbor": [(0.05, "burp", 0.5), (0.42, "tirekick", 0.7), (0.8, "laugh", 0.35)],
       "check": [(0.05, "slam", 0.4), (0.3, "grind", 0.4), (0.42, "smokebeep", 0.35), (0.66, "tinylaugh", 1.0)],
       "again": [(0.02, "hornsigh", 0.4), (0.3, "gurgle", 0.6), (0.65, "steps", 0.5)]}

INK = (0.08, 0.08, 0.1); GOLD = (0.95, 0.75, 0.15); RED = (0.85, 0.12, 0.1); YEL = (0.98, 0.8, 0.1); BEAM = (1.0, 0.95, 0.6)
GREEN = (0.15, 0.55, 0.3); LBLUE = (0.5, 0.75, 1.0); DAWN = (0.11, 0.1, 0.24); ASPH = (0.24, 0.24, 0.27); GRAY = (0.45, 0.45, 0.48); LGRAY = (0.75, 0.75, 0.77)
METAL = (0.7, 0.72, 0.75); CHROME = (0.82, 0.86, 0.92); CHROMD = (0.6, 0.65, 0.74); ORANGE = (0.95, 0.5, 0.1); TRED = (0.8, 0.07, 0.05); TEAL = (0.2, 0.65, 0.65); PINK = (0.98, 0.6, 0.7); WOOD = (0.55, 0.36, 0.2)
TIRE = (0.1, 0.1, 0.12); GLASS = (0.45, 0.7, 0.85); COFFEE = (0.35, 0.2, 0.1)


def build(name, N):
    import bpy
    from common import tools
    from kit import (reset, person, cam_key, arms, walk, expr, talk, face, hide_from, K, box, ball, cyl, cone, plane, text, empty, mat,
                     R, WHITE, BLACK, SKIN, BROWN, MOUTH, PLAID, sign, semi, trucker)
    h = tools(N); f = h.f; appear_at = h.appear_at; caps3 = h.caps3; cut = h.cut; mouth_go = h.mouth_go; bubble = h.bubble
    facebits = h.facebits; drips = h.drips; hop = h.hop; puff = h.puff; sparks = h.sparks; c = None

    # ------------------------------------------------------------ set
    def lot(sky=DAWN, store=True, trucks=(), sy=26):
        reset(sky); bpy.context.scene.view_settings.exposure = 0.8
        plane((300, 300), ASPH)
        for x in range(-40, 41, 5): box((0.15, 9, 0.01), WHITE, (x + 2.5, 6, 0.02))
        rnd = random.Random(3)
        for k in range(45): box((0.3, 0.3, 0.3), (1, 1, 0.9), (rnd.uniform(-70, 70), 110, rnd.uniform(30, 80)))
        for k in range(4): box((240, 1, 5), [(0.95, 0.5, 0.3), (0.85, 0.4, 0.35), (0.65, 0.32, 0.4), (0.42, 0.26, 0.42)][k], (0, 112 - k * 0.1, 2.5 + k * 5))
        if store:
            g = empty("store", None, (2, sy, 0)); box((20, 6, 4.5), (0.85, 0.8, 0.68), (0, 3, 2.25), g); box((20.5, 6.5, 0.5), RED, (0, 3, 4.7), g)
            for x in (-7, -2.5, 2.5, 7): box((3.2, 0.1, 2.0), (1.0, 0.92, 0.6), (x, -0.05, 1.8), g)
            box((9, 0.3, 1.6), RED, (0, -0.1, 6.0), g); text("TRUCK STOP", 1.1, WHITE, (0, -0.3, 6.0), g)
        for x, y, col in trucks: semi((x, y, 0), 0, label="", cab=col)

    def face3(parent, loc, rz=0, s=1.0, **kw):
        g = empty("fh", parent, loc); g.rotation_euler = (0, 0, R(rz)); return facebits(g, (0, 0, 0), s=s, **kw), g

    def side(loc=(0, 0, 0), brow=None, faces=True, label="DALE FREIGHT"):
        """Truck seen from its left side: nose to -x. Wheels (x along world): -2.2, 0.8, 2.1 tractor, 12.1, 13.4 trailer."""
        T = semi(loc, -90, label=label)
        cyl(0.55, 0.45, TIRE, (1.15, 2.1, 0.55), T, rot=(0, R(90), 0), verts=12); cyl(0.25, 0.47, METAL, (1.15, 2.1, 0.55), T, rot=(0, R(90), 0))
        box((0.06, 0.9, 2.0), (0.65, 0.05, 0.04), (1.22, -0.45, 2.0), T); box((0.06, 0.75, 0.8), GLASS, (1.24, -0.45, 2.65), T); box((0.08, 0.2, 0.06), METAL, (1.26, -0.12, 1.9), T)
        ms = []
        if faces:
            for i, y in enumerate((-2.2, 0.8, 2.1)):
                cyl(0.42, 0.03, LGRAY, (1.4, y, 0.55), T, rot=(0, R(90), 0), verts=14)
                m, g = face3(T, (1.43, y, 0.62), 90, s=1.05, brow=(brow if i == 0 else "angry") if brow else None); ms.append((m, g))
        return T, ms

    def bigtire(loc, s=1.0, brow="angry", rot=0):
        """Stand-alone tire with a face, facing -y."""
        g = empty("tire", None, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s, s, s)
        cyl(0.75, 0.5, TIRE, (0, 0, 0.75), g, rot=(R(90), 0, 0), verts=16); cyl(0.52, 0.06, LGRAY, (0, -0.25, 0.75), g, rot=(R(90), 0, 0), verts=16)
        for k in range(8): a = k * 0.785; cyl(0.035, 0.05, METAL, (0.44 * math.cos(a), -0.29, 0.75 + 0.44 * math.sin(a)), g, rot=(R(90), 0, 0), verts=6)
        m = facebits(g, (0, -0.3, 0.84), s=1.25, brow=brow)
        return dict(root=g, mouth=m)

    # ------------------------------------------------------------ characters & hand props
    def flashlight(P, side=0, beam=True):
        g = empty("fl", P["hands"][side], (0, -0.05, 0.0)); g.rotation_euler = (0, 0, 0)
        cyl(0.07, 0.42, YEL, (0, 0, -0.12), g, verts=8); cyl(0.12, 0.14, INK, (0, 0, -0.38), g, verts=8); cyl(0.1, 0.03, BEAM, (0, 0, -0.46), g, verts=8); return g

    def coffee(P, side=1):
        g = empty("cf", P["hands"][side], (0, -0.12, 0.0)); g.rotation_euler = (0, 0, 0)
        cone(0.1, 0.14, 0.32, WHITE, (0, 0, 0.02), g, verts=10); cyl(0.12, 0.1, ORANGE, (0, 0, 0.02), g, verts=10); cyl(0.145, 0.04, COFFEE, (0, 0, 0.19), g, verts=10); return g

    def level(P, side, g, f_=1):
        """Keep a held cup upright when the arm is raised to 70 deg."""
        g.rotation_euler = (R(70), 0, 0); g.location = (0, -0.05, -0.12)

    def dale(loc=(0, 0, 0), rot=0, gear=True, **kw):
        D = person("dale", **kw); D["root"].location = loc; face(D, rot)
        if gear:
            flashlight(D, 0); cf = coffee(D, 1); level(D, 1, cf); arms(D, 1, l=(75, 5), r=(70, 5))
        return D

    def kneel(P, z=-0.42):
        P["hips"].location = (0, 0, 0.92 + z)
        for lp in P["legs"]: lp.rotation_euler = (R(-88), 0, 0)

    def lady(parent, loc, s=0.5, rot=0):
        """Original chrome character: all chrome, big wavy hair, jumpsuit."""
        L = person("lady", shirt=CHROME, pants=CHROMD, skin=CHROME, hat=None, belly=False, mustache=False, hair=CHROMD)
        for x, z, q in ((-0.42, 0.45, 0.4), (0.42, 0.45, 0.4), (-0.45, 0.1, 0.42), (0.45, 0.1, 0.42), (0, 0.3, 0.7)): ball((q, q, q * 1.3), CHROMD, (x, 0.2, z), L["neck"])
        ball((0.95, 0.85, 0.45), CHROMD, (0, 0.06, 0.78), L["neck"]); box((0.16, 0.06, 0.06), (0.75, 0.3, 0.4), (0, -0.42, 0.08), L["neck"])
        L["root"].scale = (s, s, s); L["root"].location = loc; face(L, rot)
        if parent: L["root"].parent = parent
        return L

    def ladysit(L, f0=None):
        vals = [(L["hips"], "location", (0, 0, 0.3)), (L["legs"][0], "rotation_euler", (R(-80), 0, R(-8))), (L["legs"][1], "rotation_euler", (R(-120), 0, R(8))), (L["torso"], "rotation_euler", (R(-16), 0, 0)),
                (L["arms"][0], "rotation_euler", (R(38), R(14), 0)), (L["arms"][1], "rotation_euler", (R(38), R(-14), 0))]
        for o, p, v in vals:
            if f0 is None: setattr(o, p, v)
            else: K(o, p, f0, v)

    def ladystand(L, f0):
        for o, p, v in [(L["hips"], "location", (0, 0, 0.92)), (L["legs"][0], "rotation_euler", (0, 0, 0)), (L["legs"][1], "rotation_euler", (0, 0, 0)), (L["torso"], "rotation_euler", (0, 0, 0)), (L["arms"][0], "rotation_euler", (0, R(10), 0)), (L["arms"][1], "rotation_euler", (0, R(-10), 0))]: K(o, p, f0, v)

    def mudflap_set():
        lot(store=False); box((14, 2.4, 3.4), WHITE, (0.0, 3.2, 3.7)); box((14, 2.4, 0.3), INK, (0, 3.2, 1.9)); box((2.6, 0.12, 0.25), RED, (0, 1.9, 2.3))
        for x in (-2.9, 2.9): cyl(1.1, 0.9, TIRE, (x, 2.6, 1.1), rot=(0, R(90), 0), verts=16)
        box((2.9, 0.1, 2.1), INK, (0, 1.75, 1.2)); box((3.0, 0.14, 0.12), CHROME, (0, 1.74, 2.2)); box((2.4, 0.9, 0.1), CHROME, (0, 1.2, 0.2))
        for x in (-1.2, 1.2): box((0.35, 0.12, 0.25), RED, (x, 1.85, 2.5))

    def cat(loc, s=1.0):
        g = empty("cat", None, loc); g.scale = (s, s, s); OD = (0.75, 0.35, 0.05)
        ball((1.3, 0.8, 0.75), ORANGE, (0.2, 0, 0.36), g, sub=2)
        for k in range(3): box((0.1, 0.72, 0.5), OD, (0.1 + k * 0.28, 0.02, 0.46), g, rot=(0, R(5), 0))
        hd = empty("cth", g, (-0.5, -0.2, 0.75)); ball((0.75, 0.62, 0.65), ORANGE, (0, 0, 0), hd, sub=2); ball((0.34, 0.2, 0.22), (1, 0.85, 0.7), (0, -0.28, -0.1), hd); ball((0.09, 0.07, 0.07), PINK, (0, -0.39, -0.03), hd)
        for x in (-1, 1):
            cone(0.15, 0, 0.3, ORANGE, (x * 0.23, 0, 0.36), hd, verts=4); box((0.14, 0.04, 0.12), YEL, (x * 0.16, -0.28, 0.1), hd); box((0.04, 0.05, 0.12), BLACK, (x * 0.16, -0.3, 0.1), hd); box((0.2, 0.05, 0.05), OD, (x * 0.16, -0.3, 0.2), hd, rot=(0, R(-x * 22), 0))
            for dz in (-0.04, 0.04): box((0.35, 0.015, 0.015), WHITE, (x * 0.34, -0.32, -0.08 + dz), hd, rot=(0, R(x * dz * 200), 0))
        m = box((0.16, 0.06, 0.05), MOUTH, (0, -0.34, -0.19), hd); m["_s"] = (0.16, 0.06, 0.05)
        tl = empty("ctt", g, (0.8, 0, 0.4)); cyl(0.1, 0.8, ORANGE, (0, 0, 0.4), tl, verts=6); tl.rotation_euler = (0, R(35), 0)
        for x in (-0.35, 0.1): ball((0.28, 0.36, 0.2), (1, 0.85, 0.7), (x, -0.38, 0.12), g)
        return dict(root=g, head=hd, mouth=m, tail=tl)

    def bay(quiet=False):
        """Giant view into the engine bay: a diner. Floor z=0, counter at y=1.2, Dale looms behind (y=6)."""
        reset((0.12, 0.1, 0.14)); bpy.context.scene.view_settings.exposure = 0.75
        for x in range(-5, 6):
            for y in range(-3, 5): box((1, 1, 0.1), WHITE if (x + y) % 2 else TEAL, (x, y, -0.05))
        for x in (-5.2, 5.2): box((0.5, 9, 4.6), TRED, (x, 0.5, 1.6))
        box((11, 0.4, 1.2), CHROME, (0, -3.6, -0.6)); box((10, 0.2, 2.6), (0.95, 0.9, 0.75), (0, 4.6, 1.3)); box((10, 0.25, 0.25), PINK, (0, 4.5, 2.6))
        lid = box((10.8, 0.4, 7), TRED, (0, 8.2, 8.6)); lid.rotation_euler = (R(-24), 0, 0)
        box((7.6, 1.0, 0.16), PINK, (-0.2, 0.9, 1.25)); box((7.4, 0.8, 1.2), CHROME, (-0.2, 1.0, 0.6)); [box((7.42, 0.82, 0.05), RED, (-0.2, 1.0, 0.3 + k * 0.3)) for k in range(3)]
        sg = sign("EAT", (-3.0, 4.35, 3.3), size=(1.7, 0.15, 0.9), color=RED, tcol=YEL, tsize=0.75); sign("OPEN" if not quiet else "CLOSED", (3.1, 4.35, 1.8), size=(1.3, 0.1, 0.5), color=WHITE, tcol=RED, tsize=0.36)
        ps = []
        for i in range(4):
            x = -2.9 + i * 1.35; st = empty("stool", None, (x, -0.35, 0)); cyl(0.08, 0.6, METAL, (0, 0, 0.3), st); cyl(0.32, 0.12, RED, (0, 0, 0.64), st, verts=12)
            p = empty("piston", None, (x, -0.35, 0.7)); cyl(0.34, 0.7, CHROME, (0, 0, 0.45), p, verts=16); [cyl(0.355, 0.05, GRAY, (0, 0, 0.6 + k * 0.1), p, verts=16) for k in range(2)]
            box((0.12, 0.12, 0.3), METAL, (0, 0, 0.0), p)
            m, g = face3(p, (0, -0.35, 0.42), 0, s=0.8); ps.append(dict(root=p, mouth=m))
            mu = cyl(0.1, 0.2, WHITE, (x + 0.3, 0.75, 1.43), verts=8)
        W = person("wait", shirt=PINK, pants=PINK, hat=None, belly=False, mustache=False, hair=(0.9, 0.75, 0.3), apron=WHITE); W["root"].location = (0.6, 2.3, 0.1); ball((0.6, 0.6, 0.6), (0.9, 0.75, 0.3), (0, 0.1, 1.0), W["neck"]); box((0.5, 0.1, 0.15), WHITE, (0, -0.35, 0.83), W["neck"])
        pot = empty("pot", W["hands"][0], (0, -0.1, -0.05)); pot.rotation_euler = (R(70), 0, 0); ball((0.45, 0.45, 0.45), COFFEE, (0, 0, -0.1), pot, sub=2); cyl(0.14, 0.15, INK, (0, 0, 0.16), pot, verts=8)
        al = empty("alt", None, (3.0, 2.3, 0.1)); cyl(0.62, 0.9, METAL, (0, 0, 1.35), al, rot=(R(90), 0, 0), verts=14); [box((0.1, 0.92, 0.5), GRAY, (0.5 * math.cos(k * 0.785), 0, 1.35 + 0.5 * math.sin(k * 0.785)), al, rot=(0, -k * 0.785 + 1.57, 0)) for k in range(8)]
        cyl(0.22, 0.3, INK, (0.0, 0.6, 1.35), al, rot=(R(90), 0, 0)); box((0.7, 0.05, 0.7), WHITE, (0, -0.48, 0.75), al); [box((0.2, 0.25, 0.75), INK, (x, 0, 0.4), al) for x in (-0.2, 0.2)]
        mA = facebits(al, (0, -0.47, 1.5), s=1.5, brow="angry"); cyl(0.36, 0.3, WHITE, (0, 0, 2.1), al, verts=10); ball((0.95, 0.9, 0.45), WHITE, (0, 0, 2.35), al)
        aa = []
        for x in (-1, 1): a = empty("aa", al, (x * 0.62, -0.1, 1.5)); box((0.14, 0.14, 0.7), INK, (0, 0, -0.32), a); ball((0.22, 0.22, 0.22), WHITE, (0, 0, -0.7), a); aa.append(a)
        sp = empty("spat", aa[1], (0, 0, -0.75)); box((0.05, 0.05, 0.6), WOOD, (0, 0, -0.25), sp); box((0.34, 0.04, 0.34), METAL, (0, 0, -0.65), sp)
        D = person("dale"); D["root"].scale = (3.4, 3.4, 3.4); D["root"].location = (0.0, 7.0, -2.6)
        return dict(pistons=ps, W=W, alt=al, amouth=mA, aarms=aa, D=D, pot=pot)

    # ------------------------------------------------------------ shots
    if name == "pretrip":
        lot(trucks=((-7, 4, (0.2, 0.35, 0.7)), (8.5, 4, (0.2, 0.5, 0.3)))); T = semi((0, 0, 0), 0)
        D = dale((3.4, -5.6, 0)); walk(D, 1, f(0.5), (3.6, -3.6, 0), (1.5, -5.9, 0)); arms(D, f(0.5) + 1, l=(75, 5), r=(70, 5)); face(D, -25)
        for fr in range(1, f(0.5) + 1, 6): arms(D, fr, l=(75, 5), r=(70, 5))
        for i, fr in enumerate(range(f(0.6), N, 9)): K(D["arms"][0], "rotation_euler", fr, (R(-75), 0, R(20 if i % 2 else -14)))
        cb = empty("clip", None, (-2.6, -4.4, 1.3)); box((1.3, 0.08, 1.7), WOOD, (0, 0, 0), cb); box((1.1, 0.1, 1.45), WHITE, (0, 0, -0.06), cb); box((0.5, 0.14, 0.2), METAL, (0, 0, 0.82), cb); text("PRE-TRIP", 0.25, INK, (0, -0.07, 0.5), cb, extrude=0.01); [box((0.8, 0.11, 0.04), GRAY, (0, 0, 0.2 - k * 0.22), cb) for k in range(4)]; appear_at(cb, f(0.12))
        sign("LUBBOCK, TX", (-2.6, -4.4, 0.1), size=(1.6, 0.08, 0.4), color=GREEN, tcol=WHITE, tsize=0.28)
        caps3("PRE-TRIP\nINSPECTION", "LUBBOCK, TEXAS", "FLASHLIGHT. COFFEE.", (WHITE, GOLD, YEL), cuts=(0.34, 0.6))
        cam_key(c, 1, (1.0, -16.0, 3.8), (0, 0, 2.5), lens=27); cam_key(c, N, (0.3, -12.8, 2.8), (0.1, -2, 2.3), lens=27)

    elif name == "kick":
        lot(); T, ms = side((0, 2.6, 0), brow="angry"); m, g = ms[0]; ht = f(0.13)
        D = dale((-0.65, 0.55, 0), -62); lg = D["legs"][0]; K(D["root"], "location", 1, (-0.55, 0.4, 0)); K(lg, "rotation_euler", 1, (R(30), 0, 0)); K(lg, "rotation_euler", ht - 3, (R(48), 0, 0)); K(lg, "rotation_euler", ht, (R(-58), 0, 0)); K(lg, "rotation_euler", f(0.24), (0, 0, 0))
        sparks(ht, ht + 12, (-1.6, 1.0, 0.7), n=14, color=YEL, spread=1.1, size=0.1)
        K(g, "scale", ht, (1, 1, 1)); K(g, "scale", ht + 3, (1.15, 1, 0.75)); K(g, "scale", ht + 8, (1, 1, 1)); mouth_go(m, f(0.3), f(0.97), amt=4)
        expr(D, f(0.32), eyes="wide"); K(D["neck"], "rotation_euler", f(0.2), (0, 0, 0)); K(D["neck"], "rotation_euler", f(0.3), (R(22), 0, 0))
        w = text("POW", 0.6, YEL, (-2.2, 0.6, 1.75), extrude=0.04); appear_at(w, ht); hide_from(w, f(0.28))
        caps3("KICKS THE TIRE", "ONE MORE TIME...", "YOU BIG PLAID\nBULLY", (WHITE, YEL, RED), cuts=(0.3, 0.76))
        cam_key(c, 1, (-1.1, -5.0, 1.7), (-1.1, 2, 1.6), lens=28); cam_key(c, f(0.3), (-1.2, -4.4, 1.5), (-1.2, 2, 1.5), lens=28); cam_key(c, N, (-1.5, -3.7, 1.3), (-1.55, 2, 1.4), lens=28)

    elif name == "lights":
        lot(); T = semi((0, 3, 0), 0); HL = []
        for x, on in ((0.85, True), (-0.85, False)):
            g = empty("hl", None, (x, -0.12, 1.65)); cyl(0.46, 0.3, CHROME, (0, 0.06, 0), g, rot=(R(90), 0, 0), verts=16); cyl(0.39, 0.34, (1.0, 0.95, 0.55) if on else (0.5, 0.52, 0.55), (0, 0.02, 0), g, rot=(R(90), 0, 0), verts=16)
            HL.append((g, facebits(g, (0, -0.17, 0.05), s=0.95, shades=not on)))
        for k in range(8): a = k * 0.785; o = box((0.5, 0.05, 0.08), YEL, (0.85 + 0.78 * math.cos(a), -0.1, 1.65 + 0.78 * math.sin(a)), rot=(0, -a, 0)); [K(o, "scale", fr, (0.5 if i % 2 else 0.3, 0.05, 0.08)) for i, fr in enumerate(range(1, N, 8))]
        mouth_go(HL[1][1], f(0.5), f(0.95), amt=3); K(HL[1][0], "rotation_euler", f(0.34), (0, 0, 0)); K(HL[1][0], "rotation_euler", f(0.45), (0, R(-12), 0))
        D = dale((2.35, -1.2, 0), -40); K(D["neck"], "rotation_euler", f(0.3), (0, 0, 0)); K(D["neck"], "rotation_euler", f(0.4), (0, 0, R(-35)))
        sg = sign("OFF TODAY", (-0.85, -0.45, 0.85), size=(1.3, 0.06, 0.4), color=WHITE, tcol=RED, tsize=0.3); appear_at(sg, f(0.56))
        caps3("LEFT ONE:\nON", "RIGHT ONE:\nOFF TODAY", "LAZY BASTARD", (YEL, LBLUE, RED), cuts=(0.3, 0.78))
        cam_key(c, 1, (0.5, -7.2, 2.2), (0.35, 0, 2.0), lens=28); cam_key(c, f(0.3), (0.4, -6.4, 2.0), (0.4, 0, 1.95), lens=28); cam_key(c, N, (-0.3, -4.9, 1.8), (-0.2, 0, 1.85), lens=28)

    elif name == "cat":
        lot(store=False); box((16, 2.6, 3.4), WHITE, (0, 1.6, 3.45)); box((16, 2.4, 0.25), INK, (0, 1.6, 1.7))
        for x in (3.4, 5.2): cyl(0.85, 0.5, TIRE, (x, 0.8, 0.85), rot=(R(90), 0, 0), verts=14)
        box((2.1, 1.2, 0.28), (0.9, 0.9, 0.95), (0.2, 0.7, 0.16)); [box((0.1, 1.22, 0.29), LBLUE, (-0.6 + k * 0.4, 0.7, 0.16)) for k in range(5)]; ball((0.6, 0.7, 0.3), WHITE, (-0.65, 0.75, 0.4))
        C = cat((0.15, 0.6, 0.28), 1.05); lampg = empty("lamp", None, (1.75, 0.8, 0)); box((0.5, 0.5, 0.5), WOOD, (0, 0, 0.25), lampg); cyl(0.04, 0.3, INK, (0, 0, 0.62), lampg); cone(0.22, 0.12, 0.25, YEL, (0, 0, 0.85), lampg)
        hs = f(0.42); K(C["head"], "rotation_euler", hs - 4, (0, 0, 0)); K(C["head"], "rotation_euler", hs, (R(-14), 0, 0)); mouth_go(C["mouth"], hs, f(0.82), rate=5, amt=6)
        K(C["root"], "scale", hs - 3, (1.05,) * 3); K(C["root"], "scale", hs, (1.2, 1.1, 1.3)); K(C["root"], "scale", f(0.8), (1.05,) * 3)
        for i, fr in enumerate(range(1, N, 10)): K(C["tail"], "rotation_euler", fr, (0, R(50 if i % 2 else 20), 0))
        b = text("HISSSS", 0.55, YEL, (0.4, -0.9, 1.35), extrude=0.03) ; appear_at(b, hs); hide_from(b, f(0.64))
        puff((3.3, 0.3, 0.6), f(0.74), n=8, col=(0.9, 0.9, 0.92), size=0.6, rise=0.6, gap=3, life=26, drift=(-1.5, -0.5))
        D = dale((-1.75, -0.35, 0), 70); K(D["torso"], "rotation_euler", 1, (0, 0, 0)); K(D["torso"], "rotation_euler", f(0.14), (R(28), 0, 0)); K(D["root"], "location", hs, (-1.75, -0.35, 0)); K(D["root"], "location", hs + 5, (-2.05, -0.5, 0)); expr(D, hs, eyes="wide")
        caps3("A BIG ORANGE CAT", "GET YOUR OWN\nDAMN SPOT", "BEAT THE\nAIR BRAKES", (ORANGE, RED, LBLUE), cuts=(0.42, 0.8))
        cam_key(c, 1, (-0.3, -6.6, 1.6), (-0.2, 0, 1.6), lens=28); cam_key(c, N, (-0.4, -5.2, 1.4), (-0.35, 0, 1.5), lens=28)

    elif name == "lady":
        mudflap_set(); L = lady(None, (0, 1.2, 0.25), 0.72, 25); ladysit(L, 1); ladysit(L, f(0.16)); ladystand(L, f(0.3))
        K(L["root"], "rotation_euler", f(0.2), (0, 0, R(25))); K(L["root"], "rotation_euler", f(0.32), (0, 0, 0))
        arms(L, f(0.38), l=(165, 15), r=(165, 15)); K(L["torso"], "rotation_euler", f(0.4), (R(-14), R(10), 0)); K(L["torso"], "rotation_euler", f(0.5), (R(-10), R(-12), 0)); arms(L, f(0.54), l=(165, 15), r=(165, 15)); arms(L, f(0.62), l=(-25, 10), r=(-25, 10)); K(L["torso"], "rotation_euler", f(0.64), (R(12), 0, 0)); talk(L, f(0.5), f(0.95))
        for k, (x, z) in enumerate(((-1.0, 1.9), (1.05, 2.1))): t = text("CRACK", 0.26, YEL, (x, 0.5, z), extrude=0.02); t.rotation_euler = (R(90), R(-12 + 24 * k), 0); appear_at(t, f(0.22 + 0.23 * k)); hide_from(t, f(0.5 + 0.1 * k))
        caps3("THE MUDFLAP LADY\nSTANDS UP", "ELEVEN YEARS", "HER BACK\nIS FUCKED", (CHROME, WHITE, RED), cuts=(0.45, 0.8))
        cam_key(c, 1, (0.3, -3.4, 1.5), (0, 1.2, 1.35), lens=28); cam_key(c, N, (0.1, -3.0, 1.6), (0, 1.2, 1.5), lens=28)

    elif name == "quits":
        lot(); T, _ = side((6.5, 3.5, 0), faces=False); L = lady(None, (0, 0, 0), 0.75, -90); D = dale((2.9, 0.6, 0), -70)
        walk(L, 1, f(0.5), (2.0, -0.6, 0), (-2.6, -0.9, 0), step=7); su = empty("suit", L["hands"][1], (0, 0, -0.25)); box((0.25, 0.8, 0.55), WOOD, (0, 0, 0), su); box((0.08, 0.3, 0.1), INK, (0, 0, 0.32), su)
        Q = semi((40, 3, 0), 0, trailer=False, cab=(0.45, 0.15, 0.6)); O = lady(None, (40, 0.35, 2.05), 0.55, 0); arms(O, 1, l=(-45, 30), r=(-45, 30)); O["torso"].rotation_euler = (R(22), 0, 0); O["legs"][0].rotation_euler = (R(18), 0, 0)
        for k in range(8): a = k * 0.785; o = box((0.4, 0.04, 0.06), YEL, (40 + 1.15 * math.cos(a), 0.4, 2.95 + 1.15 * math.sin(a)), rot=(0, -a, 0)); appear_at(o, f(0.6) + k)
        caps3("SHE QUITS", "HOOD ORNAMENT", "UNGRATEFUL BITCH", (CHROME, GOLD, RED), cuts=(0.5, 0.78))
        cam_key(c, 1, (1.2, -8.2, 2.4), (1.0, 0, 1.9), lens=28); cut(f(0.52), (-0.4, -7.8, 2.3), (-0.3, 0, 1.9), 28, (40.8, -6.0, 2.9), (40.0, 1, 2.9), 28); cam_key(c, N, (40.3, -4.8, 2.9), (40.0, 1, 2.95), lens=28)

    elif name == "wipers":
        lot(store=False); box((7.0, 1.0, 3.6), TRED, (0, 1.2, 2.2)); box((6.2, 0.2, 2.9), GLASS, (0, 0.72, 2.5)); box((7.4, 2.6, 0.5), TRED, (0, -0.3, 0.55)); box((6.4, 0.25, 0.14), INK, (0, 0.6, 1.0))
        for x in (-2.9, 2.9): box((0.3, 0.3, 3.0), TRED, (x, 0.65, 2.5))
        prs = empty("pair", None, (0, 0.2, 0.85)); prs.scale = (1.2,) * 3; W = []
        for x, brow in ((-0.48, None), (0.48, None)):
            g = empty("wip", prs, (x, 0, 0)); box((0.2, 0.14, 2.1), INK, (0, 0, 1.15), g); box((0.07, 0.2, 2.2), GRAY, (0.1 if x < 0 else -0.1, 0, 1.15), g); m = facebits(g, (0, -0.1, 1.75), s=1.05, mouth_w=0.2); cyl(0.14, 0.2, METAL, (0, 0, 0.05), g, rot=(R(90), 0, 0))
            for sgn, z in ((1, 1.3), (-1, 1.1)): box((0.5, 0.07, 0.07), INK, ((0.25 if x < 0 else -0.25), -0.12 * sgn, z), g, rot=(0, R(18 * sgn), 0))
            W.append((g, m))
        box((0.26, 0.1, 0.12), RED, (0.0, -0.14, 1.42), W[0][0]); bw = empty("bow", W[1][0], (0, -0.02, 2.3)); [cone(0.16, 0.02, 0.24, PINK, (s * 0.14, 0, 0), bw, rot=(0, R(-90 * s), 0), verts=5) for s in (-1, 1)]
        for i, fr in enumerate(range(1, N + 18, 18)): K(prs, "rotation_euler", fr, (0, R(13 if i % 2 else -13), 0)); K(prs, "location", fr, (0.15 if i % 2 else -0.75, 0.2, 0.85)); [K(g, "rotation_euler", fr, (0, R(7 if i % 2 else -7), 0)) for g, _ in W]
        mouth_go(W[0][1], f(0.5), f(0.95), amt=3)
        for k in range(6):
            hg = empty("heart", None, (-1.9 + k * 0.75, 0.3, 2.4)); [ball((0.2, 0.08, 0.2), PINK, (s * 0.08, 0, 0.05), hg) for s in (-1, 1)]; cone(0.15, 0, 0.22, PINK, (0, 0, -0.08), hg, rot=(R(180), 0, 0), verts=4)
            a = f(0.05 + k * 0.1); appear_at(hg, a); K(hg, "location", a, (-1.9 + k * 0.75, 0.3, 2.0)); K(hg, "location", min(N, a + 50), (-1.9 + k * 0.75, 0.3, 4.0))
        D = dale((1.75, -1.6, 0.0), 150); expr(D, 1, eyes="wide")
        caps3("SLOW DANCING", "ONE MINUTE, DALE", "THIS IS\nOUR SONG", (PINK, WHITE, RED), cuts=(0.46, 0.76))
        cam_key(c, 1, (0.3, -7.6, 2.7), (0.2, 0, 2.2), lens=28); cam_key(c, N, (0.15, -6.9, 2.6), (0.1, 0, 2.2), lens=28)

    elif name == "fifth":
        lot(store=False); box((5.5, 1.0, 4.6), TRED, (0, 3.6, 2.9)); box((3.4, 0.1, 1.2), GLASS, (0, 3.05, 3.8)); [cyl(0.16, 4.4, CHROME, (x, 2.9, 3.2), verts=10) for x in (-2.3, 2.3)]
        for x in (-0.9, 0.9): box((0.3, 5, 0.35), INK, (x, 0.5, 0.75))
        for x in (-1.75, 1.75): cyl(0.75, 0.8, TIRE, (x, 0.6, 0.75), rot=(0, R(90), 0), verts=14)
        fw = empty("fw", None, (0, 0.2, 1.15)); fw.rotation_euler = (R(16), 0, 0); cyl(1.05, 0.16, GRAY, (0, 0, 0), fw, verts=20); cyl(0.36, 0.2, INK, (0, 0, 0.01), fw, verts=14); box((0.45, 1.0, 0.2), INK, (0, -0.6, 0.01), fw)
        hs = empty("hs", None, (0, 0.15, 1.45)); box((0.22, 0.2, 0.7), YEL, (0, 0, 0), hs); [box((0.26, 0.34, 0.24), YEL, (0, -0.1, z), hs) for z in (-0.35, 0.35)]
        rg = f(0.36)
        for i, fr in enumerate(range(1, rg, 2)): K(hs, "rotation_euler", fr, (0, R(90 + (14 if i % 2 else -14)), 0), "LINEAR"); K(hs, "location", fr, (0, 0.15, 1.45 + 0.08 * (i % 2)), "LINEAR")
        D = dale((-1.35, -1.1, 0), 12, gear=False); flashlight(D, 0); arms(D, 1, l=(40, 5), r=(20, 5)); arms(D, rg - 6, r=(80, -20)); K(D["arms"][1], "rotation_euler", rg + 8, (R(-150), 0, R(20)))
        K(hs, "location", rg, (0, 0.15, 1.45)); K(hs, "rotation_euler", rg, (0, R(90), 0)); K(hs, "location", rg + 8, (-0.86, -1.5, 2.2)); K(hs, "rotation_euler", rg + 8, (0, R(8), 0))
        for k, (x, z) in enumerate(((0.75, 2.2), (-0.1, 2.5), (1.1, 2.8))): t = text("RING", 0.32, YEL, (x, -0.2, z), extrude=0.02); t.rotation_euler = (R(90), R(-14 + 14 * k), 0); appear_at(t, 3 + k * 6); hide_from(t, rg)
        bb = empty("bb", None, (0.95, -0.9, 2.55)); box((1.6, 0.08, 1.5), WHITE, (0, 0, 0), bb); cp = empty("crock", bb, (0, -0.25, 0.1)); cyl(0.5, 0.5, (0.75, 0.7, 0.6), (0, 0, 0), cp, verts=14); cyl(0.52, 0.08, BROWN, (0, 0, 0.28), cp, verts=14); ball((0.95, 0.95, 0.3), (0.8, 0.88, 0.92), (0, 0, 0.32), cp, sub=2); ball((0.14, 0.14, 0.14), INK, (0, 0, 0.5), cp); box((0.14, 0.1, 0.12), RED, (0, -0.5, -0.1), cp); text("MINE", 0.26, RED, (0, -0.1, -0.55), bb, extrude=0.01); appear_at(bb, f(0.62))
        expr(D, f(0.55), eyes="closed"); expr(D, f(0.7), eyes="normal")
        caps3("THE FIFTH WHEEL\nIS RINGING", "IT'S HIS EX-WIFE", "SHE WANTS THE\nCROCKPOT BACK", (YEL, RED, WHITE), cuts=(0.38, 0.62))
        cam_key(c, 1, (0.3, -6.8, 2.7), (-0.1, 0, 1.95), lens=28); cam_key(c, N, (0.0, -5.9, 2.6), (-0.15, 0, 2.0), lens=28)

    elif name == "hood":
        B = bay(); D = B["D"]; lg = f(0.2)
        # closed hood first: front of the truck far away, then cut inside
        semi((60, 3, 0), 0); P = dale((61.9, -0.8, 0), -60); hd = box((2.5, 1.9, 0.14), TRED, (60, 0.95, 2.1)); K(hd, "rotation_euler", f(0.03), (0, 0, 0)); K(hd, "location", f(0.03), (60, 0.95, 2.1)); K(hd, "rotation_euler", f(0.16), (R(-65), 0, 0)); K(hd, "location", f(0.16), (60, 1.6, 2.95)); plane((60, 60), ASPH, (60, 0, -0.02)); box((60, 0.5, 30), (0.42, 0.26, 0.42), (60, 25, 10))
        box((1.6, 0.1, 0.1), YEL, (60, 0.0, 2.1))
        W = B["W"]; K(W["arms"][0], "rotation_euler", 1, (R(-60), 0, 0))
        for i, x in enumerate((1.1, -0.25, -1.6)):
            a = f(0.36 + 0.2 * i); K(W["root"], "location", a, (x, 2.3, 0.1)); K(W["root"], "location", min(N, a + 18), (x, 2.3, 0.1)); K(W["arms"][0], "rotation_euler", a, (R(-60), 0, 0)); K(W["arms"][0], "rotation_euler", a + 8, (R(-72), R(-30), 0)); K(W["arms"][0], "rotation_euler", min(N, a + 17), (R(-60), 0, 0))
        for i, p in enumerate(B["pistons"]): hop(p["root"], 1, N, h=0.12, rate=8, phase=i * 3); mouth_go(p["mouth"], f(0.3) + i * 5, N, rate=6, amt=2.5)
        expr(D, 1, eyes="wide"); K(D["root"], "location", f(0.22), (0, 7.0, -4.5)); K(D["root"], "location", f(0.5), (0, 7.0, -2.6))
        caps3("NO ENGINE", "A TINY DINER", "COFFEE FOR\nTHE PISTONS", (WHITE, PINK, YEL), cuts=(0.24, 0.6))
        cam_key(c, 1, (60.8, -6.6, 3.0), (60.4, 1, 2.5), lens=28); cut(f(0.2), (60.6, -6.0, 3.1), (60.3, 1, 2.6), 28, (0.5, -9.6, 4.8), (0, 1.5, 2.4), 28); cam_key(c, N, (-0.1, -7.4, 3.8), (-0.2, 1.5, 2.2), lens=28)

    elif name == "closed":
        B = bay(quiet=True); D = B["D"]; expr(D, 1, eyes="wide")
        for i, p in enumerate(B["pistons"]): K(p["root"], "rotation_euler", 1, (0, 0, 0)); K(p["root"], "rotation_euler", f(0.06) + i * 3, (0, 0, R(0))); K(p["root"], "rotation_euler", f(0.14) + i * 3, (0, 0, R(180 - 12 * (i - 1.5))))
        K(B["W"]["root"], "rotation_euler", f(0.06), (0, 0, 0)); K(B["W"]["root"], "rotation_euler", f(0.16), (0, 0, R(175)))
        al = B["alt"]; mouth_go(B["amouth"], f(0.52), f(0.97), amt=4); hop(al, f(0.52), N, h=0.12, rate=6)
        K(B["aarms"][1], "rotation_euler", f(0.3), (0, 0, 0)); [K(B["aarms"][1], "rotation_euler", fr, (R(-130 if i % 2 else -95), 0, 0)) for i, fr in enumerate(range(f(0.5), N, 7))]
        for j, fr in enumerate((0.3, 0.4)): expr(D, f(fr), eyes="closed" if j == 0 else "wide")
        caps3("THE WHOLE DINER\nGOES QUIET", "WE'RE CLOSED", "BIG NOSY\nASSHOLE", (WHITE, YEL, RED), cuts=(0.5, 0.78))
        cam_key(c, 1, (-0.2, -7.6, 4.2), (0, 2.5, 3.0), lens=28); cut(f(0.48), (0.0, -6.8, 4.2), (0.1, 2.5, 3.2), 28, (2.7, -4.0, 2.9), (2.7, 2.3, 2.2), 28); cam_key(c, N, (2.8, -3.1, 2.7), (2.85, 2.3, 2.15), lens=28)

    elif name == "pancake":
        lot(); D = dale((0, 0, 0), 0, gear=False); arms(D, 1, l=(62, -20), r=(95, -25))
        pl = empty("plate", None, (-0.32, -1.0, 1.42)); cyl(0.3, 0.04, WHITE, (0, 0, 0), pl, verts=16); pc = cyl(0.13, 0.05, (0.88, 0.62, 0.3), (0, 0, 0.05), pl, verts=12); bt = box((0.05, 0.05, 0.03), YEL, (0, 0, 0.09), pl)
        fk = empty("fork", D["hands"][1], (0, -0.1, -0.05)); box((0.03, 0.03, 0.4), METAL, (0, 0, -0.15), fk); box((0.1, 0.03, 0.12), METAL, (0, 0, -0.38), fk)
        co = cyl(0.14, 0.03, CHROME, (0.62, -1.25, 1.55), rot=(R(90), 0, 0), verts=16); ct = text("25¢", 0.12, INK, (0.62, -1.28, 1.55), extrude=0.005); sgn = sign("ACTUAL SIZE", (0.62, -1.25, 1.22), size=(0.75, 0.04, 0.2), color=WHITE, tcol=INK, tsize=0.15)
        for o in (co, ct, sgn): appear_at(o, f(0.22)); hide_from(o, f(0.5)) if False else None
        e = f(0.5); K(D["arms"][1], "rotation_euler", f(0.4), (R(-95), R(25), 0)); K(D["arms"][1], "rotation_euler", e, (R(-104), 0, R(-38))); hide_from(pc, e); hide_from(bt, e)
        for i, fr in enumerate(range(e, f(0.66), 4)): expr(D, fr, mouth="open" if i % 2 else "flat")
        expr(D, f(0.56), eyes="closed", mouth="flat"); expr(D, f(0.66), eyes="wide", mouth="flat")
        for k in range(12): a = k * 0.5236; o = box((0.9, 0.04, 0.12), YEL, (1.75 * math.cos(a), 1.2, 2.1 + 1.75 * math.sin(a)), rot=(0, -a, 0)); appear_at(o, f(0.67)); s_ = tuple(o["_s"]); [K(o, "scale", fr, (s_[0] * (1.25 if (i + k) % 2 else 0.8), s_[1], s_[2])) for i, fr in enumerate(range(f(0.67) + 8, N, 7))]
        caps3("SIZE OF A QUARTER", "HE EATS IT ANYWAY", "BEST GODDAMN\nPANCAKE IN TEXAS", (WHITE, YEL, RED), cuts=(0.46, 0.68))
        cam_key(c, 1, (0.4, -5.0, 2.2), (0.1, 0, 2.0), lens=30); cam_key(c, N, (0.1, -4.5, 2.2), (0.05, 0, 2.05), lens=30)

    elif name == "clip":
        lot(store=False); box((12, 0.5, 8), TRED, (0, 2.5, 4)); cb = empty("clip", None, (0, 0, 2.15)); box((3.0, 0.12, 4.0), WOOD, (0, 0.08, 0), cb); box((2.65, 0.1, 3.5), WHITE, (0, 0, -0.12), cb); box((1.1, 0.25, 0.35), METAL, (0, 0, 1.9), cb)
        text("PRE-TRIP", 0.34, INK, (0, -0.07, 1.42), cb, extrude=0.01); pen = empty("pen", cb, (0, 0, 0)); cyl(0.07, 0.9, (0.15, 0.3, 0.8), (0.22, -0.2, 0.42), pen, rot=(0, R(28), 0), verts=8); cone(0.005, 0.07, 0.18, INK, (-0.02, -0.2, -0.06), pen, rot=(0, R(28), 0), verts=8)
        rows = (("TIRES", "RUDE", 0.1), ("LIGHTS", "HALF", 0.24), ("CAT", "YES", 0.38), ("BRAKES", "EH", 0.74)); tp = [(1, (0.2, 0, 1.0))]
        for i, (a, b, t0) in enumerate(rows):
            z = 0.95 - i * 0.45; o = text(a, 0.32, INK, (-1.15, -0.07, z), cb, extrude=0.01); o.data.align_x = "LEFT"; box((2.4, 0.11, 0.02), LBLUE, (0, 0, z - 0.21), cb)
            w = text(b, 0.4 if b != "EH" else 0.55, RED if b == "EH" else (0.15, 0.3, 0.8), (0.65, -0.07, z), cb, extrude=0.01); w.rotation_euler = (R(90), R(-6), 0); appear_at(w, f(t0 + 0.06))
            for j in range(4): tp.append((f(t0 + 0.02 * j), (0.35 + 0.18 * j, 0, z + (0.12 if j % 2 else -0.1))))
        for fr, p in tp: K(pen, "location", fr, p)
        K(pen, "location", N, (1.0, 0, -1.2))
        cr = empty("circ", cb, (0.65, -0.06, -0.4)); bpy.ops.mesh.primitive_torus_add(major_radius=0.42, minor_radius=0.03, major_segments=18, minor_segments=5); o = bpy.context.object; o.parent = cr; o.rotation_euler = (R(90), 0, 0); o.data.materials.append(mat(RED)); appear_at(cr, f(0.88))
        D = dale((-1.75, 1.0, 0.2), 25); expr(D, f(0.3), eyes="wide")
        caps3("THE CHECKLIST\nFILLS ITSELF OUT", "BRAKES...", "EH", (WHITE, YEL, RED), cuts=(0.58, 0.8))
        cam_key(c, 1, (0.3, -6.8, 2.8), (-0.1, 0, 2.5), lens=28); cam_key(c, N, (0.2, -5.2, 2.4), (0.1, 0, 2.2), lens=28)

    elif name == "horn":
        lot(store=False); T = semi((0, 3, 0), 0, trailer=False); D = person("dale"); D["root"].location = (0, 1.95, 1.0); arms(D, 1, r=(70, 5), l=(70, 5))
        HN = empty("hn", None, (0, 1.75, 4.0)); HN.scale = (1.15,) * 3; box((0.5, 0.4, 0.2), METAL, (0, 0.2, 0.1), HN); hb = empty("hb", HN, (0, 0.1, 0.45)); cyl(0.14, 1.3, CHROME, (0, 0.5, 0), hb, rot=(R(90), 0, 0), verts=12); cone(0.62, 0.14, 0.6, CHROME, (0, -0.35, 0), hb, rot=(R(-90), 0, 0), verts=18); cyl(0.55, 0.04, CHROMD, (0, -0.64, 0), hb, rot=(R(90), 0, 0), verts=18)
        m = facebits(hb, (0, -0.68, 0.08), s=1.35, brow="sad"); pr = f(0.22); sg_ = f(0.3)
        K(D["arms"][1], "rotation_euler", pr - 6, (R(-70), 0, 0)); K(D["arms"][1], "rotation_euler", pr, (R(-95), 0, R(15)))
        K(hb, "scale", sg_ - 8, (1, 1, 1)); K(hb, "scale", sg_, (1.18, 1.1, 1.18)); K(hb, "scale", f(0.7), (1.0, 1.0, 0.78)); K(hb, "rotation_euler", sg_, (R(-8), 0, 0)); K(hb, "rotation_euler", f(0.7), (R(20), 0, 0)); mouth_go(m, sg_, f(0.66), rate=30, amt=5)
        puff((0.6, 0.5, 4.1), sg_, n=10, col=(0.88, 0.9, 0.94), size=0.4, rise=0.3, gap=4, life=34, drift=(1.5, -0.6))
        t = text("*SIGH*", 0.5, LBLUE, (1.25, 0.6, 5.0), extrude=0.03); t.rotation_euler = (R(90), R(8), 0); appear_at(t, f(0.36)); expr(D, f(0.4), eyes="wide")
        caps3("TESTS THE HORN", "IT JUST SIGHS", "TIRED OF\nEVERYBODY'S SHIT", (WHITE, LBLUE, RED), cuts=(0.3, 0.66))
        cam_key(c, 1, (0.6, -6.6, 3.6), (0.1, 1, 3.5), lens=28); cam_key(c, N, (0.3, -5.4, 3.9), (0.1, 1, 3.8), lens=28)

    elif name in ("crying", "sorry"):
        lot(store=False); box((30, 1.6, 2.6), TRED, (-6, 2.2, 3.0)) ; box((30, 1.62, 2.6), WHITE, (13.0, 2.22, 3.0)); box((60, 1.4, 0.3), INK, (4, 2.2, 1.6)); text("DALE FREIGHT", 1.1, RED, (6.0, 1.38, 3.1))
        xs = [-2.0, 0.0, 2.0, 4.0, 6.0, 8.0, 10.0]; TR = [bigtire((x, 1.1, 0), 1.0, brow="sad" if i == 0 else "angry") for i, x in enumerate(xs)]
        if name == "crying":
            drips(TR[0]["root"], [(-0.2, -0.36, 0.78), (0.2, -0.36, 0.78)], 1, N, fall=0.7, size=0.09); mouth_go(TR[0]["mouth"], 1, f(0.45), amt=4); cyl(0.8, 0.02, LBLUE, (-2.0, 0.2, 0.02), verts=14)
            for i, t_ in enumerate(TR[1:]): mouth_go(t_["mouth"], f(0.42) + i * 3, N, rate=3 + i % 3, amt=4); hop(t_["root"], f(0.42) + i * 4, N, h=0.16, rate=6)
            D = dale((-0.4, -0.4, 0), -10); expr(D, f(0.4), eyes="wide"); K(D["root"], "rotation_euler", f(0.36), (0, 0, R(-30))); K(D["root"], "rotation_euler", f(0.5), (0, 0, R(60)))
            K(D["root"], "location", f(0.4), (-0.4, -0.4, 0)); K(D["root"], "location", f(0.9), (3.2, -0.7, 0))
            caps3("IT'S CRYING NOW", "THE OTHER 17\nARE MAD", "THE WHOLE\nDAMN FAMILY", (LBLUE, WHITE, RED), cuts=(0.34, 0.74))
            cam_key(c, 1, (-1.6, -4.6, 1.7), (-1.6, 1, 1.55), lens=28); cam_key(c, f(0.32), (-1.4, -4.8, 1.7), (-1.4, 1, 1.55), lens=28); cam_key(c, f(0.6), (2.0, -7.2, 2.2), (2.4, 1, 1.8), lens=28); cam_key(c, N, (4.2, -6.6, 2.2), (4.2, 1, 1.7), lens=28)
        else:
            D = dale((0, 0, 0), 180, gear=False); kneel(D); D["root"].scale = (0.95,) * 3; r_ = D["root"]
            pd = cyl(1.0, 0.03, (0.25, 0.4, 0.2), (0, 0, 0.02), verts=12); pd2 = cyl(0.5, 0.035, (0.55, 0.3, 0.6), (0.3, 0.1, 0.02), verts=10)
            for i in range(5):
                a = f(0.02 + i * 0.19); x = xs[i]; b_ = f(0.02 + i * 0.19 + 0.14)
                for o, dx, y, z in ((r_, 0.75, -0.35, 0), (pd, 0.75, -0.35, 0.02), (pd2, 1.1, -0.5, 0.02)): K(o, "location", a, (x + dx, y, z)); K(o, "location", min(N, b_), (x + dx, y, z))
                K(r_, "rotation_euler", a, (0, 0, R(150)))
                for j, fr in enumerate(range(a, min(N, b_), 6)): K(D["torso"], "rotation_euler", fr, (R(26 if j % 2 else 4), 0, 0))
                arms(D, a, l=(95, -18), r=(95, -18))
            ck = empty("clk", None, (0, 0, 0)); cyl(0.55, 0.08, WHITE, (0, 0, 0), ck, rot=(R(90), 0, 0), verts=18); cyl(0.6, 0.05, INK, (0, 0.03, 0), ck, rot=(R(90), 0, 0), verts=18)
            hm = empty("hm", ck, (0, -0.06, 0)); box((0.06, 0.03, 0.45), INK, (0, 0, 0.2), hm); hh = empty("hh", ck, (0, -0.07, 0)); box((0.08, 0.03, 0.3), RED, (0, 0, 0.13), hh)
            K(hm, "rotation_euler", 1, (0, 0, 0), "LINEAR"); K(hm, "rotation_euler", N, (0, R(540), 0), "LINEAR"); K(hh, "rotation_euler", 1, (0, R(180), 0), "LINEAR"); K(hh, "rotation_euler", N, (0, R(225), 0), "LINEAR")
            for i in range(5): a = f(0.02 + i * 0.19); K(ck, "location", a, (xs[i] - 0.85, 0.6, 2.35)); K(ck, "location", min(N, f(0.02 + i * 0.19 + 0.14)), (xs[i] - 0.85, 0.6, 2.35)); cam_key(c, a, (xs[i] + 0.5, -5.3, 2.0), (xs[i] + 0.3, 1, 1.6), lens=28); cam_key(c, min(N, f(0.02 + i * 0.19 + 0.14)), (xs[i] + 0.4, -5.1, 2.0), (xs[i] + 0.3, 1, 1.6), lens=28)
            caps3("SORRY, TIRE.", "ONE AT A TIME", "AN HOUR\nAND A HALF", (WHITE, YEL, RED), cuts=(0.3, 0.76))

    elif name == "back":
        mudflap_set(); L = lady(None, (0, 0, 0), 0.72, 90); BL = (0.55, 0.8, 1.0)
        for x, z, l in ((-0.25, -0.02, 0.3), (0.05, -0.05, 0.4), (0.28, 0.0, 0.25)): cone(0.06, 0, l, BL, (x, -0.42, z), L["neck"], rot=(R(180), 0, 0), verts=5)
        ball((0.98, 0.9, 0.3), WHITE, (0, 0.04, 1.0), L["neck"])
        for s in (-1, 1): cone(0.05, 0, 0.3, BL, (s * 0.57, 0, 0.2), L["torso"], rot=(R(180), 0, 0), verts=5)
        walk(L, 1, f(0.28), (-3.6, 0.2, 0.0), (-0.9, 0.5, 0.0), step=6); K(L["root"], "rotation_euler", f(0.26), (0, 0, R(90))); K(L["root"], "rotation_euler", f(0.34), (0, 0, 0)); arms(L, f(0.36), l=(80, -35), r=(80, -35))
        for i, fr in enumerate(range(f(0.34), f(0.66), 2)): K(L["torso"], "rotation_euler", fr, (0, R(3 if i % 2 else -3), 0), "LINEAR")
        talk(L, f(0.34), f(0.62)); K(L["root"], "location", f(0.66), (-0.9, 0.5, 0)); K(L["root"], "location", f(0.76), (0, 1.2, 0.25)); ladystand(L, f(0.74)); K(L["root"], "rotation_euler", f(0.74), (0, 0, 0)); K(L["root"], "rotation_euler", f(0.86), (0, 0, R(25))); ladysit(L, f(0.86)); expr(L, f(0.9), eyes="closed")
        puff((-0.7, -0.3, 1.8), f(0.4), n=7, col=WHITE, size=0.3, rise=0.7, gap=7, life=24)
        D = dale((1.45, 0.3, 0), -50); K(D["neck"], "rotation_euler", f(0.6), (0, 0, 0)); K(D["neck"], "rotation_euler", f(0.8), (R(18), 0, 0))
        caps3("SHE'S BACK", "COLD AS SHIT", "WITHOUT\nA WORD", (CHROME, LBLUE, WHITE), cuts=(0.3, 0.68))
        cam_key(c, 1, (0.0, -5.4, 1.9), (-0.3, 1.2, 1.6), lens=28); cam_key(c, N, (0.3, -4.5, 1.8), (0.25, 1.2, 1.5), lens=28)

    elif name == "neighbor":
        lot(); semi((-4.2, 3.4, 0), 0, label="", cab=(0.2, 0.5, 0.3)); T = semi((4.0, 3.4, 0), 0)
        P = trucker("nb", seed=3); P["root"].location = (-1.35, -0.8, 0); face(P, 15); cf = coffee(P, 1); level(P, 1, cf); arms(P, 1, r=(70, 5), l=(0, 10)); talk(P, f(0.3), f(0.95)); arms(P, f(0.6), l=(0, 10)); arms(P, f(0.7), l=(70, 50)); arms(P, f(0.9), l=(40, 40))
        tr = bigtire((-3.0, -0.6, 0), 0.8, brow=None); ht = f(0.42); lg = P["legs"][0]; K(lg, "rotation_euler", ht - 8, (0, 0, 0)); K(lg, "rotation_euler", ht - 3, (R(35), 0, 0)); K(lg, "rotation_euler", ht, (R(-45), R(40), 0)); K(lg, "rotation_euler", ht + 10, (0, 0, 0)); sparks(ht, ht + 10, (-2.3, -0.9, 0.6), n=10, color=YEL, spread=0.9, size=0.09)
        D = dale((1.2, -0.2, 0), -35, gear=False); kneel(D); expr(D, f(0.5), eyes="wide"); cyl(1.0, 0.03, (0.25, 0.4, 0.2), (1.2, -0.2, 0.02), verts=12); [ball((0.12, 0.1, 0.12), (0.25, 0.4, 0.2), (x, -0.42, z), D["torso"]) for x, z in ((-0.2, 0.5), (0.25, 0.3), (0.1, 0.65))]
        K(D["neck"], "rotation_euler", f(0.78), (0, 0, 0)); K(D["neck"], "rotation_euler", f(0.9), (R(25), 0, 0))
        caps3("SAW THE\nWHOLE THING", "I JUST KICK\n'EM AND GO", "WHAT THE HELL IS\nWRONG WITH YOU", (WHITE, YEL, RED), cuts=(0.34, 0.72))
        cam_key(c, 1, (0.1, -8.0, 2.4), (-0.2, 0, 1.9), lens=28); cam_key(c, f(0.5), (-0.4, -7.0, 2.2), (-0.6, 0, 1.8), lens=28); cam_key(c, N, (-0.1, -6.6, 2.2), (-0.1, 0, 1.8), lens=28)

    elif name == "check":
        lot(store=False); T = semi((0, 4, 0), 0, trailer=False); D = person("dale"); D["root"].location = (0, 2.95, 1.05); arms(D, 1, l=(40, 5), r=(40, 5)); ky = f(0.28)
        dk = empty("dash", None, (0, 2.4, 2.4)); box((2.25, 0.3, 0.42), INK, (0, 0, 0), dk); lt = box((1.75, 0.08, 0.34), (0.3, 0.2, 0.05), (0, -0.18, 0.02), dk); la = box((1.8, 0.1, 0.36), ORANGE, (0, -0.19, 0.02), dk); lt2 = text("CHECK ENGINE", 0.27, INK, (0, -0.26, 0.02), dk, extrude=0.01)
        K(la, "scale", 1, (0, 0, 0), "CONSTANT"); K(lt2, "scale", 1, (0, 0, 0), "CONSTANT"); K(lt2, "scale", f(0.42) - 1, (0, 0, 0)); K(lt2, "scale", f(0.42), (1, 1, 1)); K(la, "scale", f(0.42) - 1, (0, 0, 0))
        for fr in range(f(0.42), N, 20): K(la, "scale", fr, (1.8, 0.1, 0.36)); K(la, "scale", fr + 14, (1.8, 0.1, 0.36)); K(la, "scale", fr + 15, (0, 0, 0)); K(la, "scale", fr + 19, (0, 0, 0))
        bpy.ops.mesh.primitive_torus_add(major_radius=0.42, minor_radius=0.05, major_segments=16, minor_segments=6, location=(0, 2.62, 2.8), rotation=(R(70), 0, 0)); bpy.context.object.data.materials.append(mat(GRAY))
        for i, fr in enumerate(range(ky, f(0.4), 3)): K(T, "rotation_euler", fr, (0, R(1.2 if i % 2 else -1.2), 0), "LINEAR")
        hd = empty("lid", None, (0, 2.75, 2.1)); box((2.4, 1.8, 0.12), TRED, (0, -0.9, 0), hd); gl = box((2.2, 1.5, 0.05), YEL, (0, 1.9, 2.07)); lf = f(0.66)
        for i, fr in enumerate(range(lf, N, 5)): K(hd, "rotation_euler", fr, (R(-24 if i % 2 else -15), 0, 0))
        K(hd, "rotation_euler", lf - 4, (0, 0, 0))
        pk = []
        for i in range(5):
            p = empty("pp", None, (-0.85 + i * 0.425, 1.3, 1.7)); cyl(0.19, 0.34, CHROME if i != 2 else METAL, (0, 0, 0.15), p, verts=12); m = facebits(p, (0, -0.2, 0.2), s=0.5); 
            if i == 2: cyl(0.14, 0.14, WHITE, (0, 0, 0.4), p, verts=8)
            K(p, "scale", 1, (0, 0, 0), "CONSTANT"); K(p, "scale", lf - 1, (0, 0, 0), "CONSTANT"); K(p, "scale", lf, (1, 1, 1), "CONSTANT"); K(p, "location", lf - 2, (-0.85 + i * 0.425, 1.3, 1.8)); [K(p, "location", fr, (-0.85 + i * 0.425, 1.3, 2.2 if j % 2 else 2.08)) for j, fr in enumerate(range(lf + i, N, 5))]; mouth_go(m, lf + i, N, rate=3, amt=5)
        for k, (x, z) in enumerate(((-1.5, 2.5), (1.5, 2.6), (-1.45, 3.2), (1.45, 3.4))): t = text("HA", 0.45, YEL, (x, 0.8, z), extrude=0.03); t.rotation_euler = (R(90), R((-15, 12, 8, -10)[k]), 0); appear_at(t, lf + 4 + k * 5)
        expr(D, f(0.44), eyes="wide"); expr(D, f(0.74), eyes="closed")
        caps3("TURNS THE KEY", "CHECK ENGINE", "THE WHOLE DINER\nLAUGHS", (WHITE, ORANGE, PINK), cuts=(0.4, 0.68))
        cam_key(c, 1, (0.6, -4.6, 3.4), (0, 2, 2.6), lens=28); cam_key(c, f(0.44), (0.15, -2.2, 3.0), (0, 2.4, 2.6), lens=28); cam_key(c, f(0.64), (0.1, -2.4, 3.0), (0, 2.4, 2.6), lens=28); cam_key(c, N, (0.2, -4.9, 3.1), (0, 2, 2.5), lens=28)

    elif name == "again":
        lot(sky=(0.75, 0.42, 0.3)); T, ms = side((0, 2.6, 0), brow="angry")
        dr = empty("door", T, (1.3, -0.9, 2.0)); box((0.08, 0.92, 2.05), TRED, (0, 0.46, 0), dr); box((0.1, 0.7, 0.8), GLASS, (0, 0.46, 0.6), dr); box((0.05, 0.86, 1.95), INK, (1.27, -0.45, 2.0), T); K(dr, "rotation_euler", 1, (0, 0, R(0))); K(dr, "rotation_euler", f(0.1), (0, 0, R(-100)))
        for z in (0.45, 0.85): box((0.35, 0.8, 0.08), METAL, (1.45, -0.45, z), T)
        D = dale((-0.45, 1.2, 1.1), 0); r_ = D["root"]; cfu = None
        K(r_, "location", f(0.1), (-0.45, 1.6, 1.1)); K(r_, "location", f(0.2), (-0.45, 1.0, 1.1)); K(r_, "location", f(0.58), (-0.45, 1.0, 1.1)); K(r_, "location", f(0.68), (-0.45, 0.6, 0.5)); K(r_, "location", f(0.78), (-0.2, 0.0, 0)); walk(D, f(0.8), N, (-0.2, 0.0, 0), (-0.75, -0.9, 0), step=7)
        for fr in range(f(0.8), N + 7, 7): arms(D, min(fr, N), l=(75, 5), r=(70, 5))
        K(D["neck"], "rotation_euler", f(0.04), (0, 0, 0)); K(D["neck"], "rotation_euler", f(0.14), (R(25), 0, 0)); K(D["neck"], "rotation_euler", f(0.28), (0, 0, 0)); expr(D, 1, eyes="closed"); expr(D, f(0.26), eyes="normal")
        th = empty("thermos", None, (0.35, 0.3, 2.65)); cyl(0.14, 0.55, GREEN, (0, 0, 0), th, verts=10); cyl(0.1, 0.12, METAL, (0, 0, 0.33), th, verts=8); appear_at(th, f(0.26)); K(th, "rotation_euler", f(0.3), (0, 0, 0)); K(th, "rotation_euler", f(0.37), (0, R(-115), 0)); hide_from(th, f(0.56)); st = cyl(0.03, 0.45, COFFEE, (0.05, 0.28, 2.35), verts=6); appear_at(st, f(0.37), pop=False); hide_from(st, f(0.52))
        for i, (m, g) in enumerate(ms): mouth_go(m, f(0.75) + i * 4, N, amt=3)
        caps3("*SIGH*", "FRESH COFFEE", "ONE MORE TIME", (LBLUE, YEL, WHITE), cuts=(0.24, 0.64))
        cam_key(c, 1, (-0.6, -5.2, 2.8), (-0.5, 1, 2.4), lens=28); cam_key(c, f(0.55), (-0.4, -4.8, 2.7), (-0.4, 1, 2.3), lens=28); cam_key(c, N, (-0.6, -6.4, 2.0), (-0.7, 1, 1.75), lens=28)

    h.finalize_caps()
    bpy.context.scene.frame_set(1)
    return N


if __name__ == "__main__":
    k = int(sys.argv[1]); N = int(sys.argv[2]); out = sys.argv[3]
    build(SHOTS[k][1], N)
    from kit import render_frames
    render_frames(out, N)
