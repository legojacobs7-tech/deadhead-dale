"""Episode 43: The Rental Counter (random pick 2026-12-10-B)."""
import sys, random, math
sys.path.insert(0, "/home/claude/deadhead-dale/studio")

S = ["Dale's at the rental car counter at the Spokane airport, and all he wants is the cheapest goddamn car they've got.",
     "The agent is a hedgehog in a blazer, standing on a stack of brochures, smiling like he's about to ruin Dale's whole fucking week.",
     "He says the compact is gone, but for nine bucks more, Dale can have a minivan with a mariachi band already in the back.",
     "Dale says no. The hedgehog types for four straight minutes without blinking, the creepy little prick.",
     "Insurance? Dale says no. The hedgehog slides over a photo of a car on fire in a lake and says, your funeral, asshole.",
     "Toll pass? No. Prepaid gas? No. A guy named Ron who rides in the trunk and screams if you speed? Hell no.",
     "Dale said no to everything, and somehow he owes eleven hundred dollars, which is pure horseshit.",
     "And every time he says no, the car gets bigger. Minivan. School bus. A cement mixer. A goddamn blimp, tied up out on runway six.",
     "The line behind him wraps around baggage claim and out into Idaho, and they've started a little town back there, with a mayor who already hates Dale's fat guts.",
     "The GPS on the counter is a goose in a headset, and every direction she gives is just, go to hell, in a different accent.",
     "Dale signs, just to make it stop. Forty pages, initial here and here and here, and one page that just says sucker, in big-ass letters.",
     "The hedgehog hands over the keys. It's the blimp. Of course it's the fucking blimp.",
     "Dale flies it to his cousin's for three days, and he can't park a blimp for shit, so he ties it to a church steeple, and the preacher's mad as hell.",
     "Back at the counter, the hedgehog walks all the way around the blimp with a clipboard and a tiny flashlight, real slow, humming like a jackass.",
     "He finds a scratch. Then a dent. Then a family of raccoons living in the gondola, who say they were there first, the furry squatters.",
     "Damage fee, cleaning fee, raccoon fee, and one called a because-I-can fee, which is honestly fucking beautiful.",
     "Dale says, I got the insurance, didn't I? And the hedgehog slides the photo of the burning car back across the counter and winks.",
     "Twenty-two thousand dollars. Dale pays with his truck, his boots and his mustache, and the hedgehog hangs the mustache on the wall with all the others, the smug bastard.",
     "Next spring, Dale lands in Spokane again with a brand-new mustache, and he walks off the plane with a real bad feeling in his gut."]

SHOTS = [(i, n) for i, n in enumerate(['counter', 'hedgehog', 'minivan', 'typing', 'photo', 'ron', 'owes', 'bigger', 'line', 'gps',
                                        'sign', 'keys', 'steeple', 'inspect', 'raccoons', 'fees', 'wink', 'pays', 'spring'])]

SFX = {"counter": [(0.05, "steps", 0.4), (0.6, "ding", 0.25)],
       "hedgehog": [(0.3, "squeak", 0.35), (0.75, "laugh", 0.25)],
       "minivan": [(0.45, "mariachi", 0.8), (0.8, "horn", 0.3)],
       "typing": [(0.12, "typing", 0.8), (0.45, "typing", 0.7), (0.8, "scratch", 0.3)],
       "photo": [(0.4, "slide", 0.4), (0.55, "crash", 0.35)],
       "ron": [(0.1, "buzz", 0.3), (0.35, "buzz", 0.3), (0.65, "gasp", 0.4)],
       "owes": [(0.35, "receipt", 0.8), (0.85, "trombone", 0.3)],
       "bigger": [(0.2, "boing", 0.35), (0.38, "horn", 0.4), (0.55, "grind", 0.35), (0.75, "blimp", 0.7)],
       "line": [(0.15, "crowd", 0.5), (0.7, "gavel", 0.45)],
       "gps": [(0.1, "honk", 0.5), (0.45, "honk", 0.4), (0.75, "honk", 0.4)],
       "sign": [(0.1, "pageflip", 0.5), (0.4, "staple", 0.4), (0.8, "rimshot", 0.3)],
       "keys": [(0.15, "ding", 0.25), (0.5, "blimp", 0.6), (0.8, "slide", 0.0)],
       "steeple": [(0.1, "blimp", 0.5), (0.55, "churchbell", 0.8), (0.85, "gasp", 0.0)],
       "inspect": [(0.1, "steps", 0.4), (0.5, "kazoo", 0.25)],
       "raccoons": [(0.1, "squeak", 0.4), (0.3, "thud", 0.35), (0.6, "growl", 0.4)],
       "fees": [(0.05, "receipt", 0.6), (0.75, "tada", 0.3)],
       "wink": [(0.4, "slide", 0.35), (0.8, "kiss", 0.3)],
       "pays": [(0.1, "cha", 0.4), (0.5, "blanketrip", 0.5), (0.8, "staple", 0.4)],
       "spring": [(0.1, "whoosh", 0.4), (0.6, "steps", 0.35), (0.9, "gurgle", 0.3)]}
for _k in list(SFX):
    SFX[_k] = [x for x in SFX[_k] if x[2] > 0]

INK = (0.08, 0.08, 0.1); GOLD = (0.95, 0.75, 0.15); RED = (0.85, 0.12, 0.1); BLUE = (0.2, 0.35, 0.8)
SILVER = (0.78, 0.8, 0.86); NAVY = (0.12, 0.16, 0.35); HEDGE = (0.45, 0.32, 0.2); FACE = (0.85, 0.7, 0.5)
FLOOR = (0.78, 0.78, 0.74); WALLA = (0.9, 0.9, 0.86); GREEN = (0.15, 0.55, 0.3); SKY = (0.62, 0.75, 0.9)
TARMAC = (0.38, 0.38, 0.4); ORANGE = (1.0, 0.5, 0.08); YEL = (0.98, 0.8, 0.1); GRAY = (0.5, 0.5, 0.52)


