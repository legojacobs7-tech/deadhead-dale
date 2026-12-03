"""Episode 25: The Laundromat."""
import sys, random, math
sys.path.insert(0, "/home/claude/deadhead-dale/studio")

S = ["Dale hauls three garbage bags of dirty-ass laundry into a laundromat in Boise.",
     "He crams it all into washer number nine. The display says: forty-one minutes.",
     "Washer nine burps, and a voice inside goes, Jesus Christ, what the hell did you do in these jeans?",
     "Thirty-eight minutes. The change machine eats Dale's five-dollar bill and spits out one quarter and a dirty look.",
     "Thirty-one minutes. The folding table is folding somebody else's underwear all by itself, snotty as shit about it.",
     "The lady at the next machine is washing one single sock, and she's been sitting there since 1994, waiting on that damn thing.",
     "Twenty-six minutes. Dale's good flannel presses its face to the glass and mouths, help me, you dumbass.",
     "Twenty minutes. Dale opens dryer six to check for coins, and there's a staircase going down inside it, which is some weird shit.",
     "He goes down. At the bottom is a tiny casino, and every table is a spinning dryer.",
     "The dealer is a ball of lint named Ronnie, crusty, gray, and rude as hell.",
     "Ronnie deals blackjack with old receipts. Dale bets his one quarter.",
     "Dale wins. He wins again. He wins three hundred loose socks, two wedding rings and a gum wrapper, and Ronnie's getting real fucking twitchy.",
     "Ronnie says he's counting cards. Dale can't even count to twenty without taking his goddamn boots off.",
     "Security is two dryer sheets in sunglasses, and they throw Dale out through the lint trap, ass-first.",
     "Twelve minutes. Dale's back on the laundromat floor, smelling like Spring Meadow, and nobody even noticed he was gone.",
     "He gives one of his three hundred socks to the single-sock lady. It's not hers. She takes it anyway and cries like hell.",
     "Five minutes. The change machine coughs up his five bucks, all in pennies, the passive-aggressive prick.",
     "Zero minutes. Dale opens washer nine. Everything he owns has shrunk to doll size, including his good goddamn boxers.",
     "His flannel fits a hamster now, and the hamster in the corner already has it on, strutting around like a little shit.",
     "Dale drives home with all his clothes in one sandwich bag, and his washer takes one look at him, spits out a bolt and quits for good, the useless bastard."]

SHOTS = [(0, "arrive"), (1, "cram"), (2, "burp"), (3, "change"), (4, "fold"), (5, "sock"), (6, "flannel"), (7, "stairs"),
         (8, "casino"), (9, "ronnie"), (10, "deal"), (11, "wins"), (12, "count"), (13, "security"), (14, "back"),
         (15, "give"), (16, "pennies"), (17, "shrunk"), (18, "hamster"), (19, "home")]

SFX = {"arrive": [(0.1, "ring", 0.3)], "cram": [(0.2, "grind", 0.3), (0.75, "ding", 0.4)], "burp": [(0.08, "burp", 0.7)],
       "change": [(0.25, "chomp", 0.5), (0.55, "ding", 0.3), (0.8, "buzz", 0.3)], "fold": [(0.3, "whoosh", 0.3), (0.55, "whoosh", 0.3)],
       "sock": [(0.3, "grind", 0.25)], "flannel": [(0.35, "ring", 0.2), (0.75, "sob", 0.3)],
       "stairs": [(0.25, "cha", 0.3), (0.6, "whoosh", 0.4)], "casino": [(0.3, "party", 0.35), (0.6, "ding", 0.3)],
       "ronnie": [(0.6, "buzz", 0.3)], "deal": [(0.15, "whoosh", 0.3), (0.3, "whoosh", 0.3), (0.75, "ding", 0.4)],
       "wins": [(0.05, "ding", 0.4), (0.15, "ding", 0.4), (0.3, "party", 0.5), (0.8, "buzz", 0.3)],
       "count": [(0.55, "picfall", 0.4)], "security": [(0.6, "whoosh", 0.5), (0.72, "crash", 0.5)],
       "back": [(0.05, "crash", 0.4), (0.45, "ding", 0.3)], "give": [(0.85, "sob", 0.5)], "pennies": [(0.35, "cha", 0.5), (0.45, "picfall", 0.4)],
       "shrunk": [(0.3, "ding", 0.3), (0.6, "horn", 0.3)], "hamster": [(0.4, "party", 0.3)],
       "home": [(0.45, "crash", 0.4), (0.62, "buzz", 0.4), (0.8, "crash", 0.4)]}

GOLD = (0.95, 0.75, 0.15); RED = (0.85, 0.12, 0.1); BLUE = (0.15, 0.35, 0.75); SILVER = (0.82, 0.84, 0.9)
STEEL = (0.65, 0.67, 0.7); TILE = (0.86, 0.86, 0.82); WALL = (0.55, 0.78, 0.82); GLASS = (0.25, 0.4, 0.6)
LCD = (0.08, 0.1, 0.08); LCDG = (0.3, 1.0, 0.35); LINT = (0.62, 0.62, 0.64); FELT = (0.1, 0.5, 0.25)
CARPET = (0.45, 0.06, 0.1); PINK = (0.98, 0.6, 0.75); COPPER = (0.78, 0.42, 0.2); GREEN = (0.2, 0.6, 0.25)
HAM = (0.78, 0.55, 0.3); MINT = (0.6, 0.95, 0.7); BAGBLK = (0.08, 0.08, 0.1)
CLOTHES = [(0.78, 0.08, 0.06), (0.1, 0.2, 0.5), (0.95, 0.95, 0.93), (0.3, 0.5, 0.3), (0.9, 0.8, 0.2), (0.5, 0.3, 0.15)]


