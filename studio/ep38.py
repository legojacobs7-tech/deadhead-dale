"""Episode 38: The Hibachi."""
import sys, random, math
sys.path.insert(0, "/home/claude/deadhead-dale/studio")

S = ["It's Gary's birthday dinner at a hibachi grill in Laramie, and Dale is sitting way too goddamn close to the grill.",
     "The chef is a seven-foot armadillo in a tall white hat who hasn't said one word all night, and he's been staring at Dale's belly like it's on the fucking menu.",
     "He flips a shrimp at Dale's mouth. It hits him dead in the eye, and the whole table claps like jackasses.",
     "Shrimp two bounces off his forehead. Shrimp three goes down his shirt and lives there now, and it's pissed as hell about it.",
     "The armadillo builds an onion volcano, and it erupts for real. Lava, smoke, the whole damn thing.",
     "Gary orders another Mai Tai while the table's on fire, because Gary doesn't give a shit about anything.",
     "The armadillo shapes the fried rice into a little heart, slides it over to Dale, then cuts it in half with his spatula. Cold as hell.",
     "That's it. Dale grabs a spatula off the next table, and the whole restaurant goes dead quiet, like a goddamn saloon.",
     "Tumbleweeds blow through the parking lot. A waiter hides behind the fish tank, and the fish hide behind him, the chickenshit cowards.",
     "They duel. Spatula against spatula, zucchini flying, sparks everywhere, and some lady filming the whole thing sideways like a dumbass.",
     "The armadillo flips an egg forty feet up. It hatches on the way down, and the chick lands on Dale's head and calls him a fat-ass.",
     "Dale flips a shrimp right back. It sails over the parking lot, across Wyoming, and into a hot tub in Nebraska, and the guy in there is pissed.",
     "The armadillo finally speaks. Deep voice. He says, nobody's ever thrown one back, you sweaty bastard.",
     "He takes off his tall white hat and puts it on Dale's head, and the whole restaurant loses their shit.",
     "Now Dale works the grill on weekends, and he hits every customer right in the eye, every goddamn time.",
     "Gary still doesn't tip. He says the onion volcano was mediocre, the cheap-ass weasel.",
     "The shrimp in Dale's shirt finally moves out, and leaves a note: you smell like soy sauce and failure, dickhead.",
     "Next year, Gary books his birthday at the same place, and Dale walks in, sits down, and scoots his chair right up to the grill."]

SHOTS = [(i, n) for i, n in enumerate(["grill", "armadillo", "eye", "shirt", "volcano", "maitai", "heart", "grab", "tumble",
                                       "duel", "egg", "nebraska", "speaks", "hat", "weekends", "tip", "note", "nextyear"])]

SFX = {"grill": [(0.05, "sizzle", 0.5), (0.75, "party", 0.3)],
       "armadillo": [(0.1, "steps", 0.35), (0.7, "chomp", 0.4)],
       "eye": [(0.15, "boing", 0.4), (0.45, "splat", 0.6), (0.7, "applause", 0.4)],
       "shirt": [(0.08, "boing", 0.35), (0.4, "slide", 0.35), (0.8, "squeak", 0.4)],
       "volcano": [(0.1, "sizzle", 0.4), (0.4, "volcano", 0.9), (0.75, "gasp", 0.35)],
       "maitai": [(0.1, "glass", 0.25), (0.45, "burp", 0.35), (0.8, "rimshot", 0.35)],
       "heart": [(0.15, "sizzle", 0.35), (0.6, "chomp", 0.4), (0.82, "trombone", 0.35)],
       "grab": [(0.2, "spatclang", 0.5), (0.5, "scratch", 0.45)],
       "tumble": [(0.02, "westwind", 0.7), (0.62, "glass", 0.2)],
       "duel": [(0.08, "spatclang", 0.8), (0.35, "spatclang", 0.7), (0.62, "spatclang", 0.7), (0.85, "camera", 0.3)],
       "egg": [(0.05, "whoosh", 0.35), (0.38, "chick", 0.8), (0.7, "thud", 0.3)],
       "nebraska": [(0.05, "whoosh", 0.35), (0.42, "whoosh", 0.3), (0.62, "splat", 0.6), (0.85, "honk", 0.0)],
       "speaks": [(0.1, "gasp", 0.3), (0.85, "rimshot", 0.3)],
       "hat": [(0.25, "tada", 0.4), (0.6, "applause", 0.5), (0.8, "party", 0.35)],
       "weekends": [(0.1, "sizzle", 0.4), (0.4, "splat", 0.55), (0.75, "splat", 0.5)],
       "tip": [(0.1, "cha", 0.35), (0.55, "buzz", 0.35)],
       "note": [(0.05, "squeak", 0.35), (0.35, "steps", 0.25), (0.6, "slam", 0.35)],
       "nextyear": [(0.05, "party", 0.25), (0.45, "steps", 0.35), (0.85, "sizzle", 0.45)]}
SFX["nebraska"] = [(0.05, "whoosh", 0.35), (0.42, "whoosh", 0.3), (0.62, "splat", 0.6), (0.8, "sob", 0.3)]

WOOD = (0.55, 0.32, 0.16); DWOOD = (0.32, 0.18, 0.09); STEEL = (0.72, 0.74, 0.78); DSTEEL = (0.35, 0.36, 0.4)
RED = (0.85, 0.12, 0.1); GOLD = (0.95, 0.75, 0.15); PINK = (1.0, 0.55, 0.45); SHRIMP = (1.0, 0.5, 0.35)
ARM = (0.62, 0.55, 0.48); ARMD = (0.45, 0.4, 0.35); LAVA = (1.0, 0.35, 0.05); ONION = (0.95, 0.92, 0.8)
RICE = (0.97, 0.9, 0.6); GARYSH = (0.25, 0.45, 0.25); SUNSET = (0.95, 0.5, 0.2); SAND = (0.85, 0.65, 0.4)
TEAL = (0.1, 0.6, 0.75); ZUC = (0.2, 0.55, 0.2); NIGHT = (0.05, 0.06, 0.14); WALL = (0.55, 0.12, 0.1)


