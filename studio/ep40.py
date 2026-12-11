"""Episode 40: The Mall Santa."""
import sys, random, math
sys.path.insert(0, "/home/claude/deadhead-dale/studio")

S = ["Dale's in line for the mall Santa in Sioux Falls, behind forty kids, and he's the only one in line with a goddamn mustache.",
     'The line elf is a possum in a little green hat, and every time a kid cries, he plays dead, the useless little shit.',
     'Santa is a grizzly bear in the red suit, nine hours with no break, eating the candy canes plastic and all.',
     'The photographer is a parrot who repeats everything you say, loud, to the whole damn food court.',
     "Dale finally sits down on the bear's lap, and both knees go off like shotguns. The whole mall ducks.",
     'Santa asks what he wants. Dale says, a truck that starts at twenty below, and the parrot screams it at the Cinnabon like an asshole.',
     "Santa pulls out the naughty list. Dale's page runs down the escalator and out into the parking lot: called a goose a bitch, twice, and stole the good pen from the bank, the shameless bastard.",
     'Dale says, can I at least look in the sack? He sticks his head in, and the sack swallows him whole, ass and all.',
     'Inside is every lost thing there ever was. Every left sock, every TV remote, every pen, piled up like goddamn mountains.',
     "A kid who got lost at this mall in 1996 lives in there now. He's forty, he runs the place, and he's not leaving for shit.",
     "He sits on a throne of car keys, wearing a crown of reading glasses everybody's grandma was looking for, the smug little prick.",
     'Dale finds his good pocketknife, his high-school letter jacket, and his whole goddamn patience, still in the box.',
     "The lost king says nothing leaves the sack, so Dale hands him a napkin with his mom's phone number on it, and the guy bawls his damn eyes out.",
     "Dale crawls out the drawstring onto the bear's lap with forty socks stuck to him, and the parrot announces every single one.",
     "The bear's shift is over. He shoves Dale off, takes off the hat and walks out the emergency exit into the snow, not giving one single damn.",
     'The possum flips the sign to back in fifteen minutes and plays dead right on top of it, the lazy bastard.',
     'The photo comes out: Dale covered in socks, crying, and the bear flipping the bird. Twenty-five bucks, says the greedy-ass parrot.',
     'Dale buys three copies, then walks to the back of the line, because he never got to finish his goddamn list.']

SHOTS = [(i, n) for i, n in enumerate(['line', 'possum', 'bear', 'parrot', 'knees', 'wish', 'list', 'sack', 'inside', 'since1996', 'throne', 'finds', 'napkin', 'crawl', 'shift', 'sign15', 'photo', 'backofline'])]

SFX = {"line": [(0.02, "mallbells", 0.6)],
       "possum": [(0.35, "sob", 0.5), (0.47, "thud", 0.5), (0.6, "trombone", 0.3)],
       "bear": [(0.1, "growl", 0.6), (0.4, "mintcrunch", 0.5), (0.72, "chomp", 0.5)],
       "parrot": [(0.08, "camera", 0.3), (0.5, "parrot", 0.8)],
       "knees": [(0.05, "steps", 0.3), (0.4, "kneepop", 1.0), (0.46, "kneepop", 1.0)],
       "wish": [(0.55, "parrot", 0.8), (0.85, "whispers", 0.3)],
       "list": [(0.12, "blanketrip", 0.5), (0.2, "pageflip", 0.5), (0.5, "slide", 0.35), (0.85, "rimshot", 0.35)],
       "sack": [(0.05, "steps", 0.25), (0.6, "sackgulp", 1.0)],
       "inside": [(0.02, "whoosh", 0.4), (0.15, "thud", 0.5), (0.4, "organ", 0.35)],
       "since1996": [(0.3, "rattle", 0.3), (0.7, "slam", 0.3)],
       "throne": [(0.1, "bottlerain", 0.3), (0.75, "ding", 0.3)],
       "finds": [(0.05, "ding", 0.35), (0.35, "whoosh", 0.3), (0.65, "tada", 0.4)],
       "napkin": [(0.4, "pageflip", 0.3), (0.63, "sob", 0.7)],
       "crawl": [(0.05, "sackgulp", 0.4), (0.38, "parrot", 0.6), (0.68, "parrot", 0.5)],
       "shift": [(0.16, "punch", 0.5), (0.24, "thud", 0.5), (0.35, "growl", 0.4), (0.6, "steps", 0.3), (0.85, "exitdoor", 0.5), (0.9, "snowsteps", 0.4)],
       "sign15": [(0.2, "squeak", 0.4), (0.55, "thud", 0.4), (0.7, "trombone", 0.35)],
       "photo": [(0.03, "camera", 0.6), (0.4, "scratch", 0.35), (0.68, "cha", 0.5), (0.75, "parrot", 0.5)],
       "backofline": [(0.05, "steps", 0.3), (0.5, "mallbells", 0.4)]}

