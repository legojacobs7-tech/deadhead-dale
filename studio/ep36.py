"""Episode 36: White Elephant."""
import sys, random, math
sys.path.insert(0, "/home/claude/deadhead-dale/studio")

S = ["It's the trucking company Christmas party in Green Bay, and it's time for the goddamn white elephant.",
     "Twenty-dollar limit, three steals per gift, and dispatch takes it way too fucking seriously.",
     "Gary opens a singing fish on a plaque, and it sings a whole song about what a cheap bastard Gary is.",
     "Dale unwraps a fruitcake. It's breathing. Heavy.",
     "Linda from billing steals it in two seconds and cradles it like a baby, the crazy-ass psycho.",
     "Dale gets stuck with a candle that smells exactly like Gary's left boot, and the candle knows it, the stinky waxy shit.",
     "Then the last gift gets opened: a heated toilet seat. The whole room goes dead quiet.",
     "It gets stolen once. Twice. On the third steal, a dispatcher tackles a forklift driver, and holy shit, it's war.",
     "They dig trenches between the buffet tables. The cheese ball is a land mine. Nobody's safe, not even the damn intern.",
     "Dale spends the night in a foxhole behind the punch bowl with Gary's singing fish, who sings to keep his spirits up, the brave little bastard.",
     "At midnight, somebody on the other side starts singing Silent Night, and both sides climb out and split the cheese ball like civilized assholes.",
     "But the heated toilet seat is sick of being fought over.",
     "It unplugs itself and walks right out into the snow.",
     "Dale finds it in the parking lot, steaming in the dark, warm as hell.",
     "It says, every year it's the same shit. Nobody wants me for me.",
     "Dale sits down on it.",
     "It's the warmest, most beautiful moment of his whole goddamn life.",
     "Back inside, Gary goes home with the fruitcake, the fish, the candle, and Dale's truck keys, the sticky-fingered dickweed.",
     "So next December, Dale shows up an hour early, with a heated toilet seat under his arm and a plan."]

SHOTS = [(0, "party"), (1, "rules"), (2, "fish"), (3, "fruitcake"), (4, "linda"), (5, "candle"), (6, "seat"), (7, "steal"),
         (8, "trenches"), (9, "foxhole"), (10, "truce"), (11, "walkout"), (13, "parking"), (14, "nobody"), (15, "sit"),
         (17, "gary"), (18, "plan")]

SFX = {"party": [(0.03, "party", 0.4), (0.7, "ding", 0.3)],
       "rules": [(0.12, "gavel", 0.5), (0.7, "alarm", 0.35)],
       "fish": [(0.05, "blanketrip", 0.4), (0.22, "singingfish", 0.7), (0.85, "rimshot", 0.35)],
       "fruitcake": [(0.05, "blanketrip", 0.5), (0.35, "breathing", 0.9)],
       "linda": [(0.12, "whoosh", 0.4), (0.5, "kiss", 0.4), (0.8, "gasp", 0.3)],
       "candle": [(0.1, "squeak", 0.3), (0.55, "burp", 0.4), (0.86, "trombone", 0.3)],
       "seat": [(0.08, "blanketrip", 0.4), (0.25, "tada", 0.4), (0.65, "gasp", 0.4)],
       "steal": [(0.06, "whoosh", 0.4), (0.25, "whoosh", 0.4), (0.62, "tackle", 0.9), (0.9, "siren", 0.4)],
       "trenches": [(0.05, "steps", 0.4), (0.42, "cheeseboom", 0.9), (0.85, "scratch", 0.35)],
       "foxhole": [(0.05, "snore", 0.25), (0.3, "singingfish", 0.6)],
       "truce": [(0.03, "ring", 0.35), (0.3, "organ", 0.4), (0.8, "chomp", 0.5)],
       "walkout": [(0.45, "pop", 0.5), (0.62, "exitdoor", 0.5), (0.78, "snowsteps", 0.6)],
       "parking": [(0.05, "snowsteps", 0.6), (0.5, "ding", 0.3)],
       "nobody": [(0.15, "sob", 0.3), (0.8, "sob", 0.4)],
       "sit": [(0.08, "squeak", 0.5), (0.3, "kiss", 0.3), (0.55, "applause", 0.3)],
       "gary": [(0.05, "steps", 0.4), (0.45, "singingfish", 0.4), (0.8, "slam", 0.5)],
       "plan": [(0.05, "snowsteps", 0.4), (0.5, "slam", 0.5), (0.85, "cha", 0.4)]}

RED = (0.85, 0.12, 0.1); GREEN = (0.1, 0.45, 0.2); GOLD = (0.95, 0.75, 0.15); PINE = (0.1, 0.4, 0.15); TRUNK = (0.4, 0.25, 0.1)
CARPET = (0.62, 0.2, 0.18); WALL = (0.96, 0.93, 0.83); CLOTH = (0.95, 0.95, 0.92); GARYSH = (0.25, 0.45, 0.25); PURPLE = (0.5, 0.25, 0.6)
SEATC = (0.97, 0.95, 0.9); DIRT = (0.45, 0.32, 0.18); CHEESE = (0.98, 0.65, 0.15); NUT = (0.55, 0.35, 0.15); CAKE = (0.42, 0.22, 0.1)
FISHC = (0.45, 0.55, 0.35); WOOD = (0.55, 0.35, 0.18); SNOW = (0.93, 0.95, 0.98); NIGHT = (0.05, 0.06, 0.14); STINK = (0.45, 0.75, 0.2)
ORANGE = (0.98, 0.5, 0.05); STEAM = (0.92, 0.92, 0.95); BLUE = (0.2, 0.35, 0.75); PUNCH = (0.9, 0.15, 0.3); PINK = (1.0, 0.55, 0.7)


