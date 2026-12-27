"""Episode 69: Shake It (random pick 2026-12-24-E)."""
import sys, random, math
sys.path.insert(0, "/home/claude/deadhead-dale/studio")

S = [l for l in '''Gary got Dale a snow globe for Christmas, and Dale gives it one good goddamn shake.
Inside is a tiny town with a church, a bakery and two hundred tiny people who just got blizzarded for no damn reason.
The tiny mayor climbs on the bakery roof with a megaphone and calls Dale a fat sky bastard.
Dale says sorry, but they can't hear him through the glass, so he writes SORRY on a sticky note, backwards, like a dumbass.
They think it's a prophecy, and by dinner they've built a church to it, with a steeple shaped like his fucking mustache.
Dale sets the globe on the windowsill so they get some sun, and they get a ten-year drought, the poor little bastards.
He gives it a tiny shake to fix it, and the bakery ends up on top of the church, and the mayor ends up on top of the baker's wife, which is nobody's damn business.
Then Dale's whole house shakes, and his recliner, his TV and his belly all hit the ceiling at once.
When it settles, the sky outside is curved glass, and a giant eyeball is pressed against it, and the eyeball is Gary.
Giant Gary is in a gift shop, shaking every globe on the shelf like a toddler on a sugar high, the big dumb bastard.
So Dale and the tiny mayor both hold up sticky notes: STOP SHAKING, ASSHOLE.
Giant Gary reads it, thinks it's adorable, and buys it.
He wraps it in paper, and Dale's whole world goes dark and smells like tape for three goddamn weeks.
On Christmas morning, the paper rips, and the sky is a giant Dale in a red cap, looking down with a mustache the size of Texas.
Giant Dale says, aw hell, Gary, you shouldn't have.
The tiny mayor looks up at Dale, and Dale looks up at giant Dale, and they both whisper, oh shit.
Giant Dale grins and gets a real good grip on the globe.'''.split("\n")]

SHOTS = list(enumerate(['shake', 'town', 'mayor', 'sorry', 'prophecy', 'drought', 'tinyshake', 'houseshake', 'eyeball', 'giftshop',
                        'notes', 'buys', 'wrap', 'christmas', 'giant', 'oshit', 'grip']))

SFX = {"shake": [(0.5, "globeshake", 0.8), (0.85, "mallbells", 0.3)],
       "town": [(0.05, "windmachine", 0.5), (0.6, "tinysobs", 0.4)],
       "mayor": [(0.25, "tinymegaphone", 0.7), (0.7, "tinymegaphone", 0.6)],
       "sorry": [(0.3, "marker", 0.6), (0.75, "squeak", 0.3)],
       "prophecy": [(0.2, "choir", 0.5), (0.7, "churchbell", 0.4)],
       "drought": [(0.1, "westwind", 0.4), (0.6, "sizzle", 0.3)],
       "tinyshake": [(0.08, "globeshake", 0.6), (0.4, "crash", 0.5), (0.8, "gasp", 0.4)],
       "houseshake": [(0.05, "houseshake", 0.9), (0.6, "thud", 0.5)],
       "eyeball": [(0.35, "organ", 0.4), (0.8, "scratch", 0.3)],
       "giftshop": [(0.1, "globeshake", 0.6), (0.45, "globeshake", 0.5), (0.75, "laugh", 0.3)],
       "notes": [(0.2, "marker", 0.4), (0.75, "rimshot", 0.3)],
       "buys": [(0.35, "kiss", 0.3), (0.75, "cha", 0.5)],
       "wrap": [(0.1, "giftwrap", 0.8), (0.55, "giftwrap", 0.5)],
       "christmas": [(0.08, "paperrip", 0.8), (0.6, "choir", 0.3)],
       "giant": [(0.6, "tada", 0.3)],
       "oshit": [(0.75, "trombone", 0.3)],
       "grip": [(0.35, "squeak", 0.5), (0.8, "globeshake", 0.6)]}
SFX = {k: [x for x in v if x[2] > 0] for k, v in SFX.items()}

INK = (0.08, 0.08, 0.1); GOLD = (0.95, 0.75, 0.15); RED = (0.85, 0.1, 0.08); YEL = (0.98, 0.82, 0.15); ORNG = (0.95, 0.5, 0.1)
SNOWBG = (0.45, 0.6, 0.8); ROOM = (0.82, 0.74, 0.6); CARPET = (0.45, 0.32, 0.22); RECL = (0.45, 0.25, 0.12); NOTE = (1.0, 0.92, 0.3)
GLASSW = (0.8, 0.92, 1.0); GARYSH = (0.25, 0.45, 0.6); PINK = (0.98, 0.6, 0.72); CHURCH = (0.95, 0.95, 0.92); WOOD = (0.45, 0.28, 0.12)
DESERT = (0.8, 0.55, 0.3); PAPER = (0.8, 0.1, 0.12); PAPER2 = (0.15, 0.55, 0.25); BROWNM = (0.33, 0.17, 0.06); SHOP = (0.7, 0.55, 0.7)


