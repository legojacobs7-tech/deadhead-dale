"""Episode 30: Garbage Day."""
import sys, random, math
sys.path.insert(0, "/home/claude/deadhead-dale/studio")

S = ["It's garbage day, Dale hears the truck two streets over, and he's still in his goddamn robe.",
     "He grabs the bin. There's a skunk inside in reading glasses, doing a crossword, mad as hell to be interrupted.",
     "One wheel falls off. Now he's dragging the bin down the street like a dead body.",
     "The garbage truck sees him coming, flips on its blinker and speeds up, the smelly bastard.",
     "Dale chases it in slippers. The skunk rides on the lid like a damn parade float, waving.",
     "The neighbors watch from their windows, sipping coffee and taking bets. Even the mailman bets against him, that two-faced shit.",
     "At the end of the block, the garbage truck spreads two big wings and takes off, honking, headed south for the winter.",
     "Dale follows it on foot for six hundred miles, the bin bumping behind him the whole goddamn way.",
     "He finds it at a landfill in Mississippi, where all the garbage trucks spend the winter.",
     "They're lying in the sun in a big circle, beeping softly whenever one of them rolls over.",
     "The lead truck says, buddy, it's December. We don't do pickups in December, so fuck off.",
     "Dale cries. The skunk sprays out of sympathy, and that's some nasty-ass sympathy.",
     "The trucks feel bad. They let him toss in one bag. It's the most beautiful crunch he's ever heard.",
     "He rides home on a recycling truck that lectures him about plastic the whole way, the preachy little prick.",
     "Back home, the bin is somehow full again, and the skunk finished the crossword, the smug striped asshole.",
     "Dale sits on the curb all night in his robe, staring down the road.",
     "Around six in the morning, two streets over, something starts beeping."]

SHOTS = [(0, "robe"), (1, "skunk"), (2, "wheel"), (3, "blinker"), (4, "chase"), (5, "neighbors"), (6, "wings"), (7, "miles"),
         (8, "landfill"), (9, "circle"), (10, "lead"), (11, "spray"), (12, "crunch"), (13, "recycle"), (14, "home"), (15, "curb"),
         (16, "dawn")]

SFX = {"robe": [(0.15, "beep", 0.25), (0.55, "beep", 0.25)], "skunk": [(0.1, "whoosh", 0.3), (0.6, "buzz", 0.3)],
       "wheel": [(0.08, "crash", 0.3), (0.4, "grind", 0.3)], "blinker": [(0.3, "ding", 0.3), (0.5, "whoosh", 0.4), (0.8, "horn", 0.3)],
       "chase": [(0.2, "whoosh", 0.3), (0.6, "party", 0.3)], "neighbors": [(0.25, "cha", 0.3), (0.75, "cha", 0.4)],
       "wings": [(0.25, "flock", 0.4), (0.5, "honk", 0.5), (0.7, "honk", 0.4)],
       "miles": [(0.2, "grind", 0.3), (0.5, "crash", 0.2), (0.8, "grind", 0.3)], "landfill": [(0.2, "whoosh", 0.3), (0.7, "beep", 0.2)],
       "circle": [(0.45, "beep", 0.3), (0.8, "beep", 0.3)], "lead": [(0.2, "beep", 0.3), (0.8, "horn", 0.4)],
       "spray": [(0.1, "sob", 0.4), (0.5, "burp", 0.4), (0.65, "whoosh", 0.3)],
       "crunch": [(0.45, "whoosh", 0.3), (0.55, "grind", 0.6), (0.62, "crash", 0.5), (0.8, "party", 0.3)],
       "recycle": [(0.1, "horn", 0.3), (0.6, "buzz", 0.3)], "home": [(0.2, "picfall", 0.3), (0.7, "cha", 0.3)],
       "curb": [(0.3, "whoosh", 0.15)], "dawn": [(0.55, "beep", 0.6)]}

ROBE = (0.35, 0.55, 0.85); PJ = (0.85, 0.7, 0.75); SLIP = (0.98, 0.75, 0.85); BINC = (0.15, 0.4, 0.25); BIND = (0.1, 0.28, 0.17)
TRUCK = (0.2, 0.55, 0.25); TRUCKD = (0.12, 0.35, 0.15); RECY = (0.15, 0.4, 0.8); GOLD = (0.95, 0.75, 0.15); RED = (0.85, 0.12, 0.1)
GRASS = (0.42, 0.68, 0.3); ROAD = (0.3, 0.3, 0.32); WALK = (0.78, 0.78, 0.75); STEEL = (0.65, 0.67, 0.7)
DIRT = (0.55, 0.45, 0.32); STINK = (0.55, 0.75, 0.2); ORANGE = (1.0, 0.55, 0.05); CREAM = (0.97, 0.95, 0.88)
HOUSES = [((0.85, 0.8, 0.6), (0.55, 0.25, 0.2)), ((0.7, 0.82, 0.9), (0.3, 0.3, 0.35)), ((0.95, 0.9, 0.85), (0.25, 0.35, 0.5)),
          ((0.9, 0.7, 0.6), (0.4, 0.25, 0.2)), ((0.8, 0.88, 0.7), (0.35, 0.3, 0.3))]


