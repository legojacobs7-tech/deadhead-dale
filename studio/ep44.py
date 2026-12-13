"""Episode 44: Make a Copy (random pick 2026-12-11-C)."""
import sys, random, math
sys.path.insert(0, "/home/claude/deadhead-dale/studio")

S = ["Dale's at the hardware store in Muncie, getting a spare key made for his front door.",
     "The key guy is a beaver in a red apron, and he sniffs Dale's key first, like a goddamn wine expert.",
     "The machine screams, sparks fly everywhere, and out comes a perfect copy, except it's got a little mustache and it's already talking shit.",
     "The copy says the original is a fat, lazy piece of brass that's been opening the wrong door for years, the dumb bastard.",
     "Dale asks for one more, just as a backup, and out comes a key that's even meaner, the jagged little asshole.",
     "By key six, they've formed a gang on the counter, and they jingle at Dale like it's a goddamn threat.",
     "The beaver says the machine has never done this before, and nervously chews through a whole broom handle.",
     "Then Dale leans on the counter, his sleeve catches, and the machine sucks him in, the hungry bitch.",
     "Out the other side comes a second Dale. Same mustache, same plaid, but thinner and cooler, the smug prick.",
     "Copy Dale walks straight to aisle nine and picks the right screw on the first fucking try. Dale's been hunting that screw for a month.",
     "Then the machine copies the copy, and that Dale's wearing sunglasses, and he copies himself, and pretty soon there's forty Dales, each one cooler and skinnier than the last.",
     "The last one looks like a cologne ad, all jawline and no belly, and the cashier, Linda, drops her whole damn register.",
     "The Dales take over the store: one's restocking mulch, one's flirting with Linda, one's doing donuts on a forklift for no goddamn reason.",
     "Then the cologne-ad Dale says there can only be one guy with the key to that front door, and forty Dales turn and look at the original, real slow.",
     "Dale runs. Forty Dales chase him through garden supply and the plumbing aisle, the slowest chase in history, because they all got his shitty knees.",
     "The beaver yanks the plug out of the wall, and all forty Dales fold up like cheap lawn chairs, back into one fat, sweaty, original pile of Dale.",
     "All that's left on the counter is one little key with a mustache, who says, the hell you looking at.",
     "Dale pays three-forty, drives home, sticks it in the lock, and it won't turn, it just laughs at him, so he gets back in the damn truck."]

SHOTS = [(i, n) for i, n in enumerate(['store', 'beaver', 'machine', 'copytalk', 'meaner', 'gang', 'broom', 'sucked', 'copydale',
                                        'screw', 'forty', 'cologne', 'takeover', 'turn', 'chase', 'plug', 'littlekey', 'home'])]

SFX = {"store": [(0.05, "steps", 0.4), (0.55, "ding", 0.25)],
       "beaver": [(0.2, "squeak", 0.35), (0.55, "sneeze", 0.0)],
       "machine": [(0.05, "keycut", 0.9), (0.6, "boing", 0.3)],
       "copytalk": [(0.15, "laugh", 0.25), (0.85, "scratch", 0.3)],
       "meaner": [(0.1, "keycut", 0.8), (0.6, "growl", 0.4)],
       "gang": [(0.3, "keyjingle", 0.8), (0.7, "keyjingle", 0.8)],
       "broom": [(0.35, "gnaw", 0.8), (0.7, "splinter", 0.5)],
       "sucked": [(0.35, "grind", 0.35), (0.5, "sackgulp", 0.8)],
       "copydale": [(0.05, "keycut", 0.6), (0.4, "tada", 0.3)],
       "screw": [(0.1, "steps", 0.35), (0.5, "cha", 0.35), (0.85, "rimshot", 0.3)],
       "forty": [(0.1, "keycut", 0.5), (0.35, "boing", 0.3), (0.6, "boing", 0.3), (0.85, "crowd", 0.4)],
       "cologne": [(0.1, "whoosh", 0.3), (0.3, "kiss", 0.3), (0.65, "registerdrop", 0.9)],
       "takeover": [(0.05, "thud", 0.35), (0.35, "kiss", 0.3), (0.65, "forklift", 0.9)],
       "turn": [(0.45, "scratch", 0.35), (0.65, "gasp", 0.4)],
       "chase": [(0.1, "steps", 0.4), (0.5, "kneepop", 0.7), (0.75, "kneepop", 0.7)],
       "plug": [(0.1, "bulbpop", 0.5), (0.35, "chairfold", 0.8), (0.75, "splat", 0.35)],
       "littlekey": [(0.2, "keyjingle", 0.4), (0.7, "slide", 0.3)],
       "home": [(0.05, "cha", 0.3), (0.4, "laugh", 0.4), (0.75, "slam", 0.4), (0.9, "horn", 0.3)]}
for _k in list(SFX):
    SFX[_k] = [x for x in SFX[_k] if x[2] > 0]

INK = (0.08, 0.08, 0.1); GOLD = (0.95, 0.75, 0.15); RED = (0.85, 0.12, 0.1); BLUE = (0.2, 0.35, 0.8)
BRASS = (0.85, 0.65, 0.2); BEAV = (0.45, 0.28, 0.12); BEAVD = (0.3, 0.18, 0.08); ORANGE = (0.95, 0.45, 0.05)
YEL = (0.98, 0.8, 0.1); GRAY = (0.55, 0.55, 0.58); GREEN = (0.15, 0.55, 0.3); PINK = (0.95, 0.5, 0.65)
LINDAH = (0.85, 0.55, 0.2); MUL = (0.4, 0.26, 0.12)


