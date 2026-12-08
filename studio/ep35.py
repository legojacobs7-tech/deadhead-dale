"""Episode 35: The Paint Counter."""
import sys, random, math
sys.path.insert(0, "/home/claude/deadhead-dale/studio")

S = ["Dale's at the home store in Pensacola, and all he wants is plain goddamn beige.",
     "The paint chip wall has four thousand beiges, and every one has a name like Whispering Oat.",
     "Whispering Oat actually whispers. Sandy Regret is crying. Muted Biscuit tells him to fuck off.",
     "The guy at the paint counter is a mole in tiny glasses who loves his mixing machine more than his own kids.",
     "Dale hands him a chip. The mole says, that's not beige, that's Tuesday Afternoon, you uncultured ass.",
     "The mole hits shake, and the shaker grabs Dale too. Ninety seconds, full speed. Holy shit.",
     "He comes out beige. All of him. Mustache, belly, boots. Whispering Oat, top to bottom.",
     "He leans on a wall outside and disappears completely. A guy staples a Lost Dog poster right to his face.",
     "An art dealer in a turtleneck slaps a frame around him and ships his beige ass to a gallery in New York.",
     "Rich people stare at him for weeks. One says he's about the emptiness of the American dad, and another one cries, the pretentious dipshit.",
     "Dale sneezes at the big opening. The whole room screams, and the critics call it his best damn work.",
     "He hitchhikes home to Pensacola, and the mole says, well, you're beige now. Isn't that what you wanted, princess?",
     "So Dale paints the living room Whispering Oat, sits on his beige couch, and vanishes.",
     "His dog sits on him. The pizza guy sets the pizza on him. The walls whisper about him, the gossipy bitches.",
     "By the weekend the paint dries a shade darker, and now there's a big fat Dale-shaped spot on the wall.",
     "Dale sighs, grabs his keys and one paint chip, and heads back to the home store."]

SHOTS = [(i, n) for i, n in enumerate(["store", "chips", "talking", "mole", "tuesday", "shake", "beigedale", "wall", "dealer",
                                       "gallery", "sneeze", "princess", "vanish", "dog", "spot", "keys"])]

SFX = {"store": [(0.05, "steps", 0.4), (0.6, "ding", 0.3)],
       "chips": [(0.08, "whoosh", 0.35), (0.7, "gasp", 0.3)],
       "talking": [(0.03, "whispers", 0.6), (0.35, "sob", 0.5), (0.78, "punch", 0.6)],
       "mole": [(0.1, "shaker", 0.35), (0.6, "kiss", 0.5)],
       "tuesday": [(0.45, "buzz", 0.5), (0.88, "rimshot", 0.35)],
       "shake": [(0.05, "shaker", 0.8), (0.4, "shaker", 0.8), (0.84, "crash", 0.5)],
       "beigedale": [(0.05, "tada", 0.4), (0.55, "squeak", 0.4)],
       "wall": [(0.1, "steps", 0.3), (0.6, "staple", 0.8), (0.86, "bark", 0.4)],
       "dealer": [(0.15, "slam", 0.6), (0.5, "whoosh", 0.35), (0.8, "horn", 0.4)],
       "gallery": [(0.0, "gallery", 0.6), (0.85, "sob", 0.4)],
       "sneeze": [(0.08, "sneeze", 0.8), (0.25, "gasp", 0.6), (0.6, "applause", 0.5), (0.7, "camera", 0.4)],
       "princess": [(0.04, "horn", 0.4), (0.88, "kiss", 0.4)],
       "vanish": [(0.04, "roller", 0.7), (0.8, "slide", 0.4)],
       "dog": [(0.04, "bark", 0.5), (0.4, "splat", 0.4), (0.68, "whispers", 0.6)],
       "spot": [(0.65, "trombone", 0.35)],
       "keys": [(0.15, "squeak", 0.3), (0.5, "steps", 0.4), (0.88, "slam", 0.5)]}

BEIGE = (0.86, 0.79, 0.66); DARKB = (0.74, 0.66, 0.52); ORANGE = (0.95, 0.45, 0.05); GOLD = (0.95, 0.75, 0.15); RED = (0.85, 0.12, 0.1)
PINK = (1.0, 0.6, 0.75); MOLEC = (0.3, 0.25, 0.25); LIME = (0.5, 1.0, 0.3); SKY = (0.55, 0.75, 0.95); GALW = (0.96, 0.96, 0.95)
WOODF = (0.6, 0.42, 0.25); BLUEW = (0.35, 0.55, 0.8); NAVY = (0.1, 0.12, 0.25); SILVER = (0.78, 0.8, 0.82); TEAL = (0.2, 0.6, 0.6)


