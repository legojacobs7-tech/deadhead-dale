"""Episode 56: Runaway Ramp (random pick 2026-12-15-B)."""
import sys, random, math
sys.path.insert(0, "/home/claude/deadhead-dale/studio")

S = [l for l in '''Dale's coming down a mountain outside Grand Junction with forty thousand pounds of canned soup and no fucking brakes.
The sign says RUNAWAY TRUCK RAMP, and under that, in marker, it says, oh thank God, company.
He hits the gravel at ninety, and the truck goes up, and up, and it just doesn't goddamn stop.
A mountain goat's jogging next to his window, selling sunscreen and phone chargers. Dale buys both, because he's weak as shit.
He passes a guy named Curtis who's been rolling up this ramp since Tuesday. Curtis waves. He's shaving.
Dale goes through a cloud, and the cloud says, use the door, asshole.
Then it's snow, then it's stars, then it's one vending machine, and it's out of order, which is bullshit.
At the very top, the truck stops, real gentle, on a spot the size of a card table.
There's a guest book. Dale writes, nice view, shit parking.
It's quiet up there. It's the first quiet Dale's heard in years, and he fucking hates it.
Then, back in the trailer, one can of soup rolls over. Tink.
Dale says, don't you goddamn dare.
And the whole truck starts rolling backwards, and so does everything else.
The vending machine takes back a dollar he never gave it. The cloud spits him out ass first.
Curtis is un-shaving. His beard's going back on one hair at a time, and he's mad as hell.
The goat runs by backwards, hands Dale his money, and wipes the sunscreen right off his damn face.
The truck shoots out the bottom, backs all the way up the highway, and parks on top of the mountain like nothing happened.
The brakes say, sorry, we dozed off, we're good now. They're lying through their goddamn teeth.
Dale says, good enough for me, and drops it in gear.'''.split("\n")]

SHOTS = list(enumerate(['descent', 'sign', 'gravel', 'goat', 'curtis', 'cloud', 'stars', 'top', 'guest', 'quiet', 'tink', 'dare',
                        'backwards', 'spit', 'unshave', 'goatback', 'parks', 'brakes', 'gear']))

SFX = {"descent": [(0.02, "brakefail", 1.0), (0.75, "horn", 0.4)],
       "sign": [(0.05, "whoosh", 0.3), (0.45, "marker", 0.9), (0.85, "choir", 0.4)],
       "gravel": [(0.0, "gravelramp", 1.0), (0.7, "slide", 0.4)],
       "goat": [(0.05, "goatbleat", 0.9), (0.55, "cha", 0.5), (0.85, "trombone", 0.3)],
       "curtis": [(0.05, "dieselsnore", 0.4), (0.45, "honk", 0.4), (0.7, "shaker", 0.5)],
       "cloud": [(0.02, "windmachine", 0.6), (0.6, "growl", 0.5)],
       "stars": [(0.02, "snowsteps", 0.4), (0.33, "ding", 0.3), (0.66, "buzz", 0.6), (0.85, "thud", 0.5)],
       "top": [(0.1, "squeak", 0.5), (0.5, "tada", 0.4)],
       "guest": [(0.08, "pageflip", 0.6), (0.4, "marker", 0.8), (0.85, "rimshot", 0.4)],
       "quiet": [(0.02, "westwind", 0.4), (0.7, "sob", 0.3)],
       "tink": [(0.05, "canroll", 1.0), (0.7, "gasp", 0.4)],
       "dare": [(0.05, "scratch", 0.5), (0.7, "growl", 0.3)],
       "backwards": [(0.03, "rewind", 1.0), (0.4, "brakefail", 0.5), (0.85, "whoosh", 0.3)],
       "spit": [(0.05, "vendlaugh", 0.6), (0.55, "spit", 0.8), (0.72, "splat", 0.7)],
       "unshave": [(0.05, "rewind", 0.6), (0.4, "shaker", 0.4), (0.75, "growl", 0.6)],
       "goatback": [(0.03, "goatbleat", 0.7), (0.4, "pocket", 0.5), (0.75, "squeak", 0.4)],
       "parks": [(0.02, "gravelramp", 0.6), (0.4, "whoosh", 0.3), (0.85, "ding", 0.3)],
       "brakes": [(0.05, "snore", 0.6), (0.4, "dieselsnore", 0.4), (0.85, "rimshot", 0.4)],
       "gear": [(0.3, "grind", 0.6), (0.55, "hornsigh", 0.5), (0.75, "brakefail", 0.4)]}

INK = (0.08, 0.08, 0.1); GOLD = (0.95, 0.75, 0.15); RED = (0.85, 0.12, 0.1); YEL = (0.98, 0.8, 0.1); GREEN = (0.15, 0.55, 0.3); LBLUE = (0.5, 0.75, 1.0)
SKY = (0.45, 0.7, 0.95); ASPH = (0.26, 0.26, 0.29); GRAY = (0.45, 0.45, 0.48); LGRAY = (0.75, 0.75, 0.77); ROCK = (0.5, 0.45, 0.42); ROCKD = (0.36, 0.32, 0.3)
METAL = (0.7, 0.72, 0.75); CHROME = (0.82, 0.86, 0.92); ORANGE = (0.95, 0.5, 0.1); TRED = (0.8, 0.07, 0.05); PINE = (0.12, 0.38, 0.22); SNOW = (0.92, 0.94, 0.98)
GRAVEL = (0.68, 0.6, 0.48); GRAVD = (0.5, 0.44, 0.35); TIRE = (0.1, 0.1, 0.12); GLASS = (0.45, 0.7, 0.85); WOOD = (0.55, 0.36, 0.2); NIGHT = (0.03, 0.03, 0.1)
FOAM = (0.98, 0.98, 1.0); SOUP = (0.85, 0.1, 0.1); FELT = (0.15, 0.45, 0.25); CASH = (0.45, 0.75, 0.4); SUN = (1.0, 0.55, 0.2)


