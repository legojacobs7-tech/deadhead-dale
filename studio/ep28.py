"""Episode 28: The Pickle Jar."""
import sys, random, math
sys.path.insert(0, "/home/claude/deadhead-dale/studio")

S = ["Dale can't open the pickle jar.",
     "He twists till his face turns purple and a little fart squeaks out, goddamn it.",
     "Inside, the pickles press their faces to the glass and laugh at him, the smug green bastards.",
     "He runs the lid under hot water. The lid moans, ooh yeah, little to the left, which is some creepy-ass shit.",
     "He taps it with a spoon, then a hammer, then backs his truck over it. The jar's fine. The truck's fucked.",
     "He puts on a rubber glove. It slides off, crawls under the fridge, and won't come out, the chickenshit.",
     "So Dale drives the jar to a strongman contest in Fargo. Guys who pull airplanes with their teeth hand it back and say, nope, fuck that.",
     "One guy cries. One quits the sport. One walks into the woods and never speaks again, the big soft baby.",
     "Back home, day three. Dale has a beard, and the pickles have started a podcast about what a dipshit he is.",
     "He hires a guy online: a lobster in a tank top who charges by the claw.",
     "The lobster grunts, twists, and both claws pop clean off and roll under the couch. Now he's just a pissed-off shrimp.",
     "The lid says, Dale, I've been on this jar since 1987. You're not the first, buddy, and you sure as hell won't be the last.",
     "Dale gets down on his knees and begs. Please. I just want one goddamn pickle.",
     "Then Marge from next door walks in, eighty-four years old, pops it with two fingers, and doesn't even put down her cigarette.",
     "She says, you're welcome, sweet cheeks, and walks out with the whole jar, the thieving old bat.",
     "Dale licks the pickle juice off the counter. It's the best damn thing he's ever tasted.",
     "So he drives to the store and buys the biggest jar they've got, and the lid's already tightening itself on the ride home, the cocky prick."]

SHOTS = [(0, "cant"), (1, "twist"), (2, "laugh"), (3, "hotwater"), (4, "truck"), (5, "glove"), (6, "fargo"), (7, "quit"),
         (8, "podcast"), (9, "lobster"), (10, "claws"), (11, "lid"), (12, "beg"), (13, "marge"), (14, "sweet"), (15, "lick"),
         (16, "store")]

SFX = {"cant": [(0.3, "grind", 0.3)], "twist": [(0.2, "grind", 0.4), (0.62, "burp", 0.6)],
       "laugh": [(0.3, "party", 0.2)], "hotwater": [(0.05, "whoosh", 0.3), (0.5, "ding", 0.3)],
       "truck": [(0.08, "ding", 0.4), (0.22, "crash", 0.3), (0.45, "horn", 0.3), (0.6, "crash", 0.7), (0.66, "grind", 0.4)],
       "glove": [(0.2, "whoosh", 0.3), (0.55, "picfall", 0.3)],
       "fargo": [(0.1, "whoosh", 0.4), (0.35, "horn", 0.3), (0.8, "buzz", 0.3)],
       "quit": [(0.1, "sob", 0.4), (0.45, "picfall", 0.3), (0.7, "whoosh", 0.3)],
       "podcast": [(0.05, "ring", 0.25), (0.6, "party", 0.2)], "lobster": [(0.1, "ding", 0.3), (0.6, "cha", 0.4)],
       "claws": [(0.15, "grind", 0.4), (0.4, "crash", 0.5), (0.5, "picfall", 0.4), (0.8, "buzz", 0.3)],
       "lid": [(0.1, "ding", 0.25)], "beg": [(0.15, "sob", 0.4)],
       "marge": [(0.1, "ring", 0.3), (0.62, "cha", 0.5)], "sweet": [(0.4, "whoosh", 0.3)],
       "lick": [(0.15, "chomp", 0.3), (0.65, "ding", 0.4)], "store": [(0.1, "horn", 0.3), (0.5, "grind", 0.4), (0.8, "ding", 0.3)]}

GOLD = (0.95, 0.75, 0.15); RED = (0.85, 0.12, 0.1); BLUE = (0.15, 0.35, 0.75); NAVY = (0.1, 0.15, 0.35)
STEEL = (0.65, 0.67, 0.7); PICKLE = (0.35, 0.55, 0.15); JUICE = (0.82, 0.85, 0.55); LIDC = (0.85, 0.7, 0.15)
PURPLE = (0.55, 0.2, 0.6); GLOVE = (0.98, 0.85, 0.15); LOB = (0.9, 0.2, 0.1); SNOW = (0.95, 0.96, 0.98)
PINE = (0.12, 0.38, 0.2); TRUNK = (0.4, 0.25, 0.1); PINK = (0.95, 0.6, 0.7); FLOOR = (0.85, 0.8, 0.65)
WALL = (0.95, 0.9, 0.7); CAB = (0.55, 0.35, 0.2); TEAR = (0.3, 0.65, 1.0); GAS = (0.6, 0.75, 0.35)