def build(name, N):
    import bpy
    from kit import (reset, person, cam_key, arms, walk, expr, talk, face, appear_at, hide_from, K, box, ball, mat,
                     cyl, cone, plane, text, empty, R, WHITE, BLACK, SKIN, BOOT, BROWN, MOUTH, sign, confetti, sparks,
                     semi, trucker, cry, _finish)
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

    def torus(Rm, r, col, loc=(0, 0, 0), parent=None, rot=(0, 0, 0), scale=(1, 1, 1)):
        bpy.ops.mesh.primitive_torus_add(major_radius=Rm, minor_radius=r, major_segments=18, minor_segments=6)
        return _finish(bpy.context.active_object, parent, loc, col, rot, scale)

    # ---------------------------------------------------------------- characters / props
    def dale(loc=(0, 0, 0), rot=0):
        D = person("dale"); D["root"].location = loc; face(D, rot); return D

    def gary(loc, rot=0):
        G = person("gary", shirt=GARYSH, pants=(0.4, 0.35, 0.3), hat=None, belly=False, mustache=False, hair=(0.6, 0.6, 0.6))
        box((0.5, 0.05, 0.08), BLACK, (0, -0.42, 0.42), G["neck"])
        santa(G["neck"])
        G["root"].location = loc; face(G, rot); return G

    def santa(neck):
        h = empty("santa", neck, (0, 0, 0.7))
        cone(0.45, 0.05, 0.8, RED, (0, 0.05, 0.35), h, rot=(R(-15), 0, 0)); cyl(0.46, 0.14, WHITE, (0, 0, 0.02), h, verts=12)
        ball((0.18, 0.18, 0.18), WHITE, (0, 0.25, 0.72), h)
        return h

    def linda(loc, rot=0):
        P = person("linda", shirt=PURPLE, pants=(0.2, 0.2, 0.25), hat=None, belly=False, mustache=False, hair=(0.75, 0.25, 0.08))
        ball((1.05, 1.0, 0.7), (0.75, 0.25, 0.08), (0, 0.1, 0.65), P["neck"], sub=2)
        for x in (-0.15, 0.15): box((0.2, 0.03, 0.14), RED, (x, -0.42, 0.4), P["neck"])
        box((0.3, 0.05, 0.25), GREEN, (0, -0.36, 0.55), P["torso"])  # sweater tree
        P["root"].location = loc; face(P, rot); return P

    def dispatcher(loc, rot=0):
        P = person("disp", shirt=BLUE, pants=(0.15, 0.15, 0.2), hat=None, belly=True, mustache=True, hair=(0.2, 0.15, 0.1))
        torus(0.47, 0.04, BLACK, (0, 0.02, 0.45), P["neck"], rot=(0, R(90), 0))
        box((0.06, 0.25, 0.06), BLACK, (0.35, -0.3, 0.15), P["neck"], rot=(0, 0, R(-30)))
        ball((0.1, 0.1, 0.1), BLACK, (0.3, -0.45, 0.1), P["neck"])
        P["root"].location = loc; face(P, rot); return P

    def forklift_guy(loc, rot=0):
        P = person("fork", shirt=(0.45, 0.45, 0.5), pants=(0.25, 0.25, 0.3), hat="hardhat", belly=True, mustache=False)
        box((0.95, 0.62, 0.5), ORANGE, (0, -0.02, 0.5), P["torso"])
        P["root"].location = loc; face(P, rot); return P

    def intern(loc, rot=0):
        P = person("intern", shirt=WHITE, pants=(0.1, 0.1, 0.12), hat=None, belly=False, mustache=False, hair=(0.85, 0.7, 0.3), tie=RED)
        santa(P["neck"]); P["root"].location = loc; face(P, rot); return P

    def tree(loc, s=1.0):
        g = empty("tree", None, loc); g.scale = (s, s, s)
        cyl(0.25, 0.8, TRUNK, (0, 0, 0.4), g); cone(1.5, 0, 2.2, PINE, (0, 0, 1.8), g); cone(1.15, 0, 1.8, PINE, (0, 0, 2.8), g)
        cone(0.75, 0, 1.4, PINE, (0, 0, 3.7), g); cone(0.25, 0.0, 0.4, GOLD, (0, 0, 4.55), g, verts=5)
        rnd = random.Random(int(loc[0] * 10) + 3)
        for k in range(16):
            a = rnd.uniform(0, 6.28); z = rnd.uniform(1.0, 3.9); rr = 1.35 * (1 - (z - 0.8) / 3.8) + 0.1
            ball((0.18, 0.18, 0.18), rnd.choice([RED, GOLD, BLUE, WHITE]), (math.cos(a) * rr, math.sin(a) * rr, z), g)
        for x in (-0.6, 0.5): box((0.6, 0.6, 0.5), rnd.choice([RED, BLUE, GOLD]), (x, -1.1, 0.25), g)
        return g

    def ctable(loc, w=3.0, d=1.2, cloth=CLOTH):
        g = empty("ctable", None, loc)
        box((w, d, 0.9), cloth, (0, 0, 0.45), g); box((w + 0.05, d + 0.05, 0.08), cloth, (0, 0, 0.92), g)
        box((w, 0.05, 0.15), RED, (0, -d / 2 - 0.02, 0.8), g)
        return g

    def gift(loc, col=RED, rib=GOLD, s=0.6, parent=None):
        g = empty("gift", parent, loc)
        box((s, s, s * 0.8), col, (0, 0, s * 0.4), g); box((s + 0.02, s * 0.15, s * 0.82), rib, (0, 0, s * 0.4), g)
        box((s * 0.15, s + 0.02, s * 0.82), rib, (0, 0, s * 0.4), g); ball((s * 0.3, s * 0.3, s * 0.2), rib, (0, 0, s * 0.85), g)
        return g

    def lights(y, z=6.6, x0=-9, x1=9, seed=1):
        rnd = random.Random(seed)
        for k in range(int((x1 - x0) / 0.6)):
            x = x0 + k * 0.6; zz = z - 0.25 * abs(math.sin(k * 0.52))
            ball((0.14, 0.14, 0.2), [RED, GOLD, BLUE, (0.2, 0.85, 0.3)][k % 4], (x, y, zz))

    def hall(dark=False, banner=True):
        reset(NIGHT if dark else (0.3, 0.25, 0.25))
        plane((60, 60), (0.25, 0.08, 0.08) if dark else CARPET)
        wc = (0.32, 0.3, 0.38) if dark else WALL
        box((30, 0.3, 8), wc, (0, 7, 4)); box((0.3, 30, 8), wc, (-9, 0, 4)); box((0.3, 30, 8), wc, (9, 0, 4))
        box((30, 0.32, 1.0), (0.4, 0.25, 0.15), (0, 6.98, 0.5))
        if banner:
            sign("DALE FREIGHT\nCHRISTMAS PARTY", (0, 6.75, 5.3), size=(6.4, 0.1, 1.6), color=GREEN, tcol=WHITE, tsize=0.55)
        lights(6.7)
        tree((-6, 5.0, 0), 1.0)
        for x in (-7.5, -2.5, 2.5, 7.5): box((1.2, 0.1, 1.5), (0.2, 0.2, 0.3) if dark else (0.5, 0.7, 0.9), (x, 6.84, 3.6))

    def fishplaque(loc=(0, 0, 0), parent=None, rot=(0, 0, 0), s=1.0):
        g = empty("plaque", parent, loc); g.rotation_euler = rot; g.scale = (s, s, s)
        box((1.6, 0.1, 0.9), WOOD, (0, 0.05, 0), g)
        fb = empty("fishbody", g, (0, -0.15, 0))
        ball((1.1, 0.3, 0.45), FISHC, (0, 0, 0), fb, sub=2); ball((0.8, 0.31, 0.25), (0.85, 0.82, 0.6), (0, -0.01, -0.12), fb)
        tail = cone(0.28, 0.02, 0.35, FISHC, (0.68, 0, 0), fb, rot=(0, R(-90), 0), verts=4)
        box((0.08, 0.05, 0.08), WHITE, (-0.35, -0.16, 0.08), fb); box((0.04, 0.06, 0.04), BLACK, (-0.36, -0.18, 0.08), fb)
        jaw = empty("jaw", fb, (-0.4, -0.05, -0.05)); m = box((0.2, 0.2, 0.06), MOUTH, (-0.08, 0, -0.04), jaw)
        return dict(root=g, body=fb, jaw=jaw, tail=tail)

    def fish_sing(F, f0, f1, rate=5):
        for fr in range(f0, f1, rate):
            on = (fr // rate) % 2 == 0
            K(F["jaw"], "rotation_euler", fr, (0, R(-35 if on else 0), 0), "CONSTANT")
            K(F["body"], "rotation_euler", fr, (0, 0, R(-25 if (fr // (rate * 4)) % 2 == 0 else 0)), "CONSTANT")
        K(F["jaw"], "rotation_euler", f1, (0, 0, 0), "CONSTANT")

    def notes(f0, f1, origin, n=5, seed=4, col=BLACK, s=1.0):
        rnd = random.Random(seed)
        for k in range(n):
            g = empty("note", None, origin); g.scale = (s, s, s)
            ball((0.16, 0.08, 0.12), col, (0, 0, 0), g); box((0.03, 0.03, 0.4), col, (0.07, 0, 0.2), g)
            box((0.14, 0.03, 0.05), col, (0.13, 0, 0.38), g)
            t0 = f0 + int(k * (f1 - f0) / n)
            ox, oy, oz = origin
            appear_at(g, max(2, t0), pop=False)
            K(g, "location", max(2, t0), (ox, oy, oz), "LINEAR")
            K(g, "location", min(f1 + 30, t0 + 40), (ox + rnd.uniform(-1.2, 1.2), oy - 0.2, oz + 1.6), "LINEAR")

    def fruitcake(loc=(0, 0, 0), parent=None, s=1.0):
        g = empty("fcake", parent, loc); g.scale = (s, s, s)
        body = empty("fcb", g, (0, 0, 0))
        box((0.8, 0.45, 0.4), CAKE, (0, 0, 0.2), body)
        rnd = random.Random(2)
        for k in range(14):
            box((0.08, 0.08, 0.08), rnd.choice([RED, (0.2, 0.75, 0.2), GOLD]), (rnd.uniform(-0.35, 0.35), -0.23, rnd.uniform(0.05, 0.36)), body)
        for k in range(5): box((0.07, 0.47, 0.07), WHITE, (-0.3 + k * 0.15, 0, 0.41), body)
        return dict(root=g, body=body)

    def breathe(o, f0, f1, period=40, amt=0.22):
        for fr in range(f0, f1, period // 2):
            on = ((fr - f0) // (period // 2)) % 2 == 0
            K(o, "scale", fr, (1 + amt * 0.6, 1 + amt * 0.6, 1 + amt) if on else (1, 1, 1))

    def candle(loc=(0, 0, 0), parent=None, s=1.0):
        g = empty("candle", parent, loc); g.scale = (s, s, s)
        cyl(0.28, 0.6, (0.85, 0.8, 0.6), (0, 0, 0.3), g, verts=14); cyl(0.29, 0.25, (0.35, 0.25, 0.15), (0, 0, 0.3), g, verts=14)
        cyl(0.02, 0.1, BLACK, (0, 0, 0.65), g, verts=6); fl = ball((0.08, 0.08, 0.16), (1.0, 0.7, 0.1), (0, 0, 0.78), g)
        for x in (-0.1, 0.1): box((0.07, 0.04, 0.04), BLACK, (x, -0.28, 0.5), g)
        sm = box((0.16, 0.04, 0.03), BLACK, (0.02, -0.28, 0.42), g, rot=(0, R(-15), 0))
        return dict(root=g, flame=fl)

    def stink(f0, f1, origin, n=6, seed=3, spread=0.5):
        rnd = random.Random(seed)
        for k in range(n):
            o = box((0.06, 0.06, 0.35), STINK, origin, rot=(0, R(rnd.uniform(-20, 20)), 0))
            t0 = f0 + int(k * 9) % max(1, (f1 - f0)); ox, oy, oz = origin
            appear_at(o, max(2, t0), pop=False)
            for fr in range(t0, f1, 30):
                x0 = ox + rnd.uniform(-spread, spread)
                K(o, "location", fr, (x0, oy, oz), "LINEAR"); K(o, "location", fr + 29, (x0 + rnd.uniform(-0.3, 0.3), oy, oz + 1.4), "LINEAR")

    def tseat(loc=(0, 0, 0), rot=0, s=1.0, parent=None, legs=False, lid_up=False, cord=True, glow=True):
        g = empty("tseat", parent, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s, s, s)
        body = empty("tsb", g, (0, 0, 0.55 if legs else 0))
        torus(0.42, 0.13, SEATC, (0, 0, 0.13), body, scale=(1, 1.2, 1))
        if glow: torus(0.42, 0.03, (1.0, 0.3, 0.05), (0, 0, 0.27), body, scale=(1, 1.2, 1))
        box((0.7, 0.15, 0.12), SEATC, (0, 0.6, 0.12), body)
        hinge = empty("hinge", body, (0, 0.62, 0.25))
        lid = empty("lid", hinge, (0, 0, 0))
        ball((0.95, 1.15, 0.08), SEATC, (0, -0.58, 0), lid)
        eyes = [box((0.1, 0.06, 0.12), BLACK, (x, -0.8, -0.06), lid) for x in (-0.16, 0.16)]
        mo = box((0.26, 0.05, 0.06), MOUTH, (0, -0.48, -0.06), lid); mo["_s"] = (0.26, 0.05, 0.06)
        for e in eyes: e.hide_render = True
        mo.hide_render = True
        hinge.rotation_euler = (R(-100) if lid_up else 0, 0, 0)
        out = dict(root=g, body=body, hinge=hinge, eyes=eyes, mouth=mo, legs=[])
        if cord:
            cd = empty("cord", body, (0.4, 0.65, 0.1))
            box((0.05, 1.2, 0.05), BLACK, (0, 0.6, -0.05), cd); box((0.15, 0.2, 0.12), WHITE, (0, 1.25, -0.05), cd)
            out["cord"] = cd
        if legs:
            for x in (-0.22, 0.22):
                lg = empty("sleg", body, (x, 0, 0.05)); box((0.09, 0.09, 0.55), SEATC, (0, 0, -0.28), lg)
                box((0.18, 0.26, 0.08), SEATC, (0, -0.06, -0.55), lg); out["legs"].append(lg)
        return out

    def seat_face(T):
        for e in T["eyes"]: e.hide_render = False
        T["mouth"].hide_render = False

    def seat_walk(T, f0, f1, start, end, step=5):
        bpy.context.preferences.edit.keyframe_new_interpolation_type = "LINEAR"
        T["root"].location = start; T["root"].keyframe_insert("location", frame=f0)
        T["root"].location = end; T["root"].keyframe_insert("location", frame=f1)
        bpy.context.preferences.edit.keyframe_new_interpolation_type = "BEZIER"
        ph = 0
        for fr in range(f0, f1 + 1, step):
            a = 30 if ph % 2 == 0 else -30
            K(T["legs"][0], "rotation_euler", fr, (R(a), 0, 0)); K(T["legs"][1], "rotation_euler", fr, (R(-a), 0, 0))
            K(T["body"], "location", fr, (0, 0, 0.55 + (0.05 if ph % 2 else 0)))
            ph += 1
        for lg in T["legs"]: K(lg, "rotation_euler", f1 + 2, (0, 0, 0))

    def steam(f0, f1, origin, n=8, seed=5, spread=0.4, rise=2.0):
        rnd = random.Random(seed)
        for k in range(n):
            o = ball((0.25, 0.25, 0.25), STEAM, origin); ox, oy, oz = origin
            ph = rnd.randint(0, 40); K(o, "scale", 1, (0, 0, 0), "CONSTANT")
            for fr in range(f0 + ph % 40, f1, 40):
                x0 = ox + rnd.uniform(-spread, spread); y0 = oy + rnd.uniform(-spread, spread)
                K(o, "location", fr, (x0, y0, oz), "LINEAR"); K(o, "scale", fr, (0.08, 0.08, 0.08), "LINEAR")
                K(o, "location", fr + 39, (x0 + 0.3, y0, oz + rise), "LINEAR"); K(o, "scale", fr + 39, (0.3, 0.3, 0.3), "LINEAR")
                K(o, "scale", fr + 40, (0, 0, 0), "CONSTANT")

    def snowfall(f0, f1, cx, cy, w=14, d=8, top=8, n=70, seed=6):
        rnd = random.Random(seed)
        for i in range(n):
            x = cx + rnd.uniform(-w / 2, w / 2); y = cy + rnd.uniform(-d / 2, d / 2); z0 = rnd.uniform(0, top)
            o = box((0.08, 0.08, 0.08), WHITE, (x, y, z0))
            K(o, "location", f0, (x, y, z0), "LINEAR"); K(o, "location", f1, (x - 1.2, y, z0 - 3), "LINEAR")

    def cheeseball(loc, s=1.0, parent=None):
        g = empty("cball", parent, loc); g.scale = (s, s, s)
        cyl(0.6, 0.06, WHITE, (0, 0, 0.03), g, verts=14); ball((0.7, 0.7, 0.6), CHEESE, (0, 0, 0.32), g, sub=2)
        rnd = random.Random(9)
        for k in range(16):
            a = rnd.uniform(0, 6.28); zz = rnd.uniform(0.15, 0.55)
            box((0.07, 0.07, 0.05), NUT, (math.cos(a) * 0.33, math.sin(a) * 0.33, zz), g)
        return g

    def punchbowl(loc, s=1.0):
        g = empty("punch", None, loc); g.scale = (s, s, s)
        cyl(0.25, 0.3, (0.8, 0.85, 0.9), (0, 0, 0.15), g, verts=12)
        cone(0.4, 0.9, 0.6, (0.95, 0.55, 0.65), (0, 0, 0.6), g, verts=14); cyl(0.86, 0.05, PUNCH, (0, 0, 0.9), g, verts=14)
        return g

    def mound(loc, w=4.0, d=0.9, h=0.9):
        g = empty("mound", None, loc)
        box((w, d, h), DIRT, (0, 0, h / 2), g); box((w * 0.9, d * 0.8, h * 0.3), (0.38, 0.27, 0.15), (0, 0, h), g)
        for k in range(int(w / 0.6)): box((0.55, 0.4, 0.28), (0.75, 0.68, 0.45), (-w / 2 + 0.3 + k * 0.6, -d / 2 - 0.1, h + 0.1), g)
        return g

    def clock(loc, label="12:00", parent=None):
        g = empty("clock", parent, loc)
        cyl(0.7, 0.1, WHITE, (0, 0, 0), g, rot=(R(90), 0, 0), verts=16); torus(0.7, 0.06, BLACK, (0, -0.05, 0), g, rot=(R(90), 0, 0))
        box((0.06, 0.04, 0.5), BLACK, (0, -0.08, 0.22), g); box((0.06, 0.04, 0.35), BLACK, (0, -0.09, 0.15), g)
        return g

    def lot(dark=True):
        reset(NIGHT)
        plane((140, 140), SNOW)
        rnd = random.Random(4)
        for i in range(70): box((0.15, 0.15, 0.15), (1, 1, 0.9), (rnd.uniform(-40, 40), 60, rnd.uniform(6, 50)))
        g = empty("lamp", None, (3.5, 4.0, 0))
        cyl(0.1, 6.0, (0.4, 0.4, 0.45), (0, 0, 3.0), g); box((1.2, 0.4, 0.2), (0.4, 0.4, 0.45), (-0.5, 0, 6.0), g)
        box((0.8, 0.35, 0.08), (1.0, 0.95, 0.6), (-0.7, 0, 5.88), g)
        semi((-6.5, 9, 0), 20)
        box((14, 0.4, 5), (0.35, 0.33, 0.4), (4, 14, 2.5)); box((2.0, 0.42, 3), (0.9, 0.75, 0.4), (2, 13.85, 1.5))
        for x in (-3, 0, 3): box((0.15, 3.5, 0.02), (0.55, 0.6, 0.7), (x, 2, 0.01))

    # ---------------------------------------------------------------- shots
    if name == "party":
        hall()
        for x, y in ((-3.5, 1.5), (3.5, 1.5)): ctable((x, y, 0))
        for k, (x, y) in enumerate(((-1.2, 4.2), (0.2, 4.6), (1.3, 4.0), (0.6, 3.6), (-0.4, 3.7))):
            gift((x, y, 0), col=[RED, GREEN, BLUE, GOLD, PURPLE][k], rib=[GOLD, RED, WHITE, RED, GOLD][k], s=0.7)
        crowd = [trucker("t%d" % k, seed=k + 3) for k in range(4)]
        for P, (x, y, r) in zip(crowd, ((-5.2, 3.0, 20), (-2.4, 3.0, -10), (2.6, 3.2, 15), (5.0, 2.6, -25))):
            P["root"].location = (x, y, 0); face(P, r)
        D = dale((0, -3.5, 0), 0)
        santa(D["neck"]).location = (0, 0, 1.05)
        walk(D, 1, f(0.45), (0, -4.0, 0), (0, 1.2, 0), step=6)
        sg = sign("WHITE\nELEPHANT", (0, 5.4, 2.6), size=(2.6, 0.1, 1.3), color=WHITE, tcol=RED, tsize=0.45); appear_at(sg, f(0.62))
        caps3("CHRISTMAS PARTY", "GREEN BAY", "THE GODDAMN\nWHITE ELEPHANT", (RED, WHITE, (0.4, 0.9, 0.4)), cuts=(0.3, 0.58))
        cam_key(c, 1, (0, -11.0, 3.2), (0, 2, 2.4), lens=24); cam_key(c, N, (0.3, -6.0, 2.8), (0, 2.5, 2.4), lens=26)

    elif name == "rules":
        hall()
        bd = sign("$20 LIMIT\n3 STEALS PER GIFT", (0.5, 5.6, 2.6), size=(4.6, 0.15, 2.2), color=(0.15, 0.2, 0.15), tcol=WHITE, tsize=0.45)
        Dp = dispatcher((-1.2, 3.6, 0), 15)
        ptr = empty("ptr", Dp["hands"][1], (0, 0, 0)); cyl(0.03, 1.4, WOOD, (0, -0.4, -0.3), ptr, rot=(R(70), 0, 0), verts=6)
        arms(Dp, 1, r=(30, 10)); arms(Dp, f(0.1), r=(95, 25)); arms(Dp, f(0.35), r=(80, 15)); arms(Dp, f(0.5), r=(100, 30))
        talk(Dp, f(0.05), f(0.9))
        expr(Dp, f(0.6), eyes="wide")
        for k in range(3):
            o = text("!", 0.8, RED, (-1.9 + k * 0.4, 3.3, 3.6 + (k % 2) * 0.2), extrude=0.06); appear_at(o, f(0.62 + k * 0.06))
        D = dale((2.4, 1.4, 0), 200)
        caps3("$20 LIMIT", "3 STEALS\nPER GIFT", "WAY TOO\nFUCKING SERIOUSLY", (GOLD, WHITE, RED), cuts=(0.3, 0.58))
        cam_key(c, 1, (0.5, -4.5, 2.9), (0, 4.5, 2.4), lens=24); cam_key(c, N, (-0.3, -2.4, 2.8), (-0.4, 4.0, 2.6), lens=26)

    elif name == "fish":
        hall()
        G = gary((0, 2.0, 0), 0)
        F = fishplaque((0, 0, 0), s=0.9); F["root"].parent = G["hands"][1]; F["root"].location = (-0.45, -0.35, 0.2)
        F["root"].rotation_euler = (0, 0, 0)
        arms(G, 1, l=(80, -10), r=(80, 10))
        paper = []
        for k in range(6):
            p = box((0.3, 0.02, 0.25), [RED, GOLD][k % 2], (rnd_x := (k - 2.5) * 0.25, 1.4, 1.6), rot=(0, R(k * 30), 0))
            K(p, "location", 1, (rnd_x, 1.4, 1.6)); K(p, "location", f(0.15), (rnd_x * 3, 1.0, 0.05)); paper.append(p)
        fish_sing(F, f(0.12), N - 2)
        notes(f(0.14), N, (-0.6, 1.2, 2.6), n=7)
        expr(G, f(0.45), eyes="wide"); expr(G, f(0.75), mouth="open")
        crowd = [trucker("t%d" % k, seed=k + 11) for k in range(3)]
        for P, (x, y, r) in zip(crowd, ((-2.6, 3.2, 200), (2.5, 3.0, 160), (3.4, 4.5, 190))):
            P["root"].location = (x, y, 0); face(P, r)
        talk(crowd[0], f(0.6), f(0.9))
        lyr = sign("GARY IS A\nCHEAP BASTARD", (0, 4.8, 4.2), size=(4.2, 0.1, 1.5), color=WHITE, tcol=BLACK, tsize=0.45); appear_at(lyr, f(0.5))
        caps3("A SINGING FISH", "\"GARY'S A\nCHEAP BASTARD\"", None, (FISHC, WHITE, None), cuts=(0.45, 0.9))
        cam_key(c, 1, (0, -3.0, 2.6), (0, 2, 2.2), lens=26); cam_key(c, f(0.45), (0.2, -2.0, 2.5), (0, 2, 2.4), lens=28)
        cam_key(c, N, (0, -4.6, 3.0), (0, 2.5, 2.7), lens=24)

    elif name == "fruitcake":
        hall()
        D = dale((0, 1.6, 0), 0)
        arms(D, 1, l=(70, -10), r=(70, 10))
        Fc = fruitcake((0, 0.85, 1.35), s=1.0)
        for k in range(6):
            p = box((0.35, 0.02, 0.3), [GREEN, WHITE][k % 2], ((k - 2.5) * 0.25, 0.8, 1.6), rot=(0, R(k * 25), 0))
            K(p, "location", 1, ((k - 2.5) * 0.25, 0.8, 1.6)); K(p, "location", f(0.12), ((k - 2.5) * 0.7, 0.4, 0.05))
        breathe(Fc["body"], f(0.3), N, period=36, amt=0.25)
        expr(D, f(0.32), eyes="wide"); expr(D, f(0.7), mouth="open")
        caps3("A FRUITCAKE", "IT'S BREATHING", "HEAVY.", (CAKE if False else (0.9, 0.6, 0.3), WHITE, (0.6, 0.85, 1.0)), cuts=(0.3, 0.65))
        cam_key(c, 1, (0, -2.5, 2.4), (0, 1.0, 1.9), lens=30); cam_key(c, N, (0, -1.3, 2.0), (0, 1.0, 1.6), lens=30)

    elif name == "linda":
        hall()
        D = dale((0.9, 1.6, 0), -10)
        L = linda((-3.5, 1.2, 0), -60)
        Fc = fruitcake((0, 0, 0), s=0.8); Fc["root"].location = (0.5, 0.7, 1.35)
        arms(D, 1, l=(70, -10), r=(70, 10))
        K(L["root"], "location", f(0.08), (-3.5, 1.2, 0)); K(L["root"], "location", f(0.16), (-0.5, 1.2, 0), "LINEAR")
        K(Fc["root"], "location", f(0.16), (0.5, 0.7, 1.35)); K(Fc["root"], "location", f(0.2), (-0.5, 0.6, 1.3))
        K(L["root"], "location", f(0.24), (-1.6, 1.4, 0)); face(L, -60, f(0.22)); face(L, 0, f(0.3))
        K(Fc["root"], "location", f(0.24), (-1.6, 0.85, 1.3)); K(Fc["root"], "rotation_euler", f(0.24), (0, 0, 0))
        arms(L, f(0.2), l=(70, -15), r=(70, 15)); arms(D, f(0.2), l=(10, 10), r=(10, 10))
        for fr in range(f(0.32), N, 14):
            K(Fc["root"], "rotation_euler", fr, (0, R(12 if (fr // 14) % 2 else -12), 0)); K(L["torso"], "rotation_euler", fr, (0, R(6 if (fr // 14) % 2 else -6), 0))
        breathe(Fc["body"], 1, N, period=36, amt=0.18)
        expr(D, f(0.22), eyes="wide", mouth="open"); expr(L, f(0.32), eyes="closed")
        for k in range(3):
            h = text("<3", 0.35, PINK, (-1.6 + k * 0.3, 0.6, 2.9), extrude=0.03); appear_at(h, f(0.4 + k * 0.08))
        st = text("2 SEC", 0.5, GOLD, (1.8, 0.5, 3.1), extrude=0.04); appear_at(st, f(0.2)); hide_from(st, f(0.5))
        caps3("LINDA FROM\nBILLING", "CRADLES IT\nLIKE A BABY", "CRAZY-ASS\nPSYCHO", (PURPLE if False else (0.8, 0.55, 1.0), PINK, RED), cuts=(0.3, 0.62))
        cam_key(c, 1, (-0.5, -4.8, 2.6), (-0.6, 1.4, 1.8), lens=26); cam_key(c, N, (-1.2, -3.2, 2.5), (-1.3, 1.4, 1.9), lens=28)

    elif name == "candle":
        hall()
        D = dale((0.2, 1.8, 0), 0)
        arms(D, 1, l=(10, 10), r=(70, 10))
        Cn = candle((0.45, 1.05, 1.25), s=1.0)
        stink(f(0.12), N, (0.45, 0.9, 2.0), n=7)
        bt = sign("SCENT:\nGARY'S LEFT BOOT", (0.45, 0.74, 1.36), size=(0.6, 0.02, 0.2), color=WHITE, tcol=BLACK, tsize=0.07); bt.scale = (1, 1, 1)
        expr(D, f(0.2), eyes="closed"); expr(D, f(0.5), eyes="wide")
        K(D["neck"], "rotation_euler", f(0.2), (0, 0, 0)); K(D["neck"], "rotation_euler", f(0.3), (R(-15), 0, R(-20)))
        G = gary((-3.0, 3.6, 0), 30)
        boot = empty("bootx", None, (-3.0, 3.0, 0.2)); box((0.4, 0.6, 0.3), BOOT, (0, 0, 0), boot)
        ar = text("<- THAT ONE", 0.3, STINK, (-1.9, 3.0, 0.7), extrude=0.02); appear_at(ar, f(0.35))
        caps3("A CANDLE", "GARY'S\nLEFT BOOT", "STINKY\nWAXY SHIT", ((0.9, 0.85, 0.6), STINK, RED), cuts=(0.28, 0.65))
        cam_key(c, 1, (0.4, -1.8, 2.2), (0.3, 1.2, 1.7), lens=30); cam_key(c, f(0.3), (-0.6, -3.2, 2.4), (-1.0, 2.0, 1.4), lens=26)
        cam_key(c, f(0.6), (0.6, -0.9, 1.9), (0.45, 1.05, 1.6), lens=32); cam_key(c, N, (0.6, -1.1, 2.0), (0.45, 1.05, 1.65), lens=32)

    elif name == "seat":
        hall()
        bx = gift((0, 2.0, 0.95), col=GOLD, rib=RED, s=1.0)
        ctable((0, 2.0, 0), w=2.0)
        lidb = empty("lidb", None, (0, 2.0, 1.75)); box((1.05, 1.05, 0.15), GOLD, (0, 0, 0), lidb)
        hide_from(bx, f(0.12))
        K(lidb, "location", f(0.08), (0, 2.0, 1.75)); K(lidb, "location", f(0.16), (1.5, 1.0, 4.0)); K(lidb, "rotation_euler", f(0.16), (R(60), R(90), 0))
        T = tseat((0, 2.0, 0.95), 0, s=1.0, lid_up=True)
        appear_at(T["root"], f(0.12))
        K(T["root"], "location", f(0.12), (0, 2.0, 0.95)); K(T["root"], "location", f(0.2), (0, 2.0, 1.4))
        K(T["root"], "rotation_euler", f(0.12), (0, 0, 0)); K(T["root"], "rotation_euler", f(0.2), (R(55), 0, 0))
        steam(f(0.2), N, (0, 2.2, 1.7), n=5, spread=0.3, rise=1.2)
        glow = text("*HEATED*", 0.25, ORANGE, (0, 1.4, 0.7), extrude=0.03); appear_at(glow, f(0.25))
        crowd = []
        for k, (x, y, r) in enumerate(((-3.4, 1.0, -70), (-2.4, 3.2, -110), (3.4, 1.0, 70), (2.4, 3.3, 110), (-4.2, 2.2, -90), (4.2, 2.2, 90))):
            P = trucker("c%d" % k, seed=k + 20); P["root"].location = (x, y, 0); face(P, r + 180); crowd.append(P)
            expr(P, f(0.55), eyes="wide", mouth="huge")
        sh = text("...", 0.9, WHITE, (0, 1.2, 3.6), extrude=0.04); appear_at(sh, f(0.62))
        caps3("THE LAST GIFT", "A HEATED\nTOILET SEAT", "*DEAD QUIET*", (GOLD, ORANGE, WHITE), cuts=(0.18, 0.58))
        cam_key(c, 1, (0, -3.0, 2.4), (0, 2.0, 1.4), lens=28); cam_key(c, f(0.55), (0, -2.6, 2.2), (0, 2.0, 1.5), lens=28)
        cam_key(c, f(0.56), (0, -6.5, 3.6), (0, 1.5, 1.8), lens=24, kind="CONSTANT"); cam_key(c, N, (0, -5.8, 3.4), (0, 1.5, 1.8), lens=24)

    elif name == "steal":
        hall()
        T = tseat((0, 0, 0), 0, s=0.8, lid_up=True)
        A = trucker("a", seed=31); A["root"].location = (-3.0, 2.0, 0); face(A, 60)
        B = trucker("b", seed=32); B["root"].location = (0.0, 2.6, 0); face(B, 180)
        Dp = dispatcher((-2.2, 0.0, 0), -60)
        Fk = forklift_guy((2.6, 1.6, 0), 120)
        steam(1, N, (0, 0, 0), n=0)
        hold = [(A, 1, f(0.17)), (B, f(0.18), f(0.42)), (Fk, f(0.43), N)]
        for P, a0, a1 in hold:
            arms(P, a0, l=(80, -5), r=(80, 5))
        pos = {"A": (-3.0, 1.4, 1.4), "B": (0.0, 2.0, 1.4), "Fk": (2.1, 1.2, 1.4)}
        K(T["root"], "location", 1, pos["A"]); K(T["root"], "location", f(0.16), pos["A"])
        K(T["root"], "location", f(0.2), pos["B"]); K(T["root"], "location", f(0.4), pos["B"]); K(T["root"], "location", f(0.44), pos["Fk"])
        o1 = text("STEAL 1", 0.6, GOLD, (-1.5, 2.5, 3.3), extrude=0.04); appear_at(o1, f(0.17)); hide_from(o1, f(0.4))
        o2 = text("STEAL 2", 0.6, GOLD, (1.0, 2.5, 3.3), extrude=0.04); appear_at(o2, f(0.42)); hide_from(o2, f(0.55))
        # dispatcher tackles forklift guy
        K(Dp["root"], "location", f(0.5), (-2.2, 0.0, 0)); K(Dp["root"], "location", f(0.62), (1.6, 1.1, 0.4), "LINEAR")
        K(Dp["root"], "rotation_euler", f(0.55), (0, 0, R(-60))); K(Dp["root"], "rotation_euler", f(0.62), (R(-70), 0, R(-70)))
        arms(Dp, f(0.55), l=(160, 10), r=(160, 10))
        K(Fk["root"], "location", f(0.62), (2.6, 1.6, 0)); K(Fk["root"], "location", f(0.7), (3.4, 2.2, 0.3))
        K(Fk["root"], "rotation_euler", f(0.62), (0, 0, R(120))); K(Fk["root"], "rotation_euler", f(0.7), (0, R(-85), R(120)))
        K(Dp["root"], "location", f(0.7), (2.6, 2.0, 0.3))
        K(T["root"], "location", f(0.62), pos["Fk"]); K(T["root"], "location", f(0.72), (3.5, 0.2, 0.05))
        expr(Dp, f(0.52), eyes="wide", mouth="huge"); expr(Fk, f(0.62), eyes="wide", mouth="huge")
        sparks(f(0.62), f(0.75), (2.4, 1.6, 1.2), n=20, color=WHITE, spread=2.0)
        war = text("WAR", 1.6, RED, (0, 3.5, 4.0), extrude=0.1); appear_at(war, f(0.84))
        shk(f(0.62), f(0.8), amp=0.14)
        caps3("ONCE. TWICE.", "DISPATCHER\nTACKLES FORKLIFT", "HOLY SHIT,\nIT'S WAR", (GOLD, WHITE, RED), cuts=(0.45, 0.82))
        cam_key(c, 1, (-2.0, -4.2, 2.6), (-1.6, 1.6, 1.4), lens=26); cam_key(c, f(0.45), (0.2, -4.4, 2.6), (0.6, 1.6, 1.4), lens=26)
        cam_key(c, N, (1.4, -5.2, 3.0), (1.6, 1.8, 1.5), lens=24)

    elif name == "trenches":
        hall()
        for x in (-4.5, 4.5): ctable((x, 3.8, 0), w=3.0)
        mound((-3.5, 1.2, 0), w=4.5); mound((3.5, 1.2, 0), w=4.5)
        for x, y, r in ((-4.0, 2.2, 180), (3.0, 2.2, 180)):
            P = trucker("tr%d" % int(x), seed=int(x) + 40); P["root"].location = (x, y, -0.4); face(P, r)
            santa(P["neck"]) if x > 0 else None
        cbl = cheeseball((0, -0.2, 0), s=1.0)
        hide_from(cbl, f(0.45))
        stp = trucker("stp", seed=44); walk(stp, f(0.22), f(0.43), (-1.5, -1.2, 0), (-0.2, -0.3, 0), step=6); face(stp, -110, f(0.22))
        K(stp["root"], "location", f(0.44), (-0.2, -0.3, 0)); K(stp["root"], "location", f(0.55), (-2.5, 1.5, 3.5))
        K(stp["root"], "rotation_euler", f(0.55), (R(200), R(90), 0))
        sparks(f(0.44), f(0.6), (0, -0.2, 0.5), n=26, color=CHEESE, spread=3.0)
        sparks(f(0.44), f(0.58), (0, -0.2, 0.5), n=12, color=NUT, spread=2.5, seed=4)
        boom = text("BOOM", 1.1, CHEESE, (0, 1.0, 3.5), extrude=0.08); appear_at(boom, f(0.45)); hide_from(boom, f(0.62))
        I = intern((3.4, -1.0, 0), -150)
        K(I["root"], "location", f(0.7), (3.4, -1.0, 0)); K(I["root"], "location", f(0.8), (3.4, -1.0, 0))
        arms(I, f(0.7), l=(170, 30), r=(170, 30)); expr(I, f(0.7), eyes="wide", mouth="huge")
        for k in range(5):
            pc = ball((0.2, 0.2, 0.2), (0.95, 0.95, 0.7), (6.0, -0.8 + k * 0.1, 2.0 + k * 0.1))
            K(pc, "location", f(0.72) + k * 2, (7.5, -0.8 + k * 0.1, 2.2)); K(pc, "location", f(0.82) + k * 2, (3.4, -1.0, 2.2))
        it = sign("INTERN", (3.4, -1.32, 1.45), size=(0.7, 0.02, 0.22), color=WHITE, tcol=BLACK, tsize=0.15)
        it.parent = I["torso"]; it.location = (0, -0.46, 0.55)
        shk(f(0.44), f(0.6), amp=0.15)
        caps3("TRENCHES", "THE CHEESE BALL\nIS A LAND MINE", "NOT EVEN\nTHE DAMN INTERN", ((0.8, 0.6, 0.4), CHEESE, RED), cuts=(0.3, 0.66))
        cam_key(c, 1, (0, -7.5, 4.2), (0, 2, 1.0), lens=24); cam_key(c, f(0.4), (0, -5.0, 2.6), (0, 0, 0.8), lens=26)
        cam_key(c, f(0.66), (1.6, -5.5, 2.6), (2.6, -0.5, 1.4), lens=26); cam_key(c, N, (1.9, -4.8, 2.4), (3.0, -0.5, 1.5), lens=28)

    elif name == "foxhole":
        hall(dark=True)
        mound((0, 1.8, 0), w=5.0, h=1.0)
        punchbowl((0.4, 1.9, 0.95), s=0.9)
        D = dale((-0.6, 0.6, -0.5), 0)
        hm = empty("helmet", D["neck"], (0, 0, 0.62)); ball((1.0, 1.0, 0.55), (0.3, 0.38, 0.2), (0, 0, 0.1), hm)
        F = fishplaque((0.7, 0.6, 1.0), rot=(0, 0, R(-20)), s=0.8)
        fish_sing(F, f(0.15), N - 2, rate=6)
        notes(f(0.15), N, (0.7, 0.4, 1.8), n=7, col=(0.95, 0.95, 0.8))
        for k in range(14):
            o = box((0.06, 0.6, 0.06), (1.0, 0.9, 0.5), (-6 + k, 8, 7.0 + (k % 3)), rot=(R(80), 0, 0))
        expr(D, 1, eyes="normal"); expr(D, f(0.6), eyes="closed")
        K(D["neck"], "rotation_euler", f(0.55), (0, 0, 0)); K(D["neck"], "rotation_euler", f(0.65), (0, 0, R(-20)))
        tear = text("*SNIFF*", 0.3, (0.6, 0.85, 1.0), (-0.6, 0.1, 2.6), extrude=0.02); appear_at(tear, f(0.75))
        caps3("A FOXHOLE", "BEHIND THE\nPUNCH BOWL", "THE BRAVE LITTLE\nBASTARD", (WHITE, PUNCH, FISHC), cuts=(0.25, 0.6))
        cam_key(c, 1, (0, -4.2, 2.0), (0, 1.0, 1.2), lens=26); cam_key(c, f(0.55), (0.4, -2.4, 1.7), (0.4, 0.8, 1.2), lens=28)
        cam_key(c, N, (0.2, -3.0, 1.9), (0.2, 0.8, 1.4), lens=28)

    elif name == "truce":
        hall(dark=True)
        mound((-3.5, 1.2, 0), w=4.0); mound((3.5, 1.2, 0), w=4.0)
        clk = clock((0, 6.75, 5.2)); t12 = text("MIDNIGHT", 0.6, WHITE, (0, 6.7, 4.0), extrude=0.04); appear_at(t12, 3)
        ppl = []
        for k, (x, r) in enumerate(((-4.2, 20), (-2.8, 10), (2.8, -10), (4.2, -20))):
            P = trucker("p%d" % k, seed=50 + k); P["root"].location = (x, 2.4, -1.0); face(P, 180 + r); ppl.append(P)
            K(P["root"], "location", f(0.32), (x, 2.4, -1.0)); K(P["root"], "location", f(0.5), (x * 0.4, 0.3, 0))
            talk(P, f(0.15), f(0.5), rate=6)
            arms(P, f(0.55), l=(40, 10), r=(70, 10))
        notes(f(0.1), f(0.55), (-3.5, 2.0, 2.2), n=5, col=(0.95, 0.95, 0.8))
        notes(f(0.2), f(0.55), (3.5, 2.0, 2.2), n=5, col=(0.95, 0.95, 0.8), seed=9)
        cb = cheeseball((0, 0.2, 1.0), s=0.9)
        ctable((0, 0.2, 0), w=1.4, d=1.0)
        hv = empty("halfL", None, (0, 0.2, 1.0))
        for k, P in enumerate(ppl):
            pc = ball((0.18, 0.18, 0.16), CHEESE, (0, 0.2, 1.4)); appear_at(pc, f(0.7), pop=False)
            K(pc, "location", f(0.7), (0, 0.2, 1.4)); K(pc, "location", f(0.8), tuple(P["hands"][1].matrix_world.translation) if False else (P["root"].location[0] * 0.4 + (0.3 if k % 2 else -0.3), 0.0, 1.2))
        hide_from(cb, f(0.7))
        for P in ppl: talk(P, f(0.82), N, rate=8)
        caps3("MIDNIGHT", "SILENT NIGHT", "LIKE CIVILIZED\nASSHOLES", (WHITE, (0.6, 0.8, 1.0), CHEESE), cuts=(0.12, 0.6))
        cam_key(c, 1, (0, -7.0, 4.6), (0, 4, 3.6), lens=24); cam_key(c, f(0.3), (0, -7.0, 3.4), (0, 1.5, 1.6), lens=24)
        cam_key(c, N, (0, -4.6, 2.8), (0, 0.5, 1.4), lens=26)

    elif name == "walkout":
        hall()
        ctable((0, 2.0, 0), w=2.0)
        for x in (-3.5, 3.5): mound((x * 1.3, 3.0, 0), w=3.0)
        T = tseat((0, 2.0, 0.95), 0, s=0.9, legs=True, lid_up=True)
        seat_face(T)
        expr_e = T["eyes"]
        K(T["body"], "rotation_euler", 1, (0, 0, 0)); K(T["body"], "rotation_euler", f(0.12), (0, 0, R(10))); K(T["body"], "rotation_euler", f(0.2), (0, 0, R(-10)))
        K(T["body"], "rotation_euler", f(0.28), (0, 0, 0))
        st = text("*SIGH*", 0.4, WHITE, (0, 1.6, 3.0), extrude=0.03); appear_at(st, f(0.08)); hide_from(st, f(0.4))
        # unplug: cord drops
        K(T["cord"], "rotation_euler", f(0.44), (0, 0, 0)); K(T["cord"], "rotation_euler", f(0.48), (R(-60), 0, 0))
        hide_from(T["cord"], f(0.5))
        plug = empty("plug", None, (0.36, 3.15, 1.0)); box((0.15, 0.2, 0.12), WHITE, (0, 0, 0), plug); appear_at(plug, f(0.48), pop=False)
        K(plug, "location", f(0.48), (0.36, 3.15, 1.0)); K(plug, "location", f(0.53), (0.4, 3.3, 0.06))
        K(T["root"], "location", f(0.52), (0, 2.0, 0.95)); K(T["root"], "location", f(0.57), (0.3, 1.0, 0))
        seat_walk(T, f(0.58), f(0.95), (0.3, 1.0, 0), (-8.4, 0.0, 0), step=4)
        face_k = T["root"]; K(face_k, "rotation_euler", f(0.57), (0, 0, 0)); K(face_k, "rotation_euler", f(0.6), (0, 0, R(-90)))
        ex = sign("EXIT", (-8.7, 0.0, 3.0), size=(0.15, 1.2, 0.5), color=RED, tsize=0.3, rot=(0, 0, R(90)))
        door = empty("door", None, (-8.84, -0.8, 0)); box((0.1, 1.6, 2.8), (0.55, 0.55, 0.6), (0, 0.8, 1.4), door)
        K(door, "rotation_euler", f(0.72), (0, 0, 0)); K(door, "rotation_euler", f(0.8), (0, 0, R(-80)))
        snowpatch = box((0.05, 1.5, 2.6), (0.85, 0.9, 1.0), (-8.98, 0, 1.3))
        caps3("SICK OF BEING\nFOUGHT OVER", "UNPLUGS ITSELF", "INTO THE SNOW", (WHITE, ORANGE, SNOW), cuts=(0.42, 0.68))
        cam_key(c, 1, (0, -2.4, 2.4), (0, 2.0, 1.5), lens=28); cam_key(c, f(0.5), (0.3, -2.8, 2.4), (0, 2.0, 1.4), lens=28)
        cam_key(c, f(0.58), (-2.5, -6.0, 2.6), (-3.5, 0.6, 0.8), lens=24); cam_key(c, N, (-5.5, -5.5, 2.4), (-7.5, 0.2, 1.0), lens=24)

    elif name in ("parking", "nobody", "sit"):
        lot()
        T = tseat((0.5, 3.0, 0), 0, s=1.0, legs=True, lid_up=True, cord=False)
        steam(1, N, (0.5, 2.9, 0.9), n=9, spread=0.35, rise=2.2)
        snowfall(1, N, 0, 3, w=12, d=8, top=8, n=60)
        if name == "parking":
            D = dale((-4.5, -1.0, 0), 0)
            santa(D["neck"]).location = (0, 0, 1.05)
            walk(D, 1, f(0.45), (-4.5, -1.5, 0), (-1.0, 2.2, 0), step=6); face(D, 100, 1)
            face(D, 100, f(0.45)); face(D, 115, f(0.5))
            expr(D, f(0.5), eyes="wide")
            caps3("THE PARKING LOT", "STEAMING\nIN THE DARK", "WARM AS HELL", (WHITE, STEAM, ORANGE), cuts=(0.3, 0.65))
            cam_key(c, 1, (-1.0, -8.0, 3.0), (-0.5, 2.5, 1.2), lens=24); cam_key(c, N, (-0.5, -4.0, 2.2), (0, 2.5, 1.2), lens=26)
        elif name == "nobody":
            seat_face(T)
            D = dale((-1.4, 2.2, 0), -70)
            santa(D["neck"]).location = (0, 0, 1.05)
            mouth_go(T["mouth"], f(0.04), f(0.42), rate=4, amt=3.0)
            mouth_go(T["mouth"], f(0.55), f(0.92), rate=4, amt=3.0)
            tears = []
            for k in range(4):
                t = box((0.07, 0.07, 0.1), (0.3, 0.65, 1.0), (0.5, 2.3, 1.5)); appear_at(t, f(0.5), pop=False)
                for fr in range(f(0.5) + k * 5, N, 20):
                    x = 0.5 + (0.16 if k % 2 else -0.16)
                    K(t, "location", fr, (x, 2.25, 1.6), "LINEAR"); K(t, "location", fr + 19, (x, 2.2, 0.7), "LINEAR")
            expr(D, f(0.6), eyes="closed")
            caps3("\"EVERY YEAR,\nSAME SHIT\"", "\"NOBODY WANTS\nME FOR ME\"", None, (WHITE, (0.6, 0.85, 1.0), None), cuts=(0.5, 0.9))
            cam_key(c, 1, (0.0, -2.2, 1.9), (0.3, 3.0, 1.3), lens=28); cam_key(c, N, (0.2, -1.4, 1.8), (0.4, 3.0, 1.3), lens=30)
        else:
            D = dale((-1.0, 2.6, 0), -90)
            santa(D["neck"]).location = (0, 0, 1.05)
            K(T["hinge"], "rotation_euler", f(0.04), (R(-100), 0, 0)); K(T["hinge"], "rotation_euler", f(0.1), (0, 0, 0))
            K(D["root"], "location", f(0.08), (-1.0, 2.6, 0)); K(D["root"], "location", f(0.18), (0.5, 3.0, 0.15))
            face(D, -90, f(0.1)); face(D, 0, f(0.18))
            for lp in D["legs"]: K(lp, "rotation_euler", f(0.14), (0, 0, 0)); K(lp, "rotation_euler", f(0.2), (R(85), 0, 0))
            K(D["root"], "location", f(0.2), (0.5, 3.0, 0.55))
            expr(D, f(0.22), eyes="closed", mouth="open"); expr(D, f(0.5), mouth="flat")
            arms(D, f(0.25), l=(10, 40), r=(10, 40))
            for k in range(5):
                h = text("<3", 0.4, PINK, (0.5 + (k - 2) * 0.5, 2.6, 3.3 + (k % 2) * 0.4), extrude=0.03); appear_at(h, f(0.4 + k * 0.08))
            aur = []
            for k in range(5):
                b = box((30, 0.2, 1.2), [(0.2, 0.9, 0.5), (0.3, 0.6, 1.0), (0.8, 0.4, 0.9), (0.2, 0.9, 0.5), (0.3, 0.6, 1.0)][k], (0, 40, 14 + k * 2.2), rot=(0, R(4 * (k - 2)), 0))
                appear_at(b, f(0.45 + k * 0.05), pop=False)
            caps3("HE SITS", "THE WARMEST", "OF HIS WHOLE\nGODDAMN LIFE", (WHITE, ORANGE, PINK), cuts=(0.3, 0.55))
            cam_key(c, 1, (0.2, -4.0, 2.2), (0.3, 3.0, 1.3), lens=26); cam_key(c, f(0.4), (0.4, -3.5, 2.2), (0.4, 3.0, 1.6), lens=26)
            cam_key(c, N, (0.3, -5.0, 1.6), (0.4, 3.0, 2.8), lens=22)

    elif name == "gary":
        hall()
        G = gary((3.0, 2.0, 0), 0)
        walk(G, 1, f(0.95), (3.0, 2.0, 0), (-3.8, 1.0, 0), step=6); face(G, -55, 1)
        F = fishplaque((0, 0, 0), s=0.6); F["root"].parent = G["torso"]; F["root"].location = (0.6, -0.4, 0.5)
        Fc = fruitcake((0, 0, 0), s=0.6); Fc["root"].parent = G["torso"]; Fc["root"].location = (-0.2, -0.55, 0.3)
        Cn = candle((0, 0, 0), s=0.6); Cn["root"].parent = G["neck"]; Cn["root"].location = (-0.35, 0.2, 0.75)
        ky = empty("keys", G["hands"][0], (0, -0.1, -0.15)); cyl(0.12, 0.03, (0.78, 0.8, 0.82), (0, 0, 0), ky, rot=(R(90), 0, 0), verts=10)
        box((0.06, 0.03, 0.3), (0.78, 0.8, 0.82), (0, 0, -0.2), ky); box((0.25, 0.04, 0.15), RED, (0, 0, -0.42), ky)
        text("DALE", 0.08, WHITE, (0, -0.03, -0.42), ky, extrude=0.01)
        fish_sing(F, f(0.4), f(0.65))
        breathe(Fc["body"], 1, N, period=36, amt=0.2)
        stink(1, N, (1.0, 1.6, 2.8), n=4)
        lbl = []
        D = dale((0.5, 4.6, 0), 200)
        K(D["neck"], "rotation_euler", f(0.55), (0, 0, 0)); K(D["neck"], "rotation_euler", f(0.62), (0, 0, R(-30)))
        expr(D, f(0.58), eyes="wide")
        caps3("BACK INSIDE", "FRUITCAKE, FISH,\nCANDLE, KEYS", "STICKY-FINGERED\nDICKWEED", (WHITE, GOLD, RED), cuts=(0.15, 0.62))
        cam_key(c, 1, (2.6, -2.6, 2.3), (2.6, 2.0, 1.6), lens=28); cam_key(c, N, (-3.5, -3.0, 2.3), (-4.0, 1.5, 1.6), lens=28)

    elif name == "plan":
        hall(banner=False)
        sign("DALE FREIGHT\nCHRISTMAS PARTY", (0, 6.75, 5.3), size=(6.4, 0.1, 1.6), color=GREEN, tcol=WHITE, tsize=0.55)
        nd = text("NEXT DECEMBER", 0.7, WHITE, (0, 6.6, 3.4), extrude=0.04)
        clk = clock((5.5, 6.75, 5.2))
        er = text("1 HOUR EARLY", 0.45, GOLD, (5.5, 6.6, 4.1), extrude=0.03); appear_at(er, f(0.35))
        for k, (x, y) in enumerate(((-1.2, 4.2), (0.2, 4.6), (1.3, 4.0))):
            gift((x, y, 0), col=[RED, GREEN, BLUE][k], rib=[GOLD, RED, WHITE][k], s=0.7)
        D = dale((-8.0, 1.0, 0), -90)
        T = tseat((0, 0, 0), 0, s=0.75, cord=False, lid_up=False); T["root"].parent = D["torso"]; T["root"].location = (-0.8, 0, 0.3)
        T["root"].rotation_euler = (R(90), 0, R(90))
        walk(D, 1, f(0.45), (-8.0, 1.0, 0), (-1.5, 2.0, 0), step=6)
        face(D, 90, 1); face(D, 60, f(0.5)); face(D, 20, f(0.62))
        expr(D, f(0.62), eyes="normal")
        K(D["neck"], "rotation_euler", f(0.62), (0, 0, 0)); K(D["neck"], "rotation_euler", f(0.7), (R(-10), 0, R(10)))
        for k in range(3):
            o = text("*", 0.6, GOLD, (-1.0 + k * 0.4, 1.6, 3.3 + (k % 2) * 0.3), extrude=0.04); appear_at(o, f(0.8 + k * 0.04))
        caps3("NEXT DECEMBER", "AN HOUR EARLY", "AND A PLAN", (WHITE, GOLD, RED), cuts=(0.3, 0.68))
        cam_key(c, 1, (-3.0, -6.0, 2.8), (-4.0, 2.0, 2.0), lens=24); cam_key(c, N, (-1.2, -3.6, 2.4), (-1.4, 2.0, 1.9), lens=28)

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