def build(name, N):
    import bpy
    from kit import (reset, person, cam_key, shake, arms, walk, expr, talk, face, appear_at, hide_from, K, box, ball,
                     cyl, cone, plane, text, empty, R, WHITE, BLACK, SKIN, BOOT, BROWN, MOUTH, sign, confetti, outdoor, cry,
                     storefront, car, semi, PLAID)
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

    def timer(txt, loc=None, parent=None, size=None):
        w = empty("tmw", None, (0, 0, 0)); g = empty("timer", w, (0, 0, 0))
        box((3.4, 1.5, 0.05), LCD, (0, 0, -0.06), g); box((3.6, 1.7, 0.04), STEEL, (0, 0, -0.1), g)
        text(txt, 1.0, LCDG, (0, 0, 0), g, rot=(0, 0, 0), extrude=0.02)
        caps.append((w, g, 6, 0.55, 0.84))
        return g

    def finalize_caps():
        import bpy as _b
        sc = _b.context.scene; cam = sc.camera
        for w, t, ml, size, yrel in caps:
            sc.frame_set(int(t.get("_fin", 1))); hh = 18.0 / cam.data.lens
            s = min(0.25 if size >= 0.3 else 0.19, 2.1 / ml) * hh
            w.parent = cam; w.location = (0, yrel * hh, -1.0); w.scale = (s, s, s)
        sc.frame_set(1)

    def room(bg=(0.7, 0.88, 0.9)):
        reset(bg)
        plane((40, 40), TILE)
        for x in range(-20, 21, 2):
            for y in range(-20, 21, 2):
                if (x + y) % 4 == 0: box((2, 2, 0.01), (0.75, 0.75, 0.72), (x + 1, y + 1, 0.005))
        box((40, 0.3, 8), WALL, (0, 5, 4)); box((40, 0.32, 0.5), (0.95, 0.55, 0.15), (0, 4.98, 3.2))
        text("SUDS-O-RAMA", 0.5, WHITE, (-4.5, 4.8, 3.8))

    def facebits(parent, loc, s=1.0, mouth_w=0.2, col=BLACK):
        x0, y0, z0 = loc
        for x in (-0.1, 0.1): box((0.07 * s, 0.03, 0.1 * s), col, (x0 + x * s, y0, z0 + 0.08 * s), parent)
        flat = box((mouth_w * s, 0.03, 0.035 * s), col, (x0, y0, z0 - 0.08 * s), parent)
        op = box((mouth_w * 0.9 * s, 0.03, 0.12 * s), MOUTH, (x0, y0, z0 - 0.09 * s), parent); op["_s"] = tuple(op.scale); flat["_s"] = tuple(flat.scale)
        op.scale = (0, 0, 0)
        return dict(flat=flat, open=op)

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

    def washer(loc, num="9", s=1.0, label=None, body=WHITE, clothes=True, spin=None, door_open=None):
        g = empty("washer", None, loc); g.scale = (s, s, s)
        box((1.2, 1.0, 1.35), body, (0, 0, 0.675), g)
        box((1.2, 0.08, 0.3), (0.75, 0.78, 0.82), (0, -0.48, 1.2), g)
        lcd = box((0.42, 0.04, 0.16), LCD, (0.25, -0.53, 1.2), g)
        text(label or num, 0.16, BLUE, (-0.32, -0.54, 1.2), g, extrude=0.01)
        hinge = empty("hinge", g, (-0.42, -0.52, 0.62))
        cyl(0.42, 0.04, SILVER, (0.42, 0, 0), hinge, rot=(R(90), 0, 0), verts=20)
        gl = cyl(0.33, 0.01, GLASS, (0.42, -0.025, 0), hinge, rot=(R(90), 0, 0), verts=20)
        drum = empty("drum", g, (0, -0.56, 0.62))
        if clothes:
            rnd = random.Random(int(loc[0] * 10) + 3)
            for i in range(7):
                a = i / 7 * 2 * math.pi; r = rnd.uniform(0.08, 0.24)
                box((0.14, 0.01, 0.1), rnd.choice(CLOTHES), (r * math.cos(a), 0, r * math.sin(a)), drum, rot=(0, a, 0))
        if spin:
            K(drum, "rotation_euler", spin[0], (0, 0, 0), "LINEAR"); K(drum, "rotation_euler", spin[1], (0, R(-360 * (spin[1] - spin[0]) / 24), 0), "LINEAR")
        if door_open:
            K(hinge, "rotation_euler", door_open[0], (0, 0, 0)); K(hinge, "rotation_euler", door_open[1], (0, 0, R(-110)))
        return dict(root=g, hinge=hinge, drum=drum, lcd=lcd)

    def change_machine(loc, rot=0):
        g = empty("chg", None, loc); g.rotation_euler = (0, 0, R(rot))
        box((1.0, 0.8, 2.0), (0.45, 0.48, 0.52), (0, 0, 1.0), g)
        box((0.9, 0.05, 0.25), GOLD, (0, -0.42, 1.8), g); text("CHANGE", 0.16, BLACK, (0, -0.46, 1.8), g, extrude=0.01)
        box((0.5, 0.05, 0.06), BLACK, (0, -0.42, 1.05), g)  # bill slot
        box((0.5, 0.25, 0.15), (0.3, 0.3, 0.32), (0, -0.48, 0.35), g)  # tray
        Fc = facebits(g, (0, -0.42, 1.38), s=2.0)
        brow = [box((0.22, 0.03, 0.04), BLACK, (x, -0.43, 1.6), g, rot=(0, R(-20 if x < 0 else 20), 0)) for x in (-0.2, 0.2)]
        return dict(root=g, face=Fc)

    def lady(loc, rot=0, tears=False):
        P = person("lady", shirt=PINK, pants=(0.45, 0.35, 0.6), hat=None, belly=False, mustache=False, hair=(0.78, 0.78, 0.8), tears=tears)
        ball((1.0, 0.95, 0.55), (0.78, 0.78, 0.8), (0, 0.08, 0.72), P["neck"], sub=2)  # big gray perm
        for x in (-0.15, 0.15): box((0.2, 0.03, 0.14), (0.3, 0.3, 0.3), (x, -0.42, 0.4), P["neck"])  # glasses
        P["root"].location = loc; face(P, rot); return P

    def chair(loc, rot=0):
        g = empty("chair", None, loc); g.rotation_euler = (0, 0, R(rot))
        box((0.7, 0.7, 0.08), (0.95, 0.55, 0.15), (0, 0, 0.5), g); box((0.7, 0.08, 0.7), (0.95, 0.55, 0.15), (0, 0.32, 0.85), g)
        for x in (-0.3, 0.3):
            for y in (-0.3, 0.3): box((0.05, 0.05, 0.5), STEEL, (x, y, 0.25), g)
        return g

    def sit(P, chair_loc):
        P["root"].location = (chair_loc[0], chair_loc[1], chair_loc[2] - 0.35)
        for lp in P["legs"]: lp.rotation_euler = (R(80), 0, 0)

    def sock(loc, col=WHITE, s=1.0, parent=None, rot=(0, 0, 0)):
        g = empty("sock", parent, loc); g.scale = (s, s, s); g.rotation_euler = rot
        box((0.12, 0.1, 0.4), col, (0, 0, 0.2), g); box((0.12, 0.25, 0.1), col, (0, -0.08, 0.0), g)
        box((0.13, 0.11, 0.06), RED, (0, 0, 0.38), g)
        return g

    def ronnie(loc, s=1.0):
        g = empty("ronnie", None, loc); g.scale = (s, s, s)
        body = empty("rbody", g, (0, 0, 0))
        ball((1.0, 0.9, 0.9), LINT, (0, 0, 0.45), body, sub=2)
        rnd = random.Random(9)
        for i in range(16):
            a = rnd.uniform(0, 6.28); b = rnd.uniform(-1.2, 1.2)
            ball((0.22, 0.22, 0.22), (0.55, 0.55, 0.57) if i % 2 else (0.7, 0.7, 0.72),
                 (0.5 * math.cos(a) * math.cos(b), 0.45 * math.sin(a) * math.cos(b), 0.45 + 0.45 * math.sin(b)), body)
        for x in (-0.15, 0.15):
            box((0.14, 0.03, 0.12), WHITE, (x, -0.46, 0.58), body); box((0.06, 0.04, 0.07), BLACK, (x, -0.48, 0.57), body)
            box((0.2, 0.03, 0.04), (0.35, 0.35, 0.37), (x, -0.47, 0.7), body, rot=(0, R(-20 if x < 0 else 20), 0))
        Fc = facebits(body, (0, -0.47, 0.36), s=1.0, mouth_w=0.25)
        vz = empty("visor", body, (0, -0.05, 0.85)); box((0.75, 0.55, 0.04), (0.1, 0.65, 0.3), (0, -0.25, 0), vz, rot=(R(-12), 0, 0))
        box((0.8, 0.5, 0.08), (0.1, 0.65, 0.3), (0, 0.05, 0.03), vz)
        box((0.24, 0.04, 0.1), RED, (0, -0.47, 0.12), body)  # bow tie
        return dict(root=g, body=body, face=Fc)

    def twitch(o, f0, f1, amp=0.05, rate=2, seed=0):
        rnd = random.Random(seed); base = tuple(o.location)
        for fr in range(f0, f1, rate):
            K(o, "location", fr, (base[0] + rnd.uniform(-amp, amp), base[1], base[2] + rnd.uniform(-amp, amp)), "CONSTANT")
        K(o, "location", f1, base, "CONSTANT")

    def receipt(loc, parent=None, rot=(0, 0, 0)):
        g = empty("rcpt", parent, loc); g.rotation_euler = rot
        box((0.32, 0.5, 0.01), (0.97, 0.96, 0.9), (0, 0, 0), g)
        for i in range(4): box((0.22, 0.03, 0.012), (0.5, 0.5, 0.5), (0, -0.15 + i * 0.1, 0.005), g)
        return g

    def coin(loc, parent=None, col=GOLD, r=0.08):
        return cyl(r, 0.02, col, loc, parent, verts=12)

    def dryer_table(loc, spin_f=None, felt=True):
        g = empty("dtable", None, loc)
        box((1.4, 1.4, 0.9), WHITE, (0, 0, 0.45), g)
        cyl(0.5, 0.92, (0.3, 0.3, 0.32), (0, 0, 0.45), g, verts=16)
        top = empty("top", g, (0, 0, 0.95))
        cyl(0.75, 0.08, FELT if felt else SILVER, (0, 0, 0), top, verts=20)
        for i in range(4):
            a = i * math.pi / 2; box((0.18, 0.26, 0.01), WHITE, (0.45 * math.cos(a), 0.45 * math.sin(a), 0.05), top, rot=(0, 0, a))
        if spin_f:
            K(top, "rotation_euler", spin_f[0], (0, 0, 0), "LINEAR"); K(top, "rotation_euler", spin_f[1], (0, 0, R(-(spin_f[1] - spin_f[0]) * 12)), "LINEAR")
        return g

    def casino_room():
        reset((0.12, 0.04, 0.08))
        plane((60, 60), CARPET)
        rnd = random.Random(5)
        for i in range(70):
            box((0.25, 0.25, 0.01), GOLD if i % 2 else (0.15, 0.3, 0.6), (rnd.uniform(-10, 10), rnd.uniform(-6, 10), 0.01), rot=(0, 0, R(45)))
        box((40, 0.3, 9), (0.3, 0.05, 0.1), (0, 7, 4.5))
        for x in range(-12, 13, 2):
            ball((0.25, 0.1, 0.25), (1.0, 0.85, 0.3), (x, 6.8, 4.5)); ball((0.25, 0.1, 0.25), (1.0, 0.85, 0.3), (x + 1, 6.8, 5.3))
        sg = sign("CASINO\nDE LINT", (0, 6.7, 6.6), size=(5.0, 0.1, 2.0), color=(0.1, 0.05, 0.08), tcol=GOLD, tsize=0.7)

    def hamster(loc, s=1.0, flannel=True):
        g = empty("hamster", None, loc); g.scale = (s, s, s)
        body = empty("hb", g, (0, 0, 0))
        ball((0.8, 1.0, 0.7), HAM, (0, 0, 0.38), body, sub=2)
        if flannel:
            box((0.86, 0.7, 0.55), PLAID, (0, 0.05, 0.42), body)
            for z in (0.3, 0.5): box((0.88, 0.72, 0.04), (0.3, 0.02, 0.02), (0, 0.05, z), body)
            for x in (-0.2, 0.2): box((0.04, 0.72, 0.56), (0.3, 0.02, 0.02), (x, 0.05, 0.42), body)
        ball((0.55, 0.5, 0.5), HAM, (0, -0.48, 0.55), body, sub=2)
        ball((0.3, 0.2, 0.22), (0.98, 0.9, 0.8), (0, -0.7, 0.48), body)
        for x in (-0.2, 0.2):
            ball((0.16, 0.08, 0.16), (0.9, 0.6, 0.55), (x, -0.45, 0.82), body)
            box((0.07, 0.03, 0.09), BLACK, (x * 0.6, -0.73, 0.64), body)
        box((0.07, 0.03, 0.05), (0.9, 0.5, 0.5), (0, -0.8, 0.52), body)
        return dict(root=g, body=body)

    def bag(loc, s=1.0, parent=None, col=BAGBLK):
        g = empty("bag", parent, loc); g.scale = (s, s, s)
        ball((0.7, 0.6, 0.8), col, (0, 0, 0.4), g, sub=2); cone(0.12, 0.02, 0.2, col, (0, 0, 0.85), g)
        return g

    def lint_trap(loc, s=1.0):
        g = empty("trap", None, loc); g.scale = (s, s, s)
        box((1.6, 0.2, 0.6), STEEL, (0, 0, 0), g)
        for i in range(7): box((0.08, 0.05, 0.5), (0.2, 0.2, 0.22), (-0.6 + i * 0.2, -0.11, 0), g)
        return g

    def dsheet(loc, rot=0):
        g = empty("sheet", None, loc); g.rotation_euler = (0, 0, R(rot))
        box((0.9, 0.04, 1.4), (0.97, 0.97, 1.0), (0, 0, 0.9), g)
        for x in (-0.16, 0.16): box((0.26, 0.06, 0.14), BLACK, (x, -0.04, 1.35), g)
        box((0.1, 0.06, 0.04), BLACK, (0, -0.04, 1.37), g)
        box((0.3, 0.05, 0.035), BLACK, (0, -0.04, 1.1), g)
        text("SECURITY", 0.12, BLACK, (0, -0.05, 0.7), g, extrude=0.01)
        arms_ = []
        for sgn in (-1, 1):
            a = empty("sarm", g, (sgn * 0.45, 0, 1.0)); box((0.5, 0.03, 0.18), (0.97, 0.97, 1.0), (sgn * 0.25, 0, 0), a); arms_.append(a)
        return dict(root=g, arms=arms_)

    # ------------------------------------------------------------ shots
    if name == "arrive":
        reset((0.98, 0.82, 0.6)); outdoor(ground=(0.6, 0.65, 0.4))
        storefront((0, 7, 0), label="LAUNDROMAT", accent=(0.1, 0.6, 0.75))
        semi((-9, 1.5, 0), rot=90)
        sn = sign("BOISE, ID", (5.8, 3.0, 1.8), size=(2.6, 0.12, 0.8), color=(0.1, 0.4, 0.2), tsize=0.42)
        cyl(0.08, 1.8, (0.5, 0.5, 0.5), (5.8, 3.05, 0.7))
        D = dale((0, 0, 0), 180)
        walk(D, 1, f(0.9), (-2.0, -4.5, 0), (0.0, 1.5, 0))
        K(D["root"], "rotation_euler", 1, (0, 0, R(150)))
        arms(D, 1, l=(-20, 20), r=(-20, 20))
        bag((0, 0, -0.2), 0.55, D["hands"][0]); bag((0, 0, -0.2), 0.55, D["hands"][1])
        b3 = bag((0, 0.25, 0.85), 0.75, D["torso"])
        t1 = cap("DIRTY-ASS", 0.8, (0.62, 0.42, 0.18), (0, 0.5, 4.6)); appear_at(t1, f(0.2)); hide_from(t1, f(0.45))
        t2 = cap("DIRTY-ASS\nLAUNDRY", 0.8, WHITE, (0, 0.5, 3.8)); appear_at(t2, f(0.45))
        cam_key(c, 1, (2.5, -10.0, 2.4), (0, 1, 2.6), lens=26); cam_key(c, N, (1.5, -7.5, 2.2), (0, 2, 2.6), lens=27)

    elif name == "cram":
        room()
        Ws = [washer((x, 3.4, 0), num=str(n)) for x, n in ((-2.6, "7"), (-1.3, "8"), (0, "9"), (1.3, "10"), (2.6, "11"))]
        W = washer((0, 3.4, 0), num="9", door_open=(1, 2), clothes=False)
        D = dale((-1.2, 1.7, 0), 35)
        bgs = [bag((-1.9 + i * 0.35, 1.2 + (i % 2) * 0.3, 0), 0.6) for i in range(3)]
        for i, b in enumerate(bgs):
            a = f(0.1 + i * 0.15)
            K(b, "location", a, tuple(b.location)); K(b, "location", a + 6, (-0.5, 2.4, 1.2)); K(b, "scale", a + 6, (0.6, 0.6, 0.6))
            K(b, "location", a + 12, (0, 3.1, 0.62)); K(b, "scale", a + 12, (0.0, 0.0, 0.0))
            arms(D, a, r=(20, 10)); arms(D, a + 6, r=(90, 0)); arms(D, a + 10, r=(110, 0))
        shk(f(0.2), f(0.55), amp=0.03)
        tm = timer("41:00", (0.0, 2.8, 2.9), size=0.38); appear_at(tm, f(0.62))
        t1 = cap("FORTY-ONE MINUTES", 0.26, WHITE, (0, 2.8, 2.35)); appear_at(t1, f(0.7))
        cam_key(c, 1, (0.6, -2.4, 2.6), (0, 2.6, 1.4), lens=26); cam_key(c, N, (0.3, -1.8, 2.5), (0, 2.8, 1.6), lens=28)

    elif name == "burp":
        room()
        W = washer((0, 2.0, 0), num="9", s=1.6, spin=(1, N))
        Fc = facebits(W["root"], (0, -0.6, 0.62), s=1.4, mouth_w=0.28, col=WHITE)
        for k, fr in enumerate(range(1, f(0.2), 3)): K(W["root"], "scale", fr, (1.6, 1.6, 1.6) if k % 2 else (1.75, 1.6, 1.5))
        K(W["root"], "scale", f(0.2), (1.6, 1.6, 1.6))
        ftalk(Fc, f(0.28), f(0.95))
        t0 = cap("*BURP*", 0.5, GREEN, (0.0, 1.0, 3.2)); appear_at(t0, f(0.05)); hide_from(t0, f(0.26))
        t1 = cap("JESUS CHRIST", 0.4, WHITE, (0.0, 1.0, 3.3)); appear_at(t1, f(0.3)); hide_from(t1, f(0.55))
        t2 = cap("WHAT THE HELL\nDID YOU DO\nIN THESE JEANS?", 0.3, RED, (0.0, 1.0, 3.25)); appear_at(t2, f(0.58))
        D = dale((1.5, 0.6, 0), -30)
        expr(D, f(0.3), eyes="wide")
        cam_key(c, 1, (0.3, -2.8, 2.0), (0.2, 2.0, 1.8), lens=26); cam_key(c, N, (0.3, -2.3, 2.0), (0.2, 2.0, 1.9), lens=27)

    elif name == "change":
        room()
        Cm = change_machine((0.6, 2.4, 0))
        D = dale((-0.8, 1.4, 0), 40)
        bill = empty("bill", None, (-0.3, 1.6, 1.15)); box((0.45, 0.02, 0.2), (0.5, 0.75, 0.45), (0, 0, 0), bill)
        text("$5", 0.12, GREEN, (0, -0.02, 0), bill, extrude=0.005)
        arms(D, 1, r=(10, 10)); arms(D, f(0.12), r=(80, -20))
        K(bill, "location", f(0.15), (-0.3, 1.6, 1.15)); K(bill, "location", f(0.25), (0.55, 1.95, 1.05))
        K(bill, "scale", f(0.25), (1, 1, 1)); K(bill, "scale", f(0.32), (0, 1, 1), "LINEAR")
        ftalk(Cm["face"], f(0.22), f(0.32), rate=3)
        q = coin((0.6, 1.9, 0.5), col=SILVER, r=0.1); q.rotation_euler = (R(90), 0, 0)
        appear_at(q, f(0.5)); K(q, "location", f(0.5), (0.6, 1.9, 0.5)); K(q, "location", f(0.58), (0.0, 1.2, 1.4))
        tm = timer("38:00", (-0.3, 2.2, 3.4), size=0.32); hide_from(tm, f(0.2))
        t1 = cap("ONE QUARTER", 0.3, SILVER, (0, 1.3, 3.2)); appear_at(t1, f(0.52)); hide_from(t1, f(0.72))
        t2 = cap("AND A\nDIRTY LOOK", 0.36, RED, (0, 1.3, 3.2)); appear_at(t2, f(0.75))
        expr(D, f(0.3), eyes="wide")
        cam_key(c, 1, (-0.2, -2.6, 2.5), (0.0, 2.0, 1.8), lens=26)
        cam_key(c, f(0.7), (0.2, -1.8, 2.3), (0.3, 2.0, 1.7), lens=27)
        cam_key(c, f(0.75), (0.6, -0.4, 1.6), (0.6, 2.4, 1.3), lens=28, kind="CONSTANT")
        cam_key(c, N, (0.6, -0.2, 1.6), (0.6, 2.4, 1.3), lens=29)

    elif name == "fold":
        room()
        box((3.2, 1.2, 0.1), (0.95, 0.95, 0.95), (0, 2.0, 0.95))
        for x in (-1.5, 1.5): box((0.1, 1.1, 0.9), STEEL, (x, 2.0, 0.45))
        tm = timer("31:00", (-0.3, 3.0, 2.7), size=0.32); hide_from(tm, f(0.2))
        ups = []
        for i in range(4):
            u = empty("undies", None, (-1.0 + i * 0.65, 1.9, 1.02))
            col = [(0.9, 0.4, 0.6), (0.3, 0.7, 0.95), (0.95, 0.9, 0.3), (0.95, 0.95, 0.95)][i]
            box((0.42, 0.34, 0.03), col, (0, 0, 0), u)
            fl = empty("flap", u, (0, 0.17, 0)); box((0.42, 0.25, 0.03), col, (0, 0.12, 0), fl)
            a = f(0.15 + i * 0.12)
            K(fl, "rotation_euler", a, (0, 0, 0)); K(fl, "rotation_euler", a + 6, (R(178), 0, 0))
            K(u, "location", a + 8, (-1.0 + i * 0.65, 1.9, 1.02)); K(u, "location", a + 14, (1.1, 2.1, 1.02 + i * 0.07))
            ups.append(u)
        Fc = facebits(None, (0, 1.39, 0.7), s=1.4, mouth_w=0.3)
        brow = [box((0.3, 0.03, 0.05), BLACK, (x, 1.39, 0.98), rot=(0, R(15 if x < 0 else -15), 0)) for x in (-0.15, 0.15)]
        nose = cone(0.08, 0, 0.35, (0.9, 0.9, 0.9), (0, 1.25, 0.85), rot=(R(80), 0, 0))
        ftalk(Fc, f(0.65), f(0.9))
        D = dale((2.2, 1.0, 0), -50)
        expr(D, f(0.4), eyes="wide")
        t1 = cap("SOMEBODY\nELSE'S UNDERWEAR", 0.28, WHITE, (0, 1.4, 2.6)); appear_at(t1, f(0.22)); hide_from(t1, f(0.62))
        t2 = cap("SNOTTY AS SHIT", 0.38, RED, (0, 1.4, 2.6)); appear_at(t2, f(0.66))
        cam_key(c, 1, (0.4, -2.2, 2.6), (0.2, 2.0, 1.2), lens=26); cam_key(c, N, (0.4, -1.8, 2.4), (0.2, 2.0, 1.3), lens=27)

    elif name == "sock":
        room()
        W = washer((-0.7, 3.0, 0), num="10", clothes=False, spin=(1, N))
        sk = sock((0.15, -0.03, -0.1), WHITE, 0.6, W["drum"], rot=(0, 0, R(90)))
        ch = chair((0.9, 2.6, 0), rot=200); L = lady((0.9, 2.6, 0.5), 200); sit(L, (0.9, 2.6, 0.5))
        arms(L, 1, l=(50, 10), r=(50, -10))
        for k, fr in enumerate(range(1, N, 30)): expr(L, fr + 25, eyes="closed"); expr(L, fr + 28, eyes="normal")
        cw = empty("cobweb", None, (1.5, 2.6, 1.7))
        for a in range(4): box((0.9, 0.01, 0.01), (0.9, 0.9, 0.9), (0, -0.0, 0), cw, rot=(0, R(a * 45), 0))
        t1 = cap("ONE SINGLE SOCK", 0.34, WHITE, (0, 2.0, 3.0)); appear_at(t1, f(0.2)); hide_from(t1, f(0.5))
        t2 = cap("SINCE 1994", 0.55, GOLD, (0, 2.0, 3.0)); appear_at(t2, f(0.52))
        cam_key(c, 1, (-0.7, 0.6, 1.4), (-0.7, 3.0, 0.75), lens=28)
        cam_key(c, f(0.45), (-0.5, 0.2, 1.6), (-0.6, 3.0, 0.8), lens=28, kind="CONSTANT")
        cam_key(c, f(0.48), (0.1, -1.6, 1.8), (0.1, 2.7, 1.0), lens=26)
        cam_key(c, N, (0.2, -1.4, 1.9), (0.2, 2.7, 1.25), lens=26)

    elif name == "flannel":
        room()
        W = washer((0, 1.5, 0), num="9", s=2.0, clothes=False)
        fl = empty("flan", W["drum"], (0, 0, 0))
        box((0.5, 0.02, 0.46), PLAID, (0, 0, 0), fl)
        for z in (-0.1, 0.1): box((0.52, 0.025, 0.03), (0.3, 0.02, 0.02), (0, -0.002, z), fl)
        for x in (-0.12, 0.12): box((0.03, 0.025, 0.48), (0.3, 0.02, 0.02), (x, -0.002, 0), fl)
        for x in (-0.08, 0.08): box((0.05, 0.03, 0.07), WHITE, (x, -0.02, 0.08), fl)
        Fc = facebits(fl, (0, -0.025, -0.04), s=0.5, mouth_w=0.25)
        K(fl, "location", 1, (0, 0.0, 0)); K(fl, "location", f(0.25), (0, -0.02, 0)); K(fl, "scale", f(0.25), (1.2, 1, 1.2))
        hs = [box((0.08, 0.025, 0.08), PLAID, (x, -0.04, 0.0), fl) for x in (-0.3, 0.3)]
        for k, fr in enumerate(range(f(0.3), N, 6)):
            K(hs[0], "location", fr, (-0.3, -0.04, 0.05 if k % 2 else -0.05)); K(hs[1], "location", fr, (0.3, -0.04, -0.05 if k % 2 else 0.05))
        ftalk(Fc, f(0.5), f(0.9), rate=5)
        tm = timer("26:00", (0, 0.4, 3.1), size=0.3); hide_from(tm, f(0.22))
        t1 = cap("HELP ME", 0.45, WHITE, (0, 0.4, 3.05)); appear_at(t1, f(0.52)); hide_from(t1, f(0.74))
        t2 = cap("YOU DUMBASS", 0.45, RED, (0, 0.4, 3.05)); appear_at(t2, f(0.76))
        cam_key(c, 1, (0.0, -2.2, 1.6), (0, 1.5, 1.3), lens=28); cam_key(c, N, (0.0, -1.6, 1.4), (0, 1.5, 1.3), lens=30)

    elif name == "stairs":
        room()
        W = washer((0.3, 3.0, 0), num="6", label="DRYER 6", s=1.7, clothes=False, door_open=(f(0.15), f(0.25)))
        inner = empty("inner", W["root"], (0, -0.505, 0.62))
        cyl(0.36, 0.005, (0.03, 0.03, 0.05), (0, 0, 0), inner, rot=(R(90), 0, 0), verts=20)
        for i in range(6):
            st = box((0.4 - i * 0.05, 0.004, 0.035), (0.85, 0.75, 0.5), (0, -0.004, -0.24 + i * 0.07), inner)
        lt = ball((0.07, 0.006, 0.07), (1, 0.9, 0.5), (0, -0.005, 0.24), inner)
        appear_at(inner, f(0.24), pop=False)
        D = dale((-1.0, 1.6, 0), 30)
        arms(D, f(0.1), r=(80, -30)); arms(D, f(0.3), r=(10, 10))
        expr(D, f(0.35), eyes="wide", mouth="open")
        tm = timer("20:00", (0, 1.8, 3.6), size=0.32); hide_from(tm, f(0.18))
        t1 = cap("A STAIRCASE", 0.38, GOLD, (0, 1.8, 3.6)); appear_at(t1, f(0.45)); hide_from(t1, f(0.72))
        t2 = cap("SOME WEIRD SHIT", 0.38, RED, (0, 1.8, 3.6)); appear_at(t2, f(0.74))
        cam_key(c, 1, (-0.6, -2.6, 2.6), (0.0, 2.4, 1.6), lens=26)
        cam_key(c, f(0.45), (0.0, -1.0, 2.2), (0.3, 2.4, 1.5), lens=27)
        cam_key(c, N, (0.3, 0.3, 1.25), (0.3, 3.0, 1.05), lens=30)

    elif name == "casino":
        casino_room()
        st = empty("stairs", None, (-2.4, 3.0, 0))
        for i in range(10): box((1.4, 0.5, 0.35 * (i + 1)), (0.6, 0.45, 0.3), (0, i * 0.5, 0.175 * (i + 1)), st)
        D = dale((0, 0, 0), 180)
        K(D["root"], "rotation_euler", 1, (0, 0, R(180)))
        for k in range(10):
            fr = f(0.03 + k * 0.03)
            K(D["root"], "location", fr, (-2.4, 3.0 + (9 - k) * 0.5, 0.35 * (10 - k)), "LINEAR")
        K(D["root"], "location", f(0.34), (-1.8, 1.2, 0)); K(D["root"], "rotation_euler", f(0.38), (0, 0, R(-20)))
        expr(D, f(0.4), eyes="wide")
        for i, (x, y) in enumerate(((-0.5, 2.5), (1.8, 2.0), (0.6, 4.6), (2.9, 4.2), (-1.6, 5.2))):
            dryer_table((x, y, 0), spin_f=(1, N))
        rnd = random.Random(3)
        for i in range(4):
            P = person("gam%d" % i, shirt=rnd.choice(CLOTHES), hat=None, belly=bool(i % 2), mustache=bool(i % 2),
                       hair=rnd.choice([(0.2, 0.15, 0.1), (0.7, 0.7, 0.7), (0.5, 0.3, 0.1)]))
            P["root"].location = [(0.5, 1.6, 0), (2.6, 1.3, 0), (1.3, 3.8, 0), (-0.6, 4.4, 0)][i]; P["root"].scale = (0.8, 0.8, 0.8)
            face(P, [20, -20, 160, 200][i])
        t1 = cap("TINY CASINO", 0.5, GOLD, (0, 0.5, 4.2)); appear_at(t1, f(0.38)); hide_from(t1, f(0.66))
        t2 = cap("EVERY TABLE IS\nA SPINNING DRYER", 0.32, WHITE, (0, 0.5, 4.1)); appear_at(t2, f(0.68))
        cam_key(c, 1, (-0.8, -4.5, 4.2), (-2.0, 3.5, 2.2), lens=24)
        cam_key(c, f(0.38), (-0.2, -5.5, 4.0), (0.5, 3.0, 1.4), lens=24)
        cam_key(c, N, (0.4, -4.8, 3.6), (0.6, 3.0, 1.4), lens=25)

    elif name == "ronnie":
        casino_room()
        dryer_table((0, 1.6, 0), spin_f=(1, N))
        Rn = ronnie((0, 2.6, 0.75), s=1.6); cyl(0.3, 0.8, (0.3, 0.3, 0.32), (0, 2.6, 0.4))
        ftalk(Rn["face"], f(0.55), f(0.95), rate=4)
        for k, fr in enumerate(range(1, N, 10)): K(Rn["body"], "rotation_euler", fr, (0, R(4 if k % 2 else -4), 0))
        t1 = cap("RONNIE", 0.6, GOLD, (0, 1.6, 3.7)); appear_at(t1, f(0.12)); hide_from(t1, f(0.42))
        t2 = cap("CRUSTY. GRAY.", 0.4, LINT, (0, 1.6, 3.75)); appear_at(t2, f(0.44)); hide_from(t2, f(0.7))
        t3 = cap("RUDE AS HELL", 0.48, RED, (0, 1.6, 3.7)); appear_at(t3, f(0.72))
        cam_key(c, 1, (0.0, -2.4, 2.4), (0, 2.6, 1.6), lens=26); cam_key(c, N, (0.0, -1.8, 2.2), (0, 2.6, 1.7), lens=28)

    elif name == "deal":
        casino_room()
        dryer_table((0, 1.6, 0), spin_f=(1, N))
        Rn = ronnie((0, 2.6, 0.8), s=1.3)
        D = dale((-0.4, 0.4, 0), 0); D["root"].rotation_euler = (0, 0, R(160))
        for i in range(3):
            rc = receipt((0, 2.4, 1.1), rot=(0, 0, 0))
            a = f(0.08 + i * 0.12)
            appear_at(rc, a); K(rc, "location", a, (0, 2.3, 1.2)); K(rc, "location", a + 8, (-0.3 + i * 0.3, 1.2, 1.06), "LINEAR")
            K(rc, "rotation_euler", a + 8, (0, 0, R(360 + i * 10)), "LINEAR")
        q = coin((0.3, 0.6, 1.4), col=SILVER, r=0.1)
        K(q, "location", f(0.6), (0.3, 0.6, 1.4)); K(q, "location", f(0.72), (0.4, 1.0, 1.06))
        appear_at(q, f(0.58))
        talk(D, f(0.6), f(0.75))
        t1 = cap("BLACKJACK", 0.45, GOLD, (0, 1.5, 3.3)); appear_at(t1, f(0.05)); hide_from(t1, f(0.32))
        t2 = cap("WITH OLD RECEIPTS", 0.34, WHITE, (0, 1.5, 3.3)); appear_at(t2, f(0.34)); hide_from(t2, f(0.58))
        t3 = cap("ALL IN: 25¢", 0.45, SILVER, (0, 1.5, 3.3)); appear_at(t3, f(0.62))
        cam_key(c, 1, (2.4, -1.4, 2.6), (0, 1.8, 1.3), lens=26); cam_key(c, N, (2.1, -1.1, 2.5), (0, 1.8, 1.3), lens=27)

    elif name == "wins":
        casino_room()
        dryer_table((0, 1.6, 0), spin_f=(1, N))
        Rn = ronnie((0, 2.6, 0.8), s=1.3)
        D = dale((-0.6, 0.4, 0), 0); D["root"].rotation_euler = (0, 0, R(160))
        arms(D, f(0.05), l=(150, 20), r=(150, -20)); arms(D, f(0.1), l=(20, 10), r=(20, 10)); arms(D, f(0.16), l=(150, 20), r=(150, -20))
        rnd = random.Random(7)
        for i in range(40):
            x = rnd.uniform(-1.4, 1.4); y = rnd.uniform(0.4, 1.8); fr = f(rnd.uniform(0.24, 0.55))
            sk = sock((x, y, 5), rnd.choice(CLOTHES + [WHITE, WHITE]), 0.7, rot=(rnd.uniform(0, 3), rnd.uniform(0, 3), 0))
            K(sk, "location", 1, (x, y, 6)); K(sk, "location", fr, (x, y, 5), "LINEAR"); K(sk, "location", fr + 20, (x, y, 1.0 + rnd.uniform(0, 0.6)), "LINEAR")
        for i, x in enumerate((-0.4, 0.4)):
            rg = cyl(0.12, 0.04, GOLD, (x, 1.2, 1.15), rot=(R(90), 0, 0), verts=12); appear_at(rg, f(0.5 + i * 0.04))
        gw = box((0.3, 0.02, 0.1), SILVER, (0, 1.0, 1.1)); appear_at(gw, f(0.6))
        twitch(Rn["root"], f(0.66), N, amp=0.06, rate=2)
        for x in (-0.2, 0.2):
            sw = ball((0.07, 0.07, 0.1), (0.5, 0.75, 1.0), (x * 1.3, 2.1, 1.75)); appear_at(sw, f(0.7))
        t1 = cap("WIN", 0.5, GOLD, (0, 1.2, 3.6)); appear_at(t1, f(0.03)); hide_from(t1, f(0.1))
        t1b = cap("WIN AGAIN", 0.5, GOLD, (0, 1.2, 3.6)); appear_at(t1b, f(0.11)); hide_from(t1b, f(0.22))
        t2 = cap("300 LOOSE SOCKS", 0.38, WHITE, (0, 1.2, 3.6)); appear_at(t2, f(0.25)); hide_from(t2, f(0.48))
        t3 = cap("2 WEDDING RINGS", 0.36, GOLD, (0, 1.2, 3.6)); appear_at(t3, f(0.5)); hide_from(t3, f(0.6))
        t4 = cap("1 GUM WRAPPER", 0.36, SILVER, (0, 1.2, 3.6)); appear_at(t4, f(0.61)); hide_from(t4, f(0.68))
        t5 = cap("REAL FUCKING\nTWITCHY", 0.42, RED, (0, 1.2, 3.55)); appear_at(t5, f(0.71))
        confetti(f(0.05), f(0.3), (0, 1.2, 0), n=30, h=4)
        cam_key(c, 1, (1.8, -2.2, 3.0), (-0.2, 1.6, 1.6), lens=25); cam_key(c, f(0.6), (1.6, -1.8, 2.9), (-0.2, 1.6, 1.6), lens=26)
        cam_key(c, f(0.66), (0.6, 0.6, 2.0), (0, 2.6, 1.6), lens=30, kind="CONSTANT"); cam_key(c, N, (0.6, 0.8, 2.0), (0, 2.6, 1.6), lens=31)

    elif name == "count":
        casino_room()
        Rn = ronnie((1.4, 2.6, 0.0), s=1.2)
        ftalk(Rn["face"], f(0.02), f(0.3))
        D = dale((-0.4, 1.2, 0), 20)
        bt = [box((0.34, 0.46, 0.17), BOOT, (-0.2 + i * 0.6, 0.5, 0.09)) for i in range(2)]
        for b in bt: appear_at(b, f(0.45))
        for lp in D["legs"]:
            for ch in lp.children:
                if abs(ch.location[2] + 0.84) < 0.01: hide_from(ch, f(0.45))
            for k in range(5):
                toe = ball((0.07, 0.08, 0.07), SKIN, (-0.1 + k * 0.05, -0.2, -0.88), lp); appear_at(toe, f(0.45), pop=False)
        arms(D, f(0.35), l=(60, 10), r=(60, -10))
        for k, fr in enumerate(range(f(0.55), N, 6)):
            arms(D, fr, l=(60 + (10 if k % 2 else -10), 10), r=(60 + (-10 if k % 2 else 10), -10))
        expr(D, f(0.55), eyes="closed")
        t1 = cap("COUNTING CARDS?", 0.4, WHITE, (0, 0.6, 3.4)); appear_at(t1, f(0.03)); hide_from(t1, f(0.32))
        t2 = cap("1, 2, 3...", 0.4, GOLD, (0, 0.6, 3.4)); appear_at(t2, f(0.34)); hide_from(t2, f(0.6))
        t3 = cap("GODDAMN BOOTS OFF", 0.34, RED, (0, 0.6, 3.4)); appear_at(t3, f(0.62))
        cam_key(c, 1, (0.4, -2.8, 2.6), (0.3, 1.8, 1.6), lens=26)
        cam_key(c, f(0.42), (0.0, -2.6, 1.6), (-0.4, 1.2, 0.9), lens=26)
        cam_key(c, N, (0.0, -2.4, 1.6), (-0.4, 1.2, 0.9), lens=26)

    elif name == "security":
        casino_room()
        trap = lint_trap((0, 3.5, 1.6), s=1.6)
        text("LINT TRAP", 0.3, WHITE, (0, 3.3, 2.4))
        D = dale((0, 1.0, 0), 0)
        S1 = dsheet((-0.9, 1.2, 0), 10); S2 = dsheet((0.9, 1.2, 0), -10)
        for Sx in (S1, S2):
            for k, fr in enumerate(range(1, f(0.4), 8)): K(Sx["root"], "location", fr, (Sx["root"].location[0], 1.2, 0.08 if k % 2 else 0.0))
        K(S1["root"], "location", f(0.4), (-0.6, 1.0, 0)); K(S2["root"], "location", f(0.4), (0.6, 1.0, 0))
        for a in S1["arms"] + S2["arms"]: K(a, "rotation_euler", f(0.45), (0, 0, 0)); K(a, "rotation_euler", f(0.5), (0, R(40), 0))
        K(D["root"], "location", f(0.5), (0, 1.0, 0)); K(D["root"], "rotation_euler", f(0.5), (0, 0, 0))
        K(D["root"], "location", f(0.58), (0, 1.6, 1.4)); K(D["root"], "rotation_euler", f(0.58), (R(-60), 0, 0))
        K(D["root"], "location", f(0.7), (0, 3.4, 1.3), "LINEAR"); K(D["root"], "rotation_euler", f(0.7), (R(-90), 0, 0))
        K(D["root"], "scale", f(0.66), (1, 1, 1)); K(D["root"], "scale", f(0.72), (0.6, 0.05, 0.6), "LINEAR"); K(D["root"], "scale", f(0.74), (0, 0, 0), "CONSTANT")
        expr(D, f(0.5), eyes="wide", mouth="huge")
        t1 = cap("SECURITY", 0.5, WHITE, (0, 0.4, 3.9)); appear_at(t1, f(0.05)); hide_from(t1, f(0.45))
        t2 = cap("ASS-FIRST", 0.6, RED, (0, 0.4, 3.9)); appear_at(t2, f(0.68))
        shk(f(0.7), f(0.85), amp=0.06)
        cam_key(c, 1, (0.0, -3.6, 2.4), (0, 1.5, 1.8), lens=26); cam_key(c, N, (0.0, -3.2, 2.4), (0, 1.8, 1.9), lens=27)

    elif name == "back":
        room()
        Ws = [washer((x, 3.4, 0), num=str(n)) for x, n in ((-1.3, "8"), (0, "9"), (1.3, "10"))]
        D = dale((0, 1.0, 0.45), 0); D["root"].rotation_euler = (R(-90), 0, 0)
        K(D["root"], "location", 1, (0, 1.0, 2.5)); K(D["root"], "location", f(0.06), (0, 1.0, 0.45), "LINEAR")
        expr(D, f(0.1), eyes="wide")
        rnd = random.Random(11)
        for i in range(18):
            x = rnd.uniform(-1.5, 1.5); z = rnd.uniform(0.6, 2.4)
            sp = ball((0.12, 0.12, 0.12), MINT if i % 2 else (0.95, 0.75, 0.9), (x, 0.6, z)); appear_at(sp, f(rnd.uniform(0.3, 0.5)))
            K(sp, "location", N, (x, 0.6, z + 0.6), "LINEAR")
        L = lady((2.2, 2.4, 0.15), 200); ch = chair((2.2, 2.4, 0.5), rot=200); sit(L, (2.2, 2.4, 0.5))
        tm = timer("12:00", (0, 2.2, 3.4), size=0.32); hide_from(tm, f(0.2))
        t1 = cap("SPRING MEADOW", 0.45, MINT, (0, 1.4, 3.3)); appear_at(t1, f(0.32)); hide_from(t1, f(0.62))
        t2 = cap("NOBODY NOTICED", 0.4, WHITE, (0, 1.4, 3.3)); appear_at(t2, f(0.68))
        shk(f(0.06), f(0.16), amp=0.06)
        cam_key(c, 1, (0.0, -2.2, 3.6), (0, 1.6, 0.8), lens=26); cam_key(c, N, (0.4, -1.8, 3.6), (0.3, 1.6, 0.9), lens=27)

    elif name == "give":
        room()
        W = washer((1.4, 3.4, 0), num="10", clothes=False, spin=(1, N))
        sock((0.15, -0.03, -0.1), WHITE, 0.6, W["drum"], rot=(0, 0, R(90)))
        ch = chair((0.8, 1.8, 0.0), rot=200); L = lady((0.8, 1.8, 0.5), 200, tears=True); sit(L, (0.8, 1.8, 0.5))
        D = dale((-0.9, 1.0, 0), -40)
        sk = sock((0, -0.1, -0.15), (0.3, 0.5, 0.95), 0.9, D["hands"][1], rot=(R(180), 0, 0))
        arms(D, f(0.1), r=(10, 10)); arms(D, f(0.25), r=(80, -10))
        K(sk, "scale", f(0.4), (0.9, 0.9, 0.9)); K(sk, "scale", f(0.42), (0, 0, 0), "CONSTANT")
        sk2 = sock((0, -0.15, -0.1), (0.3, 0.5, 0.95), 0.9, L["hands"][0], rot=(R(180), 0, 0)); appear_at(sk2, f(0.42), pop=False)
        arms(L, f(0.38), l=(30, 10)); arms(L, f(0.45), l=(80, -10))
        cry(L, f(0.72), N); expr(L, f(0.72), eyes="closed", mouth="open")
        t1 = cap("IT'S NOT HERS", 0.4, WHITE, (0, 1.0, 3.2)); appear_at(t1, f(0.45)); hide_from(t1, f(0.7))
        t2 = cap("CRIES LIKE HELL", 0.4, WHITE, (0, 1.0, 3.2)); appear_at(t2, f(0.72))
        cam_key(c, 1, (-0.2, -2.6, 2.4), (0.0, 1.5, 1.4), lens=26); cam_key(c, f(0.6), (0.0, -2.0, 2.2), (0.2, 1.5, 1.3), lens=27)
        cam_key(c, N, (0.2, -1.2, 1.8), (0.5, 1.8, 1.2), lens=27)

    elif name == "pennies":
        room()
        Cm = change_machine((0.4, 2.4, 0))
        D = dale((-1.0, 1.4, 0), 40)
        tm = timer("05:00", (-0.2, 2.0, 3.4), size=0.32); hide_from(tm, f(0.18))
        K(Cm["root"], "scale", f(0.25), (1, 1, 1))
        for k, fr in enumerate(range(f(0.25), f(0.35), 2)): K(Cm["root"], "scale", fr, (1.06, 1, 0.95) if k % 2 else (0.96, 1, 1.04))
        K(Cm["root"], "scale", f(0.36), (1, 1, 1))
        rnd = random.Random(13)
        for i in range(70):
            p = coin((0.4, 1.9, 0.5), col=COPPER, r=0.06)
            fr = f(0.33 + rnd.uniform(0, 0.25))
            appear_at(p, fr, pop=False)
            K(p, "location", fr, (0.4, 1.9, 0.5), "LINEAR")
            end = (0.4 + rnd.uniform(-1.4, 1.0), 1.9 - rnd.uniform(0.3, 1.6), 0.02 + rnd.uniform(0, 0.12))
            K(p, "location", fr + 10, end, "LINEAR"); K(p, "rotation_euler", fr + 10, (rnd.uniform(0, 3), rnd.uniform(0, 3), 0), "LINEAR")
        ftalk(Cm["face"], f(0.65), f(0.95))
        expr(D, f(0.4), eyes="wide")
        t1 = cap("ALL IN PENNIES", 0.4, COPPER, (0, 1.2, 3.3)); appear_at(t1, f(0.38)); hide_from(t1, f(0.62))
        t2 = cap("PASSIVE-AGGRESSIVE\nPRICK", 0.34, RED, (0, 1.2, 3.2)); appear_at(t2, f(0.65))
        cam_key(c, 1, (-0.3, -2.6, 2.4), (0.0, 1.8, 1.5), lens=26); cam_key(c, N, (-0.1, -2.1, 2.4), (0.1, 1.8, 1.5), lens=27)

    elif name == "shrunk":
        room()
        W = washer((0, 2.8, 0), num="9", s=1.4, clothes=False, door_open=(f(0.12), f(0.2)))
        D = dale((-1.0, 1.2, 0), 30)
        arms(D, f(0.08), r=(80, -30)); arms(D, f(0.25), r=(10, 10))
        tm = timer("00:00", (0, 2.0, 3.3), size=0.32); hide_from(tm, f(0.14))
        tiny = empty("tiny", None, (0.0, 1.8, 0.5)); appear_at(tiny, f(0.3))
        rnd = random.Random(4)
        for i in range(9):
            box((0.12, 0.08, 0.1), rnd.choice(CLOTHES), (rnd.uniform(-0.3, 0.3), rnd.uniform(-0.15, 0.15), i * 0.02), tiny)
        bx = empty("boxers", None, (0.0, 1.5, 1.35))
        box((0.22, 0.04, 0.12), (0.95, 0.95, 0.95), (0, 0, 0), bx)
        for x in (-0.06, 0.06): box((0.08, 0.04, 0.1), (0.95, 0.95, 0.95), (x, 0, -0.09), bx)
        for (x, z) in ((-0.07, 0.02), (0.05, -0.02), (0.02, 0.04)): ball((0.04, 0.05, 0.04), RED, (x, -0.03, z), bx)
        appear_at(bx, f(0.62))
        expr(D, f(0.35), eyes="wide", mouth="open")
        t1 = cap("DOLL SIZE", 0.5, PINK, (0, 1.2, 3.1)); appear_at(t1, f(0.32)); hide_from(t1, f(0.6))
        t2 = cap("GOOD GODDAMN\nBOXERS", 0.36, RED, (0, 1.2, 3.1)); appear_at(t2, f(0.64))
        cam_key(c, 1, (-0.5, -2.4, 2.4), (0.0, 2.2, 1.4), lens=26)
        cam_key(c, f(0.55), (0.0, -0.8, 1.6), (0.0, 1.8, 0.8), lens=28)
        cam_key(c, f(0.6), (0.0, 0.3, 1.45), (0.0, 1.5, 1.35), lens=32, kind="CONSTANT")
        cam_key(c, N, (0.0, 0.45, 1.45), (0.0, 1.5, 1.35), lens=33)

    elif name == "hamster":
        room()
        Hm = hamster((1.5, 1.6, 0), s=1.0)
        for k in range(6):
            fr = f(0.15 + k * 0.13)
            K(Hm["root"], "location", fr, (1.5 - k * 0.5, 1.6 - (0.2 if k % 2 else 0), 0), "LINEAR")
        K(Hm["root"], "rotation_euler", 1, (0, 0, R(-80)))
        for k, fr in enumerate(range(1, N, 6)): K(Hm["body"], "rotation_euler", fr, (0, R(8 if k % 2 else -8), 0))
        D = dale((-1.6, 2.6, 0), 30)
        expr(D, f(0.3), eyes="wide")
        t1 = cap("HIS FLANNEL", 0.4, (0.98, 0.5, 0.4), (0, 1.0, 2.3)); appear_at(t1, f(0.05)); hide_from(t1, f(0.55))
        t2 = cap("LITTLE SHIT", 0.48, RED, (0, 1.0, 2.3)); appear_at(t2, f(0.7))
        cam_key(c, 1, (1.2, -1.6, 1.0), (1.0, 1.6, 0.6), lens=27)
        cam_key(c, N, (-0.6, -1.8, 1.1), (-0.6, 1.6, 0.7), lens=27)

    elif name == "home":
        reset((0.9, 0.82, 0.7))
        plane((40, 40), (0.55, 0.42, 0.3)); box((40, 0.3, 8), (0.85, 0.78, 0.6), (0, 4, 4))
        box((1.6, 0.05, 1.0), (0.6, 0.8, 0.95), (-2.2, 3.84, 2.4))
        W = washer((0.6, 2.8, 0), num="DALE'S", s=1.3, body=(0.92, 0.9, 0.75), clothes=False)
        Fc = facebits(W["root"], (0, -0.6, 0.62), s=1.3, mouth_w=0.28, col=WHITE)
        brow = [box((0.25, 0.03, 0.05), BLACK, (x, -0.53, 1.02), W["root"], rot=(0, R(-20 if x < 0 else 20), 0)) for x in (-0.15, 0.15)]
        D = dale((-0.9, 1.2, 0), 30)
        sb = empty("sandwich", D["hands"][1], (0, -0.1, -0.2))
        box((0.45, 0.1, 0.4), (0.85, 0.92, 0.98), (0, 0, 0), sb); box((0.46, 0.11, 0.04), (0.2, 0.5, 0.9), (0, 0, 0.18), sb)
        rnd = random.Random(8)
        for i in range(6): box((0.07, 0.05, 0.05), rnd.choice(CLOTHES), (rnd.uniform(-0.15, 0.15), 0, rnd.uniform(-0.15, 0.1)), sb)
        arms(D, 1, r=(60, 0))
        K(D["root"], "location", 1, (-2.4, 0.4, 0)); K(D["root"], "location", f(0.2), (-0.9, 1.2, 0))
        bolt = empty("bolt", None, (0.6, 2.0, 0.9)); cyl(0.05, 0.25, STEEL, (0, 0, 0), bolt, rot=(R(90), 0, 0), verts=6)
        cyl(0.1, 0.06, STEEL, (0, 0.12, 0), bolt, rot=(R(90), 0, 0), verts=6)
        appear_at(bolt, f(0.45)); K(bolt, "location", f(0.45), (0.6, 2.0, 0.9)); K(bolt, "location", f(0.55), (-0.6, 0.6, 1.8))
        K(bolt, "location", f(0.6), (-0.8, 0.5, 0.05)); K(bolt, "rotation_euler", f(0.6), (R(720), 0, R(200)))
        ftalk(Fc, f(0.42), f(0.47), rate=2)
        K(W["root"], "rotation_euler", f(0.62), (0, 0, 0)); K(W["root"], "rotation_euler", f(0.72), (R(-8), R(6), 0))
        K(W["root"], "location", f(0.72), (0.6, 2.8, 0)); K(W["root"], "location", f(0.73), (0.6, 2.8, -0.08))
        os_ = sign("OUT OF\nORDER", (0.6, 2.0, 0.95), size=(0.8, 0.04, 0.55), color=(0.98, 0.95, 0.4), tcol=BLACK, tsize=0.2)
        appear_at(os_, f(0.7))
        expr(D, f(0.3), eyes="wide"); expr(D, f(0.75), eyes="closed")
        t1 = cap("ONE SANDWICH BAG", 0.36, WHITE, (0, 1.2, 3.4)); appear_at(t1, f(0.08)); hide_from(t1, f(0.4))
        t2 = cap("QUITS FOR GOOD", 0.4, GOLD, (0, 1.2, 3.4)); appear_at(t2, f(0.62)); hide_from(t2, f(0.8))
        t3 = cap("USELESS BASTARD", 0.42, RED, (0, 1.2, 3.4)); appear_at(t3, f(0.82))
        cam_key(c, 1, (-0.6, -2.8, 2.5), (-0.2, 1.8, 1.5), lens=26); cam_key(c, N, (-0.4, -2.2, 2.5), (-0.1, 1.8, 1.5), lens=27)

    finalize_caps()
    for a, k in pending: shake(c, *a, **k)
    return N


if __name__ == "__main__":
    import bpy
    k = int(sys.argv[1]); N = int(sys.argv[2]); out = sys.argv[3]
    build(SHOTS[k][1], N)
    from kit import render_frames
    render_frames(out, N)
