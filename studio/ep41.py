"""Episode 41: The Christmas Card."""
import sys, random, math
sys.path.insert(0, "/home/claude/deadhead-dale/studio")

S = ["Dale's taking his own Christmas card photo in his living room, with the camera on a stack of phone books and a ten-second timer.",
     'He hits the button, runs, trips over the ottoman and eats shit right in front of the tree. Flash. Take one.',
     'Take two, the tree leans in at the last second and photobombs him, the attention-starved bitch.',
     "Take three, his hamster Doreen is in the shot, but she's turned her back on the camera, because she's still pissed about Thanksgiving.",
     "Take four, Dale blinks. Take five, Dale blinks. Take six, he blinks so hard a light bulb pops in the kitchen, for fuck's sake.",
     "The camera starts talking. It says, buddy, I've shot weddings, I've shot a goddamn eclipse, and I've never seen a face like yours.",
     'So it calls in a pro: a flamingo fashion photographer from Milan in a black turtleneck, who drops in through the chimney like a dramatic asshole.',
     'He says, give me sad trucker, give me sexy trucker, give me trucker who just saw his tax bill, and Dale gives him the same face every damn time.',
     'He brings in a wind machine. The tinsel flies off, the ornaments fly off, and Doreen flies across the room, screaming every swear a hamster knows.',
     'He brings in a smoke machine, and the smoke detector goes off and joins the shoot, beeping on the beat, the needy plastic shit.',
     "The neighbors line up on the lawn with cocoa to watch through the window, like it's the goddamn Nativity.",
     "Take four hundred. Dale's mustache has given up and slid down to his chin.",
     'The flamingo screams that Dale has a face for radio, and flies back to Milan without his turtleneck, bare-ass naked and furious.',
     "Now it's just Dale and the camera again, and the camera says, real quiet, one more, big guy. For me.",
     "Dale doesn't run. He sits down in his recliner, Doreen climbs up on his belly, the tree leans in, and the smoke detector beeps once, real soft.",
     "Flash. Everybody's eyes are closed, and it's the best goddamn picture ever taken.",
     "He mails a hundred copies. His mom says it's lovely. His ex-wife says he looks like a sad ham, which is fucking rude, but fair.",
     'Then Doreen eats the only copy he kept, so Dale drags the tree back to the corner, stacks up the phone books, and sets the timer for ten seconds.']

SHOTS = [(i, n) for i, n in enumerate(['setup', 'trip', 'photobomb', 'hamster', 'blinks', 'camtalks', 'flamingo', 'poses', 'wind', 'smoke', 'neighbors', 'take400', 'milan', 'onemore', 'recliner', 'best', 'mail', 'again'])]

SFX = {"setup": [(0.1, "pageflip", 0.3), (0.62, "selftimer", 0.6)],
       "trip": [(0.05, "steps", 0.4), (0.33, "crash", 0.5), (0.4, "thud", 0.6), (0.55, "camera", 0.6)],
       "photobomb": [(0.5, "squeak", 0.4), (0.62, "camera", 0.5), (0.8, "rimshot", 0.35)],
       "hamster": [(0.4, "camera", 0.5), (0.6, "whispers", 0.0)],
       "blinks": [(0.12, "camera", 0.4), (0.3, "camera", 0.4), (0.5, "camera", 0.5), (0.62, "bulbpop", 0.9)],
       "camtalks": [(0.05, "boing", 0.35), (0.7, "gasp", 0.3)],
       "flamingo": [(0.35, "chimney", 0.9), (0.72, "tada", 0.3)],
       "poses": [(0.15, "camera", 0.4), (0.37, "camera", 0.4), (0.59, "camera", 0.4), (0.8, "trombone", 0.3)],
       "wind": [(0.1, "windmachine", 0.8), (0.65, "squeak", 0.5)],
       "smoke": [(0.05, "gurgle", 0.0), (0.42, "smokebeep", 0.7)],
       "neighbors": [(0.05, "snowsteps", 0.4), (0.6, "slowclap", 0.3)],
       "take400": [(0.05, "camera", 0.4), (0.45, "slide", 0.5)],
       "milan": [(0.05, "scratch", 0.35), (0.48, "flock", 0.0), (0.5, "chimney", 0.6)],
       "onemore": [(0.2, "ding", 0.0)],
       "recliner": [(0.25, "thud", 0.3), (0.55, "squeak", 0.3), (0.75, "beep", 0.25)],
       "best": [(0.1, "camera", 0.6), (0.5, "applause", 0.4)],
       "mail": [(0.08, "staple", 0.4), (0.25, "kiss", 0.3), (0.55, "whoosh", 0.0)],
       "again": [(0.08, "chomp", 0.6), (0.3, "dresserdrag", 0.5), (0.8, "selftimer", 0.4)]}
for _k in ("hamster", "smoke", "milan", "onemore", "mail"):
    SFX[_k] = [x for x in SFX[_k] if x[2] > 0]
SFX["hamster"].append((0.58, "sob", 0.0)) if False else None
SFX["smoke"].insert(0, (0.05, "whoosh", 0.3))
SFX["onemore"] = [(0.3, "ding", 0.25)]

PAPER = (0.97, 0.97, 0.95); INK = (0.08, 0.08, 0.1); GOLD = (0.95, 0.75, 0.15); RED = (0.85, 0.12, 0.1); BLUE = (0.2, 0.35, 0.8)
DGREEN = (0.1, 0.4, 0.18); SILVER = (0.8, 0.82, 0.88); HAM = (0.85, 0.6, 0.35); PINK = (0.97, 0.55, 0.65); PINK2 = (0.93, 0.42, 0.55)
BRICK = (0.6, 0.28, 0.2); SNOW = (0.92, 0.94, 0.98); CARPET = (0.55, 0.5, 0.42); WALL = (0.85, 0.82, 0.7); RECL = (0.45, 0.28, 0.15)
CAPRED = (0.86, 0.07, 0.05)