def build(name, N):
    import bpy
    from kit import (reset, person, cam_key, arms, walk, expr, talk, face, hide_from, K, box, ball, cyl, cone, plane, text, empty,
                     R, WHITE, BLACK, SKIN, BROWN, MOUTH, sign, confetti, shake, hat_obj)
    from common import tools
    h = tools(N); f = h.f; appear_at = h.appear_at; caps3 = h.caps3; mouth_go = h.mouth_go
    facebits = h.facebits; hop = h.hop; puff = h.puff; sparks = h.sparks; bubble = h.bubble; c = None

    # ------------------------------------------------------------ props
    def dome(loc, r, parent=None, col=GLASSW, th=0.1):
        o = ball((2 * r, 2 * r, 2 * r), col, loc, parent, sub=2)
        m = o.modifiers.new("w", "WIREFRAME"); m.thickness = th / (2 * r); m.use_replace = True
        o.display.show_shadows = False
        return o

    def snow(center, rad, f0, f1, n=60, seed=1, blizzard=False, size=0.08):
        rnd = random.Random(seed)
        for k in range(n):
            x = center[0] + rnd.uniform(-rad, rad); y = center[1] + rnd.uniform(-rad, rad); z = center[2] + rnd.uniform(0, rad * 1.2)
            o = box((size, size, size), WHITE, (x, y, z))
            if blizzard:
                for j, fr in enumerate(range(f0, f1, 8)):
                    K(o, "location", fr, (center[0] + rnd.uniform(-rad, rad), center[1] + rnd.uniform(-rad, rad), center[2] + rnd.uniform(0, rad * 1.2)), "LINEAR")
            else:
                K(o, "location", f0, (x, y, z), "LINEAR"); K(o, "location", f1, (x + rnd.uniform(-0.3, 0.3), y, center[2] + 0.05), "LINEAR")

    def church(loc, s=1.0, parent=None, steeple="cone", note=False):
        g = empty("church", parent, loc); g.scale = (s,) * 3
        box((2.2, 3.0, 2.0), CHURCH, (0, 0, 1.0), g); box((2.4, 3.2, 0.3), (0.5, 0.2, 0.15), (0, 0, 2.1), g)
        box((1.0, 1.0, 1.6), CHURCH, (0, -1.0, 2.8), g); box((0.6, 0.1, 1.0), WOOD, (0, -1.52, 0.5), g)
        if steeple == "cone": cone(0.65, 0.0, 1.6, (0.5, 0.2, 0.15), (0, -1.0, 4.4), g, verts=4); box((0.1, 0.1, 0.6), GOLD, (0, -1.0, 5.4), g); box((0.4, 0.1, 0.1), GOLD, (0, -1.0, 5.5), g)
        elif steeple == "stache": box((2.4, 0.5, 0.7), BROWNM, (0, -1.0, 3.95), g); box((0.6, 0.5, 0.5), BROWNM, (-1.3, -1.0, 3.75), g); box((0.6, 0.5, 0.5), BROWNM, (1.3, -1.0, 3.75), g)
        if note: sign("YRROS", (0, -1.56, 1.45), size=(0.9, 0.05, 0.6), color=NOTE, tcol=INK, tsize=0.25, parent=g)
        return g

    def bakery(loc, s=1.0, parent=None):
        g = empty("bakery", parent, loc); g.scale = (s,) * 3
        box((2.6, 2.4, 2.2), PINK, (0, 0, 1.1), g); box((2.8, 2.6, 0.25), (0.6, 0.35, 0.2), (0, 0, 2.3), g)
        sign("BAKERY", (0, -1.25, 1.75), size=(2.0, 0.08, 0.45), color=WHITE, tcol=RED, tsize=0.3, parent=g)
        box((0.7, 0.1, 1.0), WOOD, (-0.6, -1.22, 0.5), g); box((0.8, 0.1, 0.6), (0.6, 0.8, 0.95), (0.6, -1.22, 0.9), g)
        return g

    def folk(loc, rot=0, seed=0, s=1.0, parent=None):
        rnd = random.Random(seed); g = empty("folk", parent, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s,) * 3
        col = rnd.choice([(0.2, 0.4, 0.8), (0.8, 0.2, 0.2), (0.2, 0.6, 0.3), (0.6, 0.3, 0.6), (0.9, 0.6, 0.1)])
        box((0.22, 0.16, 0.35), col, (0, 0, 0.28), g); ball((0.18, 0.18, 0.18), (0.92, 0.65, 0.48), (0, 0, 0.55), g); box((0.1, 0.1, 0.12), (0.15, 0.15, 0.2), (-0.05, 0, 0.06), g); box((0.1, 0.1, 0.12), (0.15, 0.15, 0.2), (0.05, 0, 0.06), g)
        return g

    def crowd(center, n, rad, seed=0, s=1.0, look=180):
        rnd = random.Random(seed); out = []
        for k in range(n):
            a = rnd.uniform(0, 6.28); d = rnd.uniform(0.6, rad)
            out.append(folk((center[0] + math.cos(a) * d, center[1] + math.sin(a) * d, center[2]), look + rnd.uniform(-30, 30), k + seed, s))
        return out

    def mayor(loc, rot=0, s=0.45):
        M = person("mayor", shirt=(0.15, 0.15, 0.2), pants=(0.15, 0.15, 0.2), hat="tophat", belly=False, sash=RED, mustache=False)
        M["root"].location = loc; M["root"].scale = (s,) * 3; face(M, rot); return M

    def megaphone(P, side=1):
        g = empty("mega", P["hands"][side], (0, -0.2, 0)); cone(0.12, 0.3, 0.6, WHITE, (0, -0.2, 0), g, rot=(R(90), 0, 0), verts=10); return g

    def town(bg=SNOWBG, exp=0.8, r=9, ground=WHITE, walls=True):
        reset(bg); bpy.context.scene.view_settings.exposure = exp
        cyl(r, 0.4, ground, (0, 0, -0.2), verts=32); cyl(r + 0.6, 2.4, WOOD, (0, 0, -1.6), verts=32)
        dm = dome((0, 0, 0), r)
        for k in range(10):
            a = k * 0.63
            if math.sin(a) * 7 + 1 > -2: cone(0.6, 0, 1.8, (0.15, 0.45, 0.2), (math.cos(a) * 7, math.sin(a) * 7 + 1, 0.9), verts=6)
        return dm

    def gary(loc, rot=0, s=1.0):
        G = person("gary", shirt=GARYSH, pants=(0.4, 0.35, 0.3), hat=None, belly=False, mustache=False, hair=(0.6, 0.6, 0.6))
        G["root"].location = loc; G["root"].scale = (s,) * 3; face(G, rot); return G

    def dale(loc, rot=0, s=1.0):
        D = person("dale"); D["root"].location = loc; D["root"].scale = (s,) * 3; face(D, rot); return D

    def globe(loc, parent=None, s=1.0, wrapped=False):
        g = empty("globe", parent, loc); g.scale = (s,) * 3
        cyl(0.42, 0.25, WOOD, (0, 0, 0.12), g, verts=16); cyl(0.36, 0.05, WHITE, (0, 0, 0.27), g, verts=16)
        box((0.18, 0.2, 0.18), CHURCH, (-0.1, 0, 0.38), g); cone(0.1, 0, 0.18, (0.5, 0.2, 0.15), (-0.1, 0, 0.56), g, verts=4); box((0.2, 0.18, 0.16), PINK, (0.15, 0.05, 0.36), g)
        dome((0, 0, 0.62), 0.38, g, th=0.012)
        for k in range(8):
            rnd = random.Random(k); box((0.03, 0.03, 0.03), WHITE, (rnd.uniform(-0.25, 0.25), rnd.uniform(-0.25, 0.25), rnd.uniform(0.4, 0.9)), g)
        return g

    def living(bg=(0.65, 0.8, 0.95), exp=0.75):
        reset(bg); bpy.context.scene.view_settings.exposure = exp
        plane((40, 40), CARPET); box((16, 0.3, 7), ROOM, (0, 4, 3.5)); box((0.3, 16, 7), ROOM, (-6, -4, 3.5)); box((16, 16, 0.2), (0.9, 0.88, 0.85), (0, -4, 6.0))
        box((3.0, 0.32, 2.0), (0.55, 0.75, 0.95), (2.6, 3.9, 3.4)); box((3.2, 0.5, 0.15), WHITE, (2.6, 3.7, 2.35))
        tv = empty("tv", None, (-3.0, 3.2, 0)); box((1.6, 0.6, 0.8), (0.3, 0.2, 0.12), (0, 0, 0.4), tv); box((2.0, 0.2, 1.2), BLACK, (0, 0, 1.4), tv); box((1.8, 0.21, 1.0), (0.3, 0.4, 0.6), (0, -0.01, 1.4), tv)
        rc = empty("recl", None, (-0.6, 1.6, 0)); box((1.5, 1.3, 0.7), RECL, (0, 0, 0.35), rc); box((1.4, 0.4, 1.5), RECL, (0, 0.5, 1.2), rc); [box((0.28, 1.2, 0.3), RECL, (x, 0, 0.8), rc) for x in (-0.75, 0.75)]
        tree = empty("tree", None, (4.8, 2.0, 0)); [cone(1.2 - k * 0.3, 0, 1.4, (0.15, 0.5, 0.22), (0, 0, 0.9 + k * 0.8), tree, verts=8) for k in range(3)]; cone(0.2, 0, 0.3, GOLD, (0, 0, 3.4), tree, verts=5)
        return tv, rc

    def giant_eye(loc, rot=0, s=1.0, gary_brow=True):
        g = empty("eye", None, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s,) * 3
        ball((4, 2.5, 4), WHITE, (0, 0, 0), g); ball((2.0, 0.6, 2.0), (0.3, 0.55, 0.8), (0, -1.1, 0), g); ball((1.0, 0.4, 1.0), BLACK, (0, -1.35, 0), g)
        box((2.8, 0.06, 0.06), (0.95, 0.95, 0.95), (1.0, -1.5, 0.8), g, rot=(0, R(-20), 0))
        if gary_brow: box((4.2, 0.8, 0.6), (0.6, 0.6, 0.6), (0, -0.6, 2.6), g, rot=(0, R(-8), 0))
        box((6, 0.5, 6), SKIN, (0, 1.0, 0), g)
        return g

    def note(label, loc, parent=None, s=1.0, rot=(0, 0, 0)):
        return sign(label, loc, size=(1.0 * s, 0.04, 0.8 * s), color=NOTE, tcol=INK, tsize=0.2 * s, parent=parent, rot=rot)

    def wiggle(o, f0, f1, amp=0.15, rate=3, base=None):
        b = tuple(base or o.location)
        for j, fr in enumerate(range(f0, f1, rate)): K(o, "location", fr, (b[0] + (amp if j % 2 else -amp), b[1], b[2] + (amp * 0.6 if j % 3 == 0 else 0)))
        K(o, "location", f1, b)

    # ------------------------------------------------------------ shots
    if name == "shake":
        tv, rc = living(); D = dale((0.3, -0.6, 0), 0)
        arms(D, 1, l=(70, 15), r=(70, -15)); G = globe((0.3, -1.55, 1.25), None, 0.9)
        for k in range(4): b = box((0.6, 0.5, 0.02), PAPER if k % 2 else PAPER2, (1.6 + k * 0.3, -1.4, 0.02), rot=(0, 0, R(k * 35)))
        sh = f(0.45); wiggle(G, sh, f(0.8), amp=0.18, rate=3); [K(a, "rotation_euler", fr, (R(-70 - (15 if j % 2 else -15)), R(15 * (1 if i else -1)), 0)) for i, a in enumerate(D["arms"]) for j, fr in enumerate(range(sh, f(0.8), 3))]
        expr(D, sh, mouth="open")
        tg = sign("FROM: GARY", (-1.2, -1.6, 0.3), size=(1.0, 0.05, 0.35), color=WHITE, tcol=RED, tsize=0.17);
        caps3("GARY GOT DALE\nA SNOW GLOBE", "ONE GOOD", "GODDAMN SHAKE", (WHITE, YEL, RED), cuts=(0.4, 0.62))
        cam_key(c, 1, (2.2, -5.4, 2.4), (0.3, -1.4, 1.5), lens=30); cam_key(c, N, (0.9, -3.6, 1.8), (0.3, -1.5, 1.35), lens=32)

    elif name == "town":
        town(); church((-2.5, 1.5, 0)); bakery((2.5, 1.0, 0))
        crowd((0, -2.5, 0), 40, 4.5, seed=3, s=1.2)
        snow((0, 0, 0), 8, 1, N, n=140, seed=2, blizzard=True, size=0.12)
        caps3("A TINY TOWN", "TWO HUNDRED\nTINY PEOPLE", "BLIZZARDED FOR\nNO DAMN REASON", (WHITE, YEL, (0.6, 0.8, 1.0)), cuts=(0.3, 0.6))
        cam_key(c, 1, (0, -15, 6), (0, 0, 1.5), lens=24); cam_key(c, N, (1.5, -11, 4.2), (0, -1, 1.5), lens=26)

    elif name == "mayor":
        town(); church((-2.5, 1.5, 0)); bakery((2.5, 1.0, 0)); crowd((0, -2.5, 0), 30, 4.0, seed=4, s=1.2)
        M = mayor((2.5, 1.0, 2.45), 180, 0.55); arms(M, 1, l=(10, 10), r=(110, -5)); megaphone(M)
        GD = dale((0, 22, -6), 180, 9.0)
        bu = bubble("FAT SKY BASTARD!", (2.5, -0.5, 4.6), col=RED, w=3.2, h=0.7, ts=0.4); appear_at(bu, f(0.62))
        for j, fr in enumerate(range(f(0.3), N, 4)): K(M["arms"][1], "rotation_euler", fr, (R(-110 - (10 if j % 2 else 0)), R(5), 0))
        caps3("THE TINY MAYOR,\nON THE BAKERY ROOF", "WITH A\nMEGAPHONE", "FAT SKY\nBASTARD", (WHITE, YEL, RED), cuts=(0.3, 0.58))
        cam_key(c, 1, (4.5, -6.5, 1.2), (2.5, 1.0, 3.6), lens=24); cam_key(c, N, (4.0, -5.0, 1.4), (2.0, 2.0, 4.6), lens=24)

    elif name == "sorry":
        town(); church((-2.5, 1.5, 0)); bakery((2.5, 1.0, 0)); crowd((0, -1.5, 0), 30, 3.5, seed=5, s=1.2, look=0)
        GD = dale((0, 22, -6), 180, 9.0); arms(GD, 1, l=(40, 10), r=(70, -10))
        nt = note("YRROS", (0, 10.0, 6.0), None, 4.0); K(nt, "location", 1, (0, 16, 6)); K(nt, "location", f(0.55), (0, 16, 6)); K(nt, "location", f(0.7), (0, 9.6, 6))
        mk = text("(backwards)", 0.5, WHITE, (0, 9.4, 3.6), extrude=0.02); appear_at(mk, f(0.8))
        caps3("CAN'T HEAR HIM\nTHROUGH THE GLASS", "SORRY ON A\nSTICKY NOTE", "BACKWARDS,\nLIKE A DUMBASS", (WHITE, NOTE, RED), cuts=(0.35, 0.65))
        cam_key(c, 1, (0, -8, 2.0), (0, 8, 5.0), lens=24); cam_key(c, N, (0, -6, 1.8), (0, 9, 5.5), lens=26)

    elif name == "prophecy":
        town(bg=(0.85, 0.55, 0.4), exp=0.7); bakery((3.2, 2.0, 0))
        ch = church((-1.0, 2.0, 0), 1.2, steeple="stache", note=True)
        crowd((-1.0, -2.2, 0), 36, 3.0, seed=6, s=1.2, look=0)
        for k in range(6): s_ = text("+", 0.5, GOLD, (-1.0 + math.cos(k) * 2.4, 0.2, 5.6 + math.sin(k) * 0.8), extrude=0.02); appear_at(s_, f(0.4) + k * 4)
        caps3("THEY THINK IT'S\nA PROPHECY", "BY DINNER:\nA CHURCH", "STEEPLE LIKE HIS\nFUCKING MUSTACHE", (GOLD, WHITE, RED), cuts=(0.3, 0.55))
        cam_key(c, 1, (2, -10, 2.4), (-1, 2, 2.8), lens=26); cam_key(c, N, (1, -7.5, 2.2), (-1, 2, 3.4), lens=28)

    elif name == "drought":
        town(bg=(0.98, 0.7, 0.35), exp=0.7, ground=DESERT); church((-1.0, 2.0, 0), 1.2, steeple="stache", note=True); bakery((3.2, 2.0, 0))
        sun = ball((10, 10, 10), (1.0, 0.85, 0.2), (12, 30, 14))
        for k in range(8): box((3.0, 0.05, 0.02), (0.55, 0.35, 0.2), (random.Random(k).uniform(-5, 5), random.Random(k + 9).uniform(-5, 0), 0.01), rot=(0, 0, R(k * 40)))
        for k in range(3): cyl(0.25, 1.4, (0.3, 0.6, 0.25), (-5 + k * 4.5, -2 + k, 0.7), verts=8)
        fk = crowd((0, -2.5, 0), 14, 3.5, seed=8, s=1.2, look=0)
        sg = sign("DAY 3,650", (4.5, -2.5, 1.2), size=(2.2, 0.1, 0.6), color=WOOD, tcol=WHITE, tsize=0.4); appear_at(sg, f(0.5))
        caps3("ON THE WINDOWSILL\nFOR SOME SUN", "A TEN-YEAR\nDROUGHT", "THE POOR LITTLE\nBASTARDS", (YEL, ORNG, WHITE), cuts=(0.35, 0.62))
        cam_key(c, 1, (0, -14, 4.0), (0, 2, 2.4), lens=24); cam_key(c, N, (1, -10, 2.8), (0, 0, 1.8), lens=26)

    elif name == "tinyshake":
        town(); ch = church((-1.0, 2.0, 0), 1.2, steeple="stache", note=True)
        bk = bakery((3.0, 1.0, 0)); K(bk, "location", f(0.12), (3.0, 1.0, 0)); K(bk, "location", f(0.32), (-1.0, 2.0, 2.65)); K(bk, "rotation_euler", f(0.32), (0, R(8), R(12)))
        snow((0, 0, 0), 8, f(0.05), f(0.35), n=80, seed=3, blizzard=True, size=0.12)
        dm = bpy.data.objects
        M = mayor((2.6, -3.0, 0.15), 0, 0.5); M["root"].rotation_euler = (R(90), 0, 0)
        W = person("wife", shirt=PINK, pants=PINK, hat=None, belly=False, mustache=False, apron=WHITE, hair=(0.8, 0.5, 0.2)); W["root"].location = (2.6, -3.1, 0.0); W["root"].scale = (0.5,) * 3; W["root"].rotation_euler = (R(-90), 0, R(180))
        expr(M, 1, eyes="wide"); expr(W, 1, eyes="wide")
        ex = text("!", 1.0, RED, (2.6, -3.6, 1.6), extrude=0.03); appear_at(ex, f(0.72))
        ce = sign("NOBODY'S\nBUSINESS", (2.6, -3.4, 0.55), size=(1.8, 0.05, 0.8), color=BLACK, tcol=WHITE, tsize=0.25); appear_at(ce, f(0.82))
        caps3("ONE TINY SHAKE", "BAKERY ON TOP\nOF THE CHURCH", "NOBODY'S\nDAMN BUSINESS", (WHITE, PINK, RED), cuts=(0.3, 0.6))
        cam_key(c, 1, (0, -14, 5.0), (0, 1, 2.6), lens=24); cam_key(c, f(0.55), (0, -13, 5.0), (0, 1, 3.0), lens=24)
        cam_key(c, f(0.56), (4.6, -7.0, 2.4), (2.6, -3.0, 0.4), lens=28, kind="CONSTANT"); cam_key(c, N, (4.2, -6.4, 2.2), (2.6, -3.0, 0.4), lens=30)

    elif name == "houseshake":
        tv, rc = living(); D = dale((1.4, -0.4, 0), 0)
        up = f(0.25)
        for o, z in ((tv, 4.4), (rc, 4.6)): K(o, "location", up, tuple(o.location)); K(o, "location", up + 10, (o.location[0], o.location[1], z))
        K(D["root"], "location", up, (1.4, -0.4, 0)); K(D["root"], "location", up + 10, (1.4, -0.4, 3.3)); arms(D, up + 10, l=(170, 20), r=(170, -20)); expr(D, up + 4, eyes="wide", mouth="huge")
        K(D["belly"], "scale", up + 10, (1.15, 1.0, 1.0))
        for k in range(10): bx = box((0.4, 0.4, 0.3), random.Random(k).choice([WHITE, RED, (0.3, 0.5, 0.9)]), (random.Random(k).uniform(-4, 4), random.Random(k + 3).uniform(-2, 2), 0.2)); K(bx, "location", up + k, tuple(bx.location)); K(bx, "location", up + 10 + k, (bx.location[0], bx.location[1], 5.6))
        caps3("DALE'S WHOLE\nHOUSE SHAKES", "RECLINER, TV,\nBELLY", "ALL HIT\nTHE CEILING", (WHITE, YEL, RED), cuts=(0.3, 0.6))
        cam_key(c, 1, (2.0, -8.0, 2.6), (0, 1, 2.2), lens=22); cam_key(c, N, (1.6, -7.6, 2.8), (0, 1, 2.8), lens=22)
        shake(None, 2, f(0.7), amp=0.18, seed=3)

    elif name == "eyeball":
        reset((0.55, 0.75, 0.95)); bpy.context.scene.view_settings.exposure = 0.6
        cyl(14, 0.4, (0.42, 0.68, 0.3), (0, 0, -0.2), verts=32); cyl(14.6, 2.4, WOOD, (0, 0, -1.6), verts=32); dome((0, 0, 0), 14, th=0.12)
        hs = empty("house", None, (0, 3, 0)); box((6, 5, 3.4), ROOM, (0, 0, 1.7), hs); box((6.6, 5.6, 0.4), (0.5, 0.25, 0.18), (0, 0, 3.6), hs); box((1.0, 0.1, 2.0), WOOD, (-1.5, -2.52, 1.0), hs)
        D = dale((1.0, -2.6, 0), 30); K(D["neck"], "rotation_euler", f(0.3), (R(-35), 0, R(-25))); expr(D, f(0.45), eyes="wide", mouth="open")
        E = giant_eye((-1.0, 14.5, 8.5), 0, 2.0); K(E, "location", 1, (-1.0, 30, 8.5)); K(E, "location", f(0.4), (-1.0, 14.0, 8.5))
        gy = text("GARY", 1.2, WHITE, (-1.0, 9.0, 4.2), extrude=0.03); appear_at(gy, f(0.78))
        caps3("THE SKY IS\nCURVED GLASS", "A GIANT EYEBALL\nPRESSED AGAINST IT", "THE EYEBALL\nIS GARY", (GLASSW, WHITE, GARYSH), cuts=(0.3, 0.68))
        cam_key(c, 1, (4, -14, 2.4), (-0.5, 6, 6.0), lens=24); cam_key(c, N, (3, -12, 2.2), (-1, 8, 7.0), lens=24)

    elif name == "giftshop":
        reset(SHOP); bpy.context.scene.view_settings.exposure = 0.6
        plane((40, 40), (0.6, 0.5, 0.4)); box((16, 0.3, 7), (0.85, 0.7, 0.8), (0, 3.5, 3.5))
        for z in (1.0, 2.2, 3.4):
            box((8, 1.0, 0.12), WOOD, (0, 2.8, z))
            for k in range(7): globe((-3.4 + k * 1.1, 2.8, z + 0.06), None, 0.9)
        sign("GIFT SHOP", (0, 3.3, 5.2), size=(4, 0.15, 0.9), color=(0.5, 0.2, 0.5), tcol=WHITE, tsize=0.6)
        G = gary((0, 0.2, 0), 0); arms(G, 1, l=(80, 10), r=(80, -10))
        gl = [globe((-0.35, -0.6, 1.3), None, 0.8), globe((0.35, -0.6, 1.3), None, 0.8)]
        for i, g_ in enumerate(gl): wiggle(g_, f(0.05) + i, N, amp=0.22, rate=3)
        expr(G, 1, mouth="huge", eyes="wide")
        for j, fr in enumerate(range(f(0.05), N, 3)): K(G["root"], "location", fr, (0, 0.2, 0.12 if j % 2 else 0))
        caps3("GIANT GARY,\nIN A GIFT SHOP", "SHAKING EVERY\nGLOBE ON THE SHELF", "THE BIG DUMB\nBASTARD", (GARYSH, WHITE, RED), cuts=(0.3, 0.6))
        cam_key(c, 1, (1.6, -5.4, 2.0), (0, 0.6, 1.8), lens=28); cam_key(c, N, (1.0, -4.4, 1.9), (0, 0.4, 1.8), lens=30)

    elif name == "notes":
        town(); church((-2.5, 2.5, 0)); bakery((2.5, 2.5, 0))
        D = dale((-0.8, -1.0, 0), 0, 1.0); M = mayor((0.9, -1.0, 0), 0, 0.55)
        n1 = note("STOP SHAKING,\nASSHOLE", (0, -0.6, 0.9), D["hands"][1], 1.6); n1.rotation_euler = (R(-90), 0, 0); n1.location = (0.4, -0.3, -0.1)
        arms(D, 1, l=(150, -10), r=(150, 10)); arms(M, 1, l=(150, -10), r=(150, 10))
        n2 = note("STOP SHAKING,\nASSHOLE", (0, -0.6, 0.9), M["hands"][1], 2.4); n2.rotation_euler = (R(-90), 0, 0); n2.location = (0.6, -0.3, -0.1)
        for n_ in (n1, n2): K(n_, "scale", 1, (0, 0, 0), "CONSTANT"); K(n_, "scale", f(0.35), (1, 1, 1), "CONSTANT")
        E = giant_eye((0, 13, 6), 180, 1.5)
        caps3("DALE AND\nTHE TINY MAYOR", "HOLD UP\nSTICKY NOTES", "STOP SHAKING,\nASSHOLE", (WHITE, NOTE, RED), cuts=(0.3, 0.6))
        cam_key(c, 1, (0, 9.5, 3.0), (0, -1, 1.8), lens=26); cam_key(c, N, (0, 8, 2.8), (0, -1, 2.0), lens=28)

    elif name == "buys":
        reset(SHOP); bpy.context.scene.view_settings.exposure = 0.6
        plane((40, 40), (0.6, 0.5, 0.4)); box((16, 0.3, 7), (0.85, 0.7, 0.8), (0, 3.5, 3.5)); box((3.0, 1.2, 1.1), WOOD, (1.8, -0.4, 0.55))
        reg = empty("reg", None, (2.4, -0.4, 1.1)); box((0.8, 0.6, 0.5), (0.3, 0.3, 0.32), (0, 0, 0.25), reg); box((0.6, 0.1, 0.3), (0.2, 0.8, 0.3), (0, -0.3, 0.55), reg)
        G = gary((0, 0.6, 0), 0); arms(G, 1, l=(80, 10), r=(80, -10))
        gl = globe((0, -0.3, 1.35), None, 0.8)
        nt = note("STOP SHAKING,\nASSHOLE", (0, -0.62, 1.95), None, 0.3)
        expr(G, f(0.3), eyes="closed", mouth="open")
        for k in range(3): ht = text("<3", 0.3, PINK, (-0.6 + k * 0.6, 0.0, 2.9 + (k % 2) * 0.2), extrude=0.02); appear_at(ht, f(0.32) + k * 4)
        aw = text("AWWW", 0.35, PINK, (0.0, 0.0, 3.5), extrude=0.02); appear_at(aw, f(0.3))
        pr = sign("$9.99", (2.4, -0.75, 1.95), size=(0.8, 0.05, 0.35), color=WHITE, tcol=RED, tsize=0.2); appear_at(pr, f(0.72))
        K(G["root"], "location", f(0.65), (0, 0.6, 0)); K(G["root"], "location", f(0.75), (1.2, 0.6, 0)); K(gl, "location", f(0.65), (0, -0.3, 1.35)); K(gl, "location", f(0.75), (1.8, -0.4, 1.3))
        caps3("GIANT GARY\nREADS IT", "THINKS IT'S\nADORABLE", "AND BUYS IT", (GARYSH, PINK, (0.3, 0.8, 0.3)), cuts=(0.3, 0.62))
        cam_key(c, 1, (0.4, -3.4, 2.0), (0, 0, 1.8), lens=30); cam_key(c, N, (1.6, -4.4, 2.0), (1.0, 0, 1.6), lens=28)

    elif name == "wrap":
        reset((0.6, 0.5, 0.4)); bpy.context.scene.view_settings.exposure = 0.6
        plane((40, 40), (0.55, 0.4, 0.3)); gl = globe((0, 0, 0.0), None, 3.0)
        G = gary((0, 4.0, -1.0), 180, 2.0); arms(G, 1, l=(60, 20), r=(60, -20))
        bx = empty("box", None, (0, 0, 0))
        for i, (sz, loc) in enumerate([((3, 0.1, 3.2), (0, -1.5, 1.6)), ((3, 0.1, 3.2), (0, 1.5, 1.6)), ((0.1, 3, 3.2), (-1.5, 0, 1.6)), ((0.1, 3, 3.2), (1.5, 0, 1.6)), ((3.1, 3.1, 0.1), (0, 0, 3.2))]):
            p = box(sz, PAPER, loc, bx); a = f(0.08) + i * 6; K(p, "scale", 1, (0, 0, 0), "CONSTANT"); K(p, "scale", a, (1, 1, 1))
            for k in range(3): s_ = box((sz[0] * 0.2 if sz[0] > 1 else 0.11, sz[1] * 0.2 if sz[1] > 1 else 0.11, 3.22), PAPER2, (loc[0] + (k - 1) * 0.9 * (1 if sz[0] > 1 else 0), loc[1] + (k - 1) * 0.9 * (1 if sz[1] > 1 else 0), 1.6), bx); K(s_, "scale", 1, (0, 0, 0), "CONSTANT"); K(s_, "scale", a, (1, 1, 1))
        tp = box((3.2, 0.3, 0.12), (0.9, 0.9, 0.8), (0, -1.0, 3.3)); appear_at(tp, f(0.4))
        dk = box((40, 40, 40), BLACK, (0, -30, 2)); K(dk, "scale", 1, (0, 0, 0), "CONSTANT"); K(dk, "scale", f(0.55), (1, 1, 1), "CONSTANT")
        t3 = text("3 WEEKS", 0.5, WHITE, (0, -8.8, 2.6), extrude=0.02); appear_at(t3, f(0.6)); t4 = text("(smells like tape)", 0.28, (0.7, 0.7, 0.7), (0, -8.8, 1.9), extrude=0.02); appear_at(t4, f(0.75))
        caps3("HE WRAPS IT\nIN PAPER", "DALE'S WHOLE\nWORLD GOES DARK", "THREE GODDAMN\nWEEKS", (PAPER, WHITE, GOLD), cuts=(0.35, 0.6))
        cam_key(c, 1, (4, -9, 4.5), (0, 0, 1.8), lens=30); cam_key(c, f(0.54), (3, -8, 4.0), (0, 0, 1.8), lens=30)
        cam_key(c, f(0.55), (0, -12, 2.4), (0, -8, 2.4), lens=30, kind="CONSTANT"); cam_key(c, N, (0, -11.8, 2.4), (0, -8, 2.4), lens=30)

    elif name == "christmas":
        town(bg=(1.0, 0.95, 0.85), exp=0.6); church((-1.0, 2.0, 0), 1.2, steeple="stache", note=True); bakery((3.5, 2.5, 0)); crowd((0, -2.5, 0), 20, 3.5, seed=9, s=1.2, look=0)
        rp = f(0.08)
        for k in range(10):
            a = k * 0.63; p = box((7, 0.2, 7), PAPER if k % 2 else PAPER2, (math.cos(a) * 6, math.sin(a) * 6 + 6, 12), rot=(R(70), 0, a))
            K(p, "location", rp, tuple(p.location)); K(p, "location", rp + 14, (math.cos(a) * 40, math.sin(a) * 40, 30))
        GD = dale((0, 22, -14), 180, 14.0); K(GD["neck"], "rotation_euler", 1, (R(35), 0, 0))
        tx = text("TEXAS-SIZED", 1.0, BROWNM, (6, 10, 14), extrude=0.03); appear_at(tx, f(0.78))
        caps3("CHRISTMAS MORNING,\nTHE PAPER RIPS", "THE SKY IS\nA GIANT DALE", "MUSTACHE THE\nSIZE OF TEXAS", (RED, WHITE, BROWNM), cuts=(0.3, 0.6))
        cam_key(c, 1, (0, -8, 1.2), (0, 10, 8), lens=22); cam_key(c, N, (0, -7, 1.0), (0, 14, 12), lens=22)

    elif name == "giant":
        tv, rc = living(); D = dale((0.4, -0.6, 0), 0); arms(D, 1, l=(70, 15), r=(70, -15)); G = globe((0.4, -1.55, 1.25), None, 0.9)
        Gy = gary((-1.8, -0.4, 0), 30); arms(Gy, f(0.6), l=(10, 10), r=(120, -20)); expr(Gy, f(0.6), mouth="open")
        talk(D, f(0.05), f(0.7)); bu = bubble("AW HELL, GARY.", (1.0, -1.6, 2.5), col=INK, w=1.8, h=0.45, ts=0.2); appear_at(bu, f(0.1))
        for k in range(4): b = box((0.6, 0.5, 0.02), PAPER if k % 2 else PAPER2, (1.6 + k * 0.3, -1.4, 0.02), rot=(0, 0, R(k * 35)))
        caps3("GIANT DALE", "AW HELL, GARY", "YOU SHOULDN'T\nHAVE", (WHITE, YEL, (0.4, 0.9, 0.4)), cuts=(0.3, 0.6))
        cam_key(c, 1, (2.0, -5.6, 2.2), (-0.4, -0.8, 1.9), lens=26); cam_key(c, N, (1.4, -4.8, 2.0), (-0.3, -0.8, 1.9), lens=28)

    elif name == "oshit":
        town(bg=(1.0, 0.95, 0.85), exp=0.6); church((-2.5, 2.5, 0), 1.0, steeple="stache", note=True); bakery((3.5, 2.5, 0))
        M = mayor((0.9, -2.0, 0), 0, 0.55); D = dale((-0.6, -0.8, 0), 0, 1.0)
        GD = dale((0, 22, -14), 180, 14.0); K(GD["neck"], "rotation_euler", 1, (R(35), 0, 0)); expr(GD, 1, mouth="open")
        K(M["neck"], "rotation_euler", f(0.1), (R(-45), 0, R(-30))); K(D["neck"], "rotation_euler", f(0.3), (R(-50), 0, 0)); expr(D, f(0.3), eyes="wide"); expr(M, f(0.1), eyes="wide")
        b1 = bubble("oh shit", (1.4, -2.4, 1.6), col=INK, w=1.2, h=0.4, ts=0.22); appear_at(b1, f(0.68)); b2 = bubble("oh shit", (-1.4, -1.2, 3.2), col=INK, w=1.2, h=0.4, ts=0.22); appear_at(b2, f(0.72))
        caps3("THE MAYOR LOOKS\nUP AT DALE", "DALE LOOKS UP\nAT GIANT DALE", "OH SHIT", (WHITE, YEL, RED), cuts=(0.3, 0.6))
        cam_key(c, 1, (3.4, -8.0, 1.0), (0, 0, 2.2), lens=26); cam_key(c, f(0.3), (3.0, -7.5, 1.0), (0, 2, 4.0), lens=24); cam_key(c, N, (2.4, -8.5, 0.8), (0, 8, 9.0), lens=22)

    elif name == "grip":
        town(bg=(1.0, 0.95, 0.85), exp=0.6); church((-2.5, 2.5, 0), 1.0, steeple="stache", note=True); bakery((3.5, 2.5, 0))
        M = mayor((0.9, -2.0, 0), 0, 0.55); D = dale((-0.6, -0.8, 0), 0, 1.0); expr(D, 1, eyes="wide"); expr(M, 1, eyes="wide")
        GD = dale((0, 22, -14), 180, 14.0); K(GD["neck"], "rotation_euler", 1, (R(35), 0, 0)); expr(GD, f(0.15), mouth="huge")
        hands = []
        for s_ in (-1, 1):
            hd = empty("ghand", None, (s_ * 30, 2, 6)); box((6, 10, 7), SKIN, (0, 0, 0), hd)
            for k in range(4): box((1.4, 1.4, 6), SKIN, (s_ * -3.2, -3.5 + k * 2.3, 2.0), hd)
            K(hd, "location", f(0.3), (s_ * 30, 2, 6)); K(hd, "location", f(0.6), (s_ * 13.5, 2, 6)); hands.append(hd)
        gr = text("*grin*", 1.2, WHITE, (0, 14, 16), extrude=0.03); appear_at(gr, f(0.12))
        caps3("GIANT DALE\nGRINS", "GETS A REAL\nGOOD GRIP", "ON THE GLOBE", (WHITE, YEL, RED), cuts=(0.3, 0.62))
        cam_key(c, 1, (0, -8, 1.2), (0, 10, 9), lens=20); cam_key(c, N, (0, -7.5, 1.4), (0, 10, 7), lens=20)
        shake(None, f(0.75), N, amp=0.2, seed=5)

    h.finalize_caps()
    bpy.context.scene.frame_set(1)
    return N


if __name__ == "__main__":
    k = int(sys.argv[1]); N = int(sys.argv[2]); out = sys.argv[3]
    build(SHOTS[k][1], N)
    from kit import render_frames
    render_frames(out, N)