def build(name, N):
    import bpy
    from kit import (reset, person, cam_key, arms, walk, expr, talk, face, appear_at, hide_from, K, box, ball, mat,
                     cyl, cone, plane, text, empty, R, WHITE, BLACK, SKIN, BOOT, BROWN, MOUTH, sign, confetti, sparks,
                     store_interior, outdoor, highway, car, PLAID, cry)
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

    # ---------------------------------------------------------------- characters / props
    def recolor(root, col, keep=((0.02, 0.02, 0.02),)):
        keepm = [mat(k) for k in keep]
        for o in root.children_recursive:
            if o.type in ("MESH", "FONT") and o.data.materials:
                if o.data.materials[0] in keepm: continue
                o.data.materials[0] = mat(col)

    def dale(loc=(0, 0, 0), rot=0, beige=False):
        D = person("dale")
        if beige: recolor(D["root"], BEIGE)
        D["root"].location = loc; face(D, rot)
        return D

    def mole(loc=(0, 0, 0), rot=0, s=1.0):
        g = empty("mole", None, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s, s, s)
        body = empty("mbody", g, (0, 0, 0))
        ball((1.1, 0.95, 1.5), MOLEC, (0, 0, 1.0), body)
        box((0.8, 0.05, 0.9), ORANGE, (0, -0.47, 0.95), body); box((0.3, 0.06, 0.12), WHITE, (0.18, -0.5, 1.25), body)
        arms_ = []
        for x in (-0.55, 0.55):
            a = empty("marm", body, (x, -0.1, 1.3)); box((0.22, 0.22, 0.5), MOLEC, (0, 0, -0.22), a)
            box((0.42, 0.1, 0.3), PINK, (0, -0.05, -0.55), a); arms_.append(a)
        head = empty("mhead", body, (0, -0.1, 1.95))
        ball((0.8, 0.8, 0.65), MOLEC, (0, 0, 0), head)
        cone(0.18, 0.06, 0.35, PINK, (0, -0.48, -0.05), head, rot=(R(90), 0, 0), verts=8)
        for x in (-0.14, 0.14):
            cyl(0.08, 0.03, BLACK, (x, -0.36, 0.1), head, rot=(R(90), 0, 0), verts=10)
            cyl(0.06, 0.035, (0.85, 0.95, 1.0), (x, -0.365, 0.1), head, rot=(R(90), 0, 0), verts=10)
            box((0.03, 0.03, 0.03), BLACK, (x, -0.39, 0.1), head)
        box((0.12, 0.02, 0.02), BLACK, (0, -0.37, 0.12), head)
        mo = box((0.18, 0.04, 0.04), MOUTH, (0, -0.4, -0.22), head); mo["_s"] = (0.18, 0.04, 0.04)
        return dict(root=g, head=head, mouth=mo, arms=arms_, body=body)

    def shaker(loc=(0, 0, 0), s=1.0):
        g = empty("shaker", None, loc); g.scale = (s, s, s)
        box((1.6, 1.2, 0.9), (0.3, 0.32, 0.36), (0, 0, 0.45), g)
        box((1.6, 1.2, 0.3), (0.3, 0.32, 0.36), (0, 0, 2.35), g)
        for x in (-0.7, 0.7): box((0.15, 0.15, 1.6), SILVER, (x, 0.45, 1.6), g)
        plate = empty("plate", g, (0, 0, 0.95)); box((1.1, 0.9, 0.08), SILVER, (0, 0, 0), plate)
        can = cyl(0.35, 0.6, SILVER, (0, 0, 1.3), g, verts=12); box((0.5, 0.02, 0.3), BEIGE, (0, -0.35, 1.3), g)
        box((0.5, 0.05, 0.3), BLACK, (0, -0.62, 0.55), g); text("SHAKE", 0.12, RED, (0, -0.66, 0.55), g, extrude=0.01)
        btn = cyl(0.1, 0.06, RED, (0.55, -0.62, 0.55), g, rot=(R(90), 0, 0), verts=10)
        return dict(root=g, can=can, btn=btn)

    def chip(loc, col, label=None, rot=(0, 0, 0), faceit=False, s=1.0):
        g = empty("chip", None, loc); g.rotation_euler = rot; g.scale = (s, s, s)
        box((1.0, 0.04, 1.5), WHITE, (0, 0, 0), g); box((0.85, 0.05, 0.9), col, (0, 0, 0.2), g)
        if label: text(label, 0.11, BLACK, (0, -0.04, -0.5), g, extrude=0.005)
        out = dict(root=g)
        if faceit:
            for x in (-0.18, 0.18):
                box((0.14, 0.04, 0.14), WHITE, (x, -0.05, 0.35), g); box((0.06, 0.05, 0.07), BLACK, (x, -0.07, 0.34), g)
            mo = box((0.22, 0.04, 0.05), MOUTH, (0, -0.05, 0.05), g); mo["_s"] = (0.22, 0.04, 0.05); out["mouth"] = mo
        return out

    def chip_wall(loc=(0, 6, 0), seed=1):
        g = empty("cw", None, loc)
        box((12, 0.3, 6), (0.95, 0.95, 0.93), (0, 0.2, 3), g)
        sign("PAINT", (0, 0, 6.6), size=(4, 0.15, 1.0), color=ORANGE, tsize=0.7, parent=g)
        rnd = random.Random(seed)
        for i in range(-13, 14):
            for j in range(12):
                b = rnd.uniform(-0.08, 0.08)
                col = (min(1, BEIGE[0] + b + rnd.uniform(-0.03, 0.03)), min(1, BEIGE[1] + b + rnd.uniform(-0.03, 0.03)), min(1, BEIGE[2] + b + rnd.uniform(-0.05, 0.05)))
                box((0.36, 0.05, 0.36), col, (i * 0.43, 0.02, 0.6 + j * 0.43), g)
        return g

    def counter(loc=(0, 3, 0)):
        g = empty("counter", None, loc)
        box((5, 1.2, 1.3), ORANGE, (0, 0, 0.65), g); box((5.2, 1.4, 0.1), (0.9, 0.9, 0.88), (0, 0, 1.35), g)
        sign("PAINT DESK", (0, 2.5, 4.0), size=(3.6, 0.15, 0.8), color=ORANGE, tsize=0.5, parent=g)
        box((8, 0.3, 6), (0.92, 0.9, 0.82), (0, 3.2, 3), g)
        for k in range(8): cyl(0.3, 0.7, SILVER, (-3.5 + k * 1.0, 2.9, 2.6 if k % 2 else 3.4), g, verts=10)
        return g

    def suit(loc=(0, 0, 0), rot=0, seed=0, turtle=False):
        rnd = random.Random(seed)
        if turtle:
            P = person("dealer", shirt=(0.05, 0.05, 0.06), pants=(0.08, 0.08, 0.1), hat=None, belly=False, mustache=False, hair=(0.75, 0.75, 0.75))
            box((0.42, 0.42, 0.25), (0.05, 0.05, 0.06), (0, 0, 0.1), P["neck"])
            for x in (-0.15, 0.15): box((0.18, 0.03, 0.14), BLACK, (x, -0.42, 0.41), P["neck"])
            box((0.12, 0.03, 0.03), BLACK, (0, -0.42, 0.44), P["neck"])
        else:
            P = person("rich", shirt=rnd.choice([(0.1, 0.1, 0.12), NAVY, (0.4, 0.1, 0.2), (0.85, 0.82, 0.75)]), pants=(0.1, 0.1, 0.12),
                       hat=rnd.choice(["tophat", None, None]), belly=rnd.random() < 0.4, mustache=rnd.random() < 0.3,
                       tie=rnd.choice([RED, GOLD, (0.3, 0.5, 0.9)]), hair=rnd.choice([(0.75, 0.75, 0.75), (0.15, 0.1, 0.05), (0.85, 0.7, 0.3)]),
                       tears=True)
        P["root"].location = loc; face(P, rot)
        return P

    def gframe(loc, w=2.4, h=3.6, parent=None):
        g = empty("frame", parent, loc)
        for x in (-w / 2, w / 2): box((0.25, 0.3, h + 0.25), GOLD, (x, 0, h / 2), g)
        for z in (0, h): box((w + 0.25, 0.3, 0.25), GOLD, (0, 0, z), g)
        return g

    def dog(loc=(0, 0, 0), rot=0, s=1.0):
        g = empty("dog", None, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s, s, s)
        DC = (0.6, 0.4, 0.2)
        box((0.5, 0.9, 0.45), DC, (0, 0, 0.55), g)
        for x in (-0.15, 0.15):
            for y in (-0.3, 0.3): box((0.12, 0.12, 0.35), DC, (x, y, 0.18), g)
        hd = empty("dh", g, (0, -0.55, 0.9)); box((0.42, 0.42, 0.4), DC, (0, 0, 0), hd); box((0.25, 0.25, 0.18), (0.45, 0.3, 0.15), (0, -0.25, -0.08), hd)
        ball((0.1, 0.08, 0.08), BLACK, (0, -0.38, 0.0), hd)
        for x in (-0.12, 0.12): box((0.07, 0.04, 0.08), BLACK, (x, -0.21, 0.08), hd)
        for x in (-0.24, 0.24): box((0.1, 0.18, 0.3), (0.35, 0.2, 0.1), (x, 0, 0.05), hd)
        tail = box((0.08, 0.4, 0.08), DC, (0, 0.6, 0.8), g, rot=(R(-30), 0, 0))
        return dict(root=g, tail=tail)

    def living(wall=BLUEW, bg=(0.3, 0.3, 0.32)):
        reset(bg)
        plane((40, 40), WOODF, (0, 0, 0))
        for x in range(-10, 11): box((0.04, 40, 0.01), (0.5, 0.34, 0.2), (x * 0.8, 0, 0.005))
        w = box((20, 0.3, 8), wall, (0, 5.0, 4)); box((0.3, 20, 8), wall, (-6, 0, 4))
        box((3, 2.2, 0.08), (0.7, 0.2, 0.2), (0, 1.0, 0.04))
        door = empty("door", None, (-5.82, 0.5, 0)); box((0.12, 1.6, 3.2), (0.55, 0.3, 0.15), (0, 0.8, 1.6), door)
        ball((0.15, 0.15, 0.15), GOLD, (0.1, 1.4, 1.5), door)
        return w, door

    def couch(loc=(0, 3.6, 0), col=BEIGE):
        g = empty("couch", None, loc)
        box((4.0, 1.4, 0.8), col, (0, 0, 0.4), g); box((4.0, 0.5, 1.6), col, (0, 0.55, 0.8), g)
        for x in (-2.1, 2.1): box((0.4, 1.4, 1.1), col, (x, 0, 0.55), g)
        for x in (-1.0, 1.0): box((1.9, 1.2, 0.25), col, (x, -0.05, 0.9), g)
        return g

    def sit(D, loc):
        D["root"].location = loc
        for lp in D["legs"]: lp.rotation_euler = (R(85), 0, 0)

    # ---------------------------------------------------------------- shots
    if name == "store":
        reset((0.85, 0.85, 0.82))
        store_interior(empty_aisle=False, label="HOME STORE", accent=ORANGE)
        sign("PENSACOLA", (0, 13.6, 5.2), size=(4.4, 0.15, 0.8), color=(0.1, 0.3, 0.6), tsize=0.55)
        D = dale((0, -2.5, 0), 0)
        walk(D, 1, f(0.5), (0, -4.5, 0), (0, -1.5, 0), step=6)
        cb = chip((0.9, -1.7, 1.5), BEIGE, s=0.5); cb["root"].parent = None
        expr(D, f(0.55), eyes="normal")
        caps3("THE HOME STORE", "PENSACOLA", "PLAIN\nGODDAMN BEIGE", (ORANGE, WHITE, BEIGE), cuts=(0.3, 0.55))
        cam_key(c, 1, (0, -11.0, 2.8), (0, 0, 1.8), lens=26); cam_key(c, N, (0.4, -6.0, 2.4), (0, -1.5, 1.9), lens=30)

    elif name == "chips":
        reset((0.85, 0.85, 0.82))
        plane((60, 60), (0.78, 0.78, 0.76))
        chip_wall((0, 6, 0))
        D = dale((0, 2.5, 0), 180)
        tag = sign("WHISPERING\nOAT", (1.5, 5.8, 3.0), size=(1.4, 0.05, 0.7), color=WHITE, tcol=BLACK, tsize=0.22); appear_at(tag, f(0.55))
        n = text("4,000", 1.1, GOLD, (0, 5.5, 4.3), extrude=0.08); appear_at(n, f(0.15))
        caps3("4,000 BEIGES", "EVERY ONE\nHAS A NAME", "WHISPERING\nOAT", (BEIGE, WHITE, BEIGE), cuts=(0.3, 0.55))
        cam_key(c, 1, (0, -3.0, 3.0), (0, 6, 3.0), lens=24); cam_key(c, f(0.55), (0.8, 2.0, 3.0), (1.2, 6, 3.0), lens=26)
        cam_key(c, N, (1.2, 3.4, 3.0), (1.4, 6, 3.0), lens=30)

    elif name == "talking":
        reset((0.85, 0.85, 0.82))
        plane((60, 60), (0.78, 0.78, 0.76))
        box((12, 0.3, 6), (0.95, 0.95, 0.93), (0, 6.2, 3))
        A = chip((-1.3, 5.9, 2.6), (0.88, 0.82, 0.68), "WHISPERING OAT", faceit=True)
        B = chip((0, 5.9, 2.6), (0.84, 0.76, 0.6), "SANDY REGRET", faceit=True)
        C = chip((1.3, 5.9, 2.6), (0.8, 0.72, 0.58), "MUTED BISCUIT", faceit=True)
        mouth_go(A["mouth"], f(0.03), f(0.28), rate=3, amt=1.6)
        ps = text("psst...", 0.25, BLACK, (-1.3, 5.7, 3.6), extrude=0.02); appear_at(ps, f(0.05)); hide_from(ps, f(0.3))
        for x in (-0.2, 0.2):
            for k in range(3):
                t = box((0.05, 0.05, 0.08), (0.3, 0.65, 1.0), (x, 5.8, 2.9), )
                t.parent = None
                K(t, "scale", 1, (0, 0, 0), "CONSTANT"); K(t, "scale", f(0.32), (0.05, 0.05, 0.08), "CONSTANT")
                for fr in range(f(0.32) + k * 4, N, 12):
                    K(t, "location", fr, (x, 5.8, 2.9), "LINEAR"); K(t, "location", fr + 11, (x * 1.6, 5.75, 1.9), "LINEAR")
        K(C["root"], "rotation_euler", f(0.6), (0, 0, 0)); K(C["root"], "rotation_euler", f(0.66), (0, R(12), 0))
        mouth_go(C["mouth"], f(0.66), f(0.92), rate=3, amt=3.0)
        caps3("*WHISPERS*", "*CRYING*", "\"FUCK OFF\"", (BEIGE, (0.4, 0.7, 1.0), RED), cuts=(0.3, 0.62))
        cam_key(c, 1, (-1.3, 3.2, 2.9), (-1.3, 6, 2.7), lens=32); cam_key(c, f(0.3), (-1.0, 3.3, 2.9), (-0.9, 6, 2.7), lens=32)
        cam_key(c, f(0.31), (0, 3.2, 2.9), (0, 6, 2.7), lens=32, kind="CONSTANT"); cam_key(c, f(0.6), (0.3, 3.3, 2.9), (0.3, 6, 2.7), lens=32)
        cam_key(c, f(0.61), (1.3, 3.2, 2.9), (1.3, 6, 2.7), lens=32, kind="CONSTANT"); cam_key(c, N, (1.3, 3.6, 2.9), (1.3, 6, 2.7), lens=34)

    elif name == "mole":
        reset((0.85, 0.85, 0.82))
        plane((60, 60), (0.78, 0.78, 0.76))
        counter((0, 3, 0))
        M = mole((-0.6, 4.6, 0), 0)
        Sk = shaker((1.3, 3.0, 1.4), s=0.7)
        K(M["arms"][1], "rotation_euler", 1, (R(-60), R(-50), 0))
        K(M["root"], "rotation_euler", f(0.45), (0, 0, 0)); K(M["root"], "rotation_euler", f(0.55), (0, 0, R(-35)))
        hearts = []
        for k in range(4):
            h = text("<3", 0.4, RED, (0.6 + k * 0.2, 2.6, 3.2), rot=(R(90), 0, R(90)), extrude=0.04)
            h.rotation_euler = (R(90), 0, 0); appear_at(h, f(0.55 + k * 0.05))
            K(h, "location", f(0.55 + k * 0.05), (0.3 + k * 0.3, 2.6, 3.0)); K(h, "location", N, (0.3 + k * 0.4, 2.6, 4.2))
        ph = empty("kids", None, (-2.0, 2.6, 1.4)); box((0.6, 0.08, 0.5), GOLD, (0, 0, 0.25), ph, rot=(R(-80), 0, 0))
        tg = text("KIDS", 0.12, BLACK, (-2.0, 2.4, 1.48), rot=(0, 0, 0)); appear_at(tg, f(0.6))
        caps3("THE PAINT COUNTER", "A MOLE IN\nTINY GLASSES", "LOVES THE MACHINE\nMORE THAN HIS KIDS", (ORANGE, WHITE, PINK), cuts=(0.25, 0.5))
        cam_key(c, 1, (0, -3.5, 2.8), (0, 4, 2.2), lens=26); cam_key(c, N, (0.2, -1.0, 2.6), (0.2, 4, 2.2), lens=28)

    elif name == "tuesday":
        reset((0.85, 0.85, 0.82))
        plane((60, 60), (0.78, 0.78, 0.76))
        counter((0, 3, 0))
        M = mole((-0.2, 4.4, 0), 0)
        D = dale((0.8, 1.3, 0), 160)
        ch = chip((0, 0, 0), BEIGE, s=0.4); ch["root"].parent = D["hands"][1]; ch["root"].location = (0, -0.1, -0.2)
        arms(D, 1, r=(10, 10)); arms(D, f(0.1), r=(80, 10))
        K(M["arms"][0], "rotation_euler", f(0.2), (0, 0, 0)); K(M["arms"][0], "rotation_euler", f(0.3), (R(-80), 0, 0))
        mouth_go(M["mouth"], f(0.22), f(0.95))
        tu = sign("TUESDAY\nAFTERNOON", (-1.0, 3.6, 3.7), size=(2.2, 0.1, 1.2), color=WHITE, tcol=(0.6, 0.45, 0.3), tsize=0.35); appear_at(tu, f(0.45))
        expr(D, f(0.7), eyes="wide")
        caps3("HANDS HIM\nA CHIP", "\"THAT'S TUESDAY\nAFTERNOON\"", "\"YOU UNCULTURED\nASS\"", (WHITE, (0.9, 0.75, 0.55), RED), cuts=(0.2, 0.62))
        cam_key(c, 1, (-2.6, -2.2, 3.0), (0.6, 3.2, 2.0), lens=22); cam_key(c, N, (-2.3, -1.6, 2.9), (0.5, 3.2, 2.1), lens=23)

    elif name == "shake":
        reset((0.85, 0.85, 0.82))
        plane((60, 60), (0.78, 0.78, 0.76))
        box((14, 0.3, 8), (0.92, 0.9, 0.82), (0, 6.2, 4))
        rig = empty("rig", None, (0, 2.0, 0))
        base = empty("base", rig, (0, 0, 0)); box((2.6, 2.0, 1.0), (0.3, 0.32, 0.36), (0, 0, 0.5), base)
        box((2.6, 2.0, 0.4), (0.3, 0.32, 0.36), (0, 0, 4.3), base)
        for x in (-1.2, 1.2): box((0.2, 0.2, 4.0), SILVER, (x, 0.8, 2.3), base)
        box((0.9, 0.05, 0.5), BLACK, (0, -1.02, 0.55), base); text("SHAKE", 0.2, RED, (0, -1.06, 0.55), base, extrude=0.01)
        D = dale((0, 0, 1.0), 0); D["root"].parent = rig; D["root"].location = (0, 0, 1.0)
        arms(D, 1, l=(0, 60), r=(0, 60))
        M = mole((2.6, 0.8, 0), -40, s=0.9)
        K(M["arms"][0], "rotation_euler", 1, (R(-80), 0, 0)); K(M["arms"][0], "rotation_euler", f(0.06), (R(-40), 0, 0))
        rnd = random.Random(5)
        for fr in range(f(0.08), f(0.9), 1):
            K(rig, "location", fr, (rnd.uniform(-0.18, 0.18), 2.0 + rnd.uniform(-0.1, 0.1), rnd.uniform(0, 0.15)), "CONSTANT")
            K(rig, "rotation_euler", fr, (0, R(rnd.uniform(-4, 4)), 0), "CONSTANT")
            if fr % 3 == 0:
                for i, a in enumerate(D["arms"]): K(a, "rotation_euler", fr, (R(rnd.uniform(-60, 60)), R(rnd.uniform(-70, 70)), 0), "CONSTANT")
        K(rig, "location", f(0.9), (0, 2.0, 0), "CONSTANT"); K(rig, "rotation_euler", f(0.9), (0, 0, 0), "CONSTANT")
        expr(D, f(0.08), eyes="wide", mouth="huge")
        tm = ["0:01", "0:45", "1:30"]
        for k, v in enumerate(tm):
            o = text(v, 0.8, LIME, (-2.2, 1.0, 4.6), extrude=0.06); appear_at(o, f(0.3 + k * 0.17), pop=k == 0)
            if k < 2: hide_from(o, f(0.3 + (k + 1) * 0.17))
        shk(f(0.08), f(0.85), amp=0.12)
        caps3("*SHAKE*", "90 SECONDS,\nFULL SPEED", "HOLY SHIT", (RED, LIME, WHITE), cuts=(0.3, 0.8))
        cam_key(c, 1, (1.2, -4.8, 2.9), (0.3, 2, 2.4), lens=26); cam_key(c, N, (0.7, -4.2, 2.8), (0.1, 2, 2.4), lens=26)

    elif name == "beigedale":
        reset((0.85, 0.85, 0.82))
        plane((60, 60), (0.78, 0.78, 0.76))
        box((14, 0.3, 8), (0.92, 0.9, 0.82), (0, 6.2, 4))
        D = dale((0, 1.5, 0), 0, beige=True)
        for fr in range(1, N, 14): K(D["root"], "rotation_euler", fr, (0, R(5 if (fr // 14) % 2 else -5), 0))
        expr(D, 1, eyes="wide")
        caps3("BEIGE.", "MUSTACHE, BELLY,\nBOOTS", "WHISPERING OAT,\nTOP TO BOTTOM", (BEIGE, BEIGE, BEIGE), cuts=(0.25, 0.68))
        cam_key(c, 1, (0, -5.5, 2.2), (0, 1.5, 1.6), lens=26)
        cam_key(c, f(0.25), (0, -1.0, 3.0), (0, 1.5, 3.0), lens=30)
        cam_key(c, f(0.45), (0, -1.4, 2.0), (0, 1.5, 1.6), lens=30)
        cam_key(c, f(0.65), (0, -1.6, 0.7), (0, 1.5, 0.3), lens=30)
        cam_key(c, N, (0, -6.5, 2.4), (0, 1.5, 1.6), lens=26)

    elif name == "wall":
        reset(SKY)
        outdoor(ground=(0.85, 0.82, 0.7), asphalt=True)
        box((20, 2, 7), BEIGE, (0, 6, 3.5)); box((20.4, 2.4, 0.4), ORANGE, (0, 6, 7.1))
        D = dale((-4, 2, 0), 0, beige=True)
        walk(D, 1, f(0.2), (-4, 2.0, 0), (0, 4.6, 0), step=6)
        K(D["root"], "rotation_euler", f(0.2), (0, 0, 0)); K(D["root"], "rotation_euler", f(0.24), (R(-8), 0, 0))
        G = person("guy", shirt=(0.2, 0.5, 0.3), pants=(0.3, 0.3, 0.35), hat=None, belly=False, mustache=False)
        walk(G, f(0.3), f(0.5), (4, 1.0, 0), (1.0, 3.6, 0), step=6); face(G, 30, f(0.5))
        arms(G, f(0.52), l=(100, 0), r=(100, 0))
        po = empty("poster", D["neck"], (0, -0.48, 0.35))
        box((0.9, 0.03, 1.1), WHITE, (0, 0, 0), po); text("LOST", 0.22, RED, (0, -0.03, 0.32), po, extrude=0.01); text("DOG", 0.22, RED, (0, -0.03, 0.08), po, extrude=0.01)
        box((0.4, 0.02, 0.3), (0.6, 0.4, 0.2), (0, -0.03, -0.25), po)
        appear_at(po, f(0.58), pop=False)
        caps3("LEANS ON\nA WALL", "*GONE*", "LOST DOG,\nRIGHT ON HIS FACE", (BEIGE, WHITE, RED), cuts=(0.25, 0.5))
        cam_key(c, 1, (0, -6.0, 2.4), (-1, 4, 1.8), lens=24); cam_key(c, f(0.5), (0.5, -3.0, 2.3), (0, 4.6, 1.9), lens=28)
        cam_key(c, N, (0.4, -1.0, 2.2), (0, 4.6, 2.0), lens=30)

    elif name == "dealer":
        reset(SKY)
        outdoor(ground=(0.85, 0.82, 0.7), asphalt=True)
        box((20, 2, 7), BEIGE, (0, 6, 3.5)); box((20.4, 2.4, 0.4), ORANGE, (0, 6, 7.1))
        D = dale((0, 4.6, 0), 0, beige=True)
        po = empty("poster", D["neck"], (0, -0.48, 0.35)); box((0.9, 0.03, 1.1), WHITE, (0, 0, 0), po)
        text("LOST", 0.22, RED, (0, -0.03, 0.32), po, extrude=0.01); text("DOG", 0.22, RED, (0, -0.03, 0.08), po, extrude=0.01)
        T = suit((-2.0, 2.5, 0), -30, turtle=True)
        fr_ = gframe((0, 4.5, -0.1), w=2.0, h=3.4); appear_at(fr_, f(0.12))
        arms(T, f(0.1), l=(90, 0), r=(90, 0))
        crate = empty("crate", None, (0, 4.5, 0))
        for x in (-1.25, 1.25): box((0.1, 1.4, 3.8), (0.75, 0.6, 0.35), (x, 0, 1.9), crate)
        box((2.6, 0.1, 3.8), (0.75, 0.6, 0.35), (0, -0.7, 1.9), crate); box((2.6, 1.4, 0.1), (0.75, 0.6, 0.35), (0, 0, 3.8), crate)
        text("FRAGILE\nNEW YORK", 0.35, RED, (0, -0.77, 2.2), crate, extrude=0.01)
        appear_at(crate, f(0.4), pop=False)
        tr = empty("truck", None, (0, 4.5, 0))
        K(tr, "location", f(0.7), (0, 4.5, 0)); K(crate, "location", f(0.7), (0, 4.5, 0)); K(crate, "location", f(0.95), (-25, 4.5, 0), "LINEAR")
        K(D["root"], "location", f(0.69), (0, 4.6, 0)); K(D["root"], "location", f(0.7), (0, 4.6, -30), "CONSTANT")
        K(fr_, "location", f(0.69), (0, 4.5, -0.1)); K(fr_, "location", f(0.7), (0, 4.5, -30), "CONSTANT")
        ny = sign("NEW YORK  ->", (-3.5, 3.0, 4.5), size=(3.0, 0.15, 0.8), color=(0.1, 0.4, 0.2), tsize=0.45); appear_at(ny, f(0.55))
        caps3("A TURTLENECK", "SLAPS A FRAME\nAROUND HIM", "SHIPS HIS\nBEIGE ASS", (WHITE, GOLD, BEIGE), cuts=(0.15, 0.48))
        cam_key(c, 1, (-1.0, -3.5, 2.5), (-0.8, 4, 1.9), lens=24); cam_key(c, N, (-1.5, -5.0, 2.8), (-1.5, 4, 2.0), lens=24)

    elif name in ("gallery", "sneeze"):
        reset(GALW)
        plane((60, 60), WOODF, (0, 0, 0))
        box((20, 0.3, 8), GALW, (0, 6, 4)); box((0.3, 20, 8), GALW, (-7, 0, 4)); box((0.3, 20, 8), GALW, (7, 0, 4))
        gframe((0, 5.7, 0.4), w=2.2, h=3.6)
        box((2.2, 0.8, 0.3), GALW, (0, 5.4, 0.25))
        D = dale((0, 5.3, 0.4), 0, beige=True)
        pl = sign("DALE\nUNTITLED (BEIGE)\n$4,000,000", (2.2, 5.8, 1.7), size=(0.9, 0.05, 0.6), color=WHITE, tcol=BLACK, tsize=0.1)
        rnd = random.Random(3)
        crowd = []
        for k in range(6):
            x = -2.6 + k * 1.05 + rnd.uniform(-0.2, 0.2); y = 1.8 + (k % 2) * 0.9
            P = suit((x, y, 0), 180 + rnd.uniform(-20, 20), seed=k); crowd.append(P)
            if k % 2: box((0.12, 0.12, 0.5), (0.5, 0.05, 0.15), (0, 0, -0.1), P["hands"][1])
        if name == "gallery":
            wk = ["WEEK 1", "WEEK 2", "WEEK 3"]
            for k, d in enumerate(wk):
                o = text(d, 0.6, BLACK, (-4.5, 5.7, 5.0), extrude=0.04); appear_at(o, f(0.03 + k * 0.1), pop=k == 0)
                if k < 2: hide_from(o, f(0.03 + (k + 1) * 0.1))
            talk(crowd[2], f(0.3), f(0.62))
            cry(crowd[4], f(0.68), N)
            caps3("FOR WEEKS", "\"THE EMPTINESS OF\nTHE AMERICAN DAD\"", "PRETENTIOUS\nDIPSHIT", (WHITE, BEIGE, RED), cuts=(0.3, 0.68))
            cam_key(c, 1, (0, -4.5, 3.4), (0, 4, 2.0), lens=24)
            cam_key(c, f(0.3), (2.2, 4.6, 3.0), (-0.5, 2.0, 2.0), lens=24, kind="CONSTANT")
            cam_key(c, f(0.6), (2.0, 4.4, 2.9), (-0.4, 2.0, 2.0), lens=25)
            cam_key(c, f(0.61), (2.5, 4.0, 2.4), (1.4, 1.8, 2.2), lens=26, kind="CONSTANT"); cam_key(c, N, (2.4, 3.8, 2.4), (1.4, 1.8, 2.2), lens=28)
        else:
            expr(D, 1, eyes="normal")
            K(D["neck"], "rotation_euler", f(0.05), (R(-20), 0, 0)); K(D["neck"], "rotation_euler", f(0.1), (R(25), 0, 0)); K(D["neck"], "rotation_euler", f(0.16), (0, 0, 0))
            expr(D, f(0.1), eyes="closed", mouth="huge"); expr(D, f(0.18), eyes="normal", mouth="flat")
            sparks(f(0.1), f(0.25), (0, 4.6, 3.0), n=18, color=(0.8, 0.9, 1.0), spread=2.0)
            for P in crowd:
                K(P["root"], "location", f(0.2), tuple(P["root"].location)); x, y, z = P["root"].location
                K(P["root"], "location", f(0.24), (x, y, 0.8)); K(P["root"], "location", f(0.29), (x, y, 0))
                arms(P, f(0.22), l=(170, 20), r=(170, 20)); expr(P, f(0.22), eyes="wide", mouth="huge")
            st = text("*****", 1.0, GOLD, (0, 4.0, 5.2), extrude=0.06); appear_at(st, f(0.58))
            bw = sign("\"HIS BEST\nDAMN WORK\"", (0, 4.1, 4.2), size=(3.4, 0.1, 1.0), color=WHITE, tcol=BLACK, tsize=0.35); appear_at(bw, f(0.62))
            confetti(f(0.6), N, (0, 3, 0), n=40, h=5)
            shk(f(0.1), f(0.2), amp=0.1)
            caps3("*ACHOO*", "THE WHOLE ROOM\nSCREAMS", "HIS BEST\nDAMN WORK", (WHITE, RED, GOLD), cuts=(0.22, 0.55))
            cam_key(c, 1, (0, 1.6, 2.4), (0, 5.3, 2.5), lens=28); cam_key(c, f(0.2), (0, 1.0, 2.5), (0, 5.3, 2.5), lens=26)
            cam_key(c, f(0.21), (0, -5.0, 3.3), (0, 3.5, 2.4), lens=24, kind="CONSTANT"); cam_key(c, N, (0, -4.0, 3.4), (0, 3.5, 2.8), lens=24)

    elif name == "princess":
        reset(SKY)
        highway()
        D = dale((-8.5, 0, 0), -90, beige=True)
        arms(D, 1, r=(0, 80)); K(D["arms"][1], "rotation_euler", 1, (0, R(-80), R(90)))
        thumb = box((0.08, 0.08, 0.2), BEIGE, (0, 0, -0.95), D["arms"][1])
        sg = sign("PENSACOLA", (-9.5, 1.5, 2.6), size=(2.2, 0.1, 0.6), color=WHITE, tcol=BLACK, tsize=0.35, rot=(0, 0, R(-60)))
        cr = car((-3.5, -30, 0), 0, color=RED)
        K(cr, "location", 1, (-3.5, -30, 0)); K(cr, "location", f(0.3), (-3.5, 1.0, 0))
        M = None
        caps3("HITCHHIKES\nHOME", "\"YOU'RE\nBEIGE NOW\"", "\"PRINCESS\"", (BEIGE, BEIGE, PINK), cuts=(0.32, 0.7))
        cam_key(c, 1, (-6.0, -6.0, 2.2), (-8.5, 1.0, 1.8), lens=26); cam_key(c, f(0.32), (-5.5, -5.0, 2.2), (-7.5, 1.0, 1.6), lens=26)
        # cut to the mole at his counter
        g2 = empty("set2", None, (0, 200, 0))
        fl = plane((30, 30), (0.78, 0.78, 0.76), (0, 0, 0.02), parent=g2)
        cn = counter((0, 3, 0)); cn.parent = g2
        Mo = mole((0, 4.4, 0), 0); Mo["root"].parent = g2
        Dd = dale((-1.6, 1.3, 0), 200, beige=True); Dd["root"].parent = g2
        K(Mo["arms"][1], "rotation_euler", f(0.62), (0, 0, 0)); K(Mo["arms"][1], "rotation_euler", f(0.7), (R(-60), R(-30), 0))
        mouth_go(Mo["mouth"], f(0.36), f(0.95))
        cam_key(c, f(0.33), (3.2, 199.5, 2.8), (-0.4, 204.4, 2.3), lens=26, kind="CONSTANT"); cam_key(c, N, (2.9, 200.0, 2.7), (-0.4, 204.4, 2.3), lens=28)

    elif name == "vanish":
        w, door = living(wall=BLUEW)
        paint = box((0.01, 0.32, 7.9), BEIGE, (-10, 4.96, 4))
        K(paint, "location", f(0.04), (-10, 4.96, 4)); K(paint, "scale", f(0.04), (1, 1, 1))
        K(paint, "location", f(0.35), (0, 4.96, 4)); K(paint, "scale", f(0.35), (2000, 1, 1))
        D = dale((-3.0, 3.8, 0), 0, beige=True)
        rl = empty("roller", D["hands"][1], (0, 0, -0.1)); cyl(0.04, 1.4, (0.8, 0.8, 0.8), (0, 0, 0.6), rl, verts=6)
        cyl(0.15, 0.6, BEIGE, (0, 0, 1.3), rl, rot=(0, R(90), 0), verts=10)
        face(D, 180)
        walk(D, f(0.04), f(0.35), (-3.0, 3.8, 0), (3.0, 3.8, 0), step=6)
        arms(D, f(0.04), r=(170, 0))
        couch((0, 3.6, 0), BEIGE)
        K(D["root"], "location", f(0.4), (3.0, 3.8, 0)); K(D["root"], "rotation_euler", f(0.4), (0, 0, R(180)))
        K(D["root"], "location", f(0.52), (0.0, 3.4, 0.0)); K(D["root"], "rotation_euler", f(0.52), (0, 0, 0))
        hide_from(rl, f(0.42))
        for lp in D["legs"]: K(lp, "rotation_euler", f(0.52), (0, 0, 0)); K(lp, "rotation_euler", f(0.56), (R(85), 0, 0))
        K(D["root"], "location", f(0.56), (0.0, 3.4, 0.0))
        arms(D, f(0.56), l=(20, 10), r=(20, 10))
        for o in D["eyes"]["normal"] + D["mouths"]["flat"]:
            K(o, "scale", f(0.72), tuple(o["_s"]), "CONSTANT"); K(o, "scale", f(0.76), (0, 0, 0), "CONSTANT")
        q = text("?", 1.0, BLACK, (0, 3.0, 3.6), extrude=0.05); appear_at(q, f(0.82))
        caps3("WHISPERING OAT", "THE BEIGE\nCOUCH", "*VANISHES*", (BEIGE, BEIGE, WHITE), cuts=(0.38, 0.68))
        cam_key(c, 1, (0, -5.5, 3.0), (0, 3.6, 2.2), lens=22); cam_key(c, N, (0, -3.8, 2.6), (0, 3.6, 1.6), lens=24)

    elif name == "dog":
        w, door = living(wall=BEIGE)
        couch((0, 3.6, 0), BEIGE)
        D = dale((0, 0, 0), 0, beige=True); sit(D, (0.0, 3.4, 0.0)); arms(D, 1, l=(20, 10), r=(20, 10))
        for o in D["eyes"]["normal"]: K(o, "scale", 1, (0, 0, 0), "CONSTANT")
        for o in D["mouths"]["flat"]: K(o, "scale", 1, (0, 0, 0), "CONSTANT")
        Dg = dog((-3.0, 2.0, 0), -30, s=0.9)
        K(Dg["root"], "location", f(0.05), (-3.0, 2.0, 0)); K(Dg["root"], "location", f(0.15), (-0.1, 2.9, 1.95))
        K(Dg["root"], "rotation_euler", f(0.15), (0, 0, 0))
        G = person("pizza", shirt=RED, pants=(0.2, 0.2, 0.25), hat=None, belly=False, mustache=False)
        walk(G, f(0.3), f(0.42), (4.5, 0.5, 0), (1.8, 2.0, 0), step=6); face(G, 40, f(0.42))
        pz = empty("pizza", None, (2.5, 1.6, 1.6)); box((1.0, 1.0, 0.12), WHITE, (0, 0, 0), pz); text("PIZZA", 0.18, RED, (0, 0, 0.07), pz, rot=(0, 0, 0), extrude=0.01)
        K(pz, "location", f(0.3), (5.0, 0.2, 1.6)); K(pz, "location", f(0.42), (2.0, 1.9, 1.6)); K(pz, "location", f(0.5), (0.6, 3.0, 1.75))
        mouths = []
        for k, (x, z) in enumerate(((-3.5, 4.5), (2.8, 5.2), (4.2, 3.4))):
            mo = box((0.6, 0.05, 0.12), MOUTH, (x, 4.83, z)); mo["_s"] = (0.6, 0.05, 0.12); mouths.append(mo)
            appear_at(mo, f(0.62), pop=False); mouth_go(mo, f(0.64) + k * 2, N, rate=3, amt=2.5)
        caps3("HIS DOG", "THE PIZZA GUY", "GOSSIPY\nBITCHES", (WHITE, RED, BEIGE), cuts=(0.28, 0.6))
        cam_key(c, 1, (0, -5.0, 3.0), (0, 3.6, 1.8), lens=22); cam_key(c, f(0.6), (0, -4.6, 3.0), (0, 3.6, 2.0), lens=22)
        cam_key(c, N, (0, -6.0, 3.6), (0, 4.0, 3.0), lens=20)

    elif name == "spot":
        w, door = living(wall=DARKB)
        couch((0, 3.6, 0), BEIGE)
        sp = dale((0, 4.84, 0), 0, beige=True)
        sp["root"].scale = (1.15, 0.02, 1.15)
        for lp in sp["legs"]: lp.rotation_euler = (0, 0, 0)
        arms(sp, 1, l=(0, 45), r=(0, 45))
        sp["root"].location = (0, 4.84, 1.4)
        for k in list(sp["eyes"].values()) + list(sp["mouths"].values()):
            for o in k: o.hide_render = True
        D = dale((-2.8, 2.0, 0), 20, beige=True)
        K(D["neck"], "rotation_euler", f(0.6), (0, 0, 0)); K(D["neck"], "rotation_euler", f(0.68), (R(-15), 0, R(15)))
        ar = text("<- DALE", 0.5, BLACK, (2.6, 4.7, 3.6), extrude=0.03); appear_at(ar, f(0.6))
        caps3("BY THE WEEKEND", "A SHADE\nDARKER", "A BIG FAT\nDALE-SHAPED SPOT", (WHITE, DARKB, BEIGE), cuts=(0.25, 0.5))
        cam_key(c, 1, (0, -4.0, 3.2), (0, 4.8, 3.0), lens=22); cam_key(c, N, (-0.5, -5.5, 3.0), (-0.5, 4.0, 2.4), lens=22)

    elif name == "keys":
        w, door = living(wall=DARKB)
        couch((0, 3.6, 0), BEIGE)
        sp = dale((0, 4.84, 1.4), 0, beige=True); sp["root"].scale = (1.15, 0.02, 1.15)
        arms(sp, 1, l=(0, 45), r=(0, 45))
        for k in list(sp["eyes"].values()) + list(sp["mouths"].values()):
            for o in k: o.hide_render = True
        tbl = box((1.0, 0.8, 1.2), WOODF, (-4.5, 3.5, 0.6))
        ky = empty("keys", None, (-4.5, 3.4, 1.25)); cyl(0.12, 0.03, SILVER, (0, 0, 0), ky, verts=10); box((0.06, 0.3, 0.03), SILVER, (0, -0.2, 0), ky)
        D = dale((-2.5, 2.4, 0), -60, beige=True)
        K(D["root"], "location", 1, (-2.5, 2.4, 0)); K(D["root"], "rotation_euler", 1, (0, 0, R(-60)))
        K(D["neck"], "rotation_euler", f(0.05), (R(15), 0, 0)); K(D["neck"], "rotation_euler", f(0.15), (0, 0, 0))
        arms(D, f(0.2), r=(10, 10)); arms(D, f(0.3), r=(80, 10)); arms(D, f(0.38), r=(10, 10))
        K(ky, "location", f(0.3), (-4.5, 3.4, 1.25))
        hide_from(ky, f(0.32))
        ch = chip((0, 0, 0), BEIGE, s=0.35); ch["root"].parent = D["hands"][0]; ch["root"].location = (0, -0.1, -0.2)
        face(D, -60, f(0.4)); face(D, -90, f(0.5))
        walk(D, f(0.5), f(0.85), (-2.5, 2.4, 0), (-5.0, 1.4, 0), step=6)
        K(door, "rotation_euler", f(0.6), (0, 0, 0)); K(door, "rotation_euler", f(0.72), (0, 0, R(80)))
        hide_from(D["root"], f(0.86))
        K(door, "rotation_euler", f(0.86), (0, 0, R(80))); K(door, "rotation_euler", f(0.9), (0, 0, 0))
        caps3("*SIGH*", "KEYS AND\nONE PAINT CHIP", "BACK TO THE\nHOME STORE", (WHITE, BEIGE, ORANGE), cuts=(0.2, 0.55))
        cam_key(c, 1, (0.5, -4.5, 3.0), (-2.5, 3.0, 1.8), lens=24); cam_key(c, N, (-0.5, -4.0, 3.0), (-4.0, 2.0, 1.6), lens=24)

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