def build(name, N):
    import bpy
    from kit import (reset, person, cam_key, arms, walk, expr, talk, face, appear_at, hide_from, K, box, ball, mat,
                     cyl, cone, plane, text, empty, R, WHITE, BLACK, SKIN, BOOT, BROWN, MOUTH, sign, confetti, sparks, cry,
                     car, goose, honk, podium, flames)
    c = None
    pending = []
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

    # ---------------------------------------------------------------- characters / props
    def dale(loc=(0, 0, 0), rot=0, mustache=True, boots=True):
        D = person("dale", mustache=mustache); D["root"].location = loc; face(D, rot)
        if not boots:
            for lp in D["legs"]: box((0.36, 0.48, 0.19), SKIN, (0, -0.06, -0.84), lp)
        return D

    def hedgehog(loc, rot=0, s=1.0):
        g = empty("hh", None, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s, s, s)
        body = empty("hbody", g, (0, 0, 0))
        box((0.75, 0.55, 0.8), NAVY, (0, 0, 0.55), body)                       # blazer
        box((0.2, 0.05, 0.5), WHITE, (0, -0.28, 0.65), body); box((0.08, 0.06, 0.35), RED, (0, -0.31, 0.62), body)
        box((0.07, 0.06, 0.05), GOLD, (-0.25, -0.29, 0.8), body)                 # name badge
        hd = empty("hhead", body, (0, 0, 1.25))
        ball((0.85, 0.8, 0.75), HEDGE, (0, 0.08, 0), hd, sub=2)
        from mathutils import Vector
        rnd = random.Random(3)
        for k in range(46):
            d = Vector((rnd.uniform(-1, 1), rnd.uniform(0.0, 1.0), rnd.uniform(-0.5, 1.0))).normalized()
            if d.y < 0.05 and d.z < 0.55: continue
            cn = cone(0.08, 0, 0.42, (0.28, 0.18, 0.1), tuple(d * 0.42 + Vector((0, 0.08, 0))), hd, verts=4)
            cn.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
        for k in range(30):
            d = Vector((rnd.uniform(-1, 1), rnd.uniform(0.3, 1.0), rnd.uniform(-1.2, 0.6))).normalized()
            cn = cone(0.08, 0, 0.4, (0.28, 0.18, 0.1), (d.x * 0.4, 0.3 + d.y * 0.3, 0.55 + d.z * 0.45), body, verts=4)
            cn.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
        ball((0.55, 0.4, 0.45), FACE, (0, -0.25, -0.08), hd)
        ball((0.12, 0.1, 0.1), BLACK, (0, -0.48, -0.08), hd)
        eyes = []
        for x in (-0.15, 0.15): eyes.append(ball((0.08, 0.05, 0.1), BLACK, (x, -0.42, 0.06), hd))
        wink_e = box((0.12, 0.05, 0.03), BLACK, (0.15, -0.43, 0.05), hd); wink_e.scale = (0, 0, 0); wink_e["_s"] = (0.12, 0.05, 0.03)
        sm = box((0.24, 0.05, 0.04), MOUTH, (0, -0.45, -0.2), hd); sm["_s"] = (0.24, 0.05, 0.04)
        for x in (-0.13, 0.13): box((0.07, 0.05, 0.04), MOUTH, (x, -0.44, -0.17), hd)
        armsl = []
        for sx in (-1, 1):
            a_ = empty("ha", body, (sx * 0.42, 0, 0.85)); box((0.16, 0.16, 0.5), NAVY, (0, 0, -0.22), a_); ball((0.14, 0.14, 0.14), FACE, (0, 0, -0.5), a_)
            armsl.append(a_)
        for x in (-0.18, 0.18): box((0.16, 0.22, 0.25), FACE, (x, -0.05, 0.1), g)
        return dict(root=g, body=body, head=hd, mouth=sm, eyes=eyes, wink=wink_e, arms=armsl)

    def wink(Hh, fr):
        K(Hh["eyes"][1], "scale", fr, (0, 0, 0), "CONSTANT"); K(Hh["wink"], "scale", fr, (0.12, 0.05, 0.03), "CONSTANT")
        K(Hh["eyes"][1], "scale", fr + 10, (0.08, 0.05, 0.1), "CONSTANT"); K(Hh["wink"], "scale", fr + 10, (0, 0, 0), "CONSTANT")

    def brochures(loc, n=10):
        g = empty("broch", None, loc); rnd = random.Random(1)
        for k in range(n):
            box((0.9, 0.7, 0.09), rnd.choice([(0.9, 0.3, 0.3), (0.3, 0.6, 0.9), (0.95, 0.85, 0.3), WHITE]), (rnd.uniform(-0.04, 0.04), 0, 0.045 + k * 0.09), g, rot=(0, 0, R(rnd.uniform(-6, 6))))
        return g

    def terminal(bg=WALLA, sky_window=True):
        reset(bg)
        plane((60, 60), FLOOR)
        box((30, 0.3, 9), WALLA, (0, 7, 4.5))
        sg = sign("CAR RENTAL", (0, 6.8, 5.6), size=(6, 0.15, 1.2), color=GREEN, tcol=WHITE, tsize=0.6)
        sign("SPOKANE INTL", (-7.5, 6.8, 6.8), size=(4.4, 0.12, 0.8), color=NAVY, tcol=WHITE, tsize=0.38)
        cnt = box((6.0, 1.2, 1.4), (0.85, 0.82, 0.78), (0, 2.2, 0.7)); box((6.2, 1.3, 0.1), (0.3, 0.3, 0.32), (0, 2.2, 1.45))
        box((6.0, 0.05, 0.3), GREEN, (0, 1.58, 1.1))
        mon = empty("mon", None, (1.8, 2.5, 1.5)); box((0.9, 0.08, 0.6), INK, (0, 0, 0.45), mon); box((0.1, 0.1, 0.3), INK, (0, 0.05, 0.15), mon)
        box((0.8, 0.1, 0.25), (0.25, 0.25, 0.27), (1.8, 2.0, 1.55))
        if sky_window:
            for x in (8.5, 12.5):
                box((3.6, 0.1, 4.0), (0.6, 0.8, 0.95), (x, 6.84, 3.4)); box((3.8, 0.12, 0.15), SILVER, (x, 6.8, 1.4))
        return dict(mon=mon)

    def tarmac(bg=SKY):
        reset(bg)
        plane((200, 200), (0.55, 0.65, 0.45))
        plane((14, 200), TARMAC, (0, 30, 0.01))
        for y in range(-10, 90, 6): plane((0.4, 2.6), WHITE, (0, y, 0.02))
        text("6", 3.0, WHITE, (0, -14, 0.03), rot=(0, 0, 0), extrude=0.0)

    def blimp(loc, rot=0, s=1.0):
        g = empty("blimp", None, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s, s, s)
        ball((9.0, 3.0, 3.0), SILVER, (0, 0, 0), g, sub=2)
        for (sy, sz) in ((0, 1), (0, -1), (1, 0), (-1, 0)):
            box((1.8, 0.12 if sy == 0 else 1.6, 1.6 if sy == 0 else 0.12), RED, (4.0, sy * 1.3, sz * 1.3), g)
        text("RENT-A-BLIMP", 0.7, RED, (0, -1.52, 0.3), g, rot=(R(90), 0, 0), extrude=0.02)
        text("RENT-A-BLIMP", 0.7, RED, (0, 1.52, 0.3), g, rot=(R(90), 0, R(180)), extrude=0.02)
        gon = empty("gon", g, (-0.5, 0, -2.7))
        for x in (-0.8, 0.8): box((0.08, 0.08, 1.2), INK, (x, 0, 0.6), gon)
        box((2.0, 1.0, 0.7), (0.9, 0.9, 0.88), (0, 0, 0), gon)
        for x in (-0.6, 0, 0.6):
            for y in (-0.51, 0.51): box((0.35, 0.03, 0.3), (0.4, 0.6, 0.8), (x, y, 0.05), gon)
        return dict(root=g, gon=gon)

    def raccoon(parent, loc, s=0.5, rot=0):
        g = empty("rac", parent, loc); g.scale = (s, s, s); g.rotation_euler = (0, 0, R(rot))
        ball((0.7, 0.6, 0.7), GRAY, (0, 0, 0.35), g)
        hd = ball((0.55, 0.5, 0.45), GRAY, (0, -0.1, 0.85), g)
        box((0.5, 0.05, 0.14), BLACK, (0, -0.35, 0.9), g)
        for x in (-0.12, 0.12): ball((0.07, 0.04, 0.07), WHITE, (x, -0.38, 0.9), g)
        for x in (-0.2, 0.2): cone(0.1, 0, 0.18, GRAY, (x, -0.05, 1.12), g, verts=4)
        return g

    def photo(loc, s=1.0, rot=0, parent=None):
        g = empty("photo", parent, loc); g.scale = (s, s, s); g.rotation_euler = (0, 0, R(rot))
        box((1.0, 0.7, 0.02), WHITE, (0, 0, 0), g)
        box((0.86, 0.3, 0.025), (0.2, 0.4, 0.7), (0, 0.1, 0.0), g)
        box((0.4, 0.2, 0.06), (0.3, 0.3, 0.32), (0, -0.05, 0.03), g)
        for k, x in enumerate((-0.12, 0.0, 0.12)): cone(0.08, 0, 0.2, ORANGE if k % 2 else RED, (x, -0.05, 0.1), g, rot=(0, 0, 0), verts=4)
        return g

    def minivan(loc, rot=0, col=(0.6, 0.6, 0.65), s=1.0):
        g = empty("van", None, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s, s, s)
        box((2.1, 4.8, 1.6), col, (0, 0, 1.1), g); box((2.12, 3.4, 0.6), (0.5, 0.7, 0.85), (0, 0.4, 1.5), g)
        for x in (-1.05, 1.05):
            for y in (-1.5, 1.5): cyl(0.4, 0.3, BLACK, (x, y, 0.4), g, rot=(0, R(90), 0))
        return g

    def bus(loc, rot=0):
        g = empty("bus", None, loc); g.rotation_euler = (0, 0, R(rot))
        box((2.5, 10, 2.6), YEL, (0, 0, 1.7), g); box((2.52, 8, 0.7), (0.5, 0.7, 0.85), (0, 0.5, 2.3), g)
        text("SCHOOL BUS", 0.4, INK, (0, -5.02, 2.7), g, extrude=0.01)
        for x in (-1.25, 1.25):
            for y in (-3.5, 3.5): cyl(0.5, 0.3, BLACK, (x, y, 0.5), g, rot=(0, R(90), 0))
        return g

    def mixer(loc, rot=0):
        g = empty("mixer", None, loc); g.rotation_euler = (0, 0, R(rot))
        box((2.6, 3.0, 2.6), WHITE, (0, -3.2, 1.8), g); box((2.6, 8.4, 0.6), GRAY, (0, 0.4, 0.9), g)
        dr = empty("drum", g, (0, 1.6, 2.8)); cone(1.5, 0.6, 4.8, ORANGE, (0, 0, 0), dr, rot=(R(-80), 0, 0), verts=10)
        for x in (-1.3, 1.3):
            for y in (-3.2, 0.5, 3.0): cyl(0.6, 0.4, BLACK, (x, y, 0.6), g, rot=(0, R(90), 0))
        return dict(root=g, drum=dr)

    def tagger(n, seed, x0, y0, dy=-1.1, dx=0.0):
        out = []
        rnd = random.Random(seed)
        for k in range(n):
            P = person("q%d_%d" % (seed, k), shirt=rnd.choice([(0.3, 0.5, 0.3), (0.6, 0.2, 0.3), (0.2, 0.3, 0.6), (0.7, 0.6, 0.2), (0.5, 0.5, 0.5)]),
                       pants=(0.25, 0.25, 0.3), hat=None, belly=rnd.random() < 0.4, mustache=rnd.random() < 0.3,
                       hair=rnd.choice([(0.3, 0.2, 0.1), (0.6, 0.6, 0.6), (0.9, 0.75, 0.3), (0.1, 0.1, 0.1)]))
            P["root"].location = (x0 + dx * k + rnd.uniform(-0.1, 0.1), y0 + dy * k, 0); face(P, 0)
            out.append(P)
        return out

    def headset(G):
        h = empty("hs", G["neck"], (0, -0.06, 0.56))
        box((0.3, 0.05, 0.05), INK, (0, 0, 0.13), h, rot=(0, 0, R(90)))
        for x in (-0.12, 0.12): ball((0.08, 0.08, 0.08), INK, (x, 0, 0.0), h)
        box((0.03, 0.2, 0.03), INK, (0.12, -0.1, -0.05), h); ball((0.05, 0.05, 0.05), RED, (0.12, -0.2, -0.05), h)

    # ---------------------------------------------------------------- shots
    if name == "counter":
        terminal()
        Hh = hedgehog((0, 2.6, 1.5 + 0.9), 0, s=0.9); brochures((0, 2.6, 1.5))
        D = dale((-2.5, -5.0, 0), -20)
        walk(D, 1, f(0.5), (-2.5, -5.0, 0), (-0.3, 0.9, 0), step=6)
        lst = [("COMPACT", "$$"), ("CHEAPEST", "$")]
        cheap = bubble("THE CHEAPEST\nGODDAMN CAR", (-1.6, 0.4, 3.6), col=RED, w=2.6, h=0.9, ts=0.26); appear_at(cheap, f(0.62))
        caps3("RENTAL CAR\nCOUNTER", "SPOKANE\nAIRPORT", "THE CHEAPEST\nGODDAMN CAR", (WHITE, (0.5, 0.75, 1.0), RED), cuts=(0.3, 0.55))
        cam_key(c, 1, (-4.0, -10.0, 3.2), (0, 2.0, 2.4), lens=26); cam_key(c, N, (-3.0, -4.6, 2.8), (-0.3, 1.6, 2.4), lens=28)

    elif name == "hedgehog":
        terminal()
        Hh = hedgehog((0, 2.6, 1.5 + 0.9), 0, s=0.9); brochures((0, 2.6, 1.5))
        K(Hh["mouth"], "scale", f(0.5), (0.34, 0.05, 0.08), "CONSTANT")
        bz = text("BLAZER", 0.2, WHITE, (0.9, 1.8, 2.9), extrude=0.02); appear_at(bz, f(0.2)); hide_from(bz, f(0.45))
        br = text("BROCHURES", 0.2, WHITE, (1.0, 1.8, 1.9), extrude=0.02); appear_at(br, f(0.3)); hide_from(br, f(0.5))
        caps3("A HEDGEHOG\nIN A BLAZER", "ON A STACK OF\nBROCHURES", "RUIN DALE'S WHOLE\nFUCKING WEEK", (HEDGE, (0.5, 0.75, 1.0), RED), cuts=(0.3, 0.55))
        cam_key(c, 1, (0.6, -2.4, 3.2), (0, 2.4, 3.0), lens=30); cam_key(c, N, (0.2, -0.6, 3.4), (0, 2.4, 3.4), lens=34)

    elif name == "minivan":
        terminal()
        Hh = hedgehog((0, 2.6, 1.5 + 0.9), 0, s=0.9); brochures((0, 2.6, 1.5))
        mouth_go(Hh["mouth"], f(0.05), f(0.6), rate=4, amt=3)
        cg = text("COMPACT:\nGONE", 0.35, RED, (-2.2, 1.5, 3.4), extrude=0.03); appear_at(cg, f(0.1)); hide_from(cg, f(0.4))
        nb = text("+$9", 0.6, GOLD, (2.2, 1.5, 3.6), extrude=0.04); appear_at(nb, f(0.3))
        mv = minivan((16.0, -0.5, 0), 90, col=(0.8, 0.25, 0.2))
        K(mv, "location", f(0.35), (16.0, -0.5, 0)); K(mv, "location", f(0.52), (5.2, -0.5, 0))
        for k in range(4):
            o = text("TOOT!" if k % 2 else "AY-AY-AY!", 0.4, YEL, (3.8 + k * 0.9, -1.0, 3.0 + (k % 2) * 0.6), extrude=0.03)
            appear_at(o, f(0.55) + k * 5)
        caps3("THE COMPACT\nIS GONE", "NINE BUCKS\nMORE", "A MARIACHI BAND\nIN THE BACK", (WHITE, GOLD, (0.95, 0.4, 0.6)), cuts=(0.3, 0.5))
        cam_key(c, 1, (2.0, -3.0, 3.2), (0.4, 2.4, 3.0), lens=28); cam_key(c, f(0.45), (1.0, -6.0, 3.4), (4.0, 0.0, 1.8), lens=24)
        cam_key(c, N, (1.6, -6.4, 3.2), (4.4, -0.5, 2.0), lens=24)

    elif name == "typing":
        T = terminal()
        Hh = hedgehog((1.4, 2.6, 1.5 + 0.9), 0, s=0.9); brochures((1.4, 2.6, 1.5))
        D = dale((-0.8, 0.9, 0), 0)
        talk(D, f(0.02), f(0.12), rate=4)
        no = bubble("NO.", (-0.8, 0.5, 3.4), col=RED, w=1.0, h=0.6, ts=0.34); appear_at(no, f(0.03)); hide_from(no, f(0.2))
        for k, fr in enumerate(range(f(0.15), N, 3)):
            for i, a in enumerate(Hh["arms"]): K(a, "rotation_euler", fr, (R(-60 + (12 if (k + i) % 2 else 0)), 0, 0))
        clk = text("0:00", 0.6, RED, (-1.0, 6.7, 6.0), extrude=0.03)
        for k in range(5):
            t = text("%d:00" % k, 0.6, RED, (-1.6, 6.7, 3.8), extrude=0.03); appear_at(t, f(0.15 + k * 0.15), pop=False)
            if k < 4: hide_from(t, f(0.15 + (k + 1) * 0.15))
        hide_from(clk, 2)
        caps3("DALE SAYS NO", "FOUR MINUTES,\nNO BLINKING", "THE CREEPY\nLITTLE PRICK", (WHITE, RED, HEDGE), cuts=(0.15, 0.62))
        cam_key(c, 1, (-1.6, -3.4, 3.2), (0.6, 2.4, 2.8), lens=28); cam_key(c, f(0.6), (1.2, -1.0, 3.3), (1.4, 2.6, 3.3), lens=36)
        cam_key(c, N, (1.3, 0.2, 3.3), (1.4, 2.6, 3.3), lens=40)

    elif name == "photo":
        terminal()
        Hh = hedgehog((1.4, 2.6, 1.5 + 0.9), 0, s=0.9); brochures((1.4, 2.6, 1.5))
        D = dale((-0.8, 0.9, 0), 0)
        ins = bubble("INSURANCE?", (1.6, 1.4, 4.0), col=NAVY, w=2.0, h=0.6, ts=0.28); appear_at(ins, f(0.02)); hide_from(ins, f(0.2))
        no = bubble("NO.", (-0.8, 0.5, 3.4), col=RED, w=1.0, h=0.6, ts=0.34); appear_at(no, f(0.15)); hide_from(no, f(0.32))
        ph = photo((1.2, 2.0, 1.52), s=1.0)
        K(ph, "location", f(0.35), (1.2, 2.0, 1.52)); K(ph, "location", f(0.5), (-0.3, 1.7, 1.52))
        mouth_go(Hh["mouth"], f(0.62), f(0.92), rate=4, amt=3)
        fn = bubble("YOUR FUNERAL,\nASSHOLE", (1.8, 1.4, 4.0), col=RED, w=2.4, h=0.8, ts=0.26); appear_at(fn, f(0.65))
        caps3("INSURANCE?", "A CAR ON FIRE\nIN A LAKE", "YOUR FUNERAL,\nASSHOLE", (NAVY if False else WHITE, ORANGE, RED), cuts=(0.3, 0.62))
        cam_key(c, 1, (-1.4, -2.4, 3.4), (0.6, 2.2, 2.6), lens=28); cam_key(c, f(0.38), (-0.6, -0.2, 3.4), (-0.2, 1.8, 1.5), lens=32)
        cam_key(c, f(0.58), (-0.4, 0.2, 3.3), (-0.3, 1.7, 1.5), lens=36); cam_key(c, f(0.6), (-1.4, -2.4, 3.4), (0.8, 2.2, 3.0), lens=28, kind="CONSTANT")
        cam_key(c, N, (-1.0, -1.8, 3.4), (1.0, 2.2, 3.1), lens=30)

    elif name == "ron":
        tarmac()
        cr = car((0, 2.0, 0), 0, color=(0.35, 0.55, 0.85))
        lid = empty("lid", cr, (0, 1.9, 1.15)); box((1.8, 0.9, 0.12), (0.35, 0.55, 0.85), (0, 0.4, 0), lid)
        K(lid, "rotation_euler", f(0.5), (0, 0, 0)); K(lid, "rotation_euler", f(0.56), (R(-80), 0, 0))
        Rn = person("ron", shirt=(0.9, 0.85, 0.3), pants=(0.3, 0.3, 0.3), hat=None, belly=False, mustache=True, hair=(0.25, 0.15, 0.1))
        Rn["root"].location = (0, 3.6, -1.3); face(Rn, 0)
        K(Rn["root"], "location", f(0.5), (0, 3.6, -1.3)); K(Rn["root"], "location", f(0.58), (0, 3.6, 0.1))
        K(Rn["root"], "rotation_euler", f(0.5), (0, 0, 0)); K(Rn["root"], "rotation_euler", f(0.58), (0, 0, R(180)))
        expr(Rn, f(0.58), eyes="wide", mouth="huge"); arms(Rn, f(0.6), l=(170, 30), r=(170, 30))
        q1 = bubble("TOLL PASS?\nNO.", (1.0, 6.0, 3.0), col=NAVY, w=2.0, h=0.8, ts=0.26, rot=180); appear_at(q1, f(0.03)); hide_from(q1, f(0.2))
        q2 = bubble("PREPAID GAS?\nNO.", (-1.0, 6.0, 3.0), col=NAVY, w=2.0, h=0.8, ts=0.26, rot=180); appear_at(q2, f(0.2)); hide_from(q2, f(0.4))
        nm = sign("RON", (-1.4, 4.0, 2.6), size=(1.0, 0.06, 0.5), color=WHITE, tcol=RED, tsize=0.32, rot=(0, 0, R(180))); appear_at(nm, f(0.6))
        sc_ = text("AAAAAAAAH!", 0.45, RED, (0.6, 4.2, 2.9), rot=(R(90), 0, R(180)), extrude=0.03); appear_at(sc_, f(0.62))
        caps3("TOLL PASS?\nNO.", "A GUY NAMED RON\nIN THE TRUNK", "HELL NO", (WHITE, YEL, RED), cuts=(0.4, 0.75))
        cam_key(c, 1, (0.8, 11.0, 3.0), (0, 2.0, 1.6), lens=26); cam_key(c, f(0.48), (1.0, 10.0, 3.0), (0, 2.6, 1.6), lens=28)
        cam_key(c, N, (1.4, 8.4, 3.0), (0, 3.6, 2.2), lens=28)

    elif name == "owes":
        terminal()
        Hh = hedgehog((1.4, 2.6, 1.5 + 0.9), 0, s=0.9); brochures((1.4, 2.6, 1.5))
        D = dale((-0.8, 0.9, 0), 0)
        rc = empty("rcpt", None, (1.8, 1.7, 1.5))
        pr = box((0.5, 0.02, 1.0), WHITE, (0, 0, 0.5), rc)
        K(rc, "scale", f(0.3), (1, 1, 0.05)); K(rc, "scale", f(0.8), (1, 1, 1.4))
        expr(D, f(0.5), eyes="wide", mouth="open")
        caps3("NO TO\nEVERYTHING", "HE OWES\n$1,100", "PURE\nHORSESHIT", (WHITE, RED, HEDGE), cuts=(0.35, 0.7))
        cam_key(c, 1, (-1.4, -3.4, 3.0), (0.4, 2.0, 2.6), lens=28); cam_key(c, N, (-0.8, -2.0, 3.0), (0.2, 1.6, 2.8), lens=30)

    elif name == "bigger":
        tarmac()
        mv = minivan((0, 6, 0), 0, col=(0.6, 0.6, 0.65)); appear_at(mv, f(0.12)); hide_from(mv, f(0.32))
        bs = bus((0, 8, 0), 0); appear_at(bs, f(0.32)); hide_from(bs, f(0.5))
        Mx = mixer((0, 9, 0), 0); appear_at(Mx["root"], f(0.5)); hide_from(Mx["root"], f(0.68))
        for fr in range(f(0.5), f(0.68), 2): K(Mx["drum"], "rotation_euler", fr, (0, R(fr * 20), 0), "LINEAR")
        Bl = blimp((0, 14, 5.2), 0, s=1.6); appear_at(Bl["root"], f(0.68))
        K(Bl["root"], "location", f(0.7), (0, 14, 5.2)); K(Bl["root"], "location", N, (0, 14, 5.6))
        rope = cyl(0.04, 4.0, INK, (0, 6.0, 1.6), rot=(R(-35), 0, 0), verts=4); appear_at(rope, f(0.7))
        lbls = [("MINIVAN", 0.12, 0.32), ("SCHOOL BUS", 0.32, 0.5), ("CEMENT MIXER", 0.5, 0.68), ("A GODDAMN\nBLIMP", 0.68, None)]
        caps3("EVERY NO,\nIT GETS BIGGER", "SCHOOL BUS.\nCEMENT MIXER.", "A GODDAMN BLIMP,\nRUNWAY SIX", (WHITE, YEL, RED), cuts=(0.3, 0.66))
        cam_key(c, 1, (-4.0, -10.0, 3.0), (0, 8.0, 2.4), lens=26); cam_key(c, f(0.66), (-5.0, -12.0, 3.6), (0, 9.0, 3.0), lens=24)
        cam_key(c, N, (-7.0, -16.0, 4.6), (0, 12.0, 4.6), lens=20)

    elif name == "line":
        tarmac(bg=(0.7, 0.78, 0.9))
        q = tagger(16, 3, 0, 4.0, dy=-1.3)
        for k, P in enumerate(q): talk(P, f(0.05) + k, f(0.3) + k, rate=6)
        idh = sign("WELCOME TO\nIDAHO", (4.0, -16.0, 2.2), size=(3.2, 0.12, 1.4), color=GREEN, tcol=WHITE, tsize=0.36, rot=(0, 0, R(-20)))
        box((0.2, 0.2, 1.6), BROWN, (4.0, -15.9, 0.8))
        for k, (x, y) in enumerate(((-6, -22), (-9, -26), (-5, -28))):
            h = empty("hut", None, (x, y, 0)); box((3, 3, 2.4), [(0.8, 0.6, 0.4), (0.6, 0.7, 0.8), (0.9, 0.85, 0.6)][k], (0, 0, 1.2), h)
            cone(2.4, 0, 1.4, (0.5, 0.2, 0.15), (0, 0, 3.1), h, verts=4)
        pd = podium((-2.0, -20.0, 0), "MAYOR")
        My = person("mayor", shirt=(0.2, 0.2, 0.25), pants=(0.2, 0.2, 0.25), hat="tophat", belly=True, mustache=False, tie=RED)
        My["root"].location = (-2.0, -19.5, 0); face(My, 160)
        talk(My, f(0.65), f(0.95), rate=4); arms(My, f(0.65), r=(120, 10))
        hb = bubble("I HATE HIS\nFAT GUTS", (-2.6, -21.2, 3.6), col=RED, w=2.2, h=0.8, ts=0.26, rot=-20); appear_at(hb, f(0.7))
        caps3("THE LINE WRAPS\nAROUND", "OUT INTO\nIDAHO", "A MAYOR WHO\nHATES HIS FAT GUTS", (WHITE, (0.4, 0.8, 0.5), RED), cuts=(0.25, 0.55))
        cam_key(c, 1, (6.0, 6.0, 4.0), (0, -2.0, 1.8), lens=24); cam_key(c, f(0.5), (6.0, -10.0, 4.4), (0, -18.0, 1.8), lens=24)
        cam_key(c, N, (2.6, -26.0, 3.0), (-2.0, -20.0, 2.2), lens=26)

    elif name == "gps":
        terminal()
        Hh = hedgehog((1.8, 2.6, 1.5 + 0.9), 0, s=0.9); brochures((1.8, 2.6, 1.5))
        G = goose((-0.3, 2.1, 1.5), 0, s=1.1); headset(G)
        acc = ["GO TO HELL.", "GO TO HELL,\nY'ALL.", "GO TO HELL,\nEH?", "GO TO 'ELL,\nINNIT."]
        for k, a in enumerate(acc):
            t0 = f(0.15 + k * 0.2); honk(G, t0, t0 + 18, rate=4)
            b = bubble(a, (1.1, 1.3, 2.4), col=RED, w=1.8, h=0.7, ts=0.22); appear_at(b, t0)
            if k < 3: hide_from(b, f(0.15 + (k + 1) * 0.2))
        gp = sign("GPS", (-0.3, 1.5, 1.8), size=(0.6, 0.04, 0.25), color=INK, tcol=(0.3, 1.0, 0.4), tsize=0.16)
        caps3("THE GPS", "A GOOSE IN\nA HEADSET", "GO TO HELL", (WHITE, WHITE, RED), cuts=(0.12, 0.4))
        cam_key(c, 1, (-0.2, -3.0, 2.9), (0.3, 2.1, 2.2), lens=30); cam_key(c, N, (0.0, -2.2, 2.8), (0.3, 2.1, 2.2), lens=32)

    elif name == "sign":
        terminal()
        Hh = hedgehog((1.8, 2.6, 1.5 + 0.9), 0, s=0.9); brochures((1.8, 2.6, 1.5))
        D = dale((-0.5, 0.9, 0), 0)
        pen = empty("pen", D["hands"][1], (0, -0.1, -0.1)); cyl(0.03, 0.4, INK, (0, 0, 0), pen, verts=6)
        arms(D, 1, r=(70, -10))
        for k, fr in enumerate(range(1, N, 4)): K(D["arms"][1], "rotation_euler", fr, (R(-70), R(8 if k % 2 else -8), 0))
        stk = empty("stack", None, (-0.2, 1.8, 1.5))
        for k in range(40): box((0.8, 0.6, 0.012), WHITE, (0, 0, k * 0.014), stk, rot=(0, 0, R((k * 37) % 9 - 4)))
        for k in range(3):
            t = text("INITIAL HERE", 0.14, RED, (-0.9 + k * 0.5, 1.4, 2.4 + k * 0.4), extrude=0.01); appear_at(t, f(0.25 + k * 0.08))
        sk = empty("sucker", None, (-0.2, 1.4, 2.9)); box((1.6, 0.02, 2.0), WHITE, (0, 0, 0), sk); text("SUCKER", 0.42, RED, (0, -0.02, 0), sk, extrude=0.01)
        appear_at(sk, f(0.65))
        caps3("JUST TO MAKE\nIT STOP", "FORTY PAGES", "SUCKER, IN\nBIG-ASS LETTERS", (WHITE, GOLD, RED), cuts=(0.2, 0.55))
        cam_key(c, 1, (-1.6, -2.0, 3.2), (-0.2, 1.8, 2.0), lens=28); cam_key(c, N, (-0.6, -1.4, 3.0), (-0.2, 1.4, 2.8), lens=30)

    elif name == "keys":
        tarmac()
        Bl = blimp((0, 10, 5.0), 0, s=1.6)
        D = dale((-1.5, -3.0, 0), 10)
        ky = empty("keys", D["hands"][1], (0, -0.1, -0.12)); box((0.08, 0.02, 0.25), SILVER, (0, 0, 0), ky); cyl(0.1, 0.03, GOLD, (0, 0, 0.15), ky, rot=(R(90), 0, 0), verts=8)
        arms(D, 1, r=(80, 0))
        kt = text("KEYS", 0.4, GOLD, (-0.6, -3.6, 2.8), extrude=0.03); appear_at(kt, f(0.08)); hide_from(kt, f(0.4))
        oc = text("OF COURSE.", 0.6, RED, (0, -2.0, 4.6), extrude=0.04); appear_at(oc, f(0.62))
        expr(D, f(0.5), eyes="closed")
        caps3("HANDS OVER\nTHE KEYS", "IT'S THE BLIMP", "OF COURSE IT'S THE\nFUCKING BLIMP", (WHITE, SILVER, RED), cuts=(0.3, 0.55))
        cam_key(c, 1, (0.2, -7.0, 2.4), (-1.4, -3.0, 2.2), lens=30); cam_key(c, f(0.4), (2.0, -9.0, 2.0), (0, 6.0, 4.6), lens=22)
        cam_key(c, N, (2.4, -10.0, 1.8), (0, 6.0, 5.0), lens=20)

    elif name == "steeple":
        reset((0.65, 0.78, 0.92))
        plane((200, 200), (0.55, 0.68, 0.4))
        for k in range(6): plane((14, 3), (0.7, 0.62, 0.35) if k % 2 else (0.45, 0.6, 0.3), (k * 9 - 25, 30, 0.01))
        ch = empty("church", None, (0, 4, 0))
        box((5, 8, 4), WHITE, (0, 0, 2), ch)
        for d in (-1, 1): box((3.2, 8.2, 0.2), (0.45, 0.2, 0.15), (d * 1.3, 0, 4.9), ch, rot=(0, R(d * 35), 0))
        box((1.6, 1.6, 5.0), WHITE, (0, -3.0, 6.0), ch); cone(1.1, 0, 3.2, (0.45, 0.2, 0.15), (0, -3.0, 10.1), ch, verts=4)
        box((0.12, 0.12, 1.0), GOLD, (0, -3.0, 12.1), ch); box((0.6, 0.12, 0.12), GOLD, (0, -3.0, 12.3), ch)
        Bl = blimp((14.0, -1.0, 12.0), 0, s=1.4)
        K(Bl["root"], "location", 1, (16.0, -1.0, 13.0)); K(Bl["root"], "location", f(0.45), (7.0, -1.0, 12.0))
        for k, fr in enumerate(range(f(0.45), N, 8)):
            K(Bl["root"], "rotation_euler", fr, (R(4 if k % 2 else -4), 0, R(6 if k % 2 else -6)))
        rope = cyl(0.04, 5.2, INK, (2.6, -2.0, 11.7), rot=(0, R(70), 0), verts=4); appear_at(rope, f(0.45))
        Pr = person("preacher", shirt=BLACK, pants=BLACK, hat=None, belly=True, mustache=False, hair=(0.6, 0.6, 0.6))
        box((0.12, 0.05, 0.1), WHITE, (0, -0.3, 0.8), Pr["torso"])
        Pr["root"].location = (-2.0, -6.0, 0); face(Pr, -20)
        arms(Pr, f(0.55), l=(160, 20), r=(160, 20)); expr(Pr, f(0.55), eyes="wide", mouth="huge"); talk(Pr, f(0.6), N, rate=4)
        md = bubble("MAD AS HELL", (-2.8, -6.4, 3.6), col=RED, w=2.2, h=0.6, ts=0.28); appear_at(md, f(0.7))
        d3 = text("3 DAYS", 0.6, WHITE, (4.0, -4.0, 9.0), extrude=0.03); appear_at(d3, f(0.05)); hide_from(d3, f(0.4))
        caps3("TO HIS COUSIN'S\nFOR THREE DAYS", "TIED TO A\nCHURCH STEEPLE", "THE PREACHER'S\nMAD AS HELL", (WHITE, GOLD, RED), cuts=(0.3, 0.62))
        cam_key(c, 1, (4.0, -18.0, 5.0), (6.0, 0.0, 10.0), lens=22); cam_key(c, f(0.5), (2.0, -18.0, 5.0), (1.0, 0.0, 9.0), lens=22)
        cam_key(c, N, (0.0, -14.0, 3.0), (-1.0, -4.0, 3.2), lens=24)

    elif name == "inspect":
        tarmac()
        Bl = blimp((0, 6, 4.0), 0, s=1.3)
        Hh = hedgehog((3.5, -6.0, 0), 0, s=0.9)
        cb = empty("clip", Hh["arms"][0], (0, -0.12, -0.5)); box((0.3, 0.03, 0.4), (0.6, 0.45, 0.25), (0, 0, 0), cb); box((0.26, 0.035, 0.3), WHITE, (0, -0.01, -0.02), cb)
        fl = empty("flash", Hh["arms"][1], (0, -0.12, -0.5)); cyl(0.05, 0.25, INK, (0, -0.1, 0), fl, rot=(R(90), 0, 0), verts=6)
        bm = cone(0.06, 0.5, 2.0, (1.0, 1.0, 0.7), (0, -1.2, 0), fl, rot=(R(90), 0, 0), verts=8)
        K(Hh["arms"][1], "rotation_euler", 1, (R(-70), 0, 0)); K(Hh["arms"][0], "rotation_euler", 1, (R(-50), 0, 0))
        path = [(-7.0, 3.0), (-7.5, 9.0), (0.0, 10.0), (7.5, 9.0), (7.0, 3.0), (0.0, 2.5)]
        for k, (x, y) in enumerate(path):
            fr = f(k / (len(path) - 1) * 0.95)
            K(Hh["root"], "location", fr, (x, y, 0), "LINEAR")
        for k, fr in enumerate(range(1, N, 6)): K(Hh["body"], "location", fr, (0, 0, 0.06 if k % 2 else 0))
        hm = text("hmm hmm hmmm", 0.35, WHITE, (3.5, -6.5, 2.6), extrude=0.02); appear_at(hm, f(0.55))
        sl = text("REAL SLOW", 0.5, GOLD, (-1.0, -6.0, 4.6), extrude=0.03); appear_at(sl, f(0.35)); hide_from(sl, f(0.6))
        caps3("BACK AT\nTHE COUNTER", "A CLIPBOARD AND A\nTINY FLASHLIGHT", "HUMMING LIKE\nA JACKASS", (WHITE, GOLD, HEDGE), cuts=(0.2, 0.6))
        cam_key(c, 1, (8.0, -14.0, 4.0), (1.0, 2.0, 2.4), lens=24); cam_key(c, N, (-8.0, -14.0, 4.0), (-1.0, 2.0, 2.4), lens=24)

    elif name == "raccoons":
        tarmac()
        Bl = blimp((0, 6, 4.0), 0, s=1.3)
        Hh = hedgehog((1.8, 3.2, 0), 20, s=0.9)
        sc_ = text("SCRATCH", 0.35, RED, (0.0, 4.0, 3.6), extrude=0.02); appear_at(sc_, f(0.05)); hide_from(sc_, f(0.25))
        dn = text("DENT", 0.4, RED, (0.0, 4.0, 3.6), extrude=0.02); appear_at(dn, f(0.25)); hide_from(dn, f(0.42))
        racs = []
        for k, (x, y, s_) in enumerate(((-0.25, 0.0, 0.45), (0.0, 0.0, 0.5), (0.25, 0.0, 0.35), (-0.15, 0.4, 0.3), (0.2, 0.5, 0.3))):
            r_ = raccoon(Bl["gon"], (x * 2.5, -0.3 - y * 0.2, 0.33), s=s_ * 1.3); appear_at(r_, f(0.45) + k * 3); racs.append(r_)
        b = bubble("WE WERE\nHERE FIRST", (-1.6, 4.6, 3.3), col=INK, w=2.0, h=0.7, ts=0.22); appear_at(b, f(0.62))
        caps3("A SCRATCH.\nA DENT.", "RACCOONS IN\nTHE GONDOLA", "THE FURRY\nSQUATTERS", (WHITE, (0.7, 0.7, 0.7), RED), cuts=(0.42, 0.7))
        cam_key(c, 1, (2.4, -1.0, 2.4), (0.6, 5.0, 2.4), lens=28); cam_key(c, f(0.42), (0.0, 0.6, 3.2), (-0.6, 5.6, 2.2), lens=30)
        cam_key(c, N, (-0.2, 1.2, 3.2), (-0.6, 5.6, 2.2), lens=32)

    elif name == "fees":
        terminal()
        Hh = hedgehog((1.4, 2.6, 1.5 + 0.9), 0, s=0.9); brochures((1.4, 2.6, 1.5))
        fees = ["DAMAGE FEE", "CLEANING FEE", "RACCOON FEE", "BECAUSE-I-CAN\nFEE"]
        for k, fe in enumerate(fees):
            t = text(fe, 0.34 if k < 3 else 0.38, RED if k == 3 else INK, (-1.4, 1.2, 4.2 - k * 0.5), extrude=0.02)
            appear_at(t, f(0.05 + k * 0.17))
        bg_ = box((3.2, 0.05, 2.6), WHITE, (-1.4, 1.26, 3.4)); appear_at(bg_, f(0.04))
        sp = sparks(f(0.6), f(0.9), (-1.4, 1.0, 2.6), n=20, seed=3, color=GOLD)
        bt = text("BEAUTIFUL", 0.45, GOLD, (1.6, 1.4, 4.4), extrude=0.03); appear_at(bt, f(0.72))
        caps3("DAMAGE FEE", "RACCOON FEE", "HONESTLY FUCKING\nBEAUTIFUL", (WHITE, (0.7, 0.7, 0.7), GOLD), cuts=(0.3, 0.62))
        cam_key(c, 1, (-0.6, -3.6, 3.4), (-0.4, 2.0, 3.4), lens=28); cam_key(c, N, (-0.4, -2.6, 3.4), (-0.4, 2.0, 3.4), lens=30)

    elif name == "wink":
        terminal()
        Hh = hedgehog((1.4, 2.6, 1.5 + 0.9), 0, s=0.9); brochures((1.4, 2.6, 1.5))
        D = dale((-0.8, 0.9, 0), 0)
        talk(D, f(0.03), f(0.3), rate=4)
        ig = bubble("I GOT THE\nINSURANCE,\nDIDN'T I?", (-0.8, 0.5, 3.6), col=NAVY, w=2.2, h=1.0, ts=0.24); appear_at(ig, f(0.05)); hide_from(ig, f(0.4))
        ph = photo((1.2, 2.0, 1.52), s=1.0)
        K(ph, "location", f(0.4), (1.2, 2.0, 1.52)); K(ph, "location", f(0.6), (-0.3, 1.7, 1.52))
        wink(Hh, f(0.78))
        wk = text("*WINK*", 0.4, GOLD, (2.2, 1.6, 3.8), extrude=0.03); appear_at(wk, f(0.78))
        caps3("I GOT THE\nINSURANCE?", "THE PHOTO\nSLIDES BACK", "AND HE WINKS", (WHITE, ORANGE, GOLD), cuts=(0.35, 0.72))
        cam_key(c, 1, (-1.4, -2.4, 3.4), (0.4, 2.2, 2.8), lens=28); cam_key(c, f(0.7), (0.8, -0.4, 3.2), (1.4, 2.6, 3.2), lens=34)
        cam_key(c, N, (1.0, 0.0, 3.3), (1.4, 2.6, 3.3), lens=38)

    elif name == "pays":
        terminal(sky_window=False)
        wl = empty("mwall", None, (0, 6.75, 3.4))
        rnd = random.Random(8)
        for k in range(24):
            x = -5.0 + (k % 8) * 1.4; z = (k // 8) * 0.9
            box((0.5, 0.06, 0.16), rnd.choice([BROWN, (0.2, 0.15, 0.1), (0.6, 0.6, 0.6), (0.85, 0.6, 0.3)]), (x, -0.1, z), wl)
            box((0.7, 0.04, 0.45), GOLD, (x, 0.0, z), wl); box((0.6, 0.05, 0.36), (0.25, 0.1, 0.1), (x, -0.03, z), wl)
        dm = box((0.5, 0.1, 0.16), BROWN, (-0.6, 6.6, 5.2)); appear_at(dm, f(0.82))
        D = dale((-0.8, 0.9, 0), 0, mustache=False, boots=False)
        Hh = hedgehog((1.4, 2.6, 1.5 + 0.9), 0, s=0.9); brochures((1.4, 2.6, 1.5))
        tt = text("$22,000", 0.8, RED, (0, 1.2, 4.0), extrude=0.04); appear_at(tt, f(0.03)); hide_from(tt, f(0.3))
        tr = text("HIS TRUCK", 0.35, WHITE, (-2.4, 1.0, 3.2), extrude=0.03); appear_at(tr, f(0.3)); hide_from(tr, f(0.5))
        bt = text("HIS BOOTS", 0.35, WHITE, (-2.4, 1.0, 3.2), extrude=0.03); appear_at(bt, f(0.45)); hide_from(bt, f(0.6))
        ms = text("HIS MUSTACHE", 0.35, WHITE, (-2.4, 1.0, 3.2), extrude=0.03); appear_at(ms, f(0.6))
        caps3("$22,000", "TRUCK, BOOTS\nAND MUSTACHE", "THE SMUG\nBASTARD", (RED, WHITE, HEDGE), cuts=(0.25, 0.6))
        cam_key(c, 1, (-1.6, -2.6, 3.0), (-0.6, 1.6, 2.4), lens=28); cam_key(c, f(0.7), (-1.0, -3.0, 3.6), (-0.6, 5.0, 4.2), lens=26)
        cam_key(c, N, (-0.8, 0.0, 4.6), (-0.6, 6.6, 5.0), lens=30)

    elif name == "spring":
        tarmac(bg=(0.7, 0.85, 0.95))
        for k in range(10):
            fl_ = ball((0.25, 0.25, 0.25), [(0.95, 0.5, 0.6), YEL, WHITE][k % 3], (-8 + k * 1.6, -6 + (k % 3), 0.15))
        pl = empty("plane", None, (8.0, 4.0, 0))
        ball((2.4, 14, 2.4), WHITE, (0, 0, 2.6), pl, sub=2); box((14, 2.4, 0.25), WHITE, (0, 0.5, 2.2), pl)
        box((0.2, 2.0, 2.2), BLUE, (0, 6.4, 4.0), pl)
        st = empty("stairs", None, (6.2, 0.0, 0))
        for k in range(6): box((1.2, 0.4, 0.2), GRAY, (0, -k * 0.4, 2.0 - k * 0.35), st)
        st.rotation_euler = (0, 0, R(0))
        D = dale((6.2, 0.4, 2.0), 0)
        newm = [o for o in D["neck"].children if abs(o.location[2] - 0.2) < 0.01 and abs(o.location[1] + 0.42) < 0.01]
        for o in newm: o.color = (1, 1, 1, 1)
        K(D["root"], "location", f(0.3), (6.2, 0.4, 2.0)); K(D["root"], "location", f(0.7), (6.2, -2.0, 0.0))
        tg = sign("NEW!", (5.4, -0.2, 4.4), size=(0.9, 0.05, 0.4), color=YEL, tcol=RED, tsize=0.26); appear_at(tg, f(0.35))
        expr(D, f(0.75), eyes="wide"); D_ = None
        gt = text("*GURGLE*", 0.35, (0.5, 0.75, 0.4), (7.2, -2.6, 1.6), extrude=0.02); appear_at(gt, f(0.88))
        sp = text("SPOKANE", 0.8, WHITE, (-2.0, 6.0, 5.0), extrude=0.04); appear_at(sp, f(0.05)); hide_from(sp, f(0.35))
        caps3("NEXT SPRING", "A BRAND-NEW\nMUSTACHE", "A REAL BAD\nFEELING", ((0.95, 0.6, 0.7), BROWN if False else GOLD, RED), cuts=(0.25, 0.6))
        cam_key(c, 1, (0.0, -14.0, 6.0), (6.0, 2.0, 3.0), lens=22); cam_key(c, f(0.6), (4.0, -7.0, 3.0), (6.2, 0.0, 2.6), lens=28)
        cam_key(c, N, (5.6, -5.4, 2.4), (6.2, -2.0, 2.2), lens=32)

    finalize_caps()
    bpy.context.scene.frame_set(1)
    return N


if __name__ == "__main__":
    import bpy
    k = int(sys.argv[1]); N = int(sys.argv[2]); out = sys.argv[3]
    build(SHOTS[k][1], N)
    from kit import render_frames
    render_frames(out, N)