def build(name, N):
    import bpy
    from kit import (reset, person, cam_key, arms, walk, expr, talk, face, appear_at, hide_from, K, box, ball, mat,
                     cyl, cone, plane, text, empty, R, WHITE, BLACK, SKIN, BOOT, BROWN, MOUTH, PLAID, sign, confetti,
                     sparks, store_interior, shelf_unit, screw, forklift, semi, outdoor)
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

    # ---------------------------------------------------------------- characters / props
    def dale(loc=(0, 0, 0), rot=0, skinny=0.0, shades=False, name="dale"):
        D = person(name, belly=skinny < 0.2); D["root"].location = loc; face(D, rot)
        if skinny > 0:
            D["root"].scale = (1 - 0.35 * skinny, 1 - 0.3 * skinny, 1 + 0.08 * skinny)
        if shades:
            box((0.64, 0.05, 0.13), BLACK, (0, -0.42, 0.42), D["neck"])
        return D

    def linda(loc, rot=0):
        L = person("linda", shirt=(0.2, 0.5, 0.75), pants=(0.25, 0.25, 0.3), hat=None, belly=False, mustache=False,
                   hair=LINDAH, apron=ORANGE)
        box((0.9, 0.5, 0.9), LINDAH, (0, 0.18, 0.3), L["neck"])
        L["root"].location = loc; face(L, rot)
        return L

    def beaver(loc, rot=0, s=1.0):
        g = empty("beaver", None, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s, s, s)
        body = empty("bbody", g, (0, 0, 0))
        ball((0.95, 0.85, 1.1), BEAV, (0, 0, 0.6), body)
        box((0.7, 0.05, 0.85), RED, (0, -0.44, 0.6), body)                     # red apron
        text("KEYS", 0.16, WHITE, (0, -0.48, 0.75), body, extrude=0.01)
        tail = box((0.6, 0.9, 0.12), BEAVD, (0, 0.75, 0.12), g, rot=(R(-12), 0, 0))
        hd = empty("bhead", body, (0, 0, 1.3))
        ball((0.75, 0.7, 0.65), BEAV, (0, 0, 0), hd)
        ball((0.42, 0.3, 0.3), (0.6, 0.42, 0.25), (0, -0.3, -0.08), hd)
        ball((0.14, 0.1, 0.1), BLACK, (0, -0.45, 0.02), hd)
        teeth = empty("teeth", hd, (0, -0.42, -0.2))
        for x in (-0.05, 0.05): box((0.09, 0.04, 0.16), WHITE, (x, 0, 0), teeth)
        eyes = [ball((0.08, 0.05, 0.1), BLACK, (x, -0.32, 0.14), hd) for x in (-0.16, 0.16)]
        for x in (-0.25, 0.25): ball((0.14, 0.08, 0.14), BEAVD, (x, 0, 0.3), hd)
        armsl = []
        for sx in (-1, 1):
            a_ = empty("ba", body, (sx * 0.42, -0.1, 0.9)); box((0.16, 0.16, 0.45), BEAV, (0, 0, -0.2), a_)
            ball((0.13, 0.13, 0.13), BEAVD, (0, 0, -0.45), a_); armsl.append(a_)
        return dict(root=g, body=body, head=hd, teeth=teeth, arms=armsl)

    def key(loc, s=0.5, rot=0, faced=False, mustache=False, jag=0, parent=None, col=BRASS, shades=False):
        g = empty("key", parent, loc); g.scale = (s, s, s); g.rotation_euler = (0, 0, R(rot))
        hdk = cyl(0.42, 0.1, col, (0, 0, 1.25), g, rot=(R(90), 0, 0), verts=12)
        cyl(0.12, 0.12, (0.3, 0.3, 0.3), (0, 0, 1.45), g, rot=(R(90), 0, 0), verts=8)
        box((0.2, 0.08, 0.95), col, (0, 0, 0.45), g)
        for k in range(4):
            if jag:
                cone(0.1, 0, 0.35 + 0.1 * (k % 2), col, (0.17, 0, 0.12 + k * 0.2), g, rot=(0, R(90), 0), verts=4)
            else:
                box((0.18, 0.08, 0.1 + 0.06 * (k % 2)), col, (0.15, 0, 0.12 + k * 0.2), g)
        out = dict(root=g)
        if faced:
            for x in (-0.14, 0.14): box((0.08, 0.05, 0.1), BLACK, (x, -0.08, 1.32), g)
            if jag:
                for x in (-0.14, 0.14): box((0.14, 0.05, 0.03), BLACK, (x, -0.08, 1.42), g, rot=(0, R(-25 if x < 0 else 25), 0))
            m = box((0.18, 0.05, 0.04), MOUTH, (0, -0.08, 1.08), g); m["_s"] = (0.18, 0.05, 0.04); out["mouth"] = m
            if shades: box((0.44, 0.06, 0.11), BLACK, (0, -0.09, 1.32), g)
        if mustache:
            box((0.36, 0.07, 0.08), BROWN, (0, -0.09, 1.18), g)
        return out

    def machine(loc, parent=None):
        g = empty("mach", parent, loc)
        box((1.3, 0.8, 0.7), (0.35, 0.4, 0.5), (0, 0, 0.35), g)
        whl = empty("wheel", g, (0.15, -0.1, 0.9)); cyl(0.32, 0.1, GRAY, (0, 0, 0), whl, rot=(R(90), 0, 0), verts=12)
        box((0.08, 0.05, 0.55), (0.9, 0.9, 0.9), (0.0, -0.06, 0.0), whl)
        box((0.4, 0.3, 0.2), INK, (-0.4, -0.2, 0.8), g)
        box((0.5, 0.5, 0.06), (0.75, 0.75, 0.78), (0.4, -0.55, 0.05), g)
        sign("KEYS\nCUT HERE", (0, 0.45, 1.3), size=(1.1, 0.06, 0.55), color=YEL, tcol=INK, tsize=0.17, parent=g)
        return dict(root=g, wheel=whl)

    def sparks(f0, f1, center, n=24, seed=1, color=(1, 0.8, 0.1), spread=1.2, size=0.05):
        from mathutils import Vector
        rnd = random.Random(seed); c_ = Vector(center)
        for i in range(n):
            o = box((size, size, size), color, c_); s0 = tuple(o.scale)
            d = Vector((rnd.uniform(-1, 1), rnd.uniform(-0.6, 0.3), rnd.uniform(0.2, 1.2))).normalized() * rnd.uniform(0.5, spread)
            st = f0 + int((f1 - f0) * rnd.random() * 0.6)
            K(o, "scale", 1, (0, 0, 0), "CONSTANT"); K(o, "scale", st, s0, "CONSTANT")
            K(o, "location", st, tuple(c_), "LINEAR")
            e = c_ + d; e.z = max(TOP + 0.02, e.z - 0.4)
            K(o, "location", st + 10, tuple(e), "LINEAR"); K(o, "scale", st + 11, (0, 0, 0), "CONSTANT")

    def spin(o, f0, f1, speed=40):
        for fr in range(f0, f1 + 1, 2): K(o, "rotation_euler", fr, (0, R(fr * speed), 0), "LINEAR")

    TOP = 1.28   # counter top height

    def counter_set():
        reset((0.9, 0.9, 0.85))
        store_interior(label="HARDWARE")
        cnt = box((5.0, 1.0, 1.2), (0.82, 0.62, 0.38), (0, -1.0, 0.6))
        box((5.2, 1.1, 0.08), (0.3, 0.3, 0.32), (0, -1.0, 1.24))
        box((5.0, 0.05, 0.25), ORANGE, (0, -1.52, 1.0))
        sign("KEY CUTTING", (0, -0.6, 3.6), size=(2.6, 0.1, 0.6), color=ORANGE, tcol=WHITE, tsize=0.32)
        M = machine((1.4, -0.9, 1.28))
        return M

    def rot_bob(o, f0, f1, amp=12, rate=4, seed=0):
        for k, fr in enumerate(range(f0, f1, rate)):
            K(o, "rotation_euler", fr, (0, R(amp if (k + seed) % 2 else -amp), 0))


    # ---------------------------------------------------------------- shots
    if name == "store":
        reset((0.62, 0.78, 0.95)); outdoor()
        from kit import storefront
        storefront((0, 10, 0), label="HARDWARE")
        sign("MUNCIE, IN", (-6.5, 8.0, 1.2), size=(2.6, 0.12, 0.8), color=GREEN, tcol=WHITE, tsize=0.32)
        box((0.15, 0.15, 1.2), BROWN, (-6.5, 8.05, 0.6))
        sm = semi((9.0, 2.0, 0), rot=0, trailer=False)
        D = dale((4.0, 0.0, 0), 160)
        walk(D, 1, f(0.85), (4.0, 0.0, 0), (0.0, 9.6, 0), step=6)
        k_ = key((0.6, 0, 0), s=0.3, parent=D["hands"][1]); k_["root"].rotation_euler = (R(90), 0, 0)
        caps3("HARDWARE STORE", "MUNCIE", "A SPARE KEY FOR\nHIS FRONT DOOR", (ORANGE, (0.5, 0.8, 1.0), GOLD), cuts=(0.3, 0.55))
        cam_key(c, 1, (0.5, -6.0, 2.2), (3.0, 2.0, 1.8), lens=28); cam_key(c, N, (0.8, 3.0, 2.2), (0.0, 9.6, 2.0), lens=30)

    elif name == "beaver":
        M = counter_set()
        B = beaver((-0.4, -0.3, 0.35), 0, s=1.25)
        box((1.2, 1.0, 0.3), (0.4, 0.4, 0.42), (-0.6, -0.2, 0.15))
        K_ = key((0, -0.45, -0.38), s=0.35, parent=B["arms"][0])
        K(B["arms"][0], "rotation_euler", 1, (R(-20), 0, 0)); K(B["arms"][0], "rotation_euler", f(0.3), (R(-120), R(20), 0))
        for k, fr in enumerate(range(f(0.35), f(0.8), 5)):
            K(B["head"], "location", fr, (0, -0.06 if k % 2 else 0, 1.3))
        sn = text("*SNIFF*", 0.3, WHITE, (0.6, -1.6, 2.9), extrude=0.03); appear_at(sn, f(0.35)); hide_from(sn, f(0.6))
        nt = bubble("NOTES OF\nBRASS... AND\nREGRET", (1.2, -1.4, 3.2), col=BEAVD, w=2.0, h=1.0, ts=0.22); appear_at(nt, f(0.62))
        caps3("THE KEY GUY", "A BEAVER IN\nA RED APRON", "LIKE A GODDAMN\nWINE EXPERT", (WHITE, RED, GOLD), cuts=(0.2, 0.5))
        cam_key(c, 1, (-0.2, -5.0, 2.4), (-0.3, -0.3, 2.1), lens=30); cam_key(c, N, (-0.3, -3.4, 2.3), (-0.4, -0.3, 2.3), lens=34)

    elif name == "machine":
        M = counter_set()
        spin(M["wheel"], 1, f(0.6), 50)
        sparks(f(0.05), f(0.55), (1.55, -1.1, TOP + 0.9), n=40, seed=4, spread=2.2)
        Kc = key((1.8, -1.45, TOP + 0.05), s=0.3, faced=True, mustache=True)
        appear_at(Kc["root"], f(0.5))
        mouth_go(Kc["mouth"], f(0.75), N, rate=3, amt=3)
        sc = text("SCREEEE!", 0.45, RED, (0.6, -1.8, 3.2), extrude=0.03); appear_at(sc, f(0.05)); hide_from(sc, f(0.45))
        ts = text("blah blah\nblah", 0.16, WHITE, (2.25, -1.6, 2.0), extrude=0.01); appear_at(ts, f(0.78))
        caps3("THE MACHINE\nSCREAMS", "A PERFECT COPY...\nWITH A MUSTACHE", "ALREADY TALKING\nSHIT", (WHITE, GOLD, RED), cuts=(0.35, 0.72))
        cam_key(c, 1, (0.2, -5.2, 2.6), (1.4, -0.9, 1.9), lens=30); cam_key(c, f(0.45), (0.6, -4.6, 2.4), (1.5, -1.1, 1.8), lens=32)
        cam_key(c, N, (1.7, -2.8, 1.85), (1.8, -1.45, 1.7), lens=40)

    elif name == "copytalk":
        M = counter_set()
        Kc = key((0.2, -1.3, TOP), s=0.45, faced=True, mustache=True)
        Ko = key((-0.6, -1.3, TOP), s=0.45, rot=10)
        mouth_go(Kc["mouth"], f(0.05), f(0.9), rate=3, amt=3)
        rot_bob(Kc["root"], f(0.05), f(0.9), amp=6, rate=6)
        b1 = bubble("FAT, LAZY\nPIECE OF BRASS", (0.6, -1.6, 2.6), col=RED, w=1.6, h=0.6, ts=0.15); appear_at(b1, f(0.1)); hide_from(b1, f(0.5))
        b2 = bubble("WRONG DOOR\nFOR YEARS", (0.6, -1.6, 2.6), col=RED, w=1.6, h=0.6, ts=0.15); appear_at(b2, f(0.5))
        D = dale((-2.0, -2.2, 0), 20)
        expr(D, f(0.6), eyes="wide")
        caps3("THE ORIGINAL?", "A FAT, LAZY\nPIECE OF BRASS", "THE DUMB\nBASTARD", (WHITE, BRASS, RED), cuts=(0.25, 0.7))
        cam_key(c, 1, (0.2, -3.4, 1.9), (-0.1, -1.3, 1.75), lens=32); cam_key(c, N, (0.1, -3.0, 1.85), (-0.1, -1.3, 1.85), lens=34)

    elif name == "meaner":
        M = counter_set()
        D = dale((-1.4, -2.4, 0), 10); talk(D, f(0.03), f(0.25), rate=4)
        ob = bubble("ONE MORE.\nJUST A BACKUP.", (-1.6, -2.8, 3.3), col=INK, w=2.0, h=0.7, ts=0.2); appear_at(ob, f(0.03)); hide_from(ob, f(0.3))
        spin(M["wheel"], f(0.1), f(0.45), 60)
        sparks(f(0.1), f(0.45), (1.55, -1.1, TOP + 0.9), n=30, seed=6, color=RED, spread=2.0)
        Kc = key((0.9, -1.4, TOP), s=0.3, faced=True, mustache=True)
        Km = key((1.8, -1.45, TOP + 0.05), s=0.36, faced=True, jag=1, col=(0.6, 0.62, 0.66))
        appear_at(Km["root"], f(0.45)); mouth_go(Km["mouth"], f(0.55), f(0.9), rate=3, amt=3)
        gr = text("GRRR", 0.3, RED, (2.2, -1.6, 2.4), extrude=0.02); appear_at(gr, f(0.6))
        caps3("JUST AS\nA BACKUP", "EVEN MEANER", "THE JAGGED\nLITTLE ASSHOLE", (WHITE, (0.7, 0.72, 0.8), RED), cuts=(0.3, 0.6))
        cam_key(c, 1, (-0.6, -6.0, 2.8), (0.0, -1.0, 2.0), lens=26); cam_key(c, f(0.45), (1.5, -3.4, 2.0), (1.6, -1.4, 1.7), lens=34)
        cam_key(c, N, (1.6, -3.0, 1.9), (1.7, -1.4, 1.75), lens=38)

    elif name == "gang":
        M = counter_set()
        ks = []
        for k in range(6):
            kk = key((-1.0 + k * 0.42, -1.3 - (k % 2) * 0.15, TOP), s=0.32, faced=True, mustache=(k == 0), jag=(k % 2),
                     col=BRASS if k % 3 else (0.6, 0.62, 0.66), shades=(k in (2, 5)))
            appear_at(kk["root"], f(0.02) + k * 4); ks.append(kk)
        for k, kk in enumerate(ks):
            rot_bob(kk["root"], f(0.28), f(0.95), amp=14, rate=3, seed=k)
            for j, fr in enumerate(range(f(0.28), f(0.95), 3)):
                K(kk["root"], "location", fr, (-1.0 + k * 0.42, -1.3 - (k % 2) * 0.15, TOP + (0.08 if (j + k) % 2 else 0)))
        D = dale((-2.2, -2.6, 0), 30); expr(D, f(0.5), eyes="wide", mouth="open")
        jg = text("*JINGLE JINGLE*", 0.25, GOLD, (0, -1.8, 2.5), extrude=0.02); appear_at(jg, f(0.32))
        caps3("BY KEY SIX", "THEY FORMED\nA GANG", "LIKE IT'S A\nGODDAMN THREAT", (WHITE, GOLD, RED), cuts=(0.2, 0.55))
        cam_key(c, 1, (0.6, -4.4, 2.2), (-0.1, -1.3, 1.7), lens=30); cam_key(c, N, (0.4, -3.8, 2.0), (-0.1, -1.3, 1.7), lens=32)

    elif name == "broom":
        M = counter_set()
        B = beaver((-0.4, -0.3, 0.35), 0, s=1.25)
        b = bubble("NEVER DONE\nTHIS BEFORE!", (0.9, -1.4, 3.3), col=INK, w=1.9, h=0.7, ts=0.2); appear_at(b, f(0.04)); hide_from(b, f(0.33))
        br = empty("broom", None, (-0.4, -0.85, 1.72)); br.rotation_euler = (0, R(90), 0)
        stick = cyl(0.05, 2.4, (0.75, 0.55, 0.3), (0, 0, 0), br, verts=8)
        K(br, "scale", f(0.35), (1, 1, 1)); K(br, "scale", f(0.8), (1, 1, 0.05))
        for k, fr in enumerate(range(f(0.35), f(0.8), 3)):
            K(B["head"], "location", fr, (0, -0.05 if k % 2 else 0.0, 1.3 + (0.03 if k % 2 else 0)))
        sparks(f(0.35), f(0.8), (-0.4, -0.9, 1.72), n=30, seed=7, color=(0.8, 0.6, 0.35), spread=0.8)
        ch = text("CHOMP CHOMP CHOMP", 0.2, WHITE, (-0.4, -1.65, 1.0), extrude=0.02); appear_at(ch, f(0.38))
        caps3("NEVER DONE\nTHIS BEFORE", "NERVOUSLY\nCHEWS", "A WHOLE BROOM\nHANDLE", (WHITE, BEAV, GOLD), cuts=(0.3, 0.6))
        cam_key(c, 1, (0.2, -5.0, 2.5), (-0.3, -0.4, 2.0), lens=30); cam_key(c, N, (-0.3, -3.6, 2.2), (-0.4, -0.4, 2.1), lens=34)

    elif name == "sucked":
        M = counter_set()
        D = dale((1.2, -2.1, 0), 20)
        arms(D, 1, r=(60, 0)); arms(D, f(0.2), r=(80, 10))
        K(D["root"], "rotation_euler", f(0.3), (0, 0, R(20)))
        K(D["root"], "location", f(0.35), (1.2, -2.1, 0)); K(D["root"], "rotation_euler", f(0.38), (R(-35), 0, R(20)))
        K(D["root"], "location", f(0.5), (1.45, -1.2, 0.8)); K(D["root"], "scale", f(0.45), (1, 1, 1)); K(D["root"], "scale", f(0.62), (0.02, 0.02, 0.02))
        expr(D, f(0.38), eyes="wide", mouth="huge")
        spin(M["wheel"], f(0.3), f(0.7), 70)
        sl = text("SHLOOOP!", 0.5, RED, (0.6, -2.4, 3.4), extrude=0.03); appear_at(sl, f(0.52))
        bp = text("*burp*", 0.25, WHITE, (2.0, -1.6, 2.6), extrude=0.02); appear_at(bp, f(0.8))
        caps3("HIS SLEEVE\nCATCHES", "SUCKS HIM IN", "THE HUNGRY\nBITCH", (WHITE, GOLD, RED), cuts=(0.3, 0.6))
        cam_key(c, 1, (-1.4, -6.0, 2.8), (1.0, -1.2, 1.8), lens=26); cam_key(c, N, (-0.4, -4.8, 2.6), (1.3, -1.0, 1.6), lens=28)

    elif name == "copydale":
        M = counter_set()
        D = dale((2.6, -1.3, 0), -60, skinny=0.5, name="copy")
        K(D["root"], "location", 1, (1.8, -1.1, 0.9)); K(D["root"], "location", f(0.25), (2.9, -2.4, 0))
        K(D["root"], "scale", 1, (0.05, 0.05, 0.05)); K(D["root"], "scale", f(0.22), (0.68, 0.73, 1.04))
        K(D["root"], "rotation_euler", f(0.3), (0, 0, R(-60))); K(D["root"], "rotation_euler", f(0.45), (0, 0, R(-10)))
        arms(D, f(0.55), r=(100, 40)); arms(D, f(0.7), r=(0, 10))
        sm = [text(t, 0.25, WHITE, (4.0, -2.6, 2.9 - k * 0.35), extrude=0.02) for k, t in enumerate(("SAME MUSTACHE", "SAME PLAID", "THINNER. COOLER."))]
        for k, t in enumerate(sm): appear_at(t, f(0.3 + k * 0.15))
        sp = sparks(f(0.05), f(0.3), (2.4, -1.6, 1.4), n=24, seed=9)
        caps3("OUT THE\nOTHER SIDE", "A SECOND DALE", "THE SMUG\nPRICK", (WHITE, GOLD, RED), cuts=(0.25, 0.55))
        cam_key(c, 1, (1.4, -7.0, 2.6), (2.4, -1.6, 1.7), lens=28); cam_key(c, N, (2.4, -6.0, 2.3), (3.0, -2.4, 1.9), lens=30)

    elif name == "screw":
        reset((0.9, 0.9, 0.85))
        for x in (-2.2, 2.2): shelf_unit(x, 3.0, 9, rot=90, seed=int(x * 3))
        plane((40, 40), (0.78, 0.78, 0.76))
        sign("AISLE 9\nSCREWS", (0, 8.0, 3.6), size=(2.2, 0.1, 1.1), color=ORANGE, tcol=WHITE, tsize=0.36)
        box((0.1, 0.1, 1.5), INK, (0, 8.0, 4.8))
        D = dale((0, -3.0, 0), 180, skinny=0.5, name="copy")
        D["root"].scale = (0.68, 0.73, 1.04)
        walk(D, 1, f(0.35), (0, -3.0, 0), (0, 2.0, 0), step=5)
        K(D["root"], "rotation_euler", f(0.38), (0, 0, R(180))); K(D["root"], "rotation_euler", f(0.45), (0, 0, R(90)))
        arms(D, f(0.45), r=(0, 10)); arms(D, f(0.52), r=(90, 0)); arms(D, f(0.62), r=(150, 0))
        sw = screw((0, 0.12, -0.25), s=0.18, parent=D["hands"][1]); appear_at(sw, f(0.52))
        ft = text("FIRST TRY", 0.35, GOLD, (0, 2.4, 3.5), extrude=0.03); appear_at(ft, f(0.55)); hide_from(ft, f(0.75))
        cal = text("DALE: 31 DAYS", 0.3, RED, (0, 2.4, 3.5), extrude=0.03); appear_at(cal, f(0.75))
        caps3("STRAIGHT TO\nAISLE NINE", "THE RIGHT SCREW,\nFIRST FUCKING TRY", "DALE'S BEEN HUNTING\nIT FOR A MONTH", (WHITE, GOLD, RED), cuts=(0.35, 0.68))
        cam_key(c, 1, (0, -8.0, 2.6), (0, 2.0, 1.8), lens=26); cam_key(c, f(0.5), (1.4, -3.4, 2.4), (0, 2.0, 2.4), lens=28)
        cam_key(c, N, (1.2, -2.8, 2.4), (0, 2.0, 2.6), lens=30)

    elif name == "forty":
        M = counter_set()
        crowd = []
        for k in range(12):
            sk = min(1.0, 0.5 + k * 0.05)
            D = dale((2.6 + k * 1.1, -2.6 - (k % 2) * 0.5, 0), -15, skinny=sk, shades=k >= 1, name="d%d" % k)
            sx, sy, sz = D["root"].scale
            K(D["root"], "scale", 1, (0, 0, 0)); K(D["root"], "scale", f(0.08 + k * 0.06), (0, 0, 0), "CONSTANT")
            K(D["root"], "scale", f(0.08 + k * 0.06) + 3, (sx, sy, sz))
            crowd.append(D)
        spin(M["wheel"], 1, N, 60)
        sparks(f(0.05), f(0.7), (1.55, -1.1, TOP + 0.9), n=40, seed=11, spread=2.4)
        cnt = text("x40", 1.0, GOLD, (8.0, -3.5, 4.2), extrude=0.05); appear_at(cnt, f(0.82))
        caps3("COPIES THE COPY", "SUNGLASSES", "FORTY DALES,\nEACH ONE SKINNIER", (WHITE, (0.5, 0.8, 1.0), GOLD), cuts=(0.25, 0.5))
        cam_key(c, 1, (0.0, -7.0, 2.8), (2.0, -1.5, 1.8), lens=26); cam_key(c, N, (2.0, -13.0, 3.6), (7.0, -2.5, 1.8), lens=22)

    elif name == "cologne":
        M = counter_set()
        box((1.6, 0.8, 1.1), (0.6, 0.6, 0.62), (-4.0, -1.0, 0.55))
        reg = empty("reg", None, (-4.0, -1.0, 1.1)); box((0.8, 0.6, 0.45), INK, (0, 0, 0.22), reg); box((0.7, 0.4, 0.12), (0.4, 0.42, 0.45), (0, -0.25, 0.05), reg)
        L = linda((-4.0, -0.1, 0.0), -20)
        expr(L, f(0.55), eyes="wide", mouth="huge"); arms(L, f(0.55), l=(150, 40), r=(150, 40))
        K(reg, "location", f(0.6), (-4.0, -1.0, 1.1)); K(reg, "location", f(0.68), (-3.6, -1.8, 0.0)); K(reg, "rotation_euler", f(0.68), (R(70), 0, R(20)))
        sparks(f(0.68), f(0.95), (-3.6, -1.8, 0.2), n=30, seed=12, color=GOLD, spread=2.4)
        D = dale((-1.2, -2.4, 0), -30, skinny=1.0, shades=True, name="cologne")
        D["root"].scale = (0.62, 0.68, 1.18)
        box((0.6, 0.5, 0.25), SKIN, (0, -0.15, 0.06), D["neck"])
        for k, fr in enumerate(range(1, f(0.5), 6)): K(D["root"], "rotation_euler", fr, (0, 0, R(-30 + k * 2)))
        sh = text("*", 0.8, WHITE, (-1.0, -3.0, 3.0), extrude=0.02); appear_at(sh, f(0.2)); hide_from(sh, f(0.35))
        cn = text("DALE\npour homme", 0.35, WHITE, (-1.6, -3.2, 3.8), extrude=0.02); appear_at(cn, f(0.15)); hide_from(cn, f(0.5))
        caps3("ALL JAWLINE,\nNO BELLY", "LINDA,\nTHE CASHIER", "DROPS HER WHOLE\nDAMN REGISTER", (WHITE, PINK, RED), cuts=(0.35, 0.58))
        cam_key(c, 1, (-1.0, -6.0, 2.3), (-1.2, -2.4, 2.4), lens=40); cam_key(c, f(0.45), (-1.4, -5.0, 2.6), (-1.6, -2.4, 2.4), lens=34)
        cam_key(c, f(0.55), (-2.4, -7.0, 2.8), (-3.8, -0.8, 1.7), lens=28); cam_key(c, N, (-2.6, -6.6, 2.6), (-3.7, -1.0, 1.5), lens=30)

    elif name == "takeover":
        reset((0.9, 0.9, 0.85)); store_interior(label="HARDWARE")
        # mulch
        D1 = dale((-5.5, -1.0, 0), 30, skinny=0.6, shades=True, name="m")
        for k in range(6): b = box((1.0, 0.6, 0.3), MUL, (-6.8, -0.3, 0.15 + k * 0.3)); appear_at(b, f(0.02) + k * 4)
        text("MULCH", 0.35, WHITE, (-6.8, -0.62, 2.2), extrude=0.02)
        arms(D1, 1, l=(80, 0), r=(80, 0))
        # flirting
        L = linda((0.8, 2.0, 0), -20)
        D2 = dale((-0.6, 1.4, 0), 40, skinny=0.8, shades=True, name="fl")
        arms(D2, f(0.3), r=(130, 20)); talk(D2, f(0.3), f(0.55), rate=4)
        for k in range(3):
            h = text("<3", 0.4, PINK, (0.1 + k * 0.4, 1.0, 3.0 + k * 0.3), extrude=0.03); appear_at(h, f(0.35) + k * 5)
        # forklift donuts
        fk = forklift((5.0, -2.0, 0), 0)
        D3 = dale((0, 0.2, 0.6), 0, skinny=0.9, shades=True, name="fk"); D3["root"].parent = fk
        for k, fr in enumerate(range(f(0.55), N + 1, 2)):
            K(fk, "rotation_euler", fr, (0, 0, R((fr - f(0.55)) * 22)), "LINEAR")
        sk = text("SKRRRT", 0.5, RED, (5.0, -3.6, 3.0), extrude=0.03); appear_at(sk, f(0.62))
        caps3("RESTOCKING\nMULCH", "FLIRTING\nWITH LINDA", "DONUTS FOR NO\nGODDAMN REASON", (MUL if False else (0.9, 0.7, 0.4), PINK, RED), cuts=(0.3, 0.6))
        cam_key(c, 1, (-5.0, -6.5, 2.6), (-6.0, -0.5, 1.4), lens=26); cam_key(c, f(0.3), (-2.0, -5.0, 2.6), (0.0, 1.6, 2.0), lens=28)
        cam_key(c, f(0.58), (2.0, -8.0, 3.2), (5.0, -2.0, 1.4), lens=26); cam_key(c, N, (2.4, -8.6, 3.4), (5.0, -2.0, 1.4), lens=26)

    elif name == "turn":
        reset((0.9, 0.9, 0.85)); store_interior(label="HARDWARE")
        O = dale((-1.3, -4.0, 0), 180, name="orig")
        crowd = []
        rnd = random.Random(5)
        for k in range(20):
            x = -4.0 + (k % 7) * 1.3 + rnd.uniform(-0.2, 0.2); y = 0.5 + (k // 7) * 1.6
            D = dale((x, y, 0), 180, skinny=0.5 + rnd.random() * 0.5, shades=True, name="t%d" % k)
            K(D["root"], "rotation_euler", f(0.55) + k, (0, 0, R(180))); K(D["root"], "rotation_euler", f(0.85) + k, (0, 0, R(0)))
            crowd.append(D)
        C = dale((0, -1.4, 0), 0, skinny=1.0, shades=True, name="clg"); C["root"].scale = (0.62, 0.68, 1.18)
        box((0.6, 0.5, 0.25), SKIN, (0, -0.15, 0.06), C["neck"])
        talk(C, f(0.05), f(0.5), rate=4); arms(C, f(0.1), r=(110, 10))
        b = bubble("THERE CAN ONLY\nBE ONE GUY\nWITH THAT KEY", (0.8, -2.0, 3.6), col=RED, w=2.4, h=1.0, ts=0.22); appear_at(b, f(0.08)); hide_from(b, f(0.55))
        sl = text("REAL... SLOW...", 0.4, WHITE, (0, -2.0, 3.6), extrude=0.03); appear_at(sl, f(0.7))
        caps3("THERE CAN\nONLY BE ONE", "FORTY DALES\nTURN AROUND", "REAL SLOW", (WHITE, GOLD, RED), cuts=(0.45, 0.75))
        cam_key(c, 1, (0.0, -7.0, 2.4), (0.0, -1.4, 2.2), lens=30); cam_key(c, f(0.55), (0.6, -6.2, 2.4), (0.0, 1.5, 2.0), lens=28)
        cam_key(c, N, (0.5, -6.0, 2.3), (0.0, 1.5, 2.0), lens=30)

    elif name == "chase":
        reset((0.9, 0.9, 0.85))
        plane((80, 200), (0.78, 0.78, 0.76))
        for y in range(0, 60, 9):
            for x in (-2.4, 2.4): shelf_unit(x, y, 8, rot=90, seed=y + int(x))
        g1 = sign("GARDEN SUPPLY", (0, 6.0, 3.8), size=(3.0, 0.1, 0.6), color=GREEN, tcol=WHITE, tsize=0.32)
        g2 = sign("PLUMBING", (0, -6.0, 3.8), size=(2.4, 0.1, 0.6), color=BLUE, tcol=WHITE, tsize=0.32)
        O = dale((0, 8.0, 0), 0, name="orig")
        walk(O, 1, N, (0, 8.0, 0), (0, -10.0, 0), step=8, bob=0.12)
        expr(O, 1, eyes="wide", mouth="open")
        rnd = random.Random(2)
        for k in range(14):
            x = rnd.uniform(-1.4, 1.4); y0 = 11.0 + k * 1.2
            D = dale((x, y0, 0), 0, skinny=0.5 + rnd.random() * 0.5, shades=True, name="c%d" % k)
            sx, sy, sz = D["root"].scale
            walk(D, 1, N, (x, y0, 0), (x, y0 - 17.0, 0), step=8, bob=0.14)
            D["root"].scale = (sx, sy, sz)
        kp = text("*POP*", 0.45, WHITE, (1.2, 0.0, 2.2), extrude=0.03); appear_at(kp, f(0.5)); hide_from(kp, f(0.65))
        kp2 = text("*CRACK*", 0.45, WHITE, (-1.2, -3.0, 2.0), extrude=0.03); appear_at(kp2, f(0.75))
        caps3("DALE RUNS", "THE SLOWEST CHASE\nIN HISTORY", "THEY ALL GOT HIS\nSHITTY KNEES", (WHITE, GOLD, RED), cuts=(0.2, 0.55))
        cam_key(c, 1, (0.8, -1.0, 2.6), (0, 10.0, 1.6), lens=26); cam_key(c, N, (0.8, -17.0, 2.6), (0, -8.0, 1.6), lens=26, kind="LINEAR")

    elif name == "plug":
        M = counter_set()
        box((0.5, 0.1, 0.7), WHITE, (-2.6, 13.8, 0.6))
        B = beaver((-3.0, -2.0, 0), 20, s=1.0)
        cord = cyl(0.04, 3.0, INK, (-2.3, -1.8, 0.7), rot=(0, R(90), R(30)), verts=6)
        pl = empty("plug", B["arms"][1], (0, -0.1, -0.5)); box((0.2, 0.15, 0.15), INK, (0, 0, 0), pl)
        K(B["arms"][1], "rotation_euler", 1, (R(-60), 0, 0)); K(B["arms"][1], "rotation_euler", f(0.12), (R(-170), R(-20), 0))
        for x in (-0.06, 0.06):
            pr = box((0.03, 0.03, 0.1), GOLD, (x, 0, 0.12), pl)
        sp = sparks(f(0.1), f(0.25), (-2.6, -1.4, 1.6), n=16, seed=13, color=(0.5, 0.8, 1.0))
        rnd = random.Random(4)
        for k in range(14):
            x = 0.0 + rnd.uniform(-3.5, 4.5); y = rnd.uniform(-4.5, -2.5)
            D = dale((x, y, 0), rnd.uniform(-40, 40), skinny=0.5 + rnd.random() * 0.5, shades=True, name="p%d" % k)
            sx, sy, sz = D["root"].scale
            K(D["root"], "scale", f(0.25), (sx, sy, sz)); K(D["root"], "scale", f(0.38), (sx * 1.2, sy, 0.15))
            K(D["root"], "location", f(0.38), (x, y, 0)); K(D["root"], "location", f(0.55), (0.6, -3.4, 0.2))
            K(D["root"], "scale", f(0.55), (0, 0, 0))
        O = dale((0.6, -3.4, 0), 0, name="orig"); O["root"].scale = (1.25, 1.25, 0.55)
        appear_at(O["root"], f(0.55))
        expr(O, f(0.6), eyes="closed", mouth="open")
        for k in range(5):
            dr = ball((0.1, 0.1, 0.16), (0.4, 0.7, 1.0), (0.1 + k * 0.25, -4.0, 1.4 + (k % 2) * 0.3)); appear_at(dr, f(0.65) + k * 3)
        fd = text("FOLD FOLD FOLD", 0.35, WHITE, (0.6, -4.6, 2.6), extrude=0.02); appear_at(fd, f(0.38)); hide_from(fd, f(0.55))
        caps3("YANKS THE PLUG", "FOLD UP LIKE\nCHEAP LAWN CHAIRS", "ONE FAT, SWEATY\nPILE OF DALE", (WHITE, GOLD, RED), cuts=(0.3, 0.58))
        cam_key(c, 1, (-1.0, -10.0, 3.0), (-1.0, -2.6, 1.4), lens=26); cam_key(c, N, (0.4, -7.8, 2.2), (0.5, -3.4, 0.9), lens=30)

    elif name == "littlekey":
        M = counter_set()
        Kl = key((0.0, -1.3, TOP), s=0.3, faced=True, mustache=True)
        mouth_go(Kl["mouth"], f(0.35), f(0.85), rate=3, amt=3)
        rot_bob(Kl["root"], f(0.35), f(0.85), amp=5, rate=6)
        b = bubble("THE HELL YOU\nLOOKING AT?", (0.6, -1.5, 2.25), col=RED, w=1.4, h=0.5, ts=0.13); appear_at(b, f(0.4))
        caps3("ALL THAT'S LEFT", "ONE LITTLE KEY\nWITH A MUSTACHE", "THE HELL YOU\nLOOKING AT", (WHITE, GOLD, RED), cuts=(0.25, 0.55))
        cam_key(c, 1, (0.0, -4.0, 2.2), (0.0, -1.3, 1.5), lens=32); cam_key(c, N, (0.15, -2.6, 1.68), (0.1, -1.3, 1.62), lens=40)

    elif name == "home":
        reset((0.55, 0.72, 0.95)); outdoor(asphalt=False)
        hs = empty("house", None, (0, 4.0, 0))
        box((10, 6, 4.5), (0.85, 0.82, 0.7), (0, 0, 2.25), hs)
        for d in (-1, 1): box((6.0, 6.4, 0.2), (0.45, 0.25, 0.2), (d * 2.6, 0, 5.4), hs, rot=(0, R(d * 30), 0))
        box((1.4, 0.15, 2.6), (0.55, 0.3, 0.15), (0, -3.05, 1.3), hs)
        box((0.15, 0.06, 0.15), GOLD, (0.5, -3.14, 1.3), hs)
        plane((2, 6), (0.6, 0.6, 0.6), (0, -2.0, 0.01))
        sm = semi((-6.0, -5.0, 0), rot=-20, trailer=False)
        D = dale((-0.55, 0.1, 0), 200)
        Kh = key((0.5, 0.82, 0.95), s=0.22, faced=True, mustache=True)
        mouth_go(Kh["mouth"], f(0.36), f(0.7), rate=3, amt=3.5)
        rot_bob(Kh["root"], f(0.36), f(0.7), amp=8, rate=4)
        arms(D, 1, r=(80, 30))
        pr = text("$3.40", 0.6, GOLD, (0, 0.5, 4.4), extrude=0.03); appear_at(pr, f(0.02)); hide_from(pr, f(0.2))
        ha = text("HA HA HA HA", 0.3, RED, (1.3, 0.6, 2.0), extrude=0.03); appear_at(ha, f(0.38)); hide_from(ha, f(0.7))
        for k, fr in enumerate(range(f(0.3), f(0.45), 4)): K(D["arms"][1], "rotation_euler", fr, (R(-80), R(-10), R(25 if k % 2 else -25)))
        K(D["root"], "rotation_euler", f(0.68), (0, 0, R(180))); K(D["root"], "rotation_euler", f(0.72), (0, 0, R(30)))
        walk(D, f(0.72), N, (-0.55, 0.1, 0), (-4.6, -4.0, 0), step=6)
        caps3("$3.40", "IT WON'T TURN.\nIT LAUGHS.", "BACK IN THE\nDAMN TRUCK", (GOLD, RED, WHITE), cuts=(0.25, 0.68))
        cam_key(c, 1, (3.0, -6.0, 2.6), (0.0, 0.6, 1.8), lens=30); cam_key(c, f(0.34), (1.4, -2.6, 1.6), (0.4, 0.8, 1.3), lens=34)
        cam_key(c, f(0.6), (1.3, -2.2, 1.5), (0.4, 0.8, 1.3), lens=36)
        cam_key(c, N, (4.0, -10.0, 3.0), (-3.0, -3.0, 1.8), lens=26)

    finalize_caps()
    bpy.context.scene.frame_set(1)
    return N


if __name__ == "__main__":
    import bpy
    k = int(sys.argv[1]); N = int(sys.argv[2]); out = sys.argv[3]
    build(SHOTS[k][1], N)
    from kit import render_frames
    render_frames(out, N)
