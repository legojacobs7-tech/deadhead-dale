"""Episode 22: The Thermostat."""
import sys, random, math
sys.path.insert(0, "/home/claude/deadhead-dale/studio")

S = ["Dale turns the thermostat up one degree.",
     "The thermostat slaps his hand and says, touch me again and I'll fucking freeze you.",
     "The thermostat has a tiny mustache and a tiny badge.",
     "It's been guarding this house since 1979, and it has never lost a goddamn battle.",
     "Dale puts on four sweaters and a ski mask. The thermostat says, nice try, dumbass, and drops it to fifty.",
     "Dale's breath freezes in mid-air, falls on the floor and shatters like a dish.",
     "The furnace in the basement whispers, Dale, I'm on your side, but I'm scared shitless of that guy.",
     "Then a penguin knocks on the door. He heard about the house, and he wants the two-bedroom.",
     "The penguin moves in with his whole family, forty of them, and they all pay rent, which is more than Gary ever did, the bum.",
     "The thermostat loves the penguins. It gives them their own little remote, the kiss-ass.",
     "Dale moves into the oven with a blanket. The oven says, this is weird as hell, man.",
     "The penguins throw a party. A walrus DJs, and the walrus is an asshole to everybody.",
     "The house gets on the news as the newest neighborhood in Antarctica.",
     "Scientists come to study Dale's blubber. They say it's goddamn impressive.",
     "The electric bill comes. It's six dollars. Dale has never been so happy in his damn life.",
     "Then summer hits. The penguins go home, and the thermostat cries for a week.",
     "Dale hugs the thermostat. The thermostat says, don't make this weird, you sweaty bitch.",
     "Then it's November again, Dale's freezing his ass off, and his hand starts creeping toward the dial."]

SHOTS = [(0, "turn_up"), (1, "slap"), (2, "badge"), (3, "undefeated"), (4, "sweaters"), (5, "breath"), (6, "furnace"),
         (7, "door"), (8, "family"), (9, "remote"), (10, "oven"), (11, "party"), (12, "news"), (13, "scientists"),
         (14, "bill"), (15, "summer"), (16, "hug"), (17, "creep")]

SFX = {"turn_up": [(0.6, "ding", 0.3)], "slap": [(0.12, "chomp", 0.6), (0.7, "buzz", 0.3)], "badge": [(0.25, "ding", 0.4), (0.6, "ding", 0.4)],
       "undefeated": [(0.5, "party", 0.3)], "sweaters": [(0.15, "whoosh", 0.3), (0.75, "buzz", 0.4)],
       "breath": [(0.15, "whoosh", 0.3), (0.62, "crash", 0.6)], "furnace": [(0.1, "grind", 0.3)],
       "door": [(0.05, "ring", 0.3), (0.12, "picfall", 0.2)], "family": [(0.1, "flock", 0.3), (0.65, "cha", 0.4)],
       "remote": [(0.4, "ding", 0.4), (0.75, "buzz", 0.3)], "oven": [(0.1, "whoosh", 0.3)],
       "party": [(0.05, "party", 0.5), (0.65, "horn", 0.3)], "news": [(0.05, "ring", 0.3)],
       "scientists": [(0.6, "ding", 0.3)], "bill": [(0.3, "cha", 0.5), (0.6, "party", 0.4)],
       "summer": [(0.1, "whoosh", 0.3), (0.6, "sob", 0.6)], "hug": [(0.6, "buzz", 0.3)], "creep": [(0.2, "whoosh", 0.2)]}

BEIGE = (0.88, 0.84, 0.74); GRAY = (0.6, 0.6, 0.62); LCD = (0.3, 0.85, 0.45); GOLD = (0.95, 0.75, 0.15)
RED = (0.85, 0.12, 0.1); BLUE = (0.15, 0.35, 0.75); ICE = (0.7, 0.88, 1.0); ORANGE = (0.98, 0.55, 0.1)
WALL = (0.82, 0.75, 0.6); WOOD = (0.5, 0.32, 0.16); COLD = (0.72, 0.85, 0.95); SNOW = (0.95, 0.97, 1.0)
WALRUS = (0.55, 0.38, 0.28); MUST = (0.33, 0.17, 0.06); GREEN = (0.15, 0.5, 0.25)
SWEATERS = [(0.2, 0.45, 0.25), (0.75, 0.6, 0.15), (0.25, 0.3, 0.7), (0.6, 0.2, 0.5)]
TH = (1.5, 3.8, 2.3)   # thermostat spot on the living-room wall


