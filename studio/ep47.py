"""Episode 47: No Receipt (random pick 2026-12-13-C)."""
import sys, random, math
sys.path.insert(0, "/home/claude/deadhead-dale/studio")

S = ["Dale's standing in line at the returns desk of a department store in Kalamazoo, holding a waffle iron and no receipt.",
     "The guy ahead of him is returning a grandfather clock, and the clock keeps calling him a quitter, which is a shitty thing to hear from furniture.",
     "The returns lady is a tortoise in reading glasses with a rubber stamp, and she's been stamping the same piece of paper since Dale walked in, slow as hell.",
     "Behind him, a woman is returning a snowman that melted, and she wants a full refund on the puddle, the cheap-ass.",
     "The waffle iron whispers, please don't send me back, they keep us in a dark warehouse, it's a goddamn nightmare in there.",
     "Dale says, buddy, you burn every single waffle, you're a hot little fraud.",
     "The waffle iron says it only burned them because Dale never once said thank you, the needy little bitch.",
     "Dale finally gets to the desk. The tortoise looks at him for nine full minutes, says no receipt, store credit only, and stamps RETURNED right on his goddamn forehead.",
     "Two guys in aprons lift Dale onto a dolly and wheel him into the back room, the big quiet bastards.",
     "The back room is where every returned thing goes: ugly sweaters, broken lawn mowers, a husband with the tags still on.",
     "A treadmill says nobody ever ran on it, they just hung their pants on it for three years, and it's lost its goddamn will to live.",
     "A returned bowling trophy runs the back room, and it tells Dale the top shelf is his, so don't even fucking look at it.",
     "They put Dale on the clearance rack at forty percent off, with a sticker on his ass that says AS-IS.",
     "A lady picks him up, checks his teeth, says he's dented, and puts him back, the picky old witch.",
     "Then the waffle iron rolls in on a cart, says it told the tortoise the whole thing was a mistake, and it's never felt so goddamn brave.",
     "The tortoise stamps Dale KEEP, so slow it takes until closing time, and the treadmill claps.",
     "Dale and the waffle iron go home and make waffles, he says thank you after every one, and they come out perfect, golden as hell.",
     "The next morning he forgets to say it once, the waffle burns, the iron calls him an ungrateful prick, and Dale unplugs it, wraps the cord around it, and drives back to the damn store."]

SHOTS = [(i, n) for i, n in enumerate(['line', 'clock', 'tortoise', 'snowman', 'whisper', 'fraud', 'thanks', 'stamped', 'dolly',
                                        'backroom', 'treadmill', 'trophy', 'clearance', 'lady', 'brave', 'keep', 'home', 'burn'])]

SFX = {"line": [(0.1, "crowd", 0.35), (0.6, "beep", 0.3)],
       "clock": [(0.05, "clockchime", 0.8), (0.55, "gasp", 0.3)],
       "tortoise": [(0.15, "stamp", 0.6), (0.45, "stamp", 0.5), (0.75, "stamp", 0.45)],
       "snowman": [(0.2, "splat", 0.35), (0.8, "rimshot", 0.3)],
       "whisper": [(0.05, "whispers", 0.7), (0.7, "westwind", 0.4)],
       "fraud": [(0.3, "sizzle", 0.4), (0.8, "scratch", 0.3)],
       "thanks": [(0.2, "sob", 0.35), (0.75, "waffle", 0.4)],
       "stamped": [(0.1, "clockchime", 0.4), (0.4, "ding", 0.25), (0.75, "stamp", 0.9)],
       "dolly": [(0.1, "whoosh", 0.3), (0.3, "dolly", 0.9), (0.75, "slam", 0.4)],
       "backroom": [(0.1, "organ", 0.3), (0.6, "gasp", 0.3)],
       "treadmill": [(0.05, "treadmill", 0.8), (0.75, "sob", 0.35)],
       "trophy": [(0.2, "choir", 0.4), (0.75, "growl", 0.4)],
       "clearance": [(0.2, "receipt", 0.4), (0.75, "slide", 0.3)],
       "lady": [(0.15, "squeak", 0.35), (0.5, "chomp", 0.35), (0.85, "thud", 0.35)],
       "brave": [(0.05, "cartroll", 0.7), (0.75, "tada", 0.3)],
       "keep": [(0.15, "stamp", 0.8), (0.55, "clockchime", 0.4), (0.8, "slowclap", 0.6)],
       "home": [(0.1, "waffle", 0.8), (0.45, "ding", 0.25), (0.8, "waffle", 0.6)],
       "burn": [(0.1, "smokebeep", 0.6), (0.45, "growl", 0.25), (0.75, "slam", 0.35), (0.9, "horn", 0.3)]}
for _k in list(SFX):
    SFX[_k] = [x for x in SFX[_k] if x[2] > 0]

INK = (0.08, 0.08, 0.1); GOLD = (0.95, 0.75, 0.15); RED = (0.85, 0.12, 0.1); BLUE = (0.2, 0.35, 0.8)
YEL = (0.98, 0.8, 0.1); GREEN = (0.15, 0.55, 0.3); ORANGE = (0.95, 0.45, 0.05); PINK = (0.95, 0.5, 0.65)
LBLUE = (0.5, 0.75, 1.0); FLOOR = (0.86, 0.84, 0.8); WALL = (0.93, 0.91, 0.86); TEAL = (0.2, 0.6, 0.6)
SHELL = (0.35, 0.5, 0.25); SHELLD = (0.25, 0.38, 0.18); TSKIN = (0.55, 0.62, 0.4); IRON = (0.15, 0.15, 0.17)
GRAYW = (0.55, 0.55, 0.58); CONC = (0.62, 0.62, 0.6); WAF = (0.9, 0.65, 0.25); BURNT = (0.2, 0.12, 0.06)


