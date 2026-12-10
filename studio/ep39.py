"""Episode 39: Some Assembly Required."""
import sys, random, math
sys.path.insert(0, "/home/claude/deadhead-dale/studio")

S = ["Dale's putting together a flat-pack bookshelf in his living room, and there are three hundred goddamn pieces on the floor.",
     "The instructions have no words, just a little bald cartoon man smiling like an asshole.",
     "Dale's cat and the vacuum sit on the couch in headsets and start calling it like Monday Night Football.",
     "The cat says, and Dale's going with the wrong screw, folks, he knows it's the wrong screw, he's just too damn stubborn.",
     "Dale puts the first shelf in upside down, and the dust bunnies under the couch go fucking wild.",
     "At halftime, the dust bunnies do a little marching-band show, and honestly, it's pretty damn good.",
     "Then the cartoon man climbs right off the page, still smiling, and he doesn't say a word, which is creepy as shit.",
     "He grabs Dale's hand and pulls him into the instructions: a big white world with no walls, where everything is a diagram.",
     "Out there, lost men wander forever, each holding one wooden dowel and a tiny wrench, crying their goddamn eyes out.",
     "One guy's been stuck on step four so long his beard has a beard, and his wife remarried a recliner.",
     "The cartoon man points at things and smiles. That's all he does. Dale wants to punch his smooth little face so fucking bad.",
     "Dale finds the exit, a big arrow that says flip page, flips the whole damn page, and lands face-first on his own carpet.",
     "The vacuum says, what a comeback, Jim. The cat says, I take back everything I said about him, except the fat part.",
     "Dale finishes the bookshelf in forty seconds flat, with his bare hands, like a goddamn animal.",
     "Five screws left over. The booth goes quiet. The vacuum whispers, oh, holy shit, Jim.",
     "Dale sets one book on it. The whole thing folds up like a lawn chair and pins him to the floor, and the cartoon man smiles up from the box like he planned this shit all along.",
     "Next morning, Dale drags the box back out, dumps every piece on the floor, and starts counting."]

SHOTS = [(i, n) for i, n in enumerate(["pieces", "manual", "booth", "screw", "upside", "halftime", "climbs", "pulled", "lostmen",
                                       "stepfour", "points", "flip", "comeback", "forty", "fivescrews", "fold", "counting"])]

SFX = {"pieces": [(0.05, "rattle", 0.5), (0.6, "thud", 0.3)],
       "manual": [(0.1, "pageflip", 0.5), (0.75, "squeak", 0.3)],
       "booth": [(0.1, "crowd", 0.5), (0.6, "ring", 0.0)],
       "screw": [(0.15, "squeak", 0.4), (0.7, "buzz", 0.3)],
       "upside": [(0.2, "thud", 0.35), (0.5, "crowd", 0.6), (0.8, "party", 0.3)],
       "halftime": [(0.05, "drumline", 0.7), (0.85, "applause", 0.4)],
       "climbs": [(0.2, "pageflip", 0.4), (0.55, "steps", 0.25), (0.85, "breathing", 0.3)],
       "pulled": [(0.05, "whoosh", 0.4), (0.45, "slide", 0.35)],
       "lostmen": [(0.1, "sob", 0.45), (0.55, "steps", 0.25), (0.8, "sob", 0.35)],
       "stepfour": [(0.2, "snore", 0.0), (0.65, "kiss", 0.35), (0.8, "trombone", 0.35)],
       "points": [(0.1, "ding", 0.3), (0.35, "ding", 0.3), (0.75, "punch", 0.4)],
       "flip": [(0.25, "pageflip", 0.7), (0.6, "whoosh", 0.35), (0.8, "thud", 0.6)],
       "comeback": [(0.1, "crowd", 0.4), (0.75, "rimshot", 0.35)],
       "forty": [(0.05, "punch", 0.4), (0.3, "crash", 0.35), (0.55, "grind", 0.3), (0.85, "tada", 0.4)],
       "fivescrews": [(0.05, "rattle", 0.4), (0.35, "scratch", 0.35), (0.65, "gasp", 0.3)],
       "fold": [(0.1, "thud", 0.25), (0.3, "chairfold", 0.9), (0.55, "crash", 0.3), (0.85, "laugh", 0.3)],
       "counting": [(0.05, "dresserdrag", 0.4), (0.4, "rattle", 0.6), (0.8, "alarm", 0.0)]}
SFX["booth"] = [(0.1, "crowd", 0.5), (0.65, "whistle", 0.0)]
SFX["booth"] = [(0.1, "crowd", 0.5), (0.7, "slam", 0.0)]
SFX["booth"] = [(0.1, "crowd", 0.5)]
SFX["stepfour"] = [(0.65, "kiss", 0.35), (0.8, "trombone", 0.35)]
SFX["counting"] = [(0.05, "dresserdrag", 0.4), (0.4, "rattle", 0.6)]

