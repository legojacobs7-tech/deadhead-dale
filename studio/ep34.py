"""Episode 34: Late Checkout."""
import sys, random, math
sys.path.insert(0, "/home/claude/deadhead-dale/studio")

S = ["It's ten fifty-eight at a motel in Reno, checkout's at eleven, and Dale is not getting his ass out of this bed.",
     "Somebody knocks. Housekeeping. Dale yells, five more minutes, which is a goddamn lie and they both know it.",
     "The Do Not Disturb sign turns around on the doorknob and says, buddy, I'm a piece of cardboard, I can only do so much.",
     "Knock two. It's a badger in a tiny apron who's cleaned forty rooms today, and she does not have time for this shit.",
     "Dale shoves the dresser in front of the door. The dresser says, oh, now you need me, after you put your nasty-ass boots on me all night.",
     "The front desk calls: the bill goes up a dollar a minute, you freeloading dingus.",
     "By noon, every housekeeper in Nevada is in the parking lot, carts lined up like tanks, and they are not fucking around.",
     "They build a catapult and fire ten thousand tiny shampoo bottles at room one-fourteen.",
     "Dale fights back with the coffee maker, but it only shoots brown water about four inches, the useless plastic shit.",
     "The siege lasts three days. Dale lives on the complimentary mint. It's the worst damn mint in America.",
     "On day three, the ice bucket waves a white washcloth and walks out on him, the spineless little shit bucket.",
     "Dale finally opens the door. The badger walks in, slow, and grabs the corner of his blanket.",
     "She rips it off in one move, like a magician with a tablecloth, and there's Dale in his boxers in front of all of Nevada.",
     "The housekeepers lower their carts. Somebody plays taps on a kazoo. Hell of a moment.",
     "The bill is eleven hundred dollars, plus forty for the mint, the money-grubbing shitheads.",
     "Dale works it off cleaning rooms with the badger for a week, scrubbing shit he will never talk about.",
     "On his last morning, he face-plants into the bed in room one-fourteen, and the clock says ten fifty-eight."]

SHOTS = [(i, n) for i, n in enumerate(["motel", "knock", "dnd", "badger", "dresser", "desk", "carts", "catapult", "coffee",
                                       "mint", "bucket", "opens", "rip", "taps", "bill", "cleaning", "faceplant"])]

SFX = {"motel": [(0.05, "snore", 0.4), (0.7, "beep", 0.3)],
       "knock": [(0.04, "knock", 0.7), (0.85, "rimshot", 0.35)],
       "dnd": [(0.12, "squeak", 0.5), (0.25, "whoosh", 0.3)],
       "badger": [(0.03, "knock", 0.6), (0.35, "cartroll", 0.4)],
       "dresser": [(0.04, "dresserdrag", 0.7), (0.32, "thud", 0.6)],
       "desk": [(0.02, "ring", 0.5), (0.55, "cha", 0.5)],
       "carts": [(0.03, "cartroll", 0.7), (0.8, "horn", 0.4)],
       "catapult": [(0.05, "catapult", 0.7), (0.4, "bottlerain", 0.7)],
       "coffee": [(0.12, "gurgle", 0.6), (0.5, "splat", 0.4), (0.82, "slide", 0.4)],
       "mint": [(0.38, "mintcrunch", 0.7), (0.85, "trombone", 0.3)],
       "bucket": [(0.2, "steps", 0.4), (0.82, "slam", 0.6)],
       "opens": [(0.15, "exitdoor", 0.4), (0.4, "steps", 0.5)],
       "rip": [(0.08, "blanketrip", 0.9), (0.15, "whoosh", 0.4), (0.55, "gasp", 0.6), (0.7, "camera", 0.5)],
       "taps": [(0.1, "thud", 0.3), (0.28, "kazoo", 0.7)],
       "bill": [(0.08, "cha", 0.6), (0.45, "cha", 0.4), (0.85, "buzz", 0.4)],
       "cleaning": [(0.08, "squeak", 0.4), (0.35, "squeak", 0.4), (0.75, "sob", 0.5)],
       "faceplant": [(0.25, "thud", 0.7), (0.75, "ding", 0.3)]}

SKY = (0.55, 0.75, 0.95); NIGHTW = (0.12, 0.12, 0.18); CARPET = (0.35, 0.3, 0.2); WALLC = (0.85, 0.78, 0.6); WOOD = (0.5, 0.32, 0.18)
DOORC = (0.55, 0.25, 0.15); SALMON = (0.92, 0.6, 0.5); TEAL = (0.2, 0.6, 0.6); GOLD = (0.95, 0.75, 0.15); RED = (0.85, 0.12, 0.1)
BADG = (0.45, 0.45, 0.47); MAID = (0.45, 0.65, 0.85); PINK = (1.0, 0.6, 0.75); COFFEE = (0.3, 0.17, 0.07); LIME = (0.5, 1.0, 0.3)
BOXERS = (0.25, 0.45, 0.9); SILVER = (0.78, 0.8, 0.82); ASPH = (0.28, 0.28, 0.3); SAND = (0.85, 0.72, 0.5); NEON = (1.0, 0.3, 0.6)