def build(name, N):
    import bpy
    from kit import (reset, person, cam_key, arms, walk, expr, talk, face, appear_at, hide_from, K, box, ball,
                     cyl, cone, plane, text, empty, R, WHITE, BLACK, SKIN, BOOT, BROWN, MOUTH, sign, confetti, cry, sparks)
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

    def caps3(a, b, c3, cols, cuts=(0.33, 0.66)):
        t1 = cap(a, 0.45, cols[0]); appear_at(t1, f(0.03)); hide_from(t1, f(cuts[0]))
        t2 = cap(b, 0.45, cols[1]); appear_at(t2, f(cuts[0] + 0.01)); hide_from(t2, f(cuts[1]))
        if c3:
            t3 = cap(c3, 0.45, cols[2]); appear_at(t3, f(cuts[1] + 0.01))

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

    # ---------------------------------------------------------------- characters / props
    def dale(loc=(0, 0, 0), rot=0, tears=False):
        D = person("dale", shirt=ROBE, pants=PJ, tears=tears)
        box((0.98, 0.66, 0.6), ROBE, (0, 0, -0.28), D["torso"])           # robe skirt
        box((1.0, 0.68, 0.1), (0.25, 0.4, 0.7), (0, 0, 0.15), D["torso"])   # belt
        box((0.3, 0.1, 0.5), PLAIDC, (0, -0.5, 0.55), D["torso"])          # pj top showing
        for lp in D["legs"]: box((0.42, 0.56, 0.2), SLIP, (0, -0.06, -0.84), lp)
        D["root"].location = loc; face(D, rot)
        return D

    PLAIDC = (0.78, 0.08, 0.06)

    def skunk(loc=(0, 0, 0), rot=0, s=1.0, parent=None, paper=True, done=False):
        g = empty("skunk", parent, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s, s, s)
        ball((0.6, 0.5, 0.8), BLACK, (0, 0, 0.4), g)
        box((0.14, 0.52, 0.7), WHITE, (0, 0.12, 0.5), g)
        hd = empty("shead", g, (0, -0.02, 0.95))
        ball((0.48, 0.44, 0.42), BLACK, (0, 0, 0), hd); box((0.1, 0.05, 0.3), WHITE, (0, -0.21, 0.1), hd)
        ball((0.16, 0.2, 0.12), BLACK, (0, -0.24, -0.06), hd); ball((0.06, 0.06, 0.06), (0.9, 0.5, 0.6), (0, -0.34, -0.05), hd)
        for x in (-0.15, 0.15):
            cone(0.08, 0, 0.14, BLACK, (x, 0, 0.24), hd, verts=4)
            box((0.08, 0.03, 0.05), WHITE, (x * 0.8, -0.22, 0.04), hd); box((0.035, 0.035, 0.035), BLACK, (x * 0.8, -0.235, 0.04), hd)
            # reading glasses
            box((0.15, 0.02, 0.02), (0.7, 0.55, 0.2), (x * 0.8, -0.25, 0.08), hd); box((0.15, 0.02, 0.02), (0.7, 0.55, 0.2), (x * 0.8, -0.25, 0.0), hd)
            box((0.02, 0.02, 0.1), (0.7, 0.55, 0.2), (x * 0.8 + 0.07, -0.25, 0.04), hd); box((0.02, 0.02, 0.1), (0.7, 0.55, 0.2), (x * 0.8 - 0.07, -0.25, 0.04), hd)
        brow = [box((0.12, 0.03, 0.03), WHITE, (x * 0.8, -0.24, 0.14), hd, rot=(0, R(25 if x < 0 else -25), 0)) for x in (-0.15, 0.15)]
        tail = empty("tail", g, (0, 0.25, 0.3))
        ball((0.45, 0.45, 1.1), BLACK, (0, 0.2, 0.5), tail, rot=(R(-20), 0, 0)); box((0.12, 0.47, 0.9), WHITE, (0, 0.2, 0.55), tail, rot=(R(-20), 0, 0))
        armL = empty("sarmL", g, (-0.28, -0.1, 0.6)); armR = empty("sarmR", g, (0.28, -0.1, 0.6))
        for a in (armL, armR): box((0.1, 0.1, 0.3), BLACK, (0, -0.1, -0.1), a, rot=(R(-50), 0, 0))
        pp = None
        if paper:
            pp = empty("paper", g, (0, -0.42, 0.55))
            box((0.62, 0.03, 0.45), CREAM, (0, 0, 0), pp, rot=(R(-15), 0, 0))
            for i in range(4):
                for j in range(4):
                    filled = done or (i + j) % 3 == 0
                    box((0.1, 0.02, 0.07), BLACK if filled else (0.8, 0.8, 0.8), (-0.18 + i * 0.12, -0.02, 0.12 - j * 0.09), pp, rot=(R(-15), 0, 0))
        return dict(root=g, head=hd, tail=tail, arms=(armL, armR), paper=pp)

    def wave(sk, f0, f1, rate=6):
        a = sk["arms"][1]
        for fr in range(f0, f1, rate):
            K(a, "rotation_euler", fr, (R(-160), R(30 if (fr // rate) % 2 else -30), 0))

    def wbin(loc=(0, 0, 0), rot=0, full=False):
        g = empty("bin", None, loc); g.rotation_euler = (0, 0, R(rot))
        box((1.1, 1.1, 1.5), BINC, (0, 0, 0.9), g)
        box((1.2, 0.15, 0.12), BIND, (0, 0.6, 1.55), g)   # handle
        wh = [cyl(0.2, 0.15, BLACK, (x, 0.5, 0.2), g, rot=(0, R(90), 0), verts=10) for x in (-0.48, 0.48)]
        lid = empty("lid", g, (0, 0.55, 1.68))
        box((1.2, 1.2, 0.1), BIND, (0, -0.58, 0), lid)
        if full:
            rnd = random.Random(4)
            for i in range(7):
                ball((0.55, 0.55, 0.5), rnd.choice([BLACK, (0.2, 0.2, 0.22), WHITE]), (rnd.uniform(-0.35, 0.35), rnd.uniform(-0.3, 0.3), 1.7 + rnd.uniform(0, 0.6)), g)
        return dict(root=g, lid=lid, wheels=wh)

    def lid_open(B, fr, deg=-110, kind=None):
        K(B["lid"], "rotation_euler", fr, (R(deg), 0, 0), kind)

    def gtruck(loc=(0, 0, 0), rot=0, col=TRUCK, label="CITY SANITATION", facey=False, wings=False):
        """Cab toward -y."""
        g = empty("gtruck", None, loc); g.rotation_euler = (0, 0, R(rot))
        dk = tuple(x * 0.65 for x in col)
        box((2.5, 2.2, 2.5), WHITE, (0, -2.6, 1.75), g)
        box((2.3, 0.06, 1.0), (0.45, 0.7, 0.85), (0, -3.72, 2.3), g)
        box((2.6, 0.3, 0.4), (0.5, 0.5, 0.52), (0, -3.8, 0.75), g)
        for x in (-0.9, 0.9): box((0.4, 0.06, 0.25), (1, 0.95, 0.6), (x, -3.72, 1.2), g)
        blink = box((0.25, 0.08, 0.2), ORANGE, (1.15, -3.74, 1.55), g)
        box((2.6, 5.4, 3.0), col, (0, 0.95, 2.1), g)
        box((2.6, 0.9, 2.7), dk, (0, 4.0, 1.85), g)
        hop = box((2.0, 0.05, 1.2), BLACK, (0, 4.46, 1.6), g)
        blade = box((1.9, 0.08, 0.3), STEEL, (0, 4.5, 2.3), g)
        text(label, 0.45, WHITE, (1.31, 1.0, 2.4), g, rot=(R(90), 0, R(90)))
        text(label, 0.45, WHITE, (-1.31, 1.0, 2.4), g, rot=(R(90), 0, R(-90)))
        for y in (-2.6, 1.6, 3.2):
            for x in (-1.2, 1.2): cyl(0.55, 0.4, BLACK, (x, y, 0.55), g, rot=(0, R(90), 0), verts=12)
        out = dict(root=g, blink=blink, blade=blade)
        if facey:
            Fc = facebits(g, (0, -3.76, 2.3), s=3.0, mouth_w=0.3)
            out["face"] = Fc
        if wings:
            ws = []
            for sx in (-1, 1):
                w = empty("wing", g, (sx * 1.3, 0.8, 3.2)); w["_ws"] = 1.7
                for k in range(4):
                    box((3.2 - k * 0.5, 1.2 - k * 0.15, 0.08), (0.92, 0.92, 0.9) if k % 2 == 0 else (0.75, 0.75, 0.78),
                        (sx * (1.6 - k * 0.25), 0.4 - k * 0.5, 0), w)
                w.scale = (0, 0, 0); ws.append(w)
            out["wings"] = ws
        return out

    def flap(T, f0, f1, rate=8):
        for w, sx in zip(T["wings"], (-1, 1)):
            K(w, "scale", f0 - 1, (0, 0, 0), "CONSTANT"); K(w, "scale", f0 + 6, (1.7, 1.7, 1.7))
            for fr in range(f0, f1, rate):
                up = (fr // rate) % 2
                K(w, "rotation_euler", fr, (0, R(sx * -(35 if up else -20)), 0))

    def blinker(T, f0, f1, rate=6):
        for fr in range(f0, f1, rate):
            K(T["blink"], "scale", fr, (1, 1, 1) if (fr // rate) % 2 else (0.01, 0.01, 0.01), "CONSTANT")

    def house(loc, i, wins=(-1.6, 1.6)):
        col, roof = HOUSES[i % len(HOUSES)]
        g = empty("house", None, loc)
        W, D, H = 6.0, 5.0, 3.6
        box((W, 0.2, 1.3), col, (0, 0, 0.65), g)
        box((W, 0.2, 0.9), col, (0, 0, H - 0.45), g)
        xs = sorted([-W / 2] + [w - 0.7 for w in wins] + [w + 0.7 for w in wins] + [W / 2])
        for a, b in zip(xs[0::2], xs[1::2]):
            if b - a > 0.01: box((b - a, 0.2, H - 2.2), col, ((a + b) / 2, 0, 1.3 + (H - 2.2) / 2), g)
        for w in wins:
            for z in (1.3, H - 0.9): box((1.5, 0.26, 0.1), WHITE, (w, -0.02, z), g)
            for x in (-0.7, 0.7): box((0.1, 0.26, H - 2.2), WHITE, (w + x, -0.02, 1.3 + (H - 2.2) / 2), g)
        box((W, 0.2, H), tuple(x * 0.5 for x in col), (0, D, H / 2), g)
        for sx in (-1, 1): box((0.2, D, H), col, (sx * W / 2, D / 2, H / 2), g)
        box((W, D, 0.1), (0.35, 0.3, 0.28), (0, D / 2, 0.05), g)
        rf = cone(4.6, 0.0, 2.2, roof, (0, D / 2, H + 1.1), g, verts=4); rf.rotation_euler = (0, 0, R(45)); rf.scale = (1.0, 0.85, 1.0)
        return g

    def street(bg=(0.6, 0.82, 0.98), houses=True, n=5, y=7.0, x0=-14):
        reset(bg)
        plane((200, 200), GRASS)
        plane((200, 6), ROAD, (0, 0, 0.01))
        for x in range(-100, 100, 6): box((2.5, 0.2, 0.01), (0.95, 0.85, 0.2), (x, 0, 0.02))
        plane((200, 1.6), WALK, (0, 3.8, 0.03)); plane((200, 1.6), WALK, (0, -3.8, 0.03))
        box((200, 0.3, 0.15), WALK, (0, 3.0, 0.07)); box((200, 0.3, 0.15), WALK, (0, -3.0, 0.07))
        if houses:
            for i in range(n): house((x0 + i * 7.5, y, 0), i)
        rnd = random.Random(3)
        for i in range(8):
            x = -30 + i * 8 + rnd.uniform(-1, 1)
            cyl(0.18, 2.0, (0.45, 0.3, 0.15), (x + 3.6, 5.0, 1.0), verts=6); ball((1.6, 1.6, 1.8), (0.2, 0.5, 0.25), (x + 3.6, 5.0, 2.6))

    def highway(dash_scroll=None):
        plane((300, 300), (0.62, 0.7, 0.35))
        plane((8, 300), ROAD, (0, 0, 0.01))
        g = empty("dashes", None, (0, 0, 0))
        for y in range(-150, 150, 8): box((0.25, 3.5, 0.01), WHITE, (0, y, 0.02), g)
        rnd = random.Random(2)
        for i in range(40):
            x = rnd.choice([-1, 1]) * rnd.uniform(8, 40); y = rnd.uniform(-140, 140)
            cyl(0.2, 1.5, (0.4, 0.25, 0.1), (x, y, 0.75), verts=6); ball((2.2, 2.2, 2.6), (0.25, 0.5, 0.22), (x, y, 2.6))
        return g

    def drag(D, B, f0, f1, start, end, step=5, tilt=50):
        """Dale walks start->end (moving in +x or -x) dragging tilted bin behind him."""
        walk(D, f0, f1, start, end, step=step)
        dx = 1 if end[0] > start[0] else -1
        face(D, 90 if dx > 0 else -90)
        off = (-dx * 1.6, 0, 0.0)
        K(B["root"], "location", f0, (start[0] + off[0], start[1], 0.25), "LINEAR"); K(B["root"], "location", f1, (end[0] + off[0], end[1], 0.25), "LINEAR")
        B["root"].rotation_euler = (0, R(dx * tilt), R(90 if dx > 0 else -90))
        for fr in range(f0, f1, 8):
            K(B["root"], "rotation_euler", fr, (0, R(dx * (tilt if (fr // 8) % 2 else tilt * 0.88)), R(90 if dx > 0 else -90)))
        for fr in range(f0, f1 + 1, step):
            K(D["arms"][0], "rotation_euler", fr, (R(-dx * 0), R(0), 0))
            K(D["arms"][1 if dx < 0 else 0], "rotation_euler", fr, (R(40), 0, 0))

    def mound(loc, s=1.0, seed=0):
        rnd = random.Random(seed)
        g = empty("mound", None, loc); g.scale = (s, s, s)
        cone(4.0, 0.5, 2.6, DIRT, (0, 0, 1.3), g, verts=7)
        for i in range(14):
            a = rnd.uniform(0, 6.28); r = rnd.uniform(0.6, 3.4); z = max(0.2, 2.6 * (1 - r / 4.0))
            box((rnd.uniform(0.3, 0.7),) * 3, rnd.choice([(0.2, 0.2, 0.22), WHITE, (0.8, 0.3, 0.2), (0.3, 0.5, 0.8), (0.9, 0.8, 0.3)]),
                (math.cos(a) * r, math.sin(a) * r, z), g, rot=(rnd.random(), rnd.random(), rnd.random()))
        return g

    def landfill(bg=(0.75, 0.85, 0.95)):
        reset(bg)
        plane((300, 300), (0.6, 0.52, 0.38))
        for i, (x, y, s) in enumerate(((-14, 18, 1.6), (12, 20, 1.8), (-24, 6, 1.2), (24, 8, 1.3), (0, 30, 2.2))):
            mound((x, y, 0), s, seed=i)
        sun = ball((6, 6, 6), (1.0, 0.9, 0.4), (-20, 90, 30))

    def stink(f0, f1, center, n=26, seed=6, spread=3.0):
        rnd = random.Random(seed)
        for i in range(n):
            o = ball((0.6, 0.6, 0.6), rnd.choice([STINK, (0.45, 0.65, 0.15), (0.65, 0.8, 0.3)]), center)
            st = f0 + rnd.randint(0, max(1, (f1 - f0) // 3))
            d = (rnd.uniform(-spread, spread), rnd.uniform(-spread, spread * 0.5), rnd.uniform(0, spread))
            K(o, "scale", 1, (0, 0, 0), "CONSTANT"); K(o, "scale", st - 1, (0, 0, 0), "CONSTANT"); K(o, "scale", st, (0.3, 0.3, 0.3))
            K(o, "location", st, center, "LINEAR")
            K(o, "location", f1, (center[0] + d[0], center[1] + d[1], center[2] + d[2]), "LINEAR")
            K(o, "scale", f1, (1.6, 1.6, 1.6), "LINEAR")

    # ---------------------------------------------------------------- shots
    if name == "robe":
        street()
        D = dale((0.8, 5.0, 0), 0)
        B = wbin((-1.4, 2.4, 0), 0)
        sign("2 STREETS\nOVER", (14, 6.0, 2.4), size=(2.4, 0.1, 1.0), color=(0.1, 0.45, 0.2), tcol=WHITE, tsize=0.32)
        cyl(0.05, 2.0, STEEL, (14, 6.05, 1.0), verts=6)
        K(D["root"], "rotation_euler", f(0.12), (0, 0, 0)); K(D["root"], "rotation_euler", f(0.2), (0, 0, R(70)))
        expr(D, f(0.2), eyes="wide"); expr(D, f(0.6), eyes="normal")
        K(D["root"], "rotation_euler", f(0.6), (0, 0, R(70))); K(D["root"], "rotation_euler", f(0.66), (0, 0, 0))
        arms(D, f(0.7), l=(0, 10), r=(0, 10)); arms(D, f(0.78), l=(30, 40), r=(30, 40))
        caps3("GARBAGE DAY", "*BEEP BEEP*\n2 STREETS OVER", "STILL IN HIS\nGODDAMN ROBE", (WHITE, ORANGE, RED), cuts=(0.2, 0.6))
        cam_key(c, 1, (0.0, -6.0, 2.6), (0, 3.5, 2.0), lens=24); cam_key(c, f(0.6), (0.3, -2.5, 2.4), (0.5, 4.5, 2.0), lens=26)
        cam_key(c, N, (0.5, -0.8, 2.4), (0.7, 5.0, 1.9), lens=28)

    elif name == "skunk":
        street()
        B = wbin((0, 2.4, 0), 0)
        D = dale((1.4, 3.2, 0), -40)
        arms(D, 1, r=(70, -10))
        Sk = skunk((0, -0.1, 0.9), 0, s=0.9, parent=B["root"])
        lid_open(B, 1, 0); lid_open(B, f(0.08), -115)
        K(Sk["root"], "location", f(0.08), (0, -0.1, 0.5)); K(Sk["root"], "location", f(0.14), (0, -0.1, 1.15))
        K(Sk["head"], "rotation_euler", f(0.5), (R(0), 0, 0)); K(Sk["head"], "rotation_euler", f(0.56), (R(-10), 0, R(25)))
        expr(D, f(0.12), eyes="wide", mouth="open")
        caps3("SKUNK.", "READING GLASSES.\nCROSSWORD.", "MAD AS HELL", (WHITE, GOLD, RED), cuts=(0.25, 0.58))
        cam_key(c, 1, (0.2, -3.0, 3.2), (0, 2.4, 2.0), lens=26); cam_key(c, f(0.2), (0.1, -0.8, 2.8), (0, 2.3, 2.4), lens=30)
        cam_key(c, N, (0.1, -0.2, 2.75), (0, 2.3, 2.45), lens=32)

    elif name == "wheel":
        street()
        D = dale((4, -1.2, 0), 90)
        B = wbin((2.4, -1.2, 0.25), 90)
        drag(D, B, 1, N, (4, -1.2, 0), (-8, -1.2, 0), step=6)
        Sk = skunk((0, -0.1, 1.4), 0, s=0.7, parent=B["root"])
        lid_open(B, 1, -115)
        wl = B["wheels"][0]
        wf = empty("wfall", None, (0, 0, 0))
        w2 = cyl(0.2, 0.15, BLACK, (2.0, -0.7, 0.2), wf, rot=(0, R(90), 0), verts=10)
        hide_from(wl, f(0.05))
        appear_at(w2, f(0.05), pop=False)
        K(w2, "location", f(0.05), (2.0, -0.7, 0.2), "LINEAR"); K(w2, "location", N, (14, -2.0, 0.2), "LINEAR")
        caps3("*CLUNK*", "ONE WHEEL", "LIKE A\nDEAD BODY", (WHITE, GOLD, RED), cuts=(0.2, 0.45))
        cam_key(c, 1, (2.0, -9.0, 2.0), (2.0, -1.2, 1.3), lens=26); cam_key(c, N, (-6.0, -9.0, 2.0), (-6.0, -1.2, 1.3), lens=26)

    elif name == "blinker":
        street()
        T = gtruck((-2, -1.4, 0), -90)
        blinker(T, f(0.2), N)
        K(T["root"], "location", f(0.45), (-2, -1.4, 0)); K(T["root"], "location", N, (-34, -1.4, 0))
        D = dale((9, -1.2, 0), -90); B = wbin((10.6, -1.2, 0.25), -90)
        drag(D, B, 1, N, (9, -1.2, 0), (3, -1.2, 0), step=6)
        caps3("SEES HIM\nCOMING", "*BLINK BLINK*", "SMELLY\nBASTARD", (WHITE, ORANGE, RED), cuts=(0.25, 0.5))
        cam_key(c, 1, (-9.0, -9.0, 2.8), (-2, -1.4, 2.0), lens=24); cam_key(c, f(0.45), (-8.5, -8.5, 2.8), (-3, -1.4, 2.0), lens=24)
        cam_key(c, N, (-4.0, -11.0, 3.0), (-10, -1.4, 2.0), lens=22)

    elif name == "chase":
        street()
        T = gtruck((-14, -1.4, 0), -90)
        K(T["root"], "location", 1, (-14, -1.4, 0), "LINEAR"); K(T["root"], "location", N, (-40, -1.4, 0), "LINEAR")
        D = dale((6, -1.2, 0), -90); B = wbin((7.6, -1.2, 0.25), -90)
        drag(D, B, 1, N, (6, -1.2, 0), (-14, -1.2, 0), step=4, tilt=8)
        lid_open(B, 1, 0)
        Sk = skunk((0, -0.55, 1.72), 90, s=0.8, parent=B["root"], paper=False)
        wave(Sk, f(0.45), N)
        caps3("IN SLIPPERS", "PARADE FLOAT", "*WAVES*", (SLIP, GOLD, WHITE), cuts=(0.4, 0.7))
        cam_key(c, 1, (5.5, -9.0, 2.6), (6.0, -1.2, 1.4), lens=26); cam_key(c, N, (-14.5, -9.0, 2.6), (-14.0, -1.2, 1.4), lens=26)

    elif name == "neighbors":
        street(houses=True, n=3, y=6.0, x0=-7.5)
        cols = [(0.9, 0.4, 0.4), (0.4, 0.6, 0.9), (0.95, 0.8, 0.3), (0.5, 0.75, 0.5), (0.8, 0.5, 0.8), (0.6, 0.6, 0.6)]
        for i, hx in enumerate((-7.5, 0, 7.5)):
            for j, wx in enumerate((-1.6, 1.6)):
                P = person("nb%d%d" % (i, j), shirt=cols[(i * 2 + j) % 6], hat=None, belly=(i + j) % 2 == 0, mustache=j == 0, hair=(0.3, 0.2, 0.1))
                P["root"].location = (hx + wx, 6.9, -0.3)
                if j == 0:
                    mug = cyl(0.13, 0.25, WHITE, (0, 0, -0.05), P["hands"][1], verts=8)
                    for fr in range(1 + i * 7, N, 30):
                        K(P["arms"][1], "rotation_euler", fr, (R(-40), 0, 0)); K(P["arms"][1], "rotation_euler", fr + 10, (R(-120), 0, 0)); K(P["arms"][1], "rotation_euler", fr + 18, (R(-40), 0, 0))
                else:
                    cash = box((0.35, 0.05, 0.18), (0.3, 0.65, 0.3), (0, -0.1, -0.05), P["hands"][1])
                    arms(P, f(0.3), r=(120, -10))
        M = person("mail", shirt=(0.25, 0.35, 0.6), pants=(0.25, 0.35, 0.6), hat=None, belly=False, mustache=True)
        cyl(0.42, 0.2, (0.25, 0.35, 0.6), (0, 0, 0.8), M["neck"])
        box((0.4, 0.3, 0.5), (0.4, 0.25, 0.12), (0.6, -0.1, 0.1), M["torso"])
        M["root"].location = (2.5, 3.6, 0); face(M, 0)
        cash = box((0.5, 0.05, 0.25), (0.3, 0.65, 0.3), (0, -0.1, -0.05), M["hands"][1]); appear_at(cash, f(0.62))
        arms(M, f(0.6), r=(0, 10)); arms(M, f(0.66), r=(130, -10))
        expr(M, f(0.7), eyes="closed")
        caps3("TAKING BETS", "EVEN THE\nMAILMAN", "TWO-FACED\nSHIT", (WHITE, (0.4, 0.6, 1.0), RED), cuts=(0.42, 0.68))
        cam_key(c, 1, (0, -9.0, 3.6), (0, 6, 2.4), lens=24); cam_key(c, f(0.55), (0.5, -6.5, 3.0), (0.5, 6, 2.2), lens=26)
        cam_key(c, f(0.58), (2.2, -1.2, 2.2), (2.5, 3.6, 1.9), lens=28, kind="CONSTANT"); cam_key(c, N, (2.3, -0.4, 2.2), (2.5, 3.6, 1.95), lens=30)

    elif name == "wings":
        street()
        T = gtruck((-4, -1.4, 0), -90, wings=True)
        flap(T, f(0.15), N)
        K(T["root"], "location", f(0.35), (-4, -1.4, 0)); K(T["root"], "location", f(0.6), (-14, 4, 6)); K(T["root"], "location", N, (-30, 40, 22))
        K(T["root"], "rotation_euler", f(0.35), (0, 0, R(-90))); K(T["root"], "rotation_euler", f(0.6), (R(-10), 0, R(-60)))
        D = dale((5, -1.2, 0), -90); B = wbin((6.6, -1.2, 0.25), -90); B["root"].rotation_euler = (0, R(-50), R(-90))
        expr(D, f(0.2), eyes="wide", mouth="huge")
        sign("END OF BLOCK", (-10, -3.4, 2.2), size=(2.4, 0.1, 0.6), color=(0.9, 0.8, 0.1), tcol=BLACK, tsize=0.3)
        cyl(0.05, 2.0, STEEL, (-10, -3.35, 1.0), verts=6)
        caps3("*SPREADS WINGS*", "*HONK HONK*", "SOUTH FOR\nTHE WINTER", (WHITE, GOLD, (0.6, 0.85, 1.0)), cuts=(0.3, 0.62))
        cam_key(c, 1, (8.0, -9.0, 2.0), (-2, -1.0, 2.4), lens=24); cam_key(c, f(0.4), (7.0, -8.0, 2.0), (-4, -1.0, 3.0), lens=24)
        cam_key(c, N, (7.5, -6.0, 1.6), (-16, 20, 12), lens=22)

    elif name == "miles":
        reset((0.65, 0.82, 0.98)); highway()
        D = dale((0, 10, 0), 180); B = wbin((0, 11.6, 0.25), 180)
        walk(D, 1, N, (0.0, 30, 0), (0.0, -10, 0), step=5)
        face(D, 0)
        K(B["root"], "location", 1, (0.0, 31.6, 0.25), "LINEAR"); K(B["root"], "location", N, (0.0, -8.4, 0.25), "LINEAR")
        for fr in range(1, N, 6):
            K(B["root"], "rotation_euler", fr, (R(-50 if (fr // 6) % 2 else -42), 0, 0)); K(B["root"], "location", fr, (0, 31.6 - 40 * (fr - 1) / (N - 1), 0.25 + (0.25 if (fr // 6) % 2 else 0)))
        for fr in range(1, N, 5): K(D["arms"][1], "rotation_euler", fr, (R(-30), 0, 0))
        sign("MISSISSIPPI\n600", (5.5, 4, 3.2), size=(3.4, 0.15, 1.6), color=(0.1, 0.45, 0.2), tcol=WHITE, tsize=0.5)
        for x in (4.3, 6.7): cyl(0.08, 3, STEEL, (x, 4.05, 1.2), verts=6)
        caps3("600 MILES", "ON FOOT", "THE WHOLE\nGODDAMN WAY", (WHITE, SLIP, RED), cuts=(0.3, 0.55))
        cam_key(c, 1, (3.0, 20.0, 2.6), (0, 30, 1.6), lens=24)
        for k in range(1, 9):
            fr = f(k / 8); y = 30 - 40 * (fr - 1) / (N - 1)
            cam_key(c, fr, (3.0, y - 10, 2.6), (0, y, 1.6), lens=24)

    elif name == "landfill":
        landfill()
        sign("MISSISSIPPI\nSTATE LANDFILL", (0, 4, 4.2), size=(6.4, 0.2, 2.0), color=(0.4, 0.3, 0.2), tcol=CREAM, tsize=0.6)
        for x in (-2.8, 2.8): cyl(0.15, 4, (0.4, 0.25, 0.1), (x, 4.1, 2))
        rnd = random.Random(1)
        for i in range(5):
            gtruck((-12 + i * 6, 16 + rnd.uniform(-2, 2), 0), rnd.uniform(-30, 30) + 180)
        D = dale((1.5, 0.5, 0), 180); B = wbin((2.6, 0.5, 0.25), 180); B["root"].rotation_euler = (0, R(-45), R(180))
        caps3("MISSISSIPPI", "WHERE GARBAGE\nTRUCKS WINTER", None, (GOLD, WHITE, WHITE), cuts=(0.4, 0.99))
        cam_key(c, 1, (0, -6.0, 4.0), (0, 6, 3.4), lens=24); cam_key(c, N, (5.0, -6.0, 5.0), (0, 14, 2.0), lens=22)

    elif name == "circle":
        landfill((0.95, 0.85, 0.65))
        trucks = []
        for i in range(8):
            a = i * math.pi / 4
            T = gtruck((math.cos(a) * 8, 10 + math.sin(a) * 8, 1.3), 0)
            T["root"].rotation_euler = (0, R(90), a + math.pi / 2)
            trucks.append(T)
        sun = cyl(4, 0.2, (1.0, 0.85, 0.3), (0, 40, 22), rot=(R(90), 0, 0), verts=16)
        Tr = trucks[6]
        r0 = tuple(Tr["root"].rotation_euler)
        K(Tr["root"], "rotation_euler", f(0.4), r0); K(Tr["root"], "rotation_euler", f(0.55), (0, R(-90), r0[2]))
        K(Tr["root"], "location", f(0.4), tuple(Tr["root"].location)); K(Tr["root"], "location", f(0.47), (Tr["root"].location[0], Tr["root"].location[1], 3.5)); K(Tr["root"], "location", f(0.55), tuple(Tr["root"].location))
        caps3("LYING IN\nTHE SUN", "*beep*", "*beep*", (GOLD, WHITE, WHITE), cuts=(0.42, 0.75))
        cam_key(c, 1, (0, -12.0, 12.0), (0, 10, 0), lens=22); cam_key(c, N, (2.0, -8.0, 9.0), (0, 8, 0.5), lens=24)

    elif name == "lead":
        landfill()
        T = gtruck((0, 7, 0), 0, facey=True)
        ftalk(T["face"], f(0.05), f(0.95), rate=5)
        for k, x in enumerate((-7, 7)): gtruck((x, 12, 0), 20 if x < 0 else -20)
        D = dale((0.8, 0.5, 0), 180); B = wbin((2.2, 0.8, 0), 180)
        caps3("BUDDY,\nIT'S DECEMBER", "NO PICKUPS\nIN DECEMBER", "SO FUCK OFF", (WHITE, GOLD, RED), cuts=(0.35, 0.7))
        cam_key(c, 1, (-3.0, -5.5, 2.2), (0, 6, 2.6), lens=24); cam_key(c, N, (-1.5, -2.0, 2.0), (0, 6, 2.8), lens=26)

    elif name == "spray":
        landfill()
        gtruck((0, 9, 0), 0); gtruck((-8, 13, 0), 25)
        D = dale((-0.6, 0.5, 0), 0, tears=True); cry(D, 1, N); expr(D, 1, eyes="closed", mouth="open")
        B = wbin((1.6, 0.8, 0), 0)
        Sk = skunk((0, -0.1, 1.1), 180, s=0.75, parent=B["root"], paper=False)
        K(Sk["tail"], "rotation_euler", f(0.4), (0, 0, 0)); K(Sk["tail"], "rotation_euler", f(0.45), (R(40), 0, 0))
        stink(f(0.46), N, (1.6, 1.4, 2.0), n=30, spread=3.5)
        expr(D, f(0.6), eyes="wide", mouth="huge")
        caps3("*SOB*", "SYMPATHY\nSPRAY", "NASTY-ASS\nSYMPATHY", (WHITE, STINK, RED), cuts=(0.3, 0.62))
        cam_key(c, 1, (0.4, -5.0, 2.2), (0.4, 0.7, 1.8), lens=26); cam_key(c, N, (1.0, -7.0, 2.8), (0.6, 1.2, 2.2), lens=24)

    elif name == "crunch":
        landfill()
        T = gtruck((0, 7.5, 0), 180)
        D = dale((-1.8, 1.8, 0), 200)
        bag = ball((0.6, 0.6, 0.7), BLACK, (0, 0, -0.2), D["hands"][1])
        box((0.15, 0.15, 0.2), BLACK, (0, 0, 0.2), bag)
        arms(D, 1, r=(20, -10)); arms(D, f(0.35), r=(-30, -10)); arms(D, f(0.45), r=(150, -10))
        hide_from(bag, f(0.45))
        fly = ball((0.6, 0.6, 0.7), BLACK, (0.8, 2.0, 2.6)); appear_at(fly, f(0.45), pop=False)
        K(fly, "location", f(0.45), (-1.6, 2.4, 2.6)); K(fly, "location", f(0.53), (0, 3.1, 1.8)); hide_from(fly, f(0.55))
        K(T["blade"], "location", f(0.54), (0, 4.5, 2.3)); K(T["blade"], "location", f(0.6), (0, 4.5, 1.1)); K(T["blade"], "location", f(0.7), (0, 4.5, 2.3))
        shk(f(0.55), f(0.68), amp=0.06)
        expr(D, f(0.62), eyes="closed")
        K(D["root"], "rotation_euler", f(0.6), (0, 0, R(200))); K(D["root"], "rotation_euler", f(0.66), (0, 0, R(-20)))
        confetti(f(0.72), N, (0.8, 0, 0), n=30, h=5)
        caps3("ONE BAG", "*CRUNCH*", "MOST BEAUTIFUL\nSOUND EVER", (WHITE, GOLD, (1.0, 0.7, 0.85)), cuts=(0.4, 0.7))
        cam_key(c, 1, (7.0, -1.5, 2.6), (0.5, 3.0, 1.8), lens=24); cam_key(c, f(0.5), (6.5, -1.0, 2.6), (0.3, 3.2, 1.8), lens=24)
        cam_key(c, f(0.71), (-1.2, -1.6, 2.4), (-1.8, 1.8, 2.2), lens=30, kind="CONSTANT"); cam_key(c, N, (-1.3, -1.2, 2.35), (-1.8, 1.8, 2.2), lens=32)

    elif name == "recycle":
        reset((0.65, 0.82, 0.98)); highway()
        T = gtruck((0, 0, 0), 0, col=RECY, label="RECYCLING", facey=True)
        sym = text("RECYCLE!", 0.6, WHITE, (1.31, 1.0, 3.2), T["root"], rot=(R(90), 0, R(90)))
        D = dale((0, 1.5, 3.6), 0); D["root"].parent = T["root"]
        D["hips"].location = (0, 0, 0.5)
        for lp in D["legs"]: lp.rotation_euler = (R(80), 0, 0)
        expr(D, 1, eyes="closed")
        ftalk(T["face"], f(0.03), N, rate=5)
        K(T["root"], "location", 1, (0, 40, 0), "LINEAR"); K(T["root"], "location", N, (0, -40, 0), "LINEAR")
        caps3("PLASTIC IS\nFOREVER, DALE", "THE WHOLE\nWAY HOME", "PREACHY\nLITTLE PRICK", (RECY, WHITE, RED), cuts=(0.35, 0.62))
        for k in range(0, 9):
            fr = f(k / 8); y = 40 - 80 * (fr - 1) / (N - 1)
            cam_key(c, fr, (6.5, y - 12, 3.4), (0, y + 0.5, 2.6), lens=24)

    elif name == "home":
        street()
        B = wbin((0, 2.4, 0), 0, full=True)
        lid_open(B, 1, -100)
        Sk = skunk((0, -0.15, 2.4), 0, s=0.85, parent=B["root"], done=True)
        K(Sk["head"], "rotation_euler", f(0.6), (0, 0, 0)); K(Sk["head"], "rotation_euler", f(0.66), (R(-15), 0, R(-10)))
        K(Sk["root"], "location", f(0.55), (0, -0.15, 2.4)); K(Sk["root"], "location", f(0.6), (0, -0.15, 2.4))
        K(Sk["paper"], "location", f(0.55), (0, -0.42, 0.55)); K(Sk["paper"], "location", f(0.62), (0, -0.55, 0.85))
        D = dale((2.2, 0.2, 0), 30); expr(D, f(0.1), eyes="wide", mouth="open")
        caps3("FULL AGAIN", "CROSSWORD:\nDONE", "SMUG STRIPED\nASSHOLE", (WHITE, GOLD, RED), cuts=(0.38, 0.68))
        cam_key(c, 1, (0.4, -4.0, 2.4), (0, 2.4, 2.2), lens=26); cam_key(c, N, (0.2, -1.4, 3.0), (0, 2.3, 3.0), lens=30)

    elif name == "curb":
        street(bg=(0.05, 0.07, 0.18))
        rnd = random.Random(9)
        for i in range(60): box((0.15, 0.15, 0.15), (1, 1, 0.9), (rnd.uniform(-60, 60), 80, rnd.uniform(8, 40)))
        ball((5, 5, 5), (0.95, 0.95, 0.85), (-25, 80, 32))
        cyl(0.12, 5.0, (0.3, 0.3, 0.32), (3.0, -3.6, 2.5), verts=6); box((1.2, 0.5, 0.2), (0.3, 0.3, 0.32), (2.5, -3.6, 5.0))
        ball((0.5, 0.5, 0.3), (1, 0.95, 0.6), (2.1, -3.6, 4.85))
        D = dale((0, -3.6, 0.1), -90)
        D["hips"].location = (0, 0, 0.5)
        for lp in D["legs"]: lp.rotation_euler = (R(80), 0, 0)
        B = wbin((-1.6, -4.2, 0), 0, full=True)
        caps3("ALL NIGHT", "IN HIS ROBE", "STARING DOWN\nTHE ROAD", (WHITE, ROBE, WHITE), cuts=(0.3, 0.55))
        cam_key(c, 1, (3.0, -12.0, 2.2), (-0.5, -3.6, 1.4), lens=26); cam_key(c, N, (1.8, -10.0, 1.8), (-0.8, -3.6, 1.3), lens=28)

    elif name == "dawn":
        street(bg=(1.0, 0.7, 0.45))
        cyl(5, 0.2, (1.0, 0.85, 0.4), (-60, 90, 6), rot=(R(90), 0, 0), verts=20)
        D = dale((0, -3.6, 0.1), -90)
        D["hips"].location = (0, 0, 0.5)
        for lp in D["legs"]: lp.rotation_euler = (R(80), 0, 0)
        B = wbin((-1.6, -4.2, 0), 0, full=True)
        lights = [ball((1.2, 1.2, 1.2), (1, 0.95, 0.6), (-40, y, 1.2)) for y in (-2.0, 0.0)]
        for L in lights: appear_at(L, f(0.5), pop=True)
        K(D["neck"], "rotation_euler", f(0.5), (0, 0, 0)); K(D["neck"], "rotation_euler", f(0.56), (0, 0, R(15)))
        expr(D, f(0.56), eyes="wide")
        caps3("6:00 AM", "TWO STREETS\nOVER", "*BEEP... BEEP...*", (GOLD, WHITE, ORANGE), cuts=(0.25, 0.52))
        cam_key(c, 1, (3.0, -12.0, 2.0), (-1.5, -3.6, 1.5), lens=26); cam_key(c, N, (1.2, -10.5, 1.7), (-2.5, -3.4, 1.5), lens=26)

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