WOOD = (0.82, 0.66, 0.42); DWOOD = (0.5, 0.33, 0.18); CARPET = (0.55, 0.5, 0.42); WALL = (0.85, 0.82, 0.7)
SOFA = (0.3, 0.45, 0.35); ORANGE = (0.95, 0.55, 0.15); VAC = (0.75, 0.15, 0.2); GREY = (0.6, 0.6, 0.62)
DUST = (0.62, 0.62, 0.64); GOLD = (0.95, 0.75, 0.15); RED = (0.85, 0.12, 0.1); BLUE = (0.2, 0.35, 0.8)
PAPER = (0.97, 0.97, 0.95); INK = (0.08, 0.08, 0.1); CMAN = (0.96, 0.94, 0.9); RECL = (0.45, 0.28, 0.15)
STEEL = (0.72, 0.74, 0.78)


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

    def sit_floor(P, loc):
        P["root"].location = (loc[0], loc[1], -0.55)
        for lp in P["legs"]: lp.rotation_euler = (R(85), 0, 0)

    def headset(parent, loc=(0, 0, 0.55), s=1.0, side=1):
        h = empty("hs", parent, loc); h.scale = (s, s, s)
        box((0.85, 0.08, 0.08), INK, (0, 0, 0.2), h)
        for x in (-0.42, 0.42): box((0.1, 0.25, 0.25), INK, (x, 0, 0), h)
        box((0.04, 0.4, 0.04), INK, (side * 0.4, -0.22, -0.12), h, rot=(R(25), 0, 0)); ball((0.1, 0.1, 0.1), GREY, (side * 0.38, -0.42, -0.2), h)
        return h

    def cat(loc, rot=0, s=1.0):
        g = empty("cat", None, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s, s, s)
        ball((0.7, 0.6, 0.8), ORANGE, (0, 0, 0.4), g, sub=2)
        hd = empty("chd", g, (0, -0.05, 0.95))
        ball((0.62, 0.55, 0.5), ORANGE, (0, 0, 0), hd, sub=2)
        for x in (-0.18, 0.18): cone(0.1, 0, 0.22, ORANGE, (x, 0, 0.3), hd, verts=4)
        for x in (-0.13, 0.13): box((0.08, 0.04, 0.12), (0.3, 0.8, 0.3), (x, -0.27, 0.05), hd); box((0.03, 0.05, 0.1), INK, (x, -0.29, 0.05), hd)
        box((0.08, 0.04, 0.05), (1, 0.5, 0.55), (0, -0.29, -0.05), hd)
        mo = box((0.14, 0.03, 0.03), INK, (0, -0.28, -0.13), hd); mo["_s"] = (0.14, 0.03, 0.03)
        for x in (-1, 1):
            for k in range(2): box((0.22, 0.01, 0.01), INK, (x * 0.25, -0.27, -0.06 - k * 0.05), hd)
        cyl(0.05, 0.7, ORANGE, (0.3, 0.2, 0.25), g, rot=(0, R(70), 0), verts=6)
        for k in range(3): box((0.6, 0.05, 0.06), (0.8, 0.4, 0.1), (0, -0.25, 0.25 + k * 0.17), g)
        headset(hd, (0, 0, 0.05), s=0.7, side=-1)
        return dict(root=g, head=hd, mouth=mo)

    def vacuum(loc, rot=0, s=1.0):
        g = empty("vac", None, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s, s, s)
        box((0.8, 0.6, 0.25), GREY, (0, 0, 0.12), g)
        box((0.6, 0.4, 1.1), VAC, (0, 0.1, 0.75), g)
        cyl(0.04, 0.8, INK, (0, 0.2, 1.65), g, verts=6); box((0.4, 0.06, 0.06), INK, (0, 0.2, 2.05), g)
        for x in (-0.13, 0.13): box((0.14, 0.04, 0.16), WHITE, (x, -0.11, 1.05), g); box((0.06, 0.05, 0.08), INK, (x, -0.13, 1.03), g)
        mo = box((0.2, 0.03, 0.04), INK, (0, -0.11, 0.8), g); mo["_s"] = (0.2, 0.03, 0.04)
        headset(g, (0, 0.1, 1.15), s=0.75, side=1)
        return dict(root=g, mouth=mo)

    def couch(loc):
        g = empty("couch", None, loc)
        box((3.4, 1.2, 0.6), SOFA, (0, 0, 0.45), g); box((3.4, 0.35, 1.0), SOFA, (0, 0.5, 1.0), g)
        for x in (-1.6, 1.6): box((0.3, 1.2, 0.8), (0.28, 0.42, 0.32), (x, 0, 0.6), g)
        box((3.2, 0.1, 0.12), (0.12, 0.12, 0.1), (0, -0.62, 0.08), g)
        return g

    def bunny(loc, s=1.0, hat=False, seed=0):
        g = empty("bun", None, loc); g.scale = (s, s, s)
        rnd = random.Random(seed)
        ball((0.4, 0.4, 0.36), DUST, (0, 0, 0.18), g, sub=1)
        for k in range(5): box((0.08, 0.08, 0.08), (0.7, 0.7, 0.72), (rnd.uniform(-0.2, 0.2), rnd.uniform(-0.2, 0.1), rnd.uniform(0.05, 0.35)), g)
        for x in (-0.07, 0.07): box((0.05, 0.03, 0.07), WHITE, (x, -0.19, 0.24), g); box((0.025, 0.03, 0.035), INK, (x, -0.2, 0.23), g)
        if hat:
            cyl(0.1, 0.25, RED, (0, 0, 0.47), g, verts=8); ball((0.06, 0.06, 0.12), WHITE, (0, 0, 0.64), g)
        return g

    def plank(loc, size=(1.6, 0.3, 0.06), rot=(0, 0, 0), col=WOOD, parent=None):
        return box(size, col, loc, parent, rot)

    def screw(loc, s=1.0, parent=None, rot=(0, 0, 0)):
        g = empty("screw", parent, loc); g.scale = (s, s, s); g.rotation_euler = rot
        cyl(0.03, 0.3, STEEL, (0, 0, 0.15), g, verts=6); cyl(0.07, 0.04, STEEL, (0, 0, 0.32), g, verts=8)
        return g

    def pile(cx, cy, n=60, seed=1, spread=2.4):
        rnd = random.Random(seed)
        for i in range(n):
            x = cx + rnd.uniform(-spread, spread); y = cy + rnd.uniform(-spread * 0.5, spread * 0.5)
            if i % 3 == 0:
                screw((x, y, 0.03), s=0.6, rot=(R(90), 0, R(rnd.uniform(0, 180))))
            else:
                plank((x, y, 0.04), size=(rnd.uniform(0.4, 1.6), rnd.uniform(0.15, 0.35), 0.06), rot=(0, 0, R(rnd.uniform(0, 180))), col=rnd.choice([WOOD, WOOD, DWOOD]))

    def bookshelf(loc, rot=0, s=1.0, upside=False):
        g = empty("shelf", None, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s, s, s)
        for x in (-0.6, 0.6): box((0.08, 0.5, 2.4), WOOD, (x, 0, 1.2), g)
        box((1.28, 0.5, 0.08), WOOD, (0, 0, 2.4), g); box((1.28, 0.5, 0.08), WOOD, (0, 0, 0.05), g)
        box((1.28, 0.05, 2.4), DWOOD, (0, 0.25, 1.2), g)
        for z in (0.65, 1.25, 1.85): box((1.15, 0.45, 0.06), WOOD, (0, 0, z), g)
        return g

    def cartoon_man(loc, s=1.0, rot=0, flat=True):
        g = empty("cman", None, loc); g.scale = (s, s, s); g.rotation_euler = (0, 0, R(rot))
        d = 0.06 if flat else 0.4
        body = box((0.6, d, 1.0), CMAN, (0, 0, 1.2), g)
        box((0.64, d * 1.05, 1.04), INK, (0, 0.01, 1.2), g)
        hd = empty("cmh", g, (0, 0, 2.05))
        ball((0.7, d * 1.4 if flat else 0.6, 0.75), CMAN, (0, 0, 0), hd, sub=2)
        for x in (-0.13, 0.13): ball((0.08, 0.04, 0.08), INK, (x, -0.06 - (0 if flat else 0.25), 0.08), hd)
        for k in range(7):
            a = R(-60 + k * 20)
            box((0.06, 0.04, 0.03), INK, (math.sin(a) * 0.2, -0.06 - (0 if flat else 0.27), -0.1 - math.cos(a) * 0.08), hd, rot=(0, a, 0))
        arms_ = []
        for sx in (-1, 1):
            a = empty("cma", g, (sx * 0.35, 0, 1.6)); box((0.14, d, 0.8), CMAN, (0, 0, -0.38), a); arms_.append(a)
        legs = []
        for sx in (-1, 1):
            l = empty("cml", g, (sx * 0.17, 0, 0.72)); box((0.18, d, 0.75), CMAN, (0, 0, -0.36), l); legs.append(l)
        return dict(root=g, head=hd, arms=arms_, legs=legs)

    def page(loc, s=1.0, rot=(R(90), 0, 0), step="1", parent=None):
        g = empty("page", parent, loc); g.scale = (s, s, s); g.rotation_euler = rot
        box((2.0, 2.8, 0.02), PAPER, (0, 0, 0), g)
        text(step, 0.35, INK, (-0.75, 1.1, 0.02), g, rot=(0, 0, 0), extrude=0.005)
        for k in range(3): box((1.2, 0.04, 0.025), INK, (0.2, -0.9 + k * 0.15, 0.015), g)
        return g

    def living(bg=(0.85, 0.82, 0.7)):
        reset(bg)
        plane((40, 40), CARPET)
        box((30, 0.3, 8), WALL, (0, 6, 4)); box((0.3, 30, 8), WALL, (-8, 0, 4)); box((0.3, 30, 8), WALL, (8, 0, 4))
        box((3.0, 0.1, 2.0), (0.6, 0.8, 0.95), (-4.5, 5.8, 3.2)); box((3.2, 0.12, 0.12), WHITE, (-4.5, 5.75, 3.2))
        box((1.4, 0.1, 1.0), (0.4, 0.3, 0.2), (4.5, 5.8, 3.6)); box((1.2, 0.12, 0.8), (0.9, 0.85, 0.6), (4.5, 5.75, 3.6))
        couch((0, 3.6, 0))

    def booth():
        C = cat((-0.7, 3.4, 0.75), 0, s=0.9)
        V = vacuum((0.8, 3.4, 0.75), 0, s=0.85)
        return C, V

    def white_world():
        reset((0.98, 0.98, 0.98))
        plane((200, 200), (0.95, 0.95, 0.95))
        for x in range(-40, 41, 4): box((0.03, 200, 0.005), (0.85, 0.85, 0.88), (x, 0, 0.003))
        for y in range(-20, 101, 4): box((200, 0.03, 0.005), (0.85, 0.85, 0.88), (0, y, 0.003))
        rnd = random.Random(4)
        for k in range(10):
            x = rnd.uniform(-14, 14); y = rnd.uniform(8, 40)
            ball((1.0, 0.1, 1.0), WHITE, (x, y, 3.0 + rnd.uniform(0, 3)))
            text(str(rnd.randint(1, 37)), 0.6, INK, (x, y - 0.1, 3.0 + rnd.uniform(0, 3)), extrude=0.02)
        for k in range(8):
            x = rnd.uniform(-12, 12); y = rnd.uniform(6, 30)
            g = empty("arrow", None, (x, y, rnd.uniform(1, 5))); g.rotation_euler = (0, R(rnd.uniform(0, 360)), 0)
            box((1.6, 0.05, 0.12), INK, (0, 0, 0), g); cone(0.25, 0, 0.4, INK, (0.95, 0, 0), g, rot=(0, R(90), 0), verts=3)

    def lost_man(loc, rot=0, seed=0, beard=0):
        rnd = random.Random(seed)
        P = person("lost", shirt=rnd.choice([(0.5, 0.5, 0.55), (0.3, 0.4, 0.6), (0.55, 0.4, 0.3)]), pants=(0.3, 0.3, 0.35), hat=None,
                   belly=rnd.random() < 0.5, mustache=False, hair=rnd.choice([(0.3, 0.2, 0.1), (0.5, 0.5, 0.5), (0.15, 0.1, 0.05)]), tears=True)
        dw = cyl(0.05, 0.5, WOOD, (0, -0.05, 0), P["hands"][0], rot=(R(90), 0, 0), verts=6)
        wr = box((0.06, 0.3, 0.04), STEEL, (0, -0.1, 0), P["hands"][1])
        if beard:
            box((0.6, 0.12, 0.6), (0.55, 0.5, 0.45), (0, -0.42, -0.1), P["neck"])
            box((0.45, 0.12, 0.9 * beard), (0.62, 0.58, 0.52), (0, -0.44, -0.5 - 0.4 * beard), P["neck"])
            box((0.3, 0.12, 0.7 * beard), (0.7, 0.66, 0.6), (0, -0.46, -1.1 - 0.7 * beard), P["neck"])
        P["root"].location = loc; face(P, rot); return P

    def recliner(loc, rot=0):
        g = empty("recl", None, loc); g.rotation_euler = (0, 0, R(rot))
        box((1.3, 1.2, 0.7), RECL, (0, 0, 0.35), g); box((1.3, 0.4, 1.4), RECL, (0, 0.5, 0.9), g, rot=(R(-12), 0, 0))
        for x in (-0.6, 0.6): box((0.25, 1.2, 0.9), RECL, (x, 0, 0.6), g)
        box((0.35, 0.06, 0.18), INK, (0, -0.08, 1.15), g); box((0.12, 0.07, 0.12), INK, (0, -0.09, 1.15), g)  # bow tie
        for x in (-0.2, 0.2): box((0.1, 0.04, 0.12), INK, (x, -0.06, 1.3), g)
        return g

    def box_carton(loc, s=1.0, open_=True):
        g = empty("carton", None, loc); g.scale = (s, s, s)
        box((2.2, 1.2, 0.5), (0.75, 0.6, 0.4), (0, 0, 0.25), g)
        text("BJÖRKFLÄRG", 0.22, INK, (0, -0.61, 0.28), g, extrude=0.01)
        return g

    # ---------------------------------------------------------------- shots
    if name == "pieces":
        living()
        pile(0.2, 0.6, n=110, seed=1, spread=2.8)
        bc = box_carton((2.6, 1.8, 0), s=0.9)
        D = dale((0, 0, 0), 0); sit_floor(D, (-0.2, 0.2, 0))
        arms(D, f(0.3), l=(40, 30), r=(40, 30)); expr(D, f(0.55), eyes="wide")
        n300 = text("300", 1.0, GOLD, (0.2, 1.5, 2.8), extrude=0.06); appear_at(n300, f(0.6))
        caps3("FLAT-PACK\nBOOKSHELF", "IN HIS\nLIVING ROOM", "THREE HUNDRED\nGODDAMN PIECES", (WOOD, WHITE, GOLD), cuts=(0.28, 0.55))
        cam_key(c, 1, (0, -3.0, 2.0), (0, 1.0, 0.8), lens=26); cam_key(c, N, (0, -6.5, 4.6), (0, 1.2, 0.4), lens=24)

    elif name == "manual":
        living()
        pg = page((0, 0, 1.6), s=1.3, step="1")
        cm = cartoon_man((0, -0.06, 0.15), s=0.55); cm["root"].parent = pg; cm["root"].rotation_euler = (R(-90), 0, 0)
        cm["root"].location = (0.15, -0.9, 0.03)
        sc_ = screw((-0.6, 0.0, 0.05), s=1.5, parent=pg, rot=(0, R(90), 0))
        q = text("?", 0.5, INK, (0.6, 0.5, 0.03), pg, rot=(0, 0, 0));
        for k in range(3):
            K(cm["head"], "rotation_euler", f(0.3) + k * 12, (0, R(8), 0)); K(cm["head"], "rotation_euler", f(0.3) + k * 12 + 6, (0, R(-8), 0))
        nw = text("NO WORDS", 0.3, RED, (0, -0.4, 3.7), extrude=0.03)
        appear_at(nw, f(0.1)); hide_from(nw, f(0.4))
        caps3("THE INSTRUCTIONS", "A LITTLE\nBALD MAN", "SMILING LIKE\nAN ASSHOLE", (WHITE, CMAN, RED), cuts=(0.28, 0.58))
        cam_key(c, 1, (0, -4.2, 1.8), (0, 0, 1.6), lens=30); cam_key(c, N, (0.1, -2.4, 1.5), (0.1, 0, 1.3), lens=32)

    elif name == "booth":
        living()
        C, V = booth()
        bun = [bunny((-1.0 + k * 0.6, 3.1, 0.0), s=0.5, seed=k) for k in range(4)]
        D = dale((0, 0, 0), 150); sit_floor(D, (2.2, 0.4, 0))
        pile(0.6, 0.2, n=50, seed=2, spread=2.0)
        mouth_go(C["mouth"], f(0.45), f(0.9), rate=4); mouth_go(V["mouth"], f(0.5), f(0.95), rate=5)
        mnf = sign("MONDAY NIGHT\nFOOTBALL", (0, 5.8, 3.4), size=(3.6, 0.1, 1.1), color=(0.1, 0.2, 0.5), tsize=0.4)
        appear_at(mnf, f(0.55))
        caps3("THE CAT", "THE VACUUM", "MONDAY NIGHT\nFOOTBALL", (ORANGE, VAC, WHITE), cuts=(0.25, 0.5))
        cam_key(c, 1, (-0.6, -0.8, 2.0), (-0.7, 3.4, 1.6), lens=30); cam_key(c, f(0.25), (0.6, -0.6, 2.0), (0.8, 3.4, 1.7), lens=30)
        cam_key(c, f(0.5), (0.0, -3.0, 2.6), (0.0, 3.2, 1.6), lens=26); cam_key(c, N, (0.0, -3.4, 2.7), (0.0, 3.0, 1.5), lens=26)

    elif name == "screw":
        living()
        C, V = booth()
        pile(0.0, 0.4, n=50, seed=3, spread=2.2)
        D = dale((0, 0, 0), 0); sit_floor(D, (0.0, 1.2, 0))
        sw = screw((0, -0.1, -0.1), s=2.2, parent=D["hands"][1], rot=(R(-90), 0, 0))
        arms(D, f(0.1), r=(80, 10)); expr(D, f(0.1), eyes="normal")
        for fr in range(f(0.3), f(0.7), 8): K(D["arms"][1], "rotation_euler", fr, (R(-80), 0, R(30 if (fr // 8) % 2 else -30)), "CONSTANT")
        mouth_go(C["mouth"], f(0.02), f(0.95), rate=4)
        b1 = bubble("\"WRONG SCREW,\nFOLKS\"", (-1.5, 2.4, 2.3), w=2.2, h=0.8, ts=0.24); appear_at(b1, f(0.08)); hide_from(b1, f(0.5))
        b2 = bubble("\"TOO DAMN\nSTUBBORN\"", (-1.5, 2.4, 2.3), w=2.2, h=0.8, ts=0.24); appear_at(b2, f(0.55))
        wrong = text("WRONG", 0.35, RED, (0.6, 0.6, 2.1), extrude=0.03); appear_at(wrong, f(0.3))
        caps3("THE WRONG\nSCREW", "HE KNOWS IT", "TOO DAMN\nSTUBBORN", (STEEL, WHITE, RED), cuts=(0.33, 0.62))
        cam_key(c, 1, (0.4, -2.6, 2.4), (0.0, 2.0, 1.4), lens=26); cam_key(c, N, (0.2, -3.4, 2.6), (0.0, 2.4, 1.5), lens=26)

    elif name == "upside":
        living()
        C, V = booth()
        pile(-0.6, 0.0, n=40, seed=4, spread=2.0)
        D = dale((-1.4, 0.6, 0), 0)
        bs = bookshelf((1.0, 0.8, 0), 0, s=0.8)
        sh = box((1.0, 0.36, 0.06), WOOD, (1.0, 0.8, 1.2))
        lab = text("THIS SIDE UP", 0.12, RED, (1.0, 0.6, 1.13), rot=(R(180 + 90), 0, 0));
        appear_at(sh, f(0.12), pop=False); appear_at(lab, f(0.12), pop=False)
        bun = [bunny((-1.3 + k * 0.45, 2.9, 0.0), s=0.55, seed=k) for k in range(7)]
        rnd = random.Random(2)
        for k, b in enumerate(bun):
            for fr in range(f(0.4), N, 6):
                K(b, "location", fr, (-1.3 + k * 0.45, 2.75, 0.0 + (0.45 if (fr // 6 + k) % 2 else 0)), "CONSTANT")
        confetti(f(0.45), N, (0, 2.6, 0), n=30, h=3)
        arms(C["root"] if False else D, f(0.2), l=(60, 10), r=(60, 10))
        caps3("FIRST SHELF", "UPSIDE DOWN", "THE DUST BUNNIES\nGO FUCKING WILD", (WOOD, RED, DUST), cuts=(0.2, 0.42))
        cam_key(c, 1, (0.6, -2.2, 2.0), (0.8, 0.8, 1.2), lens=28); cam_key(c, f(0.4), (0.6, -2.2, 2.0), (0.8, 0.8, 1.2), lens=28)
        cam_key(c, f(0.41), (0.0, -0.2, 1.0), (0.0, 3.0, 0.4), lens=24, kind="CONSTANT"); cam_key(c, N, (0.0, 0.4, 0.9), (0.0, 3.0, 0.4), lens=26)

    elif name == "halftime":
        living()
        couch((0, 3.6, 0))
        sign("HALFTIME", (0, 5.8, 3.4), size=(3.0, 0.1, 0.8), color=(0.1, 0.2, 0.5), tsize=0.45)
        bun = []
        for k in range(12):
            r_, c_ = k // 4, k % 4
            b = bunny((-1.2 + c_ * 0.8, 1.6 - r_ * 0.7, 0), s=0.6, hat=True, seed=k); bun.append(b)
            if k == 1:
                cyl(0.2, 0.18, WHITE, (0, -0.3, 0.2), b, rot=(R(90), 0, 0), verts=10)
            if k == 2:
                cone(0.12, 0.03, 0.4, GOLD, (0.18, -0.25, 0.25), b, rot=(R(80), 0, 0), verts=8)
        for k, b in enumerate(bun):
            x0, y0 = b.location[0], b.location[1]
            for j, fr in enumerate(range(1, N, 30)):
                ph = j % 4
                dx = [0, 0.4, 0, -0.4][ph]; dy = [0, 0, 0.4, 0][ph]
                K(b, "location", fr, (x0 + dx, y0 + dy, 0), "LINEAR")
                K(b, "location", fr + 8, (x0 + dx, y0 + dy, 0.15), "LINEAR"); K(b, "location", fr + 16, (x0 + dx, y0 + dy, 0), "LINEAR")
        C, V = booth()
        for o in (C["root"], V["root"]): o.location = (o.location[0] + (-2.4 if o is C["root"] else 2.4), 3.4, 0.75)
        caps3("HALFTIME", "MARCHING\nBAND SHOW", "PRETTY\nDAMN GOOD", (GOLD, RED, WHITE), cuts=(0.25, 0.6))
        cam_key(c, 1, (0, -3.0, 1.4), (0, 1.0, 0.5), lens=26); cam_key(c, N, (0.6, -2.4, 1.0), (0, 1.2, 0.4), lens=28)

    elif name == "climbs":
        living()
        pile(0, 0.2, n=40, seed=5, spread=2.0)
        pg = page((0, 0.4, 0.02), s=1.2, rot=(0, 0, 0))
        cm = cartoon_man((0, 0.4, 0.0), s=0.15)
        K(cm["root"], "location", f(0.1), (0, 0.4, 0.0)); K(cm["root"], "scale", f(0.1), (0.15, 0.15, 0.15))
        K(cm["root"], "location", f(0.45), (0.2, 0.0, 0.0)); K(cm["root"], "scale", f(0.45), (0.75, 0.75, 0.75))
        for fr in range(f(0.1), f(0.45), 6):
            for i, l in enumerate(cm["legs"]): K(l, "rotation_euler", fr, (R(25 if (fr // 6 + i) % 2 else -25), 0, 0))
        D = dale((-1.2, -0.2, 0), -50)
        expr(D, f(0.5), eyes="wide", mouth="flat")
        sil = text("...", 0.5, INK, (0.2, -0.2, 2.2), extrude=0.03); appear_at(sil, f(0.6))
        caps3("OFF THE PAGE", "STILL SMILING", "CREEPY\nAS SHIT", (CMAN, WHITE, RED), cuts=(0.33, 0.6))
        cam_key(c, 1, (0.0, -2.0, 2.4), (0.0, 0.4, 0.2), lens=26); cam_key(c, N, (0.2, -3.2, 1.8), (0.0, 0.2, 1.0), lens=26)

    elif name == "pulled":
        white_world()
        D = dale((0, 0, 0), 0)
        cm = cartoon_man((0.8, 0.4, 0), s=0.75)
        K(D["root"], "location", 1, (-1.0, -6.0, 2.5)); K(D["root"], "location", f(0.35), (0.0, 0.0, 0.0))
        K(D["root"], "rotation_euler", 1, (R(-40), 0, R(-30))); K(D["root"], "rotation_euler", f(0.35), (0, 0, 0))
        arms(D, 1, r=(90, -20)); arms(D, f(0.35), r=(60, -30))
        K(cm["arms"][0], "rotation_euler", 1, (R(-80), 0, 0))
        expr(D, 1, eyes="wide", mouth="huge"); expr(D, f(0.45), eyes="wide", mouth="flat")
        lab = text("FIG. 1", 0.4, INK, (-1.4, 0.5, 2.8), extrude=0.02); appear_at(lab, f(0.5))
        lab2 = text("DALE (1x)", 0.3, INK, (0, -0.4, -0.0), rot=(0, 0, 0), extrude=0.01); appear_at(lab2, f(0.6))
        caps3("INTO THE\nINSTRUCTIONS", "NO WALLS", "EVERYTHING IS\nA DIAGRAM", (INK, (0.4, 0.4, 0.45), RED), cuts=(0.3, 0.55))
        cam_key(c, 1, (0, -7.0, 2.6), (0, 0, 1.4), lens=24); cam_key(c, N, (1.0, -4.6, 2.6), (0.4, 0.5, 1.4), lens=26)

    elif name == "lostmen":
        white_world()
        rnd = random.Random(11)
        men = []
        for k in range(7):
            x = rnd.uniform(-5, 5); y = rnd.uniform(1, 12)
            P = lost_man((x, y, 0), rnd.uniform(-60, 60), seed=k); men.append(P)
            x1 = x + rnd.uniform(-2, 2); y1 = y + rnd.uniform(-2, 2)
            walk(P, 1, N, (x, y, 0), (x1, y1, 0), step=8)
            cry(P, 1, N); expr(P, 1, eyes="closed", mouth="open")
        D = dale((0.4, -1.2, 0), 20)
        expr(D, f(0.4), eyes="wide")
        caps3("LOST MEN", "ONE DOWEL,\nONE TINY WRENCH", "CRYING THEIR\nGODDAMN EYES OUT", (INK, WOOD, (0.3, 0.6, 1.0)), cuts=(0.25, 0.55))
        cam_key(c, 1, (0, -6.0, 2.6), (0, 4, 1.6), lens=26); cam_key(c, N, (1.0, -4.6, 2.3), (0.6, 4, 1.6), lens=28)

    elif name == "stepfour":
        white_world()
        st4 = sign("STEP 4", (0, 2.0, 3.4), size=(2.0, 0.1, 0.8), color=WHITE, tcol=INK, tsize=0.5)
        bd = lost_man((-0.6, 1.0, 0), 0, seed=20, beard=0)
        bbox = []
        for k in range(3):
            o = box((0.5 - k * 0.08, 0.12, 0.6), [(0.55, 0.5, 0.45), (0.65, 0.6, 0.55), (0.75, 0.7, 0.65)][k], (0, -0.44 - k * 0.02, -0.15 - k * 0.55), bd["neck"])
            if k == 2:
                for x in (-0.06, 0.06): box((0.04, 0.03, 0.05), INK, (x, -0.07, 0.15), o)  # the beard's beard has eyes? no: a little beard on the beard
            appear_at(o, f(0.08 + k * 0.12))
        bb2 = box((0.25, 0.12, 0.5), (0.85, 0.82, 0.78), (0, -0.5, -1.6), bd["neck"]); appear_at(bb2, f(0.42))
        cry(bd, 1, N)
        W = person("wife", shirt=(0.85, 0.85, 0.9), pants=(0.85, 0.85, 0.9), hat=None, belly=False, mustache=False, hair=(0.75, 0.55, 0.2))
        W["root"].location = (2.0, 1.6, 0); face(W, -20)
        box((0.8, 0.05, 1.3), WHITE, (0, 0.45, 0.1), W["neck"]); box((0.7, 0.6, 0.12), WHITE, (0, 0.1, 0.82), W["neck"])
        rc = recliner((3.4, 1.8, 0), -20)
        for o in (W["root"], rc): appear_at(o, f(0.55))
        hrt = text("♥", 0.5, RED, (2.7, 1.2, 3.2)) if False else ball((0.3, 0.1, 0.3), RED, (2.7, 1.2, 3.0))
        appear_at(hrt, f(0.65))
        caps3("STEP FOUR", "HIS BEARD\nHAS A BEARD", "WIFE REMARRIED\nA RECLINER", (INK, (0.55, 0.5, 0.45), RECL), cuts=(0.2, 0.52))
        cam_key(c, 1, (-0.6, -3.4, 2.2), (-0.6, 1.0, 1.4), lens=26); cam_key(c, f(0.5), (-0.4, -3.2, 2.0), (-0.6, 1.0, 1.0), lens=26)
        cam_key(c, f(0.51), (1.6, -3.4, 2.4), (2.6, 1.6, 1.4), lens=26, kind="CONSTANT"); cam_key(c, N, (1.8, -2.8, 2.3), (2.7, 1.6, 1.4), lens=28)

    elif name == "points":
        white_world()
        cm = cartoon_man((0.9, 0.6, 0), s=0.8)
        D = dale((-0.7, 0.3, 0), 30)
        for k, fr in enumerate(range(f(0.05), f(0.6), 14)):
            K(cm["arms"][1], "rotation_euler", fr, (0, R([60, 100, 140, 80][k % 4]), 0), "CONSTANT")
        tags = [("THING", (2.2, 2.0, 2.6)), ("OTHER THING", (-1.6, 3.0, 3.2)), ("A DOWEL", (2.6, 3.4, 1.4))]
        for k, (t, loc) in enumerate(tags):
            o = text(t, 0.3, INK, loc, extrude=0.02); appear_at(o, f(0.05 + k * 0.15))
        for fr in range(f(0.62), N, 3):
            K(D["arms"][1], "rotation_euler", fr, (R(-70 + ((fr // 3) % 2) * 10), R(-20), 0), "CONSTANT")
            K(D["arms"][0], "rotation_euler", fr, (R(-70 + ((fr // 3 + 1) % 2) * 10), R(20), 0), "CONSTANT")
        expr(D, f(0.6), eyes="wide", mouth="flat")
        vein = box((0.12, 0.04, 0.12), RED, (0.25, -0.38, 0.55), D["neck"]); appear_at(vein, f(0.7))
        caps3("HE POINTS", "HE SMILES", "SO FUCKING BAD", (INK, CMAN if False else (0.4, 0.4, 0.45), RED), cuts=(0.3, 0.55))
        cam_key(c, 1, (0.2, -4.0, 2.4), (0.2, 0.6, 1.6), lens=26); cam_key(c, N, (-0.2, -2.6, 2.3), (-0.2, 0.4, 1.9), lens=28)

    elif name == "flip":
        white_world()
        ar = empty("exit", None, (0, 3.0, 2.0))
        box((3.2, 0.1, 0.8), RED, (0, 0, 0), ar); cone(0.9, 0, 1.0, RED, (2.1, 0, 0), ar, rot=(0, R(90), 0), verts=3)
        text("FLIP PAGE", 0.4, WHITE, (-0.1, -0.07, 0), ar, extrude=0.02)
        corner = empty("corner", None, (0, 4.0, 0))
        cp = box((6, 0.05, 6), (0.93, 0.93, 0.93), (3, 0, 3), corner)
        K(corner, "rotation_euler", f(0.3), (0, 0, 0)); K(corner, "rotation_euler", f(0.5), (0, R(-160), 0))
        D = dale((-1.0, 1.0, 0), -60)
        walk(D, 1, f(0.25), (-2.0, 0.5, 0), (-0.6, 2.0, 0), step=6)
        arms(D, f(0.28), r=(160, -20))
        # living room far away for the landing
        lr = empty("lr", None, (60, 0, 0))
        plane((20, 20), CARPET, (60, 0, 0.002)); box((20, 0.3, 6), WALL, (60, 5, 3)); couch((60, 3.6, 0))
        C = cat((59.3, 3.4, 0.75), 0, s=0.9); V = vacuum((60.8, 3.4, 0.75), 0, s=0.85)
        D2 = dale((60, 0.6, 0.35), 0); D2["root"].rotation_euler = (R(-88), 0, 0)
        K(D2["root"], "location", f(0.6), (60, 0.6, 4.0)); K(D2["root"], "location", f(0.72), (60, 0.6, 0.35))
        expr(D2, f(0.72), eyes="closed")
        sm = text("*THUD*", 0.5, INK, (60.6, 0.2, 1.6), extrude=0.03); appear_at(sm, f(0.73))
        caps3("THE EXIT", "FLIPS THE\nWHOLE DAMN PAGE", "FACE-FIRST", (RED, INK, WOOD), cuts=(0.22, 0.55))
        cam_key(c, 1, (0, -6.0, 2.6), (0, 2.6, 1.6), lens=24); cam_key(c, f(0.55), (0.6, -7.0, 3.0), (0.6, 2.6, 2.0), lens=24)
        cam_key(c, f(0.56), (60.4, -4.0, 2.6), (60, 1.0, 0.6), lens=26, kind="CONSTANT"); cam_key(c, N, (60.4, -3.4, 2.4), (60, 1.0, 0.6), lens=28)

    elif name == "comeback":
        living()
        C, V = booth()
        pile(0.0, 0.2, n=40, seed=6, spread=2.0)
        D = dale((0, 0, 0), 150); sit_floor(D, (2.4, 0.6, 0))
        mouth_go(V["mouth"], f(0.02), f(0.35), rate=4); mouth_go(C["mouth"], f(0.4), f(0.95), rate=4)
        b1 = bubble("\"WHAT A\nCOMEBACK, JIM\"", (1.6, 2.8, 3.0), w=2.0, h=0.8, ts=0.22); appear_at(b1, f(0.05)); hide_from(b1, f(0.38))
        b2 = bubble("\"...EXCEPT THE\nFAT PART\"", (-1.6, 2.8, 3.0), w=2.0, h=0.8, ts=0.22); appear_at(b2, f(0.6))
        caps3("\"WHAT A\nCOMEBACK, JIM\"", "TAKES IT ALL\nBACK", "EXCEPT THE\nFAT PART", (VAC, ORANGE, WHITE), cuts=(0.38, 0.62))
        cam_key(c, 1, (0.6, -1.2, 2.0), (0.8, 3.4, 1.6), lens=28); cam_key(c, f(0.38), (0.4, -1.4, 2.0), (0.6, 3.4, 1.6), lens=28)
        cam_key(c, f(0.39), (-0.6, -1.2, 2.0), (-0.7, 3.4, 1.6), lens=28, kind="CONSTANT"); cam_key(c, N, (-0.4, -1.6, 2.1), (-0.5, 3.4, 1.5), lens=28)

    elif name == "forty":
        living()
        C, V = booth()
        D = dale((-1.2, 0.6, 0), 30)
        bs = bookshelf((0.8, 0.8, 0), 0, s=0.9)
        K(bs, "scale", 1, (0.9, 0.9, 0.0), "LINEAR"); K(bs, "scale", f(0.6), (0.9, 0.9, 0.9), "LINEAR")
        rnd = random.Random(7)
        for k in range(24):
            o = box((rnd.uniform(0.3, 1.0), 0.2, 0.06), rnd.choice([WOOD, DWOOD]), (0, 0, 0))
            t0 = f(0.05) + k * 3
            fly(o, t0, t0 + 10, (-1.2 + rnd.uniform(-1, 1), 0.2, 0.1), (0.8, 0.8, rnd.uniform(0.2, 2.0)), arc=1.0, spin=720)
            K(o, "scale", t0 + 11, (0, 0, 0), "CONSTANT")
        for fr in range(f(0.05), f(0.6), 2):
            K(D["arms"][0], "rotation_euler", fr, (R(rnd.uniform(-160, 0)), R(rnd.uniform(-40, 40)), 0), "CONSTANT")
            K(D["arms"][1], "rotation_euler", fr, (R(rnd.uniform(-160, 0)), R(rnd.uniform(-40, 40)), 0), "CONSTANT")
        arms(D, f(0.62), l=(0, 10), r=(0, 10)); expr(D, f(0.05), eyes="wide", mouth="huge"); expr(D, f(0.62), eyes="normal", mouth="flat")
        clk = text("0:40", 0.6, GOLD, (-1.0, 1.4, 3.0), extrude=0.04); appear_at(clk, f(0.62))
        shk(f(0.05), f(0.55), amp=0.05)
        caps3("40 SECONDS\nFLAT", "BARE HANDS", "LIKE A\nGODDAMN ANIMAL", (GOLD, SKIN, RED), cuts=(0.3, 0.55))
        cam_key(c, 1, (-0.2, -4.2, 2.4), (-0.2, 0.8, 1.3), lens=26); cam_key(c, N, (-0.2, -3.6, 2.4), (-0.2, 0.8, 1.4), lens=26)

    elif name == "fivescrews":
        living()
        C, V = booth()
        bs = bookshelf((0.8, 1.2, 0), 0, s=0.9)
        D = dale((-1.0, 0.6, 0), 0)
        scs = []
        for k in range(5):
            s_ = screw((-0.9 + k * 0.4, -0.4, 0.05), s=1.3, rot=(R(90), 0, R(k * 30))); scs.append(s_)
            appear_at(s_, f(0.03 + k * 0.04))
        five = text("5", 1.2, RED, (0, -0.3, 1.6), extrude=0.06); appear_at(five, f(0.1)); hide_from(five, f(0.35))
        q = text("*QUIET*", 0.4, INK, (0, 3.0, 2.6), extrude=0.03); appear_at(q, f(0.38)); hide_from(q, f(0.6))
        mouth_go(V["mouth"], f(0.62), f(0.95), rate=6, amt=1.6)
        b = bubble("\"oh, holy\nshit, Jim\"", (1.7, 2.8, 2.9), w=1.8, h=0.8, ts=0.22); appear_at(b, f(0.64))
        expr(D, f(0.2), eyes="wide")
        caps3("5 SCREWS\nLEFT OVER", "THE BOOTH\nGOES QUIET", "HOLY SHIT, JIM", (STEEL, WHITE, RED), cuts=(0.3, 0.6))
        cam_key(c, 1, (-0.1, -2.0, 1.2), (-0.1, -0.4, 0.1), lens=28); cam_key(c, f(0.35), (-0.1, -2.2, 1.4), (-0.1, -0.2, 0.2), lens=28)
        cam_key(c, f(0.36), (0.0, -3.4, 2.4), (0.0, 2.6, 1.4), lens=26, kind="CONSTANT"); cam_key(c, N, (0.6, -2.0, 2.2), (0.8, 3.2, 1.5), lens=28)

    elif name == "fold":
        living()
        C, V = booth()
        bs = bookshelf((0.0, 0.8, 0), 0, s=0.9)
        bk = box((0.18, 0.4, 0.55), BLUE, (0.0, 0.8, 1.45)); appear_at(bk, f(0.05), pop=False)
        D = dale((-1.0, -0.2, 0), 0)
        K(bs, "rotation_euler", f(0.22), (0, 0, 0)); K(bs, "rotation_euler", f(0.34), (R(88), 0, 0))
        K(bs, "scale", f(0.22), (0.9, 0.9, 0.9)); K(bs, "scale", f(0.34), (0.9, 0.9, 0.35))
        K(bk, "location", f(0.22), (0.0, 0.8, 1.45)); K(bk, "location", f(0.34), (0.5, -1.0, 0.3))
        K(D["root"], "location", f(0.25), (-1.0, -0.2, 0)); K(D["root"], "location", f(0.33), (0.0, 1.0, 0.3))
        K(bs, "location", f(0.22), (0.0, 0.8, 0)); K(bs, "location", f(0.34), (0.0, 1.4, 0.55))
        K(D["root"], "rotation_euler", f(0.25), (0, 0, 0)); K(D["root"], "rotation_euler", f(0.33), (R(88), 0, 0))
        expr(D, f(0.33), eyes="wide", mouth="huge")
        bc = box_carton((2.0, 0.0, 0), s=0.9)
        cm = cartoon_man((2.0, 0.0, 0.25), s=0.35); appear_at(cm["root"], f(0.6))
        shk(f(0.33), f(0.45), amp=0.12)
        caps3("ONE BOOK", "FOLDS UP LIKE\nA LAWN CHAIR", "PLANNED THIS\nSHIT ALL ALONG", (BLUE, WOOD, CMAN if False else RED), cuts=(0.2, 0.55))
        cam_key(c, 1, (-0.4, -4.0, 2.4), (-0.2, 0.8, 1.3), lens=26); cam_key(c, f(0.42), (0.2, -4.4, 2.6), (0.0, 0.0, 0.8), lens=24)
        cam_key(c, f(0.45), (3.6, -3.0, 2.8), (0.2, -0.6, 0.5), lens=26, kind="CONSTANT"); cam_key(c, f(0.55), (3.4, -2.8, 2.6), (0.2, -0.6, 0.5), lens=26); cam_key(c, f(0.56), (1.6, -1.6, 1.2), (2.0, 0.0, 0.6), lens=28, kind="CONSTANT"); cam_key(c, N, (1.8, -1.2, 1.1), (2.0, 0.0, 0.7), lens=30)

    elif name == "counting":
        living(bg=(0.95, 0.85, 0.6))
        C, V = booth()
        bc = box_carton((0.0, 0.0, 0), s=0.9)
        D = dale((0, 0, 0), 0)
        walk(D, 1, f(0.3), (-3.0, -0.6, 0), (-1.2, -0.6, 0), step=6)
        K(bc, "location", 1, (-2.0, -0.6, 0), "LINEAR"); K(bc, "location", f(0.3), (-0.2, -0.6, 0), "LINEAR")
        K(bc, "rotation_euler", f(0.35), (0, 0, 0)); K(bc, "rotation_euler", f(0.42), (R(-100), 0, 0))
        rnd = random.Random(9)
        for k in range(40):
            if k % 3 == 0: o = screw((0, 0, 0), s=0.6)
            else: o = box((rnd.uniform(0.4, 1.4), rnd.uniform(0.15, 0.3), 0.06), rnd.choice([WOOD, DWOOD]), (0, 0, 0))
            t0 = f(0.4) + k
            K(o, "scale", 1, (0, 0, 0), "CONSTANT"); K(o, "scale", t0 - 1, (0, 0, 0), "CONSTANT"); K(o, "scale", t0, tuple(o.scale) if False else (1, 1, 1), "CONSTANT")
            fly(o, t0, t0 + 10, (-0.2, -0.3, 0.6), (rnd.uniform(-2.5, 2.5), rnd.uniform(-1.2, 1.4), 0.05), arc=0.8, spin=360)
        face(D, 0, f(0.55)); sit_floor(D, (-1.2, -0.6, 0)) if False else None
        cnt = []
        for k, n_ in enumerate(("ONE.", "TWO.", "THREE.")):
            o = text(n_, 0.4, INK, (-1.2, -1.0, 2.6), extrude=0.03); appear_at(o, f(0.6 + k * 0.12))
            if k < 2: hide_from(o, f(0.6 + (k + 1) * 0.12))
        for fr in range(f(0.6), N, 8): expr(D, fr, mouth="open" if (fr // 8) % 2 else "flat")
        caps3("NEXT MORNING", "EVERY PIECE", "STARTS\nCOUNTING", (GOLD, WOOD, WHITE), cuts=(0.3, 0.58))
        cam_key(c, 1, (-1.0, -6.0, 2.8), (-1.0, 0.6, 1.2), lens=24); cam_key(c, N, (-0.6, -4.4, 2.6), (-0.6, 0.4, 1.0), lens=26)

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