PAPER = (0.97, 0.97, 0.95); INK = (0.08, 0.08, 0.1); GOLD = (0.95, 0.75, 0.15); RED = (0.85, 0.12, 0.1); BLUE = (0.2, 0.35, 0.8)
GREEN = (0.15, 0.6, 0.25); DGREEN = (0.1, 0.4, 0.18); PGREY = (0.55, 0.55, 0.58); GREY = (0.6, 0.6, 0.62); FUR = (0.42, 0.26, 0.13)
PRED = (0.9, 0.15, 0.12); SACK = (0.55, 0.38, 0.2); STEEL = (0.72, 0.74, 0.78)
KIDCOLS = [(0.9, 0.3, 0.3), (0.3, 0.6, 0.9), (0.95, 0.8, 0.2), (0.4, 0.8, 0.4), (0.8, 0.4, 0.8), (0.95, 0.55, 0.2)]
SOCKCOLS = [(0.95, 0.95, 0.93), (0.15, 0.15, 0.18), (0.6, 0.6, 0.62), (0.85, 0.12, 0.1), (0.2, 0.35, 0.8), (0.4, 0.8, 0.4)]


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

    def kid(loc, rot=0, seed=0):
        rnd = random.Random(seed)
        P = person("kid%d" % seed, shirt=rnd.choice(KIDCOLS), pants=rnd.choice([(0.2, 0.25, 0.5), (0.3, 0.3, 0.32), (0.5, 0.2, 0.4)]),
                   hat=None, belly=False, mustache=False, hair=rnd.choice([(0.3, 0.2, 0.1), (0.9, 0.75, 0.3), (0.12, 0.08, 0.05)]), tears=True)
        P["root"].location = loc; P["root"].scale = (0.55, 0.55, 0.55); face(P, rot); return P

    def kid_line(n=14, x0=-1.6, y0=0.0, dy=1.0, seed=0):
        ks = []
        for i in range(n):
            ks.append(kid((x0 + (0.25 if i % 2 else -0.25), y0 + i * dy, 0), 180 + (10 if i % 3 == 0 else -5), seed=seed + i))
        return ks

    def possum(loc, rot=0, s=1.0):
        g = empty("possum", None, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s, s, s)
        body = empty("pbody", g, (0, 0, 0))
        ball((0.55, 0.5, 0.75), PGREY, (0, 0, 0.55), body, sub=2)
        ball((0.4, 0.2, 0.5), (0.85, 0.85, 0.82), (0, -0.2, 0.5), body)
        for x in (-0.15, 0.15): box((0.14, 0.18, 0.3), (0.95, 0.75, 0.75), (x, -0.05, 0.12), body)
        hd = empty("phd", body, (0, -0.05, 1.05))
        ball((0.45, 0.45, 0.4), (0.92, 0.92, 0.9), (0, 0, 0), hd, sub=2)
        cone(0.14, 0.03, 0.35, (0.92, 0.92, 0.9), (0, -0.32, -0.05), hd, rot=(R(90), 0, 0), verts=6)
        ball((0.08, 0.07, 0.07), (0.95, 0.6, 0.65), (0, -0.5, -0.05), hd)
        for x in (-0.12, 0.12): ball((0.08, 0.04, 0.09), INK, (x, -0.2, 0.08), hd)
        for x in (-0.2, 0.2): ball((0.15, 0.06, 0.15), (0.2, 0.2, 0.2), (x, 0.02, 0.2), hd)
        # little green elf hat
        cone(0.24, 0.02, 0.45, GREEN, (0, 0.03, 0.32), hd, rot=(R(-15), 0, 0), verts=8); ball((0.08, 0.08, 0.08), RED, (0, 0.12, 0.55), hd)
        # X eyes for dead
        xe = []
        for x in (-0.12, 0.12):
            for a in (45, -45): xe.append(box((0.16, 0.03, 0.03), INK, (x, -0.22, 0.08), hd, rot=(0, R(a), 0)))
        for o in xe: o.scale = (0, 0, 0)
        tail = cyl(0.05, 0.9, (0.95, 0.75, 0.75), (0, 0.45, 0.25), body, rot=(R(70), 0, 0), verts=6)
        return dict(root=g, body=body, head=hd, xe=xe)

    def play_dead(Pp, fr, back=None):
        K(Pp["body"], "rotation_euler", fr, (0, 0, 0)); K(Pp["body"], "rotation_euler", fr + 4, (0, R(-90), 0))
        K(Pp["body"], "location", fr, (0, 0, 0)); K(Pp["body"], "location", fr + 4, (0.0, 0, 0.35))
        for o in Pp["xe"]: K(o, "scale", fr + 3, (0, 0, 0), "CONSTANT"); K(o, "scale", fr + 4, (1, 1, 1), "CONSTANT")
        if back:
            K(Pp["body"], "rotation_euler", back, (0, R(-90), 0)); K(Pp["body"], "rotation_euler", back + 4, (0, 0, 0))
            K(Pp["body"], "location", back, (0.0, 0, 0.35)); K(Pp["body"], "location", back + 4, (0, 0, 0))
            for o in Pp["xe"]: K(o, "scale", back + 3, (1, 1, 1), "CONSTANT"); K(o, "scale", back + 4, (0, 0, 0), "CONSTANT")

    def bear(loc, rot=0, s=1.0, hat=True, sitting=True):
        g = empty("bear", None, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s, s, s)
        legs = []
        for x in (-0.45, 0.45):
            l = empty("bl", g, (x, 0, 0.95))
            box((0.5, 0.55, 0.95), RED, (0, 0, -0.45), l); box((0.55, 0.65, 0.2), BLACK, (0, -0.05, -0.9), l)
            if sitting: l.rotation_euler = (R(85), 0, 0)
            legs.append(l)
        torso = empty("bt", g, (0, 0.2 if sitting else 0, 0.95))
        ball((1.6, 1.3, 1.7), RED, (0, 0, 0.75), torso, sub=2)
        box((0.25, 1.36, 1.6), WHITE, (0, -0.02, 0.75), torso)
        box((1.62, 1.32, 0.22), BLACK, (0, 0, 0.3), torso); box((0.3, 0.06, 0.24), GOLD, (0, -0.67, 0.3), torso)
        ars = []
        for sx in (-1, 1):
            a = empty("ba", torso, (sx * 0.85, 0, 1.25)); box((0.4, 0.42, 1.0), RED, (0, 0, -0.45), a)
            cyl(0.24, 0.15, WHITE, (0, 0, -0.95), a, verts=8); ball((0.35, 0.35, 0.3), FUR, (0, 0, -1.1), a); ars.append(a)
        hd = empty("bh", torso, (0, -0.05, 1.85))
        ball((1.0, 0.9, 0.9), FUR, (0, 0, 0.1), hd, sub=2)
        for x in (-0.38, 0.38): ball((0.3, 0.15, 0.3), FUR, (x, 0.05, 0.55), hd)
        ball((0.45, 0.4, 0.32), (0.6, 0.45, 0.3), (0, -0.45, -0.02), hd)
        ball((0.16, 0.1, 0.1), INK, (0, -0.65, 0.05), hd)
        for x in (-0.2, 0.2): box((0.1, 0.04, 0.1), INK, (x, -0.42, 0.25), hd)
        for x in (-0.2, 0.2): box((0.2, 0.04, 0.05), INK, (x, -0.43, 0.36), hd, rot=(0, R(-15 if x < 0 else 15), 0))  # grumpy brows
        # white beard
        box((0.8, 0.2, 0.45), WHITE, (0, -0.42, -0.35), hd)
        mo = box((0.3, 0.03, 0.06), MOUTH, (0, -0.64, -0.12), hd); mo["_s"] = (0.3, 0.03, 0.06)
        hatg = empty("bhat", hd, (0, 0, 0))
        if hat:
            cyl(0.5, 0.15, WHITE, (0, 0, 0.55), hatg, verts=12); cone(0.48, 0.05, 0.8, RED, (0, 0.1, 0.95), hatg, rot=(R(-20), 0, 0), verts=10)
            ball((0.18, 0.18, 0.18), WHITE, (0, 0.38, 1.3), hatg)
        return dict(root=g, torso=torso, head=hd, arms=ars, legs=legs, mouth=mo, hat=hatg)

    def parrot(loc, rot=0, s=1.0):
        g = empty("parrot", None, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s, s, s)
        ball((0.5, 0.5, 0.8), PRED, (0, 0, 0.5), g, sub=2)
        for x in (-1, 1): box((0.12, 0.35, 0.6), BLUE, (x * 0.26, 0.05, 0.45), g, rot=(R(10), 0, 0))
        box((0.2, 0.1, 0.6), GOLD, (0, 0.2, 0.05), g, rot=(R(-25), 0, 0))
        hd = empty("prh", g, (0, -0.05, 1.0))
        ball((0.45, 0.45, 0.45), PRED, (0, 0, 0), hd, sub=2)
        for x in (-0.12, 0.12): ball((0.14, 0.04, 0.14), WHITE, (x, -0.2, 0.05), hd); ball((0.06, 0.04, 0.06), INK, (x, -0.22, 0.05), hd)
        beak = empty("beak", hd, (0, -0.22, -0.05))
        cone(0.1, 0.0, 0.22, (0.25, 0.25, 0.25), (0, -0.08, 0.02), beak, rot=(R(110), 0, 0), verts=5)
        low = cone(0.07, 0.0, 0.12, (0.2, 0.2, 0.2), (0, -0.04, -0.07), beak, rot=(R(90), 0, 0), verts=5)
        box((0.4, 0.02, 0.08), INK, (0, -0.06, 0.15), hd)  # beret band
        cyl(0.24, 0.06, INK, (0, 0.02, 0.24), hd, rot=(R(-10), R(15), 0), verts=10)
        return dict(root=g, head=hd, low=low)

    def squawk(Pr, f0, f1, rate=4):
        for fr in range(f0, f1, rate):
            K(Pr["low"], "rotation_euler", fr, (R(35) if (fr // rate) % 2 == 0 else 0, 0, 0), "CONSTANT")
        K(Pr["low"], "rotation_euler", f1, (0, 0, 0), "CONSTANT")

    def tripod_cam(loc, rot=0):
        g = empty("tcam", None, loc); g.rotation_euler = (0, 0, R(rot))
        for a in (0, 120, 240):
            cyl(0.04, 1.6, INK, (0.25 * math.cos(R(a)), 0.25 * math.sin(R(a)), 0.75), g, rot=(R(12) * math.sin(R(a)), -R(12) * math.cos(R(a)), 0), verts=5)
        box((0.7, 0.5, 0.45), INK, (0, 0, 1.75), g); cyl(0.15, 0.35, (0.3, 0.3, 0.35), (0, -0.4, 1.75), g, rot=(R(90), 0, 0), verts=10)
        return g

    def candy_cane(loc, parent=None, s=1.0, rot=(0, 0, 0)):
        g = empty("cane", parent, loc); g.scale = (s, s, s); g.rotation_euler = rot
        for k in range(6): cyl(0.06, 0.15, RED if k % 2 else WHITE, (0, 0, k * 0.15), g, verts=6)
        for k in range(4): box((0.12, 0.12, 0.12), RED if k % 2 else WHITE, (0.08 * k, 0, 0.9 + (0.12 if 0 < k < 3 else 0)), g)
        return g

    def sack(loc, s=1.0):
        g = empty("sack", None, loc); g.scale = (s, s, s)
        b = ball((1.4, 1.2, 1.3), SACK, (0, 0, 0.65), g, sub=2)
        cyl(0.35, 0.3, SACK, (0, 0, 1.35), g, verts=10); cyl(0.38, 0.06, GOLD, (0, 0, 1.3), g, verts=10)
        cyl(0.3, 0.02, (0.05, 0.03, 0.02), (0, 0, 1.51), g, verts=10)
        return dict(root=g, bag=b)

    def sock(loc, col=WHITE, s=1.0, parent=None, rot=(0, 0, 0)):
        g = empty("sock", parent, loc); g.scale = (s, s, s); g.rotation_euler = rot
        box((0.14, 0.1, 0.42), col, (0, 0, 0.2), g); box((0.14, 0.28, 0.12), col, (0, -0.1, 0.0), g)
        box((0.15, 0.11, 0.06), RED if col != RED else WHITE, (0, 0, 0.38), g)
        return g

    def remote(loc, rot=(0, 0, 0), parent=None):
        g = empty("remote", parent, loc); g.rotation_euler = rot
        box((0.2, 0.6, 0.06), INK, (0, 0, 0), g)
        for k in range(3): box((0.05, 0.05, 0.02), RED if k == 0 else GREY, (0, -0.2 + k * 0.12, 0.04), g)
        return g

    def pen(loc, rot=(0, 0, 0), parent=None):
        g = empty("pen", parent, loc); g.rotation_euler = rot
        cyl(0.03, 0.5, BLUE, (0, 0, 0), g, verts=6); cone(0.03, 0.0, 0.08, INK, (0, 0, -0.29), g, rot=(R(180), 0, 0), verts=6)
        return g

    def junk_mountain(cx, cy, h=4.0, r=3.0, n=120, seed=0):
        rnd = random.Random(seed)
        cone(r, 0.2, h, rnd.choice([(0.55, 0.5, 0.6), (0.6, 0.55, 0.5)]), (cx, cy, h / 2), verts=7)
        for i in range(n):
            z = rnd.uniform(0, h * 0.95); rr = r * (1 - z / h) * rnd.uniform(0.7, 1.0); a = rnd.uniform(0, math.tau)
            loc = (cx + rr * math.cos(a), cy + rr * math.sin(a), z)
            rt = (rnd.uniform(0, 3), rnd.uniform(0, 3), rnd.uniform(0, 3)); k = i % 3
            if k == 0: sock(loc, rnd.choice(SOCKCOLS), s=1.2, rot=rt)
            elif k == 1: remote(loc, rt)
            else: pen(loc, rt)

    def key_(loc, rot=(0, 0, 0), parent=None, col=STEEL):
        g = empty("key", parent, loc); g.rotation_euler = rot
        cyl(0.1, 0.03, col, (0, 0, 0), g, rot=(R(90), 0, 0), verts=8); box((0.05, 0.03, 0.3), col, (0, 0, -0.22), g)
        return g

    def glasses(loc, parent=None, s=1.0, rot=(0, 0, 0), col=INK):
        g = empty("gl", parent, loc); g.scale = (s, s, s); g.rotation_euler = rot
        for x in (-0.11, 0.11): cyl(0.08, 0.02, col, (x, 0, 0), g, rot=(R(90), 0, 0), verts=8)
        box((0.06, 0.02, 0.02), col, (0, 0, 0.02), g)
        return g

    def lost_king(loc, rot=0):
        P = person("king", shirt=(0.25, 0.55, 0.75), pants=(0.25, 0.25, 0.3), hat=None, belly=True, mustache=False, hair=(0.4, 0.25, 0.1), tears=True)
        cr = empty("crown", P["neck"], (0, 0, 0.85))
        rnd = random.Random(3)
        for k in range(10):
            a = k * 36
            glasses((0.38 * math.sin(R(a)), -0.38 * math.cos(R(a)), rnd.uniform(-0.05, 0.12)), cr, s=0.9, rot=(0, 0, R(a)),
                    col=rnd.choice([INK, GOLD, RED, (0.6, 0.3, 0.6), (0.4, 0.25, 0.1)]))
        box((0.85, 0.08, 0.12), (0.3, 0.3, 0.3), (0, -0.05, -0.1), cr)
        # little name tag
        box((0.3, 0.04, 0.18), WHITE, (0.22, -0.48, 0.55), P["torso"])
        P["root"].location = loc; face(P, rot); return P

    def key_throne(loc):
        g = empty("kthrone", None, loc)
        box((1.6, 1.3, 0.9), (0.55, 0.55, 0.58), (0, 0, 0.45), g); box((1.6, 0.35, 2.6), (0.55, 0.55, 0.58), (0, 0.5, 1.3), g)
        rnd = random.Random(8)
        for i in range(45):
            side = rnd.random()
            if side < 0.5: loc_ = (rnd.uniform(-0.8, 0.8), -0.66, rnd.uniform(0.05, 0.9))
            elif side < 0.85: loc_ = (rnd.uniform(-0.8, 0.8), 0.31, rnd.uniform(0.9, 2.6))
            else: loc_ = (rnd.choice([-0.81, 0.81]), rnd.uniform(-0.6, 0.6), rnd.uniform(0.05, 0.9))
            key_(loc_, (rnd.uniform(0, 3), rnd.uniform(0, 3), rnd.uniform(0, 3)), g, col=rnd.choice([STEEL, GOLD, STEEL, (0.75, 0.5, 0.3)]))
        return g

    def mall(bg=(0.88, 0.86, 0.9), snow=True):
        reset(bg)
        plane((80, 80), (0.86, 0.84, 0.8))
        for x in range(-40, 41, 2): box((0.03, 80, 0.01), (0.78, 0.76, 0.72), (x, 0, 0.005))
        for y in range(-40, 41, 2): box((80, 0.03, 0.01), (0.78, 0.76, 0.72), (0, y, 0.005))
        box((80, 0.3, 12), (0.93, 0.9, 0.86), (0, 18, 6))
        box((10, 0.2, 3.2), (0.55, 0.75, 0.9), (-10, 17.8, 2.4)); box((10, 0.25, 0.9), (0.45, 0.25, 0.6), (-10, 17.75, 4.6))
        text("CINNABON", 0.55, WHITE, (-10, 17.6, 4.55))
        box((8, 0.2, 3.2), (0.55, 0.75, 0.9), (9, 17.8, 2.4)); box((8, 0.25, 0.9), (0.2, 0.4, 0.2), (9, 17.75, 4.6))
        text("FOOD COURT", 0.55, WHITE, (9, 17.6, 4.55))
        # the North Pole set
        box((9, 6, 0.35), WHITE, (0, 12.5, 0.17))
        for x in (-4.2, 4.2):
            for k in range(6): cyl(0.15, 0.3, RED if k % 2 else WHITE, (x, 9.8, 0.35 + k * 0.3), verts=8)
        th = empty("throne", None, (0, 13.6, 0.35))
        box((2.4, 1.6, 1.0), GOLD, (0, 0, 0.5), th); box((2.6, 0.4, 3.2), (0.7, 0.08, 0.08), (0, 0.8, 1.6), th)
        for x in (-1.2, 1.2): box((0.3, 1.6, 1.4), (0.7, 0.08, 0.08), (x, 0, 0.7), th)
        for xx in (-3.2, 3.2):
            tr = empty("tree", None, (xx, 14.5, 0.35))
            cyl(0.2, 0.6, BROWN, (0, 0, 0.3), tr)
            for i, (r, z) in enumerate(((1.4, 1.1), (1.1, 2.1), (0.75, 3.0))): cone(r, 0, 1.4, DGREEN, (0, 0, z), tr, verts=10)
            cone(0.2, 0, 0.3, GOLD, (0, 0, 3.9), tr, verts=5)
            rnd = random.Random(int(xx * 10))
            for i in range(12):
                a = rnd.uniform(0, math.tau); z = rnd.uniform(0.8, 3.0); rr = 1.3 - (z - 0.8) * 0.4
                ball((0.18, 0.18, 0.18), rnd.choice([RED, GOLD, BLUE, WHITE]), (rr * math.cos(a), rr * math.sin(a), z), tr)
        sign("SANTA'S\nWORKSHOP", (0, 16.5, 6.0), size=(5.0, 0.15, 1.8), color=RED, tsize=0.6)
        # escalator on the right
        esc = empty("esc", None, (13, 6, 0))
        box((2.2, 12, 0.3), (0.45, 0.45, 0.5), (0, 0, 3.0), esc, rot=(R(-28), 0, 0))
        for x in (-1.15, 1.15): box((0.12, 12, 1.0), (0.3, 0.3, 0.35), (x, 0, 3.5), esc, rot=(R(-28), 0, 0))
        box((20, 0.4, 0.5), (0.6, 0.6, 0.62), (0, -2, 6.2)) if False else None
        # garland along the back wall
        for x in range(-30, 31, 2): ball((0.6, 0.3, 0.6), DGREEN, (x, 17.7, 8.5)); ball((0.2, 0.2, 0.2), RED, (x + 1, 17.6, 8.3))

    def lost_world():
        reset((0.22, 0.12, 0.3))
        plane((160, 160), (0.4, 0.32, 0.45))
        rnd = random.Random(5)
        for k in range(7):
            junk_mountain(rnd.uniform(-22, 22), rnd.uniform(14, 40), h=rnd.uniform(5, 11), r=rnd.uniform(3, 6), n=14, seed=k)
        for i in range(30):
            x = rnd.uniform(-10, 10); y = rnd.uniform(-2, 12); rt = (rnd.uniform(0, 3), rnd.uniform(0, 3), rnd.uniform(0, 3))
            [sock((x, y, 0.1), rnd.choice(SOCKCOLS), s=1.2, rot=rt), remote((x, y, 0.05), rt), pen((x, y, 0.05), rt)][i % 3]
        for k in range(12):
            ball((0.15, 0.15, 0.15), (1.0, 0.95, 0.7), (rnd.uniform(-30, 30), rnd.uniform(20, 60), rnd.uniform(12, 25)))

    def bird_hand(parent, loc, s=1.0):
        g = empty("fist", parent, loc); g.scale = (s, s, s)
        ball((0.4, 0.35, 0.35), FUR, (0, 0, 0), g); box((0.11, 0.11, 0.45), FUR, (0, -0.05, 0.35), g)
        return g

    # ---------------------------------------------------------------- shots
    if name == "line":
        mall()
        ks = kid_line(10, x0=0.0, y0=2.0, dy=0.9, seed=1)
        D = dale((0.0, 0.4, 0), 180)
        B = bear((0, 13.6, 1.0), 0, s=0.9)
        m40 = text("x40", 0.9, GOLD, (-2.2, 5.0, 2.6), extrude=0.05); appear_at(m40, f(0.35))
        ar = text("MUSTACHE", 0.35, RED, (1.4, 0.4, 2.7), extrude=0.03); appear_at(ar, f(0.7))
        caps3("THE MALL SANTA", "BEHIND\nFORTY KIDS", "ONE GODDAMN\nMUSTACHE", (RED, WHITE, GOLD), cuts=(0.3, 0.62))
        cam_key(c, 1, (3.0, -6.0, 3.6), (0, 6, 1.2), lens=26); cam_key(c, f(0.6), (2.6, -2.4, 2.6), (0, 2.0, 1.6), lens=28)
        cam_key(c, f(0.62), (1.4, 2.6, 2.3), (0, 0.4, 1.9), lens=30, kind="CONSTANT"); cam_key(c, N, (1.2, 2.3, 2.2), (0, 0.4, 1.9), lens=32)

    elif name == "possum":
        mall()
        ks = kid_line(6, x0=0.0, y0=1.0, dy=0.9, seed=11)
        Pp = possum((-1.4, 1.0, 0), -20, s=1.1)
        cry(ks[0], f(0.35), f(0.9)); expr(ks[0], f(0.35), mouth="huge", eyes="closed")
        play_dead(Pp, f(0.45))
        dead = text("*PLAYS DEAD*", 0.3, RED, (-1.4, 0.8, 0.9), extrude=0.03); appear_at(dead, f(0.5))
        caps3("THE LINE ELF", "IS A POSSUM", "USELESS\nLITTLE SHIT", (GREEN, PGREY, RED), cuts=(0.3, 0.6))
        cam_key(c, 1, (-0.4, -4.2, 1.9), (-0.8, 1.6, 1.0), lens=28); cam_key(c, N, (-0.8, -3.4, 1.6), (-1.1, 1.2, 0.7), lens=30)

    elif name == "bear":
        mall()
        B = bear((0, 13.6, 1.0), 0, s=1.0)
        cc = candy_cane((0, -0.1, -0.15), B["arms"][1], s=0.8, rot=(R(160), 0, 0))
        for k, fr in enumerate(range(f(0.35), N - 6, 14)):
            K(B["arms"][1], "rotation_euler", fr, (R(-120), 0, R(-20))); K(B["arms"][1], "rotation_euler", fr + 7, (R(-60), 0, R(-10)))
            K(B["mouth"], "scale", fr + 3, (0.3, 0.03, 0.25), "CONSTANT"); K(B["mouth"], "scale", fr + 8, (0.3, 0.03, 0.06), "CONSTANT")
        hrs = sign("9 HOURS\nNO BREAK", (2.8, 12.6, 1.6), size=(2.0, 0.1, 1.0), color=WHITE, tcol=RED, tsize=0.32, rot=(0, 0, R(-15)))
        appear_at(hrs, f(0.3))
        cr = text("*CRUNCH*", 0.35, INK, (-1.8, 12.4, 3.6), extrude=0.03); appear_at(cr, f(0.7))
        caps3("SANTA IS A\nGRIZZLY BEAR", "NINE HOURS,\nNO BREAK", "PLASTIC\nAND ALL", (FUR, RED, WHITE), cuts=(0.32, 0.62))
        cam_key(c, 1, (0, 4.5, 3.2), (0, 13.4, 2.8), lens=28); cam_key(c, N, (0.3, 7.0, 3.4), (0, 13.4, 3.0), lens=30)

    elif name == "parrot":
        mall()
        tc = tripod_cam((2.6, 9.0, 0), 200)
        Pr = parrot((2.6, 9.0, 2.0), 35, s=1.3)
        B = bear((0, 13.6, 1.0), 0, s=0.9)
        squawk(Pr, f(0.45), f(0.95), rate=3)
        lo = text("LOUD!", 0.8, RED, (0.5, 6.0, 4.2), extrude=0.05); appear_at(lo, f(0.55))
        for k in range(3):
            w = cyl(0.6 + k * 0.5, 0.05, WHITE, (1.6, 7.6, 3.0), rot=(R(90), 0, R(30)), verts=16)
            appear_at(w, f(0.55) + k * 4, pop=False); hide_from(w, f(0.55) + k * 4 + 10)
        caps3("THE PHOTOGRAPHER\nIS A PARROT", "REPEATS\nEVERYTHING", "TO THE WHOLE\nDAMN FOOD COURT", (PRED, WHITE, GOLD), cuts=(0.3, 0.6))
        cam_key(c, 1, (4.8, 4.6, 3.0), (2.6, 9.0, 2.7), lens=32); cam_key(c, f(0.5), (4.4, 5.6, 3.0), (2.4, 9.2, 2.8), lens=34)
        cam_key(c, N, (4.2, 4.0, 3.4), (1.8, 9.6, 3.0), lens=26)

    elif name == "knees":
        mall()
        B = bear((0, 13.6, 1.0), 0, s=0.9)
        D = dale((0, 11.6, 0.35), 0)
        ks = kid_line(6, x0=-3.0, y0=6.0, dy=0.8, seed=21)
        walk(D, 1, f(0.25), (1.2, 10.8, 0.35), (0, 12.3, 0.35), step=6)
        K(D["root"], "location", f(0.3), (0, 12.3, 0.35)); K(D["root"], "location", f(0.4), (0, 12.6, 1.25))
        for lp in D["legs"]: K(lp, "rotation_euler", f(0.3), (0, 0, 0)); K(lp, "rotation_euler", f(0.4), (R(85), 0, 0))
        face(D, 0, f(0.3))
        expr(D, f(0.4), eyes="wide")
        bang1 = text("BANG!", 0.6, GOLD, (-1.4, 11.4, 2.0), extrude=0.05); appear_at(bang1, f(0.4)); hide_from(bang1, f(0.75))
        bang2 = text("BANG!", 0.6, RED, (1.4, 11.4, 1.6), extrude=0.05); appear_at(bang2, f(0.45)); hide_from(bang2, f(0.75))
        sparks(f(0.4), f(0.55), (0, 11.4, 1.4), n=20, seed=3)
        for P_ in ks:
            K(P_["root"], "scale", f(0.6), (0.55, 0.55, 0.55)); K(P_["root"], "scale", f(0.65), (0.55, 0.55, 0.25))
        shk(f(0.4), f(0.55), amp=0.12)
        caps3("SITS ON THE\nBEAR'S LAP", "KNEES GO OFF\nLIKE SHOTGUNS", "THE WHOLE\nMALL DUCKS", (WHITE, GOLD, RED), cuts=(0.35, 0.6))
        cam_key(c, 1, (0.5, 4.0, 2.6), (0, 12.6, 2.0), lens=28); cam_key(c, f(0.58), (0.4, 5.0, 2.6), (0, 12.6, 2.2), lens=30)
        cam_key(c, f(0.59), (-6.0, 2.0, 3.0), (-1.0, 8.0, 0.8), lens=24, kind="CONSTANT"); cam_key(c, N, (-6.4, 1.6, 3.2), (-1.0, 8.0, 0.8), lens=24)

    elif name == "wish":
        mall()
        B = bear((0, 13.6, 1.0), 0, s=0.9)
        D = dale((0, 12.6, 1.25), 0)
        for lp in D["legs"]: lp.rotation_euler = (R(85), 0, 0)
        talk(D, f(0.15), f(0.5))
        Pr = parrot((3.6, 9.0, 2.0), 160, s=0.9); tripod_cam((3.6, 9.0, 0), 160)
        K(Pr["root"], "rotation_euler", f(0.5), (0, 0, R(160))); K(Pr["root"], "rotation_euler", f(0.56), (0, 0, R(320)))
        squawk(Pr, f(0.56), f(0.95), rate=3)
        b1 = bubble("\"A TRUCK THAT STARTS\nAT TWENTY BELOW\"", (0, 10.8, 4.4), w=4.0, h=1.0, ts=0.3); appear_at(b1, f(0.15)); hide_from(b1, f(0.55))
        b2 = bubble("\"A TRUCK THAT STARTS\nAT TWENTY BELOW!!!\"", (-3.0, 13.0, 5.2), col=RED, w=4.4, h=1.1, ts=0.32, rot=200); appear_at(b2, f(0.6))
        caps3("WHAT DO\nYOU WANT?", "A TRUCK THAT\nSTARTS AT -20", "AT THE CINNABON\nLIKE AN ASSHOLE", (RED, WHITE, PRED), cuts=(0.15, 0.55))
        cam_key(c, 1, (1.0, 6.8, 3.0), (0, 12.6, 2.8), lens=30); cam_key(c, f(0.54), (1.2, 7.4, 3.0), (0, 12.6, 3.0), lens=32)
        cam_key(c, f(0.55), (6.0, 6.0, 3.2), (-6.0, 17.0, 3.6), lens=22, kind="CONSTANT"); cam_key(c, N, (5.6, 5.4, 3.2), (-6.0, 17.0, 3.6), lens=22)

    elif name == "list":
        mall()
        B = bear((0, 13.6, 1.0), 0, s=0.9)
        D = dale((0, 12.6, 1.25), 0)
        for lp in D["legs"]: lp.rotation_euler = (R(85), 0, 0)
        # the naughty list unrolls off the stage, across the floor and away toward the doors
        for i in range(48):
            y = 11.2 - i * 0.6; z = max(0.03, 1.9 - i * 0.35) if i < 6 else 0.03
            seg = box((1.3, 0.62, 0.02), PAPER, (0.8, y, z))
            appear_at(seg, f(0.12 + 0.55 * i / 48), pop=False)
            if i % 2 == 0:
                ln = box((0.9, 0.04, 0.02), INK, (0.8, y, z + 0.02)); appear_at(ln, f(0.12 + 0.55 * i / 48), pop=False)
        nl = sign("NAUGHTY", (0.8, 11.0, 3.3), size=(1.6, 0.06, 0.5), color=WHITE, tcol=RED, tsize=0.35); appear_at(nl, f(0.08))
        pl = sign("PARKING LOT", (0.8, -18.5, 2.6), size=(3.4, 0.1, 0.8), color=(0.15, 0.35, 0.15), tsize=0.4)
        for x in (-1.6, 3.2): box((0.15, 0.15, 3.0), (0.3, 0.3, 0.32), (x, -18.5, 1.5))
        it1 = bubble("CALLED A GOOSE\nA BITCH (x2)", (-1.6, 0.0, 1.6), col=RED, w=2.8, h=0.9, ts=0.26); appear_at(it1, f(0.5))
        it2 = bubble("STOLE THE\nGOOD PEN", (3.2, -5.0, 1.6), col=RED, w=2.4, h=0.9, ts=0.26); appear_at(it2, f(0.7))
        caps3("THE NAUGHTY\nLIST", "CALLED A GOOSE\nA BITCH, TWICE", "THE SHAMELESS\nBASTARD", (RED, WHITE, GOLD), cuts=(0.3, 0.68))
        cam_key(c, 1, (1.5, 6.0, 4.0), (0.5, 12.0, 2.4), lens=28); cam_key(c, f(0.35), (4.0, 6.0, 6.0), (0.8, 2.0, 0.0), lens=24)
        cam_key(c, N, (4.5, -1.0, 6.0), (0.8, -10.0, 0.0), lens=24)

    elif name == "sack":
        mall()
        B = bear((0, 13.6, 1.0), 0, s=0.9)
        Sk = sack((-1.6, 12.0, 0.35), s=1.0)
        D = dale((-1.6, 11.0, 0.35), 0)
        walk(D, 1, f(0.15), (0, 11.0, 0.35), (-1.6, 11.0, 0.35), step=6)
        K(D["torso"], "rotation_euler", f(0.3), (0, 0, 0)); K(D["torso"], "rotation_euler", f(0.4), (R(-60), 0, 0))
        # swallowed: Dale shrinks into the sack opening
        K(D["root"], "location", f(0.55), (-1.6, 11.0, 0.35)); K(D["root"], "location", f(0.65), (-1.6, 12.0, 1.4))
        K(D["root"], "scale", f(0.55), (1, 1, 1)); K(D["root"], "scale", f(0.65), (0, 0, 0))
        K(Sk["bag"], "scale", f(0.62), (1.4, 1.2, 1.3)); K(Sk["bag"], "scale", f(0.68), (2.0, 1.7, 1.6)); K(Sk["bag"], "scale", f(0.76), (1.4, 1.2, 1.3))
        g = text("*GULP*", 0.5, INK, (-1.6, 11.0, 3.0), extrude=0.04); appear_at(g, f(0.66))
        bb = bubble("\"CAN I LOOK\nIN THE SACK?\"", (-1.0, 10.0, 3.4), w=2.8, h=0.9, ts=0.28); appear_at(bb, f(0.05)); hide_from(bb, f(0.35))
        caps3("\"CAN I LOOK\nIN THE SACK?\"", "IT SWALLOWS\nHIM WHOLE", "ASS AND ALL", (WHITE, SACK, RED), cuts=(0.3, 0.6))
        cam_key(c, 1, (2.6, 5.6, 2.8), (-1.2, 11.6, 1.6), lens=28); cam_key(c, N, (2.0, 6.6, 2.6), (-1.6, 12.0, 1.4), lens=30)

    elif name == "inside":
        lost_world()
        D = dale((0, 0, 0), 0)
        K(D["root"], "location", 1, (0, 0, 6.0)); K(D["root"], "location", f(0.15), (0, 0, 0))
        expr(D, f(0.15), eyes="wide", mouth="open")
        caps3("EVERY LOST\nTHING", "EVERY LEFT SOCK,\nEVERY REMOTE", "LIKE GODDAMN\nMOUNTAINS", (GOLD, WHITE, (0.8, 0.6, 1.0)), cuts=(0.3, 0.62))
        cam_key(c, 1, (1.5, -5.0, 2.0), (0, 2.0, 2.0), lens=26); cam_key(c, f(0.4), (0.0, -7.0, 2.4), (0, 10.0, 3.0), lens=22)
        cam_key(c, N, (0.0, -9.0, 4.0), (0, 20.0, 5.0), lens=20)

    elif name == "since1996":
        lost_world()
        kt = key_throne((0, 6.0, 0))
        Kg = lost_king((0, 5.6, 0.9), 0)
        for lp in Kg["legs"]: lp.rotation_euler = (R(85), 0, 0)
        D = dale((1.8, 2.0, 0), 140)
        s96 = sign("LOST AT THIS MALL\nIN 1996", (-2.6, 5.0, 3.6), size=(3.4, 0.1, 1.1), color=(0.95, 0.9, 0.3), tcol=INK, tsize=0.3, rot=(0, 0, R(10)))
        appear_at(s96, f(0.1))
        fo = text("40", 1.0, GOLD, (2.4, 5.0, 3.6), extrude=0.05); appear_at(fo, f(0.5))
        caps3("LOST AT THIS\nMALL IN 1996", "HE'S FORTY,\nHE RUNS THE PLACE", "NOT LEAVING\nFOR SHIT", ((0.95, 0.9, 0.3), WHITE, RED), cuts=(0.35, 0.65))
        cam_key(c, 1, (0.0, -3.0, 2.4), (0, 5.6, 2.4), lens=28); cam_key(c, N, (0.4, -1.4, 2.6), (0, 5.6, 2.6), lens=32)

    elif name == "throne":
        lost_world()
        kt = key_throne((0, 6.0, 0))
        Kg = lost_king((0, 5.6, 0.9), 0)
        for lp in Kg["legs"]: lp.rotation_euler = (R(85), 0, 0)
        arms(Kg, 1, l=(20, 30), r=(20, 30))
        gm = text("GRANDMA'S\nGLASSES", 0.3, GOLD, (1.6, 5.0, 4.2), extrude=0.03); appear_at(gm, f(0.5))
        sm = text("*SMUG*", 0.35, RED, (-1.4, 5.0, 3.0), extrude=0.03); appear_at(sm, f(0.78))
        caps3("A THRONE OF\nCAR KEYS", "A CROWN OF\nREADING GLASSES", "SMUG\nLITTLE PRICK", (STEEL, GOLD, RED), cuts=(0.3, 0.68))
        cam_key(c, 1, (0.0, 2.0, 1.2), (0, 5.8, 1.0), lens=30); cam_key(c, f(0.45), (0.0, 3.2, 3.0), (0, 5.6, 3.1), lens=34)
        cam_key(c, N, (0.0, 3.6, 3.2), (0, 5.6, 3.2), lens=40)

    elif name == "finds":
        lost_world()
        D = dale((0, 2.0, 0), 0)
        arms(D, f(0.05), r=(70, 0))
        kn = empty("knife", D["hands"][1], (0, -0.1, 0)); box((0.1, 0.4, 0.12), (0.6, 0.1, 0.1), (0, 0, 0), kn); box((0.04, 0.35, 0.08), STEEL, (0, -0.35, 0.02), kn)
        jk = empty("jacket", None, (-1.4, 2.2, 1.6))
        box((1.0, 0.3, 1.1), (0.1, 0.2, 0.5), (0, 0, 0), jk); for_ = [box((0.3, 0.3, 0.9), WHITE, (sx * 0.6, 0, 0.05), jk) for sx in (-1, 1)]
        text("D", 0.5, GOLD, (-0.25, -0.17, 0.15), jk, extrude=0.03)
        appear_at(jk, f(0.35))
        pb = empty("pbox", None, (1.4, 2.2, 1.2))
        box((1.1, 0.8, 0.8), (0.95, 0.95, 0.95), (0, 0, 0), pb); box((1.12, 0.82, 0.15), (0.3, 0.6, 0.95), (0, 0, 0.3), pb)
        text("PATIENCE", 0.2, INK, (0, -0.42, -0.05), pb, extrude=0.01); text("NEW IN BOX", 0.12, RED, (0, -0.42, -0.25), pb, extrude=0.01)
        appear_at(pb, f(0.65))
        expr(D, f(0.65), eyes="wide", mouth="open")
        caps3("HIS GOOD\nPOCKETKNIFE", "HIS LETTER\nJACKET", "HIS WHOLE GODDAMN\nPATIENCE", (STEEL, (0.4, 0.55, 1.0), GOLD), cuts=(0.3, 0.6))
        cam_key(c, 1, (0.6, -2.0, 2.4), (0.2, 2.0, 1.8), lens=30); cam_key(c, N, (0.0, -3.0, 2.4), (0.0, 2.0, 1.6), lens=28)

    elif name == "napkin":
        lost_world()
        kt = key_throne((0, 6.0, 0))
        Kg = lost_king((0, 5.6, 0.9), 0)
        for lp in Kg["legs"]: lp.rotation_euler = (R(85), 0, 0)
        D = dale((0.9, 3.6, 0), 160)
        arms(D, f(0.35), r=(80, 0))
        nap = empty("nap", None, (0.6, 4.2, 1.8)); box((0.6, 0.02, 0.5), WHITE, (0, 0, 0), nap)
        text("MOM", 0.12, INK, (0, -0.02, 0.1), nap, rot=(R(90), 0, 0), extrude=0.005); text("555-0142", 0.1, INK, (0, -0.02, -0.08), nap, rot=(R(90), 0, 0), extrude=0.005)
        appear_at(nap, f(0.4))
        nl = bubble("\"NOTHING LEAVES\nTHE SACK\"", (-1.6, 5.0, 4.4), w=3.0, h=0.9, ts=0.28); appear_at(nl, f(0.03)); hide_from(nl, f(0.35))
        cry(Kg, f(0.62), N); expr(Kg, f(0.62), eyes="closed", mouth="huge")
        bw = text("*BAWLS*", 0.4, (0.4, 0.7, 1.0), (1.6, 5.0, 3.8), extrude=0.03); appear_at(bw, f(0.66))
        caps3("NOTHING LEAVES\nTHE SACK", "MOM'S PHONE\nNUMBER", "BAWLS HIS\nDAMN EYES OUT", (WHITE, GOLD, (0.4, 0.7, 1.0)), cuts=(0.35, 0.6))
        cam_key(c, 1, (-1.0, 0.0, 2.6), (0.0, 5.0, 2.4), lens=28); cam_key(c, f(0.58), (-0.6, 0.6, 2.6), (0.3, 4.6, 2.0), lens=32)
        cam_key(c, f(0.6), (0.0, 2.4, 3.0), (0, 5.6, 2.9), lens=34, kind="CONSTANT"); cam_key(c, N, (0.0, 2.8, 3.0), (0, 5.6, 2.9), lens=38)

    elif name == "crawl":
        mall()
        B = bear((0, 13.6, 1.0), 0, s=0.9)
        Sk = sack((-1.6, 12.0, 0.35), s=1.0)
        D = dale((0, 12.6, 1.25), 0)
        for lp in D["legs"]: lp.rotation_euler = (R(85), 0, 0)
        K(D["root"], "location", 1, (-1.6, 12.0, 1.6)); K(D["root"], "scale", 1, (0, 0, 0))
        K(D["root"], "scale", f(0.1), (0.2, 0.2, 0.2)); K(D["root"], "location", f(0.1), (-1.6, 12.0, 1.6))
        K(D["root"], "scale", f(0.25), (1, 1, 1)); K(D["root"], "location", f(0.3), (0, 12.6, 1.25))
        rnd = random.Random(4)
        for k in range(26):
            sock((rnd.uniform(-0.45, 0.45), rnd.uniform(-0.5, -0.3), rnd.uniform(-0.6, 1.2)), rnd.choice(SOCKCOLS), s=0.7,
                 parent=D["torso"], rot=(rnd.uniform(0, 3), rnd.uniform(0, 3), rnd.uniform(0, 3)))
        Pr = parrot((3.0, 9.2, 2.0), 210, s=0.9); tripod_cam((3.0, 9.2, 0), 210)
        squawk(Pr, f(0.35), N - 2, rate=3)
        names = ["\"SOCK!\"", "\"SOCK!\"", "\"ARGYLE!\"", "\"SOCK!\""]
        for k, nm in enumerate(names):
            b = bubble(nm, (3.0, 8.6, 3.6), col=RED, w=1.8, h=0.6, ts=0.3, rot=210)
            appear_at(b, f(0.38 + k * 0.15));
            if k < len(names) - 1: hide_from(b, f(0.38 + (k + 1) * 0.15))
        caps3("CRAWLS OUT THE\nDRAWSTRING", "FORTY SOCKS\nSTUCK TO HIM", "ANNOUNCES EVERY\nSINGLE ONE", (SACK, WHITE, PRED), cuts=(0.3, 0.55))
        cam_key(c, 1, (1.2, 6.6, 2.6), (-0.8, 12.4, 2.0), lens=28); cam_key(c, N, (1.6, 7.4, 3.0), (0.4, 12.4, 2.4), lens=28)

    elif name == "shift":
        mall()
        B = bear((0, 13.6, 1.0), 0, s=0.9)
        D = dale((0, 12.6, 1.25), 0)
        for lp in D["legs"]: lp.rotation_euler = (R(85), 0, 0)
        rnd = random.Random(5)
        for k in range(14):
            sock((rnd.uniform(-0.45, 0.45), -0.45, rnd.uniform(-0.5, 1.1)), rnd.choice(SOCKCOLS), s=0.7, parent=D["torso"], rot=(rnd.uniform(0, 3), 0, rnd.uniform(0, 3)))
        # shove
        K(B["arms"][0], "rotation_euler", f(0.15), (0, 0, 0)); K(B["arms"][0], "rotation_euler", f(0.2), (R(-90), 0, 0))
        K(D["root"], "location", f(0.16), (0, 12.6, 1.25)); K(D["root"], "location", f(0.26), (0.4, 10.6, 0.35))
        K(D["root"], "rotation_euler", f(0.16), (0, 0, 0)); K(D["root"], "rotation_euler", f(0.26), (R(-80), 0, 0))
        # hat off
        K(B["hat"], "location", f(0.32), (0, 0, 0)); K(B["hat"], "location", f(0.4), (1.4, -0.6, -1.4))
        # bear gets up and walks to the exit at the left
        K(B["root"], "location", f(0.42), (0, 13.6, 1.0)); K(B["root"], "location", f(0.5), (-1.5, 12.0, 0.35))
        for l in B["legs"]: K(l, "rotation_euler", f(0.42), (R(85), 0, 0)); K(l, "rotation_euler", f(0.5), (0, 0, 0))
        K(B["torso"], "location", f(0.5), (0, 0.2, 0.95)); K(B["torso"], "location", f(0.52), (0, 0, 0.95))
        K(B["root"], "rotation_euler", f(0.5), (0, 0, 0)); K(B["root"], "rotation_euler", f(0.54), (0, 0, R(-90)))
        K(B["root"], "location", f(0.54), (-1.5, 12.0, 0.35)); K(B["root"], "location", f(0.92), (-9.0, 12.0, 0.0))
        ex = empty("exitdoor", None, (-9.5, 12.0, 0))
        box((0.2, 2.4, 3.4), (0.3, 0.3, 0.32), (0, 0, 1.7), ex); box((0.25, 1.9, 3.0), (0.9, 0.95, 1.0), (0, 0, 1.5), ex)
        sign("EXIT", (-9.3, 12.0, 3.9), size=(0.1, 1.4, 0.5), color=RED, tsize=0.3, rot=(0, 0, R(-90)))
        for k in range(20): ball((0.08, 0.08, 0.08), WHITE, (-9.8, 11.0 + k * 0.1, 0.4 + (k * 37 % 30) / 10.0))
        caps3("SHIFT'S OVER", "HAT OFF,\nOUT THE EXIT", "NOT ONE\nSINGLE DAMN", (RED, WHITE, GOLD), cuts=(0.3, 0.55))
        cam_key(c, 1, (3.0, 5.0, 3.4), (0, 12.0, 1.8), lens=26); cam_key(c, f(0.5), (2.0, 4.0, 3.4), (-1.5, 12.0, 1.8), lens=24)
        cam_key(c, N, (-1.0, 3.6, 3.4), (-7.0, 12.0, 1.8), lens=26)

    elif name == "sign15":
        mall()
        th_sign = empty("bsign", None, (0, 11.0, 0.35))
        box((0.08, 0.08, 1.3), INK, (-0.7, 0, 0.65), th_sign); box((0.08, 0.08, 1.3), INK, (0.7, 0, 0.65), th_sign)
        pnl = empty("pnl", th_sign, (0, 0, 1.6))
        box((2.0, 0.08, 1.0), WHITE, (0, 0, 0), pnl)
        text("SANTA IS IN!", 0.28, RED, (0, -0.05, 0), pnl, extrude=0.01)
        text("BACK IN\n15 MINUTES", 0.26, INK, (0, 0.05, 0.1), pnl, rot=(R(90), 0, R(180)), extrude=0.01)
        K(pnl, "rotation_euler", f(0.2), (0, 0, 0)); K(pnl, "rotation_euler", f(0.32), (0, 0, R(180)))
        Pp = possum((0.8, 10.4, 0.35), -10, s=1.0)
        K(Pp["root"], "location", f(0.4), (0.8, 10.4, 0.35)); K(Pp["root"], "location", f(0.5), (0.0, 10.95, 2.05))
        K(Pp["root"], "rotation_euler", f(0.4), (0, 0, R(-10))); K(Pp["root"], "rotation_euler", f(0.5), (0, 0, 0))
        play_dead(Pp, f(0.55))
        lz = text("*LAZY*", 0.4, RED, (1.6, 10.6, 3.4), extrude=0.03); appear_at(lz, f(0.7))
        ks = kid_line(6, x0=0.0, y0=6.0, dy=0.8, seed=31)
        for P_ in ks[:3]: cry(P_, f(0.35), N); expr(P_, f(0.35), mouth="huge")
        caps3("BACK IN\n15 MINUTES", "PLAYS DEAD\nRIGHT ON TOP", "THE LAZY\nBASTARD", (WHITE, PGREY, RED), cuts=(0.33, 0.66))
        cam_key(c, 1, (0.4, 6.4, 2.4), (0, 11.0, 2.0), lens=30); cam_key(c, N, (0.2, 7.6, 2.6), (0, 11.0, 2.2), lens=34)

    elif name == "photo":
        mall()
        fr_ = empty("photo", None, (0, 9.0, 3.0))
        box((4.4, 0.1, 3.4), WHITE, (0, 0.06, 0), fr_); box((4.0, 0.1, 3.0), (0.55, 0.75, 0.9), (0, 0.0, 0), fr_)
        # bear in the photo
        pb = bear((0.9, 8.4, 1.3), 0, s=0.6, hat=False)
        bh = bird_hand(None, (1.8, 8.1, 3.2), s=1.0)
        pd = dale((-0.8, 8.4, 1.4), 0); pd["root"].scale = (0.75, 0.75, 0.75)
        rnd = random.Random(6)
        for k in range(16):
            sock((rnd.uniform(-0.45, 0.45), -0.45, rnd.uniform(-0.5, 1.1)), rnd.choice(SOCKCOLS), s=0.7, parent=pd["torso"], rot=(rnd.uniform(0, 3), 0, rnd.uniform(0, 3)))
        pd2 = person("tears_d", hat="dale"); pd2["root"].scale = (0, 0, 0)
        for s_ in (-1, 1): box((0.08, 0.06, 0.5), (0.3, 0.65, 1.0), (s_ * 0.2, -0.42, 0.05), pd["neck"])
        expr(pd, 1, eyes="closed", mouth="open")
        K(fr_, "scale", 1, (0.3, 0.3, 0.3)); K(fr_, "scale", f(0.12), (1, 1, 1))
        Pr = parrot((3.4, 7.0, 0.8), 200, s=0.9)
        squawk(Pr, f(0.65), N - 2, rate=3)
        pr = text("$25", 1.0, GOLD, (-3.0, 7.6, 5.2), extrude=0.06); appear_at(pr, f(0.68))
        caps3("COVERED IN\nSOCKS, CRYING", "THE BEAR\nFLIPPING THE BIRD", "TWENTY-FIVE\nBUCKS", (WHITE, FUR, GOLD), cuts=(0.3, 0.62))
        cam_key(c, 1, (0, 1.0, 3.2), (0, 9.0, 3.0), lens=26); cam_key(c, N, (0.4, 2.2, 3.3), (0.2, 9.0, 3.1), lens=28)

    elif name == "backofline":
        mall()
        ks = kid_line(10, x0=0.0, y0=2.0, dy=0.9, seed=1)
        B = bear((0, 13.6, 1.0), 0, s=0.9)
        D = dale((2.5, 8.0, 0), 180)
        walk(D, 1, f(0.6), (2.5, 8.0, 0), (0.0, 0.4, 0), step=6)
        face(D, 200, 1); face(D, 180, f(0.62))
        for k in range(3):
            ph = empty("ph%d" % k, D["hands"][1 if k else 0], (0.15 * k, -0.15, 0.05 * k)); box((0.5, 0.03, 0.4), WHITE, (0, 0, 0), ph); box((0.42, 0.04, 0.32), (0.55, 0.75, 0.9), (0, -0.01, 0), ph)
        lst = empty("wl", None, (0.9, 0.0, 2.8)); box((0.7, 0.02, 1.2), PAPER, (0, 0, 0), lst)
        text("MY LIST", 0.13, RED, (0, -0.02, 0.45), lst, rot=(R(90), 0, 0), extrude=0.005)
        for k in range(6): box((0.5, 0.03, 0.03), INK, (0, -0.02, 0.25 - k * 0.12), lst)
        appear_at(lst, f(0.7))
        x3 = text("x3", 0.5, GOLD, (-1.0, 0.4, 2.8), extrude=0.04); appear_at(x3, f(0.2)); hide_from(x3, f(0.55))
        caps3("BUYS THREE\nCOPIES", "BACK OF\nTHE LINE", "HIS GODDAMN\nLIST", (GOLD, WHITE, RED), cuts=(0.3, 0.6))
        cam_key(c, 1, (4.0, -1.0, 3.0), (1.6, 6.0, 1.6), lens=28); cam_key(c, f(0.65), (2.4, -3.0, 2.6), (0.2, 3.0, 1.6), lens=28)
        cam_key(c, N, (2.6, -5.0, 3.4), (0, 6, 1.2), lens=26)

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
