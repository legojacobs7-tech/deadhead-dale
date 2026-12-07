"""Episode 33: Counting Sheep."""
import sys, random, math
sys.path.insert(0, "/home/claude/deadhead-dale/studio")

S = ["It's three AM, Dale can't sleep, so he starts counting sheep.",
     "Sheep one jumps the fence. Sheep two jumps the fence. Sheep three trips and eats shit.",
     "Sheep four stops in mid-air and asks if he's tried melatonin, the smug little bitch.",
     "Sheep eleven is a goat in a sheep costume, and everybody's too damn polite to say anything.",
     "By sheep forty, they're in the bedroom for real, and sheep fifty-two lands on his bladder, so now he's gotta piss too.",
     "Then the fence pulls up its posts and walks off to the kitchen for a sandwich, the selfish prick.",
     "With nothing to jump, the sheep panic and jump over the moon instead, and Dale rides sheep ninety up there in his underwear.",
     "The moon still hasn't forgiven him for Tuesday. It says, well, look who it is, you fat bastard.",
     "Dale says, good to see you too, you big cheesy asshole.",
     "A cow is up there jumping the moon for a living, and she's a stuck-up pain in the ass about it.",
     "The sheep hold a vote on the moon, and they elect Dale the new fence.",
     "Back in the bedroom, Dale stands in his underwear with his arms out while two hundred sheep jump over him.",
     "Sheep two hundred and one kicks him square in the nuts. He counts it anyway.",
     "The alarm clock says, you've got forty minutes, champ. Even the clock's a dick.",
     "The sheep fall asleep in a pile on his bed, snoring like diesel engines.",
     "Dale lies on the floor, wide goddamn awake, stares at the ceiling, and pictures one fluffy little fence."]

SHOTS = [(i, n) for i, n in enumerate(["awake", "jumps", "melatonin", "goat", "bladder", "fence", "moon", "tuesday", "cheesy",
                                       "cow", "vote", "human", "nuts", "alarm", "pile", "floor"])]

SFX = {"awake": [(0.05, "snore", 0.3), (0.55, "ding", 0.3)],
       "jumps": [(0.12, "boing", 0.4), (0.4, "boing", 0.4), (0.72, "thud", 0.6), (0.78, "splat", 0.4)],
       "melatonin": [(0.08, "scratch", 0.5), (0.85, "baa", 0.4)],
       "goat": [(0.15, "baa", 0.4), (0.7, "gasp", 0.4)],
       "bladder": [(0.05, "hooves", 0.5), (0.55, "thud", 0.6), (0.62, "squeak", 0.5)],
       "fence": [(0.05, "fencepull", 0.7), (0.75, "slam", 0.5)],
       "moon": [(0.1, "hooves", 0.4), (0.3, "whoosh", 0.5), (0.65, "baa", 0.4)],
       "tuesday": [(0.85, "rimshot", 0.4)],
       "cheesy": [(0.3, "boing", 0.3)],
       "cow": [(0.1, "moo", 0.5), (0.45, "whoosh", 0.4), (0.75, "moo", 0.4)],
       "vote": [(0.2, "baa", 0.4), (0.6, "gavel", 0.6), (0.85, "applause", 0.4)],
       "human": [(0.05, "hooves", 0.5), (0.5, "boing", 0.3), (0.85, "ding", 0.3)],
       "nuts": [(0.12, "nutshot", 0.8), (0.6, "ding", 0.4)],
       "alarm": [(0.02, "alarm", 0.5)],
       "pile": [(0.15, "dieselsnore", 0.7)],
       "floor": [(0.1, "dieselsnore", 0.3), (0.7, "whoosh", 0.3)]}

NIGHT = (0.05, 0.07, 0.2); DREAM = (0.35, 0.45, 0.85); GRASS = (0.35, 0.65, 0.3); WOOL = (0.97, 0.97, 0.95); FENCEC = (0.6, 0.4, 0.22)
WALL = (0.45, 0.5, 0.7); FLOOR = (0.55, 0.38, 0.22); BLANKET = (0.3, 0.45, 0.8); MOONC = (0.95, 0.92, 0.7); CRATER = (0.8, 0.77, 0.55)
GOLD = (0.95, 0.75, 0.15); RED = (0.85, 0.12, 0.1); PINK = (1.0, 0.6, 0.75); GOATC = (0.6, 0.55, 0.45); LIME = (0.5, 1.0, 0.3)
NEON2 = (0.2, 0.9, 1.0)


