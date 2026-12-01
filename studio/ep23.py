"""Episode 23: Karaoke Night."""
import sys, random, math
sys.path.insert(0, "/home/claude/deadhead-dale/studio")

S = ["Dale goes to karaoke night at a dive bar in Duluth.",
     "He grabs the microphone, and it's shaking. It whispers, please don't pick a goddamn country song.",
     "The lyrics screen isn't a screen. It's a sweaty little man in a box holding up cue cards, and he's already drunk as hell.",
     "Dale picks a power ballad. His first note sets off the fire alarm, and the sprinklers come on, which is some bullshit.",
     "The cue card guy holds up a card that just says, sing about your feelings, dipshit.",
     "So Dale does. He sings about his truck, his bad back, and a waffle he dropped in 2004.",
     "The whole bar goes quiet. A biker in the front row is crying into his hot wings, the big soft bastard.",
     "Then Gary takes the mic and sings worse than a car alarm in a hailstorm, the tone-deaf shithead.",
     "The disco ball lowers itself from the ceiling and says it's been watching Dale, and it wants to be his manager.",
     "The disco ball books him a world tour: three bars, a funeral, and a kid's birthday party in Fargo.",
     "The kids boo him. One of them throws a juice box, and it fucking hurts.",
     "Then Dale's voice gets famous on its own and leaves him. It moves to Nashville, the ungrateful bitch.",
     "Now when Dale opens his mouth, only a dial-up modem noise comes out, and it's ugly as fuck.",
     "The disco ball drops him on the spot and spins away, the glittery prick.",
     "Dale hitchhikes back to Duluth on a snowplow, cold as shit and voiceless.",
     "The microphone is still waiting by the stage. It says, I missed you, big man.",
     "His voice is at the bar too, broke as hell, asking for a ride home.",
     "Dale sings one more time. It's still terrible. The bar gives him a standing ovation, because they're all shit-faced.",
     "Gary is asleep inside the speaker, snoring in perfect key, the asshole.",
     "All week Dale practices in the truck, and come Thursday, he irons his good flannel."]

SHOTS = [(0, "arrive"), (1, "mic"), (2, "cueman"), (3, "alarm"), (4, "card"), (5, "feelings"), (6, "biker"),
         (7, "gary"), (8, "disco"), (9, "tour"), (10, "kids"), (11, "leaves"), (12, "modem"), (13, "dropped"),
         (14, "plow"), (15, "missed"), (16, "broke"), (17, "ovation"), (18, "snore"), (19, "iron")]

SFX = {"arrive": [(0.1, "ring", 0.3)], "mic": [(0.3, "buzz", 0.3)], "cueman": [(0.5, "burp", 0.5)],
       "alarm": [(0.3, "siren", 0.5), (0.55, "whoosh", 0.4)], "card": [(0.2, "whoosh", 0.3), (0.5, "ding", 0.3)],
       "feelings": [(0.3, "ding", 0.3), (0.55, "ding", 0.3), (0.8, "picfall", 0.4)], "biker": [(0.45, "sob", 0.6)],
       "gary": [(0.1, "horn", 0.5), (0.45, "siren", 0.4)], "disco": [(0.05, "grind", 0.3), (0.6, "ding", 0.4)],
       "tour": [(0.2, "cha", 0.4), (0.5, "cha", 0.3), (0.8, "party", 0.3)], "kids": [(0.6, "whoosh", 0.4), (0.75, "crash", 0.6)],
       "leaves": [(0.1, "whoosh", 0.4), (0.6, "horn", 0.3)], "modem": [(0.15, "grind", 0.6), (0.5, "buzz", 0.5)],
       "dropped": [(0.2, "whoosh", 0.4)], "plow": [(0.1, "honk", 0.4)], "missed": [(0.5, "ding", 0.3)],
       "broke": [(0.4, "cha", 0.3)], "ovation": [(0.15, "grind", 0.3), (0.55, "party", 0.6)], "snore": [(0.2, "burp", 0.3)],
       "iron": [(0.1, "honk", 0.3), (0.6, "ding", 0.3)]}

NEON = (1.0, 0.2, 0.6); NEONB = (0.2, 0.85, 1.0); WOODB = (0.35, 0.2, 0.1); WALLD = (0.22, 0.16, 0.2)
GOLD = (0.95, 0.75, 0.15); RED = (0.85, 0.12, 0.1); BLUE = (0.15, 0.35, 0.75); SILVER = (0.82, 0.84, 0.9)
ORANGE = (0.98, 0.55, 0.1); SNOW = (0.95, 0.97, 1.0); WATER = (0.4, 0.7, 1.0); GREEN = (0.2, 0.85, 0.3)
LEATHER = (0.12, 0.12, 0.13); WING = (0.8, 0.35, 0.1); NOTE = (0.98, 0.85, 0.2); CARD = (0.97, 0.95, 0.85)
GARYSH = (0.25, 0.45, 0.25)
STAGE = (0, 2.5, 0)