def build(name, N):
    import bpy
    from kit import (reset, person, cam_key, arms, walk, expr, talk, face, appear_at, hide_from, K, box, ball,
                     cyl, cone, plane, text, empty, R, WHITE, BLACK, SKIN, BOOT, BROWN, MOUTH, sign, confetti, sparks, PLAID, JEANS)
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

    def face_on(parent, z, y, w=0.25, ew=0.16, mw=0.3, col=WHITE):
        for x in (-w, w):
            box((ew, 0.04, ew), col, (x, y, z), parent); box((ew * 0.45, 0.05, ew * 0.5), BLACK, (x, y - 0.02, z - 0.01), parent)
        mo = box((mw, 0.04, 0.06), MOUTH, (0, y, z - 0.3), parent); mo["_s"] = (mw, 0.04, 0.06)
        return mo

    # ---------------------------------------------------------------- characters / props
    def dale(loc=(0, 0, 0), rot=0, apron=None):
        D = person("dale", shirt=WHITE, pants=SKIN, hat="dale", apron=apron)
        bx = box((0.97, 0.68, 0.42), BOXERS, (0, 0, -0.15), D["hips"])
        for x, z in ((-0.25, -0.05), (0.2, -0.22), (0.05, 0.0), (-0.1, -0.28)):
            box((0.1, 0.05, 0.1), RED, (x, -0.35, z), D["hips"])
        for lp in D["legs"]: box((0.36, 0.48, 0.2), SKIN, (0, -0.06, -0.84), lp)
        D["root"].location = loc; face(D, rot)
        return D

    def lie(D, loc, f0=None):
        D["root"].location = loc; D["root"].rotation_euler = (R(-90), 0, 0)
        if f0: K(D["root"], "location", f0, loc); K(D["root"], "rotation_euler", f0, (R(-90), 0, 0))

    def maid(loc=(0, 0, 0), rot=0, seed=0):
        rnd = random.Random(seed)
        hair = rnd.choice([(0.15, 0.1, 0.05), (0.6, 0.4, 0.15), (0.05, 0.05, 0.05), (0.75, 0.7, 0.65), (0.5, 0.15, 0.1)])
        skin = rnd.choice([SKIN, (0.75, 0.5, 0.35), (0.55, 0.36, 0.22), (0.95, 0.75, 0.6)])
        P = person("maid", shirt=MAID, pants=(0.15, 0.15, 0.22), skin=skin, hat=None, belly=False, mustache=False, apron=WHITE, hair=hair)
        P["root"].location = loc; face(P, rot)
        return P

    def badger(loc=(0, 0, 0), rot=0, s=1.0):
        g = empty("badger", None, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s, s, s)
        for x in (-0.22, 0.22): box((0.22, 0.3, 0.45), BLACK, (x, 0, 0.22), g)
        body = empty("bbody", g, (0, 0, 0))
        ball((0.95, 0.75, 1.15), BADG, (0, 0, 0.95), body)
        box((0.62, 0.05, 0.75), WHITE, (0, -0.39, 0.85), body); box((0.5, 0.05, 0.12), PINK, (0, -0.42, 1.05), body)
        box((0.25, 0.04, 0.2), PINK, (0, -0.42, 0.68), body)
        arms_ = []
        for x in (-0.48, 0.48):
            a = empty("barm", body, (x, 0, 1.2)); box((0.18, 0.18, 0.55), BADG, (0, 0, -0.25), a); box((0.2, 0.2, 0.14), BLACK, (0, 0, -0.55), a); arms_.append(a)
        head = empty("bhead", body, (0, -0.05, 1.65))
        ball((0.65, 0.65, 0.55), BADG, (0, 0, 0), head)
        box((0.18, 0.3, 0.6), WHITE, (0, -0.15, 0.1), head, rot=(R(-30), 0, 0))
        for x in (-0.2, 0.2):
            box((0.16, 0.06, 0.3), BLACK, (x, -0.3, 0.02), head)
            box((0.08, 0.04, 0.08), WHITE, (x, -0.34, 0.05), head)
            ball((0.15, 0.1, 0.15), BADG, (x * 1.4, 0, 0.28), head)
        cone(0.14, 0.04, 0.3, WHITE, (0, -0.42, -0.1), head, rot=(R(90), 0, 0), verts=6)
        ball((0.1, 0.08, 0.08), BLACK, (0, -0.57, -0.1), head)
        mo = box((0.18, 0.04, 0.04), MOUTH, (0, -0.33, -0.22), head); mo["_s"] = (0.18, 0.04, 0.04)
        return dict(root=g, head=head, mouth=mo, arms=arms_, body=body)

    def cart(loc=(0, 0, 0), rot=0, parent=None):
        g = empty("cart", parent, loc); g.rotation_euler = (0, 0, R(rot))
        box((1.7, 0.8, 1.1), (0.25, 0.25, 0.28), (0, 0, 0.75), g)
        for z in (0.55, 1.0):
            for k in range(3): box((0.4, 0.5, 0.15), WHITE, (-0.5 + k * 0.5, -0.1, z + 0.1), g)
        for k in range(4): cyl(0.06, 0.2, (PINK, TEAL, GOLD, WHITE)[k], (-0.6 + k * 0.35, 0, 1.42), g, verts=6)
        ball((0.5, 0.6, 0.7), BLACK, (1.05, 0, 0.85), g)
        box((0.08, 0.8, 0.08), SILVER, (-0.95, 0, 1.25), g)
        for x in (-0.65, 0.65):
            for y in (-0.3, 0.3): cyl(0.12, 0.08, BLACK, (x, y, 0.12), g, rot=(0, R(90), 0), verts=8)
        return g

    def clock_obj(loc, s=1.0, time="10:58"):
        g = empty("clock", None, loc); g.scale = (s, s, s)
        box((0.9, 0.45, 0.5), (0.15, 0.15, 0.15), (0, 0, 0.25), g)
        box((0.75, 0.05, 0.35), BLACK, (0, -0.23, 0.27), g)
        t = text(time, 0.27, (1, 0.15, 0.1), (0, -0.27, 0.26), g, extrude=0.01)
        return dict(root=g, text=t)

    def room(door_open=False, bg=(0.25, 0.22, 0.2)):
        reset(bg)
        plane((40, 40), CARPET, (0, 0, 0))
        rnd = random.Random(1)
        for i in range(40): box((0.5, 0.5, 0.01), (0.42, 0.34, 0.2), (rnd.uniform(-8, 8), rnd.uniform(-4, 6), 0.006))
        box((4.7, 0.3, 8), WALLC, (-7.65, 6.15, 4)); box((13.7, 0.3, 8), WALLC, (3.15, 6.15, 4)); box((1.6, 0.3, 4.8), WALLC, (-4.5, 6.15, 5.6))
        box((0.3, 20, 8), WALLC, (-7.2, 0, 4)); box((0.3, 20, 8), WALLC, (7.2, 0, 4))
        for x in range(-9, 10):
            if x in (-5, -4): continue
            box((0.08, 0.05, 8), (0.78, 0.7, 0.52), (x * 1.0, 5.98, 4))
        # door (hinge at x=-5.3)
        dh = empty("door", None, (-5.3, 5.98, 0))
        box((1.6, 0.15, 3.2), DOORC, (0.8, 0, 1.6), dh); ball((0.16, 0.16, 0.16), GOLD, (1.35, -0.12, 1.5), dh)
        text("114", 0.3, GOLD, (0.8, -0.09, 2.6), dh)
        chain = box((0.5, 0.05, 0.04), SILVER, (1.3, -0.1, 2.1), dh)
        box((8.0, 0.1, 8.0), (1.0, 0.95, 0.8), (-4.5, 12.0, 3.0)); plane((12, 8), SAND, (-4.5, 9.0, 0.003))  # daylight behind door
        if door_open: dh.rotation_euler = (0, 0, R(-100))
        # bed
        BX, BY = 1.5, 2.4
        bed = empty("bed", None, (BX, BY, 0))
        box((3.0, 4.6, 0.6), WOOD, (0, 0, 0.3), bed); box((3.2, 0.3, 2.0), WOOD, (0, 2.35, 1.0), bed)
        box((2.9, 4.4, 0.4), WHITE, (0, 0, 0.8), bed); box((1.6, 0.8, 0.3), WHITE, (0, 1.6, 1.1), bed)
        # motel art: boat
        art = empty("art", None, (BX, 5.95, 4.4))
        box((2.6, 0.08, 1.6), GOLD, (0, 0, 0), art); box((2.3, 0.1, 1.3), (0.4, 0.6, 0.85), (0, -0.02, 0), art)
        box((1.0, 0.12, 0.25), WOOD, (0, -0.05, -0.3), art); box((0.06, 0.12, 0.7), WHITE, (0, -0.05, 0.05), art)
        # nightstand + clock + phone + lamp
        box((1.2, 1.0, 1.1), WOOD, (4.0, 4.4, 0.55))
        clk = clock_obj((3.75, 4.3, 1.1), s=0.8)
        ph = empty("phone", None, (4.35, 4.3, 1.1)); box((0.5, 0.45, 0.2), RED, (0, 0, 0.1), ph)
        hs = box((0.55, 0.15, 0.12), RED, (0, 0, 0.26), ph)
        cyl(0.07, 0.6, GOLD, (4.0, 4.7, 1.4)); cone(0.4, 0.25, 0.5, (0.95, 0.9, 0.7), (4.0, 4.7, 1.9))
        # dresser + tv
        dr = dresser((-2.4, 5.4, 0))
        return dict(door=dh, bed=bed, BX=BX, BY=BY, clock=clk, phone=ph, handset=hs, dresser=dr)

    def dresser(loc, faceit=False):
        g = empty("dresser", None, loc)
        box((2.2, 0.9, 1.5), WOOD, (0, 0, 0.75), g)
        for z in (0.4, 0.85, 1.3):
            box((2.0, 0.05, 0.35), (0.6, 0.4, 0.22), (0, -0.46, z), g)
            for x in (-0.5, 0.5): ball((0.1, 0.08, 0.1), GOLD, (x, -0.5, z), g)
        for x, y in ((-0.5, 0.1), (0.3, -0.1)): box((0.32, 0.5, 0.03), (0.3, 0.18, 0.08), (x, y, 1.51), g)
        tv = empty("tv", g, (0.4, 0.1, 1.5)); box((1.1, 0.6, 0.8), (0.2, 0.2, 0.22), (0, 0, 0.4), tv); box((0.9, 0.05, 0.6), (0.3, 0.5, 0.4), (0, -0.3, 0.42), tv)
        out = dict(root=g)
        if faceit:
            for x in (-0.35, 0.35):
                box((0.28, 0.04, 0.22), WHITE, (x, -0.49, 1.08), g); box((0.12, 0.05, 0.12), BLACK, (x, -0.52, 1.06), g)
                box((0.3, 0.04, 0.06), BLACK, (x, -0.5, 1.26), g, rot=(0, R(-15 if x < 0 else 15), 0))
            mo = box((0.6, 0.05, 0.08), MOUTH, (0, -0.5, 0.62), g); mo["_s"] = (0.6, 0.05, 0.08); out["mouth"] = mo
        return out

    def blanket(BX, BY):
        g = empty("blanket", None, (BX, BY - 1.1, 1.72))
        box((3.1, 3.0, 0.25), (0.65, 0.2, 0.25), (0, 0, 0), g)
        for k in range(4): box((3.12, 0.2, 0.26), (0.95, 0.75, 0.3), (0, -1.2 + k * 0.75, 0), g)
        return g

    def exterior(bg=SKY):
        reset(bg)
        plane((160, 160), SAND, (0, 0, 0))
        plane((50, 22), ASPH, (0, -4, 0.01))
        for x in range(-20, 21, 4): box((0.15, 5, 0.01), WHITE, (x, 1.5, 0.02))
        box((34, 2.5, 4.6), SALMON, (0, 7.3, 2.3)); box((35, 4.2, 0.4), TEAL, (0, 6.6, 4.7))
        box((34, 0.6, 0.25), (0.8, 0.8, 0.78), (0, 5.9, 0.12))
        doors = {}
        for k, x in enumerate((-12, -8, -4, 0, 4, 8, 12)):
            num = 111 + k
            box((1.5, 0.12, 2.7), DOORC, (x, 6.02, 1.35)); text(str(num), 0.3, GOLD, (x, 5.94, 2.3))
            box((1.6, 0.12, 1.2), (0.3, 0.45, 0.6), (x + 1.9, 6.02, 2.0))
            doors[num] = x
        for x in (-16, -10, 10, 16): cyl(0.12, 4.5, WHITE, (x, 5.5, 2.25), verts=6)
        pole = empty("sign", None, (-15, 2, 0)); cyl(0.25, 9, SILVER, (0, 0, 4.5), pole, verts=8)
        box((4.4, 0.4, 2.0), RED, (0, 0, 8.6), pole); text("MOTEL", 1.0, WHITE, (0, -0.25, 8.6), pole)
        box((3.2, 0.3, 0.8), NEON, (0, 0, 7.0), pole); text("VACANCY", 0.45, WHITE, (0, -0.2, 7.0), pole)
        rnd = random.Random(5)
        for i in range(8): cone(rnd.uniform(8, 14), 0, rnd.uniform(5, 9), (0.65, 0.55, 0.5), (rnd.uniform(-50, 50), 60, 0), verts=5)
        return doors

    def walk_bob(o, f0, f1, a, b, rate=6, h=0.08):
        K(o, "location", f0, a, "LINEAR"); K(o, "location", f1, b, "LINEAR")
        for fr in range(f0, f1, rate):
            t = (fr - f0) / max(1, f1 - f0); p = [a[i] + (b[i] - a[i]) * t for i in range(3)]
            K(o, "location", fr, (p[0], p[1], p[2] + (h if (fr // rate) % 2 else 0)), "LINEAR")

    # ---------------------------------------------------------------- shots
    if name == "motel":
        Rm = room()
        BX, BY = Rm["BX"], Rm["BY"]
        D = dale(); lie(D, (BX, BY - 1.0, 1.25)); expr(D, 1, eyes="closed")
        blanket(BX, BY)
        for fr in range(1, N, 20): K(D["neck"], "rotation_euler", fr, (0, R(8 if (fr // 20) % 2 else -8), 0))
        caps3("10:58 AM", "CHECKOUT\nAT 11", "NOT GETTING\nHIS ASS UP", (RED, WHITE, GOLD), cuts=(0.3, 0.6))
        cam_key(c, 1, (3.75, 2.3, 1.7), (3.75, 4.3, 1.35), lens=30)
        cam_key(c, f(0.3), (3.3, 1.2, 2.4), (3.0, 4.0, 1.4), lens=26)
        cam_key(c, N, (2.2, -3.5, 5.5), (1.2, 2.6, 1.2), lens=22)

    elif name == "knock":
        Rm = room()
        BX, BY = Rm["BX"], Rm["BY"]
        D = dale(); lie(D, (BX, BY - 1.0, 1.25)); expr(D, 1, eyes="closed")
        blanket(BX, BY)
        for fr in range(f(0.04), f(0.2), 3): K(Rm["door"], "location", fr, (-5.3 + (0.04 if (fr // 3) % 2 else 0), 5.98, 0))
        kn = text("KNOCK\nKNOCK", 0.6, WHITE, (-4.5, 5.6, 4.0), extrude=0.05); appear_at(kn, f(0.05)); hide_from(kn, f(0.3))
        expr(D, f(0.3), eyes="normal"); talk(D, f(0.32), f(0.55))
        caps3("HOUSEKEEPING", "\"FIVE MORE\nMINUTES\"", "A GODDAMN\nLIE", (MAID, WHITE, RED), cuts=(0.28, 0.6))
        cam_key(c, 1, (-0.5, -2.6, 3.4), (-1.5, 3.6, 1.4), lens=20); cam_key(c, N, (0.0, -2.0, 3.4), (-1.0, 3.6, 1.4), lens=21)

    elif name == "dnd":
        exterior()
        D_ = empty("dnd", None, (0.55, 5.82, 1.5))
        cyl(0.05, 0.4, SILVER, (0, 0, 0.35), D_, verts=6)
        card = empty("card", D_, (0, 0, -0.35))
        box((0.9, 0.04, 1.4), (1.0, 0.95, 0.75), (0, 0, 0), card)
        text("DO NOT", 0.2, RED, (0, -0.03, 0.25), card); text("DISTURB", 0.2, RED, (0, -0.03, -0.05), card)
        for x in (-0.2, 0.2):
            box((0.16, 0.04, 0.16), WHITE, (x, 0.03, 0.25), card); box((0.07, 0.05, 0.08), BLACK, (x, 0.05, 0.24), card)
        mo = box((0.3, 0.04, 0.06), MOUTH, (0, 0.03, -0.2), card); mo["_s"] = (0.3, 0.04, 0.06)
        K(card, "rotation_euler", f(0.08), (0, 0, 0)); K(card, "rotation_euler", f(0.2), (0, 0, R(180)))
        mouth_go(mo, f(0.25), f(0.95))
        ball((0.2, 0.2, 0.2), GOLD, (0.55, 5.9, 1.3))
        caps3("*TURNS AROUND*", "\"I'M A PIECE\nOF CARDBOARD\"", "\"I CAN ONLY\nDO SO MUCH\"", (WHITE, (1, 0.95, 0.75), WHITE), cuts=(0.22, 0.6))
        cam_key(c, 1, (0.6, 2.8, 1.3), (0.55, 5.8, 1.15), lens=34); cam_key(c, N, (0.6, 3.2, 1.25), (0.55, 5.8, 1.15), lens=34)

    elif name == "badger":
        exterior()
        Bd = badger((-0.9, 5.0, 0), 0)
        cart((-3.0, 5.0, 0), 0)
        for fr in range(f(0.02), f(0.15), 4):
            K(Bd["arms"][1], "rotation_euler", fr, (R(-70 if (fr // 4) % 2 else -100), 0, 0))
        K(Bd["arms"][1], "rotation_euler", f(0.18), (0, 0, 0))
        n40 = text("ROOM #41\nTODAY", 0.45, GOLD, (-2.6, 4.9, 3.3), extrude=0.05); appear_at(n40, f(0.4))
        K(Bd["head"], "rotation_euler", f(0.55), (0, 0, 0)); K(Bd["head"], "rotation_euler", f(0.62), (0, 0, R(-25)))
        mouth_go(Bd["mouth"], f(0.65), f(0.9))
        caps3("KNOCK TWO", "A BADGER IN\nA TINY APRON", "NO TIME FOR\nTHIS SHIT", (WHITE, PINK, RED), cuts=(0.2, 0.55))
        cam_key(c, 1, (-1.4, 0.6, 2.0), (-1.2, 5.2, 1.5), lens=26); cam_key(c, N, (-1.1, 1.6, 1.9), (-0.9, 5.2, 1.6), lens=28)

    elif name == "dresser":
        Rm = room()
        Rm["dresser"]["root"].hide_render = True
        for ch in Rm["dresser"]["root"].children_recursive: ch.hide_render = True
        Dr = dresser((0.5, 4.2, 0), faceit=True)
        D = dale((2.0, 4.0, 0), -90)
        K(Dr["root"], "location", f(0.04), (0.5, 4.2, 0)); K(Dr["root"], "location", f(0.3), (-4.5, 5.0, 0))
        walk(D, f(0.04), f(0.3), (2.0, 4.0, 0), (-3.0, 4.8, 0), step=5)
        arms(D, f(0.31), l=(90, 0), r=(90, 0))
        K(D["root"], "rotation_euler", f(0.32), (0, 0, R(-90))); K(D["root"], "rotation_euler", f(0.4), (0, 0, R(-20)))
        expr(D, f(0.45), eyes="wide")
        mouth_go(Dr["mouth"], f(0.38), f(0.95))
        bp = text("BOOT\nPRINTS", 0.3, GOLD, (0, 0, 0), Dr["root"], rot=(R(90), 0, 0)); bp.location = (0.0, -0.5, 2.05); appear_at(bp, f(0.75))
        caps3("*SHOVE*", "\"OH, NOW\nYOU NEED ME\"", "\"NASTY-ASS\nBOOTS\"", (WHITE, (0.9, 0.7, 0.45), RED), cuts=(0.3, 0.65))
        cam_key(c, 1, (0.0, -3.5, 3.5), (-0.5, 4.5, 1.2), lens=22)
        cam_key(c, f(0.32), (-3.0, -1.2, 2.6), (-4.0, 5.0, 1.3), lens=26)
        cam_key(c, N, (-3.6, 0.8, 1.8), (-4.3, 5.0, 1.2), lens=30)

    elif name == "desk":
        Rm = room()
        BX, BY = Rm["BX"], Rm["BY"]
        D = dale((3.0, 3.0, 0), 0)
        ph = Rm["phone"]; hs = Rm["handset"]
        for fr in range(1, f(0.12), 2): K(ph, "rotation_euler", fr, (0, R(10 if (fr // 2) % 2 else -10), 0))
        K(ph, "rotation_euler", f(0.13), (0, 0, 0))
        hide_from(hs, f(0.15))
        h2 = box((0.55, 0.15, 0.12), RED, (0, 0, -0.1), D["hands"][1], rot=(0, R(90), 0)); appear_at(h2, f(0.15), pop=False)
        arms(D, f(0.13), r=(10, 10)); arms(D, f(0.18), r=(160, 20))
        expr(D, f(0.2), eyes="wide")
        vals = ["$59", "$60", "$61", "$62", "$63", "$64"]
        for k, v in enumerate(vals):
            o = text(v, 0.8, LIME, (1.6, 3.0, 4.0), extrude=0.06); appear_at(o, f(0.25 + k * 0.1), pop=k == 0)
            if k < len(vals) - 1: hide_from(o, f(0.25 + (k + 1) * 0.1))
        caps3("FRONT DESK", "+$1 A MINUTE", "\"FREELOADING\nDINGUS\"", (WHITE, LIME, RED), cuts=(0.25, 0.6))
        cam_key(c, 1, (3.6, 1.2, 1.9), (4.1, 4.3, 1.2), lens=30); cam_key(c, f(0.18), (2.6, -0.8, 2.6), (3.0, 3.0, 2.2), lens=26)
        cam_key(c, N, (2.7, -0.3, 2.6), (3.0, 3.0, 2.3), lens=28)

    elif name == "carts":
        doors = exterior()
        rnd = random.Random(3)
        noon = sign("NOON", (6.0, 8.6, 7.4), size=(3.0, 0.2, 1.2), color=(0.1, 0.1, 0.1), tcol=GOLD, tsize=0.8)
        for row in range(3):
            for k in range(6):
                x = -7.5 + k * 3.0; y = -2.0 - row * 3.2
                cg = cart((x, y + 1.0, 0), 90)
                M = maid((x, y, 0), 180, seed=row * 10 + k)
                K(cg, "location", 1, (x, y - 14, 0)); K(cg, "location", f(0.25 + row * 0.08), (x, y + 1.0, 0))
                K(M["root"], "location", 1, (x, y - 15, 0)); K(M["root"], "location", f(0.25 + row * 0.08), (x, y, 0))
                arms(M, 1, l=(70, 0), r=(70, 0))
        Bd = badger((0, 1.6, 0), 180, s=1.0)
        arms_b = Bd["arms"]; K(arms_b[1], "rotation_euler", f(0.6), (0, 0, 0)); K(arms_b[1], "rotation_euler", f(0.66), (R(-150), 0, 0))
        caps3("NOON", "EVERY HOUSEKEEPER\nIN NEVADA", "NOT FUCKING\nAROUND", (GOLD, MAID, RED), cuts=(0.2, 0.6))
        cam_key(c, 1, (0.0, 5.0, 3.9), (0.0, -6.0, 0.8), lens=22); cam_key(c, f(0.5), (0.0, 4.8, 3.6), (0.0, -6.0, 0.9), lens=22)
        cam_key(c, N, (1.0, 4.4, 3.0), (0.0, -6.0, 1.1), lens=22)

    elif name == "catapult":
        doors = exterior()
        cp = empty("catapult", None, (-3.5, -4.5, 0)); cp.rotation_euler = (0, 0, R(-20))
        box((2.0, 3.2, 0.4), WOOD, (0, 0, 0.6), cp)
        for x in (-0.9, 0.9):
            for y in (-1.2, 1.2): cyl(0.4, 0.2, (0.3, 0.2, 0.1), (x * 1.15, y, 0.4), cp, rot=(0, R(90), 0), verts=8)
            box((0.25, 0.25, 1.8), WOOD, (x * 0.8, 0.4, 1.5), cp)
        box((1.9, 0.3, 0.3), WOOD, (0, 0.4, 2.3), cp)
        arm = empty("arm", cp, (0, -0.2, 1.0)); box((0.3, 3.2, 0.25), WOOD, (0, -1.5, 0), arm)
        bucket = empty("bkt", arm, (0, -3.1, 0.25)); cyl(0.55, 0.4, (0.3, 0.2, 0.1), (0, 0, 0), bucket)
        K(arm, "rotation_euler", 1, (R(15), 0, 0)); K(arm, "rotation_euler", f(0.06), (R(15), 0, 0))
        K(arm, "rotation_euler", f(0.12), (R(-120), 0, 0), "LINEAR"); K(arm, "rotation_euler", N, (R(-120), 0, 0))
        for k in range(3):
            M = maid((-0.5 + k * 1.2, -5.0 - (k % 2), 0), 200, seed=50 + k); arms(M, f(0.08), l=(150, 10), r=(150, 10))
        rnd = random.Random(11)
        cols = [PINK, TEAL, GOLD, WHITE, (0.6, 0.8, 1.0), LIME]
        start = (-3.3, -2.0, 5.5)
        for i in range(60):
            o = cyl(0.09, 0.28, rnd.choice(cols), start, verts=6)
            t0 = 0.12 + rnd.uniform(0, 0.25); t1 = t0 + rnd.uniform(0.15, 0.3)
            end = (rnd.uniform(-1.2, 1.2), 5.8, rnd.uniform(0.2, 3.0))
            K(o, "scale", 1, (0, 0, 0), "CONSTANT"); K(o, "scale", f(t0), (1, 1, 1), "CONSTANT")
            for j in range(7):
                t = j / 6; fr = f(t0 + (t1 - t0) * t)
                K(o, "location", fr, (start[0] + (end[0] - start[0]) * t, start[1] + (end[1] - start[1]) * t,
                                      start[2] + (end[2] - start[2]) * t + 4 * t * (1 - t)), "LINEAR")
                K(o, "rotation_euler", fr, (t * 9, t * 5, 0), "LINEAR")
            K(o, "location", f(t1 + 0.08), (end[0] + rnd.uniform(-1, 1), 5.2 + rnd.uniform(-0.8, 0.4), 0.15))
        n = text("10,000", 1.2, GOLD, (-1.0, 2.0, 5.5), extrude=0.08); appear_at(n, f(0.3))
        caps3("A CATAPULT", "10,000 TINY\nSHAMPOO BOTTLES", "ROOM 114", (WHITE, PINK, GOLD), cuts=(0.2, 0.62))
        cam_key(c, 1, (-9.0, -12.0, 3.0), (-3.0, -3.0, 2.5), lens=24); cam_key(c, f(0.18), (-6.0, -12.0, 4.0), (-1.0, 1.0, 3.0), lens=22)
        cam_key(c, N, (-5.0, -14.0, 5.0), (-1.0, 2.0, 2.2), lens=22)

    elif name == "coffee":
        doors = exterior()
        box((1.5, 0.1, 2.7), (0.05, 0.05, 0.06), (0, 6.0, 1.35))
        D = dale((0, 5.6, 0), 0)
        cm = empty("cm", None, (0, 0, 0)); cm.parent = D["torso"]; cm.location = (0, -0.95, 0.75)
        box((0.55, 0.45, 0.8), BLACK, (0, 0, 0), cm); box((0.4, 0.35, 0.35), (0.5, 0.65, 0.75), (0, -0.1, -0.15), cm)
        spout = empty("spout", cm, (0, -0.3, -0.1))
        st = box((0.08, 0.34, 0.08), COFFEE, (0, -0.17, 0), spout)
        K(spout, "scale", 1, (0, 0, 0), "CONSTANT")
        for fr in range(f(0.2), f(0.75), 6):
            K(spout, "scale", fr, (1, 1, 1), "CONSTANT"); K(spout, "scale", fr + 3, (1, 0.6, 1), "CONSTANT")
        K(spout, "scale", f(0.75), (0, 0, 0), "CONSTANT")
        arms(D, 1, l=(70, 0), r=(70, 0)); expr(D, f(0.1), eyes="wide")
        expr(D, f(0.6), eyes="closed")
        rnd = random.Random(4)
        for i in range(40):
            cyl(0.09, 0.28, rnd.choice([PINK, TEAL, GOLD, WHITE]), (rnd.uniform(-2.5, 2.5), rnd.uniform(3.5, 5.4), 0.12),
                rot=(R(90), 0, rnd.uniform(0, 6)), verts=6)
        ruler = sign("4 IN.", (1.4, 4.6, 1.75), size=(1.0, 0.05, 0.35), color=GOLD, tcol=BLACK, tsize=0.25); appear_at(ruler, f(0.45))
        caps3("FIGHTS BACK", "4 INCHES", "USELESS\nPLASTIC SHIT", (WHITE, GOLD, RED), cuts=(0.35, 0.65))
        cam_key(c, 1, (2.5, 0.5, 2.4), (0.0, 5.0, 1.7), lens=26); cam_key(c, f(0.4), (1.8, 2.2, 1.9), (0.2, 4.6, 1.6), lens=30)
        cam_key(c, N, (1.6, 2.6, 1.9), (0.2, 4.6, 1.6), lens=32)

    elif name == "mint":
        Rm = room()
        BX, BY = Rm["BX"], Rm["BY"]
        D = dale((BX, BY - 1.6, 0.9), 0)
        for lp in D["legs"]: lp.rotation_euler = (R(80), 0, 0)
        D["root"].location = (BX, BY - 1.4, 0.5)
        mint = empty("mint", None, (0, 0, 0)); mint.parent = D["hands"][1]; mint.location = (0, 0, -0.1)
        cyl(0.18, 0.06, WHITE, (0, 0, 0), mint, rot=(R(90), 0, 0), verts=12); box((0.2, 0.065, 0.06), LIME, (0, 0, 0), mint)
        arms(D, 1, r=(20, 10)); arms(D, f(0.3), r=(150, -10)); arms(D, f(0.36), r=(20, 10))
        expr(D, f(0.32), mouth="open"); expr(D, f(0.4), mouth="flat")
        for fr in range(f(0.38), f(0.5), 4): K(D["neck"], "rotation_euler", fr, (R(5 if (fr // 4) % 2 else -5), 0, 0))
        days = ["DAY 1", "DAY 2", "DAY 3"]
        for k, d in enumerate(days):
            o = text(d, 0.8, WHITE, (BX, 5.7, 5.6), extrude=0.06); appear_at(o, f(0.03 + k * 0.1), pop=k == 0)
            if k < 2: hide_from(o, f(0.03 + (k + 1) * 0.1))
        stub = []
        for k in range(3):
            o = box((0.12, 0.05, 0.12 + k * 0.1), (0.4, 0.25, 0.1), (0, -0.44, 0.08), D["neck"]); appear_at(o, f(0.03 + k * 0.1), pop=False)
        expr(D, f(0.7), eyes="wide", mouth="huge"); expr(D, f(0.8), mouth="flat")
        caps3("3-DAY SIEGE", "THE COMPLIMENTARY\nMINT", "WORST DAMN MINT\nIN AMERICA", (WHITE, LIME, RED), cuts=(0.3, 0.62))
        cam_key(c, 1, (BX, -3.5, 3.3), (BX, BY - 1.2, 2.3), lens=26); cam_key(c, N, (BX + 0.3, -1.5, 3.0), (BX, BY - 1.4, 2.6), lens=30)

    elif name == "bucket":
        Rm = room()
        BX, BY = Rm["BX"], Rm["BY"]
        D = dale((BX, BY - 1.4, 0.5), 0)
        for lp in D["legs"]: lp.rotation_euler = (R(80), 0, 0)
        ib = empty("ib", None, (3.6, 2.0, 0))
        legs = []
        for x in (-0.15, 0.15):
            lg = empty("ibl", ib, (x, 0, 0.45)); box((0.08, 0.08, 0.45), BLACK, (0, 0, -0.22), lg); legs.append(lg)
        cone(0.42, 0.52, 0.8, SILVER, (0, 0, 0.85), ib, verts=12)
        for k in range(5): box((0.18, 0.18, 0.18), (0.85, 0.95, 1.0), (-0.2 + k * 0.1, 0.0, 1.3), ib)
        for x in (-0.15, 0.15):
            box((0.13, 0.04, 0.13), WHITE, (x, -0.47, 0.95), ib); box((0.06, 0.05, 0.07), BLACK, (x, -0.49, 0.94), ib)
        stick = empty("stick", ib, (0.45, 0, 1.0)); cyl(0.03, 1.4, WOOD, (0, 0, 0.6), stick, verts=6)
        flag = box((0.6, 0.03, 0.45), WHITE, (0.32, 0, 1.1), stick)
        for fr in range(f(0.02), f(0.4), 6): K(stick, "rotation_euler", fr, (0, R(20 if (fr // 6) % 2 else -20), 0))
        walk_bob(ib, f(0.4), f(0.85), (3.6, 2.0, 0), (-4.5, 5.2, 0), rate=4, h=0.12)
        for i, lg in enumerate(legs):
            for fr in range(f(0.4), f(0.85), 4): K(lg, "rotation_euler", fr, (R(30 if ((fr // 4) + i) % 2 else -30), 0, 0))
        K(Rm["door"], "rotation_euler", f(0.6), (0, 0, 0)); K(Rm["door"], "rotation_euler", f(0.68), (0, 0, R(-100)))
        K(Rm["door"], "rotation_euler", f(0.8), (0, 0, R(-100))); K(Rm["door"], "rotation_euler", f(0.84), (0, 0, 0))
        hide_from(ib, f(0.84))
        expr(D, f(0.5), eyes="wide")
        caps3("DAY 3", "WHITE\nWASHCLOTH", "SPINELESS LITTLE\nSHIT BUCKET", (WHITE, WHITE, RED), cuts=(0.2, 0.6))
        cam_key(c, 1, (3.0, -1.5, 2.2), (3.6, 2.2, 1.1), lens=28); cam_key(c, f(0.4), (1.0, -4.0, 3.5), (0.5, 3.0, 1.2), lens=22)
        cam_key(c, N, (-1.0, -3.0, 3.0), (-3.5, 5.0, 1.2), lens=22)

    elif name == "opens":
        Rm = room()
        D = dale((-2.8, 3.6, 0), 0)
        K(Rm["door"], "rotation_euler", f(0.08), (0, 0, 0)); K(Rm["door"], "rotation_euler", f(0.2), (0, 0, R(-100)))
        arms(D, f(0.05), r=(60, 0)); arms(D, f(0.2), r=(0, 10))
        Bd = badger((-4.5, 7.5, 0), 180, s=1.0)
        walk_bob(Bd["root"], f(0.3), f(0.8), (-4.5, 7.5, 0), (-1.0, 1.0, 0), rate=8, h=0.05)
        K(Bd["root"], "rotation_euler", f(0.3), (0, 0, R(180))); K(Bd["root"], "rotation_euler", f(0.5), (0, 0, R(150)))
        K(Bd["root"], "rotation_euler", f(0.8), (0, 0, R(110)))
        expr(D, f(0.3), eyes="wide")
        face(D, 0, f(0.3)); face(D, 90, f(0.6))
        BX, BY = Rm["BX"], Rm["BY"]
        bl = blanket(BX, BY); bl.location = (BX, BY - 0.8, 1.1)
        K(Bd["arms"][0], "rotation_euler", f(0.8), (0, 0, 0)); K(Bd["arms"][0], "rotation_euler", f(0.9), (R(-70), 0, 0))
        caps3("OPENS\nTHE DOOR", "SLOW", "THE CORNER OF\nHIS BLANKET", (WHITE, PINK, (0.95, 0.75, 0.3)), cuts=(0.3, 0.65))
        cam_key(c, 1, (1.0, -2.0, 2.8), (-2.5, 3.8, 1.3), lens=24); cam_key(c, N, (1.2, -2.0, 2.8), (-1.5, 2.5, 1.2), lens=24)

    elif name == "rip":
        Rm = room(door_open=True)
        BX, BY = Rm["BX"], Rm["BY"]
        D = dale(); lie(D, (BX, BY - 1.0, 1.25)); expr(D, 1, eyes="closed")
        bl = blanket(BX, BY)
        Bd = badger((BX - 2.2, BY - 1.6, 0), -60)
        K(Bd["arms"][1], "rotation_euler", 1, (R(-70), 0, 0)); K(Bd["arms"][1], "rotation_euler", f(0.1), (R(-150), 0, 0))
        K(bl, "location", f(0.06), (BX, BY - 1.1, 1.72)); K(bl, "location", f(0.13), (BX - 6.0, BY - 1.5, 3.5), "LINEAR")
        K(bl, "rotation_euler", f(0.06), (0, 0, 0)); K(bl, "rotation_euler", f(0.13), (R(40), R(-60), R(30)), "LINEAR")
        hide_from(bl, f(0.14))
        expr(D, f(0.2), eyes="wide", mouth="huge")
        heads = []
        rnd = random.Random(2)
        for k in range(5):
            M = maid((-5.4 + k * 0.45 - 0.6, 7.2 + rnd.uniform(0, 1.0), rnd.uniform(-0.2, 0.3)), 180, seed=70 + k)
            appear_at(M["root"], f(0.45 + k * 0.03), pop=False)
        fl = []
        for k in range(6):
            o = ball((0.5, 0.1, 0.5), (1, 1, 0.85), (-4.8 + rnd.uniform(-0.6, 0.6), 6.4, rnd.uniform(1.6, 2.8)))
            K(o, "scale", 1, (0, 0, 0), "CONSTANT")
            t = 0.68 + k * 0.04; K(o, "scale", f(t), (1, 1, 1), "CONSTANT"); K(o, "scale", f(t) + 2, (0, 0, 0), "CONSTANT")
        shk(f(0.12), f(0.2), amp=0.1)
        caps3("ONE MOVE", "IN HIS\nBOXERS", "IN FRONT OF\nALL OF NEVADA", (WHITE, BOXERS, GOLD), cuts=(0.3, 0.55))
        cam_key(c, 1, (BX + 2.5, -2.0, 3.8), (BX - 0.8, BY - 0.4, 1.4), lens=24)
        cam_key(c, f(0.4), (BX + 3.0, -2.5, 3.6), (-0.5, 3.0, 1.5), lens=21)
        cam_key(c, N, (BX + 3.2, -2.8, 3.4), (-1.0, 3.2, 1.6), lens=20)

    elif name == "taps":
        doors = exterior()
        for k in range(6):
            x = -7.5 + k * 3.0; y = -3.0
            cg = cart((x, y + 1.0, 0), 90)
            M = maid((x, y, 0), 180, seed=k)
            K(cg, "rotation_euler", f(0.05), (0, 0, R(90))); K(cg, "rotation_euler", f(0.15), (R(-25), 0, R(90)))
            K(M["neck"], "rotation_euler", f(0.15), (0, 0, 0)); K(M["neck"], "rotation_euler", f(0.22), (R(25), 0, 0))
        K_ = maid((1.0, 2.0, 0), 160, seed=99)
        kz = cone(0.06, 0.12, 0.45, GOLD, (0, -0.5, 0.25), K_["neck"], rot=(R(90), 0, 0), verts=8)
        arms(K_, 1, r=(90, -20)); appear_at(K_["root"], f(0.25), pop=False)
        D = dale((0, 5.7, 0), 0); box((1.5, 0.1, 2.7), (0.05, 0.05, 0.06), (0, 6.0, 1.35))
        expr(D, f(0.3), eyes="closed")
        Bd = badger((-1.8, 5.2, 0), 0)
        K(Bd["arms"][1], "rotation_euler", f(0.3), (0, 0, 0)); K(Bd["arms"][1], "rotation_euler", f(0.38), (R(-150), R(-30), 0))
        caps3("CARTS DOWN", "TAPS ON\nA KAZOO", "HELL OF\nA MOMENT", (WHITE, GOLD, WHITE), cuts=(0.25, 0.7))
        cam_key(c, 1, (0.5, -10.0, 3.0), (0.0, 2.0, 1.6), lens=24); cam_key(c, f(0.24), (0.5, -9.0, 3.0), (0.0, 2.0, 1.6), lens=24)
        cam_key(c, f(0.25), (0.2, 5.0, 2.2), (1.0, 2.0, 1.9), lens=28, kind="CONSTANT"); cam_key(c, f(0.7), (0.4, 4.6, 2.2), (1.0, 2.0, 1.9), lens=30)
        cam_key(c, f(0.71), (0.0, 0.5, 2.0), (0.0, 6.0, 1.7), lens=26, kind="CONSTANT"); cam_key(c, N, (0.0, 1.5, 1.9), (0.0, 6.0, 1.7), lens=28)

    elif name == "bill":
        doors = exterior()
        D = dale((-1.5, 4.6, 0), 0)
        rc = empty("receipt", None, (0.8, 4.0, 5.5))
        paper = box((2.2, 0.05, 5.4), WHITE, (0, 0, -2.7), rc)
        lines = [("MOTEL RENO", 0.3), ("RM 114", 0.25), ("LATE CHECKOUT", 0.25), ("$1,100.00", 0.38), ("MINT", 0.25), ("$40.00", 0.38), ("TOTAL", 0.3), ("$1,140.00", 0.45)]
        for k, (ln, sz) in enumerate(lines):
            o = text(ln, sz, RED if ln.startswith("$1,1") else BLACK, (0, -0.05, -0.5 - k * 0.6), rc, extrude=0.01)
        K(rc, "scale", 1, (1, 1, 0.05)); K(rc, "scale", f(0.08), (1, 1, 0.05)); K(rc, "scale", f(0.45), (1, 1, 1))
        expr(D, f(0.2), eyes="wide"); expr(D, f(0.5), mouth="huge"); expr(D, f(0.6), mouth="flat")
        caps3("$1,100", "PLUS $40\nFOR THE MINT", "MONEY-GRUBBING\nSHITHEADS", (RED, LIME, RED), cuts=(0.3, 0.62))
        cam_key(c, 1, (-0.3, -2.5, 3.2), (-0.3, 4.5, 3.0), lens=24); cam_key(c, N, (-0.4, -1.6, 2.8), (-0.3, 4.5, 2.6), lens=24)

    elif name == "cleaning":
        Rm = room()
        tl = empty("toilet", None, (-4.5, 3.0, 0))
        box((0.8, 0.9, 0.9), WHITE, (0, 0, 0.45), tl); box((1.0, 1.2, 0.15), WHITE, (0, -0.1, 0.95), tl); box((0.9, 0.4, 1.0), WHITE, (0, 0.55, 1.3), tl)
        D = dale((-4.5, 1.6, 0), 0, apron=(0.95, 0.95, 0.95))
        D["root"].rotation_euler = (0, 0, R(180))
        for lp in D["legs"]: lp.rotation_euler = (R(-80), 0, 0)
        D["root"].location = (-4.5, 1.6, 0.4)
        brush = empty("brush", D["hands"][1], (0, 0, -0.1)); cyl(0.05, 0.8, (0.2, 0.5, 0.9), (0, 0, -0.35), brush, verts=6)
        for fr in range(1, N, 6): K(D["arms"][1], "rotation_euler", fr, (R(-60 if (fr // 6) % 2 else -100), 0, 0))
        Bd = badger((-6.0, 1.2, 0), 90)
        sp = empty("spray", Bd["arms"][0], (0, 0, -0.6)); box((0.2, 0.2, 0.4), TEAL, (0, 0, 0), sp)
        K(Bd["arms"][0], "rotation_euler", 1, (R(-80), 0, 0))
        days = ["DAY 1", "DAY 4", "DAY 7"]
        for k, d in enumerate(days):
            o = text(d, 0.7, WHITE, (-2.5, 5.7, 5.0), extrude=0.06); appear_at(o, f(0.05 + k * 0.15), pop=k == 0)
            if k < 2: hide_from(o, f(0.05 + (k + 1) * 0.15))
        glow = ball((0.9, 0.9, 0.2), LIME, (-4.5, 3.0, 1.05)); appear_at(glow, f(0.5))
        caps3("A WEEK", "WITH THE\nBADGER", "SHIT HE'LL NEVER\nTALK ABOUT", (WHITE, PINK, LIME), cuts=(0.25, 0.55))
        cam_key(c, 1, (0.5, -0.5, 3.0), (-4.6, 2.4, 1.0), lens=26)
        cam_key(c, N, (-0.5, 0.2, 2.8), (-4.6, 2.4, 1.1), lens=28)

    elif name == "faceplant":
        Rm = room()
        BX, BY = Rm["BX"], Rm["BY"]
        D = dale((BX, BY - 2.9, 0), 180)
        K(D["root"], "location", f(0.1), (BX, BY - 2.9, 0)); K(D["root"], "rotation_euler", f(0.1), (0, 0, R(180)))
        K(D["root"], "location", f(0.24), (BX, BY - 2.7, 1.3)); K(D["root"], "rotation_euler", f(0.24), (R(90), 0, R(180)))
        K(D["root"], "location", f(0.27), (BX, BY - 2.7, 1.2)); K(D["root"], "location", f(0.3), (BX, BY - 2.7, 1.3))
        arms(D, f(0.1), l=(0, 10), r=(0, 10)); arms(D, f(0.24), l=(170, 10), r=(170, 10))
        shk(f(0.24), f(0.32), amp=0.12)
        z = text("Z", 0.6, WHITE, (BX, BY - 0.2, 2.6), extrude=0.05); appear_at(z, f(0.45))
        caps3("LAST MORNING", "FACE-PLANT", "10:58", (WHITE, GOLD, RED), cuts=(0.2, 0.6))
        cam_key(c, 1, (BX + 4.0, -3.0, 3.0), (BX, BY - 1.5, 1.4), lens=24)
        cam_key(c, f(0.55), (BX + 3.5, -2.0, 3.0), (BX, BY - 0.5, 1.4), lens=24)
        cam_key(c, f(0.72), (3.75, 2.4, 1.7), (3.75, 4.3, 1.35), lens=30)
        cam_key(c, N, (3.75, 2.9, 1.55), (3.75, 4.3, 1.3), lens=32)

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
