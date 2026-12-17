"""Episode 52: Ice Fishing (random pick 2026-12-11-E)."""
import sys, random, math
sys.path.insert(0, "/home/claude/deadhead-dale/studio")

S = [l for l in '''Dale and Gary are out in an ice-fishing shack on Mille Lacs, Minnesota, nine below, staring at a hole like a couple of dumbasses.
Gary brought a space heater, a TV and his whole recliner, so it's just his living room, only colder and with worse goddamn company.
First bite: a perch in a little knitted scarf, who says, close the fucking door, you're letting the cold in.
Second bite: a walleye who asks Gary to borrow twenty bucks till Friday, and Gary hands it over, the soft-headed dope.
Third bite: a mailbox full of letters, every one a bill addressed to Gary, who says, so that's where those bastards went.
Fourth bite: a whole Buick, sideways, with an old man inside who asks the way to Brainerd and drives off across the ice honking like an asshole.
Then word gets around down there about the space heater, and the whole goddamn lake starts coming up the hole.
Pike, a family of muskies, a snapping turtle in a bathrobe, all crammed into the shack, wet as shit, warming their fins.
A catfish plugs his phone into Gary's TV and DJs nothing but whale noises, and it fucking slaps.
The snapping turtle bites Gary's toe and won't let go till it thunders, which, in a Minnesota December, is a long goddamn time.
Dale's slow-dancing with a sturgeon who smells like a tire fire, and it's the best night of his whole sad-ass life.
Then the space heater melts the ice under the shack, real slow, and the whole party starts sinking, and nobody gives a shit.
The water's up past the TV. The walleye says, welcome to our place, assholes.
Dale and Gary sit on the bottom of the lake in the recliner, holding their breath, watching the ice hole glow up above like the moon.
The walleye pays Gary back the twenty bucks, and Gary cries one little bubble.
Then the Buick comes back, and the old man drives them up and out through the hole, still lost and still honking, the cranky old bastard.
Gary drags out a brand-new shack and a brand-new space heater, drills a fresh hole, and says, best damn night of my life, let's go again.'''.split("\n")]

SHOTS = list(enumerate(['shack', 'recliner', 'perch', 'walleye', 'mailbox', 'buick', 'word', 'crammed', 'dj', 'toe', 'dance', 'sink',
                        'welcome', 'bottom', 'bubble', 'rescue', 'fresh']))

SFX = {"shack": [(0.02, "snowsteps", 0.7), (0.55, "icecrack", 0.4), (0.86, "snore", 0.3)],
       "recliner": [(0.04, "dresserdrag", 0.6), (0.24, "gallery", 0.3), (0.45, "chairfold", 0.5), (0.85, "trombone", 0.3)],
       "perch": [(0.08, "fishpop", 1.0), (0.45, "growl", 0.35), (0.72, "slam", 0.7)],
       "walleye": [(0.06, "fishpop", 0.9), (0.6, "cha", 0.6), (0.86, "slide", 0.4)],
       "mailbox": [(0.1, "fishpop", 0.7), (0.26, "squeak", 0.4), (0.34, "pageflip", 0.7), (0.5, "receipt", 0.4)],
       "buick": [(0.06, "splinter", 0.8), (0.52, "buickhonk", 1.0)],
       "word": [(0.03, "whispers", 0.6), (0.48, "fishpop", 0.9), (0.6, "fishpop", 0.7), (0.72, "fishpop", 0.8), (0.86, "gasp", 0.4)],
       "crammed": [(0.05, "splat", 0.6), (0.35, "bark", 0.25), (0.55, "crowd", 0.3), (0.82, "burner", 0.4)],
       "dj": [(0.06, "beep", 0.3), (0.18, "whalebeat", 1.0)],
       "toe": [(0.06, "chomp", 0.9), (0.14, "gasp", 0.4), (0.4, "westwind", 0.4), (0.8, "clockchime", 0.6)],
       "dance": [(0.02, "wiperwaltz", 0.3), (0.35, "sneeze", 0.4), (0.72, "choir", 0.6)],
       "sink": [(0.05, "icecrack", 0.8), (0.32, "shacksink", 1.0), (0.58, "whalebeat", 0.5)],
       "welcome": [(0.02, "shacksink", 0.8), (0.45, "underwater", 0.6), (0.9, "tada", 0.4)],
       "bottom": [(0.03, "underwater", 1.0), (0.4, "breathing", 0.3), (0.72, "choir", 0.5)],
       "bubble": [(0.1, "underwater", 0.7), (0.42, "cha", 0.4), (0.75, "sob", 0.5)],
       "rescue": [(0.03, "buickhonk", 0.8), (0.46, "crash", 0.6), (0.6, "buickhonk", 1.0)],
       "fresh": [(0.02, "dolly", 0.6), (0.4, "auger", 1.0), (0.78, "applause", 0.3)]}

INK = (0.08, 0.08, 0.1); GOLD = (0.95, 0.75, 0.15); RED = (0.85, 0.12, 0.1); YEL = (0.98, 0.8, 0.1); GREEN = (0.15, 0.55, 0.3); LBLUE = (0.5, 0.78, 1.0)
ORANGE = (0.97, 0.5, 0.1); PINK = (0.98, 0.6, 0.7); WOOD = (0.55, 0.36, 0.2); WOODD = (0.4, 0.25, 0.13); ICE = (0.8, 0.92, 0.98); SNOW = (0.95, 0.97, 1.0); WATER = (0.06, 0.25, 0.42)
METAL = (0.7, 0.72, 0.75); GRAY = (0.45, 0.45, 0.48); GARYSH = (0.35, 0.5, 0.3); RECL = (0.5, 0.25, 0.18); DEEP = (0.03, 0.14, 0.27); SAND = (0.6, 0.57, 0.42); FLOOR = (1.25, 1.42, 1.5); SNOWF = (1.5, 1.55, 1.6)
PERCH = (0.85, 0.7, 0.2); WALL = (0.6, 0.58, 0.22); PIKE = (0.35, 0.55, 0.3); MUSKY = (0.5, 0.45, 0.32); CATF = (0.32, 0.34, 0.42); STUR = (0.45, 0.42, 0.45); TURT = (0.35, 0.45, 0.25); SHELL = (0.33, 0.27, 0.15); CREAM = (0.95, 0.9, 0.72); DUSK = (0.98, 0.72, 0.6)