def build(name, N):
    import bpy
    from kit import (reset, person, cam_key, shake, arms, walk, expr, talk, face, appear_at, hide_from, K, box, ball,
                     cyl, cone, plane, text, empty, R, WHITE, BLACK, SKIN, BOOT, BROWN, MOUTH, sign, confetti, outdoor,
                     sparks, cry, semi)
    c = None
    pending = []
    shk = lambda *a, **k: pending.append((a, k))
    f = lambda x: max(1, int(round(1 + x * (N - 1))))

    # ------------------------------------------------------------ props / sets
    def bar(bg=(0.12, 0.08, 0.12), stage=True, lights=True):
        reset(bg)
        plane((40, 40), (0.3, 0.2, 0.14))
        for x in range(-20, 21, 1): box((0.03, 40, 0.01), (0.24, 0.15, 0.1), (x, 0, 0.005))
        box((40, 0.3, 8), WALLD, (0, 5, 4))
        box((0.3, 40, 8), (0.18, 0.13, 0.17), (-8, 0, 4))
        t = text("KARAOKE", 0.7, NEON, (-4.2, 4.8, 4.6)); t2 = text("NIGHT", 0.55, NEONB, (-4.2, 4.8, 3.8))
        if stage:
            box((6, 3, 0.4), WOODB, (STAGE[0], STAGE[1] + 1, 0.2))
            speaker((2.6, 3.6, 0.4)); speaker((-2.6, 3.6, 0.4))
        if lights:
            for i, col in enumerate((NEON, NEONB, GOLD)):
                cone(0.2, 0.25, 0.4, BLACK, (-2 + i * 2, 3.5, 6.0))
                ball((0.25, 0.25, 0.25), col, (-2 + i * 2, 3.4, 5.75))
        # bar counter on the right
        box((0.9, 7, 1.15), WOODB, (6.2, -0.5, 0.58)); box((1.1, 7.2, 0.1), (0.25, 0.13, 0.06), (6.2, -0.5, 1.2))
        for i in range(5): cyl(0.08, 0.35, (0.2, 0.55, 0.2) if i % 2 else (0.55, 0.3, 0.1), (6.9, -3 + i * 1.3, 1.4))

    def speaker(loc, s=1.0, front=True):
        g = empty("spk", None, loc); g.scale = (s, s, s)
        box((1.2, 1.0, 1.8), LEATHER, (0, 0, 0.9), g)
        if front:
            cyl(0.42, 0.06, (0.3, 0.3, 0.32), (0, -0.51, 0.6), g, rot=(R(90), 0, 0), verts=14)
            cyl(0.2, 0.06, (0.3, 0.3, 0.32), (0, -0.51, 1.4), g, rot=(R(90), 0, 0), verts=12)
        return g

    def mic(loc=(0, 0, 0), parent=None, s=1.0, face_=True, rot=(0, 0, 0)):
        g = empty("mic", parent, loc); g.scale = (s, s, s); g.rotation_euler = rot
        cyl(0.07, 0.55, (0.15, 0.15, 0.17), (0, 0, 0), g, verts=10)
        head = ball((0.24, 0.24, 0.26), SILVER, (0, 0, 0.36), g, sub=2)
        M = dict(root=g)
        if face_:
            for x in (-0.05, 0.05): box((0.035, 0.02, 0.05), BLACK, (x, -0.12, 0.4), g)
            M["flat"] = box((0.07, 0.02, 0.015), BLACK, (0, -0.12, 0.3), g)
            M["open"] = box((0.06, 0.02, 0.04), MOUTH, (0, -0.12, 0.3), g); M["open"].scale = (0, 0, 0)
        return M

    def mtalk(M, f0, f1, rate=4, so=(0.06, 0.02, 0.04), sf=(0.07, 0.02, 0.015)):
        on = True
        for fr in range(f0, f1, rate):
            K(M["open"], "scale", fr, so if on else (0, 0, 0), "CONSTANT")
            K(M["flat"], "scale", fr, (0, 0, 0) if on else sf, "CONSTANT"); on = not on
        K(M["open"], "scale", f1, (0, 0, 0), "CONSTANT"); K(M["flat"], "scale", f1, sf, "CONSTANT")

    def jitter(o, f0, f1, amp=0.03, step=2, axis=0):
        base = tuple(o.location)
        for k, fr in enumerate(range(f0, f1, step)):
            v = list(base); v[axis] += amp if k % 2 else -amp
            K(o, "location", fr, tuple(v), "LINEAR")
        K(o, "location", f1, base, "LINEAR")

    def dale(loc=(0, 0, 0), rot=0, tears=False, with_mic=False, mic_face=False):
        D = person("dale", tears=tears)
        D["root"].location = loc; face(D, rot)
        if with_mic:
            D["mic"] = mic((0, -0.05, 0.05), D["hands"][1], s=0.9, face_=mic_face, rot=(R(70), 0, 0))
        return D

    def gary(loc, rot=0):
        G = person("gary", shirt=GARYSH, pants=(0.4, 0.35, 0.3), hat=None, belly=False, mustache=False, hair=(0.6, 0.6, 0.6))
        box((0.5, 0.05, 0.08), BLACK, (0, -0.42, 0.42), G["neck"])
        G["root"].location = loc; face(G, rot)
        return G

    def cueman(loc, s=1.0, card_txt=None, card_f=None):
        g = empty("cuebox", None, loc); g.scale = (s, s, s)
        box((1.6, 1.2, 0.9), (0.45, 0.32, 0.2), (0, 0, 0.45), g)
        box((1.62, 0.05, 0.25), (0.35, 0.22, 0.12), (0, -0.62, 0.85), g)
        P = person("cue", shirt=(0.9, 0.9, 0.85), pants=(0.3, 0.3, 0.3), hat=None, belly=True, mustache=True, hair=(0.15, 0.12, 0.1))
        P["root"].parent = g; P["root"].location = (-0.3, 0.1, 0.45); P["root"].scale = (0.6, 0.6, 0.6)
        for x in (-0.3, 0.3): box((0.08, 0.04, 0.1), (0.35, 0.7, 1.0), (x, -0.4, 0.55), P["neck"])  # sweat
        box((0.86, 0.82, 0.08), (0.95, 0.35, 0.3), (0, 0, -0.05), P["neck"])  # flushed cheeks band
        arms(P, 1, l=(20, 20), r=(150, -10))
        cardo = empty("card", g, (0.75, -0.4, 2.3))
        box((1.5, 0.05, 0.9), CARD, (0, 0, 0), cardo)
        bottle = cyl(0.08, 0.45, (0.2, 0.5, 0.2), (-0.65, -0.45, 1.1), g)
        return dict(root=g, P=P, card=cardo, bottle=bottle)

    def disco(loc, s=1.0):
        g = empty("disco", None, loc); g.scale = (s, s, s)
        body = empty("dbody", g, (0, 0, 0))
        ball((1.2, 1.2, 1.2), SILVER, (0, 0, 0), body, sub=2)
        rnd = random.Random(3)
        for i in range(26):
            a = rnd.uniform(0, 6.28); z = rnd.uniform(-0.45, 0.45); r = math.sqrt(max(0.01, 0.36 - z * z))
            box((0.12, 0.12, 0.12), rnd.choice([(1, 1, 1), (0.6, 0.85, 1.0), (1, 0.7, 0.9)]), (r * math.cos(a), r * math.sin(a), z), body)
        box((0.24, 0.06, 0.26), WHITE, (-0.2, -0.58, 0.15), g); box((0.24, 0.06, 0.26), WHITE, (0.2, -0.58, 0.15), g)
        for x in (-0.2, 0.2): box((0.1, 0.07, 0.12), BLACK, (x, -0.62, 0.13), g)
        flat = box((0.3, 0.05, 0.05), BLACK, (0, -0.6, -0.2), g)
        op = box((0.28, 0.05, 0.16), MOUTH, (0, -0.6, -0.2), g); op.scale = (0, 0, 0)
        cyl(0.03, 6, (0.3, 0.3, 0.3), (0, 0, 3.6), g)
        return dict(root=g, body=body, flat=flat, open=op)

    def dtalk(Dm, f0, f1):
        mtalk(Dm, f0, f1, so=(0.28, 0.05, 0.16), sf=(0.3, 0.05, 0.05))

    def spin(o, f0, f1, turns=1):
        K(o, "rotation_euler", f0, (0, 0, 0), "LINEAR"); K(o, "rotation_euler", f1, (0, 0, R(360 * turns)), "LINEAR")

    def voice(loc, rot=0, s=1.0, suitcase=False, hat=False, broke=False):
        """Dale's voice: a yellow music note with legs and a face."""
        g = empty("voice", None, loc); g.scale = (s, s, s); g.rotation_euler = (0, 0, R(rot))
        b = empty("vb", g, (0, 0, 0))
        ball((0.7, 0.55, 0.55), NOTE, (0, 0, 0.75), b, sub=2)
        box((0.1, 0.1, 1.3), NOTE, (0.3, 0, 1.4), b); box((0.4, 0.1, 0.15), NOTE, (0.48, 0, 2.0), b, rot=(0, R(-25), 0))
        for x in (-0.12, 0.12): box((0.08, 0.04, 0.1), BLACK, (x, -0.28, 0.85), b)
        box((0.16, 0.04, 0.04), BLACK, (0, -0.28, 0.66), b)
        legs = []
        for x in (-0.15, 0.15):
            lg = empty("vl", g, (x, 0, 0.5)); box((0.07, 0.07, 0.5), BLACK, (0, 0, -0.25), lg); box((0.14, 0.2, 0.06), BLACK, (0, -0.05, -0.5), lg)
            legs.append(lg)
        if suitcase: box((0.4, 0.15, 0.32), (0.5, 0.25, 0.1), (0.5, -0.05, 0.4), g)
        if hat:
            box((0.75, 0.75, 0.05), (0.85, 0.8, 0.7), (0, 0, 1.12), b); box((0.4, 0.4, 0.22), (0.85, 0.8, 0.7), (0, 0, 1.25), b)
        if broke:
            for x in (-0.4, 0.4): box((0.12, 0.05, 0.18), WHITE, (x, -0.1, 0.5), g)  # pockets out
        return dict(root=g, body=b, legs=legs)

    def vwalk(V, f0, f1, start, end, rate=5):
        K(V["root"], "location", f0, start, "LINEAR"); K(V["root"], "location", f1, end, "LINEAR")
        for k, fr in enumerate(range(f0, f1, rate)):
            a = 30 if k % 2 else -30
            K(V["legs"][0], "rotation_euler", fr, (R(a), 0, 0)); K(V["legs"][1], "rotation_euler", fr, (R(-a), 0, 0))

    def biker(loc, rot=0):
        P = person("biker", shirt=LEATHER, pants=(0.15, 0.15, 0.2), hat=None, belly=True, mustache=True, hair=None, tears=True,
                   skin=(0.85, 0.6, 0.45))
        box((0.86, 0.82, 0.22), (0.1, 0.2, 0.6), (0, 0.02, 0.74), P["neck"])  # bandana
        box((0.45, 0.07, 0.4), (0.45, 0.45, 0.45), (0, -0.42, -0.02), P["neck"])  # beard
        P["root"].location = loc; face(P, rot); return P

    def kid(loc, rot=0, seed=0):
        rnd = random.Random(seed)
        P = person("kid%d" % seed, shirt=rnd.choice([(0.9, 0.3, 0.3), (0.3, 0.6, 0.9), (0.4, 0.8, 0.4), (0.9, 0.7, 0.2)]),
                   hat=None, belly=False, mustache=False, hair=rnd.choice([(0.3, 0.2, 0.1), (0.85, 0.7, 0.3), (0.1, 0.1, 0.1)]))
        cone(0.22, 0, 0.5, rnd.choice([NEON, NEONB, GOLD]), (0, 0, 0.98), P["neck"])
        P["root"].location = loc; P["root"].scale = (0.6, 0.6, 0.6); face(P, rot); return P

    def patron(loc, rot=0, seed=0, shirt=None):
        rnd = random.Random(seed + 10)
        P = person("pat%d" % seed, shirt=shirt or rnd.choice([(0.2, 0.35, 0.7), (0.55, 0.3, 0.15), (0.45, 0.45, 0.5), (0.5, 0.2, 0.5), (0.3, 0.55, 0.3)]),
                   hat=None, belly=rnd.random() < 0.6, mustache=rnd.random() < 0.5, hair=rnd.choice([(0.3, 0.2, 0.1), (0.6, 0.6, 0.6), (0.1, 0.1, 0.1)]),
                   skin=rnd.choice([(0.92, 0.65, 0.48), (0.75, 0.5, 0.35), (0.55, 0.36, 0.24)]))
        P["root"].location = loc; face(P, rot); return P

    def rain(f0, f1, cx, cy, w=6, d=3, top=6, n=60, seed=4):
        rnd = random.Random(seed)
        for i in range(n):
            x = cx + rnd.uniform(-w / 2, w / 2); y = cy + rnd.uniform(-d / 2, d / 2)
            o = box((0.04, 0.04, 0.22), WATER, (x, y, top))
            per = rnd.randint(10, 16); off = rnd.randint(0, per)
            appear_at(o, f0, pop=False)
            for fr in range(f0 + off - per, f1, per):
                K(o, "location", max(1, fr), (x, y, top), "CONSTANT")
                K(o, "location", max(1, fr) + 1, (x, y, top), "LINEAR"); K(o, "location", max(1, fr) + per, (x, y, 0.05), "CONSTANT")

    def snowfall(f0, f1, cx, cy, w=14, d=8, top=8, n=70, seed=6):
        rnd = random.Random(seed)
        for i in range(n):
            x = cx + rnd.uniform(-w / 2, w / 2); y = cy + rnd.uniform(-d / 2, d / 2); z0 = rnd.uniform(0, top)
            o = box((0.1, 0.1, 0.1), WHITE, (x, y, z0))
            K(o, "location", f0, (x, y, z0), "LINEAR"); K(o, "location", f1, (x - 1.5, y, z0 - 3), "LINEAR")

    def burst(f0, f1, center, n=20, seed=1, color=WHITE, spread=2.5, sz=0.12):
        rnd = random.Random(seed)
        for i in range(n):
            o = box((sz, sz, sz), color, center); appear_at(o, f0, pop=False)
            d = (rnd.uniform(-1, 1) * spread, rnd.uniform(-1, 0.3) * spread, rnd.uniform(-0.5, 1) * spread)
            K(o, "location", f0, center, "LINEAR"); K(o, "location", f1, tuple(c_ + d_ for c_, d_ in zip(center, d)), "LINEAR")

    def bubble(txt, loc, col=BLACK, size=0.28, w=2.4, h=1.0):
        g = empty("bub", None, loc)
        box((w, 0.05, h), WHITE, (0, 0.03, 0), g)
        text(txt, size, col, (0, -0.02, 0), g)
        return g

    # ------------------------------------------------------------ shots
    if name == "arrive":
        reset((0.08, 0.08, 0.18)); plane((120, 120), SNOW)
        plane((30, 10), (0.28, 0.28, 0.3), (0, -4, 0.01))
        b = empty("bld", None, (0, 4, 0)); box((14, 6, 5), (0.35, 0.25, 0.2), (0, 0, 2.5), b)
        box((14.4, 6.4, 0.4), (0.25, 0.18, 0.15), (0, 0, 5.1), b)
        box((1.8, 0.1, 2.8), (0.2, 0.12, 0.08), (0, -3.02, 1.4), b)
        box((7, 0.15, 1.5), BLACK, (0, -3.1, 3.8), b); text("THE RUSTY ANCHOR", 0.55, NEON, (0, -3.2, 4.0), b)
        text("KARAOKE NIGHT", 0.38, NEONB, (0, -3.2, 3.4), b)
        for x in (-4.5, 4.5): box((1.8, 0.1, 1.2), (0.95, 0.75, 0.35), (x, -3.02, 2.2), b)
        sn = sign("DULUTH, MN", (-5.2, -2.0, 1.4), size=(2.6, 0.12, 0.8), color=(0.1, 0.4, 0.2), tsize=0.38)
        snowfall(1, N, 0, -1)
        D = dale((3.2, -4.5, 0), 180 + 30); walk(D, 1, f(0.8), (3.2, -4.5, 0), (0.3, 0.4, 0))
        K(D["root"], "rotation_euler", f(0.8), (0, 0, R(180)))
        cam_key(c, 1, (2.0, -14, 3.0), (0, 2, 2.6), lens=28); cam_key(c, N, (1.0, -11, 2.6), (0, 2, 2.6), lens=30)

    elif name == "mic":
        bar()
        D = dale((0, 1.6, 0.4), 0, with_mic=True, mic_face=True)
        arms(D, 1, r=(70, 0))
        M = D["mic"]
        jitter(M["root"], 1, N, amp=0.02, axis=0)
        mtalk(M, f(0.3), f(0.95))
        expr(D, f(0.3), eyes="wide")
        t1 = text("PLEASE DON'T PICK A", 0.22, WHITE, (0.3, 0.6, 4.05)); appear_at(t1, f(0.35))
        t2 = text("GODDAMN\nCOUNTRY SONG", 0.3, RED, (0.3, 0.6, 3.55)); appear_at(t2, f(0.55))
        cam_key(c, 1, (0.5, -3.0, 3.0), (0.3, 1.6, 2.9), lens=30); cam_key(c, N, (0.5, -2.5, 3.0), (0.3, 1.6, 2.9), lens=31)

    elif name == "cueman":
        bar()
        C = cueman((0, 0.2, 0))
        text("LYRICS", 0.3, NEONB, (0, -0.65, 0.45), C["root"])
        for k, fr in enumerate(range(1, N, 8)): K(C["root"], "rotation_euler", fr, (0, R(3 if k % 2 else -3), 0))
        t1 = text("NOT A SCREEN", 0.32, WHITE, (0, -0.5, 3.4)); appear_at(t1, f(0.05)); hide_from(t1, f(0.55))
        t2 = text("DRUNK AS HELL", 0.42, RED, (0, -0.5, 3.4)); appear_at(t2, f(0.6))
        text("~ LYRICS ~", 0.2, BLACK, (0, -0.05, 0), C["card"])
        cam_key(c, 1, (0.2, -4.4, 2.4), (0, 0.5, 2.0), lens=28); cam_key(c, N, (0.2, -3.8, 2.4), (0, 0.5, 2.0), lens=29)

    elif name == "alarm":
        bar()
        D = dale((0, 1.8, 0.4), 0, with_mic=True)
        arms(D, 1, r=(70, 0)); arms(D, f(0.25), r=(70, 0), l=(60, 60))
        expr(D, f(0.25), eyes="closed", mouth="huge")
        al = empty("alarm", None, (2.0, 4.8, 5.2)); cyl(0.3, 0.15, WHITE, (0, 0, 0), al, rot=(R(90), 0, 0), verts=12)
        lamp = ball((0.3, 0.3, 0.3), RED, (0, -0.12, 0), al); appear_at(lamp, f(0.3), pop=False)
        for k, fr in enumerate(range(f(0.3), N, 4)): K(lamp, "scale", fr, (0.3, 0.3, 0.3) if k % 2 else (0.5, 0.5, 0.5), "CONSTANT")
        for x in (-2, 0, 2): cyl(0.08, 0.2, SILVER, (x, 1.5, 6.4))
        rain(f(0.5), N, 0, 1.2, w=6, d=3, top=6.3, n=80)
        t1 = text("POWER BALLAD", 0.42, GOLD, (0, -0.8, 3.7)); appear_at(t1, f(0.03)); hide_from(t1, f(0.6))
        t2 = text("SOME BULLSHIT", 0.48, RED, (0, -0.8, 3.7)); appear_at(t2, f(0.66))
        shk(f(0.3), f(0.45), amp=0.06)
        cam_key(c, 1, (0.3, -3.4, 2.8), (0, 2, 2.7), lens=28); cam_key(c, N, (0.3, -4.2, 3.0), (0, 2, 2.9), lens=26)

    elif name == "card":
        bar()
        C = cueman((0, 0.2, 0))
        t = text("SING ABOUT\nYOUR FEELINGS,", 0.2, BLACK, (0, -0.05, 0.08), C["card"]); appear_at(t, f(0.2), pop=False)
        t2 = text("DIPSHIT", 0.26, RED, (0, -0.05, -0.32), C["card"]); appear_at(t2, f(0.55))
        K(C["card"], "location", 1, (0.75, -0.4, 1.2)); K(C["card"], "location", f(0.15), (0.75, -0.4, 2.3))
        cam_key(c, 1, (0.5, -4.3, 2.2), (0.5, 0.2, 1.7), lens=28); cam_key(c, N, (0.5, -3.9, 2.2), (0.5, 0.2, 1.7), lens=29)

    elif name == "feelings":
        bar()
        D = dale((0, 1.8, 0.4), 0, with_mic=True)
        arms(D, 1, r=(70, 0)); talk(D, 1, N, rate=5)
        expr(D, 1, eyes="closed")
        # thought images
        tr = semi((-1.35, 1.2, 3.2), 25); tr.scale = (0.24, 0.24, 0.24); appear_at(tr, f(0.25))
        bk = empty("back", None, (0, 2.0, 4.2)); box((0.25, 0.1, 0.9), (0.9, 0.85, 0.8), (0, 0, 0), bk, rot=(0, R(15), 0))
        burst(f(0.45), f(0.6), (0, 1.8, 4.3), n=10, color=RED, spread=1.0)
        t_b = text("BAD BACK", 0.34, RED, (0, 1.9, 3.6)); appear_at(bk, f(0.42)); appear_at(t_b, f(0.44))
        wf = empty("waffle", None, (2.2, 2.0, 3.6)); box((0.9, 0.12, 0.9), (0.85, 0.6, 0.25), (0, 0, 0), wf)
        for i in range(3):
            box((0.05, 0.13, 0.9), (0.7, 0.45, 0.15), (-0.3 + i * 0.3, -0.01, 0), wf); box((0.9, 0.13, 0.05), (0.7, 0.45, 0.15), (0, -0.01, -0.3 + i * 0.3), wf)
        t_w = text("2004", 0.3, GOLD, (2.2, 1.9, 2.85)); appear_at(wf, f(0.65)); appear_at(t_w, f(0.75))
        K(wf, "location", f(0.8), (2.2, 2.0, 3.6)); K(wf, "location", N, (2.2, 2.0, 1.0)); K(wf, "rotation_euler", N, (0, R(60), 0))
        t_t = text("HIS TRUCK", 0.34, BLUE, (-2.3, 1.9, 2.75)); appear_at(t_t, f(0.27))
        cam_key(c, 1, (0, -4.0, 3.2), (0, 2, 3.0), lens=26); cam_key(c, N, (0, -4.3, 3.2), (0, 2, 3.0), lens=25)

    elif name == "biker":
        bar(stage=False)
        B = biker((0, 0.8, 0), 0)
        tbl = empty("tbl", None, (0, 0.0, 0)); box((1.8, 1.2, 0.08), WOODB, (0, 0, 1.05), tbl); cyl(0.08, 1.0, WOODB, (0, 0, 0.5), tbl)
        bs = empty("basket", None, (0, -0.1, 1.12)); box((0.8, 0.5, 0.2), (0.8, 0.15, 0.1), (0, 0, 0.05), bs)
        for i in range(6): ball((0.18, 0.3, 0.14), WING, (-0.25 + (i % 3) * 0.25, -0.05 + (i // 3) * 0.15, 0.2), bs)
        arms(B, 1, l=(55, 10), r=(55, 10)); K(B["neck"], "rotation_euler", 1, (R(20), 0, 0))
        cry(B, f(0.3), N)
        for i in range(4): patron((-3 + i * 2, 3, 0) if i != 2 else (2.8, 2.6, 0), 0, seed=i)
        t1 = text("THE WHOLE BAR\nGOES QUIET", 0.26, WHITE, (0, -0.4, 3.4)); appear_at(t1, f(0.03)); hide_from(t1, f(0.35))
        t2 = text("BIG SOFT\nBASTARD", 0.36, NEON, (0, -0.4, 3.3)); appear_at(t2, f(0.72))
        cam_key(c, 1, (0, -5.5, 3.0), (0, 1, 2.2), lens=28); cam_key(c, f(0.35), (0, -5.0, 2.8), (0, 1, 2.2), lens=28)
        cam_key(c, N, (0.1, -2.9, 2.4), (0, 0.8, 2.2), lens=32)

    elif name == "gary":
        bar()
        G = gary((0, 1.8, 0.4), 0)
        mic((0, -0.05, 0.05), G["hands"][1], s=0.9, face_=False, rot=(R(70), 0, 0))
        arms(G, 1, r=(70, 0), l=(30, 60)); talk(G, f(0.05), N, rate=3)
        for i in range(3):
            P = patron(((-2.6, 2.6, -1.6)[i], (-0.8, -0.8, -2.0)[i], 0), 180, seed=i + 5)
            arms(P, f(0.2 + i * 0.05), l=(160, 60), r=(160, 60))
        rnd = random.Random(9)
        for i in range(30):
            x = rnd.uniform(-3, 3); y = rnd.uniform(-1, 3); z0 = rnd.uniform(4, 7)
            o = ball((0.12, 0.12, 0.12), WHITE, (x, y, z0))
            K(o, "location", f(0.3), (x, y, z0 + 3), "LINEAR"); K(o, "location", N, (x, y, 0.1), "LINEAR")
        t0 = text("WEE-OO WEE-OO", 0.3, ORANGE, (0, 0.5, 4.2)); appear_at(t0, f(0.25)); hide_from(t0, f(0.6))
        t1 = text("TONE-DEAF\nSHITHEAD", 0.4, RED, (0, 0.5, 4.1)); appear_at(t1, f(0.7))
        shk(f(0.1), f(0.6), amp=0.05)
        cam_key(c, 1, (0.4, -5.0, 3.4), (0, 1.5, 2.6), lens=26); cam_key(c, N, (0.4, -4.4, 3.4), (0, 1.5, 2.6), lens=27)

    elif name == "disco":
        bar(lights=False)
        Dm = disco((0, 1.6, 7.0), s=1.3)
        K(Dm["root"], "location", 1, (0, 1.6, 7.5)); K(Dm["root"], "location", f(0.3), (0, 1.6, 3.6))
        for k, fr in enumerate(range(1, N, 12)): K(Dm["body"], "rotation_euler", fr, (0, 0, R(20 * k)), "LINEAR")
        dtalk(Dm, f(0.3), f(0.95))
        D = dale((1.8, 0.8, 0), -40); expr(D, f(0.3), eyes="wide")
        t1 = text("BEEN WATCHING\nYOU, DALE", 0.32, WHITE, (-0.4, -0.6, 5.0)); appear_at(t1, f(0.35)); hide_from(t1, f(0.62))
        t2 = text("I WANT TO BE\nYOUR MANAGER", 0.34, GOLD, (-0.4, -0.6, 5.0)); appear_at(t2, f(0.64))
        cam_key(c, 1, (0.5, -5.0, 4.2), (0.3, 1.2, 4.0), lens=26); cam_key(c, N, (0.5, -4.4, 4.0), (0.3, 1.2, 3.6), lens=28)

    elif name == "tour":
        reset((0.1, 0.1, 0.12))
        plane((40, 40), (0.2, 0.2, 0.22))
        pst = empty("poster", None, (0, 2, 3.0))
        box((3.6, 0.1, 5.4), (0.98, 0.92, 0.7), (0, 0, 0), pst)
        text("DALE", 0.75, RED, (0, -0.08, 2.0), pst); text("WORLD TOUR", 0.45, BLACK, (0, -0.08, 1.25), pst)
        lines = [("3 BARS", BLUE, 0.15), ("A FUNERAL", BLACK, 0.4), ("KID'S BIRTHDAY\nPARTY - FARGO", (0.8, 0.2, 0.5), 0.65)]
        for i, (tx, col, fr) in enumerate(lines):
            o = text(tx, 0.36, col, (0, -0.08, 0.3 - i * 1.0), pst); appear_at(o, f(fr))
        Dm = disco((2.7, 1.2, 4.6), s=0.8); spin(Dm["body"], 1, N, 1)
        dtalk(Dm, f(0.05), f(0.9))
        cam_key(c, 1, (0.6, -5.2, 3.2), (0.4, 2, 2.9), lens=28); cam_key(c, N, (0.6, -4.6, 3.1), (0.4, 2, 2.9), lens=29)

    elif name == "kids":
        reset((0.95, 0.85, 0.9))
        plane((40, 40), (0.6, 0.8, 0.5)); box((40, 0.3, 6), (0.95, 0.9, 0.7), (0, 5, 3))
        bn = sign("HAPPY 7TH, TYLER", (0, 4.8, 4.2), size=(5, 0.1, 0.8), color=(0.3, 0.6, 0.95), tsize=0.4)
        for i, col in enumerate((NEON, NEONB, GOLD, GREEN)):
            ball((0.5, 0.5, 0.6), col, (-4 + i * 2.6, 4.4, 3.4 + (i % 2) * 0.4)); cyl(0.01, 1.5, WHITE, (-4 + i * 2.6, 4.4, 2.5))
        D = dale((0, 2.8, 0), 0, with_mic=True); arms(D, 1, r=(70, 0))
        kids = []
        for i in range(5):
            Kd = kid((-2.4 + i * 1.2, -0.6 + (i % 2) * 0.3, 0), 180, seed=i); kids.append(Kd)
            arms(Kd, f(0.05 + i * 0.03), l=(150, 20), r=(150, 20)); talk(Kd, f(0.08), f(0.4), rate=3)
        jb = empty("juice", None, (1.2, -0.3, 1.2)); box((0.3, 0.2, 0.45), (0.95, 0.6, 0.1), (0, 0, 0), jb)
        cyl(0.02, 0.3, WHITE, (0.08, 0, 0.3), jb)
        K(jb, "location", f(0.55), (1.2, -0.3, 1.2)); K(jb, "location", f(0.72), (0.0, 2.4, 2.4), "LINEAR")
        K(jb, "rotation_euler", f(0.55), (0, 0, 0)); K(jb, "rotation_euler", f(0.72), (R(400), R(200), 0), "LINEAR")
        K(jb, "location", f(0.95), (0.4, 2.0, 0.1))
        expr(D, f(0.72), eyes="closed", mouth="huge")
        K(D["root"], "rotation_euler", f(0.72), (0, 0, 0)); K(D["root"], "rotation_euler", f(0.76), (R(-12), 0, 0)); K(D["root"], "rotation_euler", f(0.9), (0, 0, 0))
        t1 = text("BOOOO", 0.55, RED, (0, 1.0, 3.9)); appear_at(t1, f(0.08)); hide_from(t1, f(0.5))
        t2 = text("IT FUCKING\nHURTS", 0.4, RED, (0, 1.0, 4.0)); appear_at(t2, f(0.74))
        shk(f(0.72), f(0.85), amp=0.08)
        cam_key(c, 1, (0.4, -6.0, 3.0), (0, 2, 2.0), lens=26); cam_key(c, N, (0.4, -5.2, 3.0), (0, 2, 2.2), lens=27)

    elif name == "leaves":
        reset((0.95, 0.75, 0.45)); outdoor(ground=(0.75, 0.62, 0.4))
        D = dale((-1.3, 1.0, 0), 30)
        V = voice((-0.4, 0.8, 0), -60, s=1.0, suitcase=True, hat=True)
        vwalk(V, f(0.1), f(0.85), (-0.4, 0.8, 0), (3.2, 4.0, 0))
        sn = sign("NASHVILLE ->", (3.0, 4.6, 2.4), size=(3.2, 0.12, 0.8), color=(0.1, 0.4, 0.2), tsize=0.4)
        cyl(0.08, 2.2, (0.5, 0.5, 0.5), (3.0, 4.65, 1.0))
        t0 = text("FAMOUS", 0.5, GOLD, (0.7, -2.5, 3.2)); appear_at(t0, f(0.05)); hide_from(t0, f(0.55))
        t1 = text("UNGRATEFUL\nBITCH", 0.5, RED, (0.7, -2.5, 3.1)); appear_at(t1, f(0.65))
        expr(D, f(0.4), eyes="wide", mouth="open")
        arms(D, f(0.45), r=(80, 20))
        cam_key(c, 1, (0.6, -6.5, 2.8), (0.6, 2.0, 1.8), lens=24); cam_key(c, N, (1.0, -6.0, 2.8), (1.0, 2.4, 1.8), lens=25)

    elif name == "modem":
        bar()
        D = dale((0, 1.8, 0.4), 0, with_mic=True); arms(D, 1, r=(70, 0))
        expr(D, f(0.1), mouth="huge", eyes="wide")
        rnd = random.Random(2)
        for i in range(12):
            z = rnd.uniform(2.6, 3.4)
            o = box((0.35, 0.05, 0.06), GREEN, (0, 1.0, z), rot=(0, R(rnd.choice((-35, 35))), 0))
            K(o, "location", f(0.1) + i * 3, (0, 1.2, z), "LINEAR"); K(o, "location", f(0.1) + i * 3 + 20, ((-1) ** i * 2.5, -0.5, z + 0.3), "LINEAR")
            appear_at(o, f(0.1) + i * 3, pop=False)
        t0 = text("EEEE-KRRRR-\nBONG-SHHHH", 0.3, GREEN, (0, 0.3, 4.15)); appear_at(t0, f(0.1)); hide_from(t0, f(0.58))
        t1 = text("UGLY AS FUCK", 0.42, RED, (0, 0.3, 4.1)); appear_at(t1, f(0.64))
        shk(f(0.1), f(0.4), amp=0.04)
        cam_key(c, 1, (0.2, -3.8, 2.8), (0, 1.6, 2.6), lens=28); cam_key(c, N, (0.2, -3.2, 2.8), (0, 1.6, 2.6), lens=30)

    elif name == "dropped":
        bar(lights=False)
        Dm = disco((0, 2.0, 3.6), s=1.2)
        K(Dm["root"], "location", f(0.15), (0, 2.0, 3.6)); K(Dm["root"], "location", N, (0, 2.0, 9.0))
        K(Dm["body"], "rotation_euler", 1, (0, 0, 0), "LINEAR"); K(Dm["body"], "rotation_euler", N, (0, 0, R(1080)), "LINEAR")
        D = dale((1.4, 0.6, 0), -30); cry(D, f(0.5), N) if D.get("tears") else None
        expr(D, f(0.2), mouth="open")
        t1 = text("DROPPED", 0.45, WHITE, (-0.3, 0.0, 4.6)); appear_at(t1, f(0.05)); hide_from(t1, f(0.5))
        t2 = text("GLITTERY\nPRICK", 0.42, NEON, (-0.3, 0.0, 4.5)); appear_at(t2, f(0.58))
        burst(f(0.2), N, (0, 2.0, 3.6), n=20, color=SILVER, spread=3)
        cam_key(c, 1, (0.4, -5.0, 3.4), (0.2, 1.5, 3.4), lens=26); cam_key(c, N, (0.4, -5.0, 3.6), (0.2, 1.5, 4.4), lens=25)

    elif name == "plow":
        reset((0.75, 0.82, 0.9)); plane((200, 200), SNOW)
        plane((8, 200), (0.55, 0.57, 0.6), (0, 0, 0.01))
        pl = empty("plow", None, (0, 0, 0))
        box((2.4, 4.5, 1.2), ORANGE, (0, 0.8, 1.2), pl); box((2.2, 2.0, 1.6), ORANGE, (0, -0.4, 2.6), pl)
        box((2.0, 0.06, 0.8), (0.45, 0.7, 0.85), (0, -1.42, 2.8), pl)
        box((3.6, 0.4, 1.2), (0.95, 0.85, 0.1), (0, -2.4, 0.7), pl, rot=(R(-15), 0, R(0)))
        box((0.5, 0.3, 0.2), (0.95, 0.6, 0.1), (0, -0.4, 3.5), pl)
        for x in (-1.15, 1.15):
            for y in (-0.6, 2.2): cyl(0.55, 0.45, BLACK, (x, y, 0.55), pl, rot=(0, R(90), 0), verts=12)
        D = dale((0, 1.6, 1.8), 0, tears=False); D["root"].parent = pl
        arms(D, 1, l=(20, 30), r=(20, 30))
        for k, fr in enumerate(range(1, N, 3)): K(D["root"], "location", fr, (0.03 if k % 2 else -0.03, 1.6, 1.8), "LINEAR")
        for i in range(5):
            ic = cone(0.05, 0, 0.25, (0.75, 0.9, 1.0), (-0.2 + i * 0.1, -0.44, 0.1), D["neck"], rot=(R(180), 0, 0), verts=4)
        K(pl, "location", 1, (0, 4, 0), "LINEAR"); K(pl, "location", N, (0, -6, 0), "LINEAR")
        snowfall(1, N, 0, -4, w=16, d=14, top=9, n=90)
        rnd = random.Random(1)
        for i in range(12): cone(0.8, 0, 3.0, (0.15, 0.35, 0.2), ((-1) ** i * rnd.uniform(5, 9), rnd.uniform(-15, 15), 1.5), verts=6)
        sn = sign("DULUTH 212", (5.0, -8.0, 2.2), size=(2.4, 0.12, 0.7), color=(0.1, 0.4, 0.2), tsize=0.35)
        t1 = text("COLD AS SHIT", 0.6, BLUE, (0, -5.0, 5.9)); appear_at(t1, f(0.45))
        t0 = text("VOICELESS", 0.42, (0.3, 0.3, 0.35), (0, -5.0, 5.35)); appear_at(t0, f(0.7))
        cam_key(c, 1, (1.5, -12, 4.5), (0, 0, 2.4), lens=28); cam_key(c, N, (1.5, -14, 4.5), (0, -4, 2.6), lens=30)

    elif name == "missed":
        bar()
        st = empty("stand", None, (0, 1.6, 0.4)); cyl(0.04, 1.6, (0.15, 0.15, 0.17), (0, 0, 0.8), st); cyl(0.3, 0.05, (0.15, 0.15, 0.17), (0, 0, 0.02), st)
        M = mic((0, 1.6, 2.1), s=1.6)
        mtalk(M, f(0.45), f(0.9))
        D = dale((-1.5, 1.3, 0), -45); expr(D, f(0.5), eyes="wide")
        t1 = text("I MISSED YOU,\nBIG MAN", 0.28, WHITE, (0.3, 0.6, 3.6)); appear_at(t1, f(0.48))
        hrt = text("<3", 0.3, NEON, (0.6, 1.4, 2.9)); appear_at(hrt, f(0.7))
        cam_key(c, 1, (-0.5, -4.2, 2.8), (-0.4, 1.2, 2.3), lens=26); cam_key(c, N, (-0.4, -3.6, 2.7), (-0.3, 1.2, 2.3), lens=27)

    elif name == "broke":
        bar(stage=False)
        V = voice((5.0, -0.5, 0.0), -90, s=0.9, broke=True)
        st = empty("stool", None, (5.0, -0.5, 0)); cyl(0.3, 0.08, (0.6, 0.1, 0.1), (0, 0, 0.9), st); cyl(0.05, 0.9, (0.3, 0.3, 0.3), (0, 0, 0.45), st)
        V["root"].location = (5.0, -0.5, 0.92)
        for k, fr in enumerate(range(1, N, 10)): K(V["body"], "rotation_euler", fr, (0, R(5 if k % 2 else -5), 0))
        bub = bubble("NEED A\nRIDE HOME?", (3.6, -0.6, 3.6), size=0.24, w=1.9, h=1.0); appear_at(bub, f(0.55))
        D = dale((3.3, -0.2, 0), -60)
        t1 = text("BROKE AS HELL", 0.36, RED, (4.4, -1.0, 4.7)); appear_at(t1, f(0.25))
        cam_key(c, 1, (2.6, -6.0, 2.8), (4.2, 0.0, 2.2), lens=28); cam_key(c, N, (2.8, -5.2, 2.8), (4.2, 0.0, 2.2), lens=30)

    elif name == "ovation":
        bar()
        D = dale((0, 1.8, 0.4), 0, with_mic=True); arms(D, 1, r=(70, 0)); expr(D, 1, mouth="huge", eyes="closed")
        V = voice((0.9, 1.6, 0.4), 0, s=0.6)
        pats = []
        for i in range(6):
            x = -3.3 + i * 1.3; y = -1.0 - (i % 2) * 0.8
            P = patron((x, y, 0), 180, seed=i + 20)
            K(P["root"], "location", f(0.5), (x, y, 0)); K(P["root"], "location", f(0.58), (x, y, 0.15))
            arms(P, f(0.5), l=(10, 10), r=(10, 10)); arms(P, f(0.58), l=(170, 30), r=(170, 30))
            for k, fr in enumerate(range(f(0.6), N, 5)): K(P["root"], "rotation_euler", fr, (0, R(8 if (k + i) % 2 else -8), R(180)))
            pats.append(P)
        confetti(f(0.55), N, (0, 0.5, 0), n=40, h=6)
        t0 = text("STILL TERRIBLE", 0.42, WHITE, (0, -1.5, 4.2)); appear_at(t0, f(0.12)); hide_from(t0, f(0.5))
        t1 = text("STANDING OVATION", 0.42, GOLD, (0, -1.5, 4.3)); appear_at(t1, f(0.52)); hide_from(t1, f(0.75))
        t2 = text("ALL SHIT-FACED", 0.5, RED, (0, -1.5, 4.3)); appear_at(t2, f(0.77))
        cam_key(c, 1, (0.2, -6.2, 3.4), (0, 1.0, 2.6), lens=26); cam_key(c, N, (0.2, -6.8, 3.6), (0, 1.0, 2.8), lens=25)

    elif name == "snore":
        bar()
        g = empty("bigspk", None, (0, 1.5, 0.4))
        box((2.4, 0.2, 3.0), LEATHER, (0, 0.7, 1.5), g); box((2.4, 1.6, 0.25), LEATHER, (0, 0, 0.12), g); box((2.4, 1.6, 0.25), LEATHER, (0, 0, 2.88), g)
        for x in (-1.1, 1.1): box((0.2, 1.6, 3.0), LEATHER, (x, 0, 1.5), g)
        box((2.0, 0.05, 0.9), (0.08, 0.08, 0.09), (0, -0.8, 0.7), g)
        cyl(0.3, 0.06, (0.3, 0.3, 0.32), (0, -0.84, 0.7), g, rot=(R(90), 0, 0), verts=14)
        G = gary((0, 1.3, 1.6), 0); G["root"].scale = (0.5, 0.5, 0.5)
        expr(G, 1, eyes="closed")
        K(G["neck"], "rotation_euler", 1, (0, R(20), 0))
        for k, fr in enumerate(range(1, N, 14)):
            K(G["belly"] if "belly" in G else G["torso"], "scale", fr, (1.0, 1.0, 1.0) if k % 2 else (1.08, 1.08, 1.08))
        rnd = random.Random(3)
        for i in range(6):
            zz = text("Z" if i % 2 else "zz", 0.3, NOTE if i % 2 == 0 else WHITE, (0.3, 0.5, 2.6))
            st = f(0.05) + i * int(N / 8)
            appear_at(zz, st, pop=False)
            K(zz, "location", st, (0.3, 0.5, 2.6), "LINEAR"); K(zz, "location", st + 30, (1.0 + rnd.uniform(-0.3, 0.3), 0.3, 4.0), "LINEAR")
            K(zz, "scale", st + 30, (0, 0, 0), "CONSTANT")
        t1 = text("PERFECT KEY", 0.36, GOLD, (-0.2, 0.3, 4.5)); appear_at(t1, f(0.3)); hide_from(t1, f(0.68))
        t2 = text("THE ASSHOLE", 0.42, RED, (-0.2, 0.3, 4.5)); appear_at(t2, f(0.7))
        cam_key(c, 1, (0.0, -3.6, 2.8), (0, 1.5, 2.4), lens=28); cam_key(c, N, (0.0, -3.0, 2.8), (0, 1.5, 2.5), lens=30)

    elif name == "iron":
        reset((0.55, 0.65, 0.75))
        # set A: inside the truck cab (x around 0)
        plane((40, 40), (0.3, 0.3, 0.32))
        cab = empty("cab", None, (0, 0, 0))
        box((4.5, 0.2, 3.5), (0.15, 0.15, 0.17), (0, 2.2, 1.75), cab)
        box((3.6, 0.1, 1.6), (0.55, 0.75, 0.9), (0, 2.1, 2.6), cab)
        box((4.5, 1.0, 1.0), (0.25, 0.25, 0.28), (0, 1.6, 1.0), cab)
        cyl(0.55, 0.08, BLACK, (-0.8, 1.0, 1.75), cab, rot=(R(65), 0, 0), verts=16)
        D = dale((-0.8, 0.3, 0.0), 0); arms(D, 1, l=(70, 0), r=(70, 0)); talk(D, 1, f(0.5), rate=5)
        for i in range(3):
            nt = text("LA", 0.3, NOTE, (0.3 + i * 0.45, 0.3, 2.9 + i * 0.25)); appear_at(nt, f(0.05 + i * 0.1))
        # set B: Dale's place, ironing (x = 30)
        box((10, 0.3, 6), (0.85, 0.8, 0.65), (30, 3, 3))
        brd = empty("board", None, (30, 1.0, 0)); box((2.6, 0.8, 0.08), (0.75, 0.8, 0.9), (0, 0, 1.15), brd)
        for x in (-0.8, 0.8): box((0.06, 0.06, 1.15), (0.6, 0.6, 0.6), (x, 0, 0.57), brd, rot=(0, R(20 if x > 0 else -20), 0))
        fl = box((1.6, 0.6, 0.06), (0.78, 0.08, 0.06), (30, 1.0, 1.23))
        for i in range(4): box((0.05, 0.6, 0.065), BLACK, (29.4 + i * 0.4, 1.0, 1.235))
        irn = empty("ironobj", None, (30.2, 1.0, 1.3)); box((0.5, 0.28, 0.14), SILVER, (0, 0, 0), irn); box((0.4, 0.08, 0.14), BLACK, (0, 0, 0.17), irn)
        D2 = dale((30.2, 1.9, 0), 0)
        arms(D2, 1, r=(60, 0));
        for k, fr in enumerate(range(f(0.55), N, 8)): K(irn, "location", fr, (30.2 + (0.4 if k % 2 else -0.4), 1.0, 1.3))
        cal = sign("THURSDAY", (30.9, 2.8, 3.7), size=(1.8, 0.08, 0.7), color=WHITE, tcol=RED, tsize=0.34)
        t1 = text("GOOD FLANNEL", 0.36, RED, (30.0, 0.0, 3.2)); appear_at(t1, f(0.78))
        t0 = text("ALL WEEK", 0.42, WHITE, (-0.4, 0.2, 3.7)); appear_at(t0, f(0.05))
        cam_key(c, 1, (-0.4, -3.6, 2.8), (-0.4, 1.5, 2.2), lens=26, kind="LINEAR")
        cam_key(c, f(0.52) - 1, (-0.4, -3.2, 2.8), (-0.4, 1.5, 2.2), lens=27, kind="CONSTANT")
        cam_key(c, f(0.52), (30.0, -3.6, 3.0), (30.0, 1.5, 1.8), lens=27, kind="LINEAR")
        cam_key(c, N, (30.0, -3.0, 3.0), (30.0, 1.5, 1.8), lens=29)

    for a, k in pending: shake(c, *a, **k)
    return N


if __name__ == "__main__":
    import bpy
    k = int(sys.argv[1]); N = int(sys.argv[2]); out = sys.argv[3]
    build(SHOTS[k][1], N)
    from kit import render_frames
    render_frames(out, N)