def build(name, N):
    import bpy
    from kit import (reset, person, cam_key, shake, arms, walk, expr, talk, face, appear_at, hide_from, K, box, ball,
                     cyl, cone, plane, text, empty, R, WHITE, BLACK, SKIN, BOOT, BROWN, MOUTH, sign, confetti, outdoor,
                     sparks, cry)
    c = None
    pending = []
    shk = lambda *a, **k: pending.append((a, k))
    f = lambda x: max(1, int(round(1 + x * (N - 1))))

    # ------------------------------------------------------------ props
    def thermo(loc, s=0.55, temps=(("68", None),), tears=False):
        g = empty("thermo", None, loc); g.scale = (s, s, s)
        box((0.7, 0.14, 1.0), BEIGE, (0, 0, 0), g)
        box((0.4, 0.03, 0.17), (0.1, 0.15, 0.1), (0, -0.08, 0.2), g)
        for i, (t, fr) in enumerate(temps):
            o = text(t, 0.13, LCD, (0, -0.1, 0.2), g)
            if fr: appear_at(o, fr, pop=False)
            if i + 1 < len(temps): hide_from(o, temps[i + 1][1])
        eyes = []
        for x in (-0.14, 0.14):
            box((0.13, 0.03, 0.12), WHITE, (x, -0.075, 0.39), g); eyes.append(box((0.06, 0.04, 0.07), BLACK, (x, -0.09, 0.38), g))
        box((0.12, 0.03, 0.03), BLACK, (-0.14, -0.08, 0.47), g, rot=(0, R(-15), 0)); box((0.12, 0.03, 0.03), BLACK, (0.14, -0.08, 0.47), g, rot=(0, R(15), 0))
        must = empty("must", g, (0, -0.09, 0.07)); box((0.28, 0.04, 0.06), MUST, (0, 0, 0), must)
        for x in (-0.13, 0.13): box((0.06, 0.04, 0.08), MUST, (x, 0, -0.03), must)
        mflat = box((0.14, 0.03, 0.025), BLACK, (0, -0.08, 0.0), g)
        mopen = box((0.14, 0.03, 0.07), MOUTH, (0, -0.08, -0.01), g); mopen.scale = (0, 0, 0)
        dial = empty("dial", g, (0, -0.08, -0.25)); cyl(0.17, 0.05, GRAY, (0, 0, 0), dial, rot=(R(90), 0, 0), verts=16)
        box((0.03, 0.03, 0.12), RED, (0, -0.03, 0.08), dial)
        badge = empty("badge", g, (0.24, -0.08, -0.4)); cone(0.08, 0.02, 0.02, GOLD, (0, 0, 0), badge, rot=(R(90), 0, 0), verts=5)
        arm = empty("tarm", g, (-0.35, 0, 0.1)); box((0.32, 0.05, 0.05), BEIGE, (-0.16, 0, 0), arm); box((0.08, 0.06, 0.08), BEIGE, (-0.33, 0, 0), arm)
        arm.rotation_euler = (0, R(-70), 0)
        T = dict(root=g, flat=mflat, open=mopen, must=must, badge=badge, arm=arm, eyes=eyes, dial=dial)
        if tears:
            T["tears"] = []
            for x in (-0.14, 0.14):
                for k in range(3): T["tears"].append((box((0.05, 0.03, 0.07), (0.3, 0.65, 1.0), (x, -0.09, 0.3), g), x, k))
        return T

    def ttalk(T, f0, f1, rate=4):
        on = True
        for fr in range(f0, f1, rate):
            K(T["open"], "scale", fr, (0.14, 0.03, 0.07) if on else (0, 0, 0), "CONSTANT")
            K(T["flat"], "scale", fr, (0, 0, 0) if on else (0.14, 0.03, 0.025), "CONSTANT"); on = not on
        K(T["open"], "scale", f1, (0, 0, 0), "CONSTANT"); K(T["flat"], "scale", f1, (0.14, 0.03, 0.025), "CONSTANT")

    def tcry(T, f0, f1):
        for (t, x, k) in T["tears"]:
            for fr in range(f0, f1, 12):
                ph = fr + k * 4
                K(t, "location", ph, (x, -0.09, 0.3), "LINEAR"); K(t, "location", ph + 11, (x * 1.6, -0.12, -0.6), "LINEAR")

    def penguin(loc, rot=0, s=0.8, parent=None, suitcase=False):
        g = empty("peng", parent, loc); g.scale = (s, s, s); g.rotation_euler = (0, 0, R(rot))
        b = empty("pbody", g, (0, 0, 0))
        ball((0.62, 0.52, 0.95), BLACK, (0, 0, 0.5), b, sub=2); ball((0.45, 0.32, 0.72), WHITE, (0, -0.13, 0.46), b, sub=2)
        ball((0.46, 0.42, 0.42), BLACK, (0, -0.02, 1.02), b, sub=2)
        for x in (-0.1, 0.1):
            box((0.09, 0.04, 0.1), WHITE, (x, -0.2, 1.06), b); box((0.045, 0.05, 0.06), BLACK, (x, -0.22, 1.05), b)
        cone(0.06, 0, 0.18, ORANGE, (0, -0.27, 0.96), b, rot=(R(90), 0, 0), verts=4)
        for x in (-1, 1): box((0.07, 0.25, 0.5), BLACK, (x * 0.33, 0, 0.55), b, rot=(0, R(x * 15), 0))
        for x in (-0.12, 0.12): box((0.15, 0.25, 0.05), ORANGE, (x, -0.08, 0.03), g)
        if suitcase: box((0.4, 0.15, 0.3), (0.5, 0.25, 0.1), (0.42, -0.05, 0.3), g)
        return g, b

    def waddle(b, f0, f1, rate=6, amt=10):
        for k, fr in enumerate(range(f0, f1, rate)): K(b, "rotation_euler", fr, (0, R(amt if k % 2 else -amt), 0))

    def living(bg=(0.6, 0.6, 0.6), win=(0.55, 0.75, 0.9), snow_out=False):
        reset(bg)
        plane((40, 40), (0.55, 0.38, 0.25))
        for x in range(-20, 21, 1): box((0.03, 40, 0.01), (0.45, 0.3, 0.18), (x, 0, 0.005))
        box((40, 0.3, 8), WALL, (0, 4, 4)); box((0.3, 40, 8), (0.78, 0.7, 0.55), (-7, 0, 4))
        box((2.6, 0.1, 1.8), win, (-2.2, 3.84, 3.0))
        for x in (-3.5, -0.9): box((0.15, 0.12, 1.9), WHITE, (x, 3.8, 3.0))
        if snow_out:
            for i in range(10): box((0.12, 0.05, 0.12), WHITE, (-3.2 + (i % 5) * 0.5, 3.78, 2.3 + (i // 5) * 0.8))
        box((3.5, 1.2, 0.8), (0.35, 0.45, 0.6), (-4.2, 2.6, 0.4)); box((3.5, 0.4, 1.4), (0.35, 0.45, 0.6), (-4.2, 3.1, 1.0))

    def dale(loc=(0, 0, 0), rot=0, tears=False, sweaters=0, mask=False):
        D = person("dale", tears=tears)
        for i in range(sweaters):
            k = 1 + (i + 1) * 0.07
            box((0.9 * k, 0.58 * k, 0.9), SWEATERS[i], (0, 0, 0.38), D["torso"]); ball((0.95 * k, 0.75 * k, 0.85), SWEATERS[i], (0, -0.16, 0.24), D["torso"])
            for sp in D["arms"]: box((0.24 * k, 0.26 * k, 0.78), SWEATERS[i], (0, 0, -0.36), sp)
        if mask:
            ball((0.9, 0.84, 0.9), (0.15, 0.15, 0.2), (0, 0.01, 0.38), D["neck"])
            box((0.5, 0.05, 0.16), SKIN, (0, -0.42, 0.4), D["neck"]); box((0.24, 0.05, 0.14), SKIN, (0, -0.42, 0.1), D["neck"])
            for s in (-1, 1): box((0.08, 0.06, 0.12), BLACK, (s * 0.15, -0.45, 0.4), D["neck"])
            ball((0.2, 0.2, 0.2), RED, (0, 0, 0.88), D["neck"])
            D["hat"].scale = (0, 0, 0)
        D["root"].location = loc; face(D, rot); return D

    def gary_pic(loc):
        g = empty("pic", None, loc)
        box((1.0, 0.06, 1.2), WOOD, (0, 0, 0), g); box((0.85, 0.07, 1.05), (0.8, 0.85, 0.9), (0, -0.01, 0), g)
        ball((0.4, 0.1, 0.45), SKIN, (0, -0.05, 0.15), g); box((0.6, 0.08, 0.35), (0.25, 0.45, 0.25), (0, -0.05, -0.28), g)
        text("GARY", 0.14, BLACK, (0, -0.08, -0.48), g)
        return g

    def walrus(loc, rot=0, s=1.0):
        g = empty("walrus", None, loc); g.scale = (s, s, s); g.rotation_euler = (0, 0, R(rot))
        ball((1.7, 1.3, 1.5), WALRUS, (0, 0, 0.75), g, sub=2)
        hd = empty("whead", g, (0, -0.35, 1.65)); ball((1.0, 0.9, 0.85), WALRUS, (0, 0, 0), hd, sub=2)
        ball((0.6, 0.35, 0.35), (0.65, 0.5, 0.4), (0, -0.42, -0.12), hd)
        for x in (-0.15, 0.15): cone(0.06, 0.0, 0.6, WHITE, (x, -0.5, -0.5), hd, rot=(R(180), 0, 0), verts=6)
        box((0.7, 0.05, 0.16), BLACK, (0, -0.45, 0.15), hd)
        for x in (-1, 1): box((0.5, 0.25, 0.15), WALRUS, (x * 0.75, -0.3, 0.9), g, rot=(0, R(x * -30), 0))
        return dict(root=g, head=hd)

    def scientist(loc, rot=0, seed=0):
        P = person("sci%d" % seed, shirt=WHITE, pants=(0.3, 0.3, 0.35), hat=None, belly=False, mustache=bool(seed % 2),
                   hair=(0.3, 0.3, 0.3) if seed else (0.75, 0.6, 0.2))
        for x in (-0.15, 0.15): box((0.2, 0.03, 0.16), (0.6, 0.85, 0.95), (x, -0.42, 0.4), P["neck"])
        cb = box((0.35, 0.05, 0.45), WOOD, (0, -0.2, 0), P["hands"][1]); box((0.3, 0.06, 0.38), WHITE, (0, -0.21, 0), P["hands"][1])
        P["root"].location = loc; face(P, rot); return P

    def tears_d(D, f0, f1):
        cry(D, f0, f1)

    # ------------------------------------------------------------ shots
    if name in ("turn_up", "slap", "creep"):
        cold = name == "creep"
        living(bg=COLD if cold else (0.6, 0.6, 0.6), win=(0.85, 0.92, 1.0) if cold else (0.55, 0.75, 0.9), snow_out=cold)
        temps = (("68", None), ("69", f(0.6))) if name == "turn_up" else ((("69", None),) if name == "slap" else (("68", None),))
        T = thermo(TH, s=0.9, temps=temps)
        D = dale((TH[0] - 1.2, 3.1, 0), 90, sweaters=4 if cold else 0)
        if name == "turn_up":
            arms(D, 1, r=(10, 10)); arms(D, f(0.35), r=(88, 0))
            K(T["dial"], "rotation_euler", f(0.5), (0, 0, 0)); K(T["dial"], "rotation_euler", f(0.6), (0, R(-25), 0))
            t = text("+1", 0.5, RED, (TH[0] + 0.3, 3.3, 3.4)); appear_at(t, f(0.62))
        elif name == "slap":
            arms(D, 1, r=(88, 0)); arms(D, f(0.15), r=(30, 40))
            K(T["arm"], "rotation_euler", 1, (0, R(-70), 0)); K(T["arm"], "rotation_euler", f(0.1), (0, R(15), 0))
            K(T["arm"], "rotation_euler", f(0.2), (0, R(-70), 0))
            expr(D, f(0.15), eyes="wide"); ttalk(T, f(0.25), f(0.9))
            t = text("TOUCH ME AGAIN", 0.3, BLUE, (TH[0] - 0.5, 3.3, 3.75)); appear_at(t, f(0.3))
            t2 = text("I'LL FUCKING\nFREEZE YOU", 0.3, RED, (TH[0] - 0.5, 3.3, 3.25)); appear_at(t2, f(0.6))
            shk(f(0.12), f(0.2), amp=0.06)
        else:
            for k, fr in enumerate(range(1, N, 2)): K(D["root"], "location", fr, (TH[0] - 1.2 + (0.03 if k % 2 else -0.03), 3.1, 0))
            arms(D, 1, l=(10, 10), r=(10, 10)); arms(D, N, l=(10, 10), r=(85, 0))
            cal = sign("NOVEMBER", (TH[0] - 2.6, 3.82, 3.3), size=(1.4, 0.06, 0.6), color=WHITE, tcol=RED, tsize=0.3)
            t = text("FREEZING\nHIS ASS OFF", 0.32, BLUE, (TH[0] - 0.6, 2.8, 3.75)); appear_at(t, f(0.3))
        cam_key(c, 1, (TH[0] - 0.9, -1.2, 2.6), (TH[0] - 0.7, 3.5, 2.1), lens=26); cam_key(c, N, (TH[0] - 0.9, -0.6, 2.6), (TH[0] - 0.7, 3.5, 2.1), lens=27)

    elif name == "badge":
        living()
        T = thermo(TH, s=1.0)
        appear_at(T["must"], f(0.2)); appear_at(T["badge"], f(0.55))
        t1 = text("TINY MUSTACHE", 0.18, MUST, (TH[0], 3.5, TH[2] + 0.75)); appear_at(t1, f(0.22))
        t2 = text("TINY BADGE", 0.18, GOLD, (TH[0], 3.5, TH[2] - 0.85)); appear_at(t2, f(0.56))
        cam_key(c, 1, (TH[0] + 0.1, 1.2, TH[2]), TH, lens=32); cam_key(c, N, (TH[0] + 0.1, 1.5, TH[2]), TH, lens=33)

    elif name == "undefeated":
        living()
        T = thermo(TH, s=0.8)
        for i, x in enumerate((-0.4, 0.0, 0.4)):
            tr = empty("trophy", None, (TH[0] + x, 3.55, 1.45)); cyl(0.08, 0.1, GOLD, (0, 0, 0.05), tr); cone(0.1, 0.15, 0.25, GOLD, (0, 0, 0.25), tr)
            appear_at(tr, f(0.4 + i * 0.08))
        box((1.6, 0.4, 0.06), WOOD, (TH[0], 3.6, 1.42))
        pl = sign("UNDEFEATED\nSINCE 1979", (TH[0], 3.75, 3.35), size=(1.5, 0.06, 0.65), color=WOOD, tcol=GOLD, tsize=0.22)
        appear_at(pl, f(0.15))
        for i in range(3):
            fr_ = sign("WON", (TH[0] - 1.6 + i * 0.0, 3.8, 1.9 + i * 0.65), size=(0.5, 0.05, 0.5), color=WHITE, tcol=RED, tsize=0.15)
        t = text("NEVER LOST", 0.32, RED, (TH[0], 3.4, 3.95)); appear_at(t, f(0.65))
        cam_key(c, 1, (TH[0] + 0.2, -0.2, 2.6), (TH[0], 3.8, 2.6), lens=28); cam_key(c, N, (TH[0] + 0.2, 0.3, 2.6), (TH[0], 3.8, 2.6), lens=29)

    elif name == "sweaters":
        living(bg=COLD)
        T = thermo(TH, s=0.9, temps=(("69", None), ("50", f(0.75))))
        D = dale((TH[0] - 1.2, 3.1, 0), 90, sweaters=4, mask=True)
        ttalk(T, f(0.45), f(0.75))
        t = text("NICE TRY,\nDUMBASS", 0.3, RED, (TH[0] - 0.5, 3.3, 3.4)); appear_at(t, f(0.45))
        t2 = text("50°", 0.5, BLUE, (TH[0] + 0.5, 3.3, 3.15)); appear_at(t2, f(0.76))
        lb = text("4 SWEATERS", 0.3, GREEN, (TH[0] - 0.6, 2.8, 3.6)); appear_at(lb, f(0.1)); hide_from(lb, f(0.44))
        cam_key(c, 1, (TH[0] - 0.9, -1.2, 2.6), (TH[0] - 0.7, 3.5, 2.1), lens=26); cam_key(c, N, (TH[0] - 0.9, -0.6, 2.6), (TH[0] - 0.7, 3.5, 2.1), lens=27)

    elif name == "breath":
        living(bg=COLD)
        D = dale((0, 0.5, 0), 0, sweaters=4, mask=True)
        cl = empty("cloud", None, (0, -0.1, 2.6))
        ball((0.4, 0.3, 0.3), WHITE, (0, 0, 0), cl); ball((0.3, 0.25, 0.25), WHITE, (0.2, -0.05, 0.08), cl)
        K(cl, "location", 1, (0, 0.0, 2.55)); K(cl, "location", f(0.25), (0, -0.6, 2.6))
        ic = empty("ice", None, (0, -0.6, 2.6)); ball((0.5, 0.38, 0.38), ICE, (0, 0, 0), ic); ball((0.36, 0.3, 0.3), ICE, (0.22, -0.05, 0.08), ic)
        K(cl, "scale", f(0.3), (1, 1, 1), "CONSTANT"); K(cl, "scale", f(0.32), (0, 0, 0), "CONSTANT")
        K(ic, "scale", 1, (0, 0, 0), "CONSTANT"); K(ic, "scale", f(0.32), (1, 1, 1), "CONSTANT")
        K(ic, "location", f(0.45), (0, -0.6, 2.6)); K(ic, "location", f(0.6), (0, -0.6, 0.15), "LINEAR")
        K(ic, "scale", f(0.61), (0, 0, 0), "CONSTANT")
        rnd = random.Random(7)
        for i in range(16):
            sh = box((0.12, 0.12, 0.05), ICE, (0, -0.6, 0.1)); a = rnd.uniform(0, 6.28); r = rnd.uniform(0.6, 1.6)
            K(sh, "scale", 1, (0, 0, 0), "CONSTANT"); K(sh, "scale", f(0.61), (0.12, 0.12, 0.05), "CONSTANT")
            K(sh, "location", f(0.61), (0, -0.6, 0.1), "LINEAR"); K(sh, "location", f(0.61) + 8, (r * math.cos(a), -0.6 + r * math.sin(a), 0.05), "LINEAR")
        t = text("FROZEN", 0.35, BLUE, (0.9, -0.6, 3.3)); appear_at(t, f(0.32))
        expr(D, f(0.65), eyes="wide")
        cam_key(c, 1, (1.6, -4.6, 2.2), (0, 0, 1.6), lens=28); cam_key(c, N, (1.4, -4.0, 2.0), (0, 0, 1.5), lens=29)

    elif name == "furnace":
        reset((0.22, 0.2, 0.2)); plane((40, 40), (0.45, 0.45, 0.47)); box((40, 0.3, 6), (0.5, 0.5, 0.52), (0, 2.5, 3))
        for x in (-3, 3): box((0.25, 0.25, 6), (0.4, 0.3, 0.2), (x, 1.5, 3))
        fu = empty("furn", None, (0, 0.8, 0))
        box((1.8, 1.4, 2.6), GRAY, (0, 0, 1.3), fu); box((0.9, 0.05, 0.6), (0.15, 0.15, 0.15), (0, -0.72, 0.8), fu)
        for i in range(4): cone(0.14, 0, 0.35, ORANGE if i % 2 else (1, 0.8, 0.1), (-0.3 + i * 0.2, -0.75, 0.72), fu, verts=5)
        cyl(0.3, 3, GRAY, (0, 0.2, 4.0), fu)
        eyes = []
        for x in (-0.35, 0.35):
            box((0.35, 0.05, 0.35), WHITE, (x, -0.72, 1.9), fu); eyes.append(box((0.14, 0.06, 0.18), BLACK, (x, -0.75, 1.85), fu))
        mo = box((0.4, 0.05, 0.12), MOUTH, (0, -0.73, 1.45), fu)
        for k, fr in enumerate(range(1, N, 3)): K(fu, "rotation_euler", fr, (0, R(1.5 if k % 2 else -1.5), 0))
        for k, fr in enumerate(range(1, N, 14)):
            for i, e in enumerate(eyes): K(e, "location", fr, ((-0.35, 0.35)[i] + (0.08 if k % 2 else -0.08), -0.75, 1.85), "CONSTANT")
        t1 = text("I'M ON YOUR SIDE", 0.3, ORANGE, (0, 0.0, 3.6)); appear_at(t1, f(0.25)); hide_from(t1, f(0.6))
        t2 = text("SCARED\nSHITLESS", 0.45, RED, (0, 0.0, 3.6)); appear_at(t2, f(0.62))
        cam_key(c, 1, (0.6, -4.8, 2.4), (0, 0.8, 2.2), lens=28); cam_key(c, N, (0.5, -4.2, 2.3), (0, 0.8, 2.2), lens=29)

    elif name == "door":
        reset((0.85, 0.92, 1.0)); plane((40, 40), (0.55, 0.38, 0.25)); plane((60, 60), SNOW, (0, 32, 0.01))
        for x in (-3.3, 3.3): box((5, 0.3, 6), WALL, (x, 0, 3))
        box((1.6, 0.3, 3.4), WALL, (0, 0, 4.7))
        hg = empty("door", None, (-0.8, 0, 0)); box((1.6, 0.12, 3.0), WOOD, (0.8, 0, 1.5), hg); ball((0.12, 0.12, 0.12), GOLD, (1.4, -0.1, 1.4), hg)
        K(hg, "rotation_euler", f(0.12), (0, 0, 0)); K(hg, "rotation_euler", f(0.25), (0, 0, R(-100)))
        P, b = penguin((0, 1.0, 0), 0, s=0.9, suitcase=True)
        for i in range(12): box((0.1, 0.1, 0.1), SNOW, (random.Random(i).uniform(-2, 2), 3, random.Random(i + 9).uniform(0.5, 4)))
        t1 = text("KNOCK KNOCK", 0.35, BLUE, (0, -0.4, 3.6)); appear_at(t1, f(0.03)); hide_from(t1, f(0.25))
        t2 = text("I WANT THE\nTWO-BEDROOM", 0.32, BLUE, (0, -0.4, 3.55)); appear_at(t2, f(0.55))
        waddle(b, f(0.3), N)
        cam_key(c, 1, (0.4, -4.6, 1.9), (0, 0.8, 1.6), lens=26); cam_key(c, N, (0.3, -3.8, 1.8), (0, 0.8, 1.5), lens=28)

    elif name == "family":
        living(bg=COLD)
        D = dale((-2.8, 0.2, 0), 60)
        rnd = random.Random(3); k = 0
        for row in range(4):
            for col in range(7):
                x = -1.0 + col * 0.7 + (0.35 if row % 2 else 0); y = 3.2 - row * 0.8
                P, b = penguin((x, y, 0), rnd.uniform(-20, 20), s=0.55)
                appear_at(P, f(0.05 + k * 0.012)); waddle(b, 1, N, rate=7 + k % 3, amt=6); k += 1
        cash = empty("cash", D["hands"][1], (0, -0.3, 0)); [box((0.4, 0.2, 0.04), (0.35, 0.7, 0.35), (0, 0, i * 0.05), cash) for i in range(6)]
        arms(D, 1, r=(70, 0)); appear_at(cash, f(0.45))
        gp = gary_pic((-5.0, 3.82, 2.6))
        t1 = text("40 PENGUINS", 0.42, BLUE, (-0.6, -1.0, 3.3)); appear_at(t1, f(0.2)); hide_from(t1, f(0.45))
        t2 = text("THEY PAY RENT", 0.4, GREEN, (-0.6, -1.0, 3.3)); appear_at(t2, f(0.47)); hide_from(t2, f(0.72))
        t3 = text("GARY: $0\nTHE BUM", 0.38, RED, (-0.9, -1.0, 3.3)); appear_at(t3, f(0.74))
        cam_key(c, 1, (-0.8, -5.2, 3.2), (0.0, 1.8, 1.6), lens=24); cam_key(c, N, (-1.4, -4.5, 3.2), (-1.0, 1.8, 1.8), lens=25)

    elif name == "remote":
        living(bg=COLD)
        T = thermo(TH, s=0.9)
        P, b = penguin((TH[0] - 0.75, 3.1, 0), -30, s=0.9)
        rm = empty("rem", T["arm"], (-0.35, -0.05, 0)); box((0.1, 0.06, 0.22), BLACK, (0, 0, 0), rm); box((0.05, 0.07, 0.05), RED, (0, -0.01, 0.06), rm)
        K(T["arm"], "rotation_euler", 1, (0, R(-70), 0)); K(T["arm"], "rotation_euler", f(0.3), (0, R(-25), 0))
        for i in range(5):
            h = text("<3", 0.25, (0.95, 0.3, 0.5), (TH[0] - 0.6 + i * 0.3, 3.4, 2.9 + (i % 2) * 0.3)); appear_at(h, f(0.15 + i * 0.05))
        waddle(b, f(0.4), N)
        t = text("KISS-ASS", 0.5, RED, (TH[0], 3.3, 3.8)); appear_at(t, f(0.72))
        cam_key(c, 1, (TH[0] - 0.2, 0.4, 2.3), (TH[0] - 0.3, 3.5, 1.9), lens=27); cam_key(c, N, (TH[0] - 0.2, 0.9, 2.3), (TH[0] - 0.3, 3.5, 1.9), lens=28)

    elif name == "oven":
        reset((0.6, 0.6, 0.6)); plane((40, 40), (0.85, 0.85, 0.82)); box((40, 0.3, 6), (0.75, 0.82, 0.72), (0, 2, 3))
        for x in (-2.4, 2.4): box((2.0, 1.4, 1.9), WOOD, (x, 0.9, 0.95)); box((2.0, 1.5, 0.08), (0.8, 0.8, 0.78), (x, 0.9, 1.94))
        ov = empty("oven", None, (0, 0.9, 0))
        box((2.6, 1.4, 0.3), WHITE, (0, 0, 0.15), ov); box((2.6, 1.4, 0.3), WHITE, (0, 0, 2.15), ov)
        for x in (-1.25, 1.25): box((0.1, 1.4, 2.3), WHITE, (x, 0, 1.15), ov)
        box((2.6, 0.1, 2.3), (0.2, 0.2, 0.2), (0, 0.65, 1.15), ov)
        box((2.6, 0.3, 0.6), WHITE, (0, 0.55, 2.55), ov)
        eyes = []
        for x in (-0.4, 0.4): box((0.3, 0.05, 0.25), WHITE, (x, 0.38, 2.6), ov); eyes.append(box((0.12, 0.06, 0.14), BLACK, (x, 0.36, 2.58), ov))
        om = box((0.4, 0.05, 0.1), MOUTH, (0, 0.38, 2.38), ov)
        for k, fr in enumerate(range(f(0.5), f(0.9), 4)): K(om, "scale", fr, (0.4, 0.05, 0.14 if k % 2 else 0.04), "CONSTANT")
        dr = empty("odoor", ov, (0, -0.7, 0.3)); box((2.4, 0.08, 1.7), (0.85, 0.85, 0.85), (0, 0, 0.85), dr)
        dr.rotation_euler = (R(-90), 0, 0)
        D = dale((0, 0, 0), 0); D["root"].parent = ov; D["root"].location = (0.0, 0.1, 0.3); D["root"].scale = (0.62, 0.62, 0.62)
        for lp in D["legs"]: lp.rotation_euler = (R(90), 0, 0)
        D["hips"].location = (0, 0, 0.45)
        expr(D, 1, eyes="closed")
        bl = box((1.3, 0.9, 0.5), (0.35, 0.55, 0.85), (0, 0.05, 0.6), ov)
        t = text("WEIRD AS\nHELL, MAN", 0.38, RED, (0, 0.0, 3.6)); appear_at(t, f(0.55))
        cam_key(c, 1, (0.8, -4.6, 2.7), (0, 0.9, 1.6), lens=27); cam_key(c, N, (0.7, -4.0, 2.6), (0, 0.9, 1.6), lens=28)

    elif name == "party":
        living(bg=(0.25, 0.2, 0.35))
        W = walrus((0.8, 3.0, 0), 0, s=1.0)
        box((2.6, 1.0, 1.0), BLACK, (0.8, 1.8, 0.5)); [cyl(0.32, 0.05, (0.2, 0.2, 0.22), (0.8 + x, 1.8, 1.03), verts=14) for x in (-0.65, 0.65)]
        text("DJ WALRUS", 0.25, GOLD, (0.8, 1.28, 0.6))
        for k, fr in enumerate(range(1, N, 6)): K(W["head"], "rotation_euler", fr, (R(12 if k % 2 else -6), 0, 0))
        rnd = random.Random(5)
        for i in range(10):
            P, b = penguin((rnd.uniform(-3.5, 3.2), rnd.uniform(-0.6, 0.8), 0), rnd.uniform(-30, 30), s=0.6)
            for k, fr in enumerate(range(1 + i, N, 6)): K(P, "location", fr, (P.location.x, P.location.y, 0.25 if k % 2 else 0.0))
        db = empty("disco", None, (-1.0, 1.5, 5.2)); ball((0.7, 0.7, 0.7), (0.85, 0.85, 0.9), (0, 0, 0), db, sub=1)
        K(db, "rotation_euler", 1, (0, 0, 0), "LINEAR"); K(db, "rotation_euler", N, (0, 0, R(360)), "LINEAR")
        confetti(1, N, (0, 1, 0), n=40, h=5.5)
        t1 = text("WALRUS DJ", 0.4, GOLD, (0.5, -0.5, 3.7)); appear_at(t1, f(0.3)); hide_from(t1, f(0.62))
        t2 = text("ASSHOLE TO\nEVERYBODY", 0.36, RED, (0.5, -0.5, 3.65)); appear_at(t2, f(0.64))
        cam_key(c, 1, (0.4, -4.6, 2.8), (0.5, 2.0, 2.0), lens=25); cam_key(c, N, (0.4, -4.0, 2.8), (0.5, 2.0, 2.0), lens=26)

    elif name == "news":
        reset((0.75, 0.88, 1.0)); plane((200, 200), SNOW)
        h = empty("house", None, (0, 6, 0))
        box((6, 5, 3.5), WALL, (0, 0, 1.75), h); cone(4.8, 0, 2.4, SNOW, (0, 0, 4.7), h, verts=4, rot=(0, 0, R(45)))
        box((1.1, 0.1, 2.0), WOOD, (0, -2.5, 1.0), h); box((1.2, 0.1, 1.0), (0.55, 0.75, 0.9), (-1.8, -2.52, 2.0), h)
        for i, (x, y) in enumerate(((-6, 2), (6, 4), (-9, 12), (9, 14))): cone(2.5, 0.4, 4 + i, ICE, (x, y, 2 + i * 0.5), verts=6)
        rnd = random.Random(2)
        for i in range(12):
            P, b = penguin((rnd.uniform(-5, 5), rnd.uniform(-1, 3), 0), rnd.uniform(-40, 40), s=0.7); waddle(b, 1 + i, N)
        tv = empty("tv", None, (0, -3, 0))
        box((7.6, 0.2, 0.3), BLACK, (0, 0, 9.2), tv); box((7.6, 0.2, 0.3), BLACK, (0, 0, 0.0), tv)
        for x in (-3.65, 3.65): box((0.3, 0.2, 9.4), BLACK, (x, 0, 4.6), tv)
        bn = sign("BREAKING NEWS", (0, -3.1, 2.3), size=(7.0, 0.1, 0.8), color=RED, tsize=0.55)
        bn2 = sign("ANTARCTICA'S NEWEST\nNEIGHBORHOOD", (0, -3.1, 1.2), size=(7.0, 0.1, 1.3), color=WHITE, tcol=BLUE, tsize=0.45)
        appear_at(bn2, f(0.3))
        cam_key(c, 1, (0, -16, 4.6), (0, 0, 4.6), lens=30); cam_key(c, N, (0, -15, 4.6), (0, 0, 4.6), lens=30)

    elif name == "scientists":
        living(bg=COLD)
        D = dale((0, 1.6, 0), 0)
        S1 = scientist((-1.3, 1.0, 0), -60, seed=0); S2 = scientist((1.3, 1.0, 0), 60, seed=1)
        arms(S1, 1, r=(60, 0)); arms(S2, 1, r=(60, 0))
        tp = box((2.0, 0.03, 0.12), (0.95, 0.85, 0.2), (0, 1.05, 1.15)); appear_at(tp, f(0.15))
        for i in range(7): box((0.02, 0.035, 0.08), BLACK, (-0.9 + i * 0.3, 1.03, 1.15))
        t1 = text("BLUBBER STUDY", 0.35, BLUE, (0, 0.6, 3.6)); appear_at(t1, f(0.1)); hide_from(t1, f(0.55))
        t2 = text("GODDAMN\nIMPRESSIVE", 0.4, RED, (0, 0.6, 3.55)); appear_at(t2, f(0.58))
        expr(S1, f(0.58), eyes="wide", mouth="open"); expr(S2, f(0.58), eyes="wide", mouth="open")
        cam_key(c, 1, (0.4, -4.6, 2.6), (0, 1.3, 2.0), lens=26); cam_key(c, N, (0.3, -4.0, 2.6), (0, 1.3, 2.0), lens=27)

    elif name == "bill":
        living(bg=COLD)
        D = dale((0, 1.2, 0), 0); arms(D, 1, l=(80, 10), r=(80, -10))
        bl = empty("bill", None, (0, 0.15, 1.3)); box((0.9, 0.04, 1.1), WHITE, (0, 0, 0), bl)
        text("ELECTRIC", 0.12, BLACK, (0, -0.03, 0.35), bl); text("$6.00", 0.26, GREEN, (0, -0.03, 0.0), bl)
        expr(D, f(0.6), mouth="huge", eyes="wide")
        confetti(f(0.6), N, (0, 0.5, 0), n=40, h=5)
        t = text("SO HAPPY", 0.5, GOLD, (0, 0.3, 3.7)); appear_at(t, f(0.62))
        cam_key(c, 1, (0.3, -3.4, 2.6), (0, 1.0, 2.3), lens=27); cam_key(c, N, (0.3, -2.8, 2.6), (0, 1.0, 2.3), lens=29)

    elif name == "summer":
        living(bg=(0.6, 0.6, 0.6), win=(1.0, 0.92, 0.5))
        T = thermo(TH, s=0.9, tears=True)
        tcry(T, f(0.5), N)
        for i in range(5):
            P, b = penguin((-1.5 - i * 0.7, 2.0 - i * 0.2, 0), 90, s=0.6, suitcase=True)
            K(P, "location", 1, (-1.5 - i * 0.7, 2.0 - i * 0.2, 0), "LINEAR"); K(P, "location", f(0.55), (-6.8, 2.0 - i * 0.2, 0), "LINEAR")
            K(P, "scale", f(0.55), (0.6, 0.6, 0.6), "CONSTANT"); K(P, "scale", f(0.56), (0, 0, 0), "CONSTANT"); waddle(b, 1, f(0.55))
        sun = ball((1.0, 0.1, 1.0), (1, 0.85, 0.2), (-2.2, 3.9, 3.3))
        t1 = text("SUMMER", 0.45, ORANGE, (-1.5, 2.0, 4.2)); appear_at(t1, f(0.05)); hide_from(t1, f(0.5))
        t2 = text("CRIED FOR\nA WEEK", 0.28, BLUE, (TH[0], 3.4, 3.15)); appear_at(t2, f(0.55))
        cam_key(c, 1, (-0.8, -3.2, 2.6), (-0.6, 3.2, 2.3), lens=24); cam_key(c, f(0.5), (-0.4, -2.2, 2.6), (0.5, 3.2, 2.3), lens=25)
        cam_key(c, N, (TH[0] - 0.1, 1.6, 2.5), (TH[0], 3.8, 2.4), lens=28)

    elif name == "hug":
        living()
        T = thermo(TH, s=0.9)
        D = dale((TH[0] - 0.35, 3.3, 0), 180); arms(D, 1, l=(90, -25), r=(90, -25))
        for i in range(6):
            sw = box((0.06, 0.06, 0.1), (0.4, 0.7, 1.0), (0, 0, 0), D["neck"]); sw.location = ((-1) ** i * 0.42, 0, 0.4 + (i % 3) * 0.1)
            appear_at(sw, f(0.2 + i * 0.05))
        ttalk(T, f(0.5), f(0.9))
        t1 = text("DON'T MAKE\nTHIS WEIRD", 0.28, BLUE, (TH[0] - 0.3, 2.6, 3.55)); appear_at(t1, f(0.45)); hide_from(t1, f(0.72))
        t2 = text("YOU SWEATY\nBITCH", 0.32, RED, (TH[0] - 0.3, 2.6, 3.55)); appear_at(t2, f(0.74))
        cam_key(c, 1, (-1.2, -0.6, 2.8), (TH[0], 3.4, 2.3), lens=27); cam_key(c, N, (-0.9, 0.0, 2.8), (TH[0], 3.4, 2.3), lens=28)

    for a, k in pending: shake(c, *a, **k)
    return N


if __name__ == "__main__":
    import bpy
    k = int(sys.argv[1]); N = int(sys.argv[2]); out = sys.argv[3]
    build(SHOTS[k][1], N)
    from kit import render_frames
    render_frames(out, N)