def build(name, N):
    import bpy
    from kit import (reset, person, cam_key, arms, walk, expr, talk, face, appear_at, hide_from, K, box, ball, mat,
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

    def fly(o, f0, f1, a, b, arc=1.0, spin=0):
        K(o, "location", f0, a, "LINEAR")
        mid = tuple((a[i] + b[i]) / 2 + (arc if i == 2 else 0) for i in range(3))
        K(o, "location", (f0 + f1) // 2, mid, "LINEAR"); K(o, "location", f1, b, "LINEAR")
        if spin:
            K(o, "rotation_euler", f0, (0, 0, 0), "LINEAR"); K(o, "rotation_euler", f1, (R(spin), 0, R(spin / 2)), "LINEAR")

    def bubble(label, loc, col=INK, w=2.4, h=0.9, ts=0.26, rot=0):
        return sign(label, loc, size=(w, 0.08, h), color=WHITE, tcol=col, tsize=ts, rot=(0, 0, R(rot)))

    # ---------------------------------------------------------------- characters / props
    def dale(loc=(0, 0, 0), rot=0):
        D = person("dale"); D["root"].location = loc; face(D, rot); return D

    def sit(P, loc, z=0.35):
        P["root"].location = (loc[0], loc[1], z)
        for lp in P["legs"]: lp.rotation_euler = (R(85), 0, 0)

    def tree(loc, s=1.0, bare=False):
        tr = empty("tree", None, loc); tr.scale = (s, s, s)
        cyl(0.2, 0.6, BROWN, (0, 0, 0.3), tr)
        body = empty("tbody", tr, (0, 0, 0))
        for i, (r, z) in enumerate(((1.4, 1.2), (1.1, 2.2), (0.75, 3.1))): cone(r, 0, 1.4, DGREEN, (0, 0, z), body, verts=10)
        cone(0.2, 0, 0.3, GOLD, (0, 0, 4.0), body, verts=5)
        orn = []
        if not bare:
            rnd = random.Random(4)
            for i in range(14):
                a = rnd.uniform(0, math.tau); z = rnd.uniform(0.9, 3.1); rr = 1.25 - (z - 0.9) * 0.4
                orn.append(ball((0.2, 0.2, 0.2), rnd.choice([RED, GOLD, BLUE, WHITE]), (rr * math.cos(a), rr * math.sin(a), z), body))
            for k in range(3):
                z = 1.0 + k * 0.9; rr = 1.3 - k * 0.35
                for j in range(8):
                    a = j * math.tau / 8 + k
                    orn.append(box((0.25, 0.05, 0.05), SILVER, (rr * math.cos(a), rr * math.sin(a), z + (j % 2) * 0.1), body, rot=(0, 0, a + 1.5)))
        return dict(root=tr, body=body, orn=orn)

    def lean(T, f0, f1, back=None, deg=-28):
        K(T["root"], "rotation_euler", f0, (0, 0, 0)); K(T["root"], "rotation_euler", f1, (0, R(deg), 0))
        if back: K(T["root"], "rotation_euler", back, (0, R(deg), 0)); K(T["root"], "rotation_euler", back + 6, (0, 0, 0))

    def books_cam(loc, rot=0, talkface=False):
        g = empty("bcam", None, loc); g.rotation_euler = (0, 0, R(rot))
        rnd = random.Random(2)
        for k in range(7): box((0.9 + rnd.uniform(-0.1, 0.1), 0.7, 0.16), rnd.choice([(0.95, 0.85, 0.2), (0.9, 0.9, 0.85), (0.3, 0.45, 0.7)]), (rnd.uniform(-0.05, 0.05), 0, 0.08 + k * 0.17), g, rot=(0, 0, R(rnd.uniform(-8, 8))))
        cm = empty("cambody", g, (0, 0, 1.45))
        box((0.75, 0.45, 0.5), INK, (0, 0, 0), cm); cyl(0.17, 0.3, (0.3, 0.3, 0.35), (0, -0.33, 0), cm, rot=(R(90), 0, 0), verts=12)
        cyl(0.12, 0.02, (0.4, 0.6, 0.9), (0, -0.49, 0), cm, rot=(R(90), 0, 0), verts=12)
        fl = box((0.2, 0.05, 0.1), WHITE, (0.22, -0.24, 0.2), cm)
        led = ball((0.05, 0.05, 0.05), RED, (-0.25, -0.24, 0.18), cm)
        out = dict(root=g, body=cm, flash=fl, led=led)
        if talkface:
            for x in (-0.12, 0.12): ball((0.1, 0.04, 0.1), WHITE, (x - 0.0, -0.25, 0.12 + 0.0), cm) if False else None
            eyes = [box((0.1, 0.04, 0.1), WHITE, (x, -0.24, 0.16), cm) for x in (-0.27, 0.27)]
            mo = box((0.26, 0.04, 0.04), WHITE, (0, -0.24, -0.18), cm); mo["_s"] = (0.26, 0.04, 0.04)
            out["mouth"] = mo
        return out

    def flash(f0, loc=(0, -2.0, 1.6)):
        fl = ball((6, 0.1, 6), (1.0, 1.0, 0.95), loc)
        K(fl, "scale", 1, (0, 0, 0), "CONSTANT"); K(fl, "scale", f0 - 1, (0, 0, 0), "CONSTANT")
        K(fl, "scale", f0, (6, 0.1, 6), "CONSTANT"); K(fl, "scale", f0 + 3, (0, 0, 0), "CONSTANT")

    def flashcam(f0):
        c_ = bpy.context.scene.camera
        fl = plane((30, 30), (1.0, 1.0, 0.97), (0, 0, -1.5), rot=(0, 0, 0), parent=c_)
        K(fl, "scale", 1, (0, 0, 0), "CONSTANT"); K(fl, "scale", f0 - 1, (0, 0, 0), "CONSTANT")
        K(fl, "scale", f0, (30, 30, 1), "CONSTANT"); K(fl, "scale", f0 + 3, (0, 0, 0), "CONSTANT")

    def hamster(loc, rot=0, s=1.0):
        g = empty("ham", None, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s, s, s)
        ball((0.6, 0.65, 0.5), HAM, (0, 0, 0.25), g, sub=2)
        ball((0.4, 0.3, 0.3), WHITE, (0, -0.2, 0.2), g)
        for x in (-0.18, 0.18): ball((0.14, 0.06, 0.14), (0.95, 0.7, 0.7), (x, -0.05, 0.5), g)
        for x in (-0.1, 0.1): ball((0.06, 0.04, 0.06), INK, (x, -0.29, 0.33), g)
        ball((0.05, 0.04, 0.04), (0.95, 0.5, 0.6), (0, -0.32, 0.25), g)
        return g

    def flamingo(loc, rot=0, s=1.0):
        g = empty("flam", None, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s, s, s)
        for x in (-0.12, 0.12): cyl(0.04, 1.4, PINK2, (x, 0, 0.7), g, verts=6)
        body = empty("fbody", g, (0, 0, 1.6))
        ball((0.7, 0.9, 0.6), PINK, (0, 0, 0), body, sub=2)
        tn = box((0.72, 0.92, 0.5), INK, (0, 0, 0.05), body)   # turtleneck
        nk = cyl(0.12, 0.6, INK, (0, -0.25, 0.45), body, verts=8)
        hd = empty("fhead", body, (0, -0.3, 1.0))
        ball((0.35, 0.4, 0.35), PINK, (0, 0, 0), hd, sub=2)
        cone(0.08, 0.02, 0.35, INK, (0, -0.32, -0.08), hd, rot=(R(115), 0, 0), verts=6)
        for x in (-0.11, 0.11): box((0.13, 0.04, 0.06), INK, (x, -0.17, 0.06), hd)   # sunglasses
        box((0.3, 0.04, 0.03), INK, (0, -0.17, 0.08), hd)
        wings = []
        for sx in (-1, 1):
            w = empty("fw", body, (sx * 0.33, 0, 0.1)); box((0.1, 0.6, 0.35), PINK2, (sx * 0.05, 0.05, 0), w); wings.append(w)
        return dict(root=g, body=body, tn=tn, nk=nk, head=hd, wings=wings)

    def flap(wings, f0, f1, rate=4, amt=45):
        for k, fr in enumerate(range(f0, f1, rate)):
            for i, w in enumerate(wings):
                sx = 1 if i else -1
                K(w, "rotation_euler", fr, (0, R(sx * (amt if k % 2 else -amt)), 0))

    def fireplace(loc):
        g = empty("fp", None, loc)
        box((2.6, 0.8, 2.0), BRICK, (0, 0, 1.0), g); box((1.4, 0.82, 1.1), INK, (0, -0.01, 0.6), g)
        box((3.0, 1.0, 0.2), (0.45, 0.3, 0.18), (0, -0.1, 2.05), g)
        box((1.4, 0.8, 6.0), BRICK, (0, 0.1, 5.0), g)
        for x in (-0.8, 0, 0.8): sock((x, -0.55, 1.7), RED, s=1.0, parent=g)
        return g

    def sock(loc, col=RED, s=1.0, parent=None, rot=(0, 0, 0)):
        g = empty("stock", parent, loc); g.scale = (s, s, s); g.rotation_euler = rot
        box((0.22, 0.1, 0.5), col, (0, 0, -0.2), g); box((0.22, 0.3, 0.15), col, (0, -0.1, -0.45), g); box((0.24, 0.12, 0.12), WHITE, (0, 0, 0.05), g)
        return g

    def wind_machine(loc, rot=0):
        g = empty("wm", None, loc); g.rotation_euler = (0, 0, R(rot))
        box((0.2, 0.2, 1.2), INK, (0, 0, 0.6), g)
        cyl(0.9, 0.4, (0.3, 0.3, 0.35), (0, 0, 1.6), g, rot=(R(90), 0, 0), verts=14)
        bl = empty("blades", g, (0, -0.22, 1.6))
        for a in (0, 120, 240): box((0.2, 0.04, 0.8), (0.7, 0.7, 0.75), (0, 0, 0.35), bl, rot=(0, R(a), 0)) if False else None
        for a in (0, 120, 240):
            arm = empty("bl", bl, (0, 0, 0)); arm.rotation_euler = (0, R(a), 0); box((0.2, 0.04, 0.75), (0.7, 0.7, 0.75), (0, 0, 0.38), arm)
        return dict(root=g, blades=bl)

    def detector(loc):
        g = empty("det", None, loc)
        cyl(0.35, 0.12, WHITE, (0, 0, 0), g, verts=14); led = ball((0.06, 0.06, 0.06), RED, (0.18, 0, -0.07), g)
        return dict(root=g, led=led)

    def smoke(f0, f1, center, n=14, seed=3):
        rnd = random.Random(seed)
        for i in range(n):
            o = ball((0.8, 0.8, 0.8), (0.88, 0.88, 0.9), center, sub=1)
            t0 = f0 + int((f1 - f0) * i / n)
            K(o, "scale", 1, (0, 0, 0), "CONSTANT"); K(o, "scale", t0 - 1, (0, 0, 0), "CONSTANT")
            K(o, "scale", t0, (0.3, 0.3, 0.3)); K(o, "scale", min(f1, t0 + 30), (2.2, 2.2, 1.8))
            K(o, "location", t0, center); K(o, "location", min(f1, t0 + 30), (center[0] + rnd.uniform(-3, 0.5), center[1] + rnd.uniform(0, 3), center[2] + rnd.uniform(0.5, 3)))

    def notes(f0, f1, loc, n=4):
        for k in range(n):
            o = text("BEEP!", 0.22, RED, loc, extrude=0.02)
            t0 = f0 + int((f1 - f0) * k / n)
            appear_at(o, t0); K(o, "location", t0, loc); K(o, "location", t0 + 18, (loc[0] + 0.6 * (k % 2 * 2 - 1), loc[1], loc[2] + 0.8)); hide_from(o, t0 + 19)

    def recliner(loc, rot=0):
        g = empty("recl", None, loc); g.rotation_euler = (0, 0, R(rot))
        box((1.5, 1.3, 0.7), RECL, (0, 0, 0.35), g); box((1.5, 0.4, 1.6), RECL, (0, 0.55, 1.0), g, rot=(R(-12), 0, 0))
        for x in (-0.7, 0.7): box((0.25, 1.3, 0.95), RECL, (x, 0, 0.6), g)
        return g

    def photo_card(loc, s=1.0, rot=(R(0), 0, 0), parent=None):
        g = empty("card", parent, loc); g.scale = (s, s, s); g.rotation_euler = rot
        box((1.0, 0.03, 0.75), WHITE, (0, 0, 0), g); box((0.86, 0.04, 0.55), (0.35, 0.25, 0.2), (0, 0, 0.04), g)
        ball((0.18, 0.03, 0.22), CAPRED, (-0.15, -0.03, 0.02), g); cone(0.14, 0, 0.35, DGREEN, (0.25, -0.03, 0.04), g, rot=(R(90), 0, 0), verts=6) if False else box((0.18, 0.03, 0.35), DGREEN, (0.25, -0.03, 0.05), g)
        text("MERRY XMAS", 0.08, GOLD, (0, -0.04, -0.2), g, extrude=0.005)
        return g

    def living(bg=(0.85, 0.82, 0.7), window_night=False):
        reset(bg)
        plane((40, 40), CARPET)
        box((30, 0.3, 8), WALL, (0, 6, 4)); box((0.3, 30, 8), WALL, (-8, 0, 4)); box((0.3, 30, 8), WALL, (8, 0, 4))
        box((3.0, 0.1, 2.0), (0.15, 0.2, 0.4) if window_night else (0.6, 0.8, 0.95), (4.5, 5.8, 3.2)); box((3.2, 0.12, 0.12), WHITE, (4.5, 5.75, 3.2))
        box((0.12, 0.12, 2.1), WHITE, (4.5, 5.75, 3.2))
        fireplace((-4.0, 5.4, 0))
        # kitchen doorway with a hanging bulb
        box((1.6, 0.2, 3.2), (0.95, 0.9, 0.75), (7.0, 5.9, 1.6))

    def neighbors_ext():
        reset((0.12, 0.15, 0.3))
        plane((80, 80), SNOW)
        h = empty("house", None, (0, 8, 0))
        box((14, 6, 6), (0.75, 0.6, 0.45), (0, 0, 3), h)
        for d in (-1, 1): box((7.8, 6.4, 0.3), (0.35, 0.15, 0.12), (d * 3.4, 0, 7.0), h, rot=(0, R(d * 30), 0))
        box((4.0, 0.1, 2.6), (1.0, 0.9, 0.55), (0, -3.02, 3.0), h); box((4.2, 0.12, 0.15), WHITE, (0, -3.05, 3.0), h); box((0.15, 0.12, 2.8), WHITE, (0, -3.05, 3.0), h)
        for x in range(-6, 7): ball((0.15, 0.15, 0.15), [RED, GOLD, (0.3, 0.8, 0.3), BLUE][x % 4], (x, -3.1, 5.9))
        rnd = random.Random(9)
        for k in range(40): ball((0.06, 0.06, 0.06), WHITE, (rnd.uniform(-10, 10), rnd.uniform(-4, 6), rnd.uniform(0.5, 9)))
        return h

    def neighbor(loc, rot=0, seed=0):
        rnd = random.Random(seed)
        P = person("nb%d" % seed, shirt=rnd.choice([(0.3, 0.5, 0.3), (0.6, 0.2, 0.3), (0.2, 0.3, 0.6), (0.7, 0.6, 0.2)]), pants=(0.25, 0.25, 0.3),
                   hat=None, belly=rnd.random() < 0.5, mustache=rnd.random() < 0.3, hair=rnd.choice([(0.3, 0.2, 0.1), (0.6, 0.6, 0.6), (0.9, 0.75, 0.3)]))
        cup = empty("cup", P["hands"][1], (0, -0.12, 0.05)); cyl(0.12, 0.25, WHITE, (0, 0, 0), cup, verts=8); cyl(0.1, 0.02, (0.4, 0.22, 0.1), (0, 0, 0.12), cup, verts=8)
        K(P["arms"][1], "rotation_euler", 1, (R(-70), 0, 0))
        P["root"].location = loc; face(P, rot); return P

    # ---------------------------------------------------------------- shots
    if name == "setup":
        living()
        T = tree((0, 3.6, 0))
        Cm = books_cam((0, -2.2, 0), 0)
        ot = box((1.2, 0.9, 0.55), (0.5, 0.25, 0.2), (0, 0.6, 0.28))
        D = dale((-0.9, -1.6, 0), 30)
        arms(D, f(0.6), r=(80, 0)); K(Cm["led"], "scale", f(0.65), (0.05, 0.05, 0.05), "CONSTANT")
        tm = text("10", 0.9, RED, (0.9, -2.2, 2.6), extrude=0.05); appear_at(tm, f(0.66))
        caps3("HIS OWN\nCHRISTMAS CARD", "A STACK OF\nPHONE BOOKS", "TEN-SECOND\nTIMER", (RED, (0.95, 0.85, 0.2), WHITE), cuts=(0.3, 0.6))
        cam_key(c, 1, (2.6, -5.6, 2.6), (0, 0.5, 1.6), lens=26); cam_key(c, N, (1.4, -4.6, 2.4), (-0.3, -1.6, 1.6), lens=30)

    elif name == "trip":
        living()
        T = tree((0, 3.6, 0))
        Cm = books_cam((0, -2.2, 0), 0)
        ot = box((1.2, 0.9, 0.55), (0.5, 0.25, 0.2), (0, 0.6, 0.28))
        D = dale((-0.3, -0.6, 0), 0)
        walk(D, 1, f(0.3), (-0.3, -0.6, 0), (0, 0.0, 0), step=4)
        K(D["root"], "rotation_euler", f(0.3), (0, 0, 0)); K(D["root"], "rotation_euler", f(0.4), (R(-88), 0, 0))
        K(D["root"], "location", f(0.3), (0, 0.0, 0)); K(D["root"], "location", f(0.4), (0, 1.6, 0.4))
        expr(D, f(0.32), eyes="wide", mouth="huge")
        flashcam(f(0.55))
        t1 = text("TAKE 1", 0.5, WHITE, (-1.6, 1.0, 3.2), extrude=0.04); appear_at(t1, f(0.6))
        caps3("RUNS", "EATS SHIT\nBY THE TREE", "TAKE ONE", (WHITE, RED, GOLD), cuts=(0.2, 0.55))
        cam_key(c, 1, (1.3, -3.4, 2.7), (0, 1.4, 0.9), lens=26); cam_key(c, N, (1.2, -3.2, 2.6), (0, 1.6, 0.7), lens=26)

    elif name == "photobomb":
        living()
        T = tree((0.8, 3.6, 0))
        D = dale((-0.6, 2.4, 0), 0)
        arms(D, f(0.1), l=(20, 40), r=(20, 40))
        lean(T, f(0.5), f(0.6), deg=-35)
        flashcam(f(0.62))
        t1 = text("TAKE 2", 0.5, WHITE, (-1.6, 1.4, 3.6), extrude=0.04); appear_at(t1, f(0.65))
        caps3("TAKE TWO", "THE TREE\nPHOTOBOMBS HIM", "ATTENTION-\nSTARVED BITCH", (GOLD, DGREEN if False else (0.3, 0.8, 0.3), RED), cuts=(0.2, 0.62))
        cam_key(c, 1, (0.0, -3.4, 1.9), (0, 2.6, 1.8), lens=28); cam_key(c, N, (0.0, -3.0, 1.9), (0, 2.6, 1.9), lens=28)

    elif name == "hamster":
        living()
        T = tree((1.4, 3.6, 0))
        D = dale((-0.6, 2.4, 0), 0)
        arms(D, f(0.1), l=(20, 40), r=(20, 40))
        tb = box((1.0, 0.7, 1.0), (0.45, 0.3, 0.18), (0.9, 1.6, 0.5))
        Hm = hamster((0.9, 1.6, 1.0), 180, s=0.9)
        an = bubble("STILL PISSED ABOUT\nTHANKSGIVING", (1.8, 1.0, 2.6), col=RED, w=3.0, h=0.8, ts=0.24); appear_at(an, f(0.55))
        flashcam(f(0.4))
        t1 = text("TAKE 3", 0.5, WHITE, (-1.6, 1.4, 3.6), extrude=0.04); appear_at(t1, f(0.42))
        caps3("TAKE THREE", "DOREEN TURNED\nHER BACK", "STILL PISSED ABOUT\nTHANKSGIVING", (GOLD, HAM, RED), cuts=(0.25, 0.55))
        cam_key(c, 1, (0.6, -3.0, 1.9), (0.5, 2.0, 1.5), lens=26); cam_key(c, N, (0.8, -2.2, 1.7), (0.7, 1.8, 1.3), lens=28)

    elif name == "blinks":
        living()
        T = tree((1.2, 3.6, 0))
        D = dale((0, 2.4, 0), 0)
        bulb = empty("bulb", None, (7.0, 5.4, 3.6)); cyl(0.02, 0.8, INK, (0, 0, 0.4), bulb, verts=4); bb = ball((0.3, 0.3, 0.35), (1.0, 0.95, 0.6), (0, 0, 0), bulb)
        for k, fr in enumerate((f(0.12), f(0.3), f(0.5))):
            expr(D, fr - 2, eyes="normal"); expr(D, fr, eyes="closed"); expr(D, fr + (5 if k < 2 else 14), eyes="normal")
            flashcam(fr)
            t = text("TAKE %d" % (4 + k), 0.5, WHITE, (-1.6, 1.4, 3.6), extrude=0.04); appear_at(t, fr + 1)
            if k < 2: hide_from(t, fr + 18)
        hide_from(bb, f(0.62)); sparks(f(0.62), f(0.75), (7.0, 5.4, 3.6), n=18, seed=2, color=(1.0, 0.95, 0.6))
        pp = text("*POP*", 0.5, GOLD, (6.0, 5.0, 4.4), extrude=0.04); appear_at(pp, f(0.63))
        caps3("TAKE FOUR,\nHE BLINKS", "TAKE SIX", "FOR FUCK'S\nSAKE", (GOLD, GOLD, RED), cuts=(0.3, 0.5))
        cam_key(c, 1, (0.0, -1.0, 2.2), (0, 2.4, 2.1), lens=32); cam_key(c, f(0.56), (0.0, -0.6, 2.2), (0, 2.4, 2.1), lens=34)
        cam_key(c, f(0.57), (3.6, 0.6, 3.0), (7.0, 5.4, 3.4), lens=28, kind="CONSTANT"); cam_key(c, N, (4.0, 1.4, 3.0), (7.0, 5.4, 3.4), lens=30)

    elif name == "camtalks":
        living()
        T = tree((0, 3.6, 0))
        Cm = books_cam((0, -1.0, 0), 180, talkface=True)
        D = dale((0, 2.2, 0), 0)
        mouth_go(Cm["mouth"], f(0.15), f(0.95), rate=4, amt=4.0)
        b1 = bubble("\"I'VE SHOT A\nGODDAMN ECLIPSE\"", (0, -1.6, 2.5), w=3.0, h=0.9, ts=0.26, rot=180); appear_at(b1, f(0.3)); hide_from(b1, f(0.68))
        b2 = bubble("\"NEVER SEEN A\nFACE LIKE YOURS\"", (0, -1.6, 2.5), col=RED, w=3.0, h=0.9, ts=0.26, rot=180); appear_at(b2, f(0.7))
        caps3("THE CAMERA\nSTARTS TALKING", "SHOT A GODDAMN\nECLIPSE", "A FACE LIKE\nYOURS", (WHITE, GOLD, RED), cuts=(0.25, 0.65))
        cam_key(c, 1, (0.8, 2.0, 2.1), (0, -1.0, 1.9), lens=28); cam_key(c, N, (0.6, 1.4, 2.0), (0, -1.0, 1.9), lens=30)

    elif name == "flamingo":
        living()
        T = tree((2.4, 3.6, 0))
        Fl = flamingo((-4.0, 4.6, 9.0), 0, s=0.9)
        K(Fl["root"], "location", f(0.4), (-4.0, 4.8, 9.0)); K(Fl["root"], "location", f(0.55), (-4.0, 4.8, 0.0))
        K(Fl["root"], "location", f(0.65), (-4.0, 3.2, 0.0)); K(Fl["root"], "location", f(0.75), (-3.0, 2.0, 0.0))
        soot = []
        sparks(f(0.55), f(0.7), (-4.0, 4.6, 0.6), n=18, seed=4, color=(0.15, 0.15, 0.15))
        ml = sign("MILAN", (-1.6, 3.0, 3.6), size=(1.6, 0.06, 0.5), color=WHITE, tcol=INK, tsize=0.32); appear_at(ml, f(0.7))
        D = dale((1.2, 1.0, 0), -60)
        caps3("CALLS IN\nA PRO", "A FLAMINGO\nFROM MILAN", "LIKE A\nDRAMATIC ASSHOLE", (WHITE, PINK, RED), cuts=(0.22, 0.55))
        cam_key(c, 1, (-1.0, -4.0, 3.6), (-4.0, 5.0, 4.0), lens=26); cam_key(c, f(0.55), (-1.6, -3.0, 2.2), (-4.0, 4.8, 1.2), lens=28)
        cam_key(c, N, (-2.2, -1.0, 1.8), (-3.2, 2.4, 1.4), lens=30)

    elif name == "poses":
        living()
        T = tree((1.6, 3.6, 0))
        D = dale((0.2, 2.6, 0), 0)
        Fl = flamingo((-0.9, 1.5, 0), -20, s=0.85)
        flap(Fl["wings"], f(0.05), f(0.9), rate=6, amt=30)
        lines_ = ["SAD TRUCKER", "SEXY TRUCKER", "TAX BILL\nTRUCKER"]
        for k, ln in enumerate(lines_):
            b = bubble("GIVE ME\n" + ln, (-0.7, 1.0, 2.9), col=PINK2, w=2.2, h=0.9, ts=0.24)
            appear_at(b, f(0.05 + k * 0.22))
            if k < 2: hide_from(b, f(0.05 + (k + 1) * 0.22))
            flashcam(f(0.15 + k * 0.22))
        same = text("SAME FACE", 0.45, RED, (0.8, 2.0, 3.6), extrude=0.04); appear_at(same, f(0.75))
        caps3("SAD TRUCKER", "SEXY TRUCKER", "SAME FACE EVERY\nDAMN TIME", (WHITE, PINK, RED), cuts=(0.25, 0.5))
        cam_key(c, 1, (-0.6, -4.2, 2.3), (-0.3, 1.8, 1.9), lens=24); cam_key(c, f(0.6), (-0.4, -3.6, 2.3), (-0.2, 2.0, 1.9), lens=24)
        cam_key(c, N, (0.2, -0.4, 2.2), (0.2, 2.6, 2.0), lens=32)

    elif name == "wind":
        living()
        T = tree((0, 3.6, 0))
        Wm = wind_machine((-1.4, 0.4, 0), -50)
        for fr in range(1, N, 2): K(Wm["blades"], "rotation_euler", fr, (0, R(fr * 47), 0), "LINEAR")
        rnd = random.Random(3)
        for k, o in enumerate(T["orn"]):
            t0 = f(0.2) + k
            p0 = o.matrix_world.translation.copy()
            o.parent = None; o.location = p0
            K(o, "location", t0, tuple(p0), "LINEAR"); K(o, "location", t0 + 22, (p0.x + rnd.uniform(5, 9), p0.y + rnd.uniform(-2, 2), p0.z + rnd.uniform(-1, 2)), "LINEAR")
            K(o, "rotation_euler", t0 + 22, (rnd.uniform(0, 9), rnd.uniform(0, 9), 0), "LINEAR")
        Hm = hamster((-1.0, 1.0, 1.0), 0, s=0.9)
        K(Hm, "location", f(0.6), (-1.0, 1.0, 1.0)); K(Hm, "location", f(0.85), (6.0, 2.0, 2.5))
        K(Hm, "rotation_euler", f(0.6), (0, 0, 0)); K(Hm, "rotation_euler", f(0.85), (R(720), 0, 0))
        sw = text("#@!%&!", 0.4, RED, (2.0, 1.0, 3.2), extrude=0.03); appear_at(sw, f(0.65))
        shk(f(0.15), f(0.9), amp=0.04)
        caps3("A WIND\nMACHINE", "THE ORNAMENTS\nFLY OFF", "EVERY SWEAR A\nHAMSTER KNOWS", (WHITE, GOLD, RED), cuts=(0.2, 0.55))
        cam_key(c, 1, (0.0, -6.0, 2.6), (0.0, 2.0, 1.8), lens=24); cam_key(c, N, (1.6, -6.4, 2.6), (1.6, 2.0, 1.8), lens=24)

    elif name == "smoke":
        living()
        T = tree((0, 3.6, 0), bare=True)
        sm_ = box((0.8, 0.6, 0.6), INK, (-2.6, 0.6, 0.3))
        smoke(f(0.05), N, (-2.6, 0.6, 0.9), n=16)
        Dt = detector((0, 5.75, 4.6)); Dt["root"].rotation_euler = (R(90), 0, 0)
        for fr in range(f(0.45), N, 6):
            K(Dt["led"], "scale", fr, (0.1, 0.1, 0.1), "CONSTANT"); K(Dt["led"], "scale", fr + 3, (0.04, 0.04, 0.04), "CONSTANT")
        notes(f(0.45), N, (0.8, 5.4, 4.4), n=5)
        D = dale((1.4, 1.0, 0), -20)
        bp = text("BEEP", 0.4, RED, (-1.0, 5.4, 4.6), extrude=0.03); appear_at(bp, f(0.45))
        caps3("A SMOKE\nMACHINE", "BEEPING\nON THE BEAT", "THE NEEDY\nPLASTIC SHIT", (WHITE, RED, GOLD), cuts=(0.25, 0.55))
        cam_key(c, 1, (0.0, -5.0, 2.4), (0, 2.0, 2.2), lens=24); cam_key(c, f(0.42), (0.0, -4.6, 2.6), (0, 3.0, 3.0), lens=24)
        cam_key(c, N, (0.0, -2.0, 3.6), (0, 5.0, 4.4), lens=28)

    elif name == "neighbors":
        h = neighbors_ext()
        nbs = [neighbor((-5.0 + k * 1.4, 0.0 - (k % 2) * 0.6, 0), 180, seed=k) for k in range(8)]
        D = dale((0, 5.2, 1.0), 0)  # Dale visible through the window
        for P_ in nbs[:4]: talk(P_, f(0.2), f(0.6), rate=6)
        caps3("THE NEIGHBORS\nLINE UP", "COCOA ON\nTHE LAWN", "LIKE THE\nGODDAMN NATIVITY", (WHITE, (0.6, 0.4, 0.2), GOLD), cuts=(0.3, 0.6))
        cam_key(c, 1, (0.0, -9.0, 3.0), (0, 4.0, 2.4), lens=24); cam_key(c, N, (-1.0, -6.0, 2.4), (0, 4.0, 2.6), lens=26)

    elif name == "take400":
        living()
        T = tree((1.4, 3.6, 0))
        D = dale((0, 2.4, 0), 0)
        mus = D["neck"].children
        mus = [o for o in D["neck"].children if tuple(round(v, 2) for v in o.location) == (0.0, -0.42, 0.2)]
        for o in mus: K(o, "location", f(0.4), (0.0, -0.42, 0.2)); K(o, "location", f(0.7), (0.0, -0.42, -0.12))
        expr(D, f(0.1), eyes="closed"); expr(D, f(0.3), eyes="normal")
        t4 = text("TAKE 400", 0.35, RED, (0, 1.8, 2.95), extrude=0.04); appear_at(t4, f(0.05))
        caps3("TAKE FOUR\nHUNDRED", "THE MUSTACHE\nGIVES UP", "SLIDES DOWN\nTO HIS CHIN", (RED, BROWN if False else GOLD, WHITE), cuts=(0.3, 0.55))
        cam_key(c, 1, (0.0, -1.6, 2.3), (0, 2.4, 2.2), lens=30); cam_key(c, N, (0.0, 0.6, 2.4), (0, 2.4, 2.3), lens=36)

    elif name == "milan":
        living()
        T = tree((2.4, 3.6, 0))
        Fl = flamingo((-2.6, 2.0, 0), 20, s=0.9)
        b = bubble("\"A FACE FOR\nRADIO!\"", (-2.0, 1.2, 4.0), col=RED, w=2.6, h=0.9, ts=0.3); appear_at(b, f(0.05)); hide_from(b, f(0.45))
        flap(Fl["wings"], f(0.45), N, rate=3, amt=55)
        hide_from(Fl["tn"], f(0.5)); hide_from(Fl["nk"], f(0.5))
        tn = box((0.7, 0.9, 0.4), INK, (-2.6, 2.0, 0.2)); appear_at(tn, f(0.5), pop=False)
        K(Fl["root"], "location", f(0.5), (-2.6, 2.0, 0)); K(Fl["root"], "location", f(0.62), (-4.0, 4.8, 0.2)); K(Fl["root"], "location", f(0.8), (-4.0, 4.8, 9.0))
        D = dale((1.0, 1.0, 0), -40)
        caps3("A FACE\nFOR RADIO", "BACK TO MILAN", "BARE-ASS NAKED\nAND FURIOUS", (RED, WHITE, PINK), cuts=(0.4, 0.6))
        cam_key(c, 1, (0.4, -3.2, 2.6), (-2.2, 2.0, 2.4), lens=28); cam_key(c, f(0.55), (0.4, -3.2, 2.6), (-2.6, 2.6, 2.2), lens=28)
        cam_key(c, N, (-0.6, -3.0, 2.4), (-3.4, 2.6, 1.0), lens=28)

    elif name == "onemore":
        living(bg=(0.6, 0.58, 0.5))
        T = tree((0, 3.6, 0))
        Cm = books_cam((0, -1.0, 0), 180, talkface=True)
        D = dale((0, 2.0, 0), 0)
        mouth_go(Cm["mouth"], f(0.3), f(0.85), rate=6, amt=2.0)
        b = bubble("\"one more, big guy.\nfor me.\"", (0, -1.6, 2.5), w=3.0, h=0.9, ts=0.24, rot=180); appear_at(b, f(0.35))
        caps3("JUST DALE AND\nTHE CAMERA", "REAL QUIET", "\"ONE MORE,\nBIG GUY\"", (WHITE, WHITE, GOLD), cuts=(0.3, 0.5))
        cam_key(c, 1, (2.4, -3.6, 2.4), (0, 0.5, 1.6), lens=26); cam_key(c, f(0.3), (1.6, 2.4, 2.2), (0, -1.0, 1.8), lens=28); cam_key(c, N, (0.6, 1.4, 2.0), (0, -1.0, 1.9), lens=30)

    elif name == "recliner":
        living(bg=(0.6, 0.58, 0.5))
        T = tree((1.6, 3.6, 0))
        rc = recliner((0, 2.6, 0), 0)
        D = dale((0, 2.6, 0), 0)
        walk(D, 1, f(0.2), (-1.4, 1.4, 0), (0, 2.4, 0), step=6)
        K(D["root"], "location", f(0.22), (0, 2.4, 0)); K(D["root"], "location", f(0.3), (0, 2.5, 0.35))
        for lp in D["legs"]: K(lp, "rotation_euler", f(0.22), (0, 0, 0)); K(lp, "rotation_euler", f(0.3), (R(85), 0, 0))
        Hm = hamster((-0.6, 1.4, 0), 0, s=0.6)
        K(Hm, "location", f(0.35), (-0.6, 1.4, 0)); K(Hm, "location", f(0.5), (0, 1.65, 1.55))
        lean(T, f(0.55), f(0.65), deg=-22)
        Dt = detector((0, 1.0, 7.9)); K(Dt["led"], "scale", f(0.75), (0.1, 0.1, 0.1), "CONSTANT"); K(Dt["led"], "scale", f(0.8), (0.06, 0.06, 0.06), "CONSTANT")
        bp = text("beep", 0.25, RED, (-0.6, 1.0, 4.0), extrude=0.02); appear_at(bp, f(0.75))
        caps3("DALE DOESN'T\nRUN", "DOREEN ON\nHIS BELLY", "THE TREE\nLEANS IN", (WHITE, HAM, (0.3, 0.8, 0.3)), cuts=(0.25, 0.5))
        cam_key(c, 1, (0.0, -3.4, 2.2), (0, 2.2, 1.5), lens=28); cam_key(c, N, (0.0, -2.6, 2.1), (0, 2.2, 1.6), lens=30)

    elif name == "best":
        living(bg=(0.6, 0.58, 0.5))
        T = tree((1.6, 3.6, 0)); T["root"].rotation_euler = (0, R(-22), 0)
        rc = recliner((0, 2.6, 0), 0)
        D = dale((0, 2.5, 0.35), 0)
        for lp in D["legs"]: lp.rotation_euler = (R(85), 0, 0)
        Hm = hamster((0, 1.65, 1.55), 0, s=0.6)
        expr(D, f(0.12), eyes="closed")
        flashcam(f(0.1))
        fr_ = empty("frame", None, (0, 1.2, 2.0))
        for (sx, sz, x, z) in ((3.4, 0.15, 0, 1.3), (3.4, 0.15, 0, -1.3), (0.15, 2.6, -1.7, 0), (0.15, 2.6, 1.7, 0)): box((sx, 0.1, sz), GOLD, (x, 0, z), fr_)
        appear_at(fr_, f(0.45))
        bp = text("BEST PICTURE\nEVER TAKEN", 0.32, GOLD, (0, 1.0, 3.8), extrude=0.03); appear_at(bp, f(0.55))
        caps3("FLASH.", "EVERYBODY'S\nEYES ARE CLOSED", "BEST GODDAMN\nPICTURE EVER", (WHITE, WHITE, GOLD), cuts=(0.15, 0.5))
        cam_key(c, 1, (0.0, -3.0, 2.0), (0, 2.2, 1.7), lens=28); cam_key(c, N, (0.0, -3.6, 2.1), (0, 2.2, 1.8), lens=28)

    elif name == "mail":
        living()
        st = empty("stack", None, (0, 0.6, 0))
        box((1.6, 1.0, 0.9), (0.45, 0.3, 0.18), (0, 0, 0.45), st)
        for k in range(20): photo_card((0, 0, 0.95 + k * 0.035), s=1.0, rot=(R(90), 0, R(k * 7)), parent=st)
        h100 = text("x100", 0.5, GOLD, (-1.0, 0.2, 1.6), extrude=0.04); appear_at(h100, f(0.08))
        mom = bubble("MOM:\n\"LOVELY\"", (-0.55, 0.0, 3.1), col=(0.3, 0.6, 0.3), w=2.0, h=0.9, ts=0.26); appear_at(mom, f(0.25))
        ex = bubble("EX-WIFE:\n\"A SAD HAM\"", (0.55, -0.3, 2.2), col=RED, w=2.2, h=0.9, ts=0.26); appear_at(ex, f(0.5))
        hm = empty("hamslab", None, (1.1, -0.6, 1.4)); ball((0.8, 0.5, 0.5), (0.95, 0.6, 0.6), (0, 0, 0), hm); cyl(0.06, 0.5, WHITE, (0.45, 0, 0), hm, rot=(0, R(90), 0), verts=6)
        appear_at(hm, f(0.55))
        caps3("A HUNDRED\nCOPIES", "MOM SAYS\nIT'S LOVELY", "FUCKING RUDE,\nBUT FAIR", (GOLD, (0.4, 0.8, 0.4), RED), cuts=(0.2, 0.48))
        cam_key(c, 1, (0.0, -4.0, 2.4), (0, 0.4, 1.8), lens=28); cam_key(c, N, (0.0, -4.6, 2.6), (0, 0.4, 2.0), lens=26)

    elif name == "again":
        living()
        T = tree((-1.6, 1.0, 0))
        K(T["root"], "location", f(0.25), (-1.6, 1.0, 0)); K(T["root"], "location", f(0.5), (0, 3.6, 0))
        Hm = hamster((1.8, -0.4, 0), 200, s=0.7)
        cd = photo_card((1.8, -0.75, 0.2), s=0.6, rot=(R(70), 0, R(20)))
        K(cd, "scale", 1, (0.6, 0.6, 0.6)); K(cd, "scale", f(0.2), (0.0, 0.0, 0.0))
        D = dale((-2.4, 1.4, 0), 60)
        walk(D, f(0.25), f(0.5), (-2.4, 1.4, 0), (-0.8, 3.0, 0), step=6)
        arms(D, f(0.25), l=(60, 10), r=(60, -10))
        bks = books_cam((0.0, -2.2, 0), 0)
        K(bks["root"], "scale", 1, (1, 1, 0.0)); K(bks["root"], "scale", f(0.55), (1, 1, 0.0)); K(bks["root"], "scale", f(0.7), (1, 1, 1))
        tm = text("10", 0.9, RED, (0.9, -2.2, 2.6), extrude=0.05); appear_at(tm, f(0.85))
        chomp = text("*CHOMP*", 0.4, HAM, (1.8, -0.6, 1.2), extrude=0.03); appear_at(chomp, f(0.08)); hide_from(chomp, f(0.3))
        caps3("DOREEN EATS\nTHE ONLY COPY", "DRAGS THE\nTREE BACK", "TEN SECONDS", (HAM, (0.3, 0.8, 0.3), RED), cuts=(0.25, 0.55))
        cam_key(c, 1, (2.6, -2.4, 1.2), (1.8, -0.4, 0.4), lens=30); cam_key(c, f(0.22), (2.4, -3.6, 2.0), (1.2, 0.0, 0.8), lens=28)
        cam_key(c, f(0.24), (2.6, -5.6, 2.6), (0, 0.5, 1.6), lens=26, kind="CONSTANT"); cam_key(c, N, (1.8, -4.8, 2.4), (0, -1.0, 1.6), lens=28)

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