def build(name, N):
    import bpy
    from mathutils import Vector
    from common import tools
    from kit import (reset, person, cam_key, arms, walk, expr, talk, face, hide_from, K, box, ball, cyl, cone, plane, text, empty, mat,
                     R, WHITE, BLACK, SKIN, BROWN, MOUTH, PLAID, sign)
    h = tools(N); f = h.f; appear_at = h.appear_at; caps3 = h.caps3; cut = h.cut; mouth_go = h.mouth_go
    facebits = h.facebits; drips = h.drips; hop = h.hop; puff = h.puff; sparks = h.sparks; c = None

    def glass(o, a):
        col = o.data.materials[0].diffuse_color; m = bpy.data.materials.new("gl"); m.diffuse_color = (col[0], col[1], col[2], a); o.data.materials[0] = m; o.display.show_shadows = False; return o

    def bar(p, q, r, col, parent=None, verts=6):
        p, q = Vector(p), Vector(q); o = cyl(r, (q - p).length, col, (p + q) / 2, parent, verts=verts); o.rotation_euler = (q - p).to_track_quat("Z", "Y").to_euler(); return o

    # ------------------------------------------------------------ cast
    def scarf(P, col):
        box((0.8, 0.72, 0.2), col, (0, 0, 0.88), P["torso"]); box((0.2, 0.08, 0.5), col, (0.22, -0.48, 0.66), P["torso"])

    def dale(loc, rot=0, **kw):
        D = person("dale", **kw); D["root"].location = loc; face(D, rot); scarf(D, GREEN); return D

    def gary(loc, rot=0, foot=False, **kw):
        G = person("gary", shirt=GARYSH, pants=(0.4, 0.35, 0.3), hat=None, belly=False, mustache=False, hair=(0.6, 0.6, 0.6), **kw); G["root"].location = loc; face(G, rot)
        ORG = ORANGE; box((0.9, 0.86, 0.3), ORG, (0, 0.03, 0.74), G["neck"]); ball((0.24, 0.24, 0.24), WHITE, (0, 0, 1.0), G["neck"]); [box((0.12, 0.4, 0.4), ORG, (s * 0.46, 0.04, 0.42), G["neck"]) for s in (-1, 1)]
        return G

    def sit(P, z=0.62, knee=-80, l=None, r=None):
        P["hips"].location = (0, 0, z)
        for lp in P["legs"]: lp.rotation_euler = (R(knee), 0, 0)
        if l: arms(P, 1, l=l, r=r)

    def fish(loc=(0, 0, 0), col=PERCH, s=1.0, rot=0, kind=None, brow=None, shades=False):
        """Upright talking fish; tail at z=0, face toward -y, about 1.9 tall."""
        g = empty("fish", None, loc); g.scale = (s,) * 3; g.rotation_euler = (0, 0, R(rot)); dk = tuple(v * 0.6 for v in col)
        tall = 1.25 if kind in ("pike", "sturgeon", "musky") else 1.0; b = empty("fb", g, (0, 0, 0)); H = 1.15 * tall
        ball((0.85 / tall ** 0.5, 0.7, 1.75 * tall), col, (0, 0, H), b, sub=2); ball((0.6, 0.5, 1.4 * tall), CREAM, (0, -0.14, H - 0.12), b, sub=2)
        for x in (-1, 1): box((0.42, 0.1, 0.22), dk, (x * 0.2, 0, 0.14), b, rot=(0, R(x * 32), 0))
        for z in (0.2, 0.5, -0.1): box((0.07, 0.35, 0.28), dk, (0, 0.42, H + z), b, rot=(R(-20), 0, 0))
        if kind == "perch":
            for z in (-0.35, 0.0, 0.35): [box((0.1, 0.3, 0.12), dk, (x * 0.37, 0, H + z - 0.1), b) for x in (-1, 1)]
        if kind == "musky": [ball((0.1, 0.1, 0.1), dk, (x * 0.33, -0.12, H + z), b) for x in (-1, 1) for z in (-0.5, -0.2, 0.1)]
        if kind == "pike": [ball((0.12, 0.12, 0.06), YEL, (x * 0.35, -0.1, H + z), b) for x in (-1, 1) for z in (-0.5, -0.25, 0.0, 0.2)]
        if kind == "sturgeon": [cone(0.09, 0, 0.16, CREAM, (x * 0.36, -0.08, H + z), b, rot=(0, R(x * 90), 0), verts=4) for x in (-1, 1) for z in (-0.6, -0.3, 0, 0.25)]; cone(0.22, 0.05, 0.5, col, (0, -0.42, H + 0.42), b, rot=(R(105), 0, 0))
        fz = H + 0.42 * tall
        m = facebits(b, (0, -0.36, fz), s=1.2, brow=brow, shades=shades, mouth_w=0.3)
        if kind in ("cat", "sturgeon"): [bar((x * 0.15, -0.38, fz - 0.25), (x * 0.65, -0.5, fz - 0.4 - 0.1 * k), 0.02, dk, b, verts=4) for x in (-1, 1) for k in (0, 1.6)]
        fins = []
        for x in (-1, 1): a = empty("fin", b, (x * 0.36, -0.05, H + 0.05)); ball((0.16, 0.3, 0.6), dk, (0, 0, -0.26), a); a.rotation_euler = (0, R(-x * 35), 0); fins.append(a)
        return dict(root=g, body=b, mouth=m, fins=fins, top=H + 0.87 * tall, H=H)

    def finup(F, side, f0, deg=120, fwd=0):
        a = F["fins"][side]; x = -1 if side == 0 else 1; K(a, "rotation_euler", max(1, f0 - 6), (0, R(-x * 35), 0)); K(a, "rotation_euler", f0, (R(-fwd), R(-x * deg), 0))

    def flap(F, f0, f1, rate=7):
        for i, fr in enumerate(range(f0, f1, rate)): [K(a, "rotation_euler", fr, (0, R(-x * (110 if i % 2 else 50)), 0)) for x, a in zip((-1, 1), F["fins"])]

    def turtle(loc, rot=0, s=1.0):
        """Snapping turtle standing in a pink bathrobe."""
        g = empty("turt", None, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s,) * 3
        ball((1.2, 0.7, 1.3), SHELL, (0, 0.3, 0.85), g, sub=2); [cone(0.14, 0, 0.2, SHELL, (x, 0.65, z), g, rot=(R(-90), 0, 0), verts=4) for x in (-0.25, 0.25) for z in (0.6, 1.0)]
        box((0.95, 0.65, 1.1), PINK, (0, -0.05, 0.75), g); box((0.25, 0.05, 0.9), CREAM, (0, -0.39, 0.85), g); box((1.0, 0.7, 0.12), (0.85, 0.4, 0.55), (0, -0.05, 0.65), g); [box((0.3, 0.4, 0.22), TURT, (x, -0.12, 0.1), g) for x in (-0.28, 0.28)]
        hd = empty("thd", g, (0, -0.15, 1.5)); ball((0.62, 0.7, 0.55), TURT, (0, -0.05, 0.12), hd, sub=2); cone(0.16, 0.02, 0.22, (0.75, 0.7, 0.4), (0, -0.42, 0.08), hd, rot=(R(110), 0, 0), verts=4)
        m = facebits(hd, (0, -0.4, 0.22), s=0.9, brow="angry"); aa = []
        for x in (-1, 1): a = empty("ta", g, (x * 0.5, -0.1, 1.15)); box((0.22, 0.24, 0.5), PINK, (0, 0, -0.22), a); box((0.2, 0.22, 0.16), TURT, (0, 0, -0.52), a); a.rotation_euler = (R(-50), R(-x * 15), 0); aa.append(a)
        return dict(root=g, head=hd, mouth=m, arms=aa)

    def buick(loc, rot=0, s=1.0, riders=False):
        """Old Buick (nose toward -y) with an old man at the wheel, open sides."""
        g = empty("bk", None, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s,) * 3; BC = (0.45, 0.2, 0.28); CR = (0.82, 0.85, 0.9)
        box((2.1, 5.2, 0.7), BC, (0, 0, 0.8), g); box((2.14, 5.22, 0.1), CR, (0, 0, 0.72), g); box((2.2, 0.2, 0.24), CR, (0, -2.65, 0.55), g); box((2.2, 0.2, 0.24), CR, (0, 2.65, 0.55), g); box((1.2, 0.06, 0.3), CR, (0, -2.62, 0.9), g)
        for x in (-0.8, 0.8): box((0.3, 0.08, 0.24), YEL, (x, -2.62, 0.92), g); box((0.35, 0.08, 0.2), RED, (x, 2.62, 0.92), g)
        for x in (-0.98, 0.98):
            for y, l in ((-1.0, 22), (0.5, 0), (1.6, -18)): box((0.08, 0.14, 1.35), BC, (x, y, 1.75), g, rot=(R(-l), 0, 0))
        box((2.06, 2.5, 0.14), (0.9, 0.86, 0.75), (0, 0.35, 2.42), g)
        text("BUICK", 0.3, CR, (-1.07, 1.8, 0.95), g, rot=(R(90), 0, R(-90)), extrude=0.01); text("BUICK", 0.3, CR, (1.07, 1.8, 0.95), g, rot=(R(90), 0, R(90)), extrude=0.01)
        for x in (-0.98, 0.98):
            for y in (-1.65, 1.65): cyl(0.45, 0.3, INK, (x, y, 0.42), g, rot=(0, R(90), 0), verts=12); cyl(0.25, 0.32, CR, (x, y, 0.42), g, rot=(0, R(90), 0), verts=10)
        O = person("old", shirt=(0.7, 0.62, 0.45), hat=None, belly=False, hair=(0.92, 0.92, 0.92), mustache=False); O["root"].parent = g; O["root"].location = (0, 0.15, 0.4); O["root"].scale = (0.78,) * 3; arms(O, 1, l=(70, 0), r=(70, 0))
        box((0.46, 0.08, 0.14), (0.92, 0.92, 0.92), (0, -0.42, 0.2), O["neck"]); cyl(0.5, 0.06, (0.35, 0.3, 0.25), (0, 0, 0.8), O["neck"]); cyl(0.34, 0.22, (0.35, 0.3, 0.25), (0, 0, 0.9), O["neck"])
        for s_ in (-1, 1): box((0.22, 0.04, 0.05), (0.92,) * 3, (s_ * 0.16, -0.42, 0.55), O["neck"], rot=(0, R(-s_ * -20), 0))
        return dict(root=g, old=O)

    # ------------------------------------------------------------ props & sets
    HY = -0.5
    def hole(loc=(0, HY, 0), r=0.75):
        cyl(r + 0.16, 0.1, WHITE, (loc[0], loc[1], loc[2] + 0.02), verts=18); cyl(r, 0.12, WATER, (loc[0], loc[1], loc[2] + 0.03), verts=18)

    def heater(loc, s=1.0):
        g = empty("heat", None, loc); g.scale = (s,) * 3; box((0.9, 0.4, 0.85), INK, (0, 0, 0.5), g); box((0.76, 0.06, 0.66), ORANGE, (0, -0.2, 0.52), g)
        for k in range(4): b = box((0.72, 0.08, 0.07), YEL, (0, -0.22, 0.3 + k * 0.15), g); [K(b, "scale", fr, (0.72, 0.08, 0.1 if i % 2 else 0.05)) for i, fr in enumerate(range(1 + k * 2, N + 10, 10))]
        return g

    def tv(loc, s=1.0, whale=False):
        g = empty("tv", None, loc); g.scale = (s,) * 3; box((1.0, 0.6, 0.7), WOODD, (0, 0, 0.35), g); box((1.5, 0.5, 1.1), INK, (0, 0, 1.3), g); box((1.2, 0.06, 0.82), (0.15, 0.35, 0.6) if whale else (0.35, 0.65, 0.4), (-0.06, -0.25, 1.33), g)
        bar((0, 0, 1.8), (-0.4, 0, 2.4), 0.02, METAL, g); bar((0, 0, 1.8), (0.4, 0, 2.4), 0.02, METAL, g)
        if whale: ball((0.8, 0.05, 0.42), (0.55, 0.7, 0.9), (-0.1, -0.29, 1.33), g, sub=2); cone(0.16, 0.02, 0.2, (0.55, 0.7, 0.9), (0.36, -0.29, 1.45), g, rot=(0, R(-120), 0), verts=3); box((0.05, 0.06, 0.06), BLACK, (-0.33, -0.31, 1.36), g)
        else: ball((0.16, 0.05, 0.22), BROWN, (-0.06, -0.29, 1.36), g); [text(t, 0.2, WHITE, (x, -0.3, 1.64), g, extrude=0.005) for t, x in (("MIN", -0.42), ("0", 0.28))]
        return g

    def recliner(loc, rot=0, s=1.0, foot=True):
        g = empty("recl", None, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s,) * 3; D2 = (0.4, 0.19, 0.13)
        box((1.35, 1.3, 0.6), RECL, (0, 0, 0.32), g); box((1.35, 0.4, 1.7), RECL, (0, 0.6, 1.1), g, rot=(R(-12), 0, 0)); box((1.1, 0.2, 0.35), D2, (0, 0.5, 1.85), g, rot=(R(-12), 0, 0))
        for x in (-0.72, 0.72): box((0.24, 1.35, 0.9), RECL, (x, 0, 0.5), g); box((0.28, 1.1, 0.12), D2, (x, -0.05, 0.98), g)
        if foot: box((1.1, 0.75, 0.16), RECL, (0, -1.1, 0.5), g, rot=(R(6), 0, 0))
        return g

    def bucket(loc): cyl(0.36, 0.5, ORANGE, (loc[0], loc[1], 0.25), verts=12)

    def inside(gear=True, night=False, neon=False, back=2.9, w=3.3):
        W1 = (0.36, 0.22, 0.36) if neon else WOOD; W2 = (0.28, 0.16, 0.3) if neon else WOODD
        reset((0.04, 0.025, 0.03)); bpy.context.scene.view_settings.exposure = 0.75
        plane((20, 20), FLOOR); rnd = random.Random(2); [box((rnd.uniform(0.6, 1.8), 0.04, 0.02), WHITE, (rnd.uniform(-3, 3), rnd.uniform(-4, 2.5), 0.01), rot=(0, 0, rnd.uniform(0, 3))) for _ in range(14)]
        for i in range(12): box((0.66, 0.2, 5.6), W1 if i % 2 else W2, (-3.63 + i * 0.66, back, 2.8))
        for s in (-1, 1): [box((0.2, 0.95, 5.6), W1 if i % 2 else W2, (s * w, back - 0.5 - i * 0.95, 2.8)) for i in range(5)]
        for x in (-2, 0, 2): box((0.25, 6, 0.25), W2, (x, 0, 5.3))
        g = empty("win", None, (-1.9, back - 0.12, 3.3)); box((1.3, 0.1, 1.2), WHITE, (0, 0, 0), g); box((1.1, 0.12, 1.0), (0.12, 0.16, 0.35) if night or neon else (0.7, 0.85, 1.0), (0, 0, 0), g); box((0.06, 0.14, 1.0), WHITE, (0, 0, 0), g); box((1.1, 0.14, 0.06), WHITE, (0, 0, 0), g)
        if night or neon: ball((0.3, 0.1, 0.3), CREAM, (0.28, -0.05, 0.22), g)
        if neon:
            cols = [(1, 0.3, 0.55), (0.3, 0.85, 1.0), (0.4, 1.0, 0.5), YEL]
            for i in range(9): o = ball((0.2, 0.2, 0.26), cols[i % 4], (-2.9 + i * 0.72, back - 0.3, 4.5 - 0.18 * math.sin(i * 0.8 + 0.4) ** 2 * 2)); [K(o, "scale", fr, (0.3, 0.2, 0.36) if (j + i) % 2 else (0.16, 0.2, 0.2)) for j, fr in enumerate(range(1, N + 8, 8))]
        hole()
        if gear: tv((0.15, 2.2, 0), whale=neon); heater((2.35, -0.3, 0), 0.8).rotation_euler = (0, 0, R(-35))

    def anglers(rods=True, gz=0.62):
        """Dale on a bucket on the left, Gary in the recliner on the right."""
        bucket((-1.55, 0.75)); D = dale((-1.55, 0.75, 0), 22); sit(D, 0.66, l=(55, 5), r=(60, 0)); recliner((1.5, 0.95, 0), -18); G = gary((1.5, 0.8, 0), -18); sit(G, 0.78, -78, l=(60, 0), r=(55, 5))
        if rods:
            for x, tx in ((-1.0, -0.22), (1.0, 0.22)): bar((x, 0.1, 0.95), (tx, HY, 1.75), 0.025, INK); bar((tx, HY, 1.75), (tx, HY, 0.05), 0.008, WHITE, verts=4)
        return D, G

    def lake(sky=DUSK, bld=True):
        reset(sky); bpy.context.scene.view_settings.exposure = 0.75; plane((300, 300), SNOWF); rnd = random.Random(5)
        for k in range(3): box((300, 1, 6), [(1.0, 0.85, 0.65), (0.98, 0.8, 0.7), (0.9, 0.75, 0.75)][k], (0, 112 - k * 0.1, 4 + k * 6))
        for i in range(34): cone(3.0, 0, rnd.uniform(7, 13), (0.2, 0.35, 0.33), (-70 + i * 4.2, 90 + rnd.uniform(-4, 4), 4.5), verts=6)
        for i in range(26): box((rnd.uniform(1, 4), 0.06, 0.02), ICE, (rnd.uniform(-12, 12), rnd.uniform(-5, 30), 0.01), rot=(0, 0, rnd.uniform(0, 3)))
        if bld: [box((2, 2, 2.2), col, (x, y, 1.1)) for x, y, col in ((-9, 38, RED), (10, 48, (0.3, 0.45, 0.7)), (4, 62, GREEN))]

    def shack(loc, s=1.0, col=WOOD, glow=True, new=False):
        g = empty("shk", None, loc); g.scale = (s,) * 3; d = tuple(v * 0.75 for v in col)
        for i in range(7): box((0.5, 2.6, 3.0), col if i % 2 else d, (-1.5 + i * 0.5, 0, 1.5), g)
        for x, r in ((-0.95, -22), (0.95, 22)): box((2.15, 3.2, 0.16), SNOW if not new else RED, (x, 0, 3.35), g, rot=(0, R(r), 0))
        box((1.0, 0.08, 2.1), d, (-0.7, -1.32, 1.05), g); ball((0.1, 0.1, 0.1), GOLD, (-0.35, -1.4, 1.0), g); box((1.0, 0.08, 0.9), WHITE, (0.85, -1.32, 1.8), g); w = box((0.85, 0.1, 0.75), YEL if glow else LBLUE, (0.85, -1.33, 1.8), g); cyl(0.14, 1.2, INK, (1.0, 0.5, 4.0), g)
        return g, w

    def snowfall(n=50, area=(-5, 5, -5, 6), top=8):
        rnd = random.Random(9)
        for _ in range(n):
            x, y, z = rnd.uniform(*area[:2]), rnd.uniform(*area[2:]), rnd.uniform(2, top); o = box((0.07, 0.07, 0.07), WHITE, (x, y, z)); K(o, "location", 1, (x, y, z), "LINEAR"); K(o, "location", N, (x - 1.2, y, z - 2.2), "LINEAR")

    def tint(a=0.28, col=(0.05, 0.3, 0.55)):
        cam = bpy.context.scene.camera; o = plane((9, 9), col, (0, 0, -2.2), parent=cam); glass(o, a)

    def under(ceil=True, weeds=True, beam=True, hx=0.0):
        """Lake bottom."""
        reset(DEEP); bpy.context.scene.view_settings.exposure = 0.75; plane((80, 80), SAND); rnd = random.Random(7)
        for k in range(5): box((80, 0.5, 4), tuple(v * (0.8 + 0.35 * k) for v in DEEP), (0, 18 - k * 0.05, 2 + k * 3.6))
        for i in range(14): x = rnd.choice([-1, 1]) * rnd.uniform(2.2, 7); y = rnd.uniform(1, 9); ball((rnd.uniform(0.5, 1.4),) * 2 + (0.6,), (0.35, 0.38, 0.4), (x, y, 0.15))
        if weeds:
            for i in range(12):
                w = empty("weed", None, (rnd.choice([-1, 1]) * rnd.uniform(2.0, 5), rnd.uniform(0.5, 6), 0)); hh = rnd.uniform(1.2, 3.2); box((0.14, 0.05, hh), (0.2, 0.5, 0.25), (0, 0, hh / 2), w); box((0.12, 0.05, hh * 0.7), (0.25, 0.6, 0.3), (0.2, 0, hh * 0.35), w)
                for j, fr in enumerate(range(1, N + 24, 24)): K(w, "rotation_euler", fr, (0, R(8 if (j + i) % 2 else -8), 0))
        if ceil: box((60, 40, 0.6), (0.45, 0.65, 0.78), (0, 10, 9.3)); cyl(1.3, 0.7, (4, 4, 3.4), (hx, 3.5, 9.25), verts=20); cyl(1.65, 0.62, (1.6, 2.1, 2.4), (hx, 3.5, 9.27), verts=20)
        if beam: glass(cone(2.6, 1.2, 9, (0.7, 0.9, 1.0), (hx, 3.5, 4.5), verts=20), 0.16)

    def bubbles(pts, n=5, rise=5, size=0.16, per=34):
        rnd = random.Random(4)
        for x, y, z in pts:
            for k in range(n):
                s = size * rnd.uniform(0.6, 1.4); o = ball((s,) * 3, (0.75, 0.92, 1.0), (x, y, z), sub=2); a = 1 + k * per // n
                for fr in range(a, N + per, per): K(o, "location", fr, (x, y, z), "LINEAR"); K(o, "location", fr + per - 1, (x + rnd.uniform(-0.3, 0.3), y, z + rise), "LINEAR")

    def pop(o, fr, at=(0, HY, 0), depth=2.8, splash=16):
        K(o, "location", 1, (at[0], at[1], at[2] - depth)); K(o, "location", max(2, fr - 1), (at[0], at[1], at[2] - depth)); K(o, "location", fr + 5, (at[0], at[1], at[2] + 0.5)); K(o, "location", fr + 9, at); sparks(fr, fr + 16, (0, HY, 0.3), n=splash, color=LBLUE, spread=2.2, size=0.16, seed=fr)

    def leap(o, f0, dest, dur=16, hgt=2.6, src=(0, HY, -2.8)):
        K(o, "location", 1, src, "LINEAR"); K(o, "location", f0, src, "LINEAR")
        for k in range(1, 7): t = k / 6; K(o, "location", f0 + int(dur * t), (src[0] + (dest[0] - src[0]) * t, src[1] + (dest[1] - src[1]) * t, src[2] + (dest[2] - src[2]) * t + 4 * hgt * t * (1 - t)), "LINEAR")
        sparks(f0 + 2, f0 + 18, (0, HY, 0.3), n=9, color=LBLUE, spread=2.0, size=0.15, seed=f0)

    def sway(o, f0, f1, deg=8, rate=10, ph=0):
        z = o.rotation_euler[2]
        for i, fr in enumerate(range(f0, f1 + rate, rate)): K(o, "rotation_euler", fr, (0, R(deg if (i + ph) % 2 else -deg), z))

    def bill(parent, loc, s=1.0, rot=(0, 0, 0)):
        g = empty("bill", parent, loc); g.scale = (s,) * 3; g.rotation_euler = rot; box((0.75, 0.04, 0.36), (0.5, 0.75, 0.5), (0, 0, 0), g); box((0.64, 0.05, 0.26), (0.7, 0.88, 0.68), (0, 0, 0), g); text("$20", 0.24, (0.1, 0.4, 0.2), (0, -0.035, 0), g, extrude=0.005); return g

    # ------------------------------------------------------------ shots
    if name == "shack":
        ct = f(0.42)
        inside(); D, G = anglers(); expr(D, 1, eyes="normal")
        for P, d in ((D, 0), (G, 5)): K(P["neck"], "rotation_euler", 1, (R(20), 0, 0)); [expr(P, fr, eyes="closed") or expr(P, fr + 3, eyes="normal") for fr in range(f(0.5) + d, N, 34)]
        puff((-1.2, -0.1, 1.9), f(0.5), n=5, col=WHITE, size=0.26, rise=0.5, gap=12, life=22); puff((1.15, -0.1, 2.0), f(0.55), n=5, col=WHITE, size=0.26, rise=0.5, gap=12, life=22)
        # exterior (far away at x=60)
        X = 300; rnd = random.Random(5); plane((60, 110), SNOWF, (X, 40, 0)); box((90, 0.5, 40), (0.97, 0.75, 0.62), (X, 60, 15)); box((90, 0.4, 7), (1.0, 0.88, 0.68), (X, 59.5, 3))
        for i in range(20): cone(2.2, 0, rnd.uniform(5, 9), (0.2, 0.35, 0.33), (X - 30 + i * 3.1, 52, 3.4), verts=6)
        shack((X, 2, 0)); puff((X + 1.0, 2.5, 4.8), 1, n=9, col=(0.85, 0.85, 0.88), size=0.8, rise=2.2, gap=5, life=44, drift=(1.0, 0)); sign("MILLE LACS\n-9 F", (X - 2.35, 0.2, 1.5), size=(1.7, 0.1, 1.0), color=GREEN, tcol=WHITE, tsize=0.36); bar((X - 2.35, 0.25, 0), (X - 2.35, 0.25, 1.1), 0.06, WOODD)
        for x, y, col in ((X - 8, 24, RED), (X + 7, 30, (0.3, 0.45, 0.7))): box((2, 2, 2.2), col, (x, y, 1.1))
        caps3("ICE FISHING", "NINE BELOW", "A COUPLE OF\nDUMBASSES", (WHITE, LBLUE, RED), cuts=(0.24, 0.72))
        cam_key(c, 1, (X + 0.4, -10.5, 2.6), (X, 2, 2.4), lens=28); cut(ct, (X, -7.5, 2.3), (X, 2, 2.2), 28, (0, -7.6, 3.1), (0, 0.5, 1.9), 28); cam_key(c, N, (0, -5.8, 2.9), (0, 0.5, 1.7), lens=28)

    elif name == "recliner":
        inside(gear=False); t_ = tv((-1.45, 1.6, 0)); H = heater((-0.15, 1.0, 0), 0.9); Rg = recliner((1.25, 0.7, 0), -14); G = gary((1.25, 0.55, 0), -14); sit(G, 0.78, -80, l=(45, 12), r=(45, 12))
        D = dale((-2.15, -0.5, 0), 40); arms(D, 1, l=(30, -10), r=(30, -10)); lampg = empty("lamp", None, (2.6, 1.7, 0)); bar((0, 0, 0), (0, 0, 2.1), 0.05, GOLD, lampg); cone(0.5, 0.28, 0.5, CREAM, (0, 0, 2.3), lampg); rug = cyl(1.5, 0.03, (0.6, 0.2, 0.25), (0.9, 0.0, 0.02), verts=20)
        for o, t0 in ((H, 0.07), (t_, 0.22), (Rg, 0.33)): appear_at(o, f(t0))
        K(G["root"], "location", 1, (1.25, 0.55, 0)); appear_at(G["root"], f(0.4)); appear_at(lampg, f(0.5)); appear_at(rug, f(0.52), pop=False); can = cyl(0.1, 0.28, RED, (0, -0.05, -0.08), G["hands"][1], rot=(R(45), 0, 0))
        expr(G, f(0.55), eyes="closed"); K(D["neck"], "rotation_euler", f(0.75), (0, 0, 0)); K(D["neck"], "rotation_euler", f(0.83), (0, 0, R(-45))); expr(D, f(0.83), eyes="closed"); expr(D, f(0.9), eyes="normal")
        caps3("HEATER. TV.\nWHOLE RECLINER.", "HIS LIVING ROOM", "WORSE GODDAMN\nCOMPANY", (ORANGE, WHITE, RED), cuts=(0.46, 0.74))
        cam_key(c, 1, (0, -7.2, 2.9), (-0.1, 0.6, 1.8), lens=28); cam_key(c, N, (-0.2, -6.2, 2.7), (-0.15, 0.6, 1.8), lens=28)

    elif name == "perch":
        inside(gear=False); heater((2.35, -0.3, 0), 0.8); D, G = anglers(rods=False); F = fish((0, HY, 0), PERCH, 0.85, kind="perch", brow="angry"); p = f(0.08); pop(F["root"], p)
        sc = empty("scf", F["body"], (0, 0, 1.28)); cyl(0.44, 0.2, RED, (0, 0, 0), sc, verts=12); cyl(0.45, 0.07, WHITE, (0, 0, 0), sc, verts=12); box((0.2, 0.08, 0.6), RED, (0.2, -0.43, -0.3), sc); box((0.21, 0.09, 0.1), WHITE, (0.2, -0.43, -0.45), sc)
        mouth_go(F["mouth"], f(0.46), f(0.97)); finup(F, 1, f(0.5), 130); finup(F, 1, f(0.5), 130); expr(D, p + 4, eyes="wide"); expr(G, p + 4, eyes="wide")
        dr = empty("door", None, (0.85, 2.78, 0)); box((1.7, 0.06, 3.5), (1.0, 1.25, 1.5), (-0.85, 0.02, 1.75), dr); d2 = empty("d2", dr, (0, -0.05, 0)); box((1.75, 0.12, 3.55), (0.5, 0.2, 0.15), (-0.86, 0, 1.78), d2); ball((0.16,) * 3, GOLD, (-1.5, -0.1, 1.7), d2); K(d2, "rotation_euler", 1, (0, 0, R(82))); K(d2, "rotation_euler", f(0.72), (0, 0, R(82))); K(d2, "rotation_euler", f(0.75), (0, 0, 0))
        puff((0, 2.3, 2.6), 1, n=14, col=WHITE, size=0.35, rise=0.2, gap=7, life=26, drift=(0.3, -1.8))
        caps3("FIRST BITE", "CLOSE THE\nFUCKING DOOR", "YOU'RE LETTING\nTHE COLD IN", (WHITE, RED, LBLUE), cuts=(0.46, 0.74))
        cam_key(c, 1, (0.3, -6.6, 2.5), (0.1, 0, 1.7), lens=28); cam_key(c, N, (0.15, -5.2, 2.1), (0.05, 0, 1.6), lens=28)

    elif name == "walleye":
        inside(); D, G = anglers(rods=False); F = fish((0, HY, 0), WALL, 0.92, rot=22, brow="sad"); p = f(0.06); pop(F["root"], p); mouth_go(F["mouth"], f(0.2), f(0.56)); finup(F, 1, f(0.3), 85, 40)
        arms(G, f(0.5), l=(60, 0), r=(55, 5)); arms(G, f(0.6), l=(85, -25), r=(55, 5)); b = bill(None, (0.82, -0.2, 1.5), 0.9); appear_at(b, f(0.55)); K(b, "location", f(0.66), (0.82, -0.2, 1.5)); K(b, "location", f(0.74), (0.45, -0.75, 1.35)); arms(G, f(0.8), l=(60, 0), r=(55, 5)); expr(D, f(0.6), eyes="wide"); K(D["neck"], "rotation_euler", f(0.78), (0, 0, 0))
        for i, fr in enumerate(range(f(0.8), N, 6)): K(D["neck"], "rotation_euler", fr, (0, 0, R(22 if i % 2 else -22)))
        K(F["root"], "rotation_euler", f(0.76), (0, 0, R(22))); K(F["root"], "rotation_euler", f(0.84), (0, 0, R(-8)))
        caps3("SECOND BITE", "TWENTY BUCKS\nTILL FRIDAY", "SOFT-HEADED\nDOPE", (WHITE, YEL, RED), cuts=(0.28, 0.76))
        cam_key(c, 1, (0.1, -6.4, 2.4), (0.1, 0, 1.7), lens=28); cam_key(c, N, (0.35, -5.0, 2.1), (0.25, 0, 1.65), lens=28)

    elif name == "mailbox":
        inside(); D, G = anglers(rods=False); g = empty("mb", None, (0, HY, 0)); p = f(0.07); pop(g, p); box((0.22, 0.22, 1.3), WOODD, (0, 0, 0.6), g); BL = (0.25, 0.4, 0.7)
        box((0.8, 1.1, 0.6), BL, (0, 0, 1.5), g); cyl(0.4, 1.1, BL, (0, 0, 1.8), g, rot=(R(90), 0, 0), verts=14); box((0.68, 0.05, 0.7), INK, (0, -0.55, 1.65), g); fl = box((0.06, 0.12, 0.5), RED, (0.44, 0, 2.0), g); text("GARY", 0.28, WHITE, (0.42, -0.1, 1.5), g, rot=(R(90), 0, R(90)), extrude=0.01)
        dr = empty("md", g, (0, -0.56, 1.25)); box((0.78, 0.06, 0.85), BL, (0, 0, 0.42), dr); K(dr, "rotation_euler", f(0.22), (0, 0, 0)); K(dr, "rotation_euler", f(0.28), (R(115), 0, 0)); rnd = random.Random(3)
        for i in range(26):
            e = empty("env", None, (0, HY - 0.6, 1.6)); box((0.5, 0.03, 0.32), WHITE, (0, 0, 0), e); box((0.22, 0.04, 0.05), RED, (0.08, 0, 0.07), e)
            if i < 8: text("BILL", 0.16, RED, (0, -0.025, -0.05), e, extrude=0.004)
            a = f(0.28) + i * 3; K(e, "scale", 1, (0, 0, 0), "CONSTANT"); K(e, "scale", a, (1, 1, 1), "CONSTANT"); K(e, "location", a, (0, HY - 0.5, 1.6)); x, y = rnd.uniform(-1.7, 1.7), rnd.uniform(-2.1, -0.9); K(e, "location", a + 8, (x * 0.6, y, 2.0 + rnd.random())); K(e, "location", a + 20, (x, y, 0.1 + 0.01 * i)); K(e, "rotation_euler", a, (0, 0, 0)); K(e, "rotation_euler", a + 20, (R(-90 + 18 * rnd.random()), 0, rnd.uniform(-1, 1)))
        expr(D, p + 4, eyes="wide"); expr(G, f(0.3), eyes="wide"); talk(G, f(0.68), f(0.97)); arms(G, f(0.66), l=(60, 0), r=(55, 5)); arms(G, f(0.74), l=(85, 15), r=(40, 30))
        caps3("THIRD BITE", "EVERY ONE'S\nA BILL FOR GARY", "THAT'S WHERE THOSE\nBASTARDS WENT", (WHITE, YEL, RED), cuts=(0.3, 0.68))
        cam_key(c, 1, (0.2, -6.6, 2.6), (0.1, 0, 1.7), lens=28); cam_key(c, f(0.55), (0.1, -5.8, 2.5), (0.05, 0, 1.6), lens=28); cam_key(c, N, (0.5, -5.0, 2.3), (0.55, 0, 1.6), lens=28)

    elif name == "buick":
        inside(); D, G = anglers(rods=False); ct = f(0.5); B = buick((0, 0.4, -3.6), -90, 0.74); r_ = B["root"]; z = R(-90); p = f(0.05)
        K(r_, "location", 1, (0, -0.4, -4.5)); K(r_, "location", p, (0, -0.4, -4.5)); K(r_, "location", p + 7, (0, -0.4, 1.0)); K(r_, "location", p + 14, (0, -0.4, 0.15)); K(r_, "rotation_euler", p, (0, R(60), z)); K(r_, "rotation_euler", p + 7, (0, R(16), z)); K(r_, "rotation_euler", p + 14, (0, 0, z))
        sparks(p, p + 22, (0, -0.5, 0.4), n=40, color=LBLUE, spread=3.6, size=0.22); sparks(p, p + 24, (0, -0.5, 0.4), n=14, color=ICE, spread=3.6, size=0.4, seed=4)
        for P, x in ((D, -1.5), (G, 1.5)): expr(P, p + 3, eyes="wide", mouth="huge"); expr(P, f(0.3), mouth="flat"); K(P["root"], "location", p + 2, tuple(P["root"].location)); K(P["root"], "location", p + 8, (x * 1.1, 1.6, 0))
        O = B["old"]; K(O["neck"], "rotation_euler", f(0.2), (0, 0, 0)); K(O["neck"], "rotation_euler", f(0.26), (0, 0, R(85))); talk(O, f(0.26), f(0.48))
        # outside
        X = 300; plane((90, 160), SNOWF, (X, 60, 0)); box((140, 0.5, 160), (0.97, 0.75, 0.62), (X, 130, 20)); rnd = random.Random(5); [cone(2.6, 0, rnd.uniform(6, 11), (0.2, 0.35, 0.33), (X - 50 + i * 4, 110, 4), verts=6) for i in range(26)]
        shack((X + 2.5, 3.4, 0), 0.8); B2 = buick((X, 0, 0), 180, 0.9); q = B2["root"]; path = [(ct, X - 0.4, 0.0, 180), (f(0.6), X - 1.0, 6, 165), (f(0.7), X + 0.4, 14, 200), (f(0.8), X - 2.0, 24, 160), (f(0.9), X + 1.2, 36, 195), (N, X - 0.5, 50, 178)]
        for fr, x, y, a in path: K(q, "location", fr, (x, y, 0), "LINEAR"); K(q, "rotation_euler", fr, (0, 0, R(a)))
        for k, (t0, x, zt) in enumerate(((0.56, -1.4, 3.6), (0.68, 1.1, 4.3), (0.8, -0.9, 4.2))): t = text("HONK", 0.75, YEL, (X + x, 3 + k * 6, zt), extrude=0.04); t.rotation_euler = (R(90), R((-12, 10, -6)[k]), 0); appear_at(t, f(t0)); hide_from(t, f(t0 + 0.14))
        puff((X - 0.6, 1.5, 0.5), ct + 4, n=12, col=WHITE, size=0.9, rise=0.8, gap=4, life=26, drift=(0, 5))
        sgb = sign("BRAINERD\n??", (X - 2.0, 2.0, 1.4), size=(1.5, 0.1, 0.9), color=GREEN, tcol=WHITE, tsize=0.34); bar((X - 2.0, 2.05, 0), (X - 2.0, 2.05, 1.0), 0.06, WOODD)
        caps3("A WHOLE BUICK", "WHICH WAY\nTO BRAINERD?", "HONKING LIKE\nAN ASSHOLE", (WHITE, YEL, RED), cuts=(0.28, 0.72))
        cam_key(c, 1, (0, -8.0, 2.7), (0, 0.5, 1.8), lens=28); cut(ct, (0, -6.6, 2.4), (0, 0.3, 1.8), 28, (X + 0.3, -8.2, 3.4), (X, 4, 2.2), 28); cam_key(c, N, (X + 0.2, -5.5, 4.2), (X, 14, 2.4), lens=28)

    elif name == "word":
        ct = f(0.46); inside(); D, G = anglers(rods=False); expr(D, 1, eyes="wide"); expr(G, 1, eyes="wide")
        KN = [(PIKE, "pike"), (PERCH, "perch"), (MUSKY, "musky"), (CATF, "cat"), (WALL, None), (STUR, "sturgeon"), (PERCH, "perch"), (PIKE, "pike")]
        DS = [(-2.5, -0.9, 0), (2.4, -1.0, 0), (-0.95, 1.9, 0), (1.0, 2.0, 0), (-1.2, -1.6, 0), (1.3, -1.7, 0), (-2.6, 1.6, 0), (2.7, 1.2, 0)]
        for i, ((col, k), d) in enumerate(zip(KN, DS)): F = fish((0, 0, 0), col, 0.72, rot=-d[0] * 10, kind=k); leap(F["root"], ct - 2 + i * max(4, int(N * 0.052)), d); flap(F, ct, N)
        # below the ice: gossip
        X = 300; box((20, 0.3, 14), DEEP, (X, 6, 3)); box((20, 10, 0.8), ICE, (X, 1, 6.0)); plane((20, 20), SAND, (X, 0, 0)); cyl(0.8, 0.9, ORANGE, (X, 0.3, 6.0), verts=18); glass(cone(1.8, 0.75, 5.8, ORANGE, (X, 0.3, 2.9), verts=18), 0.22)
        gs = [fish((X + x, y, z), col, 0.9, rot=r, kind=k) for x, y, z, col, k, r in ((-1.45, 0, 0.9, PERCH, "perch", 35), (-0.35, 0.9, 1.5, WALL, None, 20), (0.95, 0.5, 1.1, CATF, "cat", -30), (1.9, 1.8, 2.0, MUSKY, "musky", -30), (-2.0, 2.2, 2.2, PIKE, "pike", 25))]
        for i, F in enumerate(gs): mouth_go(F["mouth"], 2 + i * 6, ct, rate=3 + i % 2); sway(F["root"], 1, ct, 6, 11, i)
        tx = text("HEATER?!", 0.5, YEL, (X, -0.8, 4.3), extrude=0.03); appear_at(tx, f(0.22)); rnd = random.Random(1)
        for i in range(9): o = ball((0.14,) * 3, (0.8, 0.95, 1), (X, 0, 0), sub=2); x = X + rnd.uniform(-2, 2); a = i * 4 + 1; K(o, "location", a, (x, -0.5, 0.5), "LINEAR"); K(o, "location", a + 46, (x, -0.5, 5.5), "LINEAR")
        caps3("WORD GETS\nAROUND", "THE WHOLE\nGODDAMN LAKE", None, (WHITE, RED, RED), cuts=(0.48, 0.7))
        cam_key(c, 1, (X, -7.0, 2.9), (X, 0, 2.9), lens=28); cut(ct, (X, -6.0, 3.0), (X, 0, 3.0), 28, (0, -7.8, 3.1), (0, 0, 1.9), 28); cam_key(c, N, (0, -7.0, 2.9), (0, 0, 1.8), lens=28)

    elif name == "crammed":
        inside(); H = heater((0, -1.9, 0), 1.0)
        Fs = [fish((-1.9, 0.0, 0), PIKE, 0.95, rot=15, kind="pike", brow=None), fish((-0.75, 1.1, 0.35), MUSKY, 1.0, rot=5, kind="musky"), fish((0.15, 0.7, 0), MUSKY, 0.8, kind="musky"), fish((-0.55, -0.3, 0), MUSKY, 0.5, kind="musky"), fish((0.2, -0.35, 0), MUSKY, 0.42, kind="musky"), fish((2.2, 1.6, 0.3), PERCH, 1.0, rot=-15, kind="perch"), fish((-2.3, 1.9, 0.5), CATF, 1.0, rot=15, kind="cat")]
        T = turtle((1.35, -0.2, 0), -12, 1.05)
        D = dale((-1.35, 2.2, 0.5), 5); G = gary((1.0, 2.3, 0.5), -5); expr(D, 1, eyes="wide"); expr(G, 1, eyes="wide"); box((7, 1.2, 0.5), WOODD, (0, 2.3, 0.25))
        for i, F in enumerate(Fs): [K(a, "rotation_euler", fr, (R(-85 if (j + i) % 2 else -70), R(-x * 15), 0)) for x, a in zip((-1, 1), F["fins"]) for j, fr in enumerate(range(1 + i, N, 10))]; drips(F["root"], [(-0.4, -0.2, 1.0), (0.4, -0.2, 0.8)], 1, N, fall=0.9, size=0.08); sway(F["root"], 1 + i, N, 3, 9, i)
        for j, fr in enumerate(range(1, N, 10)): [K(a, "rotation_euler", fr, (R(-85 if j % 2 else -70), R(-x * 5), 0)) for x, a in zip((-1, 1), T["arms"])]
        glass(cyl(2.4, 0.02, WATER, (0, -0.8, 0.02), verts=20), 0.5); mouth_go(T["mouth"], f(0.55), f(0.75), rate=6)
        for k, (l, x, z, t0, col) in enumerate((("PIKE", -1.75, 2.75, 0.04, PIKE), ("MUSKIES", -0.2, 3.35, 0.14, YEL), ("BATHROBE", 1.35, 2.55, 0.28, PINK))): s_ = sign(l, (x, -0.9, z), size=(0.2 + 0.2 * len(l), 0.05, 0.4), color=INK, tcol=col if col != PIKE else (0.6, 1, 0.5), tsize=0.3); appear_at(s_, f(t0)); hide_from(s_, f(0.5))
        caps3(None or "ALL CRAMMED IN", "WET AS SHIT", "WARMING\nTHEIR FINS", (WHITE, LBLUE, ORANGE), cuts=(0.62, 0.8))
        cam_key(c, 1, (-0.3, -7.2, 2.4), (-0.1, 0, 2.0), lens=28); cam_key(c, N, (0.2, -6.4, 2.3), (0, 0, 1.9), lens=28)

    elif name == "dj":
        inside(gear=False, neon=True); t_ = tv((-0.1, 1.9, 0.95), 1.25, whale=True); box((1.5, 0.8, 1.0), WOODD, (-0.1, 1.9, 0.5)); F = fish((1.35, 1.0, 0.3), CATF, 1.15, rot=-12, kind="cat", shades=True); hp = empty("hp", F["body"], (0, 0, F["top"] - 0.35)); box((1.0, 0.14, 0.12), INK, (0, 0, 0.42), hp); [cyl(0.2, 0.16, RED, (x * 0.46, -0.05, 0.1), hp, rot=(0, R(90), 0)) or box((0.12, 0.14, 0.4), INK, (x * 0.46, 0, 0.28), hp) for x in (-1, 1)]
        ph = box((0.3, 0.06, 0.55), INK, (0.95, -0.15, 2.0)); box((0.25, 0.07, 0.46), (0.4, 0.9, 1.0), (0.95, -0.16, 2.0)); bar((0.95, -0.1, 1.75), (0.3, 1.5, 1.9), 0.03, WHITE); st = f(0.16)
        K(F["fins"][0], "rotation_euler", 1, (R(-80), R(20), 0)); [K(F["fins"][1], "rotation_euler", fr, (0, R(-160 if i % 2 else -110), 0)) for i, fr in enumerate(range(st, N, 8))]; hop(F["root"], st, N, h=0.18, rate=4); hop(t_, st, N, h=0.1, rate=4)
        D = dale((-1.7, -0.3, 0), 15); G = gary((-0.6, 0.9, 0), 5); T = turtle((2.1, -0.6, 0), -20, 0.85); P = fish((0.75, -1.2, 0), PERCH, 0.65, kind="perch", rot=-10); P2 = fish((-0.6, -1.7, 0), PIKE, 0.6, kind="pike", rot=8)
        for i, o in enumerate((T["root"], P["root"], P2["root"])): hop(o, st + i, N, h=0.3, rate=4); 
        flap(P, st, N, 4); flap(P2, st, N, 4)
        for Q, o in ((D, 0), (G, 1)): hop(Q["root"], st, N, h=0.2, rate=4); [arms(Q, fr, l=(150 if (i + o) % 2 else 60, 10), r=(60 if (i + o) % 2 else 150, 10)) for i, fr in enumerate(range(st, N, 8))]; expr(Q, f(0.3), eyes="closed"); expr(Q, st, mouth="open")
        for k in range(7):
            t = text("OOOO" if k % 2 else "WHOOO", 0.34, (0.6, 0.85, 1.0), (0, 1.0, 2.0), extrude=0.02); a = f(0.2 + k * 0.1); x = (-1.6, 0.9, -0.5, 1.7, -2.0, 0.2, 1.2)[k]; K(t, "scale", 1, (0, 0, 0), "CONSTANT"); K(t, "scale", a, (1, 1, 1), "CONSTANT"); K(t, "location", a, (0, 0.9, 2.4)); K(t, "location", a + 24, (x, 0.6, 4.4)); K(t, "scale", a + 24, (0, 0, 0), "CONSTANT")
        caps3("DJ CATFISH", "NOTHING BUT\nWHALE NOISES", "IT FUCKING\nSLAPS", (YEL, LBLUE, RED), cuts=(0.4, 0.76))
        cam_key(c, 1, (0.5, -6.6, 2.4), (0.3, 0.5, 2.0), lens=28); cam_key(c, f(0.5), (0, -6.8, 2.6), (0.1, 0.5, 2.0), lens=28); cam_key(c, N, (-0.3, -6.2, 2.3), (0.1, 0.5, 2.0), lens=28)

    elif name == "toe":
        inside(gear=False, night=True); recliner((0.75, 1.3, 0), -30, foot=True); G = gary((0.7, 1.15, 0), -30); sit(G, 0.82, -80, l=(50, 25), r=(50, 25)); LG = G["legs"][0]; LG.rotation_euler = (R(-92), 0, 0)
        ft = ball((0.3, 0.3, 0.42), SKIN, (0, -0.1, -0.98), LG); [ball((0.1, 0.1, 0.12), SKIN, (-0.1 + 0.07 * k, -0.22, -1.1), LG) for k in range(4)]; toe = ball((0.2, 0.2, 0.3), (0.98, 0.35, 0.3), (0.0, -0.1, -1.22), LG, sub=2)
        T = turtle((-1.05, -0.6, 0), 35, 0.95); b = f(0.05); tr = T["root"]
        K(tr, "location", 1, (-1.5, -0.8, 0)); K(tr, "location", b, (-1.5, -0.8, 0)); K(tr, "location", b + 4, (-1.05, -0.72, 0.12)); K(T["head"], "location", b, (0, -0.15, 1.5)); K(T["head"], "location", b + 4, (0.05, -0.62, 1.2)); K(T["head"], "rotation_euler", b + 4, (R(10), 0, R(10)))
        expr(G, b + 4, eyes="wide", mouth="huge"); expr(G, f(0.24), mouth="flat"); [K(LG, "rotation_euler", fr, (R(-92 + (5 if i % 2 else -5)), 0, 0)) for i, fr in enumerate(range(b + 6, f(0.28), 3))]; K(LG, "rotation_euler", f(0.3), (R(-92), 0, 0)); expr(G, f(0.7), eyes="closed")
        ow = text("OW", 0.6, RED, (-0.45, 0.4, 2.75), extrude=0.04); appear_at(ow, b + 3); hide_from(ow, f(0.2)); D = dale((-1.9, 1.5, 0), 25); arms(D, 1, l=(20, 5), r=(20, 5)); K(D["neck"], "rotation_euler", f(0.34), (0, 0, 0)); K(D["neck"], "rotation_euler", f(0.42), (R(-25), 0, R(-20)))
        cl = empty("cal", None, (1.75, 2.6, 3.2)); box((1.3, 0.08, 1.4), WHITE, (0, 0, 0), cl); box((1.3, 0.1, 0.35), RED, (0, 0, 0.55), cl); box((0.3, 0.12, 0.12), INK, (0, 0, 0.75), cl)
        for m_, a, e in (("DEC", 0, 0.62), ("JAN", 0.62, 0.71), ("FEB", 0.71, 0.8), ("MAR", 0.8, 0.89), ("APR", 0.89, None)):
            t = text(m_, 0.6, INK, (0, -0.08, -0.15), cl, extrude=0.01)
            if a: appear_at(t, f(a), pop=False)
            if e: hide_from(t, f(e))
        caps3("BITES GARY'S TOE", "WON'T LET GO TILL\nIT THUNDERS", "A LONG\nGODDAMN TIME", (WHITE, YEL, RED), cuts=(0.24, 0.74))
        cam_key(c, 1, (-0.6, -4.6, 2.0), (-0.1, 0, 1.6), lens=28); cam_key(c, f(0.25), (-0.6, -4.8, 2.1), (-0.1, 0, 1.6), lens=28); cam_key(c, N, (0.1, -6.4, 2.6), (0.15, 0.6, 2.0), lens=28)

    elif name == "dance":
        inside(gear=False, neon=True); pr = empty("pr", None, (0, 0.4, 0)); D = dale((0, 0, 0), 62); D["root"].parent = pr; D["root"].location = (-0.62, 0, 0); F = fish((0, 0, 0), STUR, 1.0, rot=-55, kind="sturgeon"); F["root"].parent = pr; F["root"].location = (0.55, -0.05, 0)
        arms(D, 1, l=(85, -10), r=(80, 5)); [setattr(a, "rotation_euler", (R(-75), R(-x * 10), 0)) for x, a in zip((-1, 1), F["fins"])]; bw = empty("bow", F["body"], (0.0, -0.1, F["top"] + 0.02)); [cone(0.2, 0.03, 0.28, RED, (s * 0.16, 0, 0), bw, rot=(0, R(-90 * s), 0), verts=5) for s in (-1, 1)]
        for i, fr in enumerate(range(1, N + 20, 20)): K(pr, "rotation_euler", fr, (0, R(7 if i % 2 else -7), R(10 * math.sin(i * 0.9)))); K(pr, "location", fr, (0.3 if i % 2 else -0.3, 0.4, 0))
        expr(D, 1, eyes="closed"); expr(D, f(0.34), eyes="wide"); expr(D, f(0.6), eyes="closed"); K(D["neck"], "rotation_euler", f(0.66), (0, 0, 0)); K(D["neck"], "rotation_euler", f(0.74), (R(12), R(14), 0))
        puff((0.75, 0.3, 2.4), f(0.26), n=14, col=(0.25, 0.25, 0.22), size=0.55, rise=1.8, gap=4, life=30); [puff((x, 0.6, 2.0), f(0.3), n=6, col=(0.5, 0.65, 0.2), size=0.35, rise=1.4, gap=6, life=30, seed=int(x * 10) + 30) for x in (-0.4, 1.3)]
        for k in range(7): hg = empty("heart", None, (0, 0, 0)); [ball((0.24, 0.1, 0.24), PINK, (s * 0.1, 0, 0.05), hg) for s in (-1, 1)]; cone(0.18, 0, 0.26, PINK, (0, 0, -0.1), hg, rot=(R(180), 0, 0), verts=4); a = f(0.56 + k * 0.05); x = -1.9 + k * 0.65; appear_at(hg, a); K(hg, "location", a, (x, 0.2, 1.9)); K(hg, "location", a + 50, (x, 0.2, 4.6))
        Gz = gary((2.1, 1.8, 0), -20); T = turtle((-2.2, 1.7, 0), 20, 0.9); sway(Gz["root"], 1, N, 4, 20); sway(T["root"], 1, N, 4, 20, 1); ball((0.7, 0.7, 0.7), (0.85, 0.9, 1.0), (0, 1.4, 4.3)); bar((0, 1.4, 4.5), (0, 1.4, 5.4), 0.03, METAL)
        caps3("SLOW DANCING", "SMELLS LIKE\nA TIRE FIRE", "BEST NIGHT OF HIS\nSAD-ASS LIFE", (PINK, (0.7, 0.85, 0.3), WHITE), cuts=(0.3, 0.62))
        cam_key(c, 1, (0.4, -6.4, 2.3), (0, 0.4, 1.9), lens=28); cam_key(c, N, (-0.3, -5.0, 2.2), (0, 0.4, 1.95), lens=28)

    elif name == "sink":
        ct = f(0.5); inside(gear=False, neon=True); t_ = tv((0, 1.9, 0), 1.0, whale=True); H = heater((-1.95, -0.6, 0), 0.9)
        W = glass(box((7, 8.0, 1.0), (0.1, 0.45, 0.75), (0, -0.2, -0.5)), 0.45); K(W, "location", ct, (0, -0.2, -0.45)); K(W, "location", N, (0, -0.2, 0.75))
        D = dale((-0.9, 0.5, 0), 15); G = gary((0.9, 0.6, 0), -15); T = turtle((2.05, -0.5, 0), -20, 0.85); F = fish((0.05, -0.7, 0), PERCH, 0.7, kind="perch"); S2 = fish((-2.1, 1.4, 0), STUR, 0.9, rot=15, kind="sturgeon"); C = fish((2.1, 1.6, 0), CATF, 1.0, rot=-15, kind="cat", shades=True)
        for i, Q in enumerate((D, G)): hop(Q["root"], ct, N, h=0.15, rate=5); expr(Q, ct, eyes="closed", mouth="open"); [arms(Q, fr, l=(150 if (j + i) % 2 else 60, 10), r=(60 if (j + i) % 2 else 150, 10)) for j, fr in enumerate(range(ct, N, 9))]
        for i, Q in enumerate((T, F, S2, C)): hop(Q["root"], ct + i, N, h=0.2, rate=5)
        for x, y in ((-1.2, -1.9), (0.6, -2.1), (1.8, -1.5)): b_ = [ball((0.16,) * 3, WHITE, (x, y, 0), sub=2) for _ in range(3)]; [(K(o, "location", fr, (x + 0.2 * j, y, 0.0), "LINEAR"), K(o, "location", fr + 14, (x + 0.2 * j, y, 1.3), "LINEAR")) for j, o in enumerate(b_) for fr in range(ct + j * 5, N, 15)]
        X = 300; plane((60, 60), (0.75, 0.85, 1.1), (X, 10, 0)); box((90, 0.5, 60), (0.12, 0.12, 0.3), (X, 38, 20)); rnd = random.Random(5); [cone(2.2, 0, rnd.uniform(5, 9), (0.1, 0.18, 0.24), (X - 30 + i * 3, 36, 3.2), verts=6) for i in range(21)]; [box((0.16,) * 3, WHITE, (X + rnd.uniform(-16, 16), 37, rnd.uniform(10, 26))) for _ in range(40)]; ball((2.6, 0.6, 2.6), CREAM, (X + 6, 37, 17), sub=2)
        s_, w = shack((X, 2, 0)); pd = cyl(2.9, 0.06, WATER, (X, 2, 0.03), verts=24); K(pd, "scale", 1, (0.2, 0.2, 1)); K(pd, "scale", f(0.28), (1, 1, 1)); K(s_, "location", f(0.1), (X, 2, 0)); K(s_, "location", ct, (X, 2, -1.45)); K(s_, "rotation_euler", f(0.1), (0, 0, 0)); K(s_, "rotation_euler", ct, (0, R(9), 0))
        gl = cyl(2.2, 0.07, ORANGE, (X, 2, 0.03), verts=24); K(gl, "scale", 1, (0.8, 0.8, 1)); K(gl, "scale", f(0.26), (0.0, 0.0, 1)); cols = [(1, 0.3, 0.55), (0.3, 0.85, 1.0), (0.4, 1.0, 0.5), YEL]
        for i in range(0, ct, 8): q = box((0.87, 0.12, 0.77), cols[(i // 8) % 4], (0.85, -1.36, 1.8), s_); K(q, "scale", 1, (0, 0, 0), "CONSTANT"); K(q, "scale", max(2, i), (0.87, 0.12, 0.77), "CONSTANT"); K(q, "scale", i + 8, (0, 0, 0), "CONSTANT")
        for k in range(7): a = k * 0.9; bar((X + 1.5 * math.cos(a), 2 + 1.5 * math.sin(a) - 0.5, 0.05), (X + 4.2 * math.cos(a + 0.2), 2 + 4 * math.sin(a + 0.2) - 0.5, 0.05), 0.05, (0.3, 0.5, 0.65), verts=4)
        caps3("THE HEATER MELTS\nTHE ICE", "THE WHOLE PARTY'S\nSINKING", "NOBODY GIVES\nA SHIT", (ORANGE, LBLUE, RED), cuts=(0.4, 0.74))
        cam_key(c, 1, (X + 0.3, -8.2, 2.9), (X, 2, 2.2), lens=28); cut(ct, (X, -7.0, 2.6), (X, 2, 1.7), 28, (0.1, -7.2, 2.8), (0, 0.4, 1.9), 28); cam_key(c, N, (-0.1, -6.6, 2.7), (0, 0.4, 1.9), lens=28)

    elif name == "welcome":
        inside(gear=False, neon=True); t_ = tv((-1.2, 1.9, 0), 1.0, whale=True); H = heater((1.9, 1.9, 0), 0.9); W = glass(box((7, 7.6, 1.0), (0.1, 0.45, 0.75), (0, -0.3, 0)), 0.36); K(W, "scale", 1, (7, 7.6, 2.0)); K(W, "location", 1, (0, -0.3, 1.0)); K(W, "scale", f(0.5), (7, 7.6, 4.6)); K(W, "location", f(0.5), (0, -0.3, 2.3))
        D = dale((-1.5, 0.7, 0), 18); G = gary((1.5, 0.7, 0), -18); fl = f(0.5)
        for i, Q in enumerate((D, G)): K(Q["root"], "location", 1, (Q["root"].location[0], 0.7, 0)); K(Q["root"], "location", fl, (Q["root"].location[0], 0.7, 0.75)); expr(Q, f(0.3), eyes="wide"); [arms(Q, fr, l=(20, 70 if (j + i) % 2 else 35), r=(20, 70 if (j + i) % 2 else 35)) for j, fr in enumerate(range(1, N, 9))]
        for lp in D["legs"] + G["legs"]: [K(lp, "rotation_euler", fr, (R(18 if j % 2 else -18), 0, 0)) for j, fr in enumerate(range(1, N, 9))]
        F = fish((0, -0.8, 0.5), WALL, 1.15); K(F["root"], "location", 1, (0, -0.8, -3.0)); K(F["root"], "location", f(0.3), (0, -0.8, -3.0)); K(F["root"], "location", f(0.44), (0, -0.8, 0.55)); mouth_go(F["mouth"], f(0.46), f(0.96)); finup(F, 0, f(0.56), 110); finup(F, 1, f(0.56), 110)
        bubbles([(-2.2, -1, 0.2), (2.2, -1.2, 0.2), (0.8, -1.6, 0.2)], n=4, rise=4)
        mt = sign("WELCOME", (0, -1.75, 0.45), size=(1.7, 0.1, 0.5), color=(0.5, 0.35, 0.2), tcol=WHITE, tsize=0.38); appear_at(mt, f(0.6))
        caps3("PAST THE TV", "WELCOME TO\nOUR PLACE", "ASSHOLES", (LBLUE, YEL, RED), cuts=(0.42, 0.82))
        cam_key(c, 1, (0.2, -6.8, 2.5), (0, 0.4, 1.9), lens=28); cam_key(c, N, (0, -5.6, 2.2), (0, 0.4, 1.9), lens=28)

    elif name in ("bottom", "bubble"):
        under(); recliner((0, 0.9, 0), 0, 1.35); D = dale((-0.42, 0.7, 0), 4); G = gary((0.42, 0.7, 0), -4)
        for Q in (D, G): sit(Q, 0.98, -80, l=(45, 0), r=(45, 0)); Q["root"].scale = (0.9,) * 3; [ball((0.3, 0.26, 0.28), SKIN, (s * 0.3, -0.26, 0.14), Q["neck"]) for s in (-1, 1)]
        t_ = tv((-2.4, 2.4, 0), 0.9, whale=True); t_.rotation_euler = (0, R(-12), 0); s_, w = shack((4.2, 8.0, -0.4), 0.9); s_.rotation_euler = (0, R(14), R(-15))
        if name == "bottom":
            for Q in (D, G): expr(Q, 1, eyes="wide"); K(Q["neck"], "rotation_euler", f(0.48), (0, 0, 0)); K(Q["neck"], "rotation_euler", f(0.6), (R(-32), 0, 0))
            bubbles([(-0.4, -0.1, 2.5), (0.45, -0.1, 2.5)], n=2, rise=6, size=0.12, per=40)
            for i, (x, y, z, col, k) in enumerate(((-3, 4, 2.9, PERCH, "perch"), (3.5, 6, 3.6, PIKE, "pike"), (-4, 7, 4.6, MUSKY, "musky"))): F = fish((x, y, z), col, 0.7, kind=k); F["root"].rotation_euler = (0, R(90 if i % 2 == 0 else -90), 0); d = 1 if i % 2 == 0 else -1; K(F["root"], "location", 1, (x, y, z), "LINEAR"); K(F["root"], "location", N, (x + 4.5 * d, y, z), "LINEAR")
            caps3("BOTTOM OF\nTHE LAKE", "HOLDING THEIR\nBREATH", "LIKE THE MOON", (LBLUE, WHITE, CREAM), cuts=(0.4, 0.66)); tint(0.2)
            cam_key(c, 1, (0.4, -5.2, 2.2), (0, 0.8, 1.9), lens=28); cam_key(c, f(0.42), (0.2, -6.0, 2.2), (0, 0.8, 2.0), lens=28); cam_key(c, f(0.75), (0.1, -7.6, 1.7), (0, 2.0, 4.4), lens=24); cam_key(c, N, (0, -7.8, 1.6), (0, 2.0, 4.6), lens=24)
        else:
            F = fish((2.6, 0.0, 0.8), WALL, 0.95, rot=-35, brow="sad"); r_ = F["root"]; K(r_, "location", 1, (3.6, -0.2, 1.1)); K(r_, "location", f(0.2), (1.6, -0.5, 0.75)); sway(r_, f(0.2), N, 4, 14); finup(F, 0, f(0.28), 80, 60)
            b = bill(None, (1.05, -0.9, 1.95), 1.0); K(b, "scale", 1, (1, 1, 1)); K(b, "location", 1, (3.0, -0.7, 2.2)); K(b, "location", f(0.2), (1.05, -0.95, 1.9)); K(b, "location", f(0.4), (1.05, -0.95, 1.9)); K(b, "location", f(0.52), (0.6, -0.55, 1.2)); mouth_go(F["mouth"], f(0.2), f(0.4)); arms(G, f(0.4), l=(45, 0), r=(45, 0)); arms(G, f(0.5), l=(70, -10), r=(72, -10))
            expr(G, f(0.55), eyes="closed"); expr(G, f(0.62), eyes="normal"); K(G["neck"], "rotation_euler", f(0.5), (0, 0, 0)); K(G["neck"], "rotation_euler", f(0.6), (R(12), 0, 0))
            bb = ball((0.2, 0.2, 0.2), (1.3, 1.7, 1.9), (0.25, 0.2, 1.95), sub=2); ba = f(0.68); K(bb, "scale", 1, (0, 0, 0), "CONSTANT"); K(bb, "scale", ba, (0.02,) * 3); K(bb, "location", ba, (0.22, 0.28, 1.95)); K(bb, "scale", ba + 10, (0.3,) * 3); K(bb, "location", ba + 10, (0.16, 0.05, 2.0)); K(bb, "location", N, (0.1, -0.1, 2.85)); K(D["neck"], "rotation_euler", f(0.7), (0, 0, 0)); K(D["neck"], "rotation_euler", f(0.78), (0, 0, R(40)))
            caps3("PAYS HIM BACK", "ONE LITTLE\nBUBBLE", None, (YEL, LBLUE, LBLUE), cuts=(0.6, 0.8)); tint(0.18)
            cam_key(c, 1, (0.6, -5.4, 2.4), (0.4, 0.8, 2.1), lens=28); cam_key(c, N, (0.4, -3.4, 2.5), (0.35, 0.8, 2.35), lens=28)

    elif name == "rescue":
        ct = f(0.48); under(hx=0.0); recliner((0.9, 1.2, 0), 0, 1.1); B = buick((-9, 0.2, 0.2), 90, 0.85); r_ = B["root"]; z = R(90); bb_ = []
        K(r_, "location", 1, (-8, 0.2, 0.1)); K(r_, "location", f(0.16), (-0.1, 0.2, 0.1)); K(r_, "location", f(0.28), (-0.1, 0.2, 0.1)); K(r_, "location", ct, (0.6, 1.5, 9.5)); K(r_, "rotation_euler", f(0.28), (0, 0, z)); K(r_, "rotation_euler", f(0.38), (R(-35), 0, z))
        ps = []
        for who, y in ((dale, -0.25), (gary, 0.85)): Q = who((0, 0, 0), 0); Q["root"].parent = r_; Q["root"].location = (0, y, 1.62); Q["root"].scale = (0.85,) * 3; face(Q, -90 if False else 0); sit(Q, 0.92, -80); [arms(Q, fr, l=(150, 20 if i % 2 else 45), r=(150, 45 if i % 2 else 20)) for i, fr in enumerate(range(1, ct, 7))]; expr(Q, 1, eyes="wide"); appear_at(Q["root"], f(0.2)); Q["root"].rotation_euler = (0, 0, R(-40)); ps.append(Q)
        O = B["old"]; K(O["neck"], "rotation_euler", 1, (0, 0, R(-75))); talk(O, 1, ct)
        rnd = random.Random(2)
        for i in range(16): o = ball((0.2,) * 3, (0.8, 0.95, 1), (0, 0, 0), sub=2); a = f(0.14) + i * 3; x = rnd.uniform(-2, 2); K(o, "location", a, (x, -1, 0.2), "LINEAR"); K(o, "location", a + 30, (x, -1, 7), "LINEAR"); K(o, "scale", 1, (0, 0, 0), "CONSTANT"); K(o, "scale", a, (0.2,) * 3, "CONSTANT")
        X = 300; plane((90, 160), SNOWF, (X, 60, 0)); box((140, 0.5, 160), (0.97, 0.75, 0.62), (X, 100, 20)); [cone(2.6, 0, rnd.uniform(6, 11), (0.2, 0.35, 0.33), (X - 50 + i * 4, 90, 4), verts=6) for i in range(26)]; cyl(2.3, 0.08, WHITE, (X, 3, 0.03), verts=20); cyl(2.0, 0.1, WATER, (X, 3, 0.04), verts=20)
        B2 = buick((X, 3, -6), 25, 0.85); q = B2["root"]; sp = ct + 4; zz = R(-30)
        for fr, p_, e in ((ct, (X, 3, -5), (R(-60), 0, zz)), (sp, (X, 3, -3.5), (R(-60), 0, zz)), (sp + 8, (X - 0.2, 2.3, 2.0), (R(-32), 0, zz)), (sp + 14, (X - 0.4, 1.6, 1.8), (R(0), 0, zz)), (sp + 21, (X - 0.6, 0.9, 0), (R(8), 0, zz)), (sp + 26, (X - 0.6, 0.8, 0), (0, 0, zz)), (N, (X - 1.2, -1.2, 0), (0, 0, zz))): K(q, "location", fr, p_); K(q, "rotation_euler", fr, e)
        for who, y in ((dale, -0.25), (gary, 0.85)): Q = who((0, 0, 0), 0); Q["root"].parent = q; Q["root"].location = (0, y, 1.62); Q["root"].scale = (0.85,) * 3; sit(Q, 0.92, -80); Q["root"].rotation_euler = (0, 0, R(25)); expr(Q, 1, eyes="wide", mouth="huge"); expr(Q, sp + 30, mouth="flat"); arms(Q, 1, l=(160, 25), r=(160, 25)); arms(Q, sp + 24, l=(160, 25), r=(160, 25)); arms(Q, sp + 34, l=(45, 5), r=(45, 5))
        talk(B2["old"], sp + 20, N); sparks(sp, sp + 26, (X, 3, 0.4), n=46, color=LBLUE, spread=5, size=0.3); sparks(sp, sp + 26, (X, 3, 0.4), n=14, color=ICE, spread=5, size=0.5, seed=7)
        for k, (t0, x, zt) in enumerate(((0.64, -2.0, 1.9), (0.76, 1.4, 3.3), (0.88, -2.2, 3.0))): t = text("HONK", 0.6, YEL, (X + x, 0, zt), extrude=0.04); t.rotation_euler = (R(90), R((-12, 10, -6)[k]), 0); appear_at(t, f(t0)); hide_from(t, f(t0 + 0.1))
        caps3("THE BUICK\nCOMES BACK", "STILL LOST.\nSTILL HONKING.", "CRANKY OLD\nBASTARD", (WHITE, YEL, RED), cuts=(0.46, 0.8))
        cam_key(c, 1, (0.2, -8.2, 2.7), (0, 0.5, 2.1), lens=28); cam_key(c, f(0.28), (0.2, -7.8, 2.6), (0, 0.5, 2.1), lens=28); cut(ct, (0.2, -9.2, 4.0), (0.3, 1.5, 6.5), 28, (X + 0.3, -9.6, 2.9), (X, 2, 2.6), 28); cam_key(c, N, (X - 0.2, -8.6, 2.5), (X - 0.5, 1, 2.2), lens=28)

    elif name == "fresh":
        ct = f(0.4); lake(sky=(0.29, 0.39, 0.52)); snowfall(); s_, w = shack((6, 2.6, 0), 0.85, col=(0.85, 0.3, 0.2), glow=True, new=True); G = gary((2.6, 0.6, 0), -90); rp = bar((0, 0, 0), (3.2, 1.3, 0.3), 0.04, WOODD)
        tag = sign("NEW!", (0.2, -1.5, 2.65), size=(1.0, 0.06, 0.45), color=YEL, tcol=RED, tsize=0.36, parent=s_); walk(G, 1, ct - 6, (2.6, 0.4, 0), (-0.9, 0.4, 0), step=7); K(s_, "location", 1, (5.6, 2.8, 0), "LINEAR"); K(s_, "location", ct - 6, (1.7, 2.8, 0), "LINEAR"); K(rp, "location", 1, (4.0, 1.1, 0.95), "LINEAR"); K(rp, "location", ct - 6, (0.4, 1.1, 0.95), "LINEAR"); rp.rotation_euler = (0, R(85), R(25)); [K(G["torso"], "rotation_euler", fr, (R(20), 0, 0)) for fr in (1, ct)]
        arms(G, 1, l=(-30, 10), r=(-30, 10)); H0 = heater((0, 0, 0), 0.7); K(H0, "location", 1, (0.0, 0, 0)); H0.parent = s_; H0.location = (-1.9, -1.0, 0.0); 
        D0 = dale((-1.7, 2.2, 0), 25)
        # drilling
        X = 300; plane((60, 110), SNOWF, (X, 40, 0)); box((90, 0.5, 40), (0.72, 0.86, 1.0), (X, 60, 15)); rnd = random.Random(5); [cone(2.2, 0, rnd.uniform(5, 9), (0.25, 0.42, 0.4), (X - 30 + i * 3.1, 52, 3.4), verts=6) for i in range(20)]; shack((X + 1.0, 4.6, 0), 1.05, col=(0.85, 0.3, 0.2), new=True); heater((X - 1.9, -0.6, 0), 0.85); hole((X, -0.6, 0.0), 0.5)
        G2 = gary((X + 0.15, 0.35, 0), 0); D = dale((X - 1.45, 1.1, 0), 20); au = empty("aug", None, (X, -0.6, 0)); cyl(0.07, 2.2, METAL, (0, 0, 0.6), au); box((1.1, 0.14, 0.14), INK, (0, 0.02, 1.75), au); box((0.5, 0.4, 0.4), RED, (0, 0, 1.95), au)
        for k in range(7): b_ = box((0.6, 0.2, 0.05), ORANGE, (0, 0, -0.35 + k * 0.26), au, rot=(R(20), 0, k * 0.9))
        dn = f(0.68); sp_ = [o for o in au.children if tuple(round(v, 2) for v in o.scale) == (0.6, 0.2, 0.05)]
        for i, o in enumerate(sp_): K(o, "rotation_euler", ct, (R(20), 0, i * 0.9), "LINEAR"); K(o, "rotation_euler", dn, (R(20), 0, i * 0.9 + 40), "LINEAR")
        K(au, "location", ct, (X, -0.6, 0.45), "LINEAR"); K(au, "location", dn, (X, -0.6, -0.2), "LINEAR"); arms(G2, ct, l=(72, 2), r=(72, 2)); [K(G2["torso"], "rotation_euler", fr, (R(10), 0, R(2 if i % 2 else -2)), "LINEAR") for i, fr in enumerate(range(ct, dn, 2))]; K(G2["torso"], "rotation_euler", dn + 6, (0, 0, 0)); hide_from(au, dn + 4); arms(G2, dn, l=(72, 2), r=(72, 2)); arms(G2, dn + 10, l=(30, 60), r=(30, 60)); talk(G2, dn + 2, f(0.97))
        for k in range(5): sparks(ct + k * max(4, (dn - ct) // 6), ct + k * max(4, (dn - ct) // 6) + 14, (X, -0.6, 0.2), n=10, color=WHITE, spread=1.7, size=0.15, seed=k)
        expr(D, ct, eyes="normal"); K(D["neck"], "rotation_euler", f(0.8), (0, 0, 0)); K(D["neck"], "rotation_euler", f(0.9), (R(22), 0, R(15))); K(G2["neck"], "rotation_euler", f(0.9), (0, 0, 0)); K(G2["neck"], "rotation_euler", N, (R(24), 0, 0))
        caps3("BRAND-NEW SHACK", "BEST DAMN NIGHT\nOF MY LIFE", "LET'S GO AGAIN", (WHITE, YEL, RED), cuts=(0.62, 0.87))
        cam_key(c, 1, (0.6, -8.6, 2.6), (0.4, 1, 2.0), lens=28); cut(ct, (0.3, -8.2, 2.5), (0.2, 1, 2.0), 28, (X + 0.2, -6.8, 2.6), (X - 0.2, 0.5, 1.9), 28); cam_key(c, N, (X - 0.1, -5.6, 2.6), (X - 0.25, 0.3, 1.6), lens=28)

    h.finalize_caps()
    bpy.context.scene.frame_set(1)
    return N


if __name__ == "__main__":
    k = int(sys.argv[1]); N = int(sys.argv[2]); out = sys.argv[3]
    build(SHOTS[k][1], N)
    from kit import render_frames
    render_frames(out, N)
# composed with cap_y=1345 (captions lower, so they don't cover the fish faces)
