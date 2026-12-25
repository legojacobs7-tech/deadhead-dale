"""Episode 65: Stop, Slow (random pick 2026-12-16-B)."""
import sys, random, math
sys.path.insert(0, "/home/claude/deadhead-dale/studio")

S = [l for l in '''Dale's sitting in his truck at a one-lane construction zone outside Chadron, Nebraska, and the flagger will not flip the goddamn sign.
The flagger's a stork in a hard hat, standing on one leg, and the sign says STOP.
Dale's coffee goes cold. Then it gets hot again. Now he doesn't trust that shit at all.
Finally, the stork flips the sign. It says, SIT UP STRAIGHT.
Dale sits up straight, and he doesn't know why the hell he did that.
Flip. CALL YOUR SISTER. Forty trucks go quiet, and forty truckers call their goddamn sisters.
Flip. TRADE PANTS WITH THE GUY BEHIND YOU. The guy behind him is a figure skater named Walt.
Now Dale's in sequins, and it kills him to say it, but his ass looks fantastic.
Flip. SLOW. Everybody starts their engines. Flip. DANCE. Oh, for fuck's sake.
So forty truckers slow dance down the centerline, and a cement mixer cries on Dale's shoulder, because nobody's ever asked her before.
Dale walks up there and says, who the hell is writing this shit?
The stork says, I just hold it, man, and he turns it around to look. It says, TELL HIM, KEVIN.
Kevin falls apart. He says, there's no construction. There was never any fucking construction.
He put out one cone in April, because he was lonely, and people stopped.
Well, goddamn. Nobody knows what to say, so Walt lights a grill.
They stay all weekend. Somebody builds a gazebo. It's the nicest damn road in Nebraska.
Then a real road crew pulls up, says, who the fuck put a gazebo in the road, and sets out four hundred cones.
They hire Kevin on the spot, and they give him a brand-new sign, and it only says the two damn things.
Dale climbs back up in his truck, still in the sequins, and Kevin looks him dead in the eye and turns it to STOP.'''.split("\n")]

SHOTS = list(enumerate(['zone', 'stork', 'coffee', 'situp', 'sitsup', 'sister', 'pants', 'sequins', 'slow', 'dance',
                        'writing', 'kevin', 'confess', 'april', 'grill', 'gazebo', 'crew', 'hired', 'back']))

SFX = {"zone": [(0.35, "horn", 0.4)],
       "stork": [(0.3, "storkclack", 0.7)],
       "coffee": [(0.42, "sizzle", 0.4), (0.85, "gasp", 0.3)],
       "situp": [(0.3, "signflip", 0.7)],
       "sitsup": [(0.15, "squeak", 0.4)],
       "sister": [(0.03, "signflip", 0.6), (0.5, "ring", 0.5)],
       "pants": [(0.03, "signflip", 0.6), (0.72, "skates", 0.5)],
       "sequins": [(0.2, "shaker", 0.4), (0.82, "rimshot", 0.3)],
       "slow": [(0.03, "signflip", 0.6), (0.2, "truckstart", 0.7), (0.55, "signflip", 0.6), (0.82, "scratch", 0.3)],
       "dance": [(0.02, "slowsax", 0.8), (0.68, "sob", 0.4)],
       "writing": [(0.1, "steps", 0.5)],
       "kevin": [(0.45, "signflip", 0.5), (0.72, "gasp", 0.4)],
       "confess": [(0.15, "tinysobs", 0.5)],
       "april": [(0.2, "countcrickets", 0.5), (0.75, "buickhonk", 0.4)],
       "grill": [(0.5, "lighter", 0.5), (0.7, "sizzle", 0.4)],
       "gazebo": [(0.2, "ratchet", 0.4), (0.7, "party", 0.4)],
       "crew": [(0.08, "beep", 0.5), (0.62, "conedrop", 0.8)],
       "hired": [(0.4, "applause", 0.4)],
       "back": [(0.2, "steps", 0.3), (0.45, "slam", 0.5), (0.85, "signflip", 0.6)]}
SFX = {k: [x for x in v if x[2] > 0] for k, v in SFX.items()}

INK = (0.08, 0.08, 0.1); GOLD = (0.95, 0.75, 0.15); RED = (0.85, 0.1, 0.08); YEL = (0.98, 0.82, 0.15); ORNG = (0.98, 0.45, 0.05)
SEQ = (0.72, 0.25, 0.78); SEQ2 = (0.95, 0.75, 0.95); SKY = (0.55, 0.75, 0.95); TAN = (0.85, 0.75, 0.55); CAB = (0.3, 0.3, 0.33)
DASH = (0.18, 0.18, 0.2); GLASS = (0.6, 0.8, 0.95); COFFEE = (0.35, 0.2, 0.1); MIX = (0.9, 0.9, 0.88); MIXO = (0.95, 0.55, 0.15)
WOOD = (0.62, 0.42, 0.24); GREEN = (0.25, 0.6, 0.3); PINK = (0.98, 0.65, 0.75); NIGHT = (0.12, 0.14, 0.3)


