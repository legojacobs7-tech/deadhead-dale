"""Episode 26: The Middle Seat."""
import sys, random, math
sys.path.insert(0, "/home/claude/deadhead-dale/studio")

S = ["Dale's on a flight to Albuquerque, and he got the middle seat, goddamn it.",
     "On his left is a goose in a neck pillow. On his right, a cactus, already asleep on his shoulder, the prickly bastard.",
     "The goose takes both armrests and stares straight ahead like it paid extra, the feathery jackass.",
     "The guy behind him kicks his seat. It's a kangaroo, and he's not one damn bit sorry.",
     "The guy in front reclines into Dale's lap. It's a walrus, and he weighs a fucking ton.",
     "The flight attendant is an octopus, serving eight rows at once and hating every single one of them.",
     "Dale asks for the whole can of soda. She gives him one ice cube and a look that says, eat shit.",
     "His legs go numb, so Dale climbs out the emergency exit to stretch on the wing, like a total dumbass.",
     "Out on the wing, a crow with a cooler is selling hot dogs, seven bucks, cash only, the feathered crook.",
     "Dale eats three at thirty thousand feet. Best damn hot dogs of his life.",
     "He climbs back in. The goose has spread out across all three seats, and the cactus is in the overhead bin, crying like a little bitch.",
     "Dale sits on the goose anyway. The goose bites his ass, and they fight like hell for twenty minutes.",
     "The octopus breaks it up with six arms, pours coffee with the other two, and calls them both dickheads.",
     "Turbulence. The bin pops open, the cactus lands in Dale's lap, and now he's a goddamn pincushion.",
     "The pilot comes on and says, folks, I've never landed one of these, so pray or whatever the hell you do.",
     "They land. Everybody claps. The pilot says, holy shit, it worked.",
     "The goose stands up before the seatbelt sign goes off and blocks the aisle for forty minutes, the selfish turd.",
     "That was just Denver. Dale runs to his connecting flight, checks his boarding pass, and his heart sinks into his boots."]

SHOTS = [(0, "middle"), (1, "neighbors"), (2, "armrests"), (3, "kangaroo"), (4, "walrus"), (5, "octopus"), (6, "icecube"),
         (7, "exit"), (8, "crow"), (9, "hotdogs"), (10, "spread"), (11, "fight"), (12, "breakup"), (13, "turbulence"),
         (14, "pilot"), (15, "land"), (16, "aisle"), (17, "denver")]

SFX = {"middle": [(0.05, "whoosh", 0.3), (0.7, "buzz", 0.3)], "neighbors": [(0.1, "honk", 0.4), (0.7, "sob", 0.15)],
       "armrests": [(0.2, "cha", 0.3), (0.8, "honk", 0.4)], "kangaroo": [(0.15, "crash", 0.5), (0.3, "crash", 0.4), (0.55, "crash", 0.4)],
       "walrus": [(0.15, "grind", 0.4), (0.62, "crash", 0.5)], "octopus": [(0.2, "ding", 0.3), (0.5, "whoosh", 0.3), (0.6, "whoosh", 0.3)],
       "icecube": [(0.45, "ding", 0.3), (0.8, "buzz", 0.3)], "exit": [(0.25, "whoosh", 0.5), (0.5, "siren", 0.25)],
       "crow": [(0.3, "cha", 0.4)], "hotdogs": [(0.1, "chomp", 0.5), (0.3, "chomp", 0.5), (0.5, "chomp", 0.5), (0.8, "party", 0.3)],
       "spread": [(0.25, "honk", 0.4), (0.7, "sob", 0.5)], "fight": [(0.25, "honk", 0.6), (0.35, "crash", 0.4), (0.6, "crash", 0.4), (0.75, "honk", 0.4)],
       "breakup": [(0.2, "whoosh", 0.4), (0.55, "grind", 0.25)], "turbulence": [(0.02, "crash", 0.5), (0.35, "crash", 0.5), (0.7, "picfall", 0.4)],
       "pilot": [(0.03, "ding", 0.4), (0.7, "buzz", 0.3)], "land": [(0.15, "crash", 0.5), (0.4, "party", 0.5), (0.75, "ding", 0.3)],
       "aisle": [(0.15, "ding", 0.4), (0.4, "honk", 0.4), (0.75, "buzz", 0.3)], "denver": [(0.1, "whoosh", 0.3), (0.55, "ding", 0.3), (0.75, "sob", 0.4)]}

GOLD = (0.95, 0.75, 0.15); RED = (0.85, 0.12, 0.1); BLUE = (0.15, 0.35, 0.75); NAVY = (0.08, 0.12, 0.3)
STEEL = (0.65, 0.67, 0.7); SEAT = (0.16, 0.25, 0.55); CABIN = (0.88, 0.88, 0.84); FLOOR = (0.3, 0.32, 0.38)
SKY = (0.45, 0.7, 0.98); CACT = (0.25, 0.6, 0.25); ROO = (0.72, 0.45, 0.25); WAL = (0.55, 0.38, 0.28)
OCTO = (0.62, 0.3, 0.7); CROW = (0.08, 0.08, 0.1); BUN = (0.9, 0.7, 0.4); DOG = (0.75, 0.25, 0.15); TAN = (0.8, 0.72, 0.6)
COFFEE = (0.3, 0.18, 0.1); TEAR = (0.3, 0.65, 1.0); SEATX = (-1.0, 0.0, 1.0)