def build(name, N):
    import bpy
    from kit import (reset, person, cam_key, arms, walk, expr, talk, face, appear_at, hide_from, K, box, ball, mat,
                     cyl, cone, plane, text, empty, R, WHITE, BLACK, SKIN, BOOT, BROWN, MOUTH, PLAID, sign, confetti,
                     outdoor, cry, mower, semi, sparks)
    c = None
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

    def bubble(label, loc, col=INK, w=2.4, h=0.9, ts=0.26, rot=0):
        return sign(label, loc, size=(w, 0.08, h), color=WHITE, tcol=col, tsize=ts, rot=(0, 0, R(rot)))

    def cut(fc, a_loc, a_tgt, a_lens, b_loc, b_tgt, b_lens):
        cam_key(c, fc - 1, a_loc, a_tgt, lens=a_lens, kind="CONSTANT"); cam_key(c, fc, b_loc, b_tgt, lens=b_lens)

    def clap(P, f0, f1, rate=5):
        for k, fr in enumerate(range(f0, f1, rate)):
            a = 18 if k % 2 else 2
            K(P["arms"][0], "rotation_euler", fr, (R(-80), 0, R(-a))); K(P["arms"][1], "rotation_euler", fr, (R(-80), 0, R(a)))

    # ---------------------------------------------------------------- props / characters
    def waffle_iron(loc=(0, 0, 0), parent=None, s=1.0, rot=0, face_on=True, burnt=False):
        g = empty("iron", parent, loc); g.scale = (s, s, s); g.rotation_euler = (0, 0, R(rot))
        cyl(0.42, 0.18, IRON, (0, 0, 0.09), g, verts=14)
        lid = empty("lid", g, (0, 0.42, 0.2))
        cyl(0.42, 0.16, IRON, (0, -0.42, 0.06), lid, verts=14)
        box((0.14, 0.35, 0.08), INK, (0, -0.95, 0.06), lid)                 # handle
        m = None
        if face_on:
            for x in (-0.15, 0.15):
                box((0.12, 0.04, 0.12), WHITE, (x, -0.84, 0.12), lid); box((0.06, 0.05, 0.07), BLACK, (x, -0.86, 0.11), lid)
            m = box((0.28, 0.05, 0.05), (0.8, 0.3, 0.1), (0, -0.425, 0.19), g); m["_s"] = (0.28, 0.05, 0.05)
        cyl(0.02, 0.8, INK, (0.2, 0.55, 0.1), g, rot=(R(90), 0, 0), verts=5)     # cord
        return dict(root=g, lid=lid, mouth=m)

    def iron_talk(I, f0, f1, rate=5):
        for k, fr in enumerate(range(f0, f1, rate)):
            K(I["lid"], "rotation_euler", fr, (R(-18 if k % 2 == 0 else 0), 0, 0), "CONSTANT")
        K(I["lid"], "rotation_euler", f1, (0, 0, 0), "CONSTANT")

    def dale(loc=(0, 0, 0), rot=0, iron=True):
        D = person("dale"); D["root"].location = loc; face(D, rot)
        if iron:
            arms(D, 1, l=(35, -10), r=(35, 10))
            D["iron"] = waffle_iron((0.57, -0.25, -0.95), D["arms"][0], s=0.9)
            D["iron"]["root"].rotation_euler = (R(35), 0, 0)
        return D

    def tortoise(loc, rot=0):
        g = empty("tort", None, loc); g.rotation_euler = (0, 0, R(rot))
        ball((1.5, 1.3, 1.7), SHELL, (0, 0.25, 1.3), g)
        for k in range(6):
            a = k / 6 * math.tau
            box((0.32, 0.05, 0.32), SHELLD, (math.cos(a) * 0.45, -0.38, 1.4 + math.sin(a) * 0.45), g, rot=(0, a, 0))
        ball((1.0, 0.8, 1.2), (0.85, 0.8, 0.55), (0, -0.25, 1.2), g)          # belly plate
        hd = empty("thead", g, (0, -0.45, 2.3))
        cyl(0.18, 0.5, TSKIN, (0, 0, -0.2), hd, verts=8)
        ball((0.55, 0.6, 0.48), TSKIN, (0, -0.1, 0.1), hd)
        for x in (-0.13, 0.13):
            box((0.08, 0.04, 0.08), BLACK, (x, -0.4, 0.16), hd)
            cyl(0.1, 0.03, INK, (x, -0.43, 0.15), hd, rot=(R(90), 0, 0), verts=10)
            cyl(0.085, 0.035, (0.8, 0.9, 1.0), (x, -0.43, 0.15), hd, rot=(R(90), 0, 0), verts=10)
        box((0.1, 0.03, 0.02), INK, (0, -0.44, 0.17), hd)
        m = box((0.22, 0.04, 0.04), (0.3, 0.2, 0.15), (0, -0.38, -0.02), hd); m["_s"] = (0.22, 0.04, 0.04)
        arm = empty("tarm", g, (0.55, -0.4, 1.6)); box((0.2, 0.2, 0.6), TSKIN, (0, 0, -0.25), arm)
        st = empty("stamp", arm, (0, 0, -0.6))
        cyl(0.08, 0.3, BROWN, (0, 0, 0.1), st, verts=6); box((0.35, 0.25, 0.1), RED, (0, 0, -0.1), st)
        arm2 = empty("tarm2", g, (-0.55, -0.4, 1.6)); box((0.2, 0.2, 0.6), TSKIN, (0, 0, -0.25), arm2)
        arm.rotation_euler = (R(-40), 0, 0); arm2.rotation_euler = (R(-40), 0, 0)
        return dict(root=g, head=hd, mouth=m, arm=arm, arm2=arm2)

    def stamp_go(T, f0, f1, rate=24):
        for fr in range(f0, f1, rate):
            K(T["arm"], "rotation_euler", fr, (R(-80), 0, 0)); K(T["arm"], "rotation_euler", fr + rate // 2, (R(-30), 0, 0))

    def store(bg=(0.85, 0.85, 0.82)):
        reset(bg)
        plane((50, 50), FLOOR)
        for x in range(-24, 25, 3): box((0.03, 50, 0.01), (0.78, 0.76, 0.72), (x, 0, 0.005))
        box((50, 0.3, 8), WALL, (0, 6, 4))
        sign("RETURNS & EXCHANGES", (0, 5.8, 4.4), size=(7.0, 0.15, 1.0), color=TEAL, tcol=WHITE, tsize=0.55)
        sign("NO RECEIPT? NO MERCY.", (5.6, 5.8, 3.0), size=(3.4, 0.1, 0.5), color=WHITE, tcol=RED, tsize=0.26)
        box((6.0, 1.2, 1.3), (0.6, 0.45, 0.3), (0, 3.2, 0.65)); box((6.2, 1.4, 0.1), (0.85, 0.85, 0.82), (0, 3.2, 1.35))
        for x in (-12, -8, 8, 12):
            box((2.5, 1.2, 2.2), (0.75, 0.6, 0.5), (x, 2.0, 1.1))
            rnd = random.Random(x)
            for k in range(4): box((0.5, 0.9, 0.3), rnd.choice([PINK, LBLUE, GOLD, GREEN]), (x - 0.9 + k * 0.6, 2.0, 2.35))
        for x in (-3, -1.5): cyl(0.05, 1.0, (0.7, 0.7, 0.72), (x, -1.5, 0.5), verts=6)
        box((1.6, 0.04, 0.08), RED, (-2.25, -1.5, 0.95))     # line rope

    def backroom(bg=(0.3, 0.3, 0.33)):
        reset(bg)
        plane((50, 50), CONC)
        box((50, 0.3, 8), GRAYW, (0, 9, 4))
        for x in (-12, 0, 12): box((2.0, 0.6, 0.1), (1, 1, 0.9), (x, 3.0, 6.0))
        box((50, 30, 0.2), (0.45, 0.45, 0.48), (0, 0, 6.2))
        rnd = random.Random(3)
        for x in (-8, 8):
            g = empty("rack", None, (x, 7.5, 0))
            for z in (0.1, 1.2, 2.3, 3.4):
                box((6, 1.2, 0.08), (0.5, 0.5, 0.55), (0, 0, z), g)
            for xx in (-3, 3): box((0.12, 1.2, 4.0), ORANGE, (xx, 0, 2.0), g)
            for z in (0.15, 1.25, 2.35):
                xx = -2.6
                while xx < 2.4:
                    w = rnd.uniform(0.4, 0.8); h = rnd.uniform(0.3, 0.8)
                    box((w * 0.9, 0.9, h), rnd.choice([(0.75, 0.6, 0.45), (0.65, 0.5, 0.35), PINK, LBLUE]), (xx + w / 2, 0, z + h / 2), g)
                    xx += w + 0.08

    def sweater(loc, col, rot=0):
        g = empty("sw", None, loc); g.rotation_euler = (0, 0, R(rot))
        box((1.0, 0.1, 0.9), col, (0, 0, 0), g)
        for x in (-1, 1): box((0.25, 0.1, 0.7), col, (x * 0.62, 0, 0.0), g, rot=(0, R(x * 25), 0))
        for k in range(5): box((0.16, 0.12, 0.16), [WHITE, RED, GREEN, GOLD][k % 4], (-0.4 + k * 0.2, -0.02, 0.1 * (k % 2)), g)
        text("UGLY", 0.15, WHITE, (0, -0.07, -0.25), g, extrude=0.01)
        return g

    def tag(parent, loc, label="$19.99"):
        t = sign(label, loc, size=(0.45, 0.03, 0.22), color=WHITE, tcol=INK, tsize=0.1, parent=parent)
        return t

    def treadmill(loc, rot=0):
        g = empty("tread", None, loc); g.rotation_euler = (0, 0, R(rot))
        box((1.2, 3.0, 0.35), (0.25, 0.25, 0.28), (0, 0, 0.18), g); box((1.0, 2.8, 0.37), INK, (0, 0, 0.19), g)
        for x in (-0.55, 0.55): cyl(0.05, 1.4, GRAYW, (x, -1.2, 1.0), g, verts=6)
        con = empty("tcon", g, (0, -1.3, 1.7)); box((1.3, 0.3, 0.45), (0.3, 0.3, 0.33), (0, 0, 0), con)
        for x in (-0.25, 0.25):
            box((0.14, 0.04, 0.14), WHITE, (x, -0.17, 0.05), con); box((0.07, 0.05, 0.07), BLACK, (x, -0.19, 0.03), con)
            box((0.16, 0.04, 0.04), BLACK, (x, -0.18, 0.15), con, rot=(0, R(-x * 60), 0))     # sad brows
        m = box((0.3, 0.05, 0.05), MOUTH, (0, -0.18, -0.12), con); m["_s"] = (0.3, 0.05, 0.05)
        # pants hung over the handle bar
        box((1.1, 0.1, 0.1), GRAYW, (0, -1.2, 1.65), g)
        for x in (-0.22, 0.22): box((0.3, 0.12, 0.9), (0.2, 0.3, 0.55), (x, -1.15, 1.2), g)
        hands = []
        for x in (-1, 1):
            a = empty("thand", con, (x * 0.7, 0, 0)); box((0.5, 0.12, 0.12), GRAYW, (x * 0.25, 0, 0), a); hands.append(a)
        return dict(root=g, con=con, mouth=m, hands=hands)

    def trophy(loc, s=1.0):
        g = empty("trophy", None, loc); g.scale = (s, s, s)
        box((1.0, 1.0, 0.5), (0.3, 0.2, 0.12), (0, 0, 0.25), g)
        cyl(0.12, 0.6, GOLD, (0, 0, 0.8), g, verts=8)
        ball((0.6, 0.6, 0.6), GOLD, (0, 0, 1.4), g)       # bowling ball top
        ball((0.62, 0.62, 0.62), (0.2, 0.2, 0.5), (0, 0.02, 1.4), g)
        pin = empty("pin", g, (0, 0, 1.75)); ball((0.25, 0.25, 0.6), GOLD, (0, 0, 0.3), pin)
        for x in (-0.12, 0.12): box((0.08, 0.04, 0.1), BLACK, (x, -0.13, 0.4), pin)
        box((0.16, 0.04, 0.04), BLACK, (0, -0.13, 0.25), pin)
        for x in (-1, 1): box((0.12, 0.04, 0.04), BLACK, (x * 0.12, -0.13, 0.5), pin, rot=(0, R(-x * 25), 0))
        sign("1987 CHAMP", (0, -0.52, 0.25), size=(0.8, 0.03, 0.25), color=GOLD, tcol=INK, tsize=0.12, parent=g)
        m = box((0.16, 0.04, 0.04), BLACK, (0, -0.135, 0.25), pin); m["_s"] = (0.16, 0.04, 0.04)
        return dict(root=g, mouth=m, pin=pin)

    def apron_guy(name, loc, rot=0):
        P = person(name, shirt=(0.3, 0.3, 0.35), pants=(0.25, 0.25, 0.3), hat=None, belly=True, mustache=False,
                   hair=(0.15, 0.1, 0.05), apron=TEAL)
        box((1.1, 0.7, 0.3), (0.3, 0.3, 0.35), (0, 0, 0.75), P["torso"])          # big shoulders
        P["root"].location = loc; face(P, rot); return P

    def lady(name, loc, rot=0, old=False, shirt=PINK):
        P = person(name, shirt=shirt, pants=(0.3, 0.3, 0.45), hat=None, belly=False, mustache=False,
                   hair=(0.88, 0.88, 0.9) if old else (0.4, 0.25, 0.12))
        box((0.84, 0.2, 0.6), (0.88, 0.88, 0.9) if old else (0.4, 0.25, 0.12), (0, 0.38, 0.45), P["neck"])
        if old:
            for x in (-0.15, 0.15): cyl(0.09, 0.03, INK, (x, -0.42, 0.42), P["neck"], rot=(R(90), 0, 0), verts=8)
            ball((0.4, 0.4, 0.35), (0.88, 0.88, 0.9), (0, 0.05, 0.9), P["neck"])
        P["root"].location = loc; face(P, rot); return P

    def gclock(loc, rot=0):
        g = empty("gclock", None, loc); g.rotation_euler = (0, 0, R(rot))
        box((0.9, 0.6, 2.8), (0.4, 0.22, 0.1), (0, 0, 1.4), g)
        cyl(0.36, 0.05, (0.95, 0.92, 0.8), (0, -0.31, 2.3), g, rot=(R(90), 0, 0), verts=16)
        hd = empty("hands", g, (0, -0.35, 2.3)); box((0.04, 0.02, 0.28), INK, (0, 0, 0.12), hd)
        box((0.4, 0.05, 1.0), (0.95, 0.8, 0.3), (0, -0.31, 1.0), g)
        pend = empty("pend", g, (0, -0.34, 1.45)); cyl(0.02, 0.6, GOLD, (0, 0, -0.3), pend, verts=5); cyl(0.12, 0.03, GOLD, (0, 0, -0.62), pend, rot=(R(90), 0, 0))
        for x in (-0.1, 0.1): box((0.06, 0.03, 0.08), BLACK, (x, -0.35, 2.45), g)
        m = box((0.18, 0.03, 0.04), RED, (0, -0.35, 2.12), g); m["_s"] = (0.18, 0.03, 0.04)
        return dict(root=g, mouth=m, pend=pend)

    def kitchen(bg=(0.95, 0.88, 0.7)):
        reset(bg)
        plane((40, 40), (0.85, 0.78, 0.6))
        for x in range(-10, 11, 1): box((0.03, 40, 0.01), (0.78, 0.7, 0.5), (x, 0, 0.005))
        box((40, 0.3, 8), (0.95, 0.9, 0.75), (0, 4, 4))
        box((8, 1.2, 1.0), (0.55, 0.35, 0.2), (0, 2.6, 0.5)); box((8.2, 1.4, 0.1), (0.9, 0.9, 0.88), (0, 2.6, 1.05))
        for x in (-3, -1, 1, 3): box((1.8, 0.6, 1.2), (0.6, 0.4, 0.22), (x, 3.6, 3.5))
        box((1.6, 0.1, 1.2), (0.5, 0.75, 0.95), (0, 3.85, 2.3))       # window

    # ---------------------------------------------------------------- shots
    if name == "line":
        store()
        T = tortoise((0, 4.2, 0), 0)
        D = dale((0, -1.0, 0), 0)
        L = lady("cust", (-1.6, -3.0, 0), 0); lady("cust2", (-3.4, -2.0, 0), 0, shirt=LBLUE)
        nr = text("NO RECEIPT", 0.45, RED, (1.2, -1.6, 2.6), extrude=0.03, rot=(R(90), 0, R(-10))); appear_at(nr, f(0.72))
        caps3("RETURNS DESK", "KALAMAZOO, MI", "ONE WAFFLE IRON.\nNO RECEIPT.", (WHITE, TEAL, RED), cuts=(0.25, 0.55))
        cam_key(c, 1, (3.0, -9.0, 3.2), (0, 2.0, 2.2), lens=24); cam_key(c, f(0.6), (2.0, -6.5, 2.8), (0, 0.0, 1.8), lens=26)
        cam_key(c, N, (1.0, -4.2, 2.4), (0.3, -1.2, 1.5), lens=28)

    elif name == "clock":
        store()
        G = person("guy", shirt=(0.5, 0.3, 0.6), pants=(0.25, 0.25, 0.3), hat=None, belly=True, mustache=True, hair=(0.3, 0.2, 0.1))
        G["root"].location = (0.8, 1.2, 0); face(G, 160)
        C = gclock((-0.6, 1.4, 0), 10)
        for k, fr in enumerate(range(1, N, 12)): K(C["pend"], "rotation_euler", fr, (0, R(20 if k % 2 else -20), 0))
        mouth_go(C["mouth"], f(0.1), f(0.5), rate=4, amt=4)
        qb = bubble("QUITTER.", (-1.4, 0.6, 3.5), col=RED, w=1.8, h=0.6, ts=0.38); appear_at(qb, f(0.12))
        expr(G, f(0.4), eyes="closed")
        D = dale((1.2, -1.6, 0), 10)
        caps3("THE GUY AHEAD\nRETURNS A\nGRANDFATHER CLOCK", "IT KEEPS CALLING\nHIM A QUITTER", "A SHITTY THING TO\nHEAR FROM FURNITURE", (WHITE, RED, GOLD), cuts=(0.3, 0.6))
        cam_key(c, 1, (-1.0, -5.0, 2.6), (0, 1.2, 2.2), lens=26); cam_key(c, N, (-0.6, -3.6, 2.6), (-0.3, 1.2, 2.4), lens=28)

    elif name == "tortoise":
        store()
        T = tortoise((0, 4.2, 0), 0)
        paper = box((0.9, 0.6, 0.02), WHITE, (0.5, 2.9, 1.42))
        stamp_go(T, 1, N, rate=30)
        for k in range(6):
            ink = box((0.3, 0.2, 0.005), RED, (0.5 + (k % 3 - 1) * 0.05, 2.9 + (k // 3) * 0.04, 1.43 + k * 0.002)); appear_at(ink, f(0.1) + k * 30, pop=False)
        cnt = text("STAMP #4,019", 0.3, RED, (-1.4, 2.4, 2.9), extrude=0.02); appear_at(cnt, f(0.6))
        caps3("THE RETURNS LADY\nIS A TORTOISE", "READING GLASSES.\nRUBBER STAMP.", "SAME PAPER.\nSLOW AS HELL.", (WHITE, GOLD, RED), cuts=(0.3, 0.6))
        cam_key(c, 1, (0.0, -1.6, 2.6), (0, 4.0, 2.4), lens=28); cam_key(c, N, (0.4, 0.2, 2.6), (0.2, 4.0, 2.2), lens=30)

    elif name == "snowman":
        store()
        D = dale((0, 0.2, 0), 0)
        L = lady("snow", (0.8, -2.4, 0), -20, shirt=(0.6, 0.3, 0.7))
        tray = empty("tray", None, (-0.6, -2.4, 0))
        cyl(0.7, 0.1, (0.6, 0.6, 0.62), (0, 0, 0.6), tray, verts=14); cyl(0.5, 0.04, (0.55, 0.75, 0.95), (0, 0, 0.67), tray, verts=14)
        cyl(0.04, 0.6, BROWN, (0.15, 0.1, 0.0), tray, verts=5)   # tray stand
        box((0.07, 0.07, 0.07), BLACK, (-0.2, 0.1, 0.7), tray); box((0.07, 0.07, 0.07), BLACK, (0.1, -0.2, 0.7), tray)
        cone(0.06, 0.0, 0.25, ORANGE, (0.2, 0.0, 0.72), tray, rot=(0, R(90), 0), verts=6)
        cyl(0.3, 0.05, BLACK, (-0.1, 0.3, 0.7), tray, verts=10)     # old hat in the puddle
        talk(L, f(0.2), f(0.6))
        bb = bubble("FULL REFUND.", (0.8, -3.0, 3.1), col=INK, w=2.0, h=0.6, ts=0.3); appear_at(bb, f(0.22))
        caps3("BEHIND HIM", "RETURNING A SNOWMAN\nTHAT MELTED", "FULL REFUND ON\nTHE PUDDLE.\nTHE CHEAP-ASS.", (WHITE, LBLUE, RED), cuts=(0.15, 0.5))
        cam_key(c, 1, (2.0, -6.4, 2.6), (0, -1.2, 1.6), lens=26); cam_key(c, N, (0.8, -5.2, 1.8), (-0.4, -2.4, 0.9), lens=30)

    elif name == "whisper":
        reset((0.1, 0.1, 0.12))
        I = waffle_iron((0, 0, 1.0), s=1.6)
        iron_talk(I, f(0.05), f(0.9), rate=5)
        wh = empty("wh", None, (0, 0, 0)); appear_at(wh, f(0.45))
        ware = empty("ware", None, (0, 8, 0))
        for k in range(6):
            box((1.6, 1.0, 1.2), (0.4, 0.3, 0.2), (-4 + k * 1.6, 0, 0.6), ware); box((1.6, 1.0, 1.2), (0.35, 0.26, 0.17), (-4 + k * 1.6, 0, 1.8), ware)
        for k in range(5):
            wi = waffle_iron((-3.2 + k * 1.6, -0.6, 2.4), ware, s=0.8); iron_talk(wi, f(0.5) + k, N, rate=7)
        appear_at(ware, f(0.45), pop=False)
        b1 = bubble("PLEASE DON'T\nSEND ME BACK...", (1.6, -0.6, 2.3), col=INK, w=2.2, h=0.8, ts=0.24); appear_at(b1, f(0.05)); hide_from(b1, f(0.45))
        caps3("THE WAFFLE IRON\nWHISPERS", "DON'T SEND ME BACK.\nA DARK WAREHOUSE.", "A GODDAMN\nNIGHTMARE", ((0.85, 0.85, 0.9), LBLUE, RED), cuts=(0.3, 0.65))
        cam_key(c, 1, (0.0, -3.0, 1.9), (0, 0, 1.2), lens=30)
        cut(f(0.45), (0.0, -2.8, 1.9), (0, 0, 1.2), 30, (0.0, -6.0, 3.0), (0, 8.0, 1.8), 26); cam_key(c, N, (0.0, -3.0, 2.8), (0, 8.0, 2.0), lens=28)

    elif name == "fraud":
        store()
        D = dale((0, 0, 0), 0)
        talk(D, f(0.05), f(0.9))
        I = D["iron"]
        for k in range(4):
            w = box((0.5, 0.5, 0.08), BURNT, (-1.6 + k * 0.4, -0.8, 2.5 - k * 0.25), rot=(R(80), 0, 0)); appear_at(w, f(0.3) + k * 4)
            sm = ball((0.2, 0.2, 0.2), (0.4, 0.4, 0.42), (-1.6 + k * 0.4, -0.8, 2.9 - k * 0.25))
            appear_at(sm, f(0.3) + k * 4); K(sm, "location", N, (-1.6 + k * 0.4, -0.8, 3.6), "LINEAR")
        caps3("BUDDY", "YOU BURN EVERY\nSINGLE WAFFLE", "YOU'RE A HOT\nLITTLE FRAUD", (WHITE, ORANGE, RED), cuts=(0.2, 0.55))
        cam_key(c, 1, (0.4, -4.2, 2.3), (0.2, 0, 1.8), lens=28); cam_key(c, N, (0.4, -3.4, 2.2), (0.2, 0, 1.8), lens=30)

    elif name == "thanks":
        store()
        D = dale((0, 0, 0), 0)
        I = D["iron"]; iron_talk(I, f(0.03), f(0.9), rate=5)
        expr(D, f(0.5), eyes="wide")
        tear = box((0.06, 0.06, 0.1), (0.3, 0.65, 1.0), (0.6, -1.4, 1.1)); appear_at(tear, f(0.4))
        K(tear, "location", f(0.4), (0.6, -1.4, 1.1), "LINEAR"); K(tear, "location", f(0.6), (0.6, -1.4, 0.0), "LINEAR")
        caps3("IT ONLY BURNED\nTHEM BECAUSE", "DALE NEVER ONCE\nSAID THANK YOU", "THE NEEDY\nLITTLE BITCH", (WHITE, GOLD, RED), cuts=(0.3, 0.65))
        cam_key(c, 1, (0.8, -4.2, 2.3), (0.3, 0, 1.6), lens=28); cam_key(c, N, (0.6, -3.6, 2.2), (0.3, 0, 1.6), lens=30)

    elif name == "stamped":
        store()
        T = tortoise((0, 4.2, 0), 0)
        D = dale((0, 2.0, 0), 0, iron=True); face(D, 180)
        nm = text("9 MINUTES LATER", 0.45, GOLD, (0, 2.2, 3.8), extrude=0.03); appear_at(nm, f(0.15)); hide_from(nm, f(0.4))
        mouth_go(T["mouth"], f(0.35), f(0.6), rate=4, amt=3)
        sc_ = bubble("NO RECEIPT.\nSTORE CREDIT ONLY.", (1.6, 3.4, 3.4), col=INK, w=2.2, h=0.8, ts=0.22); appear_at(sc_, f(0.36)); hide_from(sc_, f(0.62))
        K(T["arm"], "rotation_euler", f(0.6), (R(-40), 0, 0)); K(T["arm"], "rotation_euler", f(0.68), (R(-120), 0, 0))
        K(T["arm"], "rotation_euler", f(0.76), (R(-100), 0, 0))
        rt = text("RETURNED", 0.1, RED, (0, -0.44, 0.56), D["neck"], extrude=0.005)
        appear_at(rt, f(0.72), pop=False)
        expr(D, f(0.72), eyes="wide", mouth="open")
        caps3("THE TORTOISE STARES\nNINE FULL MINUTES", "NO RECEIPT.\nSTORE CREDIT ONLY.", "STAMPS RETURNED ON\nHIS GODDAMN FOREHEAD", (WHITE, TEAL, RED), cuts=(0.33, 0.62))
        cam_key(c, 1, (2.6, 0.0, 2.8), (0, 3.6, 2.4), lens=28); cam_key(c, f(0.6), (2.2, 0.4, 2.8), (0, 3.4, 2.5), lens=28)
        cut(f(0.74), (2.2, 0.4, 2.8), (0, 3.4, 2.5), 28, (0.0, 3.3, 2.35), (0, 2.0, 2.28), 34); cam_key(c, N, (0.0, 3.1, 2.35), (0, 2.0, 2.28), lens=36)

    elif name == "dolly":
        store()
        box((2.4, 0.4, 3.0), (0.5, 0.5, 0.55), (6.0, 5.85, 1.5))
        sign("EMPLOYEES ONLY", (6.0, 5.6, 3.3), size=(2.4, 0.1, 0.45), color=RED, tcol=WHITE, tsize=0.24)
        dg = empty("dolly", None, (0, 0, 0))
        box((0.8, 0.5, 0.06), GRAYW, (0, -0.1, 0.05), dg)
        for x in (-0.38, 0.38): box((0.06, 0.06, 2.0), GRAYW, (x, 0.2, 1.0), dg)
        for x in (-0.4, 0.4): cyl(0.15, 0.08, BLACK, (x, 0.25, 0.15), dg, rot=(0, R(90), 0), verts=8)
        D = dale((0, 0, 0.1), 0, iron=False); D["root"].parent = dg; D["root"].location = (0, -0.1, 0.1)
        arms(D, 1, l=(0, 10), r=(0, 10)); expr(D, 1, eyes="wide")
        rt = text("RETURNED", 0.1, RED, (0, -0.44, 0.56), D["neck"], extrude=0.005)
        A1 = apron_guy("a1", (-0.9, 0.8, 0), 180); A2 = apron_guy("a2", (0.9, 0.8, 0), 180)
        for P in (A1, A2): arms(P, 1, l=(60, 0), r=(60, 0))
        K(dg, "location", f(0.25), (0, 0, 0)); K(dg, "rotation_euler", f(0.25), (0, 0, 0))
        K(dg, "rotation_euler", f(0.32), (R(25), 0, R(-50)))
        K(dg, "location", f(0.32), (0.5, 0.6, 0), "LINEAR"); K(dg, "location", f(0.8), (6.0, 6.4, 0), "LINEAR")
        for i, P in enumerate((A1, A2)):
            walk(P, f(0.32), f(0.8), (-0.9 + i * 1.8, 0.8, 0), (5.2 + i * 1.6, 7.2, 0), step=5)
            face(P, 220, f(0.33))
        caps3("TWO GUYS IN APRONS", "WHEEL HIM INTO\nTHE BACK ROOM", "THE BIG QUIET\nBASTARDS", (WHITE, TEAL, RED), cuts=(0.3, 0.65))
        cam_key(c, 1, (-1.6, -5.4, 2.6), (0.2, 0.4, 1.8), lens=26); cam_key(c, N, (-0.6, -3.0, 2.8), (5.0, 5.0, 1.8), lens=24)

    elif name == "backroom":
        backroom()
        for k, (x, col) in enumerate(((-3.6, RED), (-2.2, GREEN), (-0.8, (0.6, 0.3, 0.7)))):
            sw = sweater((x, 3.0, 2.6), col); appear_at(sw, f(0.1) + k * 5)
        m1 = mower((1.6, 2.4, 0), 20); m2 = mower((3.2, 3.4, 0), -10)
        sign("BROKEN", (2.4, 2.0, 1.8), size=(1.2, 0.05, 0.35), color=WHITE, tcol=RED, tsize=0.2)
        H = person("husb", shirt=(0.3, 0.45, 0.7), pants=(0.4, 0.35, 0.3), hat=None, belly=True, mustache=True, hair=(0.3, 0.2, 0.1))
        H["root"].location = (5.6, 2.0, 0); face(H, -10)
        tg = tag(H["neck"], (0.45, -0.3, 0.1), "HUSBAND\n$4.99")
        tg.scale = (1.6, 1.6, 1.6)
        appear_at(H["root"], f(0.6), pop=False)
        D = dale((0, -1.4, 0), 180, iron=False)
        rt = text("RETURNED", 0.1, RED, (0, -0.44, 0.56), D["neck"], extrude=0.005)
        caps3("THE BACK ROOM", "UGLY SWEATERS.\nBROKEN MOWERS.", "A HUSBAND WITH\nTHE TAGS STILL ON", (WHITE, GOLD, RED), cuts=(0.2, 0.6))
        cam_key(c, 1, (-2.4, -4.0, 2.8), (-2.0, 3.0, 2.0), lens=26); cam_key(c, f(0.55), (0.8, -4.0, 2.6), (1.6, 3.0, 1.6), lens=26)
        cam_key(c, N, (4.2, -2.0, 2.4), (5.6, 2.0, 2.0), lens=28)

    elif name == "treadmill":
        backroom()
        T = treadmill((0, 2.0, 0), 0)
        mouth_go(T["mouth"], f(0.05), f(0.85), rate=4, amt=3)
        tl = text("NOBODY EVER\nRAN ON ME.", 0.28, WHITE, (1.8, 0.8, 2.6), extrude=0.02); appear_at(tl, f(0.05)); hide_from(tl, f(0.45))
        t2 = text("3 YEARS OF\nPANTS.", 0.3, LBLUE, (1.8, 0.8, 2.6), extrude=0.02); appear_at(t2, f(0.45))
        D = dale((-2.0, -0.6, 0), -40, iron=False)
        rt = text("RETURNED", 0.1, RED, (0, -0.44, 0.56), D["neck"], extrude=0.005)
        caps3("A TREADMILL:\nNOBODY EVER RAN ON IT", "THEY JUST HUNG\nTHEIR PANTS ON IT", "LOST ITS GODDAMN\nWILL TO LIVE", (WHITE, LBLUE, RED), cuts=(0.33, 0.62))
        cam_key(c, 1, (1.4, -3.8, 2.2), (0, 1.0, 1.6), lens=28); cam_key(c, N, (0.8, -2.8, 2.1), (0, 0.8, 1.7), lens=30)

    elif name == "trophy":
        backroom()
        top = box((3.0, 1.0, 0.1), (0.55, 0.55, 0.6), (0, 3.2, 4.6))
        glow = box((2.6, 0.9, 0.05), (1.0, 0.95, 0.6), (0, 3.2, 4.67))
        sign("TOP SHELF", (0, 2.7, 4.9), size=(1.6, 0.05, 0.35), color=GOLD, tcol=INK, tsize=0.2)
        for x in (-1.4, 1.4): box((0.1, 1.0, 4.6), ORANGE, (x, 3.2, 2.3))
        Tr = trophy((0, 1.0, 0), s=1.5)
        mouth_go(Tr["mouth"], f(0.05), f(0.9), rate=4, amt=3)
        for k, fr in enumerate(range(1, N, 10)): K(Tr["pin"], "rotation_euler", fr, (0, R(6 if k % 2 else -6), 0))
        D = dale((-2.2, -0.6, 0), -40, iron=False)
        rt = text("RETURNED", 0.1, RED, (0, -0.44, 0.56), D["neck"], extrude=0.005)
        expr(D, f(0.55), eyes="wide")
        b = bubble("DON'T EVEN\nFUCKING LOOK AT IT.", (1.1, 0.2, 2.8), col=RED, w=2.2, h=0.8, ts=0.22); appear_at(b, f(0.6))
        caps3("A BOWLING TROPHY\nRUNS THE BACK ROOM", "THE TOP SHELF\nIS HIS", "DON'T EVEN\nFUCKING LOOK AT IT", (GOLD, WHITE, RED), cuts=(0.33, 0.6))
        cam_key(c, 1, (-1.0, -4.6, 2.2), (0, 1.0, 2.2), lens=26); cam_key(c, f(0.3), (-0.6, -4.0, 2.2), (0, 1.0, 2.4), lens=28)
        cut(f(0.34), (-0.6, -4.0, 2.2), (0, 1.0, 2.4), 28, (0.6, -2.0, 3.6), (0, 3.2, 4.4), 28); cam_key(c, f(0.58), (0.4, -1.6, 3.6), (0, 3.2, 4.4), lens=30)
        cut(f(0.6), (0.4, -1.6, 3.6), (0, 3.2, 4.4), 30, (0.6, -4.4, 2.4), (0.4, 0.6, 2.4), 28); cam_key(c, N, (0.6, -4.0, 2.4), (0.4, 0.6, 2.4), lens=30)

    elif name == "clearance":
        store()
        rk = empty("rack", None, (0, 1.0, 0))
        for x in (-2.0, 2.0): cyl(0.06, 3.2, GRAYW, (x, 0, 1.6), rk, verts=6)
        cyl(0.05, 4.2, GRAYW, (0, 0, 3.15), rk, rot=(0, R(90), 0), verts=6)
        sign("CLEARANCE\n40% OFF", (0, 0, 3.75), size=(2.6, 0.1, 0.9), color=RED, tcol=WHITE, tsize=0.34, parent=rk)
        for k, x in enumerate((-1.6, -1.1, 1.1, 1.6)):
            hg = empty("hgr", rk, (x, 0, 3.0)); box((0.7, 0.1, 1.0), [PINK, LBLUE, GOLD, GREEN][k], (0, 0, -0.55), hg)
        D = dale((0, 1.1, 0.4), 0, iron=False)
        for lp in D["legs"]: lp.rotation_euler = (R(8), 0, 0)
        arms(D, 1, l=(10, 0), r=(10, 0))
        hk = cyl(0.04, 0.3, GRAYW, (0, 1.1, 3.2), verts=5)
        K(D["root"], "rotation_euler", 1, (0, 0, 0)); K(D["root"], "rotation_euler", f(0.5), (0, 0, R(0)))
        K(D["root"], "rotation_euler", f(0.55), (0, 0, R(180)))
        st = sign("AS-IS", (0, 0.36, 0.02), size=(0.5, 0.03, 0.28), color=YEL, tcol=RED, tsize=0.15, parent=D["hips"])
        st.rotation_euler = (0, 0, R(180))
        rt = text("RETURNED", 0.1, RED, (0, -0.44, 0.56), D["neck"], extrude=0.005)
        caps3("THE CLEARANCE RACK", "FORTY PERCENT OFF", "A STICKER ON HIS\nASS THAT SAYS AS-IS", (WHITE, RED, GOLD), cuts=(0.25, 0.55))
        cam_key(c, 1, (0.6, -5.6, 2.6), (0, 1.0, 2.4), lens=26); cam_key(c, f(0.54), (0.4, -4.4, 2.4), (0, 1.0, 2.2), lens=28)
        cut(f(0.56), (0.4, -4.4, 2.4), (0, 1.0, 2.2), 28, (0.3, -2.4, 1.6), (0, 1.2, 1.5), 30); cam_key(c, N, (0.3, -2.0, 1.6), (0, 1.2, 1.5), lens=32)

    elif name == "lady":
        store()
        D = dale((0, 0.6, 0), 0, iron=False)
        rt = text("RETURNED", 0.1, RED, (0, -0.44, 0.56), D["neck"], extrude=0.005)
        st = sign("AS-IS", (0, 0.36, 0.02), size=(0.5, 0.03, 0.28), color=YEL, tcol=RED, tsize=0.15, parent=D["hips"]); st.rotation_euler = (0, 0, R(180))
        L = lady("old", (1.2, -0.6, 0), 50, old=True, shirt=(0.6, 0.4, 0.7))
        arms(L, 1, l=(0, 10), r=(0, 10)); arms(L, f(0.12), l=(80, 0), r=(80, 0))
        K(D["root"], "location", f(0.12), (0, 0.6, 0)); K(D["root"], "location", f(0.2), (0, 0.6, 0.6))
        K(D["root"], "location", f(0.7), (0, 0.6, 0.6)); K(D["root"], "location", f(0.8), (0, 0.6, 0))
        expr(D, f(0.3), mouth="huge"); expr(D, f(0.55), mouth="flat")
        talk(L, f(0.5), f(0.75))
        b = bubble("DENTED.", (-1.3, -0.6, 2.6), col=RED, w=1.4, h=0.55, ts=0.3); appear_at(b, f(0.5))
        caps3("A LADY PICKS\nHIM UP", "CHECKS HIS TEETH.\nHE'S DENTED.", "THE PICKY OLD\nWITCH", (WHITE, PINK, RED), cuts=(0.25, 0.6))
        cam_key(c, 1, (2.6, -4.0, 2.4), (0.4, 0.2, 2.0), lens=28); cam_key(c, N, (2.0, -3.2, 2.4), (0.4, 0.2, 2.2), lens=30)

    elif name == "brave":
        store()
        T = tortoise((0, 4.2, 0), 0)
        cart = empty("cart", None, (0, 0, 0))
        box((1.2, 1.8, 0.08), GRAYW, (0, 0, 0.9), cart)
        for x in (-0.55, 0.55):
            for y in (-0.8, 0.8): box((0.06, 0.06, 0.9), GRAYW, (x, y, 0.45), cart); cyl(0.1, 0.06, BLACK, (x, y, 0.1), cart, rot=(0, R(90), 0), verts=8)
        I = waffle_iron((0, 0, 0.95), cart, s=1.2, rot=180)
        K(cart, "location", 1, (-7.0, 0.8, 0), "LINEAR"); K(cart, "location", f(0.3), (-0.5, 1.6, 0))
        K(cart, "rotation_euler", 1, (0, 0, R(-90))); K(cart, "rotation_euler", f(0.3), (0, 0, R(0)))
        iron_talk(I, f(0.32), f(0.9), rate=5)
        b1 = bubble("IT WAS ALL\nA MISTAKE.", (1.0, 0.8, 2.2), col=INK, w=1.8, h=0.8, ts=0.24); appear_at(b1, f(0.33)); hide_from(b1, f(0.66))
        b2 = bubble("I'VE NEVER FELT SO\nGODDAMN BRAVE.", (1.0, 0.8, 2.2), col=RED, w=2.4, h=0.8, ts=0.22); appear_at(b2, f(0.66))
        caps3("THE WAFFLE IRON\nROLLS IN ON A CART", "IT WAS ALL\nA MISTAKE", "NEVER FELT SO\nGODDAMN BRAVE", (WHITE, GOLD, RED), cuts=(0.33, 0.66))
        cam_key(c, 1, (-3.0, -4.4, 2.2), (-3.0, 1.0, 1.2), lens=26); cam_key(c, f(0.3), (-0.8, -3.6, 2.2), (-0.3, 1.6, 1.4), lens=28)
        cam_key(c, N, (-0.4, -2.6, 2.0), (-0.3, 1.6, 1.6), lens=30)

    elif name == "keep":
        store()
        T = tortoise((0, 4.2, 0), 0)
        D = dale((0, 2.0, 0), 180, iron=False)
        K(T["arm"], "rotation_euler", 1, (R(-40), 0, 0), "LINEAR"); K(T["arm"], "rotation_euler", f(0.45), (R(-120), 0, 0), "LINEAR")
        kp = text("KEEP", 0.1, (0.1, 0.6, 0.2), (0, -0.445, 0.56), D["neck"], extrude=0.008)
        appear_at(kp, f(0.45), pop=False)
        clk = empty("wclock", None, (-2.6, 5.8, 4.4)); cyl(0.6, 0.08, WHITE, (0, 0, 0), clk, rot=(R(90), 0, 0), verts=16)
        hnd = empty("h", clk, (0, -0.06, 0)); box((0.05, 0.02, 0.5), INK, (0, 0, 0.22), hnd)
        K(hnd, "rotation_euler", 1, (0, 0, 0), "LINEAR"); K(hnd, "rotation_euler", f(0.5), (0, R(1440), 0), "LINEAR")
        ct = text("CLOSING TIME", 0.35, GOLD, (-2.6, 5.6, 3.5), extrude=0.02); appear_at(ct, f(0.5))
        Tm = treadmill((4.2, 1.8, 0), -40)
        for k, fr in enumerate(range(f(0.6), N, 5)):
            for j, h in enumerate(Tm["hands"]): K(h, "rotation_euler", fr, (0, 0, R((25 if k % 2 else 0) * (1 if j else -1))))
        caps3("THE TORTOISE\nSTAMPS DALE: KEEP", "SO SLOW IT TAKES\nUNTIL CLOSING TIME", "THE TREADMILL\nCLAPS", ((0.3, 0.9, 0.4), GOLD, WHITE), cuts=(0.33, 0.6))
        cam_key(c, 1, (2.6, 0.0, 2.8), (0, 3.6, 2.4), lens=28); cam_key(c, f(0.42), (2.2, 0.4, 2.8), (0, 3.4, 2.5), lens=28)
        cut(f(0.46), (2.2, 0.4, 2.8), (0, 3.4, 2.5), 28, (0.0, 3.3, 2.35), (0, 2.0, 2.28), 34)
        cut(f(0.58), (0.0, 3.1, 2.35), (0, 2.0, 2.28), 36, (1.0, -4.0, 2.6), (2.6, 2.4, 1.8), 26); cam_key(c, N, (1.6, -3.4, 2.6), (3.2, 2.0, 1.8), lens=28)

    elif name == "home":
        kitchen()
        D = dale((-0.8, 1.2, 0), 10, iron=False)
        I = waffle_iron((0.8, 2.4, 1.1), s=1.0, rot=0)
        for k, fr in enumerate(range(f(0.1), N, 18)):
            K(I["lid"], "rotation_euler", fr, (R(-60), 0, 0)); K(I["lid"], "rotation_euler", fr + 9, (0, 0, 0))
        plate = cyl(0.5, 0.05, WHITE, (2.2, 2.3, 1.12), verts=14)
        for k in range(6):
            w = box((0.6, 0.6, 0.1), WAF, (2.2, 2.3, 1.2 + k * 0.11)); appear_at(w, f(0.15) + k * 18, pop=False)
        talk(D, f(0.35), f(0.55))
        ty = bubble("THANK YOU.", (-0.6, 0.6, 3.2), col=INK, w=1.8, h=0.6, ts=0.3); appear_at(ty, f(0.35))
        gl = text("GOLDEN AS HELL", 0.35, GOLD, (2.2, 1.6, 2.4), extrude=0.03); appear_at(gl, f(0.75))
        caps3("THEY GO HOME AND\nMAKE WAFFLES", "THANK YOU AFTER\nEVERY ONE", "PERFECT.\nGOLDEN AS HELL.", (WHITE, PINK, GOLD), cuts=(0.3, 0.62))
        cam_key(c, 1, (0.6, -4.2, 2.4), (0.6, 1.8, 1.6), lens=26); cam_key(c, N, (1.4, -2.6, 2.4), (1.4, 2.2, 1.4), lens=28)

    elif name == "burn":
        kitchen(bg=(0.85, 0.85, 0.85))
        D = dale((-0.8, 1.2, 0), 10, iron=False)
        I = waffle_iron((0.8, 2.4, 1.1), s=1.0, rot=0)
        bw = box((0.6, 0.6, 0.1), BURNT, (2.2, 2.3, 1.2))
        rnd = random.Random(5)
        for k in range(14):
            sm = ball((0.35, 0.35, 0.35), (0.35, 0.35, 0.38), (0.8 + rnd.uniform(-0.3, 0.3), 2.4, 1.4))
            appear_at(sm, f(0.08) + k * 3, pop=False); K(sm, "location", f(0.08) + k * 3, (0.8, 2.4, 1.4), "LINEAR")
            K(sm, "location", f(0.08) + k * 3 + 40, (0.8 + rnd.uniform(-1, 1), 2.4 + rnd.uniform(-0.5, 0.5), 4.0), "LINEAR")
        iron_talk(I, f(0.3), f(0.5), rate=4)
        b = bubble("UNGRATEFUL\nPRICK.", (1.6, 1.6, 2.8), col=RED, w=1.8, h=0.8, ts=0.28); appear_at(b, f(0.3)); hide_from(b, f(0.55))
        # Dale grabs it, wraps the cord, out to the truck
        K(I["root"], "location", f(0.55), (0.8, 2.4, 1.1)); K(I["root"], "location", f(0.62), (-0.2, 1.0, 1.3))
        trk = empty("trk", None, (0, 0, 0)); appear_at(trk, f(0.7), pop=False)
        plane((60, 30), (0.42, 0.62, 0.3), (24, 34, 0.0)); plane((60, 6), (0.3, 0.3, 0.32), (24, 30, 0.01))
        T = semi((30, 30, 0), rot=90, trailer=False)
        sign("TO THE STORE", (30, 26.0, 4.6), size=(3.0, 0.1, 0.6), color=TEAL, tcol=WHITE, tsize=0.32)
        K(T, "location", f(0.72), (30, 30, 0), "LINEAR"); K(T, "location", N, (18, 30, 0), "LINEAR")
        caps3("NEXT MORNING HE\nFORGETS TO SAY IT", "THE WAFFLE BURNS.\nUNGRATEFUL PRICK.", "BACK TO THE\nDAMN STORE", (WHITE, ORANGE, TEAL), cuts=(0.25, 0.62))
        cam_key(c, 1, (0.6, -4.2, 2.4), (0.6, 1.8, 1.8), lens=26); cam_key(c, f(0.68), (0.2, -3.6, 2.4), (0.2, 1.5, 1.8), lens=28)
        cut(f(0.72), (0.2, -3.6, 2.4), (0.2, 1.5, 1.8), 28, (22, 18, 3.0), (26, 30, 2.4), 26); cam_key(c, N, (20, 19, 3.0), (20, 30, 2.4), lens=26)

    finalize_caps()
    bpy.context.scene.frame_set(1)
    return N


if __name__ == "__main__":
    import bpy
    k = int(sys.argv[1]); N = int(sys.argv[2]); out = sys.argv[3]
    build(SHOTS[k][1], N)
    from kit import render_frames
    render_frames(out, N)