def build(name, N):
    import bpy
    from kit import (reset, person, cam_key, arms, walk, expr, talk, face, hide_from, K, box, ball, cyl, cone, plane, text, empty,
                     R, WHITE, BLACK, SKIN, BROWN, MOUTH, sign, confetti, semi, highway, trucker)
    from common import tools
    h = tools(N); f = h.f; appear_at = h.appear_at; caps3 = h.caps3; cut = h.cut; mouth_go = h.mouth_go
    facebits = h.facebits; hop = h.hop; puff = h.puff; sparks = h.sparks; drips = h.drips; bubble = h.bubble; c = None

    # ------------------------------------------------------------ props
    def road(exp=0.9, cones=True):
        reset(SKY); bpy.context.scene.view_settings.exposure = exp; highway()
        if cones:
            for y in range(-40, 60, 3):
                if not (-17 < y < -7): tcone((0.0, y, 0))
        sign("ROAD WORK\nAHEAD", (-8.5, -12, 2.6), size=(2.6, 0.12, 1.6), color=ORNG, tcol=INK, tsize=0.42, rot=(0, 0, R(-15)))

    def tcone(loc, s=1.0, parent=None):
        g = empty("tc", parent, loc); g.scale = (s,) * 3; box((0.5, 0.5, 0.06), ORNG, (0, 0, 0.03), g); cone(0.2, 0.04, 0.7, ORNG, (0, 0, 0.4), g, verts=8); cyl(0.13, 0.1, WHITE, (0, 0, 0.45), g, verts=8); return g

    def paddle(parent, labels, loc=(0, 0, 0)):
        """Octagon sign on a pole; each label gets its own face plate. Returns (root, [plates])."""
        g = empty("pad", parent, loc); cyl(0.04, 2.0, (0.6, 0.6, 0.62), (0, 0, -1.0), g, verts=6); P = []
        for lab, col in labels:
            p = empty("plate", g, (0, 0, 0.55)); cyl(0.62, 0.05, col, (0, 0, 0), p, rot=(R(90), 0, 0), verts=8); cyl(0.66, 0.04, WHITE, (0, 0.01, 0), p, rot=(R(90), 0, 0), verts=8)
            lines = lab.split("\n"); n = len(lines); ts = 0.34 if max(len(l) for l in lines) <= 5 else (0.17 if max(len(l) for l in lines) <= 10 else 0.12)
            for i, ln in enumerate(lines): text(ln, ts, WHITE, (0, -0.05, (n - 1) / 2 * ts * 1.15 - i * ts * 1.15), p, extrude=0.01)
            P.append(p)
        return g, P

    def show_seq(g, P, times, spin=True):
        """Plate i shows from times[i] (first from frame 1). Spin the paddle at each change."""
        for i, p in enumerate(P):
            if i > 0: K(p, "scale", 1, (0, 0, 0), "CONSTANT"); K(p, "scale", times[i], (1, 1, 1), "CONSTANT")
            if i + 1 < len(P): K(p, "scale", times[i + 1], (0, 0, 0), "CONSTANT")
            if i > 0 and spin: K(g, "rotation_euler", times[i] - 4, (0, 0, R(360 * (i - 1)))); K(g, "rotation_euler", times[i] + 2, (0, 0, R(360 * i)))

    def stork(loc, rot=0, s=1.0, labels=None):
        g = empty("stork", None, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s,) * 3
        cyl(0.03, 1.3, ORNG, (0, 0, 0.65), g, verts=5); box((0.2, 0.3, 0.04), ORNG, (0, -0.1, 0.02), g)
        tl = empty("tuck", g, (0.12, 0, 1.15)); cyl(0.03, 0.5, ORNG, (0, 0, -0.2), tl, rot=(R(50), 0, 0), verts=5)
        body = empty("sb", g, (0, 0, 1.55)); ball((0.6, 0.95, 0.6), WHITE, (0, 0.1, 0), body)
        for x in (-1, 1): box((0.08, 0.7, 0.35), WHITE, (x * 0.3, 0.15, 0.02), body); box((0.09, 0.3, 0.3), BLACK, (x * 0.3, 0.55, 0.0), body)
        box((0.06, 0.08, 0.1), (0.9, 0.4, 0.05), (0, -0.4, 0.15), body)
        nk = empty("sn", body, (0, -0.3, 0.2)); [ball((0.18, 0.18, 0.22), WHITE, (0, -0.02 * k, 0.15 * k), nk) for k in range(6)]
        hd = empty("sh", nk, (0, -0.12, 1.0)); ball((0.32, 0.36, 0.3), WHITE, (0, 0, 0), hd)
        bk = empty("beak", hd, (0, -0.16, -0.02)); cone(0.06, 0.01, 0.75, ORNG, (0, -0.35, 0), bk, rot=(R(-90), 0, 0), verts=5)
        for x in (-0.12, 0.12): box((0.05, 0.05, 0.06), BLACK, (x, -0.1, 0.07), hd)
        hh = empty("hh", hd, (0, 0, 0.14)); ball((0.42, 0.46, 0.24), YEL, (0, 0, 0.0), hh); box((0.46, 0.5, 0.03), YEL, (0, -0.04, -0.06), hh)
        wing = empty("wing", body, (0.32, -0.1, 0.05))
        pad = None
        if labels: pad = paddle(wing, labels, (0.15, -0.25, 0.4))
        return dict(root=g, body=body, head=hd, neck=nk, beak=bk, wing=wing, pad=pad)

    def clack(S_, f0, f1, rate=3):
        for j, fr in enumerate(range(f0, f1, rate)): K(S_["beak"], "rotation_euler", fr, (R(-10 if j % 2 else 0), 0, 0))

    def mug(parent, loc=(0, 0, 0)):
        g = empty("mug", parent, loc); cyl(0.13, 0.25, WHITE, (0, 0, 0), g, verts=10); cyl(0.11, 0.01, COFFEE, (0, 0, 0.12), g, verts=10); box((0.05, 0.1, 0.14), WHITE, (0.14, 0, 0), g); return g

    def cab_interior(outside=True):
        """Dale's cab, looking forward (+y is out the windshield). Returns the seated Dale."""
        if outside: road(cones=True)
        cb = empty("cabi", None, (0, -12, 0))
        box((3.2, 0.1, 0.4), DASH, (0, 1.2, 1.55), cb); box((3.2, 0.9, 0.8), DASH, (0, 1.0, 1.0), cb)
        for x in (-1.55, 1.55): box((0.12, 0.12, 1.4), CAB, (x, 1.25, 2.4), cb)
        box((3.2, 0.12, 0.25), CAB, (0, 1.25, 3.15), cb); box((3.2, 3.0, 0.12), CAB, (0, -0.2, 3.25), cb)
        box((0.12, 3.0, 2.6), CAB, (-1.62, -0.2, 1.9), cb); box((0.1, 1.6, 0.9), GLASS, (-1.6, -0.2, 2.3), cb)
        sw = empty("wheel", cb, (-0.6, 0.65, 1.75)); sw.rotation_euler = (R(60), 0, 0); cyl(0.38, 0.06, INK, (0, 0, 0), sw, verts=14); cyl(0.3, 0.07, CAB, (0, 0, 0), sw, verts=14); box((0.6, 0.06, 0.06), INK, (0, 0, 0.0), sw)
        box((0.9, 0.9, 0.5), (0.45, 0.3, 0.2), (-0.6, -0.35, 0.8), cb); box((0.9, 0.2, 1.2), (0.45, 0.3, 0.2), (-0.6, -0.8, 1.6), cb)
        D = person("dale"); D["root"].parent = cb; D["root"].location = (-0.6, -0.35, 0.18); K(D["hips"], "location", 1, (0, 0, 0.92)); [K(l, "rotation_euler", 1, (R(-80), 0, 0)) for l in D["legs"]]
        D["root"].rotation_euler = (0, 0, R(180))
        return cb, D

    def sit_slouch(D, fr, slouch=True):
        K(D["torso"], "rotation_euler", fr, (R(-18) if slouch else 0, 0, 0)); K(D["neck"], "rotation_euler", fr, (R(14) if slouch else 0, 0, 0))

    def walt(loc, rot=0, pants=True):
        W = person("walt", shirt=SEQ, pants=SEQ if pants else (0.1, 0.2, 0.5), hat=None, belly=False, mustache=False, hair=(0.95, 0.8, 0.35))
        for l in W["legs"]: box((0.08, 0.55, 0.06), (0.8, 0.82, 0.86), (0, -0.06, -0.97), l); box((0.36, 0.5, 0.2), WHITE, (0, -0.06, -0.84), l)
        for k in range(10): rnd = random.Random(k); box((0.06, 0.03, 0.06), SEQ2, (rnd.uniform(-0.35, 0.35), -0.3, rnd.uniform(0.0, 0.8)), W["torso"])
        W["root"].location = loc; face(W, rot); return W

    def dale(loc, rot=0, sequins=False):
        D = person("dale", pants=SEQ if sequins else (0.1, 0.2, 0.5))
        if sequins:
            for l in D["legs"]:
                for k in range(5): rnd = random.Random(k + 7); box((0.05, 0.03, 0.05), SEQ2, (rnd.uniform(-0.12, 0.12), -0.17, rnd.uniform(-0.75, -0.1)), l)
        D["root"].location = loc; face(D, rot); return D

    def mixer(loc, rot=0, brow="sad"):
        g = empty("mixer", None, loc); g.rotation_euler = (0, 0, R(rot))
        box((2.4, 2.2, 2.6), MIXO, (0, -2.6, 1.9), g); box((2.2, 0.06, 1.0), GLASS, (0, -3.72, 2.5), g); box((2.4, 5.0, 0.6), (0.3, 0.3, 0.32), (0, 1.0, 0.9), g)
        dr = empty("drum", g, (0, 1.0, 2.6)); dr.rotation_euler = (R(-15), 0, 0); ball((2.2, 4.4, 2.2), MIX, (0, 0, 0), dr); [box((2.25, 0.3, 0.3), MIXO, (0, -1.4 + k * 0.9, 0), dr, rot=(0, R(30 * k), 0)) for k in range(4)]
        for y in (-2.6, 0.4, 2.2):
            for x in (-1.2, 1.2): cyl(0.5, 0.4, INK, (x, y, 0.5), g, rot=(0, R(90), 0), verts=12)
        m = facebits(g, (0, -3.76, 1.6), s=1.2, brow=brow); return dict(root=g, mouth=m)

    def gazebo(loc, s=1.0):
        g = empty("gaz", None, loc); g.scale = (s,) * 3; cyl(2.6, 0.3, WHITE, (0, 0, 0.15), g, verts=6)
        for k in range(6): a = k * math.pi / 3; box((0.18, 0.18, 2.6), WHITE, (2.3 * math.cos(a), 2.3 * math.sin(a), 1.6), g)
        cone(3.0, 0.1, 1.6, (0.55, 0.25, 0.2), (0, 0, 3.6), g, verts=6); ball((0.3, 0.3, 0.3), GOLD, (0, 0, 4.45), g)
        for k in range(6): a = k * math.pi / 3 + math.pi / 6; box((0.6, 0.05, 0.25), (0.9, 0.3, 0.4), (2.0 * math.cos(a), 2.0 * math.sin(a), 2.8), g, rot=(0, 0, a + math.pi / 2))
        return g

    def grill(loc):
        g = empty("grill", None, loc); ball((0.9, 0.9, 0.5), INK, (0, 0, 0.95), g); [cyl(0.03, 0.95, INK, (0.3 * math.cos(k * 2.1), 0.3 * math.sin(k * 2.1), 0.45), g, verts=5) for k in range(3)]
        box((0.85, 0.85, 0.02), (0.5, 0.5, 0.52), (0, 0, 1.1), g); [box((0.5, 0.15, 0.08), (0.55, 0.25, 0.15), (0, -0.25 + k * 0.25, 1.15), g) for k in range(3)]; return g

    def worker(name_, loc, rot=0, seed=0):
        P = person(name_, shirt=ORNG, pants=(0.25, 0.3, 0.45), hat="hardhat", belly=random.Random(seed).random() < 0.5, mustache=random.Random(seed + 1).random() < 0.5)
        for z in (0.2, 0.55): box((0.96, 0.64, 0.07), (0.85, 0.95, 0.3), (0, 0, z), P["torso"])
        P["root"].location = loc; face(P, rot); return P

    def vest(P):
        box((0.62, 0.62, 0.5), ORNG, (0, 0, 0.1), P["body"]); box((0.64, 0.3, 0.06), (0.85, 0.95, 0.3), (0, -0.2, 0.15), P["body"])

    # ------------------------------------------------------------ shots
    if name == "zone":
        road(); T = semi((2.4, -14, 0), 0, label="DALE FREIGHT"); St = stork((0.0, -24, 0), 0, 1.3, labels=[("STOP", RED)])
        for k in range(3): semi((2.4 + (0 if k % 2 else 0), 3.0 + k * 17, 0), 0, label=["HAULING", "FREIGHT", "LOGISTICS"][k], cab=[(0.2, 0.35, 0.7), (0.3, 0.55, 0.3), (0.95, 0.75, 0.1)][k])
        sg = sign("CHADRON, NE  5", (-8.0, -30, 3.2), size=(3.4, 0.12, 0.8), color=GREEN, tcol=WHITE, tsize=0.42, rot=(0, 0, R(-10)))
        caps3("ONE-LANE\nCONSTRUCTION ZONE", "OUTSIDE CHADRON,\nNEBRASKA", "WILL NOT FLIP THE\nGODDAMN SIGN", (ORNG, WHITE, RED), cuts=(0.35, 0.6))
        cam_key(c, 1, (9.0, -40, 5.0), (1.5, -18, 2.4), lens=26); cam_key(c, N, (6.0, -34, 3.6), (0.5, -22, 2.4), lens=28)

    elif name == "stork":
        road(); St = stork((0, 0, 0), 0, 1.0, labels=[("STOP", RED)]); clack(St, f(0.28), f(0.5))
        [K(St["head"], "rotation_euler", fr, (0, 0, R(10 if j % 2 else -10))) for j, fr in enumerate(range(f(0.5), N, 18))]
        caps3("THE FLAGGER:\nA STORK IN\nA HARD HAT", "ON ONE LEG", "THE SIGN\nSAYS STOP", (WHITE, ORNG, RED), cuts=(0.36, 0.62))
        cam_key(c, 1, (1.2, -6.0, 2.4), (0.1, 0, 2.0), lens=30); cam_key(c, N, (0.8, -4.6, 2.4), (0.1, 0, 2.2), lens=30)

    elif name == "coffee":
        St = stork((-0.3, 6, 0), 0, 1.3, labels=[("STOP", RED)]); cb, D = cab_interior()
        mg = mug(D["hands"][1], (0, -0.2, -0.05)); arms(D, 1, l=(40, 10), r=(70, -10)); sit_slouch(D, 1)
        st1 = f(0.05); stop_ = f(0.25); st2 = f(0.45)
        for k in range(6):
            o = ball((0.08, 0.08, 0.08), (0.92, 0.92, 0.92), (0, 0, 0)); o.parent = mg; rnd = random.Random(k)
            for fr in range(1, N, 18):
                ph = fr + k * 3; on = (ph < stop_ or ph > st2)
                K(o, "location", ph, (rnd.uniform(-0.05, 0.05), 0, 0.15), "LINEAR"); K(o, "location", ph + 17, (rnd.uniform(-0.15, 0.15), 0, 0.7), "LINEAR"); K(o, "scale", ph, (0.08, 0.08, 0.08) if on else (0, 0, 0), "CONSTANT")
        ic = sign("COLD", (0.2, -12.0, 3.0), size=(0.9, 0.08, 0.4), color=(0.6, 0.8, 1.0), tcol=INK, tsize=0.25); appear_at(ic, stop_); hide_from(ic, st2)
        ht = sign("HOT?!", (0.2, -12.0, 3.0), size=(0.9, 0.08, 0.4), color=RED, tcol=WHITE, tsize=0.25); appear_at(ht, st2)
        tr = f(0.72); expr(D, tr, eyes="wide"); K(D["neck"], "rotation_euler", tr, (R(14), 0, R(-25))); K(D["neck"], "rotation_euler", tr + 8, (R(20), 0, R(-25)))
        caps3("COFFEE GOES\nCOLD", "THEN IT GETS\nHOT AGAIN", "DOESN'T TRUST\nTHAT SHIT AT ALL", ((0.6, 0.8, 1.0), RED, WHITE), cuts=(0.3, 0.6))
        cam_key(c, 1, (1.1, -10.4, 3.0), (-0.5, -12.4, 2.2), lens=24); cam_key(c, N, (0.9, -10.6, 2.9), (-0.5, -12.4, 2.3), lens=24)

    elif name == "situp":
        road(); St = stork((0, 0, 0), 0, 1.0, labels=[("STOP", RED), ("SIT UP\nSTRAIGHT", (0.15, 0.45, 0.85))])
        fl = f(0.28); g, P = St["pad"]; show_seq(g, P, [1, fl]); clack(St, fl + 8, fl + 30)
        caps3("FINALLY", "THE STORK FLIPS\nTHE SIGN", "SIT UP\nSTRAIGHT", (WHITE, ORNG, (0.5, 0.75, 1.0)), cuts=(0.2, 0.5))
        cam_key(c, 1, (0.8, -5.4, 2.6), (0.1, 0, 2.2), lens=30); cam_key(c, N, (0.7, -3.8, 2.7), (0.2, 0, 2.5), lens=30)

    elif name == "sitsup":
        St = stork((-0.3, 6, 0), 0, 1.3, labels=[("SIT UP\nSTRAIGHT", (0.15, 0.45, 0.85))]); cb, D = cab_interior(); arms(D, 1, l=(50, 10), r=(50, -10)); sit_slouch(D, 1)
        su = f(0.12); sit_slouch(D, su - 1); sit_slouch(D, su + 3, slouch=False); expr(D, su + 3, eyes="wide")
        qm = text("?", 0.5, YEL, (-0.3, -12.3, 3.6), extrude=0.03); appear_at(qm, f(0.55)); [K(D["neck"], "rotation_euler", fr, (0, 0, R(12 if j % 2 else -12))) for j, fr in enumerate(range(f(0.5), N, 10))]
        caps3("DALE SITS UP\nSTRAIGHT", "DOESN'T KNOW\nWHY THE HELL", "HE DID THAT", (WHITE, YEL, RED), cuts=(0.35, 0.68))
        cam_key(c, 1, (1.1, -10.4, 3.0), (-0.5, -12.4, 2.2), lens=24); cam_key(c, N, (0.9, -10.6, 2.9), (-0.5, -12.4, 2.3), lens=24)

    elif name == "sister":
        road(); St = stork((-1.2, -6, 0), 0, 1.0, labels=[("SIT UP\nSTRAIGHT", (0.15, 0.45, 0.85)), ("CALL\nYOUR\nSISTER", (0.2, 0.6, 0.3))])
        g, P = St["pad"]; show_seq(g, P, [1, f(0.04)])
        for k in range(5):
            Tk = trucker("t%d" % k, k); Tk["root"].location = (3.5 + (k % 2) * 1.5, -2 + k * 2.6, 0); face(Tk, 200 + k * 5)
            ph = empty("ph", Tk["hands"][1], (0, -0.05, -0.05)); box((0.12, 0.06, 0.25), INK, (0, 0, 0), ph); arms(Tk, 1, l=(5, 5), r=(5, -5)); arms(Tk, f(0.35) + k * 3, l=(5, 5), r=(150, 30))
        for k in range(4): semi((7.5, -4 + k * 16, 0), 0, label="FREIGHT", cab=[(0.2, 0.35, 0.7), (0.3, 0.55, 0.3), (0.95, 0.75, 0.1), (0.5, 0.2, 0.5)][k])
        caps3("CALL YOUR SISTER", "FORTY TRUCKS\nGO QUIET", "FORTY TRUCKERS CALL\nTHEIR GODDAMN SISTERS", ((0.4, 0.85, 0.5), WHITE, RED), cuts=(0.25, 0.5))
        cam_key(c, 1, (0.5, -16, 3.6), (1.5, -4, 2.0), lens=26); cam_key(c, N, (-0.4, -13, 3.2), (2.6, 0, 2.0), lens=26)

    elif name == "pants":
        road(); St = stork((-1.4, -8, 0), 0, 1.0, labels=[("CALL\nYOUR\nSISTER", (0.2, 0.6, 0.3)), ("TRADE PANTS\nWITH THE GUY\nBEHIND YOU", (0.5, 0.2, 0.6))])
        g, P = St["pad"]; show_seq(g, P, [1, f(0.04)])
        D = dale((1.6, -3.0, 0), 160); W = walt((1.8, 1.2, 0), 200); hop(W["root"], f(0.6), N, h=0.0, rate=8)
        sp = f(0.62); [K(W["root"], "rotation_euler", fr, (0, 0, R(200 + 360 * j / 3))) for j, fr in enumerate(range(sp, min(N, sp + 24), 8))]
        nm = sign("WALT", (3.4, 1.6, 2.8), size=(1.3, 0.08, 0.5), color=SEQ, tcol=WHITE, tsize=0.36); appear_at(nm, f(0.55)); K(D["neck"], "rotation_euler", f(0.5), (0, 0, R(-120)))
        caps3("TRADE PANTS\nWITH THE GUY\nBEHIND YOU", "THE GUY BEHIND HIM:", "A FIGURE SKATER\nNAMED WALT", ((0.8, 0.5, 0.95), WHITE, SEQ2), cuts=(0.4, 0.55))
        cam_key(c, 1, (-1.0, -15, 3.4), (-0.6, -6, 2.4), lens=26); cam_key(c, f(0.5), (-0.4, -9, 2.8), (1.5, -1, 1.6), lens=26); cam_key(c, N, (-0.2, -6.5, 2.4), (1.8, 0.5, 1.5), lens=26)

    elif name == "sequins":
        road(); D = dale((0, 0, 0), 150, sequins=True); W = walt((-2.2, 1.0, 0), 200, pants=False)
        tw = f(0.45); K(D["root"], "rotation_euler", tw, (0, 0, R(150))); K(D["root"], "rotation_euler", tw + 10, (0, 0, R(330))); K(D["neck"], "rotation_euler", tw + 10, (0, 0, R(-140)))
        sparks(f(0.15), f(0.45), (0, 0, 0.9), n=18, color=SEQ2, spread=1.5, size=0.1); sparks(f(0.7), N, (0, 0.2, 1.0), n=18, color=(1, 1, 0.8), spread=1.4, size=0.1, seed=4)
        st = text("FANTASTIC", 0.45, GOLD, (0, -1.0, 2.6), extrude=0.03); appear_at(st, f(0.8)); expr(D, f(0.7), eyes="closed")
        caps3("NOW DALE'S\nIN SEQUINS", "IT KILLS HIM\nTO SAY IT", "HIS ASS LOOKS\nFANTASTIC", (SEQ2, WHITE, GOLD), cuts=(0.3, 0.62))
        cam_key(c, 1, (0.6, -5.4, 2.0), (0, 0, 1.2), lens=28); cam_key(c, N, (1.0, -4.2, 1.6), (0, 0, 1.1), lens=28)

    elif name == "slow":
        road(); St = stork((0, 0, 0), 0, 1.0, labels=[("TRADE PANTS\nWITH THE GUY\nBEHIND YOU", (0.5, 0.2, 0.6)), ("SLOW", ORNG), ("DANCE", (0.85, 0.3, 0.6))])
        g, P = St["pad"]; a = f(0.04); b = f(0.55); show_seq(g, P, [1, a, b])
        for k in range(3): semi((3.2, 6 + k * 16, 0), 180, label="FREIGHT", cab=[(0.2, 0.35, 0.7), (0.3, 0.55, 0.3), (0.95, 0.75, 0.1)][k]); puff((3.2 + 1.3, 6 + k * 16 + 0.9, 4.5), f(0.2) + k * 6, n=5, col=(0.3, 0.3, 0.32), size=0.6, gap=4, life=28)
        D = dale((-2.2, -2.0, 0), 20, sequins=True); fp = f(0.8); arms(D, fp - 2, l=(5, 5), r=(5, -5)); arms(D, fp + 3, l=(5, 5), r=(160, 30)); K(D["neck"], "rotation_euler", fp + 3, (R(20), 0, 0))
        caps3("SLOW", "EVERYBODY STARTS\nTHEIR ENGINES", "DANCE.\nOH, FOR\nFUCK'S SAKE", (ORNG, WHITE, PINK), cuts=(0.2, 0.55))
        cam_key(c, 1, (0.6, -6.0, 3.0), (0.3, 1.0, 2.4), lens=26); cam_key(c, N, (0.2, -5.0, 2.8), (0.2, 0.5, 2.4), lens=26)

    elif name == "dance":
        reset((0.95, 0.6, 0.45)); bpy.context.scene.view_settings.exposure = 0.85; highway()
        pairs = []
        for k in range(5):
            A = trucker("a%d" % k, k); B = trucker("b%d" % k, k + 11); y = 4 + k * 4.0
            A["root"].location = (-0.35, y, 0); B["root"].location = (0.35, y, 0); face(A, 90); face(B, -90); arms(A, 1, l=(80, -20), r=(80, 20)); arms(B, 1, l=(80, -20), r=(80, 20)); pairs.append((A, B, y))
        for j, fr in enumerate(range(1, N, 16)):
            for k, (A, B, y) in enumerate(pairs):
                a = (j + k) % 4
                for P in (A, B): K(P["root"], "location", fr, (P["root"].location[0], y + [0, 0.3, 0, -0.3][a], 0))
        D = dale((-3.2, -1.0, 0), 90, sequins=True); arms(D, 1, l=(80, -20), r=(80, 20)); M = mixer((-6.2, -2.0, 0), -90); drips(M["root"], [(-0.25, -3.8, 1.6), (0.25, -3.8, 1.6)], f(0.55), N, fall=1.2, size=0.1, per=10)
        [K(M["root"], "rotation_euler", fr, (0, R(3 if j % 2 else -3), R(-90))) for j, fr in enumerate(range(f(0.55), N, 8))]
        caps3("FORTY TRUCKERS\nSLOW DANCE", "A CEMENT MIXER\nCRIES ON DALE'S\nSHOULDER", "NOBODY'S EVER\nASKED HER BEFORE", (PINK, MIXO, WHITE), cuts=(0.4, 0.7))
        cam_key(c, 1, (3.0, -6.0, 4.0), (0, 8, 1.6), lens=26); cam_key(c, f(0.42), (2.6, -6.0, 3.2), (-1.0, 4, 1.6), lens=26); cam_key(c, N, (1.0, -13.0, 4.2), (-3.0, 0.5, 1.8), lens=26)

    elif name == "writing":
        road(); St = stork((0, 0, 0), -20, 1.0, labels=[("DANCE", (0.85, 0.3, 0.6))]); D = dale((2.6, -6.0, 0), 160, sequins=True); walk(D, 1, f(0.4), (2.6, -6.0, 0), (1.3, -1.4, 0), step=6); face(D, 145, f(0.4))
        tk = f(0.45); talk(D, tk, f(0.95)); arms(D, tk, l=(5, 5), r=(70, -40)); bu = bubble("WHO THE HELL IS\nWRITING THIS SHIT?", (2.4, -1.2, 3.8), col=RED, w=3.2, h=1.0, ts=0.28); appear_at(bu, f(0.5))
        caps3("DALE WALKS\nUP THERE", "WHO THE HELL\nIS WRITING", "THIS SHIT?", (WHITE, YEL, RED), cuts=(0.4, 0.7))
        cam_key(c, 1, (-1.8, -9.0, 3.0), (1.0, -2.5, 1.9), lens=26); cam_key(c, N, (-2.4, -6.0, 2.8), (0.8, -0.5, 2.3), lens=26)

    elif name == "kevin":
        road(); St = stork((0, 0, 0), 0, 1.0, labels=[("DANCE", (0.85, 0.3, 0.6)), ("TELL HIM,\nKEVIN.", INK)]); g, P = St["pad"]
        tu = f(0.42); show_seq(g, P, [1, tu + 4]); K(St["neck"], "rotation_euler", tu + 6, (0, 0, 0)); K(St["neck"], "rotation_euler", tu + 14, (R(25), 0, R(30)))
        D = dale((2.4, -1.4, 0), 120, sequins=True); expr(D, f(0.72), eyes="wide")
        cs = sign("KEVIN?", (-2.2, 0.8, 3.6), size=(1.8, 0.08, 0.6), color=WHITE, tcol=INK, tsize=0.42); appear_at(cs, f(0.75))
        caps3("I JUST HOLD IT,\nMAN", "HE TURNS IT\nAROUND", "TELL HIM,\nKEVIN.", (WHITE, ORNG, YEL), cuts=(0.35, 0.6))
        cam_key(c, 1, (2.4, -6.4, 2.8), (0.2, 0, 2.3), lens=28); cam_key(c, N, (3.0, -4.2, 2.4), (0.4, 0, 2.5), lens=28)

    elif name == "confess":
        road(); St = stork((0, 0, 0), 0, 1.0, labels=[("TELL HIM,\nKEVIN.", INK)]); St["pad"][0].rotation_euler = (0, 0, R(30)); K(St["body"], "rotation_euler", 1, (R(10), 0, 0))
        for j, fr in enumerate(range(1, N, 8)): K(St["body"], "rotation_euler", fr, (R(12), 0, R(4 if j % 2 else -4)))
        for x in (-0.12, 0.12):
            for k in range(3):
                t = box((0.06, 0.06, 0.09), (0.4, 0.7, 1.0), (x, -0.12, 0.0), St["head"])
                for fr in range(1 + k * 3, N, 9): K(t, "location", fr, (x, -0.14, 0.02), "LINEAR"); K(t, "location", fr + 8, (x * 2.5, -0.3, -0.7), "LINEAR")
        bu = bubble("THERE WAS NEVER\nANY CONSTRUCTION", (-1.1, 0.6, 3.3), col=RED, w=2.6, h=1.0, ts=0.28); appear_at(bu, f(0.45)); clack(St, f(0.12), N - 6, rate=4)
        caps3("KEVIN FALLS\nAPART", "THERE'S NO\nCONSTRUCTION", "NEVER ANY FUCKING\nCONSTRUCTION", (WHITE, ORNG, RED), cuts=(0.25, 0.5))
        cam_key(c, 1, (0.6, -5.2, 2.6), (0, 0, 2.6), lens=30); cam_key(c, N, (0.4, -3.8, 2.9), (0, 0, 2.9), lens=30)

    elif name == "april":
        reset((0.65, 0.85, 0.75)); bpy.context.scene.view_settings.exposure = 0.9; highway(); tcone((0, -1.0, 0), 1.3)
        St = stork((-1.8, 0.5, 0), 20, 1.0); K(St["neck"], "rotation_euler", 1, (R(30), 0, 0))
        sg = sign("APRIL", (-4.0, 3.0, 3.2), size=(2.2, 0.1, 0.8), color=(0.98, 0.75, 0.85), tcol=GREEN, tsize=0.5)
        for k in range(8): rnd = random.Random(k); cone(0.12, 0.0, 0.3, (0.95, 0.95, 0.4), (rnd.uniform(-9, -6), rnd.uniform(-6, 6), 0.15), verts=5)
        car = empty("car", None, (2.0, -30, 0)); box((1.9, 4.0, 1.0), (0.3, 0.5, 0.85), (0, 0, 0.8), car); box((1.7, 2.2, 0.8), (0.3, 0.5, 0.85), (0, 0.3, 1.6), car); box((1.6, 0.06, 0.6), GLASS, (0, -0.82, 1.65), car)
        for x in (-0.95, 0.95):
            for y in (-1.3, 1.3): cyl(0.38, 0.3, INK, (x, y, 0.38), car, rot=(0, R(90), 0), verts=10)
        cr = f(0.55); K(car, "location", 1, (2.0, -30, 0), "LINEAR"); K(car, "location", cr, (2.0, -4.0, 0)); K(St["neck"], "rotation_euler", cr + 4, (R(-10), 0, R(-30))); expr  # noqa
        hrt = text("<3", 0.6, RED, (-1.8, 0.0, 3.6), extrude=0.03); appear_at(hrt, cr + 8)
        caps3("ONE CONE\nIN APRIL", "BECAUSE HE\nWAS LONELY", "AND PEOPLE\nSTOPPED", (ORNG, (0.6, 0.8, 1.0), WHITE), cuts=(0.3, 0.6))
        cam_key(c, 1, (4.0, 7.0, 2.6), (-0.8, -0.5, 1.2), lens=26); cam_key(c, N, (5.0, 6.5, 2.8), (-0.2, -2.0, 1.2), lens=26)

    elif name == "grill":
        road(cones=False); tcone((-2.5, 2.0, 0)); St = stork((-1.2, 2.5, 0), 10, 1.0, labels=[("TELL HIM,\nKEVIN.", INK)]); D = dale((1.6, 1.8, 0), 200, sequins=True)
        for k in range(3): Tk = trucker("t%d" % k, k + 3); Tk["root"].location = (-3.8 + k * 1.2, 4.6, 0); face(Tk, 180)
        W = walt((0.4, -0.2, 0), 180, pants=False); G = grill((0.4, -1.6, 0)); lt = f(0.5)
        fl = [cone(0.18, 0.0, 0.5, random.Random(k).choice([ORNG, YEL, RED]), (0.4 + random.Random(k + 3).uniform(-0.3, 0.3), -1.6 + random.Random(k + 5).uniform(-0.3, 0.3), 1.3), verts=6) for k in range(7)]
        for o in fl: K(o, "scale", lt - 1, (0, 0, 0), "CONSTANT"); [K(o, "scale", fr, (1, 1, 0.6 + ((fr // 3) % 3) * 0.4), "LINEAR") for fr in range(lt, N, 3)]
        arms(W, lt - 4, l=(5, 5), r=(70, -10)); puff((0.4, -1.6, 1.6), lt + 4, n=8, col=(0.65, 0.65, 0.67), size=0.4, gap=5, life=24, rise=1.8)
        cr = [text(".  .  .", 0.5, WHITE, (0.4, -0.4, 3.4), extrude=0.02)]; appear_at(cr[0], f(0.12)); hide_from(cr[0], lt)
        caps3("WELL, GODDAMN", "NOBODY KNOWS\nWHAT TO SAY", "SO WALT LIGHTS\nA GRILL", (RED, WHITE, ORNG), cuts=(0.2, 0.48))
        cam_key(c, 1, (0.6, -7.4, 3.2), (0, 1.5, 1.6), lens=26); cam_key(c, N, (0.8, -5.6, 2.8), (0.3, 0.0, 1.4), lens=26)

    elif name == "gazebo":
        reset((0.98, 0.7, 0.45)); bpy.context.scene.view_settings.exposure = 0.88; highway(); gz = gazebo((0, 4.0, 0)); appear_at(gz, f(0.22))
        D = dale((-0.8, 4.3, 0.3), 180, sequins=True); W = walt((0.8, 4.3, 0.3), 180, pants=False); St = stork((-3.4, 3.0, 0), 20, 1.0)
        for k in range(4): Tk = trucker("t%d" % k, k + 5); Tk["root"].location = (2.8 + (k % 2) * 1.3, 1.5 + k * 1.2, 0); face(Tk, 200)
        for k in range(3): o = ball((0.5, 0.5, 0.5), [RED, YEL, (0.3, 0.5, 0.9)][k], (-1.4 + k * 1.4, 4.0, 4.4)); appear_at(o, f(0.22))
        cl = sign("SAT  SUN", (4.8, 8, 4.0), size=(2.4, 0.1, 0.7), color=WHITE, tcol=INK, tsize=0.45)
        nr = sign("NICEST DAMN ROAD\nIN NEBRASKA", (-3.8, 7.5, 2.6), size=(3.6, 0.12, 1.2), color=GREEN, tcol=WHITE, tsize=0.36); appear_at(nr, f(0.66)); confetti(f(0.66), N, (0, 3, 0), n=40, h=5)
        caps3("THEY STAY ALL\nWEEKEND", "SOMEBODY BUILDS\nA GAZEBO", "THE NICEST DAMN\nROAD IN NEBRASKA", (WHITE, PINK, (0.5, 0.95, 0.6)), cuts=(0.3, 0.62))
        cam_key(c, 1, (2.0, -9.0, 4.2), (0, 3, 2.0), lens=26); cam_key(c, N, (1.0, -6.6, 3.2), (0, 3.5, 2.0), lens=26)

    elif name == "crew":
        road(cones=False); gz = gazebo((0, 6.0, 0), 0.8)
        tk = empty("crewtruck", None, (3.0, -12, 0)); box((2.4, 2.4, 2.4), ORNG, (0, -2, 1.8), tk); box((2.4, 4.4, 1.6), (0.85, 0.85, 0.85), (0, 1.4, 1.4), tk); box((1.6, 0.2, 0.5), YEL, (0, -2, 3.2), tk)
        for x in (-1.2, 1.2):
            for y in (-2.2, 2.4): cyl(0.5, 0.4, INK, (x, y, 0.5), tk, rot=(0, R(90), 0), verts=12)
        K(tk, "location", 1, (3.0, -30, 0)); K(tk, "location", f(0.2), (3.0, -6, 0))
        Wk = [worker("w%d" % k, (1.8 + k * 1.2, -3.0, 0), 160, k) for k in range(3)]; [appear_at(W_["root"], f(0.25) + k * 3) for k, W_ in enumerate(Wk)]
        talk(Wk[0], f(0.3), f(0.55)); arms(Wk[0], f(0.32), l=(5, 5), r=(90, -30))
        cs = f(0.6); rnd = random.Random(3)
        for k in range(60):
            x = -5 + (k % 10) * 1.1; y = -8 + (k // 10) * 2.4; o = tcone((x, y, 0), 0.9); K(o, "scale", 1, (0, 0, 0), "CONSTANT"); K(o, "scale", cs + int(rnd.uniform(0, N - cs - 4)), (0.9,) * 3, "CONSTANT")
        bu = bubble("WHO PUT A GAZEBO\nIN THE ROAD?", (1.0, -3.0, 3.8), col=RED, w=3.2, h=1.0, ts=0.28); appear_at(bu, f(0.3)); hide_from(bu, f(0.6))
        caps3("A REAL ROAD CREW", "WHO THE FUCK PUT\nA GAZEBO IN\nTHE ROAD?", "FOUR HUNDRED\nCONES", (ORNG, RED, ORNG), cuts=(0.25, 0.6))
        cam_key(c, 1, (-2.0, -18, 4.6), (1.5, -4, 1.8), lens=26); cam_key(c, N, (-4.0, -16, 6.0), (0, -2, 1.0), lens=26)

    elif name == "hired":
        road(); St = stork((0, 0, 0), 0, 1.0, labels=[("STOP", RED), ("SLOW", ORNG)]); g, P = St["pad"]; show_seq(g, P, [1, f(0.75)])
        hv = empty("hv", St["body"], (0, 0, 0)); box((0.66, 1.0, 0.5), ORNG, (0, 0.05, -0.05), hv); box((0.68, 0.3, 0.08), (0.85, 0.95, 0.3), (0, -0.25, 0.0), hv)
        Wk = [worker("w%d" % k, (-2.6 + k * 1.3 if k < 2 else 2.0, 1.2, 0), 180, k) for k in range(3)]; [arms(W_, f(0.4), l=(120, 10), r=(120, -10)) for W_ in Wk]
        nb = sign("EMPLOYEE OF\nTHE MONTH: KEVIN", (0, 3.6, 4.4), size=(4.2, 0.12, 1.2), color=WHITE, tcol=INK, tsize=0.34); appear_at(nb, f(0.25))
        caps3("THEY HIRE KEVIN\nON THE SPOT", "A BRAND-NEW SIGN", "IT ONLY SAYS THE\nTWO DAMN THINGS", (YEL, WHITE, ORNG), cuts=(0.3, 0.5))
        cam_key(c, 1, (0.4, -7.2, 3.0), (0, 0.5, 2.4), lens=26); cam_key(c, N, (0.6, -4.6, 2.6), (0.1, 0, 2.4), lens=28)

    elif name == "back":
        road(); T = semi((2.4, -8, 0), 0, label="DALE FREIGHT"); St = stork((-0.8, -16, 0), 0, 1.0, labels=[("SLOW", ORNG), ("STOP", RED)]); g, P = St["pad"]
        hv = empty("hv", St["body"], (0, 0, 0)); box((0.66, 1.0, 0.5), ORNG, (0, 0.05, -0.05), hv)
        D = dale((3.9, -11.0, 0), 270, sequins=True); cl = f(0.25); walk(D, 1, cl, (5.0, -12.5, 0), (3.9, -11.0, 0), step=6)
        K(D["root"], "location", cl + 1, (3.9, -11.0, 0)); K(D["root"], "location", f(0.42), (3.0, -10.0, 1.6)); K(D["root"], "scale", f(0.42), (1, 1, 1)); K(D["root"], "scale", f(0.45), (0, 0, 0))
        fl = f(0.85); show_seq(g, P, [1, fl]); K(St["neck"], "rotation_euler", f(0.6), (0, 0, R(20)))
        ey = sign("...", (-0.8, -16.6, 4.2), size=(0.9, 0.08, 0.4), color=WHITE, tcol=INK, tsize=0.3); appear_at(ey, f(0.6)); hide_from(ey, fl)
        caps3("BACK IN HIS TRUCK,\nSTILL IN SEQUINS", "KEVIN LOOKS HIM\nDEAD IN THE EYE", "AND TURNS IT\nTO STOP", (SEQ2, WHITE, RED), cuts=(0.4, 0.75))
        cam_key(c, 1, (9.0, -22, 4.0), (2.4, -11, 2.0), lens=26); cam_key(c, f(0.5), (4.0, -24, 3.2), (0, -16, 2.4), lens=28); cam_key(c, N, (0.6, -21, 2.6), (-0.6, -16, 2.6), lens=30)

    h.finalize_caps()
    bpy.context.scene.frame_set(1)
    return N


if __name__ == "__main__":
    k = int(sys.argv[1]); N = int(sys.argv[2]); out = sys.argv[3]
    build(SHOTS[k][1], N)
    from kit import render_frames
    render_frames(out, N)