def build(name, N):
    import bpy
    from kit import (reset, person, cam_key, shake, arms, walk, expr, talk, face, appear_at, hide_from, K, box, ball,
                     cyl, cone, plane, text, empty, R, WHITE, BLACK, SKIN, BOOT, BROWN, MOUTH, sign, confetti, cry,
                     goose, honk, goose_bob, outdoor, sparks)
    c = None
    pending = []
    shk = lambda *a, **k: pending.append((a, k))
    f = lambda x: max(1, int(round(1 + x * (N - 1))))

    # ------------------------------------------------------------ helpers
    caps = []
    _appear = appear_at

    def appear_at(o, fr, pop=True):
        o["_fin"] = fr; _appear(o, fr, pop)

    def cap(body, size, col, loc=None, slot=0):
        w = empty("cap", None, (0, 0, 0))
        t = text(body, 1.0, col, (0, 0, 0), w, rot=(0, 0, 0), extrude=0.05)
        text(body, 1.0, BLACK, (0.06, -0.06, -0.04), t, rot=(0, 0, 0), extrude=0.05)
        lines = body.split("\n")
        caps.append((w, t, max(len(l) for l in lines), size, 0.58 - slot * 0.32))
        return t

    def finalize_caps():
        import bpy as _b
        sc = _b.context.scene; cam = sc.camera
        for w, t, ml, size, yrel in caps:
            sc.frame_set(int(t.get("_fin", 1))); hh = 18.0 / cam.data.lens
            s = min(0.25 if size >= 0.3 else 0.19, 2.1 / ml) * hh
            w.parent = cam; w.location = (0, yrel * hh, -1.0); w.scale = (s, s, s)
        sc.frame_set(1)

    def facebits(parent, loc, s=1.0, mouth_w=0.2, col=BLACK, sleepy=False):
        x0, y0, z0 = loc
        ey = [box((0.07 * s, 0.03, (0.025 if sleepy else 0.1) * s), col, (x0 + x * s, y0, z0 + 0.08 * s), parent) for x in (-0.1, 0.1)]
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

    def brows(parent, loc, s=1.0, angry=True):
        x0, y0, z0 = loc
        return [box((0.16 * s, 0.03, 0.035 * s), BLACK, (x0 + x * s, y0, z0), parent, rot=(0, R((-20 if x < 0 else 20) if angry else 0), 0)) for x in (-0.1, 0.1)]

    def drops(parent, loc, f0, f1, s=1.0, n=3):
        for side in (-1, 1):
            for k in range(n):
                t = box((0.06 * s, 0.06 * s, 0.09 * s), TEAR, (loc[0] + side * 0.1 * s, loc[1], loc[2]), parent)
                for fr in range(f0, f1, 12):
                    ph = fr + k * 4
                    K(t, "location", ph, (loc[0] + side * 0.1 * s, loc[1] - 0.02, loc[2]), "LINEAR")
                    K(t, "location", ph + 11, (loc[0] + side * 0.35 * s, loc[1] - 0.1, loc[2] - 0.7 * s), "LINEAR")

    def dale(loc=(0, 0, 0), rot=0, tears=False):
        D = person("dale", tears=tears)
        D["root"].location = loc; face(D, rot)
        return D

    def seat(x, y=0.0, recline=None, parent=None):
        g = empty("seat", parent, (x, y, 0))
        box((0.95, 0.85, 0.18), SEAT, (0, 0, 0.51), g)
        for dx in (-0.4, 0.4): box((0.08, 0.7, 0.42), STEEL, (dx, 0, 0.21), g)
        bk = empty("back", g, (0, 0.38, 0.6))
        box((0.95, 0.18, 1.35), SEAT, (0, 0.05, 0.67), bk)
        box((0.7, 0.2, 0.3), WHITE, (0, -0.0, 1.15), bk)
        box((0.6, 0.04, 0.35), (0.25, 0.25, 0.3), (0, 0.16, 0.7), bk)  # tray on back side
        if recline:
            K(bk, "rotation_euler", recline[0], (0, 0, 0)); K(bk, "rotation_euler", recline[1], (R(-38), 0, 0))
        return dict(root=g, back=bk)

    def armrest(x, y=0.0, parent=None):
        return box((0.1, 0.65, 0.08), (0.3, 0.3, 0.35), (x, y - 0.05, 0.9), parent)

    def cabin(rows=(0.0,), seatbelt=None, bins_open=None):
        reset((0.2, 0.22, 0.3))
        plane((12, 40), FLOOR)
        box((6, 0.2, 0.1), (0.6, 0.1, 0.1), (-2.1, 0, 0.01))
        box((0.3, 40, 3.4), CABIN, (1.85, 0, 1.7))
        box((0.3, 40, 3.4), CABIN, (-3.4, 0, 1.7))
        box((6, 40, 0.2), CABIN, (-0.8, 0, 3.4))
        for y in range(-12, 13, 2):
            w = box((0.05, 0.55, 0.75), SKY, (1.69, y + 0.2, 1.75)); box((0.06, 0.62, 0.84), (0.7, 0.7, 0.68), (1.7, y + 0.2, 1.75))
        bins = []
        for y in range(-12, 13, 2):
            bn = empty("bin", None, (1.0, y, 2.85))
            BW = (0.93, 0.93, 0.9)
            box((1.4, 1.95, 0.06), BW, (0, 0, 0.32), bn); box((1.4, 1.95, 0.06), BW, (0, 0, -0.32), bn)
            box((0.06, 1.95, 0.7), BW, (0.68, 0, 0), bn)
            for sy in (-0.97, 0.97): box((1.4, 0.06, 0.7), BW, (0, sy, 0), bn)
            box((1.36, 1.85, 0.62), (0.35, 0.35, 0.4), (0.03, 0, 0), bn) if False else None
            ld = empty("lid", bn, (-0.72, 0, 0.35))
            box((0.06, 1.95, 0.72), (0.85, 0.85, 0.82), (0, 0, -0.36), ld)
            bins.append((y, bn, ld))
        for y in range(-12, 13, 2):
            box((1.4, 1.95, 0.7), (0.93, 0.93, 0.9), (-2.6, y, 2.85))
        sb = empty("seatbelt", None, (0.0, -1.0, 3.3))
        box((0.7, 0.06, 0.25), (0.15, 0.15, 0.15), (0, 0, 0), sb)
        on = box((0.62, 0.07, 0.18), (1.0, 0.85, 0.2), (0, -0.01, 0), sb)
        text("BUCKLE UP", 0.08, BLACK, (0, -0.06, 0), sb, extrude=0.01)
        if seatbelt == "off":
            on.scale = (0, 0, 0)
        out = dict(bins=bins, sb=sb, sb_on=on, rows={})
        for y in rows:
            out["rows"][y] = [seat(x, y) for x in SEATX]
            for x in (-0.5, 0.5): armrest(x, y)
        return out

    def sitp(P, x, y=0.0, z=0.6):
        P["root"].location = (x, y, z - 0.77)
        for lp in P["legs"]: lp.rotation_euler = (R(-82), 0, 0)
        arms(P, 1, l=(35, 8), r=(35, 8))

    def neck_pillow(G):
        for i in range(8):
            a = i / 8 * 2 * math.pi
            if a > 1.2 * math.pi and a < 1.8 * math.pi: continue
            ball((0.16, 0.16, 0.14), (0.95, 0.55, 0.2), (0.11 * math.cos(a), -0.0 + 0.11 * math.sin(a) + 0.02, 0.12), G["neck"])

    def cactus(loc, s=1.0, tilt=0, sleepy=True, cry_=None):
        g = empty("cactus", None, loc); g.scale = (s, s, s); g.rotation_euler = (0, R(tilt), 0)
        body = empty("cbody", g, (0, 0, 0))
        cyl(0.3, 1.3, CACT, (0, 0, 0.65), body, verts=10); ball((0.6, 0.6, 0.4), CACT, (0, 0, 1.3), body)
        for sx in (-1, 1):
            cyl(0.11, 0.35, CACT, (sx * 0.42, 0, 0.75), body, rot=(0, R(90), 0), verts=8)
            cyl(0.11, 0.4, CACT, (sx * 0.58, 0, 0.95), body, verts=8)
        rnd = random.Random(int(loc[0] * 7) + 5)
        for i in range(34):
            a = rnd.uniform(0, 2 * math.pi); z = rnd.uniform(0.15, 1.4)
            box((0.02, 0.02, 0.09), (0.98, 0.98, 0.85), (0.31 * math.cos(a), 0.31 * math.sin(a), z), body, rot=(R(rnd.uniform(-60, 60)), R(rnd.uniform(-60, 60)), 0))
        Fc = facebits(body, (0, -0.31, 1.05), s=1.3, mouth_w=0.2, sleepy=sleepy)
        if cry_: drops(body, (0, -0.34, 1.12), cry_[0], cry_[1], s=1.3)
        return dict(root=g, body=body, face=Fc)

    def kangaroo(loc, rot=0, s=1.0):
        g = empty("roo", None, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s, s, s)
        ball((0.8, 0.7, 1.1), ROO, (0, 0, 0.8), g, sub=2)
        ball((0.55, 0.45, 0.6), (0.9, 0.75, 0.55), (0, -0.25, 0.75), g)
        hd = empty("roohead", g, (0, -0.05, 1.45))
        ball((0.45, 0.5, 0.45), ROO, (0, 0, 0.0), hd, sub=2)
        ball((0.25, 0.4, 0.22), ROO, (0, -0.3, -0.05), hd)
        box((0.1, 0.04, 0.06), BLACK, (0, -0.5, -0.02), hd)
        for x in (-0.13, 0.13):
            cone(0.09, 0.0, 0.42, ROO, (x * 1.2, 0.02, 0.35), hd, rot=(0, R(x * 60), 0))
            box((0.06, 0.03, 0.09), BLACK, (x, -0.22, 0.08), hd)
        br = brows(hd, (0, -0.23, 0.17), s=1.0, angry=True)
        return dict(root=g, head=hd)

    def walrus(loc, s=1.0):
        g = empty("walrus", None, loc); g.scale = (s, s, s)
        ball((1.0, 0.9, 0.9), WAL, (0, 0, 0), g, sub=2)
        ball((0.55, 0.35, 0.35), (0.7, 0.52, 0.4), (0, -0.4, -0.12), g)
        for x in (-0.1, 0.1):
            cone(0.05, 0.01, 0.45, (0.97, 0.95, 0.85), (x, -0.52, -0.42), g, rot=(R(180), 0, 0))
            box((0.07, 0.03, 0.08), BLACK, (x * 1.5, -0.42, 0.18), g)
        for i in range(6):
            box((0.25, 0.01, 0.01), (0.3, 0.2, 0.15), (0.2 if i % 2 else -0.2, -0.58, -0.08 - (i // 2) * 0.05), g, rot=(0, R(10 if i % 2 else -10), 0))
        return dict(root=g)

    def octopus(loc, s=1.0, nwave=None, angry=True):
        g = empty("octo", None, loc); g.scale = (s, s, s)
        body = empty("obody", g, (0, 0, 0))
        ball((0.9, 0.85, 1.1), OCTO, (0, 0, 1.4), body, sub=2)
        for x in (-0.16, 0.16):
            box((0.15, 0.04, 0.12), WHITE, (x, -0.42, 1.42), body); box((0.06, 0.05, 0.08), BLACK, (x, -0.44, 1.4), body)
        brows(body, (0, -0.44, 1.56), s=1.4, angry=angry)
        Fc = facebits(body, (0, -0.43, 1.32), s=0.8, mouth_w=0.25)
        h = empty("ohat", body, (0, 0, 1.92)); cyl(0.22, 0.12, NAVY, (0, 0, 0), h); box((0.2, 0.02, 0.06), GOLD, (0, -0.22, 0), h)
        box((0.4, 0.05, 0.12), WHITE, (0, -0.4, 1.0), body)  # collar
        cone(0.14, 0.0, 0.25, RED, (0, -0.42, 0.85), body, rot=(R(180), 0, 0))  # scarf tie
        armsL = []
        for i in range(8):
            a = (i + 0.5) / 8 * 2 * math.pi
            pv = empty("oarm", body, (0.28 * math.cos(a), 0.25 * math.sin(a), 0.95))
            pv.rotation_euler = (0, R(70), a)
            seg = empty("seg", pv, (0, 0, 0))
            cyl(0.08, 0.9, OCTO, (0, 0, -0.45), seg, verts=8); ball((0.12, 0.12, 0.12), OCTO, (0, 0, -0.92), seg)
            armsL.append(pv)
        if nwave:
            for i, pv in enumerate(armsL):
                for k, fr in enumerate(range(nwave[0] + i, nwave[1], 8)):
                    a = (i + 0.5) / 8 * 2 * math.pi
                    K(pv, "rotation_euler", fr, (R(20 if k % 2 else -20), R(70 + (25 if (k + i) % 2 else -15)), a))
        return dict(root=g, body=body, face=Fc, arms=armsL)

    def crow(loc, rot=0, s=1.0):
        g = empty("crow", None, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s, s, s)
        body = empty("cb", g, (0, 0, 0))
        ball((0.55, 0.7, 0.6), CROW, (0, 0.05, 0.5), body, sub=2)
        hd = empty("ch", body, (0, -0.2, 0.95))
        ball((0.38, 0.38, 0.38), CROW, (0, 0, 0), hd, sub=2)
        top = box((0.08, 0.2, 0.05), (0.25, 0.25, 0.25), (0, -0.3, 0.02), hd)
        bot = box((0.07, 0.18, 0.04), (0.25, 0.25, 0.25), (0, -0.28, -0.03), hd)
        for x in (-0.09, 0.09):
            box((0.06, 0.03, 0.06), WHITE, (x, -0.17, 0.07), hd); box((0.03, 0.04, 0.04), BLACK, (x, -0.18, 0.07), hd)
        brows(hd, (0, -0.18, 0.13), s=0.7)
        for x in (-0.1, 0.1): box((0.03, 0.03, 0.25), (0.25, 0.25, 0.25), (x, 0.05, 0.1), g)
        box((0.4, 0.3, 0.03), CROW, (0, 0.45, 0.45), body, rot=(R(-30), 0, 0))
        return dict(root=g, body=body, head=hd, beak=bot)

    def cooler(loc, parent=None):
        g = empty("cooler", parent, loc)
        box((0.9, 0.55, 0.55), (0.9, 0.15, 0.12), (0, 0, 0.28), g); box((0.92, 0.57, 0.12), WHITE, (0, 0, 0.6), g)
        return g

    def hotdog(loc, parent=None, rot=(0, 0, 0), s=1.0):
        g = empty("hotdog", parent, loc); g.rotation_euler = rot; g.scale = (s, s, s)
        ball((0.5, 0.18, 0.12), BUN, (0, 0, 0), g); cyl(0.06, 0.6, DOG, (0, 0, 0.05), g, rot=(0, R(90), 0), verts=8)
        box((0.4, 0.03, 0.02), (0.95, 0.85, 0.1), (0, 0, 0.11), g)
        return g

    def sky_set(bg=SKY, cloud_speed=None):
        reset(bg)
        rnd = random.Random(2)
        cl = empty("clouds", None, (0, 0, 0))
        for i in range(30):
            x = rnd.uniform(-20, 20); y = rnd.uniform(-10, 40); z = rnd.uniform(-9, -5)
            for k in range(3): ball((rnd.uniform(2, 4), rnd.uniform(2, 3), 1.2), WHITE, (x + k * 1.5, y, z + rnd.uniform(-0.3, 0.3)), cl)
        if cloud_speed:
            K(cl, "location", 1, (0, 0, 0), "LINEAR"); K(cl, "location", N, (0, cloud_speed * N / 24, 0), "LINEAR")
        return cl

    def wing_set():
        sky_set(cloud_speed=-6)
        cyl(1.8, 30, WHITE, (-5.6, 2.0, 1.4), rot=(R(90), 0, 0), verts=16)
        for y in range(-10, 14, 2): box((0.1, 0.5, 0.6), (0.2, 0.3, 0.45), (-3.82, y, 2.0))
        box((10, 3.6, 0.25), (0.85, 0.86, 0.9), (0.6, 1.8, 0.15))
        box((10, 0.4, 0.26), (0.7, 0.72, 0.76), (0.6, 3.6, 0.15))
        box((10, 0.1, 0.02), (0.95, 0.7, 0.1), (0.6, 0.2, 0.29))
        cyl(0.7, 2.6, (0.6, 0.62, 0.66), (1.5, 1.4, -0.75), rot=(R(90), 0, 0), verts=12)

    def airplane(loc=(0, 0, 0), rot=0, s=1.0):
        g = empty("plane", None, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s, s, s)
        cyl(1.0, 14, WHITE, (0, 0, 0), g, rot=(R(90), 0, 0), verts=14)
        cone(1.0, 0.3, 2.5, WHITE, (0, -8.2, 0), g, rot=(R(90), 0, 0), verts=14)
        cone(1.0, 0.2, 3.0, WHITE, (0, 8.5, 0.3), g, rot=(R(-90), 0, 0), verts=14)
        box((1.4, 0.4, 0.5), (0.2, 0.3, 0.45), (0, -8.6, 0.35), g)
        box((14, 3.0, 0.2), (0.85, 0.86, 0.9), (0, 0.5, -0.4), g)
        box((0.2, 2.0, 2.8), BLUE, (0, 8.8, 1.7), g); box((5, 1.6, 0.15), (0.85, 0.86, 0.9), (0, 9.0, 0.5), g)
        box((2.02, 12, 0.3), BLUE, (0, 0, -0.2), g)
        for x in (-3.5, 3.5): cyl(0.5, 2.0, (0.6, 0.62, 0.66), (x, -0.5, -0.9), g, rot=(R(90), 0, 0), verts=10)
        for y in range(-6, 7): box((2.04, 0.35, 0.3), (0.2, 0.3, 0.45), (0, y, 0.35), g)
        text("DALE AIR", 0.6, BLUE, (1.03, 0, 0.9), g, rot=(R(90), 0, R(90)))
        return g

    # ------------------------------------------------------------ shots
    if name == "middle":
        cb = cabin()
        D = dale((0, 0, 0), 0); sitp(D, 0); D["root"].scale = (0.82, 1, 1)
        G = goose(rot=0, s=1.35); G["root"].location = (-1.0, -0.05, 0.6); neck_pillow(G)
        Cc = cactus((1.0, -0.05, 0.6), s=1.0, tilt=-18)
        for k, fr in enumerate(range(f(0.35), N, 6)): K(D["root"], "scale", fr, (0.82 if k % 2 else 0.78, 1, 1))
        expr(D, f(0.55), eyes="closed"); expr(D, f(0.75), eyes="normal")
        t1 = cap("ALBUQUERQUE", 0.45, GOLD); appear_at(t1, f(0.08)); hide_from(t1, f(0.45))
        t2 = cap("THE MIDDLE SEAT", 0.4, WHITE); appear_at(t2, f(0.47)); hide_from(t2, f(0.75))
        t3 = cap("GODDAMN IT", 0.5, RED); appear_at(t3, f(0.77))
        cam_key(c, 1, (0.0, -6.5, 2.2), (0, 0, 1.4), lens=26); cam_key(c, N, (0.0, -4.4, 1.9), (0, 0, 1.45), lens=27)

    elif name == "neighbors":
        cb = cabin()
        D = dale((0, 0, 0), 0); sitp(D, 0); D["root"].scale = (0.82, 1, 1)
        G = goose(rot=0, s=1.35); G["root"].location = (-1.0, -0.05, 0.6); neck_pillow(G)
        goose_bob(G, 1, f(0.4), seed=2)
        Cc = cactus((1.0, -0.05, 0.6), s=1.0, tilt=0)
        K(Cc["root"], "rotation_euler", f(0.45), (0, 0, 0)); K(Cc["root"], "rotation_euler", f(0.62), (0, R(-28), 0))
        expr(D, f(0.65), eyes="wide")
        zz = cap("Zzz", 0.4, (0.7, 0.85, 1.0)); appear_at(zz, f(0.66)); hide_from(zz, f(0.8))
        t1 = cap("NECK PILLOW", 0.42, (0.95, 0.55, 0.2)); appear_at(t1, f(0.1)); hide_from(t1, f(0.42))
        t2 = cap("PRICKLY BASTARD", 0.42, CACT); appear_at(t2, f(0.82))
        cam_key(c, 1, (-1.4, -3.4, 1.9), (-1.0, 0, 1.6), lens=28, kind="CONSTANT")
        cam_key(c, f(0.42), (-1.2, -3.2, 1.9), (-1.0, 0, 1.6), lens=28)
        cam_key(c, f(0.44), (0.9, -3.4, 1.9), (0.5, 0, 1.55), lens=27, kind="CONSTANT")
        cam_key(c, N, (0.8, -3.0, 1.9), (0.5, 0, 1.55), lens=27)

    elif name == "armrests":
        cb = cabin()
        D = dale((0, 0, 0), 0); sitp(D, 0); D["root"].scale = (0.82, 1, 1)
        arms(D, 1, l=(20, -5), r=(20, -5))
        G = goose(rot=0, s=1.35); G["root"].location = (-1.0, -0.05, 0.6); neck_pillow(G)
        wings = []
        for sx in (-1, 1):
            w = empty("wing", G["root"], (sx * 0.28, 0.0, 0.5))
            box((0.12, 0.5, 0.2), (0.45, 0.4, 0.33), (sx * 0.06, 0, 0), w); wings.append((sx, w))
        for sx, w in wings:
            K(w, "location", f(0.1), (sx * 0.28, 0.0, 0.5)); K(w, "location", f(0.22), (sx * 0.37, -0.05, 0.25))
        Cc = cactus((1.0, -0.05, 0.6), s=1.0, tilt=-28)
        expr(D, f(0.3), eyes="wide")
        t1 = cap("BOTH ARMRESTS", 0.4, WHITE); appear_at(t1, f(0.15)); hide_from(t1, f(0.45))
        t2 = cap("PAID EXTRA", 0.45, GOLD); appear_at(t2, f(0.48)); hide_from(t2, f(0.72))
        t3 = cap("FEATHERY JACKASS", 0.4, RED); appear_at(t3, f(0.75))
        cam_key(c, 1, (-0.5, -3.6, 1.6), (-0.5, 0, 1.3), lens=27); cam_key(c, f(0.45), (-0.5, -3.2, 1.6), (-0.5, 0, 1.3), lens=28)
        cam_key(c, f(0.47), (-0.9, -2.7, 1.9), (-0.8, 0, 1.55), lens=28, kind="CONSTANT"); cam_key(c, N, (-0.9, -2.4, 1.9), (-0.8, 0, 1.55), lens=29)

    elif name == "kangaroo":
        cb = cabin(rows=(0.0, 1.3))
        D = dale((0, 0, 0), 0); sitp(D, 0); D["root"].scale = (0.82, 1, 1)
        G = goose(rot=0, s=1.35); G["root"].location = (-1.0, -0.05, 0.6); neck_pillow(G)
        Cc = cactus((1.0, -0.05, 0.6), s=1.0, tilt=-28)
        Ro = kangaroo((0.0, 1.35, 0.85), s=1.2)
        bk = cb["rows"][0.0][1]["back"]
        for i, t in enumerate((0.15, 0.3, 0.55)):
            fr = f(t)
            K(bk, "rotation_euler", fr - 1, (0, 0, 0)); K(bk, "rotation_euler", fr + 1, (R(-12), 0, 0)); K(bk, "rotation_euler", fr + 5, (0, 0, 0))
            K(D["root"], "location", fr - 1, (0, 0, -0.17)); K(D["root"], "location", fr + 1, (0, -0.15, -0.05)); K(D["root"], "location", fr + 5, (0, 0, -0.17))
            K(Ro["root"], "location", fr - 1, (0, 1.35, 0.85)); K(Ro["root"], "location", fr + 1, (0, 1.35, 1.05)); K(Ro["root"], "location", fr + 5, (0, 1.35, 0.85))
            shk(fr, fr + 6, amp=0.05)
        expr(D, f(0.16), eyes="wide", mouth="open"); expr(D, f(0.6), eyes="normal", mouth="flat")
        k1 = cap("*KICK*", 0.5, WHITE); appear_at(k1, f(0.15)); hide_from(k1, f(0.4))
        t1 = cap("A KANGAROO", 0.45, ROO); appear_at(t1, f(0.42)); hide_from(t1, f(0.66))
        t2 = cap("NOT ONE DAMN\nBIT SORRY", 0.36, RED); appear_at(t2, f(0.68))
        cam_key(c, 1, (0.0, -3.4, 2.3), (0, 0.6, 1.7), lens=26); cam_key(c, f(0.4), (0.0, -3.0, 2.3), (0, 0.6, 1.8), lens=26)
        cam_key(c, f(0.42), (0.0, -1.6, 2.6), (0, 1.0, 2.45), lens=28, kind="CONSTANT"); cam_key(c, N, (0.0, -1.3, 2.6), (0, 1.0, 2.45), lens=29)

    elif name == "walrus":
        cb = cabin(rows=(0.0,))
        D = dale((0, 0, 0), 0); sitp(D, 0); D["root"].scale = (0.82, 1, 1)
        Cc = cactus((1.0, -0.05, 0.6), s=1.0, tilt=-28)
        front = [seat(x, -1.3) for x in SEATX]
        bk = front[1]["back"]
        K(bk, "rotation_euler", f(0.08), (0, 0, 0)); K(bk, "rotation_euler", f(0.3), (R(-50), 0, 0))
        Wr = walrus((0, -1.45, 1.25), s=1.25); Wr["root"].rotation_euler = (0, 0, R(-90))
        K(Wr["root"], "location", f(0.08), (0, -1.45, 1.25)); K(Wr["root"], "location", f(0.32), (0, -0.75, 1.25))
        K(Wr["root"], "rotation_euler", f(0.08), (0, 0, R(-90))); K(Wr["root"], "rotation_euler", f(0.32), (R(-30), 0, R(-90)))
        K(Wr["root"], "location", f(0.58), (0, -0.75, 1.25)); K(Wr["root"], "location", f(0.63), (0, -0.55, 1.05))
        expr(D, f(0.25), eyes="wide", mouth="huge"); expr(D, f(0.65), eyes="closed", mouth="open")
        t1 = cap("A WALRUS", 0.5, WAL); appear_at(t1, f(0.4)); hide_from(t1, f(0.62))
        t2 = cap("WEIGHS A\nFUCKING TON", 0.4, RED); appear_at(t2, f(0.65))
        shk(f(0.6), f(0.72), amp=0.06)
        cam_key(c, 1, (-2.9, -0.7, 2.0), (0, -0.65, 1.4), lens=24); cam_key(c, N, (-2.6, -0.65, 1.9), (0, -0.6, 1.4), lens=25)

    elif name == "octopus":
        cb = cabin(rows=(0.0, -2.0, 2.0, -4.0, 4.0))
        O = octopus((-2.1, -1.2, 0.0), s=1.1, nwave=(1, N))
        cart = empty("cart", None, (-2.1, 0.2, 0)); box((0.7, 1.0, 1.1), STEEL, (0, 0, 0.6), cart)
        for i in range(4): cyl(0.07, 0.15, WHITE, (-0.2 + i * 0.13, 0, 1.23), cart, verts=8)
        ftalk(O["face"], f(0.7), f(0.95), rate=5)
        rnd = random.Random(4)
        for i in range(8):
            cp = cyl(0.06, 0.14, WHITE, (-1.6, -1.2 + rnd.uniform(-0.5, 0.5), 1.4), verts=8); a = f(0.3 + i * 0.03)
            appear_at(cp, a); K(cp, "location", a, (-2.0, -1.2, 1.5)); K(cp, "location", a + 10, (-0.9 + rnd.uniform(-0.3, 0.3), -4 + i * 1.2, 1.0))
        t1 = cap("AN OCTOPUS", 0.5, OCTO); appear_at(t1, f(0.08)); hide_from(t1, f(0.32))
        t2 = cap("8 ROWS AT ONCE", 0.4, WHITE); appear_at(t2, f(0.34)); hide_from(t2, f(0.6))
        t3 = cap("HATING EVERY\nSINGLE ONE", 0.38, RED); appear_at(t3, f(0.64))
        cam_key(c, 1, (-2.0, -6.5, 2.0), (-1.8, -1.0, 1.6), lens=26); cam_key(c, N, (-2.0, -5.0, 2.0), (-2.0, -1.0, 1.7), lens=27)

    elif name == "icecube":
        cb = cabin()
        D = dale((0, 0, 0), 0); sitp(D, 0); D["root"].scale = (0.82, 1, 1)
        G = goose(rot=0, s=1.35); G["root"].location = (-1.0, -0.05, 0.6); neck_pillow(G)
        O = octopus((-2.0, -0.9, 0.0), s=1.0, nwave=(1, f(0.3)))
        tray = box((0.8, 0.45, 0.04), (0.25, 0.25, 0.3), (0, -0.75, 1.05))
        cup = empty("cup", None, (0.1, -0.75, 1.07)); cyl(0.12, 0.28, (0.95, 0.95, 0.95), (0, 0, 0.14), cup, verts=10)
        cube = box((0.1, 0.1, 0.1), (0.8, 0.95, 1.0), (0.1, -0.75, 1.7)); appear_at(cube, f(0.38))
        K(cube, "location", f(0.4), (0.1, -0.75, 1.7)); K(cube, "location", f(0.46), (0.1, -0.75, 1.25), "LINEAR")
        talk(D, f(0.02), f(0.25))
        arms(D, f(0.05), r=(80, 20)); arms(D, f(0.3), r=(35, 8))
        expr(D, f(0.5), eyes="wide")
        t1 = cap("THE WHOLE CAN", 0.4, RED); appear_at(t1, f(0.05)); hide_from(t1, f(0.34))
        t2 = cap("ONE ICE CUBE", 0.45, (0.8, 0.95, 1.0)); appear_at(t2, f(0.4)); hide_from(t2, f(0.7))
        t3 = cap("EAT SHIT", 0.6, RED); appear_at(t3, f(0.78))
        cam_key(c, 1, (-0.2, -3.0, 2.0), (-0.5, -0.4, 1.4), lens=27)
        cam_key(c, f(0.36), (0.1, -1.9, 1.85), (0.1, -0.75, 1.1), lens=30, kind="CONSTANT"); cam_key(c, f(0.68), (0.1, -1.7, 1.75), (0.1, -0.75, 1.1), lens=31)
        cam_key(c, f(0.7), (-1.2, -3.2, 2.4), (-2.0, -0.9, 1.6), lens=30, kind="CONSTANT"); cam_key(c, N, (-1.4, -2.8, 2.4), (-2.0, -0.9, 1.6), lens=31)

    elif name == "exit":
        cb = cabin(rows=(2.0,))
        door = empty("door", None, (1.7, 0, 1.4))
        box((0.12, 1.2, 2.2), (0.8, 0.8, 0.78), (0, 0, 0), door); box((0.14, 0.9, 0.3), RED, (-0.02, 0, 0.8), door)
        text("EXIT", 0.22, WHITE, (-0.1, 0, 0.8), door, rot=(R(90), 0, R(-90)))
        hole = box((0.05, 1.2, 2.2), (0.7, 0.85, 1.0), (1.69, 0, 1.4)); appear_at(hole, f(0.25), pop=False)
        K(door, "location", f(0.2), (1.7, 0, 1.4)); K(door, "location", f(0.3), (5.0, -1.5, 3.0)); K(door, "rotation_euler", f(0.3), (R(60), R(80), 0))
        D = dale((0, 0, 0), 0)
        D["root"].location = (0.2, -0.8, 0); face(D, 70)
        for k, fr in enumerate(range(1, f(0.2), 6)):
            K(D["legs"][k % 2], "rotation_euler", fr, (R(20), 0, 0)); K(D["legs"][(k + 1) % 2], "rotation_euler", fr, (R(-5), 0, 0))
        arms(D, f(0.12), r=(90, -40))
        walk(D, f(0.45), f(0.7), (0.2, -0.8, 0), (1.9, -0.1, 0.2))
        K(D["root"], "scale", f(0.68), (1, 1, 1)); K(D["root"], "scale", f(0.72), (0, 0, 0), "CONSTANT")
        rnd = random.Random(3)
        for i in range(14):
            wl = box((0.03, 0.8, 0.03), WHITE, (1.2, rnd.uniform(-2, 2), rnd.uniform(0.6, 2.6))); appear_at(wl, f(0.27))
            K(wl, "location", f(0.27), (1.2, wl.location[1], wl.location[2])); K(wl, "location", N, (-2.5, wl.location[1] - 1, wl.location[2]), "LINEAR")
        expr(D, f(0.05), eyes="closed"); expr(D, f(0.3), eyes="wide")
        t1 = cap("LEGS GO NUMB", 0.4, WHITE); appear_at(t1, f(0.02)); hide_from(t1, f(0.22))
        t2 = cap("EMERGENCY EXIT", 0.4, RED); appear_at(t2, f(0.25)); hide_from(t2, f(0.6))
        t3 = cap("TOTAL DUMBASS", 0.45, GOLD); appear_at(t3, f(0.75))
        shk(f(0.26), f(0.5), amp=0.05)
        cam_key(c, 1, (-1.8, -3.0, 2.0), (0.6, -0.2, 1.4), lens=25); cam_key(c, N, (-1.6, -2.4, 2.0), (1.0, 0, 1.4), lens=26)

    elif name == "crow":
        wing_set()
        Cr = crow((0.6, 1.4, 0.28), rot=-20, s=1.4)
        co = cooler((-0.3, 1.2, 0.28))
        sg = sign("HOT DOGS\n$7\nCASH ONLY", (0.4, 2.2, 1.3), size=(1.6, 0.06, 1.3), color=(0.98, 0.95, 0.8), tcol=RED, tsize=0.3)
        cyl(0.03, 1.0, (0.4, 0.3, 0.2), (0.4, 2.25, 0.6))
        D = dale((-1.5, 0.6, 0.28), -50)
        arms(D, f(0.05), l=(160, 20), r=(160, -20)); arms(D, f(0.3), l=(10, 10), r=(10, 10))
        for k, fr in enumerate(range(f(0.3), N, 8)):
            K(Cr["beak"], "location", fr, (0, -0.28, -0.08 if k % 2 else -0.03), "CONSTANT")
        expr(D, f(0.15), eyes="wide")
        t1 = cap("A CROW\nWITH A COOLER", 0.36, WHITE); appear_at(t1, f(0.05)); hide_from(t1, f(0.38))
        t2 = cap("$7. CASH ONLY.", 0.42, GOLD); appear_at(t2, f(0.4)); hide_from(t2, f(0.68))
        t3 = cap("FEATHERED CROOK", 0.4, RED); appear_at(t3, f(0.72))
        cam_key(c, 1, (-0.4, -4.8, 2.2), (-0.4, 1.4, 1.2), lens=24); cam_key(c, N, (-0.2, -4.0, 2.0), (-0.3, 1.4, 1.2), lens=25)

    elif name == "hotdogs":
        wing_set()
        Cr = crow((1.2, 1.6, 0.28), rot=-30, s=1.4)
        co = cooler((0.3, 1.6, 0.28))
        D = dale((-0.4, 0.4, 0.28), 0)
        for i in range(3):
            a = f(0.04 + i * 0.18)
            hd = hotdog((0, -0.25, 0.0), D["hands"][1], rot=(0, 0, R(90)))
            appear_at(hd, a); K(hd, "scale", a + 8, (1, 1, 1)); K(hd, "scale", a + 18, (0.5, 1, 1)); K(hd, "scale", a + 28, (0, 0, 0), "CONSTANT")
            arms(D, a, r=(40, 0)); arms(D, a + 8, r=(150, 25)); arms(D, a + 26, r=(40, 0))
            talk(D, a + 8, a + 28, rate=3)
        expr(D, f(0.65), eyes="closed")
        for k, fr in enumerate(range(f(0.65), N, 10)): K(D["root"], "rotation_euler", fr, (0, R(4 if k % 2 else -4), 0))
        t1 = cap("THIRTY THOUSAND FEET", 0.28, WHITE); appear_at(t1, f(0.15)); hide_from(t1, f(0.55))
        t2 = cap("BEST DAMN\nHOT DOGS", 0.42, GOLD); appear_at(t2, f(0.6))
        confetti(f(0.62), N, (-0.4, 0.4, 0.3), n=25, h=4)
        cam_key(c, 1, (-0.4, -3.2, 2.0), (-0.4, 0.4, 1.8), lens=26); cam_key(c, N, (-0.4, -2.4, 2.0), (-0.4, 0.4, 1.9), lens=27)

    elif name == "spread":
        cb = cabin()
        G = goose(rot=-90, s=1.4); G["root"].location = (-1.0, -0.05, 0.7)
        neck_pillow(G)
        K(G["root"], "scale", 1, (1.4, 1.4, 1.4)); K(G["root"], "scale", f(0.25), (1.4, 3.3, 1.0))
        K(G["root"], "location", 1, (-1.0, -0.05, 0.7)); K(G["root"], "location", f(0.25), (0.2, -0.05, 0.62))
        honk(G, f(0.25), f(0.4))
        y0, bn, ld = [b for b in cb["bins"] if b[0] == 0][0]
        K(ld, "rotation_euler", 1, (0, R(100), 0))
        Cc = cactus((0, 0, 0), s=0.38, tilt=0, sleepy=False, cry_=(f(0.55), N)); Cc["root"].parent = bn; Cc["root"].rotation_euler = (0, 0, R(-90))
        Cc["root"].location = (0.0, 0.0, -0.29)
        D = dale((-2.0, -0.8, 0), 20)
        expr(D, f(0.1), eyes="wide")
        t1 = cap("ALL THREE SEATS", 0.4, WHITE); appear_at(t1, f(0.22)); hide_from(t1, f(0.5))
        t2 = cap("CRYING LIKE\nA LITTLE BITCH", 0.36, RED); appear_at(t2, f(0.72))
        cam_key(c, 1, (-0.6, -4.2, 2.2), (0, 0, 1.2), lens=25); cam_key(c, f(0.5), (-0.4, -3.8, 2.2), (0.2, 0, 1.4), lens=26)
        cam_key(c, f(0.52), (-1.6, -0.9, 2.75), (1.0, 0, 2.8), lens=28, kind="CONSTANT"); cam_key(c, N, (-1.3, -0.75, 2.75), (1.0, 0, 2.8), lens=30)

    elif name == "fight":
        cb = cabin()
        G = goose(rot=-90, s=1.4); G["root"].location = (0.2, -0.05, 0.62); G["root"].scale = (1.4, 3.3, 1.0)
        D = dale((0, 0, 0), 0); sitp(D, 0, z=1.05)
        K(D["root"], "location", 1, (-1.8, -0.8, 0)); K(D["root"], "location", f(0.12), (0, 0, 0.28))
        expr(D, f(0.25), eyes="wide", mouth="huge")
        bite = cap("*CHOMP*", 0.5, RED); appear_at(bite, f(0.25)); hide_from(bite, f(0.4))
        K(D["root"], "location", f(0.24), (0, 0, 0.28)); K(D["root"], "location", f(0.3), (0, -0.2, 1.4))
        cloud = empty("fight", None, (0, -0.4, 1.4)); appear_at(cloud, f(0.38))
        rnd = random.Random(6)
        for i in range(14):
            ball((rnd.uniform(0.6, 1.0),) * 3, (0.85, 0.85, 0.8), (rnd.uniform(-0.9, 0.9), rnd.uniform(-0.3, 0.3), rnd.uniform(-0.6, 0.6)), cloud)
        for i in range(6):
            lim = box((0.2, 0.2, 0.7), [(0.45, 0.4, 0.33), SKIN, BOOT][i % 3], (rnd.uniform(-1, 1), -0.6, rnd.uniform(-0.7, 0.7)), cloud, rot=(0, rnd.uniform(0, 3), 0))
        K(cloud, "rotation_euler", f(0.38), (0, 0, 0), "LINEAR"); K(cloud, "rotation_euler", N, (0, R(720), 0), "LINEAR")
        hide_from(D["root"], f(0.38))
        for i in range(25):
            fe = box((0.18, 0.02, 0.06), WHITE, (0, -0.6, 1.4)); a = f(rnd.uniform(0.4, 0.8)); appear_at(fe, a, pop=False)
            K(fe, "location", a, (0, -0.6, 1.4)); K(fe, "location", a + 30, (rnd.uniform(-2, 2), rnd.uniform(-1.5, 0), rnd.uniform(0.1, 2.5)))
            K(fe, "rotation_euler", a + 30, (rnd.uniform(0, 6), rnd.uniform(0, 6), 0))
        t1 = cap("BIT HIS ASS", 0.5, WHITE); appear_at(t1, f(0.42)); hide_from(t1, f(0.62))
        t2 = cap("20 MINUTES", 0.55, GOLD); appear_at(t2, f(0.72))
        shk(f(0.38), N, amp=0.05)
        cam_key(c, 1, (0.0, -4.4, 2.1), (0, 0, 1.3), lens=25); cam_key(c, N, (0.0, -3.8, 2.1), (0, 0, 1.4), lens=26)

    elif name == "breakup":
        cb = cabin()
        G = goose(rot=-60, s=1.35); G["root"].location = (-1.0, -0.4, 0.6)
        D = dale((1.1, -0.6, 0), -30)
        O = octopus((-0.1, -1.0, 0.0), s=1.05)
        a = O["arms"]
        for i, pv in enumerate(a):
            ang = (i + 0.5) / 8 * 2 * math.pi
            K(pv, "rotation_euler", 1, (0, R(70), ang))
            K(pv, "rotation_euler", f(0.12), (0, R(95 if i in (0, 1, 2, 5, 6, 7) else 40), ang))
        K(G["root"], "location", f(0.12), (-1.0, -0.4, 0.6)); K(G["root"], "location", f(0.2), (-1.4, -0.2, 0.6))
        K(D["root"], "location", f(0.12), (1.1, -0.6, 0)); K(D["root"], "location", f(0.2), (1.4, -0.3, 0))
        pot = empty("pot", O["body"], (0.25, -0.75, 1.15)); cyl(0.13, 0.3, (0.15, 0.15, 0.15), (0, 0, 0), pot, verts=10)
        cups = [cyl(0.07, 0.14, WHITE, (x, -0.95, 0.85), O["body"], verts=8) for x in (-0.15, 0.15)]
        K(pot, "rotation_euler", f(0.35), (0, 0, 0)); K(pot, "rotation_euler", f(0.45), (0, R(-70), 0))
        stream = box((0.03, 0.03, 0.25), COFFEE, (0.12, -0.9, 0.98), O["body"]); appear_at(stream, f(0.45), pop=False); hide_from(stream, f(0.65))
        ftalk(O["face"], f(0.7), f(0.95), rate=5)
        expr(D, f(0.3), eyes="wide")
        t1 = cap("SIX ARMS", 0.5, OCTO); appear_at(t1, f(0.1)); hide_from(t1, f(0.35))
        t2 = cap("+ COFFEE", 0.45, (0.85, 0.6, 0.35)); appear_at(t2, f(0.38)); hide_from(t2, f(0.66))
        t3 = cap("DICKHEADS", 0.55, RED); appear_at(t3, f(0.72))
        cam_key(c, 1, (0.1, -5.6, 2.2), (0.1, -0.6, 1.4), lens=24); cam_key(c, N, (0.1, -5.0, 2.2), (0.1, -0.6, 1.5), lens=24)

    elif name == "turbulence":
        cb = cabin()
        D = dale((0, 0, 0), 0); sitp(D, 0); D["root"].scale = (0.82, 1, 1)
        G = goose(rot=0, s=1.35); G["root"].location = (-1.0, -0.05, 0.6); neck_pillow(G)
        y0, bn, ld = [b for b in cb["bins"] if b[0] == 0][0]
        K(ld, "rotation_euler", f(0.3), (0, 0, 0)); K(ld, "rotation_euler", f(0.36), (0, R(110), 0))
        Cc = cactus((1.0, 0.0, 2.56), s=0.38, sleepy=False); Cc["root"].rotation_euler = (0, 0, R(-90))
        K(Cc["root"], "location", f(0.36), (1.0, 0.0, 2.56)); K(Cc["root"], "rotation_euler", f(0.36), (0, 0, R(-90))); K(Cc["root"], "location", f(0.48), (0.0, -0.55, 1.0)); K(Cc["root"], "scale", f(0.48), (0.55, 0.55, 0.55))
        K(Cc["root"], "rotation_euler", f(0.48), (R(-30), R(200), 0))
        rnd = random.Random(12)
        for i in range(22):
            sp = box((0.025, 0.12, 0.025), (0.95, 0.95, 0.8), (rnd.uniform(-0.45, 0.45), -0.45, rnd.uniform(0.5, 1.5)), D["torso"], rot=(R(rnd.uniform(-30, 30)), 0, R(rnd.uniform(-30, 30))))
            appear_at(sp, f(0.5 + rnd.uniform(0, 0.15)))
        expr(D, f(0.05), eyes="wide"); expr(D, f(0.5), eyes="closed", mouth="huge")
        for k, fr in enumerate(range(1, f(0.3), 3)):
            K(D["root"], "location", fr, (0, 0, -0.17 + (0.06 if k % 2 else 0)))
        t1 = cap("TURBULENCE", 0.5, WHITE); appear_at(t1, f(0.02)); hide_from(t1, f(0.3))
        t2 = cap("GODDAMN\nPINCUSHION", 0.45, RED); appear_at(t2, f(0.66))
        shk(1, f(0.35), amp=0.12)
        cam_key(c, 1, (0.0, -3.4, 2.2), (0, 0, 1.6), lens=26); cam_key(c, N, (0.0, -2.8, 1.9), (0, 0, 1.4), lens=27)

    elif name == "pilot":
        reset((0.2, 0.2, 0.25))
        plane((10, 10), (0.25, 0.25, 0.28))
        box((4.0, 0.2, 1.4), (0.15, 0.15, 0.17), (0, 1.0, 0.9))
        for i in range(10):
            g_ = cyl(0.1, 0.03, WHITE, (-1.5 + i * 0.33, 0.89, 1.15), rot=(R(90), 0, 0), verts=10); box((0.02, 0.01, 0.08), RED, (-1.5 + i * 0.33, 0.87, 1.17))
        box((4.0, 0.1, 1.6), (0.55, 0.75, 1.0), (0, 1.6, 2.4))
        box((0.1, 0.12, 1.6), (0.3, 0.3, 0.32), (0, 1.55, 2.4))
        P = person("pilot", shirt=WHITE, pants=NAVY, hat=None, belly=False, mustache=True, tie=NAVY, hair=(0.4, 0.4, 0.4))
        h = empty("phat", P["neck"], (0, 0, 0)); cyl(0.46, 0.18, NAVY, (0, 0, 0.8), h); box((0.6, 0.35, 0.04), BLACK, (0, -0.4, 0.7), h)
        box((0.18, 0.04, 0.1), GOLD, (0, -0.47, 0.82), h)
        P["root"].location = (0, -0.4, -0.2); face(P, 180)
        K(P["root"], "rotation_euler", 1, (0, 0, R(180)))
        K(P["root"], "rotation_euler", f(0.1), (0, 0, R(180))); K(P["root"], "rotation_euler", f(0.2), (0, 0, R(20)))
        mic = empty("mic", P["hands"][1], (0, -0.05, -0.1)); box((0.1, 0.1, 0.25), BLACK, (0, 0, 0), mic)
        arms(P, f(0.15), r=(120, -20))
        talk(P, f(0.2), f(0.95))
        expr(P, f(0.2), eyes="wide")
        sw = [ball((0.07, 0.07, 0.1), (0.5, 0.75, 1.0), (x, -0.95, 2.05)) for x in (-0.3, 0.32)]
        for s_ in sw: appear_at(s_, f(0.55))
        t1 = cap("FOLKS...", 0.5, WHITE); appear_at(t1, f(0.1)); hide_from(t1, f(0.3))
        t2 = cap("NEVER LANDED\nONE OF THESE", 0.38, GOLD); appear_at(t2, f(0.32)); hide_from(t2, f(0.66))
        t3 = cap("PRAY OR WHATEVER\nTHE HELL YOU DO", 0.3, RED); appear_at(t3, f(0.68))
        cam_key(c, 1, (0.0, -3.2, 1.9), (0, 0.6, 1.8), lens=26); cam_key(c, N, (0.0, -2.6, 1.9), (0, -0.2, 1.8), lens=28)

    elif name == "land":
        reset((0.98, 0.8, 0.6)); outdoor(ground=(0.6, 0.65, 0.45), asphalt=False)
        plane((8, 120), (0.28, 0.28, 0.3), (0, 0, 0.01))
        for y in range(-50, 51, 6): box((0.3, 3, 0.01), WHITE, (0, y, 0.02))
        A = airplane((0, 40, 10), rot=180, s=0.7)
        K(A, "location", 1, (0, 40, 10), "LINEAR"); K(A, "location", f(0.15), (0, 12, 1.4), "LINEAR")
        K(A, "location", f(0.2), (0, 6, 2.2)); K(A, "location", f(0.27), (0, 2, 1.3)); K(A, "location", N, (0, -12, 1.3))
        K(A, "rotation_euler", f(0.15), (R(-6), 0, R(180))); K(A, "rotation_euler", f(0.22), (R(8), R(10), R(180))); K(A, "rotation_euler", f(0.3), (0, 0, R(180)))
        sparks(f(0.15), f(0.32), (0, 10, 0.2), n=24)
        shk(f(0.15), f(0.3), amp=0.1)
        t1 = cap("THEY LAND", 0.5, WHITE); appear_at(t1, f(0.12)); hide_from(t1, f(0.35))
        t2 = cap("*CLAP CLAP CLAP*", 0.42, GOLD); appear_at(t2, f(0.37)); hide_from(t2, f(0.62))
        t3 = cap("HOLY SHIT,\nIT WORKED", 0.45, RED); appear_at(t3, f(0.66))
        confetti(f(0.37), f(0.62), (0, 2, 2), n=30, h=5)
        cam_key(c, 1, (12.0, 4.0, 3.0), (0, 30, 6.0), lens=24); cam_key(c, f(0.15), (12.0, 2.0, 2.5), (0, 12, 1.5), lens=24)
        cam_key(c, f(0.3), (12.0, -4.0, 2.5), (0, 2, 1.5), lens=24); cam_key(c, N, (11.0, -16.0, 2.5), (0, -10, 1.5), lens=24)

    elif name == "aisle":
        cb = cabin(rows=(0.0, 1.6, -1.6, 3.2))
        K(cb["sb_on"], "scale", 1, (0.62, 0.07, 0.18), "CONSTANT")
        for k, fr in enumerate(range(f(0.15), N, 12)): K(cb["sb_on"], "scale", fr, (0.62, 0.07, 0.18) if k % 2 == 0 else (0.58, 0.07, 0.16), "CONSTANT")
        G = goose(rot=0, s=2.0); G["root"].location = (-2.1, -0.4, 0)
        K(G["root"], "location", 1, (-1.0, -0.2, 0.6)); K(G["root"], "location", f(0.15), (-2.1, -0.4, 0))
        goose_bob(G, f(0.2), N, seed=4)
        D = dale((-2.1, 1.6, 0), 0)
        Ro = kangaroo((-2.1, 3.0, 0), s=1.1)
        rnd = random.Random(8)
        for i in range(3):
            P = person("pax%d" % i, shirt=[(0.3, 0.5, 0.3), (0.6, 0.2, 0.2), (0.9, 0.8, 0.3)][i], hat=None, belly=bool(i % 2), mustache=False)
            P["root"].location = (-2.1, 4.4 + i * 1.3, 0); P["root"].scale = (0.9, 0.9, 0.9)
        expr(D, f(0.4), eyes="closed")
        tm = sign("40:00", (-2.1, -0.6, 2.85), size=(1.2, 0.04, 0.45), color=(0.05, 0.08, 0.05), tcol=(0.3, 1.0, 0.35), tsize=0.32)
        appear_at(tm, f(0.5))
        t1 = cap("SEATBELT SIGN: ON", 0.32, GOLD); appear_at(t1, f(0.12)); hide_from(t1, f(0.45))
        t2 = cap("FORTY MINUTES", 0.42, WHITE); appear_at(t2, f(0.5)); hide_from(t2, f(0.72))
        t3 = cap("SELFISH TURD", 0.5, RED); appear_at(t3, f(0.75))
        cam_key(c, 1, (-1.6, -4.0, 2.2), (-2.0, 0.8, 1.6), lens=25); cam_key(c, N, (-1.7, -3.4, 2.2), (-2.1, 0.8, 1.6), lens=26)

    elif name == "denver":
        reset((0.85, 0.88, 0.92))
        plane((60, 60), (0.7, 0.66, 0.6))
        for x in range(-20, 21, 2): box((0.05, 60, 0.01), (0.6, 0.56, 0.5), (x, 0, 0.005))
        box((60, 0.3, 8), (0.9, 0.92, 0.95), (0, 8, 4))
        for x in range(-12, 13, 4): box((3.5, 0.1, 5), (0.55, 0.75, 0.95), (x, 7.8, 3.5))
        sg = sign("DENVER", (0, 7.5, 6.8), size=(6.0, 0.1, 1.2), color=(0.1, 0.3, 0.6), tsize=0.9)
        gt = sign("GATE B47\nALBUQUERQUE", (3.5, 5.5, 2.8), size=(2.6, 0.08, 1.1), color=(0.1, 0.1, 0.12), tcol=GOLD, tsize=0.38)
        cyl(0.06, 2.3, STEEL, (3.5, 5.55, 1.15))
        D = dale((0, 0, 0), 0)
        walk(D, 1, f(0.45), (-4.0, -1.5, 0), (2.0, 3.5, 0), step=4, bob=0.1); face(D, -40, 1)
        arms(D, 1, l=(-40, 10), r=(40, 10))
        for k, fr in enumerate(range(1, f(0.45), 8)): arms(D, fr, l=(40 if k % 2 else -40, 10), r=(-40 if k % 2 else 40, 10))
        K(D["root"], "rotation_euler", f(0.45), (0, 0, R(-40))); K(D["root"], "rotation_euler", f(0.5), (0, 0, R(0)))
        bp = empty("pass", D["hands"][1], (0, -0.2, -0.05)); bp.rotation_euler = (R(95), 0, 0)
        box((0.7, 0.02, 0.35), WHITE, (0, 0, 0), bp); box((0.7, 0.025, 0.08), BLUE, (0, -0.002, 0.14), bp)
        text("DALE AIR", 0.05, WHITE, (0, -0.02, 0.14), bp, extrude=0.003)
        text("DEN > ABQ", 0.07, BLACK, (-0.12, -0.02, 0.04), bp, extrude=0.003)
        text("SEAT 23B", 0.09, BLACK, (-0.12, -0.02, -0.08), bp, extrude=0.003)
        text("MIDDLE", 0.07, RED, (0.22, -0.02, -0.08), bp, extrude=0.003)
        appear_at(bp, f(0.48))
        arms(D, f(0.48), l=(0, 10), r=(95, 15))
        expr(D, f(0.6), eyes="wide", mouth="open"); expr(D, f(0.8), eyes="closed", mouth="flat")
        K(D["root"], "scale", f(0.82), (1, 1, 1)); K(D["root"], "scale", N, (1, 1, 0.86))
        t1 = cap("JUST DENVER", 0.45, WHITE); appear_at(t1, f(0.03)); hide_from(t1, f(0.3))
        t2 = cap("SEAT 23B", 0.5, GOLD); appear_at(t2, f(0.62)); hide_from(t2, f(0.8))
        t3 = cap("...MIDDLE", 0.55, RED); appear_at(t3, f(0.82))
        cam_key(c, 1, (-0.5, -8.0, 3.0), (0, 2, 1.6), lens=24); cam_key(c, f(0.45), (1.0, -3.5, 2.4), (2.0, 3.5, 1.6), lens=26)
        cam_key(c, f(0.52), (2.0, 0.4, 2.2), (2.3, 3.0, 1.9), lens=28, kind="CONSTANT"); cam_key(c, N, (2.05, 0.8, 2.15), (2.3, 3.0, 1.85), lens=29)

    finalize_caps()
    for a, k in pending: shake(c, *a, **k)
    return N


if __name__ == "__main__":
    import bpy
    k = int(sys.argv[1]); N = int(sys.argv[2]); out = sys.argv[3]
    build(SHOTS[k][1], N)
    from kit import render_frames
    render_frames(out, N)