def build(name, N):
    import bpy
    from common import tools
    from kit import (reset, person, cam_key, arms, walk, expr, talk, face, hide_from, K, box, ball, cyl, cone, plane, text, empty, mat,
                     R, WHITE, BLACK, SKIN, BROWN, MOUTH, PLAID, sign, semi, trucker)
    h = tools(N); f = h.f; appear_at = h.appear_at; caps3 = h.caps3; cut = h.cut; mouth_go = h.mouth_go
    facebits = h.facebits; hop = h.hop; puff = h.puff; sparks = h.sparks; c = None

    # ------------------------------------------------------------ sets
    def sky(bg=SKY, exp=0.8, peaks=True, y0=70):
        reset(bg); bpy.context.scene.view_settings.exposure = exp
        if peaks:
            rnd = random.Random(4)
            for k in range(9):
                x = -80 + k * 20 + rnd.uniform(-5, 5); hh = rnd.uniform(28, 45)
                cone(rnd.uniform(16, 22), 0, hh, ROCKD if k % 2 else ROCK, (x, y0 + rnd.uniform(0, 15), hh / 2 - 6), verts=5)
                cone(5.5, 0, 9, SNOW, (x, y0 - 2 + rnd.uniform(0, 15), hh - 10.5), verts=5)

    def pines(n=30, seed=2, yr=(10, 40), xr=(-40, 40), z=0):
        rnd = random.Random(seed)
        for k in range(n):
            x = rnd.uniform(*xr); y = rnd.uniform(*yr); s = rnd.uniform(0.8, 1.6)
            cyl(0.18 * s, 1.2 * s, WOOD, (x, y, z + 0.6 * s)); cone(1.1 * s, 0, 3.2 * s, PINE, (x, y, z + 2.6 * s), verts=7)

    def mountain_road(tilt=-10, gravel=False, length=400):
        """A long sloped strip under the rig, same tilt as the rig."""
        g = empty("road", None, (0, 0, 0)); g.rotation_euler = (0, R(tilt), 0)
        box((length, 9, 1.0), GRAVEL if gravel else ASPH, (0, 0, -0.5), g)
        box((length, 30, 6), ROCK, (0, 20, -3.5), g)
        if gravel:
            rnd = random.Random(5)
            for k in range(160): s = rnd.uniform(0.1, 0.3); box((s, s, s * 0.6), GRAVD, (rnd.uniform(-length / 2, length / 2), rnd.uniform(-4, 4), 0.02), g)
        else:
            for x in range(-length // 2, length // 2, 8): box((3.5, 0.25, 0.02), WHITE, (x, 0, 0.01), g)
        return g

    def side_truck(loc=(0, 0, 0), tilt=0, dale=True, curtis=False, label="SOUP CO."):
        """Truck seen from its camera side: nose to -x. Rig empty tilts about y. Returns (rig, D, T)."""
        rig = empty("rig", None, loc); rig.rotation_euler = (0, R(tilt), 0)
        T = semi((0, 0, 0), -90, label=label, cab=(0.2, 0.4, 0.75) if curtis else TRED); T.parent = rig
        box((0.08, 0.95, 0.85), GLASS, (1.24, -0.45, 2.65), T)
        D = None
        if dale or curtis:
            D = trucker("curtis", seed=5) if curtis else person("dale")
            D["root"].parent = T; D["root"].location = (1.75, -0.45, 0.55); D["root"].rotation_euler = (0, 0, R(90)); D["root"].scale = (0.9,) * 3
            box((0.08, 1.05, 1.55), (0.2, 0.4, 0.75) if curtis else TRED, (2.55, -0.45, 1.45), T)
            arms(D, 1, l=(0, 10), r=(0, 10))
        return rig, D, T

    def goat(loc=(0, 0, 0), rot=0, s=1.0):
        g = empty("goat", None, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s, s, s)
        ball((0.75, 1.15, 0.7), WHITE, (0, 0.1, 1.05), g, sub=2)
        legs = []
        for x, y in ((-0.22, -0.3), (0.22, -0.3), (-0.22, 0.5), (0.22, 0.5)):
            lp = empty("gl", g, (x, y, 0.9)); box((0.14, 0.14, 0.85), WHITE, (0, 0, -0.42), lp); box((0.16, 0.16, 0.12), INK, (0, 0, -0.85), lp); legs.append(lp)
        hd = empty("gh", g, (0, -0.55, 1.5)); ball((0.45, 0.6, 0.5), WHITE, (0, -0.1, 0.1), hd, sub=2)
        for x in (-1, 1):
            cone(0.07, 0.0, 0.55, GRAY, (x * 0.13, 0.1, 0.5), hd, rot=(R(-35), 0, 0), verts=5)
            box((0.32, 0.08, 0.12), WHITE, (x * 0.3, 0.0, 0.25), hd, rot=(0, R(x * -20), 0))
            box((0.1, 0.04, 0.09), YEL, (x * 0.12, -0.36, 0.22), hd); box((0.08, 0.05, 0.03), BLACK, (x * 0.12, -0.38, 0.22), hd)
        cone(0.08, 0.0, 0.3, (0.85, 0.85, 0.8), (0, -0.3, -0.25), hd, rot=(R(180), 0, 0), verts=5)
        m = box((0.16, 0.05, 0.04), MOUTH, (0, -0.38, -0.02), hd); m["_s"] = (0.16, 0.05, 0.04)
        # sales tray: sunscreen + chargers
        tr = empty("tray", g, (0, -0.75, 1.0)); box((0.9, 0.5, 0.06), WOOD, (0, 0, 0), tr); cyl(0.04, 0.9, INK, (0, 0.2, 0.45), tr, rot=(R(-25), 0, 0), verts=5)
        for k in range(3): cyl(0.07, 0.3, SUN, (-0.3 + k * 0.15, 0, 0.18), tr, verts=8)
        for k in range(2): box((0.12, 0.08, 0.18), WHITE, (0.2 + k * 0.17, 0, 0.12), tr)
        return dict(root=g, head=hd, mouth=m, legs=legs, tray=tr)

    def gallop(G, f0, f1, rate=4, back=False):
        for i, fr in enumerate(range(f0, f1, rate)):
            a = 35 if i % 2 else -35
            for j, lp in enumerate(G["legs"]): K(lp, "rotation_euler", fr, (R(a if j in (0, 3) else -a), 0, 0))
            K(G["root"], "location", fr, tuple(G["root"].location[:2]) + (0.12 if i % 2 else 0.0,)) if False else None

    def vend(loc=(0, 0, 0), s=1.0):
        g = empty("vend", None, loc); g.scale = (s, s, s)
        box((1.4, 1.0, 2.5), (0.15, 0.35, 0.75), (0, 0, 1.25), g); box((0.95, 0.05, 1.7), GLASS, (-0.15, -0.51, 1.45), g)
        cols = [RED, YEL, ORANGE, GREEN, WHITE]
        for r_ in range(4):
            for k in range(4): box((0.16, 0.05, 0.25), cols[(r_ + k) % 5], (-0.5 + k * 0.23, -0.53, 0.85 + r_ * 0.4), g)
        box((0.22, 0.06, 0.5), INK, (0.52, -0.52, 1.6), g); box((0.15, 0.08, 0.05), METAL, (0.52, -0.53, 1.25), g); box((0.95, 0.06, 0.25), INK, (-0.15, -0.52, 0.35), g)
        sg = sign("OUT OF ORDER", (-0.1, -0.6, 1.45), size=(1.15, 0.04, 0.38), color=WHITE, tcol=RED, tsize=0.16); sg.parent = g; sg.location = (-0.1, -0.6, 1.45)
        m = facebits(g, (-0.15, -0.56, 2.25), s=0.9, brow="angry")
        return dict(root=g, mouth=m, sign=sg)

    def cloudo(loc, s=1.0, face_on=True):
        g = empty("cloud", None, loc); g.scale = (s, s, s); rnd = random.Random(7)
        for k in range(14): ball((rnd.uniform(1.6, 2.6),) * 3, WHITE, (rnd.uniform(-3, 3), rnd.uniform(-0.5, 1.5), rnd.uniform(-1, 1.2)), g, sub=2)
        m = facebits(g, (0, -1.6, 0.4), s=2.2, brow="angry") if face_on else None
        return dict(root=g, mouth=m)

    def spire(loc=(0, 0, 0)):
        g = empty("spire", None, loc)
        cone(7, 1.4, 60, ROCK, (0, 0, -30.4), g, verts=6); cone(4, 1.0, 20, ROCKD, (0.8, 0.5, -10.5), g, verts=5)
        tb = empty("table", g, (0, 0, 0)); box((1.8, 1.8, 0.08), FELT, (0, 0, 0.0), tb)
        for x in (-0.8, 0.8):
            for y in (-0.8, 0.8): cyl(0.03, 0.75, METAL, (x, y, -0.4), tb, verts=5)
        return g

    def cloudbank(z=-8, n=40, seed=3):
        rnd = random.Random(seed)
        for k in range(n): ball((rnd.uniform(3, 6), rnd.uniform(3, 6), rnd.uniform(1.5, 2.5)), WHITE, (rnd.uniform(-40, 40), rnd.uniform(-10, 60), z + rnd.uniform(-1, 1)), sub=1)

    def can(loc, parent=None, s=1.0):
        g = empty("can", parent, loc); g.scale = (s, s, s)
        cyl(0.2, 0.45, METAL, (0, 0, 0), g, rot=(R(90), 0, 0), verts=14); cyl(0.205, 0.28, SOUP, (0, 0, 0), g, rot=(R(90), 0, 0), verts=14); box((0.2, 0.3, 0.08), WHITE, (0, 0, 0.2), g)
        return g

    def money(parent, loc):
        g = empty("cash", parent, loc); box((0.5, 0.04, 0.25), CASH, (0, 0, 0), g); box((0.12, 0.05, 0.12), (0.3, 0.55, 0.3), (0, 0, 0), g); return g

    def dale_close(loc=(0, 0, 0), rot=0):
        D = person("dale"); D["root"].location = loc; face(D, rot); return D

    # ------------------------------------------------------------ shots
    if name == "descent":
        sky(); tilt = -9; mountain_road(tilt); pines(25, yr=(12, 40), z=-4)
        tt = math.radians(tilt); z0 = 14 * math.tan(-tt); rig, D, T = side_truck((14, 0, z0), tilt); d = 24.0
        dx, dz = -d * math.cos(-tt), -d * math.sin(-tt)
        K(rig, "location", 1, (14, 0, z0), "LINEAR"); K(rig, "location", N, (14 + dx, 0, z0 + dz), "LINEAR")
        for i, fr in enumerate(range(1, N, 3)): K(T, "rotation_euler", fr, (0, R(0.6 if i % 2 else -0.6), R(-90)), "LINEAR")
        expr(D, 1, eyes="wide", mouth="huge")
        for k in range(6): sparks(f(0.1 + k * 0.14), f(0.1 + k * 0.14) + 10, (14 + dx * (0.1 + k * 0.14) + 0.8, -1.3, 0.6 + z0 + dz * (0.1 + k * 0.14)), n=10, color=YEL, spread=1.2, size=0.12, seed=k)
        sign("GRAND JUNCTION 12", (-6, -5.5, 4.2), size=(3.6, 0.15, 0.9), color=GREEN, tcol=WHITE, tsize=0.45)
        caps3("GRAND JUNCTION,\nCOLORADO", "40,000 LBS\nOF CANNED SOUP", "NO FUCKING\nBRAKES", (WHITE, YEL, RED), cuts=(0.3, 0.62))
        cam_key(c, 1, (16, -14, z0 + 4.5), (14, 0, z0 + 2.2), lens=26)
        cam_key(c, N, (14 + dx + 1.0, -11.5, z0 + dz + 3.8), (14 + dx, 0, z0 + dz + 2.2), lens=26)

    elif name == "sign":
        sky(); plane((300, 300), ROCK, (0, 0, -0.02)); pines(30, yr=(6, 40))
        sg = empty("sign", None, (0, 0, 0))
        for x in (-2.6, 2.6): cyl(0.15, 6, GRAY, (x, 0.2, 3), sg, verts=6)
        box((6.6, 0.2, 3.2), YEL, (0, 0, 4.4), sg); box((6.8, 0.15, 3.4), INK, (0, 0.06, 4.4), sg)
        text("RUNAWAY", 0.95, INK, (0, -0.12, 5.1), sg, extrude=0.03); text("TRUCK RAMP", 0.95, INK, (0, -0.12, 3.8), sg, extrude=0.03)
        box((5.2, 0.1, 1.4), WHITE, (0, -0.02, 1.95), sg)
        w1 = text("oh thank God,", 0.48, (0.15, 0.25, 0.8), (-0.1, -0.12, 2.3), sg, extrude=0.01); w2 = text("company", 0.55, (0.15, 0.25, 0.8), (0.3, -0.12, 1.6), sg, extrude=0.01)
        for o, t in ((w1, 0.48), (w2, 0.6)): o.rotation_euler = (R(90), R(-4), 0); appear_at(o, f(t), pop=False)
        hrt = empty("heart", sg, (2.2, -0.12, 1.6)); [ball((0.2, 0.06, 0.2), RED, (s_ * 0.09, 0, 0.05), hrt) for s_ in (-1, 1)]; cone(0.17, 0, 0.24, RED, (0, 0, -0.1), hrt, rot=(R(180), 0, 0), verts=4); appear_at(hrt, f(0.72))
        rig, D, T = side_truck((-30, 9, 0), 0)
        K(rig, "location", 1, (-40, 9, 0), "LINEAR"); K(rig, "location", N, (-18, 9, 0), "LINEAR")
        caps3("RUNAWAY\nTRUCK RAMP", "IN MARKER:", "OH THANK GOD,\nCOMPANY", (YEL, WHITE, LBLUE), cuts=(0.4, 0.55))
        cam_key(c, 1, (0.0, -14.0, 3.6), (0, 0, 3.6), lens=30); cam_key(c, N, (0.0, -10.5, 3.2), (0, 0, 3.3), lens=30)

    elif name == "gravel":
        sky(); tilt = 22; tt = math.radians(tilt); mountain_road(tilt, gravel=True); pines(25, yr=(12, 40), z=-6)
        rig, D, T = side_truck((10, 0, -10 * math.tan(tt)), tilt); expr(D, 1, eyes="wide", mouth="open")
        L = 34.0; ux, uz = -math.cos(tt), math.sin(tt)
        p = lambda u: (10 + ux * u, 0, -10 * math.tan(tt) + uz * u)
        K(rig, "location", 1, p(0), "LINEAR"); K(rig, "location", N, p(L), "LINEAR")
        for k in range(8):
            q = p(L * k / 8); puff((q[0] + 2.5, -1.4, q[2] + 0.4), f(k / 8), n=5, col=GRAVEL, size=0.8, rise=1.2, gap=2, life=20, seed=k, drift=(2.0, -0.5))
        caps3("HITS THE GRAVEL\nAT NINETY", "UP, AND UP,\nAND UP", "DOESN'T\nGODDAMN STOP", (GRAVEL, WHITE, RED), cuts=(0.3, 0.62))
        q0 = p(0); q1 = p(L)
        cam_key(c, 1, (q0[0] + 3, -15, q0[2] + 3.0), (q0[0], 0, q0[2] + 2.0), lens=26); cam_key(c, N, (q1[0] + 3, -15, q1[2] + 3.0), (q1[0], 0, q1[2] + 2.0), lens=26)

    elif name in ("goat", "goatback"):
        sky(); plane((300, 300), GRAVEL, (0, 0, -0.02)); rnd = random.Random(9)
        for k in range(120): s = rnd.uniform(0.1, 0.3); box((s, s, s * 0.6), GRAVD, (rnd.uniform(-20, 20), rnd.uniform(-4, 4), 0.02))
        pines(25, yr=(12, 40))
        rig, D, T = side_truck((1.0, 1.5, 0), 0)
        G = goat((-1.0, -1.2, 0), -90 if name == "goat" else -90, 0.95)
        for i, fr in enumerate(range(1, N, 4)):
            a = 35 if i % 2 else -35
            for j, lp in enumerate(G["legs"]): K(lp, "rotation_euler", fr, (R(a if j in (0, 3) else -a), 0, 0))
        hop(G["root"], 1, N, h=0.12, rate=4)
        if name == "goat":
            mouth_go(G["mouth"], f(0.03), f(0.4), amt=4)
            ch = f(0.55); K(D["arms"][0], "rotation_euler", ch - 6, (0, 0, 0)); K(D["arms"][0], "rotation_euler", ch, (R(-80), 0, 0)); K(D["arms"][0], "rotation_euler", ch + 10, (0, 0, 0))
            ss = cyl(0.08, 0.32, SUN, (0, -0.1, -0.1), D["hands"][0], verts=8); appear_at(ss, ch + 2)
            cs = money(D["hands"][0], (0, -0.1, 0.0)); hide_from(cs, ch)
            expr(D, f(0.7), eyes="closed")
            caps3("A MOUNTAIN GOAT\nIS JOGGING ALONG", "SUNSCREEN!\nCHARGERS!", "WEAK AS SHIT", (WHITE, SUN, RED), cuts=(0.28, 0.6))
            K(rig, "location", 1, (1.0, 1.5, 0)); K(rig, "location", N, (1.0, 1.5, 0))
        else:
            K(G["root"], "rotation_euler", 1, (0, 0, R(-90)))
            K(G["root"], "location", 1, (-6.0, -1.2, 0), "LINEAR"); K(G["root"], "location", f(0.4), (0.4, -1.2, 0), "LINEAR"); K(G["root"], "location", f(0.6), (0.4, -1.2, 0), "LINEAR"); K(G["root"], "location", N, (6.0, -1.2, 0), "LINEAR")
            cs = money(D["hands"][0], (0, -0.1, 0.0)); appear_at(cs, f(0.42)); K(D["arms"][0], "rotation_euler", f(0.38), (0, 0, 0)); K(D["arms"][0], "rotation_euler", f(0.42), (R(-70), 0, 0))
            sc_ = box((0.5, 0.05, 0.25), FOAM, (0, -0.42, 0.45), D["neck"]); hide_from(sc_, f(0.72))
            K(G["head"], "rotation_euler", f(0.62), (0, 0, 0)); K(G["head"], "rotation_euler", f(0.68), (0, R(25), R(-30))); K(G["head"], "rotation_euler", f(0.76), (0, 0, 0))
            expr(D, f(0.74), eyes="wide", mouth="open")
            t = text("<<", 0.9, YEL, (-2.0, -1.5, 2.6), extrude=0.03); appear_at(t, 2)
            caps3("THE GOAT RUNS BY\nBACKWARDS", "HANDS HIM\nHIS MONEY", "WIPES THE\nDAMN SUNSCREEN", (WHITE, (0.5, 0.85, 0.45), SUN), cuts=(0.4, 0.62))
        cam_key(c, 1, (0.2, -8.6, 2.8), (0.2, 0, 2.3), lens=28); cam_key(c, N, (0.1, -7.6, 2.8), (0.1, 0, 2.4), lens=28)

    elif name in ("curtis", "unshave"):
        sky(); tilt = 22; tt = math.radians(tilt); mountain_road(tilt, gravel=True); pines(25, yr=(12, 40), z=-6)
        rig, P, T = side_truck((0, 0, 0), tilt, curtis=True, label="CURTIS")
        rz = empty("razor", P["hands"][0], (0, -0.12, -0.05)); box((0.08, 0.06, 0.3), (0.3, 0.5, 0.9), (0, 0, 0.1), rz); box((0.2, 0.06, 0.06), METAL, (0, 0, 0.27), rz)
        arms(P, 1, l=(140, -30)); [K(P["arms"][0], "rotation_euler", fr, (R(-150 if i % 2 else -135), R(25), 0)) for i, fr in enumerate(range(2, N, 6))]
        if name == "curtis":
            fm = ball((0.62, 0.3, 0.4), FOAM, (0, -0.3, 0.15), P["neck"]); fm.scale = (0.62, 0.3, 0.4)
            pt = f(0.45); K(P["arms"][1], "rotation_euler", pt - 4, (0, 0, 0)); [K(P["arms"][1], "rotation_euler", pt + k * 5, (R(-150), 0, R(25 if k % 2 else -25))) for k in range(5)]; K(P["arms"][1], "rotation_euler", pt + 28, (0, 0, 0))
            cal = sign("TUESDAY", (3.0, -0.6, 3.6), size=(1.8, 0.05, 0.6), color=WHITE, tcol=RED, tsize=0.36); cal.parent = rig; cal.location = (3.6, -1.5, 3.4)
            rig2, D, T2 = side_truck((-24, 0, 0), tilt)
            dd = 16.0; ux, uz = -math.cos(tt), math.sin(tt)
            K(rig2, "location", 1, (16, 0, -16 * math.tan(tt)), "LINEAR"); K(rig2, "location", N, (16 + ux * (dd + 18), 0, -16 * math.tan(tt) + uz * (dd + 18)), "LINEAR")
            caps3("CURTIS", "ROLLING UP SINCE\nTUESDAY", "HE'S SHAVING", (YEL, WHITE, LBLUE), cuts=(0.3, 0.62))
            cam_key(c, 1, (1.5, -9.5, 3.0), (0.3, 0, 2.2), lens=28); cam_key(c, N, (1.2, -8.6, 3.0), (0.3, 0, 2.3), lens=28)
        else:
            rnd = random.Random(3); n = 26
            for k in range(n):
                x = rnd.uniform(-0.32, 0.32); z = rnd.uniform(-0.05, 0.3); b = box((0.06, 0.06, 0.16), BROWN, (x, -0.4, z), P["neck"]); appear_at(b, f(0.05 + 0.85 * k / n), pop=False)
            expr(P, f(0.5), eyes="normal"); K(P["neck"], "rotation_euler", f(0.6), (0, 0, 0)); K(P["neck"], "rotation_euler", f(0.68), (R(-10), 0, R(15)))
            for i, fr in enumerate(range(f(0.66), N, 5)): K(P["root"], "location", fr, (1.75 + (0.04 if i % 2 else -0.04), -0.45, 0.55))
            caps3("CURTIS IS\nUN-SHAVING", "ONE HAIR\nAT A TIME", "MAD AS HELL", (WHITE, BROWN, RED), cuts=(0.34, 0.66))
            cam_key(c, 1, (0.5, -5.6, 3.6), (0.5, 0, 3.0), lens=30); cam_key(c, N, (0.5, -4.6, 3.5), (0.5, 0, 3.05), lens=30)

    elif name == "cloud":
        sky((0.7, 0.8, 0.92), peaks=False)
        rig, D, T = side_truck((0, 2, 0), 0); expr(D, 1, eyes="wide")
        C = cloudo((0, -1.5, 3.0), 1.0)
        for o in C["root"].children:
            pass
        K(rig, "location", 1, (8, 2, 0), "LINEAR"); K(rig, "location", N, (-6, 2, 0), "LINEAR")
        mouth_go(C["mouth"], f(0.5), f(0.95), amt=4)
        rnd = random.Random(1)
        for k in range(40): b = ball((rnd.uniform(0.8, 1.6),) * 3, WHITE, (rnd.uniform(-15, 15), rnd.uniform(-6, 6), rnd.uniform(0.5, 6)), sub=1)
        caps3("THROUGH A\nCLOUD", "THE CLOUD SAYS:", "USE THE DOOR,\nASSHOLE", (WHITE, LBLUE, RED), cuts=(0.3, 0.5))
        cam_key(c, 1, (0.0, -12.5, 3.4), (0, 0, 3.0), lens=28); cam_key(c, N, (0.0, -10.5, 3.4), (0, 0, 3.0), lens=28)

    elif name == "stars":
        sky(NIGHT, exp=0.8, peaks=False); rnd = random.Random(5)
        a, b = f(0.3), f(0.62)
        for k in range(60):
            s = rnd.uniform(0.1, 0.2); o = box((s, s, s), WHITE, (rnd.uniform(-8, 8), rnd.uniform(2, 10), rnd.uniform(0, 12)))
            K(o, "location", 1, tuple(o.location), "LINEAR"); K(o, "location", a, (o.location[0] + 0.5, o.location[1], o.location[2] - 4), "LINEAR"); hide_from(o, a)
        for k in range(90):
            s = rnd.uniform(0.06, 0.16); o = box((s, 0.02, s), (1, 1, 0.8), (rnd.uniform(-12, 12), 14, rnd.uniform(-2, 16))); appear_at(o, a + rnd.randint(0, 6), pop=False)
            [K(o, "scale", fr, (s * (1.4 if (j + k) % 2 else 0.6), 0.02, s)) for j, fr in enumerate(range(a + 8, N, 9))]
        sn = plane((60, 60), SNOW, (0, 0, -0.03)); hide_from(sn, a)
        rig, D, T = side_truck((0, 3, 0), 0); expr(D, b + 2, eyes="wide")
        K(rig, "location", 1, (8, 3, 0), "LINEAR"); K(rig, "location", b, (2, 3, 0), "LINEAR"); K(rig, "location", N, (1.5, 3, 0), "LINEAR")
        V = vend((-2.8, -0.6, 0), 1.0); appear_at(V["root"], b); mouth_go(V["mouth"], b + 8, N, amt=3)
        caps3("SNOW", "STARS", "ONE VENDING MACHINE.\nOUT OF ORDER.", (SNOW, YEL, RED), cuts=(0.3, 0.62))
        cam_key(c, 1, (-0.8, -11.5, 3.2), (-0.8, 0, 2.8), lens=28); cam_key(c, N, (-1.4, -9.8, 3.0), (-1.4, 0, 2.6), lens=28)

    elif name in ("top", "quiet", "tink_out"):
        sky((0.38, 0.62, 0.95), peaks=False); cloudbank(-9)
        spire((0, 0, 0)); rig, D, T = side_truck((-4.5, 0, 0.04), 0)
        if name == "top":
            K(rig, "location", 1, (-4.5, 0, 4.0)); K(rig, "location", f(0.35), (-4.5, 0, 0.3)); K(rig, "location", f(0.45), (-4.5, 0, 0.04))
            for i, fr in enumerate(range(f(0.45), f(0.75), 4)): K(T, "rotation_euler", fr, (R(1.5 if i % 2 else -1.5), 0, R(-90)))
            expr(D, f(0.5), eyes="closed")
            caps3("THE VERY TOP", "REAL GENTLE", "ON A CARD TABLE", (WHITE, LBLUE, (0.4, 0.85, 0.5)), cuts=(0.3, 0.55))
            cam_key(c, 1, (2.0, -28, 7.0), (2.0, 0, 1.0), lens=28); cam_key(c, f(0.5), (1.0, -20, 4.0), (1.0, 0, 1.2), lens=28); cam_key(c, N, (0.6, -8.0, -1.2), (0.3, 0, 0.3), lens=28)
        else:
            D["root"].parent = None; D["root"].location = (-6.6, -0.6, 1.95); D["root"].rotation_euler = (0, 0, 0); D["root"].scale = (1, 1, 1)
            for lp in D["legs"]: lp.rotation_euler = (R(-80), 0, 0)
            D["hips"].location = (0, 0, 0.45)
            expr(D, 1, eyes="normal"); expr(D, f(0.6), eyes="wide"); K(D["neck"], "rotation_euler", f(0.55), (0, 0, 0)); K(D["neck"], "rotation_euler", f(0.62), (0, 0, R(20))); K(D["neck"], "rotation_euler", f(0.7), (0, 0, R(-20))); K(D["neck"], "rotation_euler", f(0.78), (0, 0, 0))
            for i, fr in enumerate(range(f(0.7), N, 4)): K(D["root"], "location", fr, (-6.6 + (0.03 if i % 2 else -0.03), -0.6, 1.95))
            caps3("IT'S QUIET\nUP THERE", "FIRST QUIET\nIN YEARS", "HE FUCKING\nHATES IT", (WHITE, LBLUE, RED), cuts=(0.33, 0.62))
            cam_key(c, 1, (-5.6, -9.5, 3.6), (-6.2, 0, 2.8), lens=30); cam_key(c, N, (-6.2, -7.0, 3.4), (-6.5, 0, 3.0), lens=30)

    elif name == "guest":
        sky((0.38, 0.62, 0.95), peaks=False); cloudbank(-9); spire((0, 0, 0))
        pd = empty("pod", None, (0, -0.2, 0.04)); box((0.5, 0.5, 1.0), WOOD, (0, 0, 0.5), pd); box((1.6, 1.0, 0.08), WOOD, (0, 0, 1.05), pd, rot=(R(-20), 0, 0))
        bk = empty("book", pd, (0, -0.05, 1.12)); bk.rotation_euler = (R(-20), 0, 0)
        for x in (-0.36, 0.36): box((0.7, 0.9, 0.05), (0.97, 0.95, 0.88), (x, 0, 0), bk)
        text("GUEST BOOK", 0.12, INK, (-0.36, 0.3, 0.04), bk, rot=(0, 0, 0), extrude=0.005)
        rows = ["Curtis - hi", "Goat - buy", "sunscreen"]
        for i, r_ in enumerate(rows): text(r_, 0.09, (0.3, 0.3, 0.6), (-0.36, 0.1 - i * 0.13, 0.04), bk, rot=(0, 0, 0), extrude=0.005)
        w1 = text("NICE VIEW,", 0.13, RED, (0.36, 0.2, 0.04), bk, rot=(0, 0, R(3)), extrude=0.005); w2 = text("SHIT PARKING", 0.11, RED, (0.36, -0.02, 0.04), bk, rot=(0, 0, R(3)), extrude=0.005)
        appear_at(w1, f(0.4), pop=False); appear_at(w2, f(0.62), pop=False)
        D = dale_close((0.3, 0.85, 0.04), 0); arms(D, 1, r=(60, 0)); pen = empty("pen", D["hands"][1], (0, -0.05, -0.05)); cyl(0.03, 0.3, (0.2, 0.3, 0.8), (0, 0, -0.1), pen, verts=6)
        for i, fr in enumerate(range(f(0.38), f(0.8), 3)): K(D["arms"][1], "rotation_euler", fr, (R(-62), 0, R(8 if i % 2 else -8)))
        caps3("A GUEST BOOK", "NICE VIEW,", "SHIT PARKING", (WHITE, YEL, RED), cuts=(0.35, 0.6))
        cam_key(c, 1, (-0.2, -1.9, 2.9), (0, -0.1, 1.15), lens=30); cam_key(c, N, (0.0, -1.6, 2.8), (0.05, -0.1, 1.15), lens=30)

    elif name == "tink":
        reset((0.06, 0.06, 0.08)); bpy.context.scene.view_settings.exposure = 0.7
        box((2.6, 14, 0.2), (0.4, 0.38, 0.36), (0, 5, -0.1)); [box((0.2, 14, 3.4), (0.75, 0.75, 0.78), (x, 5, 1.7)) for x in (-1.4, 1.4)]; box((3, 0.2, 3.4), (0.7, 0.7, 0.72), (0, 12, 1.7))
        for x in (-0.9, -0.45, 0, 0.45, 0.9):
            for z in range(6):
                for y in (3.0, 3.5, 4.0): can((x, y, 0.25 + z * 0.46), s=1.0).rotation_euler = (R(90), 0, 0)
        cn = can((0.6, 1.2, 0.2), s=1.0); r0 = f(0.15)
        K(cn, "location", r0, (0.6, 1.2, 0.2), "LINEAR"); K(cn, "location", f(0.55), (-0.85, 0.9, 0.2), "LINEAR"); K(cn, "rotation_euler", r0, (0, 0, 0), "LINEAR"); K(cn, "rotation_euler", f(0.55), (0, R(-360), 0), "LINEAR")
        t = text("TINK", 0.6, YEL, (-0.6, 0.6, 1.0), extrude=0.03); appear_at(t, f(0.58)); m = facebits(cn, (0, -0.24, 0.0), s=0.3)
        caps3("BACK IN\nTHE TRAILER", "ONE CAN OF SOUP\nROLLS OVER", "", (WHITE, RED, WHITE), cuts=(0.25, 0.9))
        cam_key(c, 1, (0.6, -3.5, 1.2), (0, 1.5, 0.6), lens=28); cam_key(c, N, (-0.2, -2.2, 0.9), (-0.4, 1.2, 0.4), lens=28)

    elif name == "dare":
        reset((0.06, 0.06, 0.08)); bpy.context.scene.view_settings.exposure = 0.75
        box((6, 0.2, 4), (0.75, 0.75, 0.78), (0, 2.5, 2)); plane((20, 20), (0.4, 0.38, 0.36))
        D = dale_close((0, 0, 0), 0); arms(D, 1, r=(0, 10)); K(D["arms"][1], "rotation_euler", f(0.15), (R(-90), 0, 0)); [K(D["arms"][1], "rotation_euler", fr, (R(-90 if i % 2 else -100), 0, 0)) for i, fr in enumerate(range(f(0.2), N, 6))]
        expr(D, 1, eyes="wide"); talk(D, f(0.1), f(0.9)); K(D["neck"], "rotation_euler", f(0.2), (R(12), 0, 0))
        cn = can((1.2, -1.0, 0.2)); K(cn, "rotation_euler", 1, (0, 0, 0)); [K(cn, "rotation_euler", fr, (0, R(6 if i % 2 else -6), 0)) for i, fr in enumerate(range(f(0.6), N, 5))]
        caps3("DALE SAYS:", "DON'T YOU\nGODDAMN DARE", "", (WHITE, RED, WHITE), cuts=(0.25, 0.9))
        cam_key(c, 1, (0.6, -4.6, 2.0), (0.4, 0, 1.6), lens=30); cam_key(c, N, (0.5, -3.6, 2.0), (0.4, 0, 1.7), lens=30)

    elif name == "backwards":
        sky((0.38, 0.62, 0.95), peaks=False); cloudbank(-9); spire((0, 0, 0))
        rig, D, T = side_truck((-4.5, 0, 0.04), 0); expr(D, 1, eyes="wide", mouth="huge")
        K(rig, "location", f(0.1), (-4.5, 0, 0.04)); K(rig, "location", f(0.35), (2.0, 0, -0.5)); K(rig, "rotation_euler", f(0.15), (0, 0, 0)); K(rig, "rotation_euler", f(0.4), (0, R(-35), 0)); K(rig, "location", N, (12, 0, -14), "LINEAR")
        C = cloudo((-10, 6, -4), 0.8, face_on=False); K(C["root"], "location", 1, (-10, 6, -4)); K(C["root"], "location", N, (-4, 6, 6))
        G = goat((-6, 4, -6), 90, 0.8); K(G["root"], "location", 1, (-6, 4, -6)); K(G["root"], "location", N, (-2, 4, 2))
        for k in range(5): t = text("<<", 1.2, YEL, (-6 + k * 3, -2, 4 - k), extrude=0.03); appear_at(t, f(0.15 + k * 0.1)); hide_from(t, f(0.15 + k * 0.1) + 12)
        caps3("THE WHOLE TRUCK\nROLLS BACKWARDS", "AND SO DOES", "EVERYTHING\nELSE", (WHITE, YEL, RED), cuts=(0.4, 0.62))
        cam_key(c, 1, (0.0, -24, 3.0), (0.0, 0, 0.5), lens=28); cam_key(c, N, (4.0, -26, -2.0), (4.0, 0, -3.0), lens=28)

    elif name == "spit":
        sky(NIGHT, exp=0.8, peaks=False); rnd = random.Random(5)
        for k in range(70): s = rnd.uniform(0.06, 0.16); box((s, 0.02, s), (1, 1, 0.8), (rnd.uniform(-12, 12), 14, rnd.uniform(-2, 16)))
        plane((60, 60), (0.3, 0.3, 0.35), (0, 0, -0.03))
        V = vend((-0.9, 0.2, 0), 1.0); D = dale_close((1.0, -0.6, 0), 30); mouth_go(V["mouth"], f(0.03), f(0.4), amt=3)
        bill = money(None, (0.75, -0.9, 1.2)); K(bill, "location", f(0.1), (0.75, -0.9, 1.2)); K(bill, "location", f(0.3), (-0.4, -0.35, 1.25)); hide_from(bill, f(0.31))
        K(D["arms"][0], "rotation_euler", f(0.08), (0, 0, 0)); K(D["arms"][0], "rotation_euler", f(0.15), (R(-60), 0, 0)); K(D["arms"][0], "rotation_euler", f(0.3), (0, 0, 0)); expr(D, f(0.2), eyes="wide")
        cs = f(0.5)
        C = cloudo((40, 2, 5), 1.0)
        D2 = dale_close((40, -1.5, 2.2), 180); D2["root"].rotation_euler = (R(-70), 0, R(180)); arms(D2, 1, l=(170, 20), r=(170, 20))
        K(D2["root"], "location", cs, (40, -1.0, 3.6)); K(D2["root"], "location", cs + 10, (40, -4.0, 1.2)); K(D2["root"], "location", N, (40, -4.6, 0.5)); expr(D2, cs, eyes="wide", mouth="huge")
        K(D2["root"], "rotation_euler", cs, (R(-70), 0, R(180))); K(D2["root"], "rotation_euler", N, (R(-95), 0, R(180)))
        puff((40, -2.0, 3.5), cs, n=8, col=WHITE, size=0.5, rise=0.4, gap=2, life=18, drift=(0, -2))
        mouth_go(C["mouth"], cs - 4, cs + 10, amt=6)
        plane((40, 40), (0.3, 0.3, 0.35), (40, 0, -0.03))
        caps3("TAKES BACK A DOLLAR\nHE NEVER GAVE IT", "THE CLOUD\nSPITS HIM OUT", "ASS FIRST", (WHITE, LBLUE, RED), cuts=(0.48, 0.72))
        cam_key(c, 1, (0.4, -6.4, 2.0), (0, 0, 1.6), lens=28); cut(cs, (0.3, -5.8, 2.0), (0, 0, 1.6), 28, (40.5, -12.5, 3.5), (40, 0, 2.6), 28); cam_key(c, N, (40.3, -11.0, 3.0), (40, 0, 2.4), lens=28)

    elif name == "parks":
        sky(); tilt = -9; tt = math.radians(tilt); mountain_road(tilt); pines(25, yr=(12, 40), z=-4)
        rig, D, T = side_truck((-30, 0, -30 * math.tan(-tt)), tilt); expr(D, 1, eyes="wide")
        ux, uz = math.cos(tt), math.sin(-tt)
        p = lambda u: (-30 + ux * u, 0, (-30 + ux * u) * math.tan(-tt))
        K(rig, "location", 1, p(0), "LINEAR"); K(rig, "location", f(0.75), p(46), "LINEAR"); K(rig, "location", N, p(48))
        for k in range(5): t = text("<<", 1.2, YEL, (-20 + k * 9, -2, 8), extrude=0.03); appear_at(t, f(0.1 + k * 0.12)); hide_from(t, f(0.1 + k * 0.12) + 10)
        fl = sign("MOUNTAINTOP PARKING", (18, 2, 3.0), size=(4.4, 0.15, 0.9), color=GREEN, tcol=WHITE, tsize=0.38); fl.location = (16.5, 4.5, -16.5 * math.tan(-tt) + 4.5)
        caps3("SHOOTS OUT\nTHE BOTTOM", "BACKS UP\nTHE HIGHWAY", "LIKE NOTHING\nHAPPENED", (WHITE, YEL, LBLUE), cuts=(0.3, 0.62))
        a0 = p(0); a1 = p(46); a2 = p(48)
        cam_key(c, 1, (a0[0] + 1, -16, a0[2] + 4.0), (a0[0], 0, a0[2] + 2.0), lens=26); cam_key(c, f(0.75), (a1[0] + 1, -16, a1[2] + 4.0), (a1[0], 0, a1[2] + 2.0), lens=26); cam_key(c, N, (a2[0] + 1, -15, a2[2] + 4.0), (a2[0], 0, a2[2] + 2.0), lens=26)

    elif name == "brakes":
        reset((0.12, 0.1, 0.14)); bpy.context.scene.view_settings.exposure = 0.75; plane((40, 40), ASPH)
        box((10, 1.0, 0.5), INK, (0, 1.5, 2.6)); BR = []
        for x in (-1.5, 1.5):
            g = empty("drum", None, (x, 0.5, 1.4)); cyl(1.05, 0.7, TIRE, (0, 0.2, 0), g, rot=(R(90), 0, 0), verts=18); cyl(0.85, 0.75, GRAY, (0, 0.15, 0), g, rot=(R(90), 0, 0), verts=18)
            for k in range(8): a = k * 0.785; cyl(0.06, 0.05, METAL, (0.6 * math.cos(a), -0.24, 0.6 * math.sin(a)), g, rot=(R(90), 0, 0), verts=6)
            m = facebits(g, (0, -0.26, 0.05), s=1.4, brow="sad"); BR.append((g, m))
            fc = m.parent
            for o in fc.children: pass
        for i, (g, m) in enumerate(BR):
            mouth_go(m, f(0.05) + i * 3, f(0.6), amt=3)
            for j, fr in enumerate(range(f(0.65), N, 8)): K(g, "rotation_euler", fr, (0, R(5 if (i + j) % 2 else -5), 0))
        for k in range(3): t = text("z", 0.5, LBLUE, (-2.2 + k * 0.5, 0.0, 2.8 + k * 0.45), extrude=0.03); appear_at(t, 2); hide_from(t, f(0.3))
        for k in range(4):
            t = text("LIAR" if k % 2 else "LIES", 0.4, RED, ((-2.5, 2.4, -2.3, 2.6)[k], -0.3, (0.6, 0.4, 2.6, 2.7)[k]), extrude=0.02); appear_at(t, f(0.68) + k * 4)
        caps3("THE BRAKES:", "SORRY, WE\nDOZED OFF", "LYING THROUGH\nTHEIR TEETH", (WHITE, LBLUE, RED), cuts=(0.2, 0.62))
        cam_key(c, 1, (0.0, -6.8, 1.9), (0, 0, 1.6), lens=28); cam_key(c, N, (0.0, -5.6, 1.8), (0, 0, 1.6), lens=28)

    elif name == "gear":
        sky(); plane((300, 300), ROCK, (0, 0, -0.02)); pines(40, yr=(14, 60), z=-6, xr=(-30, 30))
        T = semi((0, 4, 0), 0, trailer=False); D = person("dale"); D["root"].location = (0, 2.95, 1.05); arms(D, 1, l=(40, 5), r=(40, 5))
        bpy.ops.mesh.primitive_torus_add(major_radius=0.42, minor_radius=0.05, major_segments=16, minor_segments=6, location=(-0.4, 2.62, 2.8), rotation=(R(70), 0, 0)); bpy.context.object.data.materials.append(mat(GRAY))
        st = empty("stick", None, (0.65, 2.55, 1.9)); cyl(0.03, 0.8, METAL, (0, 0, 0.4), st, verts=6); ball((0.16, 0.16, 0.16), INK, (0, 0, 0.82), st)
        g0 = f(0.5); K(st, "rotation_euler", g0 - 4, (0, 0, 0)); K(st, "rotation_euler", g0, (R(-30), 0, 0))
        K(D["arms"][1], "rotation_euler", g0 - 8, (R(-40), R(-5), 0)); K(D["arms"][1], "rotation_euler", g0 - 3, (R(-55), R(-25), 0)); K(D["arms"][1], "rotation_euler", g0 + 2, (R(-30), R(-25), 0))
        talk(D, f(0.03), f(0.4)); expr(D, f(0.6), eyes="closed")
        K(T, "rotation_euler", g0 + 4, (0, 0, 0)); K(T, "rotation_euler", g0 + 14, (R(-8), 0, 0)); K(T, "location", g0 + 4, (0, 4, 0)); K(T, "location", N, (0, -3, -1.5))
        K(D["root"], "location", g0 + 4, (0, 2.95, 1.05)); K(D["root"], "location", N, (0, -4.05, -0.45))
        caps3("GOOD ENOUGH\nFOR ME", "DROPS IT\nIN GEAR", "", (WHITE, YEL, WHITE), cuts=(0.45, 0.95))
        cam_key(c, 1, (0.4, -2.6, 3.4), (0, 2.4, 2.8), lens=28); cam_key(c, g0, (0.3, -2.0, 3.3), (0, 2.4, 2.75), lens=28); cam_key(c, N, (0.6, -9.5, 2.0), (0, -1, 1.2), lens=28)

    h.finalize_caps()
    bpy.context.scene.frame_set(1)
    return N


if __name__ == "__main__":
    k = int(sys.argv[1]); N = int(sys.argv[2]); out = sys.argv[3]
    build(SHOTS[k][1], N)
    from kit import render_frames
    render_frames(out, N)