def build(name, N):
    import bpy
    from kit import (reset, person, cam_key, arms, walk, expr, talk, face, appear_at, hide_from, K, box, ball, mat,
                     cyl, cone, plane, text, empty, R, WHITE, BLACK, SKIN, BOOT, BROWN, MOUTH, sign, confetti, sparks,
                     flames, cry)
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

    # ---------------------------------------------------------------- characters / props
    def dale(loc=(0, 0, 0), rot=0, hat="dale"):
        D = person("dale", hat=hat); D["root"].location = loc; face(D, rot); return D

    def chefhat(parent, loc=(0, 0, 0.75), s=1.0):
        h = empty("chefhat", parent, loc); h.scale = (s, s, s)
        cyl(0.36, 0.9, WHITE, (0, 0, 0.45), h, verts=12); ball((0.95, 0.95, 0.4), WHITE, (0, 0, 0.95), h, sub=2)
        cyl(0.38, 0.12, (0.85, 0.85, 0.85), (0, 0, 0.05), h, verts=12)
        return h

    def gary(loc, rot=0, party=True):
        G = person("gary", shirt=GARYSH, pants=(0.4, 0.35, 0.3), hat=None, belly=False, mustache=False, hair=(0.6, 0.6, 0.6))
        box((0.5, 0.05, 0.08), BLACK, (0, -0.42, 0.42), G["neck"])
        if party:
            ph = empty("ph", G["neck"], (0, 0, 0.8)); cone(0.25, 0.0, 0.6, (0.2, 0.5, 0.95), (0, 0, 0.3), ph, verts=10)
            ball((0.12, 0.12, 0.12), GOLD, (0, 0, 0.62), ph)
        G["root"].location = loc; face(G, rot); return G

    def guest(loc, rot=0, seed=0):
        rnd = random.Random(seed)
        P = person("guest", shirt=rnd.choice([(0.3, 0.5, 0.8), (0.7, 0.3, 0.6), (0.85, 0.7, 0.3), (0.3, 0.6, 0.4)]),
                   pants=(0.25, 0.25, 0.3), hat=None, belly=rnd.random() < 0.4, mustache=rnd.random() < 0.3,
                   hair=rnd.choice([(0.2, 0.12, 0.05), (0.85, 0.7, 0.3), (0.1, 0.1, 0.1), (0.6, 0.3, 0.15)]),
                   skin=rnd.choice([SKIN, (0.7, 0.48, 0.32), (0.95, 0.75, 0.6)]))
        P["root"].location = loc; face(P, rot); return P

    def armadillo(loc, rot=0, s=1.25, hat=True):
        P = person("arm", shirt=WHITE, pants=BLACK, skin=ARM, hat=None, belly=False, mustache=False, hair=None)
        nk = P["neck"]
        box((0.42, 0.6, 0.36), ARM, (0, -0.55, 0.22), nk)               # snout
        box((0.16, 0.08, 0.12), (0.25, 0.2, 0.18), (0, -0.86, 0.26), nk)  # nose
        for x in (-0.3, 0.3): box((0.16, 0.08, 0.34), ARMD, (x, 0.05, 0.85), nk, rot=(0, R(x * 40), 0))  # ears
        for k in range(4): box((0.92, 0.12, 0.2), ARMD, (0, 0.18 + k * 0.03, 0.55 - k * 0.16), nk)  # head bands
        for k in range(5): box((1.0, 0.18, 0.16), ARMD, (0, 0.3, 0.75 - k * 0.18), P["torso"])  # shell bands on back
        cone(0.12, 0.02, 0.9, ARMD, (0, 0.45, -0.25), P["torso"], rot=(R(-120), 0, 0), verts=6)  # tail
        for x in (-0.16, 0.16): box((0.08, 0.04, 0.05), BLACK, (x, -0.38, 0.42), nk)  # beady eyes
        box((0.08, 0.3, 0.03), (0.4, 0.3, 0.3), (0.5, -0.1, 0.8), P["torso"])  # jacket buttons-ish
        mo = box((0.24, 0.03, 0.03), (0.2, 0.05, 0.05), (0, -0.83, 0.1), nk); mo["_s"] = (0.24, 0.03, 0.03)
        P["amouth"] = mo
        if hat: P["chefhat"] = chefhat(nk, (0, 0, 0.72))
        P["root"].location = loc; P["root"].scale = (s, s, s); face(P, rot); return P

    def spatula(parent=None, loc=(0, 0, 0), rot=(0, 0, 0), s=1.0):
        g = empty("spat", parent, loc); g.rotation_euler = rot; g.scale = (s, s, s)
        cyl(0.04, 0.45, (0.1, 0.1, 0.1), (0, 0, 0.22), g, verts=6)
        box((0.32, 0.02, 0.42), STEEL, (0, 0, -0.2), g)
        return g

    def shrimp(loc=(0, 0, 0), s=1.0, parent=None, angry=False):
        g = empty("shrimp", parent, loc); g.scale = (s, s, s)
        for k in range(5):
            a = R(-30 + k * 45)
            box((0.14 - k * 0.015, 0.14, 0.12 - k * 0.012), SHRIMP, (math.cos(a) * 0.18, 0, math.sin(a) * 0.18), g, rot=(0, -a, 0))
        cone(0.08, 0.0, 0.14, (0.95, 0.35, 0.25), (-0.12, 0, 0.18), g, rot=(0, R(-60), 0), verts=4)  # tail
        for x in (0.2, 0.26): box((0.035, 0.03, 0.05), BLACK, (x, -0.07, -0.02), g)
        if angry:
            for x in (0.18, 0.28): box((0.07, 0.02, 0.015), BLACK, (x, -0.08, 0.04), g, rot=(0, R(25 if x < 0.2 else -25), 0))
        return g

    def grilltable(loc=(0, 0, 0)):
        g = empty("hib", None, loc)
        box((4.6, 1.6, 0.9), DWOOD, (0, 0, 0.45), g)
        box((3.6, 1.2, 0.06), DSTEEL, (0, 0, 0.93), g)
        box((4.6, 0.6, 0.06), WOOD, (0, 1.05, 0.9), g)       # diner ledge
        box((0.6, 1.6, 0.06), WOOD, (2.0, 0, 0.92), g)
        return g

    def restaurant(bg=(0.2, 0.08, 0.06)):
        reset(bg)
        plane((60, 60), (0.35, 0.22, 0.14))
        box((30, 0.3, 8), WALL, (0, 9, 4)); box((0.3, 30, 8), WALL, (-10, 0, 4)); box((0.3, 30, 8), WALL, (10, 0, 4))
        for x in range(-9, 10, 3): box((0.25, 0.32, 8), DWOOD, (x, 8.95, 4))
        sign("HIBACHI HOUSE", (0, 8.8, 6.0), size=(5.6, 0.1, 1.0), color=BLACK, tcol=GOLD, tsize=0.6)
        sign("LARAMIE, WY", (0, 8.8, 4.9), size=(3.0, 0.1, 0.5), color=RED, tcol=WHITE, tsize=0.32)
        for k, x in enumerate((-6, -3, 3, 6)):
            ball((0.7, 0.7, 0.9), (1.0, 0.25, 0.2), (x, 7.5, 5.8)); cyl(0.02, 1.4, BLACK, (x, 7.5, 7.0), verts=4)
        # a second table in the background
        box((4.6, 1.6, 0.9), DWOOD, (-6.5, 5.5, 0.45)); box((3.6, 1.2, 0.06), DSTEEL, (-6.5, 5.5, 0.93))

    def seat(P, loc):
        P["root"].location = loc
        for lp in P["legs"]: lp.rotation_euler = (R(85), 0, 0)
        box((0.7, 0.7, 0.08), (0.15, 0.1, 0.08), (loc[0], loc[1], 0.5))
        for dx in (-0.25, 0.25): box((0.06, 0.06, 0.5), BLACK, (loc[0] + dx, loc[1], 0.25))

    # standard: grill at y=0, diners behind at y=1.5 facing camera (-y), chef on the right end facing -x
    def scene(dale_y=1.2, chef=True, extra=True, gary_on=True):
        restaurant()
        grilltable((0, 0, 0))
        D = dale((0, 0, 0), 0); seat(D, (0.4, dale_y, 0))
        G = gary((0, 0, 0), 0) if gary_on else None
        if G: seat(G, (-0.9, 1.6, 0))
        gs = []
        if extra:
            for k, x in enumerate((-2.0, 1.7)):
                P = guest((0, 0, 0), 0, seed=k + 3); seat(P, (x, 1.6, 0)); gs.append(P)
        A = armadillo((2.9, 0.0, 0), -90) if chef else None
        return D, G, A, gs

    def chef_flip(A, f0, f1, rate=6):
        for fr in range(f0, f1, rate):
            K(A["arms"][1], "rotation_euler", fr, (R(-70 if (fr // rate) % 2 else -30), 0, 0), "CONSTANT")

    def smoke(f0, f1, origin, n=6, seed=2, col=(0.55, 0.55, 0.55), size=0.5):
        rnd = random.Random(seed)
        for k in range(n):
            o = ball((size, size, size), col, origin); ox, oy, oz = origin
            K(o, "scale", 1, (0, 0, 0), "CONSTANT")
            for fr in range(f0 + k * 7, f1, 40):
                x0 = ox + rnd.uniform(-0.3, 0.3)
                K(o, "location", fr, (x0, oy, oz), "LINEAR"); K(o, "scale", fr, (0.2, 0.2, 0.2), "LINEAR")
                K(o, "location", fr + 39, (x0 + rnd.uniform(-0.5, 0.5), oy, oz + 2.5), "LINEAR"); K(o, "scale", fr + 39, (1.2, 1.2, 1.2), "LINEAR")
                K(o, "scale", fr + 40, (0, 0, 0), "CONSTANT")

    def fire(f0, f1, x0, x1, y0, y1, z=0.96, n=12, seed=3, h=(0.35, 0.9)):
        rnd = random.Random(seed)
        for i in range(n):
            x = rnd.uniform(x0, x1); y = rnd.uniform(y0, y1)
            col = rnd.choice([(1, 0.45, 0.05), (1, 0.75, 0.1), (0.95, 0.2, 0.05)])
            hh = rnd.uniform(*h) * 0.6; o = cone(rnd.uniform(0.07, 0.14), 0, hh, col, (x, y, z + hh / 2), verts=6)
            K(o, "scale", 1, (0, 0, 0), "CONSTANT"); K(o, "scale", f0 - 1, (0, 0, 0), "CONSTANT")
            for fr in range(f0, f1, 4):
                K(o, "scale", fr, (1, 1, rnd.uniform(0.6, 1.4)), "LINEAR")

    def onion_volcano(loc, s=1.0):
        g = empty("onion", None, loc); g.scale = (s, s, s)
        for k in range(4):
            r = 0.45 - k * 0.09
            cyl(r, 0.12, ONION, (0, 0, 0.06 + k * 0.12), g, verts=12); cyl(r - 0.08, 0.13, (0.8, 0.75, 0.6), (0, 0, 0.06 + k * 0.12), g, verts=12)
        return g

    def tumbleweed(loc, s=1.0):
        g = empty("tw", None, loc); g.scale = (s, s, s)
        for k in range(6): box((0.9, 0.05, 0.05), SAND, (0, 0, 0), g, rot=(R(k * 30), R(k * 50), R(k * 20)))
        ball((0.8, 0.8, 0.8), SAND, (0, 0, 0), g).display_type = "WIRE"
        return g

    def phone_lady(loc, rot=0, seed=11):
        P = guest(loc, rot, seed=seed)
        ph = empty("ph", P["hands"][1], (0, -0.1, 0.05)); box((0.35, 0.04, 0.2), BLACK, (0, 0, 0), ph)
        arms(P, 1, r=(85, 10)); return P

    def fishtank(loc, s=1.0):
        g = empty("tank", None, loc); g.scale = (s, s, s)
        box((2.4, 0.9, 0.9), DWOOD, (0, 0, 0.45), g)
        for x in (-1.2, 1.2):
            for y in (-0.45, 0.45): box((0.05, 0.05, 1.2), (0.7, 0.85, 0.9), (x, y, 1.5), g)
        box((2.45, 0.95, 0.05), (0.7, 0.85, 0.9), (0, 0, 2.1), g)
        box((2.36, 0.05, 1.2), (0.35, 0.65, 0.85), (0, 0.43, 1.55), g)
        fish = []
        for k in range(4):
            fg = empty("fish", g, (-0.8 + k * 0.5, -0.2, 1.4 + (k % 2) * 0.4))
            ball((0.35, 0.12, 0.22), [GOLD, (1, 0.5, 0.1), (0.2, 0.5, 0.9), (0.9, 0.3, 0.6)][k], (0, 0, 0), fg)
            cone(0.12, 0, 0.18, GOLD, (0.24, 0, 0), fg, rot=(0, R(90), 0), verts=4)
            box((0.04, 0.03, 0.04), BLACK, (-0.1, -0.06, 0.03), fg)
            fish.append(fg)
        return g, fish

    def hottub(loc):
        g = empty("tub", None, loc)
        cyl(1.6, 0.9, (0.45, 0.3, 0.2), (0, 0, 0.45), g, verts=12); cyl(1.4, 0.1, (0.3, 0.7, 0.9), (0, 0, 0.85), g, verts=12)
        return g

    def ticket(loc, label, rot=(0, 0, 0)):
        g = empty("ticket", None, loc); g.rotation_euler = rot
        box((1.2, 0.04, 1.6), WHITE, (0, 0, 0), g)
        for i, ln in enumerate(label.split("\n")):
            text(ln, 0.16, BLACK, (0, -0.04, 0.6 - i * 0.22), g, extrude=0.005)
        return g

    # ---------------------------------------------------------------- shots
    if name == "grill":
        D, G, A, gs = scene(dale_y=1.05, chef=False)
        sizz = []
        for k in range(8):
            sizz.append(box((0.12, 0.12, 0.08), (0.9, 0.9, 0.9), (-1.2 + k * 0.35, -0.1, 1.0)))
        smoke(1, N, (0.3, -0.1, 1.0), n=5, col=(0.92, 0.92, 0.92), size=0.2)
        expr(D, f(0.55), eyes="wide"); arms(D, f(0.55), l=(30, 25), r=(30, 25))
        hot = text("HOT", 0.35, (1, 0.4, 0.1), (0.4, -0.2, 2.6), extrude=0.03); appear_at(hot, f(0.65))
        caps3("GARY'S\nBIRTHDAY", "HIBACHI,\nLARAMIE", "WAY TOO\nGODDAMN CLOSE", (GOLD, WHITE, RED), cuts=(0.28, 0.58))
        cam_key(c, 1, (0, -6.5, 3.4), (0, 1.0, 1.8), lens=24); cam_key(c, N, (0.4, -3.6, 2.4), (0.4, 0.8, 1.7), lens=28)

    elif name == "armadillo":
        D, G, A, gs = scene(dale_y=1.05)
        K(A["neck"], "rotation_euler", f(0.45), (0, 0, 0)); K(A["neck"], "rotation_euler", f(0.55), (R(-20), 0, R(-25)))
        expr(D, f(0.6), eyes="wide")
        sp = spatula(A["hands"][1], (0, -0.1, -0.1), rot=(R(-30), 0, 0))
        menu = sign("MENU:\nDALE'S BELLY", (1.2, -1.0, 2.6), size=(2.2, 0.08, 0.8), color=WHITE, tcol=RED, tsize=0.28)
        appear_at(menu, f(0.72))
        caps3("THE CHEF", "A 7-FOOT\nARMADILLO", "LIKE IT'S ON THE\nFUCKING MENU", (WHITE, ARM, RED), cuts=(0.2, 0.55))
        cam_key(c, 1, (-0.2, -4.2, 3.2), (2.6, 0.0, 2.6), lens=24); cam_key(c, f(0.6), (0.6, -3.0, 3.1), (2.8, 0.0, 2.8), lens=26)
        cam_key(c, f(0.61), (0.6, -3.2, 2.2), (0.4, 1.0, 1.3), lens=28, kind="CONSTANT"); cam_key(c, N, (0.5, -2.6, 2.0), (0.4, 1.0, 1.3), lens=30)

    elif name == "eye":
        D, G, A, gs = scene(dale_y=1.05)
        sp = spatula(A["hands"][1], (0, -0.1, -0.1), rot=(R(-30), 0, 0))
        chef_flip(A, f(0.05), f(0.25))
        s1 = shrimp((2.3, 0, 1.1), s=0.9); fly(s1, f(0.15), f(0.42), (2.3, 0, 1.1), (0.25, 0.65, 2.5), arc=1.2, spin=720)
        hide_from(s1, f(0.44))
        st = shrimp((0.25, 0.62, 2.47), s=0.6, parent=None); appear_at(st, f(0.44), pop=False)
        expr(D, f(0.43), eyes="closed", mouth="open")
        for P in [G] + gs:
            for fr in range(f(0.6), N, 6):
                arms(P, fr, l=(60, -20 if (fr // 6) % 2 else 0), r=(60, 20 if (fr // 6) % 2 else 0))
        caps3("SHRIMP ONE", "DEAD IN THE EYE", "CLAPPING LIKE\nJACKASSES", (SHRIMP, WHITE, GOLD), cuts=(0.3, 0.58))
        cam_key(c, 1, (0.8, -4.8, 2.8), (1.0, 0.6, 1.8), lens=24); cam_key(c, f(0.4), (0.4, -2.5, 2.4), (0.3, 0.8, 2.1), lens=30)
        cam_key(c, N, (0.0, -5.0, 2.8), (0.0, 1.0, 1.8), lens=24)

    elif name == "shirt":
        D, G, A, gs = scene(dale_y=1.05)
        sp = spatula(A["hands"][1], (0, -0.1, -0.1), rot=(R(-30), 0, 0))
        chef_flip(A, f(0.03), f(0.45), rate=8)
        s2 = shrimp((2.3, 0, 1.1), s=0.9); fly(s2, f(0.05), f(0.2), (2.3, 0, 1.1), (0.4, 0.6, 2.8), arc=1.0, spin=540)
        K(s2, "location", f(0.32), (-1.5, -1.0, 0.1), "LINEAR")
        s3 = shrimp((2.3, 0, 1.1), s=0.9); appear_at(s3, f(0.3), pop=False)
        fly(s3, f(0.3), f(0.45), (2.3, 0, 1.1), (0.4, 0.55, 2.2), arc=0.9, spin=360)
        hide_from(s3, f(0.47))
        expr(D, f(0.18), eyes="closed"); expr(D, f(0.3), eyes="normal"); expr(D, f(0.47), eyes="wide", mouth="open")
        peek = shrimp((0, -0.42, -0.05), s=0.55, parent=D["neck"], angry=True); peek.rotation_euler = (0, R(-90), 0)
        appear_at(peek, f(0.62))
        mad = text("#@!%", 0.28, RED, (0.4, 0.2, 2.6), extrude=0.02); appear_at(mad, f(0.75))
        caps3("SHRIMP TWO:\nFOREHEAD", "SHRIMP THREE:\nLIVES THERE NOW", "PISSED\nAS HELL", (SHRIMP, WHITE, RED), cuts=(0.28, 0.6))
        cam_key(c, 1, (0.6, -4.0, 2.7), (0.6, 0.6, 2.0), lens=26); cam_key(c, f(0.55), (0.5, -3.0, 2.5), (0.4, 0.9, 2.0), lens=28)
        cam_key(c, N, (0.45, -1.8, 2.3), (0.4, 1.0, 2.05), lens=32)

    elif name == "volcano":
        D, G, A, gs = scene(dale_y=1.05)
        sp = spatula(A["hands"][1], (0, -0.1, -0.1), rot=(R(-30), 0, 0))
        ov = onion_volcano((1.0, -0.1, 0.96), s=1.3); appear_at(ov, f(0.08))
        lav = []
        rnd = random.Random(5)
        for k in range(16):
            o = ball((0.22, 0.22, 0.22), LAVA if k % 2 else (1, 0.7, 0.1), (1.0, -0.1, 1.6))
            K(o, "scale", 1, (0, 0, 0), "CONSTANT"); K(o, "scale", f(0.38) - 1, (0, 0, 0), "CONSTANT"); K(o, "scale", f(0.38), (1, 1, 1), "CONSTANT")
            fly(o, f(0.38), f(0.38) + rnd.randint(18, 34), (1.0, -0.1, 1.6), (1.0 + rnd.uniform(-2.5, 2.5), rnd.uniform(-1.0, 0.6), 0.98), arc=rnd.uniform(1.5, 3))
        fire(f(0.42), N, -1.6, 1.6, -0.45, 0.35, n=14, seed=4)
        smoke(f(0.4), N, (1.0, -0.1, 1.8), n=8, col=(0.3, 0.3, 0.3), size=0.8)
        for P in [D, G] + gs: expr(P, f(0.45), eyes="wide", mouth="open")
        shk(f(0.38), f(0.55), amp=0.12)
        caps3("ONION VOLCANO", "IT ERUPTS\nFOR REAL", "THE WHOLE\nDAMN THING", (ONION, LAVA, WHITE), cuts=(0.3, 0.62))
        cam_key(c, 1, (1.0, -3.0, 2.2), (1.0, 0.0, 1.3), lens=28); cam_key(c, N, (0.6, -5.6, 3.2), (0.4, 0.4, 1.8), lens=24)

    elif name == "maitai":
        D, G, A, gs = scene(dale_y=1.05)
        fire(2, N, -1.7, 1.7, -0.5, 0.4, n=16, seed=6)
        mt = empty("mt", G["hands"][1], (0, -0.12, -0.05))
        cyl(0.13, 0.35, (1.0, 0.55, 0.15), (0, 0, 0.17), mt, verts=10); cone(0.18, 0, 0.12, (0.95, 0.3, 0.6), (0, 0, 0.42), mt, verts=8)
        box((0.02, 0.02, 0.4), (0.2, 0.8, 0.3), (0.06, 0, 0.4), mt, rot=(0, R(20), 0))
        arms(G, 1, r=(60, 0)); K(G["arms"][1], "rotation_euler", f(0.4), (R(-60), 0, 0)); K(G["arms"][1], "rotation_euler", f(0.5), (R(-140), 0, 0))
        K(G["arms"][1], "rotation_euler", f(0.7), (R(-140), 0, 0)); K(G["arms"][1], "rotation_euler", f(0.78), (R(-60), 0, 0))
        expr(G, f(0.1), eyes="closed"); expr(D, 1, eyes="wide", mouth="open")
        bub = sign("\"ANOTHER\nMAI TAI\"", (-0.9, 1.0, 3.6), size=(1.8, 0.08, 0.9), color=WHITE, tcol=BLACK, tsize=0.26); appear_at(bub, f(0.06)); hide_from(bub, f(0.4))
        caps3("ANOTHER\nMAI TAI", "TABLE'S\nON FIRE", "GARY DOESN'T\nGIVE A SHIT", ((1.0, 0.55, 0.15), LAVA, GARYSH if False else (0.6, 0.95, 0.6)), cuts=(0.3, 0.58))
        cam_key(c, 1, (-0.8, -3.4, 2.6), (-0.8, 1.3, 2.0), lens=26); cam_key(c, N, (-0.9, -2.4, 2.5), (-0.9, 1.6, 2.2), lens=30)

    elif name == "heart":
        D, G, A, gs = scene(dale_y=1.05)
        sp = spatula(A["hands"][1], (0, -0.1, -0.1), rot=(R(-30), 0, 0))
        hg = empty("heart", None, (1.6, -0.1, 0.98))
        lft = empty("hl", hg, (0, 0, 0)); rgt = empty("hr", hg, (0, 0, 0))
        for side, par in ((-1, lft), (1, rgt)):
            ball((0.5, 0.5, 0.12), RICE, (side * 0.18, 0.08, 0.04), par)
            box((0.42, 0.42, 0.1), RICE, (side * 0.08, -0.12, 0.04), par, rot=(0, 0, R(side * 45)))
        appear_at(hg, f(0.12))
        K(hg, "location", f(0.3), (1.6, -0.1, 0.98)); K(hg, "location", f(0.5), (0.4, 0.5, 0.98))
        K(lft, "location", f(0.62), (0, 0, 0)); K(lft, "location", f(0.7), (-0.35, 0, 0))
        K(rgt, "location", f(0.62), (0, 0, 0)); K(rgt, "location", f(0.7), (0.35, 0, 0))
        K(A["arms"][1], "rotation_euler", f(0.55), (R(-40), 0, 0)); K(A["arms"][1], "rotation_euler", f(0.6), (R(-100), 0, 0)); K(A["arms"][1], "rotation_euler", f(0.63), (R(-20), 0, 0))
        expr(D, f(0.45), eyes="wide", mouth="open"); expr(D, f(0.66), eyes="normal", mouth="flat")
        cry_t = text("💔", 0.3, RED, (0.4, 0.5, 1.6)) if False else None
        caps3("A LITTLE\nHEART", "CUT IN HALF", "COLD AS HELL", (PINK, WHITE, (0.6, 0.85, 1.0)), cuts=(0.4, 0.68))
        cam_key(c, 1, (1.2, -2.6, 2.6), (1.1, 0.2, 1.0), lens=28); cam_key(c, N, (0.5, -2.0, 2.4), (0.4, 0.5, 1.2), lens=30)

    elif name == "grab":
        D, G, A, gs = scene(dale_y=1.05)
        sp = spatula(A["hands"][1], (0, -0.1, -0.1), rot=(R(-30), 0, 0))
        ds = spatula(None, (-1.4, 1.3, 1.0), rot=(R(90), 0, 0));
        K(ds, "location", f(0.15), (-1.4, 1.3, 1.0)); K(ds, "location", f(0.25), (0.9, 0.7, 2.4))
        K(ds, "rotation_euler", f(0.25), (0, 0, 0))
        K(D["root"], "location", f(0.12), (0.4, 1.05, 0)); K(D["root"], "location", f(0.2), (0.4, 1.05, 0.6))
        for lp in D["legs"]: K(lp, "rotation_euler", f(0.12), (R(85), 0, 0)); K(lp, "rotation_euler", f(0.2), (0, 0, 0))
        arms(D, f(0.18), r=(10, 10)); arms(D, f(0.26), r=(170, 20))
        expr(D, f(0.2), eyes="normal", mouth="flat")
        for P in [G] + gs: expr(P, f(0.35), eyes="wide")
        K(A["neck"], "rotation_euler", f(0.4), (0, 0, 0)); K(A["neck"], "rotation_euler", f(0.5), (0, 0, R(-20)))
        q = text("*DEAD QUIET*", 0.4, WHITE, (0.4, -0.4, 3.6), extrude=0.03); appear_at(q, f(0.45))
        caps3("THAT'S IT.", "*DEAD QUIET*", "LIKE A GODDAMN\nSALOON", (RED, WHITE, SAND), cuts=(0.25, 0.55))
        cam_key(c, 1, (0.8, -3.6, 2.6), (0.6, 1.0, 2.0), lens=26); cam_key(c, f(0.6), (1.0, -4.8, 3.0), (0.6, 0.8, 2.2), lens=24)
        cam_key(c, N, (1.6, -5.6, 2.2), (1.2, 0.6, 2.4), lens=22)

    elif name == "tumble":
        restaurant()
        # parking lot far away at x=40
        plane((40, 40), (0.3, 0.3, 0.33), (40, 0, 0.01))
        for x in range(28, 54, 4): box((0.15, 4.0, 0.01), WHITE, (x, 3, 0.02))
        box((200, 0.2, 80), (0.98, 0.62, 0.35), (40, 30, 20)); box((40, 40, 0.1), (0.85, 0.65, 0.4), (40, 40, -0.05))
        box((14, 0.3, 4), WALL, (40, 10, 2)); sign("HIBACHI HOUSE", (40, 9.8, 3.2), size=(5.0, 0.1, 0.9), color=BLACK, tcol=GOLD, tsize=0.5)
        cars = [(32, 6, (0.2, 0.4, 0.8)), (44, 6, (0.8, 0.8, 0.8))]
        for x, y, col in cars:
            box((2.0, 4.0, 1.0), col, (x, y, 0.6)); box((1.8, 2.0, 0.7), (0.3, 0.4, 0.5), (x, y + 0.2, 1.4))
        for k in range(3):
            tw = tumbleweed((30, 0.5 + k * 1.6, 0.5), s=0.8 + 0.2 * k)
            K(tw, "location", 1, (33 - k * 3, 0.5 + k * 1.6, 0.5), "LINEAR"); K(tw, "location", f(0.5), (47 - k * 3, 0.5 + k * 1.6, 0.5), "LINEAR")
            K(tw, "rotation_euler", 1, (0, 0, 0), "LINEAR"); K(tw, "rotation_euler", f(0.5), (0, R(900), 0), "LINEAR")
        # fish tank inside
        tk, fish = fishtank((5.0, 3.0, 0), s=1.0)
        W = guest((5.0, 3.75, 0.05), 0, seed=21)
        box((0.85, 0.05, 1.2), WHITE, (0, 0.42, 0.25), W["torso"])
        expr(W, f(0.55), eyes="wide")
        for k, fg in enumerate(fish):
            K(fg, "location", f(0.6), tuple(fg.location)); K(fg, "location", f(0.72), (-0.2 + (k % 2) * 0.4, 0.38, 1.1 + k * 0.25))
        caps3("TUMBLEWEEDS", "THE WAITER HIDES", "CHICKENSHIT\nCOWARDS", (SAND, WHITE, GOLD), cuts=(0.48, 0.7))
        cam_key(c, 1, (40, -4.5, 1.5), (40, 3, 1.2), lens=24); cam_key(c, f(0.5), (40, -4.0, 1.4), (40, 3, 1.2), lens=24)
        cam_key(c, f(0.51), (2.6, -2.6, 2.4), (5.0, 2.8, 1.5), lens=24, kind="CONSTANT"); cam_key(c, N, (3.0, -2.0, 2.4), (5.0, 2.8, 1.5), lens=26)

    elif name == "duel":
        restaurant(bg=SUNSET)
        grilltable((0, 0, 0))
        sun = ball((4, 0.1, 4), (1.0, 0.8, 0.3), (0, 8.7, 4.0))
        D = dale((-1.6, -0.9, 0), -90 + 180)
        A = armadillo((1.8, -0.9, 0), -90)
        face(D, 90); face(A, -90)
        sd = spatula(D["hands"][1], (0, -0.1, -0.1)); sa = spatula(A["hands"][0], (0, -0.1, -0.1))
        rnd = random.Random(9)
        for fr in range(f(0.05), f(0.85), 6):
            up = (fr // 6) % 2
            K(D["arms"][1], "rotation_euler", fr, (R(-100 if up else -40), R(-30), 0), "CONSTANT")
            K(A["arms"][0], "rotation_euler", fr, (R(-40 if up else -100), R(30), 0), "CONSTANT")
        for k in range(10):
            z = box((0.1, 0.32, 0.1), ZUC, (0, -0.5, 2.0)); K(z, "scale", 1, (0, 0, 0), "CONSTANT")
            t0 = f(0.1) + k * 5; K(z, "scale", t0 - 1, (0, 0, 0), "CONSTANT"); K(z, "scale", t0, (1, 1, 1), "CONSTANT")
            fly(z, t0, t0 + 20, (0.1, -0.9, 2.0), (rnd.uniform(-5, 5), rnd.uniform(-0.5, 3), 0.1), arc=rnd.uniform(1, 3), spin=600)
        for k in range(4): sparks(f(0.1) + k * 12, f(0.1) + k * 12 + 10, (0.1, -0.9, 2.2), n=10, seed=k)
        L = phone_lady((-3.6, 1.6, 0), 0, seed=12); face(L, 30)
        cam_key(c, 1, (0, -7.0, 2.4), (0, 0, 2.0), lens=24); cam_key(c, f(0.6), (0.2, -5.6, 2.3), (0.1, -0.9, 2.0), lens=26)
        cam_key(c, f(0.61), (-2.0, -2.6, 2.3), (-3.6, 1.6, 2.0), lens=28, kind="CONSTANT"); cam_key(c, N, (-2.4, -2.2, 2.3), (-3.6, 1.6, 2.1), lens=30)
        caps3("THEY DUEL", "ZUCCHINI\nFLYING", "LIKE A\nDUMBASS", (SUNSET, ZUC, WHITE), cuts=(0.3, 0.64))

    elif name == "egg":
        restaurant(bg=SUNSET)
        grilltable((0, 0, 0))
        D = dale((-1.4, -0.9, 0), 90)
        A = armadillo((1.8, -0.9, 0), -90)
        sa = spatula(A["hands"][0], (0, -0.1, -0.1))
        egg = ball((0.3, 0.3, 0.4), WHITE, (1.0, -0.9, 1.8), sub=2)
        K(egg, "location", f(0.05), (1.0, -0.9, 1.8)); K(egg, "location", f(0.3), (0.0, -0.9, 14.0)); K(egg, "location", f(0.55), (-1.4, -0.9, 3.4))
        hide_from(egg, f(0.4))
        ch = empty("chick", None, (0, -0.9, 9.0))
        ball((0.4, 0.4, 0.4), (1.0, 0.9, 0.2), (0, 0, 0), ch, sub=2); ball((0.28, 0.28, 0.28), (1.0, 0.9, 0.2), (0, -0.05, 0.3), ch, sub=2)
        cone(0.06, 0, 0.12, (1, 0.5, 0.1), (0, -0.18, 0.28), ch, rot=(R(90), 0, 0), verts=4)
        for x in (-0.07, 0.07): box((0.04, 0.03, 0.05), BLACK, (x, -0.15, 0.36), ch)
        shells = []
        for k in range(2):
            sh = ball((0.3, 0.3, 0.2), WHITE, (0, 0, -0.2 + k * 0.45), ch, sub=1); shells.append(sh)
        appear_at(ch, f(0.4), pop=False)
        K(ch, "location", f(0.4), (-0.4, -0.9, 9.0)); K(ch, "location", f(0.58), (-1.4, -0.9, 3.25))
        for sh in shells: hide_from(sh, f(0.5))
        eggt = text("40 FEET", 0.5, WHITE, (0, -0.9, 6.0), extrude=0.03); appear_at(eggt, f(0.15)); hide_from(eggt, f(0.38))
        bub = sign("\"FAT-ASS\"", (-0.3, -1.4, 2.4), size=(1.6, 0.08, 0.5), color=WHITE, tcol=BLACK, tsize=0.3); appear_at(bub, f(0.72))
        expr(D, f(0.58), eyes="wide", mouth="open")
        caps3("40 FEET UP", "IT HATCHES", "CALLS HIM\nA FAT-ASS", (WHITE, (1.0, 0.9, 0.2), RED), cuts=(0.3, 0.62))
        cam_key(c, 1, (0.2, -6.0, 2.6), (0.4, -0.9, 2.6), lens=24); cam_key(c, f(0.2), (0.2, -8.0, 3.0), (0.2, -0.9, 9.0), lens=22)
        cam_key(c, f(0.45), (-0.8, -6.0, 4.0), (-0.8, -0.9, 6.0), lens=22); cam_key(c, N, (0.6, -3.6, 3.6), (-1.4, -0.9, 3.0), lens=28)

    elif name == "nebraska":
        reset((0.55, 0.78, 0.98))
        plane((400, 400), (0.62, 0.7, 0.35))
        rnd = random.Random(3)
        for k in range(30): cone(rnd.uniform(2, 5), 0, rnd.uniform(2, 6), (0.55, 0.5, 0.45), (rnd.uniform(-60, 60), rnd.uniform(20, 120), 1))
        signw = sign("WELCOME TO\nNEBRASKA", (6, 40, 2.4), size=(4.0, 0.15, 1.6), color=(0.15, 0.35, 0.2), tsize=0.5)
        sw = sign("LEAVING\nWYOMING", (-10, 10, 2.4), size=(3.6, 0.15, 1.6), color=(0.5, 0.3, 0.15), tsize=0.5)
        sh = shrimp((0, 0, 4), s=1.6)
        K(sh, "location", 1, (-20, 0, 6), "LINEAR"); K(sh, "location", f(0.6), (6, 46, 1.6), "LINEAR")
        K(sh, "rotation_euler", 1, (0, 0, 0), "LINEAR"); K(sh, "rotation_euler", f(0.6), (R(1440), 0, 0), "LINEAR")
        tub = hottub((6, 46, 0))
        P = guest((6, 46, 0.2), 0, seed=31); P["root"].location = (6, 46, -0.2)
        stache = box((0.42, 0.07, 0.11), BROWN, (0, -0.42, 0.2), P["neck"])
        hide_from(sh, f(0.62))
        for k in range(10):
            d = box((0.15, 0.15, 0.15), (0.3, 0.7, 0.9), (6, 46, 1.0)); K(d, "scale", 1, (0, 0, 0), "CONSTANT")
            K(d, "scale", f(0.6) - 1, (0, 0, 0), "CONSTANT"); K(d, "scale", f(0.6), (1, 1, 1), "CONSTANT")
            fly(d, f(0.6), f(0.6) + 16, (6, 46, 1.0), (6 + rnd.uniform(-2, 2), 46 + rnd.uniform(-2, 2), 0.2), arc=1.5)
        expr(P, f(0.64), eyes="wide", mouth="huge"); arms(P, f(0.66), l=(170, 30), r=(170, 30))
        ps = sign("\"WHAT THE\nHELL?!\"", (6, 44.5, 3.6), size=(2.2, 0.08, 0.9), color=WHITE, tcol=RED, tsize=0.3); appear_at(ps, f(0.7))
        caps3("RIGHT BACK", "ACROSS WYOMING", "A HOT TUB\nIN NEBRASKA", (SHRIMP, SAND, (0.4, 0.85, 1.0)), cuts=(0.2, 0.45))
        cam_key(c, 1, (-24, -8, 8), (-18, 2, 6), lens=26); cam_key(c, f(0.45), (-2, 20, 10), (4, 40, 3), lens=26)
        cam_key(c, N, (6, 40.5, 2.6), (6, 46, 1.4), lens=28)

    elif name == "speaks":
        D, G, A, gs = scene(dale_y=1.05)
        sp = spatula(A["hands"][1], (0, -0.1, -0.1), rot=(R(-30), 0, 0))
        mouth_go(A["amouth"], f(0.3), f(0.95), rate=5, amt=4.0)
        bub = sign("\"NOBODY'S EVER\nTHROWN ONE BACK\"", (2.1, -0.7, 1.75), size=(2.2, 0.08, 0.8), color=WHITE, tcol=BLACK, tsize=0.22, rot=(0, 0, R(-30)))
        appear_at(bub, f(0.35))
        bub2 = sign("\"...YOU SWEATY\nBASTARD.\"", (2.1, -0.75, 1.75), size=(2.2, 0.08, 0.8), color=WHITE, tcol=RED, tsize=0.24, rot=(0, 0, R(-30)))
        hide_from(bub, f(0.7)); appear_at(bub2, f(0.7))
        for P in [D, G] + gs: expr(P, f(0.25), eyes="wide", mouth="open")
        caps3("HE FINALLY\nSPEAKS", "DEEP VOICE", "YOU SWEATY\nBASTARD", (WHITE, ARM, RED), cuts=(0.2, 0.4))
        cam_key(c, 1, (-0.6, -4.4, 3.0), (2.4, 0.0, 2.6), lens=24); cam_key(c, N, (0.4, -3.0, 3.0), (2.7, 0.0, 2.8), lens=26)

    elif name == "hat":
        D, G, A, gs = scene(dale_y=1.05)
        hide_from(A["chefhat"], f(0.2))
        hh = chefhat(None, (2.6, 0, 3.8)); appear_at(hh, f(0.2), pop=False)
        K(hh, "location", f(0.22), (2.6, 0, 3.8)); K(hh, "location", f(0.42), (0.4, 1.05, 2.85))
        hide_from(D["hat"], f(0.42))
        arms(A, f(0.2), l=(10, 10), r=(150, 10)); arms(A, f(0.4), r=(100, 10))
        for P in [D, G] + gs: expr(P, f(0.55), eyes="wide", mouth="huge"); arms(P, f(0.58), l=(170, 25), r=(170, 25))
        confetti(f(0.55), N, (0.4, 1.0, 0), n=40, h=5)
        caps3("THE TALL\nWHITE HAT", "ON DALE'S HEAD", "LOSES\nTHEIR SHIT", (WHITE, GOLD, RED), cuts=(0.3, 0.55))
        cam_key(c, 1, (1.4, -3.6, 3.0), (1.4, 0.6, 2.6), lens=26); cam_key(c, N, (0.4, -4.4, 2.9), (0.4, 1.0, 2.0), lens=24)

    elif name == "weekends":
        restaurant()
        grilltable((0, 0, 0))
        D = dale((2.9, 0.0, 0), -90, hat=None); chefhat(D["neck"], (0, 0, 0.72))
        sd = spatula(D["hands"][1], (0, -0.1, -0.1), rot=(R(-30), 0, 0))
        we = sign("WEEKEND CHEF:\nDALE", (2.9, 1.8, 3.5), size=(2.4, 0.08, 0.8), color=RED, tcol=WHITE, tsize=0.28)
        cust = []
        for k, x in enumerate((-1.6, -0.3, 1.0)):
            P = guest((0, 0, 0), 0, seed=40 + k); seat(P, (x, 1.6, 0)); cust.append(P)
        for k, P in enumerate(cust):
            t0 = f(0.15 + k * 0.25)
            s = shrimp((2.3, 0, 1.1), s=0.8); appear_at(s, t0, pop=False)
            fly(s, t0, t0 + 14, (2.3, 0, 1.2), (P["root"].location[0] - 0.15, 1.15, 2.5), arc=1.0, spin=540)
            expr(P, t0 + 14, eyes="closed", mouth="open")
        chef_flip(D, f(0.1), f(0.85), rate=7)
        caps3("WEEKENDS", "RIGHT IN\nTHE EYE", "EVERY\nGODDAMN TIME", (GOLD, SHRIMP, WHITE), cuts=(0.25, 0.55))
        cam_key(c, 1, (0.8, -6.4, 3.2), (1.3, 0.6, 2.0), lens=22); cam_key(c, N, (0.6, -5.6, 3.0), (1.1, 0.8, 2.0), lens=22)

    elif name == "tip":
        D, G, A, gs = scene(dale_y=1.05, extra=False)
        tk = ticket((-0.9, 0.8, 1.6), "HIBACHI HOUSE\n\nFOOD  $212.00\nTIP     $0.00\n\nTOTAL $212.00", rot=(R(-15), 0, 0))
        tk.scale = (0.8, 0.8, 0.8); appear_at(tk, f(0.08))
        zero = text("$0.00", 0.45, RED, (-0.9, 0.5, 2.7), extrude=0.03); appear_at(zero, f(0.25))
        talk(G, f(0.45), f(0.85))
        bub = sign("\"VOLCANO WAS\nMEDIOCRE\"", (-0.9, 0.3, 2.75), size=(1.7, 0.08, 0.7), color=WHITE, tcol=BLACK, tsize=0.22); appear_at(bub, f(0.45))
        hide_from(zero, f(0.45))
        expr(D, f(0.5), eyes="closed")
        caps3("STILL\nDOESN'T TIP", "\"MEDIOCRE\"", "CHEAP-ASS\nWEASEL", (GARYSH if False else (0.6, 0.95, 0.6), WHITE, RED), cuts=(0.35, 0.65))
        cam_key(c, 1, (-0.8, -2.6, 2.6), (-0.9, 1.0, 2.0), lens=28); cam_key(c, N, (-0.6, -3.4, 2.7), (-0.6, 1.2, 2.2), lens=26)

    elif name == "note":
        D, G, A, gs = scene(dale_y=1.05, extra=False)
        sh = shrimp((0.5, 0.75, 2.2), s=0.7, angry=True)
        bag = box((0.2, 0.1, 0.16), (0.4, 0.25, 0.12), (0.18, -0.05, -0.15), sh)
        K(sh, "location", f(0.05), (0.45, 0.72, 2.3)); K(sh, "location", f(0.2), (0.6, 0.3, 1.0))
        K(sh, "location", f(0.35), (1.4, 0.2, 1.0), "LINEAR"); K(sh, "location", f(0.55), (3.6, 0.2, 1.0), "LINEAR")
        hide_from(sh, f(0.56))
        nt = ticket((0.6, 0.2, 1.5), "YOU SMELL LIKE\nSOY SAUCE\nAND FAILURE,\n\nDICKHEAD.", rot=(R(-10), 0, 0)); appear_at(nt, f(0.62))
        nt.scale = (1.0, 1.0, 1.0)
        expr(D, f(0.7), eyes="closed", mouth="flat"); sniff = text("*SNIFF*", 0.3, WHITE, (0.4, 0.6, 3.1), extrude=0.02); appear_at(sniff, f(0.85))
        caps3("MOVES OUT", "LEAVES A NOTE", "DICKHEAD.", (SHRIMP, WHITE, (0.4, 0.25, 0.1)), cuts=(0.3, 0.58))
        cam_key(c, 1, (0.6, -2.2, 2.6), (0.5, 0.8, 2.0), lens=28); cam_key(c, f(0.6), (1.2, -2.6, 2.2), (1.6, 0.4, 1.2), lens=28)
        cam_key(c, f(0.61), (0.6, -3.0, 2.4), (0.6, 0.3, 1.6), lens=28, kind="CONSTANT"); cam_key(c, N, (0.6, -2.6, 2.3), (0.6, 0.3, 1.6), lens=28)

    elif name == "nextyear":
        restaurant()
        grilltable((0, 0, 0))
        G = gary((0, 0, 0), 0); seat(G, (-0.9, 1.6, 0))
        A = armadillo((2.9, 0.0, 0), -90)
        ny = text("NEXT YEAR", 0.6, GOLD, (0, 6.0, 4.6), extrude=0.04); appear_at(ny, f(0.03)); hide_from(ny, f(0.3))
        seat_ = empty("chair", None, (0.4, 2.2, 0))
        box((0.7, 0.7, 0.08), (0.15, 0.1, 0.08), (0, 0, 0.5), seat_)
        for dx in (-0.25, 0.25): box((0.06, 0.06, 0.5), BLACK, (dx, 0, 0.25), seat_)
        D = dale((-4.0, 2.2, 0), -90)
        walk(D, f(0.05), f(0.42), (-4.0, 2.4, 0), (0.4, 2.4, 0), step=6)
        face(D, -90, f(0.42)); face(D, 0, f(0.46))
        K(D["root"], "location", f(0.46), (0.4, 2.4, 0)); K(D["root"], "location", f(0.55), (0.4, 2.2, 0))
        for lp in D["legs"]: K(lp, "rotation_euler", f(0.5), (0, 0, 0)); K(lp, "rotation_euler", f(0.55), (R(85), 0, 0))
        for o in (D["root"], seat_):
            K(o, "location", f(0.62), tuple(o.location) if o is seat_ else (0.4, 2.2, 0))
        K(seat_, "location", f(0.62), (0.4, 2.2, 0)); K(seat_, "location", f(0.9), (0.4, 1.05, 0))
        K(D["root"], "location", f(0.62), (0.4, 2.2, 0)); K(D["root"], "location", f(0.9), (0.4, 1.05, 0))
        for fr in range(f(0.62), f(0.9), 5): expr(D, fr, mouth="open" if (fr // 5) % 2 else "flat")
        expr(D, f(0.9), mouth="flat")
        scoot = text("*SCOOT*", 0.35, WHITE, (1.4, 1.0, 2.4), extrude=0.03); appear_at(scoot, f(0.68))
        caps3("NEXT YEAR", "SAME PLACE", "RIGHT UP\nTO THE GRILL", (GOLD, WHITE, RED), cuts=(0.3, 0.6))
        cam_key(c, 1, (-1.0, -6.0, 3.2), (-1.0, 1.6, 1.8), lens=24); cam_key(c, N, (0.4, -4.0, 2.6), (0.4, 0.8, 1.6), lens=26)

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