def build(name, N):
    import bpy
    from kit import (reset, person, cam_key, arms, walk, expr, talk, face, appear_at, hide_from, K, box, ball,
                     cyl, cone, plane, text, empty, R, WHITE, BLACK, SKIN, BOOT, BROWN, MOUTH, sign, confetti, sparks, cry)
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

    def capseq(items):
        for body, col, a, b in items:
            t = cap(body, 0.45, col); appear_at(t, f(a))
            if b: hide_from(t, f(b))

    def caps3(a, b, c3, cols, cuts=(0.33, 0.66)):
        it = [(a, cols[0], 0.03, cuts[0] if (b or c3) else None)]
        if b: it.append((b, cols[1], cuts[0] + 0.01, cuts[1] if c3 else None))
        if c3: it.append((c3, cols[2], cuts[1] + 0.01, None))
        capseq(it)

    def big(o, z):
        s_ = tuple(o["_s"]); return (s_[0], s_[1], s_[2] * z)

    def mouth_go(m, f0, f1, rate=4, amt=2.6):
        for fr in range(f0, f1, rate):
            K(m, "scale", fr, big(m, amt) if (fr // rate) % 2 == 0 else big(m, 1), "CONSTANT")
        K(m, "scale", f1, big(m, 1), "CONSTANT")

    # ---------------------------------------------------------------- props
    def sheep(loc=(0, 0, 0), rot=0, s=1.0, goat=False, seed=0):
        g = empty("sheep", None, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s, s, s)
        rnd = random.Random(seed)
        body = empty("body", g, (0, 0, 0.75))
        for i in range(9):
            ball((0.55, 0.55, 0.5), WOOL, (rnd.uniform(-0.25, 0.25), rnd.uniform(-0.4, 0.4), rnd.uniform(-0.1, 0.18)), body)
        legs = []
        for x in (-0.22, 0.22):
            for y in (-0.35, 0.35):
                lg = empty("lg", g, (x, y, 0.6)); box((0.12, 0.12, 0.6), BLACK, (0, 0, -0.3), lg); legs.append(lg)
        head = empty("head", g, (0, -0.65, 1.05))
        box((0.36, 0.42, 0.4), GOATC if goat else (0.12, 0.12, 0.12), (0, -0.05, 0), head)
        ball((0.42, 0.3, 0.2), WOOL, (0, 0.05, 0.24), head)
        for x in (-0.2, 0.2): box((0.22, 0.08, 0.1), (0.12, 0.12, 0.12), (x * 1.3, 0.05, 0.05), head, rot=(0, R(25 if x > 0 else -25), 0))
        for x in (-0.09, 0.09):
            box((0.1, 0.04, 0.1), WHITE, (x, -0.27, 0.06), head); box((0.05, 0.05, 0.06), BLACK, (x, -0.29, 0.05), head)
        mo = box((0.14, 0.04, 0.04), MOUTH, (0, -0.27, -0.12), head); mo["_s"] = (0.14, 0.04, 0.04)
        if goat:
            for x in (-0.12, 0.12): cone(0.06, 0.0, 0.4, (0.85, 0.8, 0.65), (x, 0.05, 0.45), head, rot=(R(-25), 0, 0), verts=6)
            box((0.1, 0.06, 0.25), (0.85, 0.82, 0.7), (0, -0.2, -0.3), head)
            box((0.06, 0.1, 0.06), (0.85, 0.75, 0.2), (0, 0.55, 0.0), body)  # costume zipper tag
        return dict(root=g, head=head, legs=legs, mouth=mo)

    def hop(Sh, f0, f1, x0, x1, h=2.0, y=0.0, z0=0.0, steps=8):
        for i in range(steps + 1):
            t = i / steps; fr = int(f0 + (f1 - f0) * t)
            K(Sh["root"], "location", fr, (x0 + (x1 - x0) * t, y, z0 + 4 * h * t * (1 - t)), "LINEAR")
        for lg in Sh["legs"]:
            K(lg, "rotation_euler", f0, (0, R(-35), 0)); K(lg, "rotation_euler", f1, (0, 0, 0))

    def fence(loc=(0, 0, 0), rot=0, face_on=False, legs=False):
        g = empty("fence", None, loc); g.rotation_euler = (0, 0, R(rot))
        posts = []
        for x in (-1.6, 0, 1.6):
            p = empty("post", g, (x, 0, 0)); box((0.22, 0.22, 1.5), FENCEC, (0, 0, 0.75), p); cone(0.16, 0, 0.2, FENCEC, (0, 0, 1.6), p, verts=4)
            posts.append(p)
        for z in (0.55, 1.15): box((3.5, 0.1, 0.18), FENCEC, (0, -0.15, z), g)
        out = dict(root=g, posts=posts)
        if face_on:
            for x in (-0.25, 0.25):
                box((0.16, 0.04, 0.16), WHITE, (x, -0.22, 1.15), g); box((0.07, 0.05, 0.08), BLACK, (x, -0.24, 1.14), g)
            mo = box((0.3, 0.04, 0.06), MOUTH, (0, -0.22, 0.85), g); mo["_s"] = (0.3, 0.04, 0.06); out["mouth"] = mo
        return out

    def dale(loc=(0, 0, 0), rot=0, undies=True, tears=False):
        if undies:
            D = person("dale", shirt=WHITE, pants=SKIN, hat="dale", tears=tears)
            box((0.95, 0.66, 0.32), WHITE, (0, 0, -0.08), D["hips"])
            for lp in D["legs"]: box((0.36, 0.48, 0.2), SKIN, (0, -0.06, -0.84), lp)
        else:
            D = person("dale", tears=tears)
        D["root"].location = loc; face(D, rot)
        return D

    def lie(D, loc, f0=None):
        # on his back, head toward +y, face up
        D["root"].location = loc; D["root"].rotation_euler = (R(-90), 0, 0)
        if f0: K(D["root"], "location", f0, loc); K(D["root"], "rotation_euler", f0, (R(-90), 0, 0))

    def bedroom(bg=NIGHT, window=True):
        reset(bg)
        plane((40, 40), FLOOR, (0, 0, 0))
        for i in range(-10, 11, 1): box((0.03, 40, 0.01), (0.45, 0.3, 0.17), (i * 0.9, 0, 0.005))
        box((20, 0.3, 8), WALL, (0, 6, 4)); box((0.3, 20, 8), WALL, (-7, 0, 4))
        box((20, 0.32, 0.3), (0.95, 0.95, 0.9), (0, 5.95, 0.15))
        if window:
            box((3.4, 0.35, 2.8), (0.95, 0.95, 0.9), (-3.0, 5.95, 4.2)); box((3.0, 0.4, 2.4), NIGHT, (-3.0, 5.95, 4.2))
            ball((0.5, 0.2, 0.5), MOONC, (-2.3, 5.7, 4.8))
            rnd = random.Random(3)
            for i in range(10): box((0.06, 0.05, 0.06), (1, 1, 0.9), (-3 + rnd.uniform(-1.3, 1.3), 5.7, 4.2 + rnd.uniform(-1, 1)))
            box((0.12, 0.42, 2.4), (0.95, 0.95, 0.9), (-3.0, 5.95, 4.2)); box((3.0, 0.42, 0.12), (0.95, 0.95, 0.9), (-3.0, 5.95, 4.2))
        # door on left wall
        box((0.35, 1.8, 3.6), (0.75, 0.55, 0.35), (-6.85, 1.0, 1.8)); ball((0.15, 0.15, 0.15), GOLD, (-6.6, 0.3, 1.7))
        sign("KITCHEN", (-6.65, 1.0, 3.9), size=(0.05, 1.6, 0.4), color=WHITE, tcol=BLACK, tsize=0.28, rot=(0, 0, R(-90)))
        # bed
        bed = empty("bed", None, (2.0, 2.4, 0))
        box((3.0, 4.6, 0.6), (0.5, 0.32, 0.18), (0, 0, 0.3), bed); box((3.0, 0.3, 1.8), (0.5, 0.32, 0.18), (0, 2.3, 0.9), bed)
        box((2.9, 4.4, 0.35), WHITE, (0, 0, 0.75), bed); box((1.6, 0.8, 0.3), WHITE, (0, 1.6, 1.05), bed)
        blank = box((3.0, 3.0, 0.25), BLANKET, (0, -0.65, 0.95), bed)
        # nightstand + clock
        box((1.2, 1.0, 1.2), (0.5, 0.32, 0.18), (4.4, 4.2, 0.6))
        clk = alarm_clock((4.4, 4.0, 1.2))
        return dict(bed=bed, blanket=blank, clock=clk)

    def alarm_clock(loc, s=1.0, time="3:00"):
        g = empty("clock", None, loc); g.scale = (s, s, s)
        box((0.9, 0.5, 0.6), RED, (0, 0, 0.3), g)
        box((0.7, 0.05, 0.3), BLACK, (0, -0.25, 0.35), g)
        t = text(time, 0.24, (1, 0.2, 0.2), (0, -0.29, 0.27), g, extrude=0.01)
        for x in (-0.3, 0.3): cyl(0.15, 0.08, GOLD, (x, 0, 0.7), g, rot=(R(90), 0, 0), verts=10)
        for x in (-0.2, 0.2): box((0.1, 0.04, 0.1), WHITE, (x, -0.27, 0.53), g)
        mo = box((0.3, 0.04, 0.05), MOUTH, (0, -0.27, 0.12), g); mo["_s"] = (0.3, 0.04, 0.05)
        return dict(root=g, mouth=mo, text=t)

    def field(bg=DREAM):
        reset(bg)
        plane((120, 120), GRASS, (0, 0, 0))
        rnd = random.Random(2)
        for i in range(14):
            cg = empty("cloud", None, (rnd.uniform(-30, 30), rnd.uniform(25, 45), rnd.uniform(6, 16)))
            for k in range(4): ball((3, 2, 1.6), WHITE, (k * 1.6 - 2.4, 0, rnd.uniform(-0.3, 0.3)), cg)
        for i in range(60): box((0.15, 0.15, 0.15), (1, 1, 0.9), (rnd.uniform(-60, 60), 60, rnd.uniform(10, 40)))

    def space(bg=(0.02, 0.02, 0.08)):
        reset(bg)
        rnd = random.Random(8)
        for i in range(160): box((0.18, 0.18, 0.18), (1, 1, 0.9), (rnd.uniform(-80, 80), rnd.uniform(30, 80), rnd.uniform(-40, 60)))

    def moon(loc=(0, 10, 0), r=6.0, face_on=True):
        g = empty("moon", None, loc)
        ball((2 * r, 2 * r, 2 * r), MOONC, (0, 0, 0), g, sub=3)
        rnd = random.Random(4)
        for i in range(18):
            th = rnd.uniform(0, 2 * math.pi); ph = rnd.uniform(0.2, 1.4)
            v = (r * math.sin(ph) * math.cos(th), r * math.sin(ph) * math.sin(th), r * math.cos(ph))
            if v[1] < -r * 0.5 and abs(v[2]) < r * 0.6: continue
            ball((1.2, 1.2, 0.4), CRATER, v, g)
        out = dict(root=g)
        if face_on:
            for x in (-1.8, 1.8):
                box((1.2, 0.3, 0.9), WHITE, (x, -r * 0.93, 1.2), g); box((0.5, 0.3, 0.6), BLACK, (x, -r * 0.96, 1.1), g)
                box((1.4, 0.3, 0.25), (0.5, 0.45, 0.3), (x, -r * 0.94, 2.1), g, rot=(0, R(15 if x < 0 else -15), 0))
            mo = box((2.4, 0.3, 0.4), MOUTH, (0, -r * 0.95, -1.5), g); mo["_s"] = (2.4, 0.3, 0.4); out["mouth"] = mo
        return out

    def cow(loc=(0, 0, 0), rot=0, s=1.0):
        g = empty("cow", None, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s, s, s)
        box((1.0, 1.8, 0.9), WHITE, (0, 0, 1.2), g)
        for (x, y) in ((0.3, -0.3), (-0.25, 0.5)): box((0.45, 0.5, 0.5), BLACK, (x, y, 1.5), g)
        for x in (-0.35, 0.35):
            for y in (-0.7, 0.7): box((0.2, 0.2, 0.8), WHITE, (x, y, 0.4), g)
        head = empty("chead", g, (0, -1.1, 1.65))
        box((0.7, 0.7, 0.7), WHITE, (0, 0, 0), head); box((0.6, 0.3, 0.35), PINK, (0, -0.45, -0.18), head)
        for x in (-0.18, 0.18): box((0.1, 0.05, 0.1), BLACK, (x, -0.36, 0.15), head)
        for x in (-0.45, 0.45): box((0.3, 0.12, 0.15), WHITE, (x, 0, 0.25), head)
        for x in (-0.2, 0.2): cone(0.06, 0, 0.3, (0.9, 0.85, 0.7), (x, 0.05, 0.45), head, verts=6)
        box((0.5, 0.05, 0.3), (0.2, 0.6, 0.9), (0, 0.0, 0.2), g)
        return dict(root=g, head=head)

    def ballot(loc):
        g = empty("ballot", None, loc)
        box((1.2, 1.0, 1.2), (0.25, 0.4, 0.8), (0, 0, 0.6), g); box((0.6, 0.1, 0.05), BLACK, (0, 0, 1.22), g)
        text("VOTE", 0.35, WHITE, (0, -0.52, 0.65), g)
        return g

    def zzz(loc, f0, f1, n=3, seed=0):
        rnd = random.Random(seed)
        for i in range(n):
            z = text("Z", 0.5 + 0.2 * i, WHITE, loc, extrude=0.05)
            off = int((f1 - f0) * i / n)
            K(z, "scale", 1, (0, 0, 0), "CONSTANT"); K(z, "scale", f0 + off, (1, 1, 1), "CONSTANT")
            K(z, "location", f0 + off, loc, "LINEAR"); K(z, "location", f1, (loc[0] + 1.0 + i * 0.3, loc[1], loc[2] + 2.0 + i * 0.5), "LINEAR")

    def rider():
        S90 = sheep((-6.5, 4.0, -1.0), 60, s=1.2, seed=90)
        D = dale((0, 0, 0), 0); D["root"].parent = S90["root"]; D["root"].location = (0, 0.1, 0.5); D["root"].rotation_euler = (0, 0, 0)
        D["root"].scale = (0.8, 0.8, 0.8)
        for lp in D["legs"]: lp.rotation_euler = (0, R(35 if lp.location[0] < 0 else -35), 0)
        for fr in range(1, N, 12): K(S90["root"], "location", fr, (-6.5, 4.0, -1.0 + (0.15 if (fr // 12) % 2 else 0)))
        return S90, D

    # ---------------------------------------------------------------- shots
    if name == "awake":
        B = bedroom()
        D = dale((2.0, 2.0, 1.15), 0); lie(D, (2.0, 1.4, 1.25))
        expr(D, 1, eyes="wide")
        for fr in range(f(0.4), N, 14): K(D["neck"], "rotation_euler", fr, (0, R(15 if (fr // 14) % 2 else -15), 0))
        caps3("3 AM", "CAN'T SLEEP", "COUNTING\nSHEEP", (RED, WHITE, WOOL), cuts=(0.3, 0.55))
        cam_key(c, 1, (2.0, -2.5, 6.5), (2.0, 2.5, 1.2), lens=26); cam_key(c, N, (2.0, -0.5, 5.6), (2.0, 2.6, 1.3), lens=30)

    elif name == "jumps":
        field()
        fence((0, 0, 0))
        S1 = sheep((-5, 0.2, 0), -90, seed=1); S2 = sheep((-5, 0.2, 0), -90, seed=2); S3 = sheep((-5, 0.2, 0), -90, seed=3)
        hop(S1, f(0.03), f(0.22), -3.5, 3.5, h=1.4, y=0.2); K(S1["root"], "location", f(0.3), (6, 0.2, 0))
        K(S2["root"], "location", f(0.2), (-5, 0.2, 0)); hop(S2, f(0.3), f(0.5), -3.5, 3.5, h=1.4, y=0.2); K(S2["root"], "location", f(0.58), (6.5, 0.2, 0))
        K(S3["root"], "location", f(0.5), (-5, 0.2, 0)); K(S3["root"], "location", f(0.62), (-1.0, 0.2, 0.0))
        K(S3["root"], "location", f(0.7), (0.6, 0.2, 0.25)); K(S3["root"], "rotation_euler", f(0.62), (0, 0, R(-90)))
        K(S3["root"], "rotation_euler", f(0.7), (0, R(70), R(-90)))
        expr_s3 = text("3", 0.8, WHITE, (0.5, 0.5, 2.6), extrude=0.06); appear_at(expr_s3, f(0.55))
        n1 = text("1", 0.8, WHITE, (0, 0.5, 2.6), extrude=0.06); appear_at(n1, f(0.1)); hide_from(n1, f(0.3))
        n2 = text("2", 0.8, WHITE, (0, 0.5, 2.6), extrude=0.06); appear_at(n2, f(0.36)); hide_from(n2, f(0.55))
        shk(f(0.7), f(0.8), amp=0.1)
        caps3("SHEEP ONE", "SHEEP TWO", "TRIPS AND\nEATS SHIT", (WOOL, WOOL, RED), cuts=(0.3, 0.55))
        cam_key(c, 1, (0, -7.0, 1.8), (0, 0, 1.3), lens=28); cam_key(c, N, (0.5, -5.5, 1.5), (0.3, 0, 0.9), lens=30)

    elif name == "melatonin":
        field()
        fence((0, 0, 0))
        S4 = sheep((-3.5, 0.2, 0), -90, seed=4)
        hop(S4, f(0.0), f(0.16), -3.5, 0, h=1.25, y=0.2, steps=4)
        K(S4["root"], "location", f(0.08), (-1.75, 0.2, 1.9)); K(S4["root"], "location", f(0.16), (0, 0.2, 2.5)); K(S4["root"], "location", N, (0, 0.2, 2.6))
        K(S4["root"], "rotation_euler", f(0.2), (0, 0, R(-90))); K(S4["root"], "rotation_euler", f(0.28), (0, 0, R(-20)))
        mouth_go(S4["mouth"], f(0.25), f(0.7))
        pill = cyl(0.25, 0.6, WHITE, (0.9, -0.6, 3.5), rot=(0, R(90), R(30)), verts=10); appear_at(pill, f(0.35))
        caps3("*FREEZES*", "\"TRIED\nMELATONIN?\"", "SMUG\nLITTLE BITCH", (NEON2, WHITE, RED), cuts=(0.22, 0.7))
        cam_key(c, 1, (0, -9.0, 2.5), (0, 0, 2.0), lens=28); cam_key(c, f(0.22), (0, -8.0, 2.8), (0, 0, 2.6), lens=30)
        cam_key(c, N, (0.4, -4.6, 3.3), (0, 0.2, 3.4), lens=30)

    elif name == "goat":
        field()
        fence((0, 3, 0))
        G = sheep((0, 0, 0), 0, goat=True, seed=11)
        others = [sheep((x, 0.5 + abs(x) * 0.3, 0), (-35 if x < 0 else 35), seed=20 + i) for i, x in enumerate((-2.4, -1.4, 1.4, 2.4))]
        for i, Sx in enumerate(others):
            K(Sx["head"], "rotation_euler", f(0.55), (0, 0, 0)); K(Sx["head"], "rotation_euler", f(0.62), (0, 0, R(40 if i < 2 else -40)))
        mouth_go(G["mouth"], f(0.1), f(0.25))
        n11 = text("#11", 0.7, GOLD, (0, 0, 2.2), extrude=0.06); appear_at(n11, f(0.05))
        caps3("SHEEP ELEVEN", "A GOAT IN A\nSHEEP COSTUME", "EVERYBODY'S TOO\nDAMN POLITE", (WOOL, GOATC, GOLD), cuts=(0.22, 0.52))
        cam_key(c, 1, (0, -6.5, 2.0), (0, 0, 1.2), lens=28); cam_key(c, f(0.52), (0, -4.6, 1.6), (0, 0, 1.1), lens=32)
        cam_key(c, f(0.53), (0, -8.0, 2.4), (0, 0.6, 1.0), lens=26, kind="CONSTANT"); cam_key(c, N, (0, -7.5, 2.4), (0, 0.6, 1.0), lens=26)

    elif name == "bladder":
        B = bedroom()
        D = dale((2.0, 2.0, 1.15), 0); lie(D, (2.0, 1.4, 1.25)); expr(D, 1, eyes="wide")
        rnd = random.Random(5)
        for i in range(7):
            Sx = sheep((-5, 0, 0), 90, s=0.7, seed=30 + i)
            t0 = 0.02 + i * 0.06
            hop(Sx, f(t0), f(t0 + 0.12), -5.5, 6.5, h=1.6, y=rnd.uniform(-1.5, 0.5), steps=6)
        S52 = sheep((-4, 1.5, 0), 90, s=0.8, seed=52)
        hop(S52, f(0.42), f(0.55), -4, 2.0, h=2.2, y=1.5, steps=6)
        K(S52["root"], "location", f(0.55), (2.0, 1.5, 1.9)); K(S52["root"], "location", N, (2.0, 1.5, 1.9))
        n52 = text("#52", 0.6, GOLD, (2.0, 1.5, 3.4), extrude=0.06); appear_at(n52, f(0.5))
        expr(D, f(0.56), eyes="wide", mouth="huge")
        shk(f(0.55), f(0.65), amp=0.1)
        caps3("SHEEP FORTY", "IN THE BEDROOM\nFOR REAL", "NOW HE'S GOTTA\nPISS TOO", (WOOL, WHITE, GOLD), cuts=(0.25, 0.6))
        cam_key(c, 1, (-1.0, -7.0, 4.5), (0.5, 2, 1.5), lens=24); cam_key(c, f(0.5), (0, -6.0, 4.5), (1.5, 2, 1.5), lens=26)
        cam_key(c, N, (1.0, -2.6, 4.0), (2.0, 1.6, 1.6), lens=28)

    elif name == "fence":
        B = bedroom()
        Fn = fence((0.5, -0.5, 0), 0, face_on=True)
        for p in Fn["posts"]:
            K(p, "location", f(0.05), (p.location[0], 0, 0)); K(p, "location", f(0.12), (p.location[0], 0, 0.4))
        K(Fn["root"], "location", f(0.15), (0.5, -0.5, 0))
        pts = [(0.5, -0.5), (-2, 0.2), (-4.5, 0.8), (-6.5, 1.0)]
        for i, (x, y) in enumerate(pts):
            K(Fn["root"], "location", f(0.15 + 0.55 * i / 3), (x, y, 0.15 + (0.12 if i % 2 else 0)))
        K(Fn["root"], "rotation_euler", f(0.15), (0, 0, 0)); K(Fn["root"], "rotation_euler", f(0.3), (0, 0, R(-70)))
        for i, p in enumerate(Fn["posts"]):
            for fr in range(f(0.15), f(0.72), 5):
                K(p, "location", fr, (p.location[0], 0, 0.4 + (0.25 if (fr // 5 + i) % 2 else 0)))
        sw = empty("sand", Fn["root"], (0, -0.3, 1.5))
        box((0.7, 0.5, 0.12), (0.9, 0.75, 0.45), (0, 0, 0), sw); box((0.72, 0.52, 0.06), (0.4, 0.75, 0.3), (0, 0, 0.08), sw); box((0.7, 0.5, 0.12), (0.9, 0.75, 0.45), (0, 0, 0.16), sw)
        appear_at(sw, f(0.45))
        hide_from(Fn["root"], f(0.73))
        mouth_go(Fn["mouth"], f(0.3), f(0.45))
        Sh = [sheep((x, -2.5, 0), 0, s=0.7, seed=40 + i) for i, x in enumerate((1.5, 3, 4.5))]
        for Sx in Sh: expr_ = None
        caps3("*POSTS UP*", "SANDWICH", "THE SELFISH\nPRICK", (WHITE, GOLD, RED), cuts=(0.3, 0.72))
        cam_key(c, 1, (1.5, -5.5, 2.4), (0.3, 0, 1.0), lens=26); cam_key(c, f(0.3), (1.2, -6.5, 2.6), (-1.0, 0, 1.1), lens=24)
        cam_key(c, N, (1.0, -7.5, 3.0), (-4, 0.5, 1.4), lens=24)

    elif name == "moon":
        space()
        M = moon((0, 14, -2), r=5, face_on=False)
        for i in range(8):
            Sx = sheep((-14, 6, 0), -90, s=0.9, seed=50 + i)
            t0 = 0.02 + i * 0.07
            hop(Sx, f(t0), f(t0 + 0.3), -12, 12, h=6.5, y=6 + (i % 3) * 0.8, z0=-1, steps=10)
        S90 = sheep((-14, 5, 0), -90, s=1.2, seed=90)
        hop(S90, f(0.5), f(0.95), -12, 2, h=6.0, y=5, z0=-1, steps=10)
        K(S90["root"], "location", N, (2.5, 5, 3.9))
        D = dale((0, 0, 0), -90); D["root"].parent = S90["root"]; D["root"].location = (0, 0, 0.55); D["root"].rotation_euler = (0, 0, 0)
        for lp in D["legs"]: lp.rotation_euler = (0, R(35 if lp.location[0] < 0 else -35), 0)
        D["root"].scale = (0.8, 0.8, 0.8); expr(D, 1, eyes="wide"); arms(D, 1, l=(150, 30), r=(150, 30))
        n90 = text("#90", 0.7, GOLD, (0, 0, 2.3), parent=S90["root"], rot=(R(90), 0, R(90)), extrude=0.05)
        caps3("NOTHING TO JUMP", "OVER THE\nMOON", "IN HIS\nUNDERWEAR", (WHITE, (1, 0.95, 0.6), PINK), cuts=(0.28, 0.6))
        cam_key(c, 1, (0, -22.0, 3.0), (0, 10, 2.0), lens=24); cam_key(c, f(0.6), (0, -20.0, 3.0), (0, 10, 2.5), lens=24)
        cam_key(c, N, (3.0, -6.0, 4.5), (2.0, 5, 3.6), lens=26)

    elif name == "tuesday":
        space()
        M = moon((0, 10, 0), r=5)
        S90, D = rider()
        mouth_go(M["mouth"], f(0.42), f(0.95), rate=5, amt=3.0)
        tu = text("TUESDAY.", 0.9, RED, (3.5, 4.5, 4.0), extrude=0.08); appear_at(tu, f(0.15)); hide_from(tu, f(0.42))
        caps3("STILL MAD\nABOUT TUESDAY", "\"WELL, LOOK\nWHO IT IS\"", "\"YOU FAT\nBASTARD\"", (WHITE, (1, 0.95, 0.6), RED), cuts=(0.42, 0.72))
        cam_key(c, 1, (-2.8, -13.0, 0.5), (-2.6, 7, 0.4), lens=24); cam_key(c, N, (-2.6, -11.0, 0.5), (-2.4, 7, 0.4), lens=25)

    elif name == "cheesy":
        space()
        M = moon((0, 10, 0), r=5)
        S90, D = rider()
        talk(D, f(0.05), f(0.9)); arms(D, f(0.3), r=(100, 20))
        caps3("\"GOOD TO\nSEE YOU TOO\"", "\"YOU BIG CHEESY\nASSHOLE\"", None, (WHITE, GOLD, WHITE), cuts=(0.45, 0.99))
        cam_key(c, 1, (-2.2, 0.2, 0.9), (-6.0, 4.0, 0.6), lens=30); cam_key(c, N, (-2.6, 0.8, 0.8), (-6.0, 4.0, 0.7), lens=32)

    elif name == "cow":
        space()
        M = moon((0, 10, 0), r=5)
        Cw = cow((-9, 10, 0), -90, s=1.2)
        for j in range(2):
            a0 = 0.03 + j * 0.45
            for i in range(11):
                t = i / 10; ang = math.pi * (1 - t)
                K(Cw["root"], "location", f(a0 + 0.38 * t), (math.cos(ang) * 8, 10, math.sin(ang) * 8 - 1), "LINEAR")
                K(Cw["root"], "rotation_euler", f(a0 + 0.38 * t), (0, R(-90 + math.degrees(ang)), R(-90)), "LINEAR")
        K(Cw["head"], "rotation_euler", f(0.5), (R(-30), 0, 0))
        tr = text("PRO MOON\nJUMPER", 0.9, GOLD, (5.5, 6, 5.5), extrude=0.06); appear_at(tr, f(0.2))
        caps3("A COW", "JUMPS THE MOON\nFOR A LIVING", "STUCK-UP PAIN\nIN THE ASS", (WHITE, GOLD, RED), cuts=(0.2, 0.5))
        cam_key(c, 1, (0, -16.0, 4.0), (0, 10, 2.0), lens=24); cam_key(c, N, (2.0, -15.0, 5.0), (0, 10, 2.5), lens=24)

    elif name == "vote":
        space()
        M = moon((0, 10, -5), r=5, face_on=False)
        top = (0, 10, 0.0)
        Sh = []
        for i in range(7):
            a = i / 7 * 2 * math.pi
            Sx = sheep((math.cos(a) * 2.6, 10 + math.sin(a) * 2.0, -0.4), math.degrees(a) + 90, s=0.7, seed=60 + i); Sh.append(Sx)
            K(Sx["head"], "rotation_euler", f(0.2), (0, 0, 0)); K(Sx["head"], "rotation_euler", f(0.24), (R(-35), 0, 0))
        ballot((0, 9.0, -0.3))
        D = dale((0.0, 11.5, -0.2), 0); D["root"].scale = (0.8, 0.8, 0.8); expr(D, 1, eyes="wide")
        arms(D, f(0.6), l=(0, 90), r=(0, 90)); expr(D, f(0.62), eyes="closed")
        nf = sign("NEW FENCE", (0, 11.5, 2.4), size=(2.6, 0.1, 0.6), color=FENCEC, tcol=WHITE, tsize=0.4); appear_at(nf, f(0.6))
        confetti(f(0.65), N, (0, 10, 0), n=40, h=4)
        caps3("SHEEP VOTE", "ALL IN FAVOR", "DALE: THE\nNEW FENCE", (WOOL, WHITE, GOLD), cuts=(0.25, 0.55))
        cam_key(c, 1, (0, 1.0, 3.5), (0, 10, 0.4), lens=26); cam_key(c, N, (0, 3.0, 3.0), (0, 10.5, 0.6), lens=28)

    elif name == "human":
        B = bedroom()
        D = dale((0.5, 0.0, 0), 0); arms(D, f(0.05), l=(0, 90), r=(0, 90)); expr(D, 1, eyes="closed")
        rnd = random.Random(7)
        for i in range(12):
            Sx = sheep((-5, 0, 0), -90, s=0.7, seed=100 + i)
            t0 = 0.02 + i * 0.075
            hop(Sx, f(t0), f(t0 + 0.12), -4.5, 5.5, h=2.8, y=rnd.uniform(-0.3, 0.3), z0=0.3, steps=6)
            K(Sx["root"], "location", 1, (-5, 0, -5), "CONSTANT"); K(Sx["root"], "location", max(1, f(t0) - 1), (-5, 0, -5), "CONSTANT")
        cnt = [("198", 0.5), ("199", 0.65), ("200", 0.8)]
        for k, (s_, t) in enumerate(cnt):
            o = text(s_, 0.8, GOLD, (0.5, -0.3, 3.6), extrude=0.06); appear_at(o, f(t))
            if k < 2: hide_from(o, f(cnt[k + 1][1]))
        caps3("ARMS OUT", "IN HIS\nUNDERWEAR", "200 SHEEP", (WHITE, PINK, WOOL), cuts=(0.25, 0.48))
        cam_key(c, 1, (0.5, -7.5, 2.6), (0.5, 0, 2.0), lens=26); cam_key(c, N, (0.5, -7.0, 2.6), (0.5, 0, 2.0), lens=28)

    elif name == "nuts":
        B = bedroom()
        D = dale((0.5, 0.0, 0), 0); arms(D, 1, l=(0, 90), r=(0, 90)); expr(D, 1, eyes="closed")
        S201 = sheep((-3.5, 0, 0), -90, s=0.8, seed=201)
        K(S201["root"], "location", 1, (-3.5, -0.2, 0)); K(S201["root"], "location", f(0.1), (-0.5, -0.2, 0))
        K(S201["root"], "rotation_euler", f(0.08), (0, 0, R(-90))); K(S201["root"], "rotation_euler", f(0.12), (0, 0, R(90)))
        K(S201["legs"][1], "rotation_euler", f(0.1), (0, 0, 0)); K(S201["legs"][1], "rotation_euler", f(0.13), (0, R(-80), 0)); K(S201["legs"][1], "rotation_euler", f(0.2), (0, 0, 0))
        K(D["torso"], "rotation_euler", f(0.12), (0, 0, 0)); K(D["torso"], "rotation_euler", f(0.18), (R(35), 0, 0))
        arms(D, f(0.12), l=(0, 90), r=(0, 90)); arms(D, f(0.18), l=(30, 10), r=(30, 10))
        expr(D, f(0.14), eyes="wide", mouth="huge")
        shk(f(0.13), f(0.25), amp=0.15)
        n201 = text("201", 0.9, GOLD, (2.4, -0.3, 2.2), extrude=0.06); appear_at(n201, f(0.55))
        expr(D, f(0.6), eyes="closed", mouth="flat")
        caps3("SHEEP 201", "SQUARE IN\nTHE NUTS", "COUNTS IT\nANYWAY", (WOOL, RED, GOLD), cuts=(0.12, 0.55))
        cam_key(c, 1, (2.0, -7.0, 2.0), (0, 0, 1.2), lens=28); cam_key(c, N, (1.5, -6.0, 2.0), (0.3, 0, 1.4), lens=30)

    elif name == "alarm":
        B = bedroom()
        clk = B["clock"]; clk["text"].hide_render = True
        t2 = text("5:20", 0.24, (1, 0.2, 0.2), (0, -0.29, 0.27), clk["root"], extrude=0.01)
        for fr in range(1, f(0.12), 3): K(clk["root"], "rotation_euler", fr, (0, R(8 if (fr // 3) % 2 else -8), 0))
        mouth_go(clk["mouth"], f(0.1), f(0.55), rate=4, amt=3.0)
        caps3("\"40 MINUTES,\nCHAMP\"", "EVEN THE\nCLOCK'S A DICK", None, (RED, WHITE, WHITE), cuts=(0.58, 0.99))
        cam_key(c, 1, (4.4, 1.6, 1.8), (4.4, 4.0, 1.55), lens=30); cam_key(c, N, (4.4, 2.2, 1.7), (4.4, 4.0, 1.55), lens=32)

    elif name == "pile":
        B = bedroom()
        rnd = random.Random(9)
        for i in range(14):
            Sx = sheep((2.0 + rnd.uniform(-1.1, 1.1), 2.4 + rnd.uniform(-1.6, 1.6), 1.0 + (i // 6) * 0.6), rnd.uniform(0, 360), s=0.6, seed=150 + i)
            for fr in range(1, N, 16 + i % 4):
                K(Sx["body"] if False else Sx["root"], "scale", fr, (0.6, 0.6, 0.62 if (fr // 16) % 2 else 0.58))
        zzz((2.0, 2.0, 3.0), f(0.1), N, n=4)
        caps3("A PILE OF SHEEP", "SNORING LIKE\nDIESEL ENGINES", None, (WOOL, GOLD, WHITE), cuts=(0.35, 0.99))
        cam_key(c, 1, (-1.5, -4.5, 4.5), (2.0, 2.4, 1.4), lens=26); cam_key(c, N, (-0.5, -3.5, 4.2), (2.0, 2.4, 1.5), lens=28)

    elif name == "floor":
        B = bedroom()
        rnd = random.Random(9)
        for i in range(10):
            Sx = sheep((2.0 + rnd.uniform(-1.1, 1.1), 2.4 + rnd.uniform(-1.6, 1.6), 1.0 + (i // 5) * 0.6), rnd.uniform(0, 360), s=0.6, seed=150 + i)
        D = dale((-2.0, 0, 0), 0); lie(D, (-2.0, 0.0, 0.3)); expr(D, 1, eyes="wide")
        bub = empty("bub", None, (-2.0, 1.2, 3.6))
        ball((3.2, 0.3, 2.0), WHITE, (0, 0, 0), bub)
        for k, (x, z, r) in enumerate(((-0.3, -1.3, 0.35), (-0.15, -1.9, 0.22))): ball((r * 2, 0.2, r * 2), WHITE, (x, 0, z), bub)
        fl = fence((0, -0.2, -0.45), 0); fl["root"].parent = bub; fl["root"].location = (0, -0.2, -0.45); fl["root"].scale = (0.5, 0.5, 0.5)
        bub.rotation_euler = (R(-90), 0, 0)
        appear_at(bub, f(0.62))
        caps3("ON THE FLOOR", "WIDE GODDAMN\nAWAKE", "ONE FLUFFY\nLITTLE FENCE", (WHITE, RED, (1, 0.9, 0.6)), cuts=(0.25, 0.6))
        cam_key(c, 1, (-2.0, 0.6, 9.0), (-2.0, 1.4, 0.0), lens=26); cam_key(c, N, (-2.0, 0.8, 7.0), (-2.0, 1.5, 0.0), lens=28)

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