def build(name, N):
    import bpy
    from kit import (reset, person, cam_key, shake, arms, walk, expr, talk, face, appear_at, hide_from, K, box, ball,
                     cyl, cone, plane, text, empty, R, WHITE, BLACK, SKIN, BOOT, BROWN, MOUTH, sign, confetti, cry,
                     outdoor, sparks, semi, highway)
    c = None
    pending = []
    shk = lambda *a, **k: pending.append((a, k))
    f = lambda x: max(1, int(round(1 + x * (N - 1))))

    caps = []
    _appear = appear_at

    def appear_at(o, fr, pop=True):
        o["_fin"] = fr; _appear(o, fr, pop)

    def cap(body, size, col, slot=0):
        w = empty("cap", None, (0, 0, 0))
        t = text(body, 1.0, col, (0, 0, 0), w, rot=(0, 0, 0), extrude=0.05)
        text(body, 1.0, BLACK, (0.06, -0.06, -0.04), t, rot=(0, 0, 0), extrude=0.05)
        lines = body.split("\n")
        caps.append((w, t, max(len(l) for l in lines), size, 0.58 - slot * 0.32))
        return t

    def finalize_caps():
        sc = bpy.context.scene; cam = sc.camera
        for w, t, ml, size, yrel in caps:
            sc.frame_set(int(t.get("_fin", 1))); hh = 18.0 / cam.data.lens
            s = min(0.25 if size >= 0.3 else 0.19, 2.1 / ml) * hh
            w.parent = cam; w.location = (0, yrel * hh, -1.0); w.scale = (s, s, s)
        sc.frame_set(1)

    def facebits(parent, loc, s=1.0, mouth_w=0.2, col=BLACK, eye_h=0.1):
        x0, y0, z0 = loc
        ey = [box((0.07 * s, 0.03, eye_h * s), col, (x0 + x * s, y0, z0 + 0.08 * s), parent) for x in (-0.1, 0.1)]
        flat = box((mouth_w * s, 0.03, 0.035 * s), col, (x0, y0, z0 - 0.08 * s), parent)
        op = box((mouth_w * 0.9 * s, 0.03, 0.12 * s), MOUTH, (x0, y0, z0 - 0.09 * s), parent); op["_s"] = tuple(op.scale); flat["_s"] = tuple(flat.scale)
        op.scale = (0, 0, 0)
        return dict(flat=flat, open=op, eyes=ey)

    def ftalk(Fc, f0, f1, rate=4):
        on = True
        so = tuple(Fc["open"]["_s"]); sf = tuple(Fc["flat"]["_s"])
        for fr in range(f0, f1, rate):
            K(Fc["open"], "scale", fr, so if on else (0, 0, 0), "CONSTANT"); K(Fc["flat"], "scale", fr, (0, 0, 0) if on else sf, "CONSTANT"); on = not on
        K(Fc["open"], "scale", f1, (0, 0, 0), "CONSTANT"); K(Fc["flat"], "scale", f1, sf, "CONSTANT")

    def dale(loc=(0, 0, 0), rot=0, tears=False):
        D = person("dale", tears=tears)
        D["root"].location = loc; face(D, rot)
        return D

    def purple_face(D, fr):
        p = empty("purp", D["neck"], (0, 0, 0))
        ball((0.9, 0.84, 0.95), PURPLE, (0, 0, 0.36), p)
        for sx in (-1, 1):
            box((0.17, 0.04, 0.19), WHITE, (sx * 0.15, -0.43, 0.42), p); box((0.07, 0.05, 0.08), BLACK, (sx * 0.15, -0.455, 0.42), p)
        box((0.42, 0.07, 0.11), BROWN, (0, -0.45, 0.2), p); box((0.32, 0.04, 0.3), MOUTH, (0, -0.43, 0.03), p)
        appear_at(p, fr, pop=False)
        return p

    def beard(D):
        ball((0.8, 0.5, 0.7), BROWN, (0, -0.22, 0.02), D["neck"], sub=2)

    def pickle(parent, loc, s=1.0, rot=(0, 0, 0)):
        g = empty("pk", parent, loc); g.scale = (s, s, s); g.rotation_euler = rot
        ball((0.26, 0.24, 0.6), PICKLE, (0, 0, 0), g, sub=2)
        for k in range(5): ball((0.05, 0.05, 0.05), (0.25, 0.42, 0.1), ((k % 2 - 0.5) * 0.2, -0.1, -0.2 + k * 0.1), g)
        Fc = facebits(g, (0, -0.12, 0.1), s=0.55, mouth_w=0.24)
        return dict(root=g, face=Fc)

    def jar(loc, s=1.0, parent=None, n=5, lid_face=False):
        g = empty("jar", parent, loc); g.scale = (s, s, s)
        cyl(0.42, 1.1, JUICE, (0, 0.05, 0.55), g, verts=16)
        for x in (-0.3, 0.3): box((0.05, 0.02, 0.9), (0.98, 1.0, 0.95), (x, -0.37, 0.55), g)
        box((0.86, 0.9, 0.04), (0.9, 0.93, 0.8), (0, 0.05, 0.02), g)
        box((0.6, 0.02, 0.28), (0.95, 0.95, 0.9), (0, -0.4, 0.32), g)
        text("DILLS", 0.14, (0.2, 0.45, 0.15), (0, -0.42, 0.32), g)
        lid = empty("lid", g, (0, 0.05, 1.14))
        cyl(0.44, 0.16, LIDC, (0, 0, 0), lid, verts=16)
        for k in range(12):
            a = k * math.pi / 6; box((0.04, 0.04, 0.16), (0.7, 0.55, 0.1), (0.44 * math.cos(a), 0.44 * math.sin(a), 0), lid, rot=(0, 0, a))
        pk = []
        xs = [-0.22, 0.0, 0.22, -0.11, 0.11][:n]
        for i, x in enumerate(xs):
            pk.append(pickle(g, (x, -0.3, 0.42 + (0.25 if i >= 3 else 0)), s=0.55))
        J = dict(root=g, lid=lid, pk=pk)
        if lid_face:
            J["lface"] = facebits(lid, (0, -0.44, 0.0), s=0.55, mouth_w=0.3)
        return J

    def giggle(J, f0, f1, seed=0):
        rnd = random.Random(seed)
        for i, P in enumerate(J["pk"]):
            ftalk(P["face"], f0 + i, f1, rate=3 + i % 2)
            for fr in range(f0 + i * 2, f1, 6):
                K(P["root"], "rotation_euler", fr, (R(rnd.uniform(-10, 10)), R(rnd.uniform(-15, 15)), 0))

    def kitchen():
        reset((0.95, 0.9, 0.75))
        plane((40, 40), FLOOR)
        for x in range(-10, 11, 2): box((0.04, 40, 0.01), (0.7, 0.65, 0.5), (x, 0, 0.005))
        box((40, 0.3, 8), WALL, (0, 3.2, 4))
        box((9, 1.2, 1.0), (0.55, 0.35, 0.2), (1, 2.4, 0.5)); box((9.2, 1.3, 0.1), (0.9, 0.9, 0.88), (1, 2.4, 1.05))
        box((2.0, 0.1, 1.4), (0.6, 0.8, 0.95), (-0.5, 3.04, 3.0))
        box((0.08, 0.12, 1.4), WHITE, (-0.5, 3.0, 3.0)); box((2.0, 0.12, 0.08), WHITE, (-0.5, 3.0, 3.0))
        for x in (-3.0, 3.6): box((1.8, 0.6, 1.0), (0.6, 0.4, 0.22), (x, 2.8, 3.2))
        fr = empty("fridge", None, (4.6, 2.2, 0))
        box((1.6, 1.3, 3.6), WHITE, (0, 0, 1.8), fr); box((1.62, 1.32, 0.04), (0.7, 0.7, 0.7), (0, 0, 2.4), fr)
        box((0.08, 0.1, 0.6), (0.6, 0.6, 0.6), (0.6, -0.7, 2.8), fr)
        return fr

    def sink(loc=(-1.5, 2.3, 1.1)):
        g = empty("sink", None, loc)
        box((1.4, 0.9, 0.06), (0.75, 0.77, 0.8), (0, 0, 0.0), g)
        cyl(0.05, 0.6, STEEL, (0, 0.35, 0.3), g); cyl(0.05, 0.4, STEEL, (0, 0.2, 0.6), g, rot=(R(90), 0, 0))
        return g

    def living(bg=(0.9, 0.85, 0.75)):
        reset(bg)
        plane((40, 40), (0.6, 0.45, 0.3))
        box((40, 0.3, 8), (0.75, 0.82, 0.7), (0, 4.5, 4))
        box((2.0, 0.1, 1.4), (0.6, 0.8, 0.95), (3.5, 4.33, 2.8))
        for x in (-6, 6): box((0.1, 0.1, 8), (0.6, 0.67, 0.55), (x, 4.3, 4))

    def couch(loc):
        g = empty("couch", None, loc)
        box((3.4, 1.2, 0.6), (0.3, 0.45, 0.35), (0, 0, 0.45), g); box((3.4, 0.35, 1.0), (0.3, 0.45, 0.35), (0, 0.5, 1.0), g)
        for x in (-1.6, 1.6): box((0.3, 1.2, 0.8), (0.28, 0.42, 0.32), (x, 0, 0.6), g)
        box((3.2, 0.1, 0.12), (0.12, 0.12, 0.1), (0, -0.62, 0.08), g)
        return g

    def table(loc, w=2.4, d=1.2, h=1.0):
        g = empty("table", None, loc)
        box((w, d, 0.08), (0.6, 0.4, 0.22), (0, 0, h), g)
        for x in (-w / 2 + 0.1, w / 2 - 0.1):
            for y in (-d / 2 + 0.1, d / 2 - 0.1): box((0.08, 0.08, h), (0.5, 0.33, 0.18), (x, y, h / 2), g)
        return g

    def strongman(loc, rot=0, shirt=RED, s=1.25, tears=False):
        P = person("strong", shirt=shirt, pants=(0.15, 0.15, 0.18), hat=None, belly=False, mustache=True, hair=BLACK, tears=tears)
        P["root"].location = loc; P["root"].scale = (s, s, s); face(P, rot)
        for side in P["arms"]: ball((0.38, 0.38, 0.4), SKIN, (0, 0, -0.2), side)
        return P

    def airplane(loc, rot=0, s=1.0):
        g = empty("plane", None, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s, s, s)
        cyl(0.9, 9, WHITE, (0, 0, 1.4), g, rot=(R(90), 0, 0), verts=12)
        cone(0.9, 0.2, 1.6, WHITE, (0, -5.3, 1.4), g, rot=(R(90), 0, 0), verts=12)
        box((11, 1.6, 0.15), (0.8, 0.82, 0.85), (0, 0.3, 1.2), g)
        box((0.15, 1.4, 2.0), BLUE, (0, 4.0, 2.6), g)
        for k in range(6): box((0.05, 0.3, 0.3), (0.3, 0.5, 0.7), (-0.9, -3 + k * 1.1, 1.7), g)
        for x in (-0.6, 0.6): cyl(0.3, 0.2, BLACK, (x, -2.5, 0.35), g, rot=(0, R(90), 0))
        return g

    def tree(loc, s=1.0):
        g = empty("tree", None, loc); g.scale = (s, s, s)
        cyl(0.25, 1.4, TRUNK, (0, 0, 0.7), g); cone(1.5, 0, 2.6, PINE, (0, 0, 2.4), g); cone(1.1, 0, 2.0, PINE, (0, 0, 3.6), g)
        cone(0.6, 0, 0.4, SNOW, (0, 0, 4.5), g)
        return g

    def snowy(bg=(0.8, 0.86, 0.95)):
        reset(bg); plane((160, 160), SNOW)

    def lobster(loc, s=1.0, rot=0):
        g = empty("lobster", None, loc); g.scale = (s, s, s); g.rotation_euler = (0, 0, R(rot))
        body = empty("lb", g, (0, 0, 0))
        for k in range(4): ball((0.5 - k * 0.07, 0.4, 0.35), LOB, (0, 0.15 + k * 0.05, 0.35 + k * 0.3), body)
        box((0.6, 0.44, 0.55), WHITE, (0, 0.17, 0.85), body)  # tank top
        box((0.2, 0.46, 0.25), WHITE, (0, 0.17, 1.2), body)
        hd = empty("lh", body, (0, 0.05, 1.45))
        ball((0.42, 0.4, 0.38), LOB, (0, 0, 0), hd, sub=2)
        for x in (-0.12, 0.12):
            cyl(0.03, 0.25, BLACK, (x, -0.1, 0.25), hd, verts=6); ball((0.09, 0.09, 0.09), BLACK, (x, -0.1, 0.38), hd)
            cyl(0.015, 1.0, LOB, (x * 2, -0.15, 0.5), hd, rot=(R(-30), R(x * 150), 0), verts=4)
        Fc = facebits(hd, (0, -0.2, -0.05), s=0.6, mouth_w=0.22, eye_h=0.0001)
        claws = []
        for sx in (-1, 1):
            a = empty("claw", body, (sx * 0.3, 0, 1.0))
            cyl(0.07, 0.5, LOB, (sx * 0.2, -0.1, 0), a, rot=(0, R(sx * 70), 0), verts=6)
            cg = empty("cl", a, (sx * 0.5, -0.2, 0.1))
            ball((0.32, 0.25, 0.5), LOB, (0, 0, 0), cg); box((0.1, 0.1, 0.35), LOB, (sx * 0.08, 0, 0.35), cg)
            claws.append(cg)
        for k in range(3):
            for sx in (-1, 1): cyl(0.03, 0.4, LOB, (sx * 0.28, 0.1, 0.2 + k * 0.12), body, rot=(0, R(sx * 60), 0), verts=4)
        for sx in (-1, 1): cyl(0.05, 0.4, LOB, (sx * 0.12, 0.1, 0.0), body, verts=6)
        return dict(root=g, body=body, head=hd, face=Fc, claws=claws)

    def marge(loc, rot=0):
        P = person("marge", shirt=PINK, pants=(0.45, 0.35, 0.6), hat=None, belly=False, mustache=False, hair=(0.78, 0.78, 0.8))
        ball((1.0, 0.95, 0.55), (0.78, 0.78, 0.8), (0, 0.08, 0.72), P["neck"], sub=2)
        for x in (-0.15, 0.15): box((0.2, 0.03, 0.14), (0.3, 0.3, 0.3), (x, -0.42, 0.4), P["neck"])
        cig = empty("cig", P["neck"], (0.12, -0.5, 0.1))
        cyl(0.03, 0.3, WHITE, (0.1, -0.05, 0), cig, rot=(0, R(80), R(-20)), verts=6)
        ball((0.05, 0.05, 0.05), (1.0, 0.4, 0.1), (0.25, -0.1, -0.02), cig)
        smoke = []
        for k in range(4):
            sm = ball((0.12, 0.12, 0.12), (0.85, 0.85, 0.85), (0.27, -0.1, 0.1 + k * 0.25), P["neck"]); smoke.append(sm)
        P["root"].location = loc; face(P, rot)
        P["smoke"] = smoke
        return P

    def puffs(f0, f1, loc, n=6, col=GAS, seed=0, spread=0.8):
        rnd = random.Random(seed)
        for k in range(n):
            p = ball((0.3, 0.3, 0.3), col, loc)
            d = (rnd.uniform(-spread, spread), rnd.uniform(0.2, spread), rnd.uniform(-0.2, 0.6))
            K(p, "scale", 1, (0, 0, 0), "CONSTANT"); K(p, "scale", f0 + k - 1, (0, 0, 0), "CONSTANT")
            K(p, "scale", f0 + k, (0.12, 0.12, 0.12)); K(p, "scale", f1, (0.5, 0.5, 0.5)); K(p, "scale", f1 + 1, (0, 0, 0), "CONSTANT")
            K(p, "location", f0 + k, loc); K(p, "location", f1, tuple(a + b for a, b in zip(loc, d)))

    def held_jar(D, fr_from=1, s=0.5):
        """Jar held in front of Dale's belly by both hands."""
        J = jar((0, -0.95, 1.05), s=s, parent=D["root"])
        arms(D, fr_from, l=(65, -12), r=(65, -12))
        return J

    # ------------------------------------------------------------ shots
    if name == "cant":
        kitchen()
        D = dale((0, 0.6, 0), 0)
        J = held_jar(D)
        for fr in range(1, N, 8):
            K(J["root"], "rotation_euler", fr, (0, 0, R(-12)), "LINEAR"); K(J["root"], "rotation_euler", fr + 4, (0, 0, R(12)), "LINEAR")
        expr(D, 1, eyes="normal"); expr(D, f(0.5), eyes="closed")
        t1 = cap("CAN'T OPEN\nTHE PICKLE JAR", 0.36, PICKLE); appear_at(t1, f(0.1))
        cam_key(c, 1, (0.3, -5.5, 2.4), (0, 0.4, 1.6), lens=28); cam_key(c, N, (0.2, -3.6, 2.0), (0, 0.2, 1.5), lens=30)

    elif name == "twist":
        kitchen()
        D = dale((0, 0.6, 0), 0)
        J = held_jar(D)
        for fr in range(1, N, 4):
            K(J["lid"], "rotation_euler", fr, (0, 0, R(-8 if (fr // 4) % 2 else 8)), "LINEAR")
            K(D["torso"], "rotation_euler", fr, (0, R(-4 if (fr // 4) % 2 else 4), 0), "LINEAR")
        expr(D, 1, eyes="closed", mouth="flat"); expr(D, f(0.3), eyes="wide", mouth="huge")
        purple_face(D, f(0.3))
        puffs(f(0.6), f(0.85), (0, 1.1, 1.0), n=7, seed=3)
        t1 = cap("PURPLE", 0.5, PURPLE); appear_at(t1, f(0.3)); hide_from(t1, f(0.58))
        t2 = cap("*SQUEAK*", 0.45, GAS); appear_at(t2, f(0.6)); hide_from(t2, f(0.8))
        t3 = cap("GODDAMN IT", 0.45, RED); appear_at(t3, f(0.82))
        cam_key(c, 1, (0.0, -3.2, 2.2), (0, 0.3, 1.8), lens=30); cam_key(c, f(0.5), (0.2, -2.4, 2.2), (0, 0.3, 1.9), lens=32)
        cam_key(c, f(0.58), (-2.6, -1.6, 1.8), (0, 0.8, 1.3), lens=26, kind="CONSTANT"); cam_key(c, N, (-2.8, -1.4, 1.7), (0, 0.8, 1.3), lens=26)
        shk(f(0.6), f(0.7), amp=0.05)

    elif name == "laugh":
        kitchen()
        J = jar((0, 0, 0), s=1.0)
        box((3, 2, 0.1), (0.9, 0.9, 0.88), (0, 0.3, -0.05))
        giggle(J, f(0.05), N, seed=1)
        D = dale((0, 1.8, -1.0), 0); D["root"].scale = (1.2, 1.2, 1.2)
        t1 = cap("HA HA HA", 0.5, PICKLE); appear_at(t1, f(0.1)); hide_from(t1, f(0.55))
        t2 = cap("SMUG GREEN\nBASTARDS", 0.4, WHITE); appear_at(t2, f(0.58))
        cam_key(c, 1, (0, -3.2, 0.9), (0, 0, 0.7), lens=30); cam_key(c, N, (0, -2.3, 0.75), (0, 0, 0.65), lens=32)

    elif name == "hotwater":
        kitchen(); sink((0, 2.3, 1.1))
        D = dale((-0.9, 1.3, 0), 125)
        J = jar((0, 1.9, 1.15), s=0.55, lid_face=True); J["root"].rotation_euler = (R(-25), 0, 0)
        arms(D, 1, l=(60, -10), r=(60, -10))
        for k in range(8):
            w = box((0.06, 0.06, 0.25), (0.5, 0.75, 1.0), (0, 2.1, 1.7))
            for fr in range(1 + k * 2, N, 12):
                K(w, "location", fr, (0, 2.1, 1.75), "LINEAR"); K(w, "location", fr + 11, (0, 2.1, 1.3), "LINEAR")
        puffs(f(0.1), f(0.9), (0, 2.0, 1.8), n=6, col=(0.95, 0.95, 0.97), seed=2, spread=0.5)
        ftalk(J["lface"], f(0.4), f(0.72), rate=5)
        for fr in range(f(0.4), f(0.72), 8): K(J["lid"], "rotation_euler", fr, (0, 0, R(-10 if (fr // 8) % 2 else 10)))
        expr(D, f(0.75), eyes="wide")
        t1 = cap("HOT WATER", 0.45, (0.5, 0.75, 1.0)); appear_at(t1, f(0.05)); hide_from(t1, f(0.36))
        t2 = cap("OOH YEAH...\nLITTLE TO THE LEFT", 0.3, LIDC); appear_at(t2, f(0.4)); hide_from(t2, f(0.74))
        t3 = cap("CREEPY-ASS SHIT", 0.4, RED); appear_at(t3, f(0.76))
        cam_key(c, 1, (3.2, -1.0, 2.6), (0, 1.8, 1.4), lens=28); cam_key(c, N, (2.3, 0.2, 2.2), (0, 1.9, 1.3), lens=30)

    elif name == "truck":
        reset((0.6, 0.78, 0.95)); outdoor(ground=(0.45, 0.65, 0.3))
        J = jar((0, 0, 0), s=0.6)
        D = dale((-1.0, -0.35, 0), 110)
        sp = empty("spoon", D["hands"][1], (0, 0, -0.1)); cyl(0.03, 0.6, STEEL, (0, 0, -0.3), sp, verts=6)
        hm = empty("ham", D["hands"][1], (0, 0, -0.1)); cyl(0.04, 0.7, TRUNK, (0, 0, -0.35), hm, verts=6)
        box((0.4, 0.25, 0.2), (0.3, 0.3, 0.32), (0, 0, -0.7), hm)
        appear_at(sp, 1, pop=False); hide_from(sp, f(0.18)); appear_at(hm, f(0.18), pop=False); hide_from(hm, f(0.32))
        for fr in range(1, f(0.32), 6):
            K(D["arms"][1], "rotation_euler", fr, (R(-80), R(-10), 0)); K(D["arms"][1], "rotation_euler", fr + 3, (R(-30), R(-10), 0))
        K(D["root"], "location", f(0.32), (-1.0, -0.35, 0)); K(D["root"], "location", f(0.38), (-4.5, -1.5, 0))
        T = semi((0, -12, 0), rot=0, trailer=False)
        K(T, "location", f(0.35), (0, -12, 0)); K(T, "location", f(0.6), (0, 4.0, 0), "LINEAR")
        K(T, "rotation_euler", f(0.58), (0, 0, 0)); K(T, "rotation_euler", f(0.64), (R(-8), R(6), R(4)))
        K(T, "location", f(0.64), (0, 4.6, -0.4))
        sparks(f(0.6), f(0.75), (0, 1.6, 0.5), n=14)
        puffs(f(0.62), f(0.95), (0, 1.5, 3.0), n=8, col=(0.3, 0.3, 0.3), seed=5, spread=1.5)
        shk(f(0.6), f(0.72), amp=0.1)
        t1 = cap("SPOON", 0.45, STEEL); appear_at(t1, f(0.02)); hide_from(t1, f(0.17))
        t2 = cap("HAMMER", 0.45, WHITE); appear_at(t2, f(0.18)); hide_from(t2, f(0.33))
        t3 = cap("TRUCK", 0.5, RED); appear_at(t3, f(0.36)); hide_from(t3, f(0.62))
        t4 = cap("JAR'S FINE.\nTRUCK'S FUCKED.", 0.36, GOLD); appear_at(t4, f(0.7))
        cam_key(c, 1, (3.5, -4.5, 2.2), (0, 0, 0.8), lens=28); cam_key(c, f(0.34), (3.8, -4.8, 2.3), (0, 0, 0.8), lens=28)
        cam_key(c, f(0.35), (8.0, -6.0, 4.0), (0, -1, 1.2), lens=24, kind="CONSTANT"); cam_key(c, f(0.68), (8.0, -6.0, 4.0), (0, 0, 1.2), lens=24)
        cam_key(c, f(0.69), (2.4, -2.8, 1.2), (0, 0, 0.6), lens=28, kind="CONSTANT"); cam_key(c, N, (2.0, -2.4, 1.1), (0, 0, 0.6), lens=30)

    elif name == "glove":
        fr = kitchen()
        D = dale((2.0, 0.2, 0), 20)
        gl = empty("glove", None, (1.6, -0.3, 1.2))
        box((0.3, 0.12, 0.4), GLOVE, (0, 0, 0), gl)
        for k in range(4): box((0.06, 0.1, 0.22), GLOVE, (-0.11 + k * 0.075, 0, 0.3), gl)
        box((0.08, 0.1, 0.18), GLOVE, (0.2, 0, 0.1), gl, rot=(0, R(-40), 0))
        for x in (-0.06, 0.06): box((0.04, 0.03, 0.05), BLACK, (x, -0.07, 0.05), gl)
        K(gl, "location", f(0.25), (1.6, -0.3, 1.2)); K(gl, "location", f(0.33), (1.8, -0.5, 0.08))
        K(gl, "rotation_euler", f(0.33), (R(90), 0, 0))
        for k, fr2 in enumerate(range(f(0.35), f(0.7), 4)):
            K(gl, "rotation_euler", fr2, (R(90), R(15 if k % 2 else -15), R(70)))
        K(gl, "location", f(0.35), (1.8, -0.5, 0.08), "LINEAR"); K(gl, "location", f(0.7), (4.6, 1.3, 0.08), "LINEAR")
        K(gl, "location", f(0.75), (4.6, 2.3, 0.08))
        arms(D, f(0.6), r=(60, -20)); expr(D, f(0.4), eyes="wide")
        t1 = cap("RUBBER GLOVE", 0.42, GLOVE); appear_at(t1, f(0.05)); hide_from(t1, f(0.4))
        t2 = cap("UNDER THE FRIDGE", 0.4, WHITE); appear_at(t2, f(0.42)); hide_from(t2, f(0.75))
        t3 = cap("CHICKENSHIT", 0.5, RED); appear_at(t3, f(0.78))
        cam_key(c, 1, (0.5, -4.5, 2.2), (2.0, 0.6, 1.4), lens=28); cam_key(c, f(0.4), (1.0, -3.6, 1.6), (2.6, 0.6, 0.8), lens=28)
        cam_key(c, N, (2.8, -1.8, 0.6), (4.6, 1.6, 0.3), lens=28)

    elif name == "fargo":
        snowy()
        box((14, 4, 1.0), (0.45, 0.3, 0.2), (0, 6, 0.5))
        sign("FARGO STRONGMAN\nCLASSIC", (0, 8, 4.5), size=(9, 0.2, 2.2), color=NAVY, tcol=GOLD, tsize=0.75)
        for x in (-4.2, 4.2): cyl(0.12, 4, STEEL, (x, 8.1, 2), )
        A = airplane((5.5, 14, 0), rot=200, s=0.9)
        S1 = strongman((-1.5, 5.5, 1.0), 0, shirt=RED); S2 = strongman((1.5, 5.5, 1.0), 0, shirt=BLUE)
        rope = cyl(0.04, 8, (0.8, 0.7, 0.4), (3.5, 10, 2.4), rot=(R(90), 0, R(-25)), verts=4)
        D = dale((0, -3, 0), 180)
        J = jar((0, -0.6, 1.4), s=0.4, parent=S1["root"])
        walk(D, f(0.02), f(0.35), (0, -3, 0), (-1.5, 3.8, 0))
        K(D["root"], "rotation_euler", f(0.36), (0, 0, R(180))); K(D["root"], "rotation_euler", f(0.4), (0, 0, R(160)))
        appear_at(J["root"], f(0.4), pop=False)
        for fr in range(f(0.42), f(0.62), 4): K(J["lid"], "rotation_euler", fr, (0, 0, R(-10 if (fr // 4) % 2 else 10)))
        arms(S1, f(0.4), l=(60, -15), r=(60, -15)); arms(S1, f(0.7), l=(85, -15), r=(85, -15))
        talk(S1, f(0.72), f(0.95)); expr(S2, f(0.7), eyes="closed")
        t1 = cap("FARGO", 0.55, GOLD); appear_at(t1, f(0.05)); hide_from(t1, f(0.32))
        t2 = cap("PULLS AIRPLANES\nWITH HIS TEETH", 0.32, WHITE); appear_at(t2, f(0.34)); hide_from(t2, f(0.68))
        t3 = cap("NOPE.\nFUCK THAT.", 0.45, RED); appear_at(t3, f(0.72))
        cam_key(c, 1, (2.0, -9.0, 3.2), (0, 5, 3.2), lens=24); cam_key(c, f(0.38), (1.5, -4.0, 2.6), (0, 5, 2.6), lens=26)
        cam_key(c, N, (0.5, -1.5, 3.4), (-1.5, 5.5, 2.8), lens=28)

    elif name == "quit":
        snowy()
        box((14, 4, 1.0), (0.45, 0.3, 0.2), (0, 6, 0.5))
        for i, x in enumerate((-12, -9, -14, -7, -11, -16, 9, 12, 15)): tree((x, 14 + (i % 3) * 3, 0), s=1.0 + (i % 2) * 0.3)
        S1 = strongman((-2.5, 5.5, 1.0), 0, shirt=RED, tears=True); S2 = strongman((0, 5.5, 1.0), 0, shirt=BLUE)
        S3 = strongman((2.5, 5.5, 1.0), 0, shirt=(0.2, 0.6, 0.25))
        cry(S1, f(0.02), N)
        bl = box((1.2, 0.5, 0.5), BLACK, (0, 4.8, 1.3))
        K(bl, "location", f(0.33), (0, 4.8, 1.3)); K(bl, "location", f(0.42), (0.4, 4.0, 0.25))
        qs = sign("I QUIT", (0, -0.7, 1.5), size=(1.2, 0.1, 0.45), color=WHITE, tcol=RED, tsize=0.3, parent=S2["root"])
        appear_at(qs, f(0.35))
        walk(S3, f(0.6), N, (2.5, 5.5, 1.0), (13.0, 16.0, 0))
        K(S3["root"], "rotation_euler", f(0.58), (0, 0, 0)); K(S3["root"], "rotation_euler", f(0.6), (0, 0, R(130)))
        t1 = cap("ONE CRIES", 0.45, TEAR); appear_at(t1, f(0.05)); hide_from(t1, f(0.32))
        t2 = cap("ONE QUITS", 0.45, WHITE); appear_at(t2, f(0.34)); hide_from(t2, f(0.58))
        t3 = cap("BIG SOFT BABY", 0.42, PINK); appear_at(t3, f(0.75))
        cam_key(c, 1, (-2.5, -1.2, 2.8), (-2.5, 5.5, 3.0), lens=30); cam_key(c, f(0.3), (-2.0, -1.0, 2.8), (-2.0, 5.5, 3.0), lens=30)
        cam_key(c, f(0.32), (0, -1.5, 2.6), (0, 5.5, 2.6), lens=30, kind="CONSTANT"); cam_key(c, f(0.58), (0.3, -1.2, 2.6), (0, 5.5, 2.6), lens=30)
        cam_key(c, f(0.6), (0, -6, 4.0), (6, 10, 2.2), lens=24, kind="CONSTANT"); cam_key(c, N, (4.0, 2.0, 3.5), (11, 14, 2.0), lens=26)

    elif name == "podcast":
        kitchen()
        table((0, 0.8, 0))
        J = jar((0, 0.8, 1.04), s=0.7)
        for x in (-0.25, 0.0, 0.25):
            cyl(0.02, 0.3, BLACK, (x, 0.25, 1.2), verts=6); ball((0.08, 0.08, 0.12), (0.2, 0.2, 0.22), (x, 0.25, 1.38))
        sign("ON AIR", (0, 3.0, 2.6), size=(1.6, 0.1, 0.6), color=RED, tcol=WHITE, tsize=0.38)
        sign("DALE'S A DIPSHIT\nTHE PODCAST", (2.6, 3.0, 2.6), size=(2.8, 0.1, 1.1), color=PICKLE, tcol=WHITE, tsize=0.3)
        giggle(J, f(0.3), N, seed=4)
        D = dale((-1.8, -0.4, 0), 35); beard(D)
        expr(D, 1, eyes="closed")
        t1 = cap("DAY THREE", 0.5, WHITE); appear_at(t1, f(0.05)); hide_from(t1, f(0.35))
        t2 = cap("PICKLE PODCAST", 0.42, PICKLE); appear_at(t2, f(0.38)); hide_from(t2, f(0.68))
        t3 = cap("WHAT A DIPSHIT\nHE IS", 0.36, RED); appear_at(t3, f(0.7))
        cam_key(c, 1, (-3.6, -3.4, 2.4), (-1.6, 0.0, 1.9), lens=30)
        cam_key(c, f(0.36), (0.6, -2.4, 1.6), (0, 0.8, 1.5), lens=28, kind="CONSTANT"); cam_key(c, N, (0.4, -1.8, 1.5), (0, 0.8, 1.5), lens=30)

    elif name == "lobster":
        living()
        couch((-2.5, 2.6, 0))
        L = lobster((0.4, 0.5, 0), s=1.3)
        D = dale((-1.5, -0.8, 0), 40)
        K(L["root"], "location", 1, (5.0, 0.5, 0)); K(L["root"], "location", f(0.3), (0.4, 0.5, 0))
        for cg in L["claws"]:
            for fr in range(f(0.5), N, 6): K(cg, "rotation_euler", fr, (R(-20 if (fr // 6) % 2 else 10), 0, 0))
        ftalk(L["face"], f(0.55), f(0.8))
        t1 = cap("HIRED ONLINE", 0.42, WHITE); appear_at(t1, f(0.03)); hide_from(t1, f(0.3))
        t2 = cap("LOBSTER\nIN A TANK TOP", 0.38, LOB); appear_at(t2, f(0.32)); hide_from(t2, f(0.62))
        t3 = cap("$ PER CLAW", 0.5, (0.4, 0.85, 0.4)); appear_at(t3, f(0.65))
        cam_key(c, 1, (0.0, -6.0, 2.4), (0.6, 0.8, 1.4), lens=26); cam_key(c, N, (0.4, -3.6, 2.0), (0.4, 0.5, 1.5), lens=30)

    elif name == "claws":
        living()
        cch = couch((1.5, 2.2, 0))
        tb = table((-0.4, 0.4, 0), w=1.4, d=1.0)
        J = jar((-0.4, 0.4, 1.04), s=0.5)
        L = lobster((-0.4, 1.3, 0), s=1.1, rot=0)
        for cg in L["claws"]: K(cg, "location", 1, tuple(cg.location))
        for fr in range(f(0.05), f(0.3), 4): K(L["body"], "rotation_euler", fr, (0, R(-6 if (fr // 4) % 2 else 6), 0))
        expr_eyes = L["face"]
        for i, cg in enumerate(L["claws"]):
            sx = -1 if i == 0 else 1
            K(cg, "location", f(0.3), tuple(cg.location))
            K(cg, "location", f(0.36), (sx * 0.9, -0.6, 0.3)); K(cg, "location", f(0.55), (sx * 0.3 + 2.2, 0.2, -0.7), "LINEAR")
            K(cg, "location", f(0.62), (sx * 0.3 + 2.3, 0.6, -0.75))
            K(cg, "rotation_euler", f(0.36), (0, 0, 0)); K(cg, "rotation_euler", f(0.55), (R(400), 0, 0), "LINEAR")
        ftalk(L["face"], f(0.66), f(0.95), rate=3)
        shk(f(0.3), f(0.38), amp=0.05)
        t1 = cap("*GRUNT*", 0.45, WHITE); appear_at(t1, f(0.05)); hide_from(t1, f(0.3))
        t2 = cap("POP", 0.6, LOB); appear_at(t2, f(0.31)); hide_from(t2, f(0.6))
        t3 = cap("PISSED-OFF\nSHRIMP", 0.42, LOB); appear_at(t3, f(0.65))
        cam_key(c, 1, (-0.4, -3.6, 2.0), (-0.4, 1.0, 1.4), lens=28); cam_key(c, f(0.45), (1.4, -3.4, 1.6), (1.4, 1.6, 0.6), lens=26)
        cam_key(c, f(0.63), (-0.4, -2.2, 1.8), (-0.4, 1.3, 1.7), lens=30, kind="CONSTANT"); cam_key(c, N, (-0.4, -1.7, 1.8), (-0.4, 1.3, 1.7), lens=32)

    elif name == "lid":
        kitchen()
        box((3, 2, 0.1), (0.9, 0.9, 0.88), (0, 0.3, -0.05))
        J = jar((0, 0, 0), s=1.0, lid_face=True)
        ftalk(J["lface"], f(0.05), f(0.95), rate=4)
        t1 = cap("SINCE 1987", 0.5, LIDC); appear_at(t1, f(0.1)); hide_from(t1, f(0.45))
        t2 = cap("YOU'RE NOT\nTHE FIRST, BUDDY", 0.34, WHITE); appear_at(t2, f(0.47)); hide_from(t2, f(0.72))
        t3 = cap("WON'T BE\nTHE LAST", 0.42, RED); appear_at(t3, f(0.74))
        cam_key(c, 1, (0, -2.6, 1.6), (0, 0, 1.1), lens=30); cam_key(c, N, (0, -1.8, 1.4), (0, 0, 1.15), lens=32)

    elif name == "beg":
        kitchen()
        box((1.4, 0.8, 0.06), (0.9, 0.9, 0.88), (0, 1.9, 1.1))
        J = jar((0, 1.9, 1.13), s=0.55)
        D = dale((0, 0.4, 0), 0, tears=True)
        K(D["hips"], "location", 1, (0, 0, 0.92)); K(D["hips"], "location", f(0.12), (0, 0, 0.35))
        for lp in D["legs"]: K(lp, "rotation_euler", f(0.12), (R(90), 0, 0))
        arms(D, f(0.15), l=(130, -25), r=(130, -25))
        cry(D, f(0.3), N); expr(D, f(0.3), eyes="closed", mouth="open")
        t1 = cap("PLEASE.", 0.5, WHITE); appear_at(t1, f(0.25)); hide_from(t1, f(0.5))
        t2 = cap("ONE GODDAMN\nPICKLE", 0.42, PICKLE); appear_at(t2, f(0.55))
        cam_key(c, 1, (2.6, -4.0, 2.4), (0, 0.8, 1.0), lens=28); cam_key(c, N, (1.8, -3.2, 2.2), (0, 0.6, 1.1), lens=30)

    elif name == "marge":
        kitchen()
        D = dale((-1.2, 0.4, 0), 20)
        M = marge((5.0, 0.3, 0), -90)
        walk(M, 1, f(0.4), (5.0, 0.3, 0), (0.6, 0.3, 0))
        K(M["root"], "rotation_euler", f(0.4), (0, 0, R(-90))); K(M["root"], "rotation_euler", f(0.44), (0, 0, R(0)))
        J = jar((0, -0.75, 1.05), s=0.45, parent=M["root"])
        appear_at(J["root"], f(0.45), pop=False)
        arms(M, f(0.42), l=(60, -15), r=(60, -15))
        K(J["lid"], "location", f(0.6), (0, 0.05, 1.14)); K(J["lid"], "location", f(0.64), (0.2, 0.05, 1.8))
        K(J["lid"], "rotation_euler", f(0.6), (0, 0, 0)); K(J["lid"], "rotation_euler", f(0.64), (R(40), 0, R(200)))
        K(J["lid"], "location", f(0.75), (0.9, 0.2, -1.0))
        for k, sm in enumerate(M["smoke"]):
            for fr in range(1 + k * 6, N, 24):
                K(sm, "location", fr, (0.27, -0.1, 0.1), "LINEAR"); K(sm, "location", fr + 23, (0.4, -0.1, 1.2), "LINEAR")
        expr(D, f(0.65), eyes="wide", mouth="open")
        t1 = cap("MARGE, 84", 0.5, PINK); appear_at(t1, f(0.08)); hide_from(t1, f(0.45))
        t2 = cap("TWO FINGERS", 0.45, WHITE); appear_at(t2, f(0.5)); hide_from(t2, f(0.75))
        t3 = cap("STILL SMOKING", 0.42, (0.85, 0.85, 0.85)); appear_at(t3, f(0.77))
        cam_key(c, 1, (1.0, -6.0, 2.4), (1.5, 0.5, 1.6), lens=26); cam_key(c, f(0.45), (0.6, -3.0, 2.0), (0.4, 0.3, 1.5), lens=28)
        cam_key(c, N, (0.6, -2.4, 2.0), (0.5, 0.3, 1.6), lens=30)

    elif name == "sweet":
        kitchen()
        D = dale((-1.2, 0.4, 0), 20)
        M = marge((0.6, 0.3, 0), 0)
        J = jar((0, -0.75, 1.05), s=0.45, parent=M["root"])
        J["lid"].location = (0.0, 0.05, 1.6)
        arms(M, 1, l=(60, -15), r=(60, -15))
        talk(M, f(0.02), f(0.35))
        K(M["root"], "rotation_euler", f(0.38), (0, 0, 0)); K(M["root"], "rotation_euler", f(0.42), (0, 0, R(90)))
        walk(M, f(0.42), N, (0.6, 0.3, 0), (7.0, 0.3, 0))
        expr(D, 1, eyes="wide", mouth="open")
        t1 = cap("YOU'RE WELCOME,\nSWEET CHEEKS", 0.34, PINK); appear_at(t1, f(0.03)); hide_from(t1, f(0.45))
        t2 = cap("THE WHOLE JAR", 0.45, PICKLE); appear_at(t2, f(0.47)); hide_from(t2, f(0.72))
        t3 = cap("THIEVING OLD BAT", 0.4, RED); appear_at(t3, f(0.74))
        cam_key(c, 1, (0.0, -3.2, 2.0), (0, 0.3, 1.6), lens=28); cam_key(c, N, (3.0, -4.5, 2.2), (4.5, 0.3, 1.5), lens=26)

    elif name == "lick":
        kitchen()
        pd = ball((0.9, 0.6, 0.02), (0.6, 0.8, 0.35), (0.5, 2.2, 1.11))
        D = dale((0.5, 1.0, 0), 180)
        K(D["root"], "rotation_euler", f(0.62), (0, 0, R(180))); K(D["root"], "rotation_euler", f(0.66), (0, 0, 0))
        K(D["torso"], "rotation_euler", 1, (0, 0, 0)); K(D["torso"], "rotation_euler", f(0.1), (R(55), 0, 0))
        tg = box((0.14, 0.2, 0.05), (0.9, 0.4, 0.45), (0, -0.45, 0.02), D["neck"])
        for fr in range(f(0.12), f(0.6), 4): K(tg, "location", fr, (0, -0.5 if (fr // 4) % 2 else -0.42, 0.02 if (fr // 4) % 2 else -0.05))
        K(pd, "scale", f(0.12), (0.9, 0.6, 0.02)); K(pd, "scale", f(0.6), (0.1, 0.1, 0.02))
        K(D["torso"], "rotation_euler", f(0.62), (R(55), 0, 0)); K(D["torso"], "rotation_euler", f(0.7), (R(10), 0, 0))
        expr(D, f(0.7), eyes="closed", mouth="open")
        t1 = cap("PICKLE JUICE", 0.42, (0.6, 0.8, 0.35)); appear_at(t1, f(0.05)); hide_from(t1, f(0.6))
        t2 = cap("BEST DAMN THING\nHE'S EVER TASTED", 0.32, GOLD); appear_at(t2, f(0.64))
        cam_key(c, 1, (2.8, -0.8, 2.4), (0.5, 1.6, 1.4), lens=28); cam_key(c, f(0.62), (2.0, -0.4, 2.2), (0.5, 1.6, 1.4), lens=30)
        cam_key(c, f(0.64), (0.5, -2.4, 2.0), (0.5, 1.0, 2.0), lens=30, kind="CONSTANT"); cam_key(c, N, (0.5, -1.8, 2.0), (0.5, 1.0, 2.0), lens=32)

    elif name == "store":
        reset((0.98, 0.78, 0.55)); highway()
        T = semi((-3.5, 0, 0), rot=180, trailer=False)
        box((2.4, 4.0, 0.3), (0.3, 0.3, 0.32), (0, 3.2, 0.85), T)
        for y in (2.2, 4.2):
            for x in (-1.15, 1.15): cyl(0.55, 0.45, BLACK, (x, y, 0.55), T, rot=(0, R(90), 0), verts=12)
        J = jar((0, 0, 0), s=2.2, lid_face=True); J["root"].parent = T; J["root"].location = (0, 3.2, 1.0)
        J["root"].rotation_euler = (0, 0, R(180))
        for k in range(2): box((2.6, 0.1, 0.1), (0.9, 0.6, 0.1), (0, 2.25, 1.6 + k * 0.8), T)
        K(T, "location", 1, (-3.5, -10, 0), "LINEAR"); K(T, "location", N, (-3.5, 25, 0), "LINEAR")
        for fr in range(f(0.4), N, 6): K(J["lid"], "rotation_euler", fr, (0, 0, R(-(fr - f(0.4)) * 4)))
        ftalk(J["lface"], f(0.72), N, rate=5)
        t1 = cap("BIGGEST JAR\nTHEY'VE GOT", 0.36, PICKLE); appear_at(t1, f(0.05)); hide_from(t1, f(0.4))
        t2 = cap("*TIGHTENING*", 0.42, LIDC); appear_at(t2, f(0.42)); hide_from(t2, f(0.7))
        t3 = cap("COCKY PRICK", 0.5, RED); appear_at(t3, f(0.72))
        for t in [i / 8 for i in range(9)]:
            ty = -10 + 35 * t
            cam_key(c, f(t), (5.0 - t, ty - 9.5 + 2 * t, 6.0), (-3.5, ty + 1.5, 3.2), lens=26 + 2 * t, kind="LINEAR")

    finalize_caps()
    sc = bpy.context.scene; cam = sc.camera
    for a, k in pending:
        f0, f1 = a[0], a[1]; amp = k.get("amp", 0.08); rnd = random.Random(7)
        for fr in range(f0, f1 + 1, 2):
            sc.frame_set(fr); base = cam.location.copy(); kk = 1 - (fr - f0) / max(1, f1 - f0)
            cam.location = (base.x + rnd.uniform(-1, 1) * amp * kk, base.y, base.z + rnd.uniform(-1, 1) * amp * kk)
            cam.keyframe_insert("location", frame=fr)
        sc.frame_set(f1 + 2); cam.keyframe_insert("location", frame=f1 + 2)
    sc.frame_set(1)
    return N


if __name__ == "__main__":
    import bpy
    k = int(sys.argv[1]); N = int(sys.argv[2]); out = sys.argv[3]
    build(SHOTS[k][1], N)
    from kit import render_frames
    render_frames(out, N)
