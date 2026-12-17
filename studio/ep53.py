"""Episode 53: The Conveyor Belt (random pick 2026-12-12-A)."""
import sys, random, math
sys.path.insert(0, "/home/claude/deadhead-dale/studio")

S = [l for l in '''Dale's at a conveyor-belt sushi place in Des Moines, in the seat right where the belt comes out of the kitchen.
First plate, two pieces of tuna, fine. Second plate, one wet sock, and the sock winks at him, the nasty little shit.
Third plate is a lobster in a tiny tuxedo, riding the belt like a goddamn parade float and waving at nobody.
Dale grabs a California roll, and the lady next to him slaps his hand and says she's been waiting on that one for an hour, the greedy old bat.
Then the belt brings his own wallet. He checks his pocket. Empty. The belt's a goddamn pickpocket.
Then his truck keys, then his left boot, then his high school yearbook, open to the page where he looks like a fucking potato.
The chef is an octopus rolling eight rolls at once and flipping Dale off with a ninth arm nobody's ever asked about.
Dale reaches for the yearbook, the belt grabs his sleeve, and it pulls him right on, the hungry bastard.
Now he's riding sideways between a salmon roll and a bowl of edamame that won't shut the hell up about its podcast.
Through the little flap into the kitchen, and the kitchen is the ocean. Waves, seagulls, a shipwreck, the whole damn thing.
A tuna treads water next to him and says, oh, now you know how it feels, asshole.
A sea turtle runs a bar on the shipwreck, and it's happy hour, so Dale has two beers and a little cry, for shit's sake.
The belt carries him out the other flap, back around the restaurant, soaking wet, with a starfish stuck to his face who says she's his wife now.
The starfish takes one look at the place, says she's not living like this, and walks to the bathroom forever, the stuck-up bitch.
The waiter is a sloth with a notepad who's been walking toward Dale since he sat down, and he's still not fucking there.
Dale's empty plates are stacked to the ceiling, and the stack leans on purpose just to make him nervous, the passive-aggressive prick.
The check comes around on the belt: three hundred and twelve dollars, plus one boot, plus one emotional starfish.
Dale pays out of the wallet the belt gave back, which is somehow full of some other poor bastard's money.
He's halfway out the door when the spicy tuna comes around the bend, so he turns right the hell around and sits back down in the same seat.'''.split("\n")]

SHOTS = list(enumerate(['seat', 'sock', 'lobster', 'slap', 'wallet', 'stuff', 'chef', 'grab', 'riding', 'ocean', 'tuna', 'bar', 'starfish',
                        'leaves', 'sloth', 'stack', 'check', 'pay', 'again']))

SFX = {"seat": [(0.03, "beltclink", 1.0), (0.5, "gallery", 0.3)],
       "sock": [(0.08, "cha", 0.3), (0.46, "splat", 0.7), (0.68, "squeak", 0.8)],
       "lobster": [(0.05, "drumline", 0.8), (0.82, "crow", 0.2)],
       "slap": [(0.1, "beltclink", 0.4), (0.29, "handslap", 1.0), (0.6, "clockchime", 0.4)],
       "wallet": [(0.05, "beltclink", 0.4), (0.45, "pocket", 0.6), (0.82, "rimshot", 0.5)],
       "stuff": [(0.03, "keyjingle", 0.9), (0.22, "thud", 0.6), (0.48, "pageflip", 0.7), (0.82, "laugh", 0.4)],
       "chef": [(0.05, "roller", 0.6), (0.3, "sizzle", 0.3), (0.58, "boing", 0.7)],
       "grab": [(0.25, "sleevegrab", 1.0), (0.82, "burp", 0.5)],
       "riding": [(0.03, "beltclink", 0.8), (0.5, "whispers", 0.6)],
       "ocean": [(0.06, "whoosh", 0.4), (0.3, "shipwreck", 1.0)],
       "tuna": [(0.02, "splat", 0.5), (0.1, "shipwreck", 0.5), (0.85, "trombone", 0.3)],
       "bar": [(0.12, "beercan", 0.8), (0.42, "beercan", 0.8), (0.66, "sob", 0.8)],
       "starfish": [(0.04, "exitdoor", 0.4), (0.3, "snowsteps", 0.2), (0.48, "kiss", 0.8), (0.76, "organ", 0.5)],
       "leaves": [(0.06, "gasp", 0.4), (0.48, "steps", 0.4), (0.78, "slam", 1.0)],
       "sloth": [(0.05, "slowmo", 0.8), (0.5, "clockchime", 0.6), (0.8, "snore", 0.4)],
       "stack": [(0.04, "platestack", 1.0), (0.4, "platestack", 0.9), (0.72, "gasp", 0.4)],
       "check": [(0.06, "receipt", 1.0), (0.62, "thud", 0.5), (0.82, "tinysobs", 0.5)],
       "pay": [(0.05, "blanketrip", 0.5), (0.3, "cha", 0.8), (0.75, "tada", 0.4)],
       "again": [(0.03, "steps", 0.6), (0.32, "choir", 0.8), (0.52, "scratch", 0.6), (0.82, "beltclink", 0.8)]}

INK = (0.08, 0.08, 0.1); GOLD = (0.95, 0.75, 0.15); RED = (0.85, 0.12, 0.1); YEL = (0.98, 0.8, 0.1); GREEN = (0.15, 0.55, 0.3); LBLUE = (0.5, 0.78, 1.0); PINK = (0.98, 0.6, 0.7)
ORANGE = (0.97, 0.5, 0.1); WOOD = (0.62, 0.42, 0.24); WOODD = (0.34, 0.21, 0.13); METAL = (0.72, 0.74, 0.78); GRAY = (0.45, 0.45, 0.48); CREAM = (0.95, 0.9, 0.75); RICE = (0.97, 0.97, 0.93); TUNA = (0.85, 0.2, 0.25); SALM = (1.0, 0.55, 0.35)
NORI = (0.06, 0.14, 0.1); LOB = (0.88, 0.2, 0.12); OCTO = (0.75, 0.35, 0.6); OCTD = (0.95, 0.62, 0.8); STAR = (1.0, 0.55, 0.25); TURT = (0.3, 0.6, 0.45); SHELL = (0.45, 0.35, 0.2); FURS = (0.58, 0.47, 0.36); SEA = (0.12, 0.5, 0.75); TEAL = (0.18, 0.5, 0.5); PURP = (0.5, 0.35, 0.65); BLUEF = (0.25, 0.38, 0.6)
BZ = 1.12; BY = -1.2


def build(name, N):
    import bpy
    from mathutils import Vector
    from common import tools
    from kit import (reset, person, cam_key, arms, walk, expr, talk, face, hide_from, K, box, ball, cyl, cone, plane, text, empty, mat,
                     R, WHITE, BLACK, SKIN, BROWN, BOOT, MOUTH, PLAID, sign)
    h = tools(N); f = h.f; appear_at = h.appear_at; caps3 = h.caps3; cut = h.cut; mouth_go = h.mouth_go
    facebits = h.facebits; drips = h.drips; hop = h.hop; puff = h.puff; sparks = h.sparks; c = None

    def bar(p, q, r, col, parent=None, verts=6):
        p, q = Vector(p), Vector(q); o = cyl(r, (q - p).length, col, (p + q) / 2, parent, verts=verts); o.rotation_euler = (q - p).to_track_quat("Z", "Y").to_euler(); return o

    def glass(o, a):
        col = o.data.materials[0].diffuse_color; m = bpy.data.materials.new("gl"); m.diffuse_color = (col[0], col[1], col[2], a); o.data.materials[0] = m; o.display.show_shadows = False; return o

    # ------------------------------------------------------------ set
    def rest(block=True, speed=1.1, belt=True, rightflap=False, guests=True):
        """Sushi bar: counter + belt along x at y=BY, Dale's seat behind it at (0.35, 0.3)."""
        reset((0.04, 0.025, 0.03)); bpy.context.scene.view_settings.exposure = 0.75
        plane((40, 40), (0.5, 0.36, 0.24)); box((24, 0.2, 2.0), TEAL, (0, 4.2, 1.0)); box((24, 0.2, 5), CREAM, (0, 4.3, 4.3)); box((24, 0.3, 0.16), WOODD, (0, 4.1, 2.05)); box((24, 0.3, 0.3), WOODD, (0, 4.1, 5.6))
        for x in range(-6, 7, 3): box((0.2, 0.25, 6), WOODD, (x + 1.5, 4.1, 3))
        for i, x in enumerate((-2.6, -0.2, 2.3)): l = empty("lan", None, (x, 2.2, 4.55)); ball((0.75, 0.75, 0.95), RED, (0, 0, 0), l, sub=2); [cyl(0.2, 0.1, INK, (0, 0, z), l) for z in (-0.46, 0.46)]; bar((x, 2.2, 5), (x, 2.2, 7), 0.02, INK); [K(l, "rotation_euler", fr, (0, R(4 if (j + i) % 2 else -4), 0)) for j, fr in enumerate(range(1, N + 30, 30))]
        for x, s in ((1.2, "DES MOINES"),): sign(s, (x, 4.05, 3.15), size=(2.3, 0.08, 0.55), color=INK, tcol=YEL, tsize=0.42)
        w = empty("wave", None, (-1.6, 4.12, 3.2)); cyl(0.6, 0.05, RED, (0, 0, 0), w, rot=(R(90), 0, 0), verts=20); [box((0.9, 0.06, 0.08), WHITE, (0, -0.03, z), w) for z in (-0.2, 0.0, 0.2)]
        if belt: beltline(speed)
        if block:
            box((6, 1.5, 3.4), WOODD, (-4.95, BY + 0.05, 1.7)); box((5.6, 1.52, 0.5), RED, (-4.8, BY + 0.03, 3.1)); text("KITCHEN", 0.34, WHITE, (-2.75, BY - 0.76, 3.1), extrude=0.02)
            box((0.1, 1.15, 1.3), INK, (-1.93, BY, 1.85))
            for k in range(3): n = empty("nor", None, (-1.86, BY - 0.38 + k * 0.38, 2.5)); box((0.06, 0.36, 1.1), RED, (0, 0, -0.55), n); box((0.07, 0.2, 0.2), WHITE, (0, 0, -0.5), n); [K(n, "rotation_euler", fr, (0, R(-28 if (j + k) % 2 else -8), 0)) for j, fr in enumerate(range(1, N + 10, 10))]
        if guests:
            for x, y, col in ((3.4, 2.6, (0.3, 0.45, 0.7)), (-3.2, 2.8, (0.7, 0.5, 0.3))): G = person("g", shirt=col, hat=None, mustache=False, hair=INK); G["root"].location = (x, y, 0)

    def beltline(speed=1.1, y=BY, z=BZ, front=WOOD, x0=-16, x1=10, legs=True):
        if legs: box((26, 1.2, z - 0.1), front, (0, y, (z - 0.1) / 2)); [box((0.06, 0.04, z - 0.2), WOODD, (k * 0.8, y - 0.61, z / 2 - 0.05)) for k in range(-9, 10)]
        box((26, 1.25, 0.14), METAL, (0, y, z - 0.1)); box((26, 0.9, 0.06), INK, (0, y, z - 0.02)); g = empty("slats", None, (0, y, z + 0.015)); n = int((x1 - x0) / 0.5)
        for i in range(n): box((0.06, 0.88, 0.02), (0.32, 0.32, 0.36), (x0 + i * 0.5, 0, 0), g)
        K(g, "location", 1, (0, y, z + 0.015), "LINEAR"); K(g, "location", N, (speed * (N - 1) / 24 % 6, y, z + 0.015), "LINEAR") if speed * N / 24 < 6 else K(g, "location", N, (6.0, y, z + 0.015), "LINEAR")

    def plate(col=LBLUE, s=1.0, parent=None):
        g = empty("plate", parent, (0, 0, 0)); g.scale = (s,) * 3; cyl(0.4, 0.05, WHITE, (0, 0, 0.06), g, verts=16); cyl(0.42, 0.03, col, (0, 0, 0.05), g, verts=16); return g

    def slide(g, x0, x1, f0=1, f1=None, y=BY, z=BZ):
        K(g, "location", f0, (x0, y, z), "LINEAR"); K(g, "location", f1 or N, (x1, y, z), "LINEAR")

    def nigiri(g, x=0, col=TUNA, s=1.0, y=0):
        ball((0.5 * s, 0.3 * s, 0.28 * s), RICE, (x, y, 0.2 * s + 0.03), g, sub=2); box((0.5 * s, 0.28 * s, 0.1 * s), col, (x, y, 0.35 * s + 0.03), g); [box((0.02, 0.285 * s, 0.1 * s + 0.005), WHITE, (x + d * s, y, 0.352 * s + 0.03), g) for d in (-0.12, 0.02, 0.16)]

    def roll(g, x=0, y=0, s=1.0, core=ORANGE, up=False):
        o = empty("roll", g, (x, y, 0.2 * s + 0.06)); o.scale = (s,) * 3
        if not up: o.rotation_euler = (R(90), 0, 0)
        cyl(0.2, 0.3, RICE, (0, 0, 0), o, verts=14); cyl(0.165, 0.31, NORI, (0, 0, 0), o, verts=14); cyl(0.14, 0.32, RICE, (0, 0, 0), o, verts=14); cyl(0.07, 0.33, core, (0.03, 0, 0), o, verts=8); cyl(0.05, 0.33, GREEN, (-0.06, 0.02, 0), o, verts=8); return o

    def wallet(g, s=1.0, open_=False):
        o = empty("wal", g, (0, 0, 0.3 * s)); o.scale = (s,) * 3; box((0.7, 0.14, 0.45), BROWN, (0, 0, 0), o); box((0.72, 0.15, 0.04), WOODD, (0, 0, 0.1), o); box((0.6, 0.05, 0.16), (0.45, 0.7, 0.45), (0, 0, 0.27), o); text("DALE", 0.2, GOLD, (0, -0.08, -0.08), o, extrude=0.005); return o

    def sock(g):
        o = empty("sock", g, (0, 0, 0.1)); box((0.34, 0.3, 0.75), WHITE, (0.0, 0, 0.5), o); box((0.6, 0.32, 0.3), WHITE, (-0.14, 0, 0.14), o); [box((0.35, 0.31, 0.05), col, (0, 0, z), o) for col, z in ((RED, 0.78), ((0.2, 0.3, 0.8), 0.69))]; box((0.2, 0.33, 0.2), (0.75, 0.75, 0.7), (-0.36, 0, 0.13), o)
        m = facebits(o, (0, -0.17, 0.5), s=0.85, mouth_w=0.2); lid = box((0.17, 0.06, 0.2), (0.85, 0.85, 0.82), (0.128, -0.2, 0.5), o); lin = box((0.16, 0.07, 0.03), BLACK, (0.128, -0.2, 0.47), o); drips(o, [(-0.4, -0.1, 0.1), (0.15, -0.16, 0.25)], 1, N, fall=0.5, size=0.06); return dict(root=o, mouth=m, lid=(lid, lin))

    def lobster(loc, s=1.0):
        g = empty("lobster", None, loc); g.scale = (s,) * 3; b = empty("lb", g, (0, 0, 0)); TUX = INK
        for k in range(4): ball((0.58 - k * 0.04, 0.46, 0.36), TUX if k < 3 else LOB, (0, 0, 0.25 + k * 0.28), b)
        cone(0.18, 0.02, 0.5, WHITE, (0, -0.22, 0.72), b, rot=(R(180), 0, 0), verts=3); [cone(0.1, 0.02, 0.16, RED, (x * 0.08, -0.28, 1.0), b, rot=(0, R(-90 * x), 0), verts=4) for x in (-1, 1)]; [box((0.1, 0.02, 0.5), LOB, (x * 0.18, 0.2, 0.05), b, rot=(0, R(x * 15), 0)) for x in (-1, 1)]
        hd = empty("lh", b, (0, -0.02, 1.35)); ball((0.5, 0.46, 0.46), LOB, (0, 0, 0), hd, sub=2); m = facebits(hd, (0, -0.22, 0.02), s=0.75); [cyl(0.015, 0.9, LOB, (x * 0.3, -0.1, 0.5), hd, rot=(0, R(x * 35), 0), verts=4) for x in (-1, 1)]
        cyl(0.2, 0.03, INK, (0, 0, 0.23), hd); cyl(0.14, 0.26, INK, (0, 0, 0.36), hd); cyl(0.145, 0.06, RED, (0, 0, 0.28), hd); cl = []
        for x in (-1, 1): a = empty("claw", b, (x * 0.27, 0, 1.0)); cyl(0.07, 0.45, TUX, (0, 0, -0.2), a, verts=6); cyl(0.085, 0.08, WHITE, (0, 0, -0.4), a, verts=8); ball((0.32, 0.24, 0.42), LOB, (0, 0, -0.62), a); box((0.1, 0.1, 0.3), LOB, (x * 0.12, 0, -0.85), a); cl.append(a)
        return dict(root=g, head=hd, mouth=m, claws=cl)

    def dale(loc=(0.35, 0.3, 0), rot=0, sockfoot=False, star=False, **kw):
        D = person("dale", **kw); D["root"].location = loc; face(D, rot)
        if sockfoot: box((0.36, 0.48, 0.24), WHITE, (0, -0.06, -0.82), D["legs"][1]); box((0.37, 0.12, 0.25), RED, (0, -0.26, -0.82), D["legs"][1])
        return D

    def lady(loc, rot=0):
        L = person("lady", shirt=PURP, pants=GRAY, hat=None, belly=False, mustache=False, hair=(0.85, 0.85, 0.88)); L["root"].location = loc; face(L, rot); ball((0.5, 0.5, 0.5), (0.85, 0.85, 0.88), (0, 0.05, 1.0), L["neck"]); ball((0.95, 0.5, 0.8), (0.85, 0.85, 0.88), (0, 0.22, 0.45), L["neck"], sub=2)
        for x in (-0.15, 0.15): [box(s_, GOLD, (x + dx, -0.43, 0.4 + dz), L["neck"]) for s_, dx, dz in (((0.26, 0.03, 0.03), 0, 0.12), ((0.26, 0.03, 0.03), 0, -0.12), ((0.03, 0.03, 0.24), 0.12, 0), ((0.03, 0.03, 0.24), -0.12, 0))]
        [ball((0.14, 0.14, 0.14), WHITE, (x, -0.3, 0.78), L["torso"]) for x in (-0.28, -0.14, 0, 0.14, 0.28)]; return L

    def starfish(parent=None, loc=(0, 0, 0), s=1.0, legs=False):
        g = empty("star", parent, loc); g.scale = (s,) * 3; ball((0.7, 0.3, 0.7), STAR, (0, 0, 0), g, sub=2); tips = []
        for k in range(5): a = math.pi / 2 + k * 2 * math.pi / 5; t = empty("tip", g, (0, 0, 0)); t.rotation_euler = (0, math.pi / 2 - a, 0); o = cone(0.3, 0.07, 0.75, STAR, (0, 0, 0.5), t, verts=6); o.scale = (1, 0.5, 1); [ball((0.09, 0.06, 0.09), (1, 0.8, 0.55), (0, -0.15, z), t) for z in (0.4, 0.6)]; tips.append(t)
        m = facebits(g, (0, -0.16, 0.06), s=0.85); [box((0.14, 0.03, 0.03), INK, (x * 0.2, -0.19, 0.2), g, rot=(0, R(-x * 30), 0)) for x in (-1, 1)]; return dict(root=g, tips=tips, mouth=m)

    def veil(S_):
        v = empty("veil", S_["root"], (0, 0, 0.62)); cone(0.5, 0.12, 0.8, WHITE, (0, 0.14, 0.05), v, verts=10); [ball((0.14, 0.12, 0.14), PINK, (x, -0.06, 0.34), v) for x in (-0.16, 0, 0.16)]; return v

    def fish(loc, col=BLUEF, s=1.0, rot=0, brow=None):
        g = empty("fish", None, loc); g.scale = (s,) * 3; g.rotation_euler = (0, 0, R(rot)); H = 1.2; ball((0.95, 0.8, 2.1), col, (0, 0, H), g, sub=2); ball((0.7, 0.6, 1.7), (0.82, 0.86, 0.92), (0, -0.15, H - 0.15), g, sub=2)
        [box((0.5, 0.1, 0.2), col, (x * 0.24, 0, 0.1), g, rot=(0, R(x * 35), 0)) for x in (-1, 1)]; [cone(0.1, 0, 0.2, YEL, (0, 0.45, H + z), g, rot=(R(-90), 0, 0), verts=4) for z in (-0.5, -0.2, 0.1)]
        m = facebits(g, (0, -0.42, H + 0.5), s=1.3, brow=brow, mouth_w=0.3); fins = []
        for x in (-1, 1): a = empty("fin", g, (x * 0.42, -0.05, H + 0.1)); ball((0.16, 0.3, 0.7), col, (0, 0, -0.3), a); a.rotation_euler = (0, R(-x * 40), 0); fins.append(a)
        return dict(root=g, mouth=m, fins=fins)

    def octochef(loc):
        g = empty("octo", None, loc); ball((1.5, 1.2, 1.7), OCTO, (0, 0, 2.2), g, sub=2); ball((1.2, 1.0, 0.8), OCTO, (0, 0, 1.45), g, sub=2); m = facebits(g, (0, -0.6, 2.2), s=1.8, brow="angry"); cyl(0.5, 0.35, WHITE, (0, 0, 3.05), g, verts=12); [ball((0.6, 0.6, 0.55), WHITE, (0.28 * math.cos(a), 0.28 * math.sin(a), 3.4), g) for a in (0, 1.57, 3.14, 4.71)]
        box((0.9, 0.06, 0.16), RED, (0, -0.48, 2.95), g); ball((0.16, 0.06, 0.16), WHITE, (0, -0.53, 2.95), g); return dict(root=g, mouth=m)

    def tentacle(pts, col=OCTO, r0=0.17, parent=None):
        for i in range(len(pts) - 1): r = r0 * (1 - 0.5 * i / len(pts)); bar(pts[i], pts[i + 1], r, col, parent, verts=8); ball((2.1 * r,) * 3, col, pts[i + 1], parent)

    def yearbook(g, s=1.0):
        o = empty("yb", g, (0, 0, 0.12)); o.scale = (s,) * 3; o.rotation_euler = (R(-12), 0, 0)
        for x in (-1, 1):
            p = empty("pg", o, (0, 0, 0)); p.rotation_euler = (0, 0, R(x * 12)); box((0.9, 0.05, 1.1), (0.15, 0.25, 0.6), (x * 0.46, 0.03, 0.55), p); box((0.84, 0.05, 1.02), CREAM, (x * 0.44, 0, 0.56), p)
            if x < 0: [box((0.2, 0.06, 0.24), (0.8, 0.75, 0.7), (-0.68 + (k % 3) * 0.25, -0.01, 0.85 - (k // 3) * 0.32), p) for k in range(9)]; [ball((0.12, 0.04, 0.15), (0.75, 0.5, 0.4), (-0.68 + (k % 3) * 0.25, -0.04, 0.85 - (k // 3) * 0.32), p) for k in range(9)]
            else:
                box((0.68, 0.06, 0.68), LBLUE, (0.44, -0.01, 0.66), p); ball((0.36, 0.1, 0.5), (0.72, 0.52, 0.3), (0.44, -0.05, 0.62), p, sub=2); [ball((0.03, 0.03, 0.03), WOODD, (0.44 + dx, -0.1, 0.6 + dz), p) for dx, dz in ((-0.1, 0.12), (0.1, -0.1), (-0.06, -0.14))]
                [box((0.035, 0.03, 0.05), BLACK, (0.44 + dx, -0.11, 0.68), p) for dx in (-0.06, 0.06)]; box((0.16, 0.03, 0.04), BROWN, (0.44, -0.12, 0.6), p); box((0.3, 0.08, 0.1), RED, (0.44, -0.08, 0.87), p); text("DALE", 0.16, INK, (0.44, -0.04, 0.2), p, extrude=0.004)
        return o

    def boot(g, s=1.0):
        o = empty("boot", g, (0, 0, 0.08)); o.scale = (s,) * 3; box((0.3, 0.3, 0.6), BOOT, (0.1, 0, 0.4), o); box((0.62, 0.32, 0.26), BOOT, (-0.06, 0, 0.15), o); box((0.66, 0.34, 0.06), INK, (-0.06, 0, 0.02), o); [box((0.2, 0.33, 0.03), YEL, (0.0, 0, 0.3 + k * 0.1), o) for k in range(3)]; return o

    def keys(g, s=1.0):
        o = empty("keys", g, (0, 0, 0.3)); o.scale = (s,) * 3; bpy.ops.mesh.primitive_torus_add(major_radius=0.17, minor_radius=0.025, major_segments=14, minor_segments=5); q = bpy.context.object; q.parent = o; q.rotation_euler = (R(90), 0, 0); q.location = (0, 0, 0.25); q.data.materials.append(mat(METAL))
        for a, col in ((-25, GOLD), (5, METAL)): k_ = empty("k", o, (0, 0, 0.12)); k_.rotation_euler = (0, R(a), 0); cyl(0.11, 0.04, col, (0, 0, -0.05), k_, rot=(R(90), 0, 0)); box((0.07, 0.04, 0.35), col, (0, 0, -0.28), k_); box((0.08, 0.04, 0.04), col, (0.05, 0, -0.4), k_)
        box((0.36, 0.06, 0.2), RED, (0.28, 0, 0.1), o); text("TRUCK", 0.12, WHITE, (0.28, -0.035, 0.1), o, extrude=0.004); return o

    def edamame(g, s=1.0):
        o = empty("eda", g, (0, 0, 0.06)); o.scale = (s,) * 3; cone(0.28, 0.5, 0.5, INK, (0, 0, 0.27), o, verts=14); cyl(0.48, 0.04, (0.2, 0.4, 0.15), (0, 0, 0.51), o, verts=14); rnd = random.Random(2)
        for k in range(11): b = ball((0.36, 0.13, 0.13), (0.42, 0.72, 0.25), (rnd.uniform(-0.3, 0.3), rnd.uniform(-0.3, 0.3), 0.58 + rnd.uniform(0, 0.16)), o, rot=(0, rnd.uniform(-0.6, 0.6), rnd.uniform(0, 3)), sub=2)
        m = facebits(o, (0, -0.44, 0.32), s=0.95); [cyl(0.12, 0.1, RED, (x * 0.5, 0, 0.55), o, rot=(0, R(90), 0)) for x in (-1, 1)]; bpy.ops.mesh.primitive_torus_add(major_radius=0.52, minor_radius=0.035, major_segments=18, minor_segments=5); q = bpy.context.object; q.parent = o; q.rotation_euler = (R(90), 0, 0); q.location = (0, 0.02, 0.6); q.data.materials.append(mat(GRAY))
        mic = empty("mic", o, (0.35, -0.75, 0.15)); cyl(0.03, 0.4, METAL, (0, 0, 0), mic); ball((0.17, 0.17, 0.22), INK, (0, 0, 0.28), mic); return dict(root=o, mouth=m)

    def lying(D, x, z=BZ + 0.62, y=BY):
        """Put Dale sideways on the belt: head toward +x, face to camera."""
        D["root"].rotation_euler = (0, R(90), 0); D["root"].location = (x, y, z)

    def sea(wreck=True, gulls=True, kitchen=True):
        reset((0.22, 0.42, 0.6)); bpy.context.scene.view_settings.exposure = 0.75; plane((200, 200), (0.16, 0.66, 1.0)); rnd = random.Random(3)
        for i in range(60):
            w = rnd.uniform(0.8, 2.6); x, y = rnd.uniform(-12, 12), rnd.uniform(-5, 32); o = box((w, 0.2, 0.16), (0.75, 0.95, 1.1), (x, y, 0.03)); ph = rnd.randint(0, 20); [K(o, "location", 1 + fr, (x + (0.4 if j % 2 else -0.4), y, 0.07 if j % 2 else -0.05)) for j, fr in enumerate(range(ph, N + 24, 24))]
        for x, s in ((-9, 1.2), (6, 1.0), (14, 1.5)): [ball((5 * s, 1.5, 2 * s), WHITE, (x * 2.4 + d * s, 80, 22 + s * 3 + abs(d) * -0.3), sub=2) for d in (-3, 0, 3)]
        ball((7, 1, 7), (1.2, 1.1, 0.6), (14, 85, 33), sub=2)
        if wreck: ship((2.6, 13, -0.6))
        if kitchen:
            fr_ = empty("fridge", None, (-3.0, 8, -0.4)); fr_.rotation_euler = (R(6), R(-12), R(15)); box((1.7, 1.4, 3.2), METAL, (0, 0, 1.6), fr_); box((1.72, 0.04, 0.05), GRAY, (0, -0.71, 2.1), fr_); box((0.08, 0.1, 0.8), GRAY, (0.6, -0.75, 1.5), fr_)
        if gulls:
            for i in range(5):
                g = empty("gull", None, (0, 0, 0)); ball((0.3, 0.7, 0.28), WHITE, (0, 0, 0), g); cone(0.06, 0, 0.2, ORANGE, (0, -0.42, 0), g, rot=(R(90), 0, 0), verts=5); x0 = -5 + i * 2.1; y0 = 4 + i * 1.6; z0 = 3.3 + (i * 1.3) % 2.2; K(g, "location", 1, (x0, y0, z0), "LINEAR"); K(g, "location", N, (x0 + 2.4, y0 - 1, z0 + 0.3), "LINEAR")
                for s_ in (-1, 1): w = empty("w", g, (s_ * 0.1, 0, 0.05)); box((0.9, 0.3, 0.05), (0.85, 0.88, 0.92), (s_ * 0.45, 0, 0), w); [K(w, "rotation_euler", fr, (0, R(-s_ * (28 if j % 2 else -18)), 0)) for j, fr in enumerate(range(1 + i, N + 6, 6))]

    def ship(loc, s=1.0):
        g = empty("ship", None, loc); g.scale = (s,) * 3; g.rotation_euler = (0, R(-13), R(12))
        for k in range(5): box((6.5 + k * 0.5, 2.4 + k * 0.15, 0.55), WOODD if k % 2 else (0.45, 0.28, 0.17), (0, 0, 0.3 + k * 0.55), g)
        box((1.2, 0.1, 0.9), INK, (-1.6, -1.45, 1.7), g); [cyl(0.2, 0.1, YEL, (x, -1.55, 2.2), g, rot=(R(90), 0, 0)) for x in (0.4, 1.4, 2.4)]
        cyl(0.16, 6.0, WOODD, (-0.6, 0, 5.4), g); box((3.4, 0.12, 0.14), WOODD, (-0.6, -0.1, 7.2), g); [box((1.0, 0.06, l), CREAM, (-1.7 + i * 1.06, -0.12, 7.1 - l / 2), g) for i, l in enumerate((2.0, 1.3, 2.4))]; return g

    def mug(loc, parent=None):
        g = empty("mug", parent, loc); cyl(0.16, 0.36, (1.0, 0.72, 0.15), (0, 0, 0), g, verts=10); cyl(0.17, 0.1, WHITE, (0, 0, 0.21), g, verts=10); box((0.05, 0.05, 0.2), METAL, (0.2, 0, 0), g); return g

    # ------------------------------------------------------------ shots
    SEAT = ((0.0, -7.6, 2.8), (0.05, 0.2, 1.95))
    if name == "seat":
        rest(); D = dale(); arms(D, 1, l=(45, -5), r=(45, -5)); P = [plate(col) for col in (LBLUE, YEL, PINK, GREEN)]
        for i, p in enumerate(P): slide(p, -3.2 - i * 1.5 + 2.6, 2.6 - i * 1.5 + 1.6); [nigiri(p), roll(p), nigiri(p, col=SALM), roll(p, core=TUNA)] if False else (nigiri(p, col=(TUNA, SALM)[i // 2]) if i % 2 == 0 else roll(p))
        for i in range(6): expr(D, f(0.3 + i * 0.12), eyes="closed" if i % 2 else "normal")
        K(D["neck"], "rotation_euler", f(0.1), (R(10), 0, R(-30))); K(D["neck"], "rotation_euler", f(0.5), (R(10), 0, R(20))); K(D["neck"], "rotation_euler", f(0.62), (R(10), 0, R(-35)))
        caps3("CONVEYOR-BELT\nSUSHI", "DES MOINES", "RIGHT BY THE\nKITCHEN", (RED, YEL, WHITE), cuts=(0.34, 0.6))
        cam_key(c, 1, (0.3, -9.0, 3.2), (0.1, 0.2, 2.1), lens=28); cam_key(c, N, (-0.2, -6.6, 2.5), (-0.1, 0.2, 1.85), lens=28)

    elif name == "sock":
        rest(); D = dale(); arms(D, 1, l=(40, 5), r=(40, 5)); p = plate(LBLUE); nigiri(p, -0.0, s=0.95, y=0.16); nigiri(p, 0.05, s=0.95, y=-0.16); slide(p, -2.0, 3.6, 1, f(0.55)); q = plate(YEL, 1.15); SK = sock(q); K(q, "location", 1, (-4.0, BY, BZ), "LINEAR"); K(q, "location", f(0.3), (-2.6, BY, BZ), "LINEAR"); K(q, "location", f(0.6), (0.2, BY, BZ), "LINEAR"); K(q, "location", N, (0.9, BY, BZ), "LINEAR")
        wk = f(0.68)
        for o in SK["lid"]: appear_at(o, wk, pop=False); hide_from(o, f(0.8))
        K(SK["root"], "rotation_euler", wk - 4, (0, 0, 0)); K(SK["root"], "rotation_euler", wk, (0, R(12), 0)); K(SK["root"], "rotation_euler", f(0.82), (0, 0, 0)); sparks(wk, wk + 14, (0.6, BY - 0.2, BZ + 1.0), n=7, color=YEL, spread=0.7, size=0.08)
        K(D["neck"], "rotation_euler", 1, (R(16), 0, R(-20))); K(D["neck"], "rotation_euler", f(0.3), (R(16), 0, R(30))); K(D["neck"], "rotation_euler", f(0.42), (R(16), 0, R(-30))); K(D["neck"], "rotation_euler", f(0.6), (R(16), 0, 0)); expr(D, f(0.5), eyes="wide")
        caps3("TUNA. FINE.", "ONE WET SOCK", "IT WINKED\nAT HIM", (WHITE, LBLUE, RED), cuts=(0.36, 0.68))
        cam_key(c, 1, (0.0, -6.4, 2.6), (0.1, 0, 1.8), lens=28); cam_key(c, N, (0.3, -4.6, 2.2), (0.4, 0, 1.75), lens=28)

    elif name == "lobster":
        rest(); D = dale((1.3, 0.5, 0), -15); arms(D, 1, l=(30, 5), r=(30, 5)); expr(D, 1, eyes="wide"); p = plate(RED, 1.7); L = lobster((0, 0, 0.08), 0.55); L["root"].parent = p; slide(p, -1.9, 0.7)
        flt = empty("flt", p, (0, 0, 0)); [cone(0.06, 0, 0.1, (RED, YEL, LBLUE)[k % 3], (0.4 * math.cos(k * 0.52), 0.4 * math.sin(k * 0.52), 0.12), flt, verts=4) for k in range(12)]; box((0.8, 0.03, 0.16), GOLD, (0, -0.44, -0.02), p); text("GOOD EVENING", 0.12, INK, (0, -0.46, -0.02), p, extrude=0.002)
        for i, fr in enumerate(range(1, N + 9, 9)): K(L["claws"][0], "rotation_euler", fr, (0, R(150 if i % 2 else 115), 0)); K(L["head"], "rotation_euler", fr, (0, 0, R(25 * math.sin(i * 0.7))))
        K(L["claws"][1], "rotation_euler", 1, (R(-25), R(-20), 0)); from kit import confetti; confetti(f(0.1), N, (-0.4, -0.6, 0), n=34, h=4.2)
        K(D["neck"], "rotation_euler", 1, (R(8), 0, R(-35))); K(D["neck"], "rotation_euler", N, (R(8), 0, R(0)))
        caps3("LOBSTER.\nTINY TUXEDO.", "PARADE FLOAT", "WAVING AT\nNOBODY", (RED, GOLD, WHITE), cuts=(0.42, 0.72))
        cam_key(c, 1, (-0.6, -5.6, 2.4), (-0.4, 0, 1.85), lens=28); cam_key(c, N, (0.5, -5.2, 2.3), (0.5, 0, 2.0), lens=28)

    elif name == "slap":
        rest(guests=False); D = dale((-0.75, 0.3, 0), 10); L = lady((0.95, 0.3, 0), -10); p = plate(PINK, 1.1); roll(p, -0.14); roll(p, 0.2, 0.05); st = f(0.28); slide(p, -2.6, 0.1, 1, f(0.2)); K(p, "location", f(0.5), (0.1, BY, BZ)); K(p, "location", N, (1.5, BY, BZ))
        arms(D, 1, l=(30, 0), r=(30, 0)); arms(D, f(0.12), l=(30, 0), r=(40, 0)); arms(D, f(0.22), l=(30, 0), r=(72, -30)); arms(D, st, l=(30, 0), r=(72, -30)); arms(D, st + 5, l=(30, 0), r=(20, 15)); arms(D, f(0.5), l=(60, -20), r=(60, -20))
        arms(L, 1, l=(30, 0), r=(30, 0)); arms(L, f(0.2), l=(150, 5), r=(30, 0)); arms(L, st - 2, l=(150, 5), r=(30, 0)); arms(L, st + 1, l=(66, -20), r=(30, 0)); arms(L, f(0.4), l=(40, 0), r=(30, 0)); arms(L, f(0.78), l=(40, 0), r=(40, 0)); arms(L, f(0.88), l=(72, -5), r=(72, -15))
        sparks(st, st + 12, (0.1, -0.9, 1.6), n=14, color=YEL, spread=1.2, size=0.1); w = text("SLAP", 0.55, YEL, (0.05, -1.0, 2.35), extrude=0.03); appear_at(w, st); hide_from(w, f(0.4)); expr(D, st, eyes="wide", mouth="huge"); expr(D, f(0.42), mouth="flat"); talk(L, f(0.42), f(0.76)); K(L["neck"], "rotation_euler", f(0.2), (0, 0, 0)); K(L["neck"], "rotation_euler", f(0.28), (0, 0, R(-35))); K(L["neck"], "rotation_euler", f(0.76), (0, 0, R(-35))); K(L["neck"], "rotation_euler", f(0.86), (R(20), 0, 0)); K(D["neck"], "rotation_euler", f(0.36), (0, 0, 0)); K(D["neck"], "rotation_euler", f(0.44), (0, 0, R(35)))
        caps3("CALIFORNIA ROLL", "WAITING ON IT\nFOR AN HOUR", "GREEDY\nOLD BAT", (ORANGE, WHITE, RED), cuts=(0.3, 0.76))
        cam_key(c, 1, (0, -7.0, 2.7), (0.05, 0, 1.9), lens=28); cam_key(c, N, (0.2, -5.6, 2.4), (0.15, 0, 1.85), lens=28)

    elif name == "wallet":
        rest(); D = dale(); p = plate(GREEN, 1.15); wallet(p, 1.05); slide(p, -2.4, 0.3, 1, f(0.34)); K(p, "location", N, (1.05, BY, BZ)); arms(D, 1, l=(30, 0), r=(30, 0)); expr(D, f(0.26), eyes="wide")
        K(D["neck"], "rotation_euler", 1, (R(15), 0, R(-30))); K(D["neck"], "rotation_euler", f(0.3), (R(15), 0, 0)); pk = f(0.42); K(D["arms"][0], "rotation_euler", pk, (R(-30), 0, 0)); K(D["arms"][0], "rotation_euler", pk + 6, (R(25), R(5), 0)); [K(D["arms"][0], "rotation_euler", fr, (R(25 + (8 if i % 2 else 0)), R(5), 0)) for i, fr in enumerate(range(pk + 9, f(0.58), 4))]; K(D["torso"], "rotation_euler", pk, (0, 0, 0)); K(D["torso"], "rotation_euler", pk + 6, (0, R(-8), 0)); K(D["torso"], "rotation_euler", f(0.6), (0, 0, 0))
        K(D["arms"][0], "rotation_euler", f(0.6), (R(-60), R(60), 0)); ln = empty("lining", D["hands"][0], (0, -0.05, -0.12)); box((0.24, 0.1, 0.32), CREAM, (0, 0, -0.05), ln); appear_at(ln, f(0.6)); mo = empty("moth", None, (-0.75, -0.6, 2.2)); [box((0.16, 0.03, 0.12), (0.7, 0.65, 0.5), (s_ * 0.09, 0, 0), mo, rot=(0, R(s_ * 25), 0)) for s_ in (-1, 1)]; appear_at(mo, f(0.64)); [K(mo, "location", fr, (-0.8 + 0.14 * i + (0.12 if i % 2 else 0), -0.6, 1.8 + 0.13 * i)) for i, fr in enumerate(range(f(0.64), N, 5))]
        gl = empty("glv", None, (1.5, BY, 0.9))
        caps3("HIS OWN WALLET", "POCKET: EMPTY", "THE BELT'S A\nPICKPOCKET", (WHITE, LBLUE, RED), cuts=(0.38, 0.72))
        cam_key(c, 1, (-0.1, -6.4, 2.6), (0.05, 0, 1.85), lens=28); cam_key(c, N, (0.2, -5.0, 2.3), (0.2, 0, 1.85), lens=28)

    elif name == "stuff":
        rest(); D = dale((0.2, 0.6, 0)); arms(D, 1, l=(30, 0), r=(30, 0)); expr(D, 1, eyes="wide"); a = plate(LBLUE, 1.2); keys(a, 1.25); b = plate(YEL, 1.3); boot(b, 1.15); y_ = empty("ybp", None, (0, 0, 0)); cyl(0.7, 0.05, WHITE, (0, 0, 0.05), y_, verts=18); yearbook(y_, 1.15)
        K(a, "location", 1, (-1.7, BY, BZ), "LINEAR"); K(a, "location", f(0.4), (3.4, BY, BZ), "LINEAR"); K(b, "location", 1, (-3.6, BY, BZ), "LINEAR"); K(b, "location", f(0.62), (3.6, BY, BZ), "LINEAR"); K(y_, "location", f(0.2), (-4.0, BY, BZ), "LINEAR"); K(y_, "location", f(0.58), (-0.3, BY, BZ), "LINEAR"); K(y_, "location", N, (-0.15, BY, BZ), "LINEAR"); K(y_, "location", 1, (-5, BY, BZ), "LINEAR")
        K(D["neck"], "rotation_euler", 1, (R(15), 0, R(-25))); K(D["neck"], "rotation_euler", f(0.3), (R(15), 0, R(30))); K(D["neck"], "rotation_euler", f(0.5), (R(15), 0, R(-15))); expr(D, f(0.76), eyes="closed"); arms(D, f(0.74), l=(30, 0), r=(30, 0)); arms(D, f(0.82), l=(30, 0), r=(150, -32))
        caps3("KEYS. BOOT.", "HIS HIGH SCHOOL\nYEARBOOK", "A FUCKING\nPOTATO", (YEL, WHITE, RED), cuts=(0.4, 0.74))
        cam_key(c, 1, (0.0, -6.0, 2.5), (0.0, 0, 1.8), lens=28); cam_key(c, f(0.55), (0.0, -5.4, 2.3), (0.0, 0, 1.8), lens=28); cam_key(c, N, (0.2, -3.9, 2.1), (0.15, 0, 1.85), lens=28)

    elif name == "chef":
        rest(block=False, belt=False, guests=False); box((9, 1.3, 1.1), METAL, (0, -0.9, 0.55)); box((9, 1.4, 0.1), WOOD, (0, -0.9, 1.15)); O = octochef((-0.15, 1.0, 0)); hop(O["root"], 1, N, h=0.06, rate=6)
        for i in range(8):
            x = -2.0 + i * 0.53; y = -0.75 - (0.3 if i % 2 else 0); g = empty("tn", None, (-0.15, 0.7, 1.5)); side_ = (x + 0.15); tentacle([(side_ * 0.2, 0, 0), (side_ * 0.75, -0.5, 0.3), (side_, y - 0.7 + 0.05, 0.12)], parent=g, r0=0.16, col=OCTO)
            r_ = empty("rl", None, (x, y, 1.36)); q = cyl(0.17, 0.5, NORI, (0, 0, 0), r_, rot=(R(90), 0, 0), verts=12); cyl(0.14, 0.52, RICE, (0, 0, 0), r_, rot=(R(90), 0, 0), verts=12); cyl(0.07, 0.54, (ORANGE, TUNA, GREEN)[i % 3], (0, 0, 0), r_, rot=(R(90), 0, 0), verts=8)
            for j, fr in enumerate(range(1 + i, N + 7, 7)): K(g, "rotation_euler", fr, (R(3 if j % 2 else -3), 0, R(2.5 if j % 2 else -2.5))); K(r_, "location", fr, (x + (0.09 if j % 2 else -0.09), y, 1.38)); K(r_, "rotation_euler", fr, (0, R(50 if j % 2 else -50), 0))
        n9 = empty("n9", None, (0.5, 0.75, 1.9)); tentacle([(0, 0, 0), (0.5, -0.25, 0.15), (0.75, -0.4, 0.75), (0.7, -0.5, 1.25)], col=OCTD, parent=n9, r0=0.2); fist = empty("fist", n9, (0.7, -0.52, 1.45)); ball((0.42, 0.34, 0.38), OCTD, (0, 0, 0), fist, sub=2); [ball((0.13, 0.16, 0.16), OCTO, (dx, -0.16, 0.05), fist) for dx in (-0.14, 0.14)]; fg = box((0.13, 0.15, 0.45), OCTD, (0, -0.02, 0.34), fist); [box((0.1, 0.03, 0.1), WHITE, (0, -0.1, 0.48), fist)]
        n9["_s"] = (1, 1, 1); appear_at(n9, f(0.56)); [K(n9, "rotation_euler", fr, (0, R(5 if j % 2 else -5), 0)) for j, fr in enumerate(range(f(0.62), N, 7))]
        D = dale((2.15, -2.6, 0), 150); D["root"].location = (1.75, -2.2, -0.35); expr(D, 1, eyes="wide"); K(D["neck"], "rotation_euler", f(0.5), (0, 0, 0)); K(D["neck"], "rotation_euler", f(0.6), (R(-12), 0, R(10)))
        caps3("THE CHEF", "EIGHT ROLLS\nAT ONCE", "AND A\nNINTH ARM", (OCTD, WHITE, RED), cuts=(0.2, 0.56))
        cam_key(c, 1, (-0.2, -7.4, 2.9), (0.05, 0, 2.1), lens=28); cam_key(c, N, (0.1, -6.0, 2.9), (0.15, 0, 2.25), lens=28)

    elif name == "grab":
        rest(speed=2.2); gb = f(0.26); D = dale((-0.25, 0.3, 0)); r_ = D["root"]; y_ = empty("ybp", None, (0, 0, 0)); cyl(0.6, 0.05, WHITE, (0, 0, 0.05), y_, verts=18); yearbook(y_, 0.9); K(y_, "location", 1, (-0.6, BY, BZ), "LINEAR"); K(y_, "location", gb, (0.3, BY, BZ), "LINEAR"); K(y_, "location", f(0.8), (3.6, BY, BZ), "LINEAR")
        arms(D, 1, l=(30, 0), r=(30, 0)); arms(D, f(0.16), l=(30, 0), r=(74, 10)); arms(D, gb, l=(30, 0), r=(74, 10)); K(D["torso"], "rotation_euler", gb - 4, (R(12), 0, 0)); expr(D, gb, eyes="wide", mouth="huge")
        for i, fr in enumerate(range(gb + 2, f(0.46), 3)): K(r_, "location", fr, (-0.25 + 0.07 * i, 0.3 - 0.05 * i, 0.04 * (i % 2))); arms(D, fr, l=(120, 50 if i % 2 else 20), r=(80, 25))
        K(r_, "rotation_euler", f(0.46), (0, 0, 0)); K(r_, "location", f(0.46), (0.4, -0.1, 0)); K(r_, "location", f(0.56), (-0.6, -0.8, 1.6)); K(r_, "rotation_euler", f(0.56), (0, R(50), 0)); K(r_, "location", f(0.64), (-1.75, BY, BZ + 0.6)); K(r_, "rotation_euler", f(0.64), (0, R(90), 0)); K(r_, "location", N, (-1.15, BY, BZ + 0.6)); arms(D, f(0.6), l=(60, 60), r=(60, 60)); arms(D, f(0.7), l=(20, 25), r=(20, 25)); expr(D, f(0.74), mouth="flat"); [K(D["legs"][k], "rotation_euler", fr, (R(30 if (i + k) % 2 else -30), 0, 0)) for k in (0, 1) for i, fr in enumerate(range(f(0.46), f(0.74), 5))]; [K(D["legs"][k], "rotation_euler", f(0.78), (0, 0, 0)) for k in (0, 1)]
        jw = empty("jaw", None, (0.3, BY - 0.64, BZ - 0.5)); mj = facebits(jw, (0, 0, 0.0), s=1.6, brow="angry", mouth_w=0.5); appear_at(jw, f(0.74)); mouth_go(mj, f(0.78), N, amt=4); sparks(gb, gb + 14, (0.35, BY, BZ + 0.2), n=12, color=YEL, spread=1.1, size=0.1); w = text("YOINK", 0.6, YEL, (0.9, -1.4, 2.75), extrude=0.03); appear_at(w, gb); hide_from(w, f(0.42))
        caps3("REACHES FOR IT", "GRABS HIS SLEEVE", "HUNGRY\nBASTARD", (WHITE, YEL, RED), cuts=(0.26, 0.74))
        cam_key(c, 1, (0.1, -6.6, 2.6), (0.1, 0, 1.85), lens=28); cam_key(c, f(0.46), (0.1, -6.8, 2.6), (0.15, 0, 1.9), lens=28); cam_key(c, f(0.68), (0.2, -6.9, 2.2), (0.2, 0, 1.35), lens=28); cam_key(c, N, (0.2, -6.8, 2.0), (0.2, 0, 1.15), lens=28)

    elif name == "riding":
        rest(block=False, speed=1.1); D = dale(); lying(D, -1.35); arms(D, 1, l=(0, 8), r=(50, 10)); expr(D, 1, eyes="normal"); a = plate(PINK, 1.3); roll(a, -0.12, core=SALM, s=1.25); roll(a, 0.22, 0.0, core=SALM, s=1.25); a.location = (-1.95, BY, BZ); e = plate(GREEN, 1.2); E_ = edamame(e, 1.15); e.location = (1.95, BY, BZ); L = lady((-0.6, 0.9, 0), 5)
        pr = empty("pr", None, (0, 0, 0)); [setattr(o, "parent", pr) for o in (D["root"], a, e)]; K(pr, "location", 1, (-0.55, 0, 0), "LINEAR"); K(pr, "location", N, (-0.1, 0, 0), "LINEAR")
        mouth_go(E_["mouth"], f(0.3), N, rate=3, amt=4); hop(E_["root"], f(0.3), N, h=0.05, rate=4); expr(D, f(0.62), eyes="closed"); expr(D, f(0.7), eyes="normal"); expr(D, f(0.86), eyes="closed")
        for k, (tx, z, t0) in enumerate((("EPISODE 412", 2.5, 0.42), ("SMASH THAT\nLIKE BUTTON", 2.75, 0.6), ("ANYWAY, BEANS", 2.5, 0.78))): b = sign(tx, (1.0, BY - 0.45, z), size=(1.75, 0.06, 0.42 if "\n" not in tx else 0.72), color=WHITE, tcol=INK, tsize=0.27); appear_at(b, f(t0)); hide_from(b, f(t0 + 0.17))
        K(L["neck"], "rotation_euler", 1, (R(20), 0, R(20))); K(L["neck"], "rotation_euler", N, (R(20), 0, R(30)))
        caps3("RIDING SIDEWAYS", "THE EDAMAME HAS\nA PODCAST", "WON'T SHUT\nTHE HELL UP", (WHITE, (0.6, 0.95, 0.4), RED), cuts=(0.36, 0.7))
        cam_key(c, 1, (0, -8.2, 2.6), (0.1, 0, 1.7), lens=28); cam_key(c, N, (0.55, -7.0, 2.4), (0.5, 0, 1.7), lens=28)

    elif name == "ocean":
        ct = f(0.27); sea(); beltline(1.4, y=0.0, z=0.75, legs=False); [cyl(0.1, 1.4, METAL, (x, 0, 0)) for x in (-4, -2, 0, 2, 4)]; D = dale(); r_ = D["root"]; K(r_, "rotation_euler", 1, (0, R(90), 0)); K(r_, "location", ct, (-4.0, 0, 1.35), "LINEAR"); K(r_, "location", N, (-0.9, 0, 1.35), "LINEAR"); arms(D, 1, l=(0, 8), r=(50, 10)); expr(D, ct, eyes="wide", mouth="open")
        fl = empty("kfl", None, (-2.9, 0, 0)); 
        # the flap (far away at x=80)
        X = 80; plane((24, 24), (0.5, 0.36, 0.24), (X, 0, 0.25)); box((20, 0.3, 8), CREAM, (X, 2.2, 4)); g0 = empty("slx", None, (X, 0, 0)); box((14, 1.2, 1.0), WOOD, (X, 0, 0.5)); box((14, 0.95, 0.06), INK, (X, 0, 1.06)); [box((0.06, 0.9, 0.02), GRAY, (X - 6 + i * 0.5, 0, 1.1)) for i in range(24)]
        box((5, 1.6, 3.6), WOODD, (X + 3.4, 0.1, 1.8)); box((5.02, 1.62, 0.5), RED, (X + 3.4, 0.1, 3.3)); text("KITCHEN", 0.4, WHITE, (X + 2.0, -0.72, 3.3), extrude=0.02); box((0.06, 1.2, 1.5), (0.2, 0.75, 1.0), (X + 0.88, 0, 1.85)); D2 = dale(); q = D2["root"]; q.rotation_euler = (0, R(90), 0); K(q, "location", 1, (X - 3.0, 0, 1.7), "LINEAR"); K(q, "location", ct, (X - 0.1, 0, 1.7), "LINEAR"); arms(D2, 1, l=(0, 8), r=(50, 10)); expr(D2, f(0.08), eyes="wide")
        for k in range(3): n = empty("nor", None, (X + 0.82, -0.42 + k * 0.4, 2.65)); box((0.06, 0.38, 1.3), RED, (0, 0, -0.65), n); [K(n, "rotation_euler", fr, (0, R(30 if (j + k) % 2 else 12), 0)) for j, fr in enumerate(range(1, ct + 8, 8))]
        caps3("THROUGH THE FLAP", "THE KITCHEN IS\nTHE OCEAN", "THE WHOLE\nDAMN THING", (WHITE, LBLUE, RED), cuts=(0.27, 0.74))
        cam_key(c, 1, (X - 0.3, -7.4, 2.9), (X - 0.1, 0, 2.0), lens=28); cut(ct, (X + 0.2, -5.8, 2.6), (X + 0.2, 0, 2.0), 28, (-0.8, -8.6, 2.6), (-0.4, 4, 2.6), 28); cam_key(c, N, (0.4, -8.0, 3.2), (0.5, 4, 2.7), lens=28)

    elif name == "tuna":
        sea(); D = dale((-0.85, 0, -0.85), 12); T = fish((0.95, 0.0, -0.65), BLUEF, 1.05, rot=-14); mouth_go(T["mouth"], f(0.4), f(0.97)); expr(D, 1, eyes="wide")
        for o, z in ((D["root"], -0.85), (T["root"], -0.65)): x, y, _ = o.location; [K(o, "location", fr, (x, y, z + (0.14 if j % 2 else 0))) for j, fr in enumerate(range(1, N + 12, 12))]
        for j, fr in enumerate(range(1, N, 8)): arms(D, fr, l=(40, 75 if j % 2 else 45), r=(40, 45 if j % 2 else 75)); [K(a, "rotation_euler", fr, (0, R(-x * (95 if (j % 2) else 60)), 0)) for x, a in zip((-1, 1), T["fins"])]
        for x in (-0.85, 0.95): [(lambda o: [K(o, "scale", fr, ((0.8 + 0.5 * (j % 2)),) * 2 + (1,)) for j, fr in enumerate(range(1, N + 12, 12))])(cyl(0.95, 0.03, (0.75, 0.95, 1.1), (x, 0, 0.02), verts=18)), cyl(0.7, 0.05, (0.16, 0.6, 0.9), (x, 0, 0.03), verts=18)]
        K(D["neck"], "rotation_euler", f(0.2), (0, 0, 0)); K(D["neck"], "rotation_euler", f(0.3), (0, 0, R(45))); expr(D, f(0.75), eyes="closed"); expr(D, f(0.83), eyes="normal")
        caps3("A TUNA", "NOW YOU KNOW\nHOW IT FEELS", "ASSHOLE", (LBLUE, WHITE, RED), cuts=(0.3, 0.8))
        cam_key(c, 1, (0.2, -6.4, 2.2), (0.05, 0, 1.55), lens=28); cam_key(c, N, (0.15, -4.7, 1.9), (0.1, 0, 1.4), lens=28)

    elif name == "bar":
        sea(wreck=False, kitchen=False); dk = empty("dk", None, (0, 0, 0)); dk.rotation_euler = (0, R(-4), 0); [box((0.6, 9, 0.2), WOOD if i % 2 else (0.5, 0.33, 0.19), (-4.2 + i * 0.6, 1, 0.1), dk) for i in range(15)]; [bar((x, 3.8, 0.2), (x, 3.8, 1.3), 0.08, WOODD, dk) for x in range(-4, 5)]; bar((-4.4, 3.8, 1.35), (4.4, 3.8, 1.35), 0.09, WOODD, dk)
        cyl(0.2, 8, WOODD, (1.9, 3.2, 4), dk); [box((0.9, 0.06, l), CREAM, (1.0 + i * 0.95, 3.0, 6.6 - l / 2), dk) for i, l in enumerate((1.8, 1.2, 2.2))]
        box((4.4, 0.9, 1.15), WOODD, (0, 0.2, 0.75), dk); box((4.6, 1.1, 0.12), WOOD, (0, 0.2, 1.38), dk); sign("HAPPY HOUR", (-0.1, 3.3, 3.45), size=(2.9, 0.1, 0.7), color=INK, tcol=YEL, tsize=0.55, parent=dk); [bar((x, 3.3, 3.8), (x, 3.3, 5.6), 0.02, INK, dk) for x in (-1.2, 1.0)]
        T = empty("turt", dk, (-0.95, 1.4, 0.2)); ball((1.6, 1.0, 1.8), SHELL, (0, 0.3, 1.3), T, sub=2); ball((1.15, 0.7, 1.4), CREAM, (0, -0.1, 1.2), T, sub=2); hd = empty("th", T, (0, -0.15, 2.35)); ball((0.75, 0.8, 0.65), TURT, (0, 0, 0), hd, sub=2); mT = facebits(hd, (0, -0.4, 0.08), s=1.05); [cone(0.11, 0.02, 0.17, RED, (x * 0.09, -0.48, -0.48), hd, rot=(0, R(-90 * x), 0), verts=4) for x in (-1, 1)]; fp = []
        for x in (-1, 1): a = empty("flp", T, (x * 0.6, -0.1, 1.7)); ball((0.3, 0.22, 1.0), TURT, (0, 0, -0.42), a, sub=2); a.rotation_euler = (R(-50), R(-x * 18), 0); fp.append(a)
        rag = box((0.35, 0.2, 0.06), WHITE, (-0.9, 0.2, 1.5), dk); [K(rag, "location", fr, (-0.8 + (0.18 if j % 2 else -0.18), 0.2, 1.5)) for j, fr in enumerate(range(1, N + 8, 8))]; [K(fp[1], "rotation_euler", fr, (R(-50), R(-18 + (10 if j % 2 else -10)), 0)) for j, fr in enumerate(range(1, N + 8, 8))]
        D = dale((1.15, 1.35, 0.2), -8, tears=True); D["root"].parent = dk; arms(D, 1, l=(75, -5), r=(75, -5)); ms = []
        for k, (hx, t0) in enumerate(((0, 0.14), (1, 0.42))): m_ = mug((0, -0.1, 0.0), D["hands"][hx]); m_.rotation_euler = (R(75), 0, 0); appear_at(m_, f(t0)); ms.append(m_); s_ = -1 if hx == 0 else 1; K(D["arms"][hx], "rotation_euler", f(t0 + 0.05), (R(-75), R(s_ * 5), 0)); K(D["arms"][hx], "rotation_euler", f(t0 + 0.12), (R(-118), 0, R(-s_ * -28))); K(D["arms"][hx], "rotation_euler", f(t0 + 0.2), (R(-75), R(s_ * 5), 0))
        from kit import cry; cry(D, f(0.62), N); [K(t, "scale", 1, (0, 0, 0), "CONSTANT") or K(t, "scale", f(0.62), (0.09, 0.09, 0.14), "CONSTANT") for t, _, _ in D["tears"]]; expr(D, f(0.62), eyes="closed", mouth="open"); [K(D["torso"], "rotation_euler", fr, (R(7 if j % 2 else 0), 0, 0)) for j, fr in enumerate(range(f(0.64), N, 5))]
        mouth_go(mT, f(0.1), f(0.3))
        caps3("SEA TURTLE BAR", "IT'S HAPPY HOUR", "TWO BEERS AND\nA LITTLE CRY", (TURT, YEL, LBLUE), cuts=(0.26, 0.56))
        cam_key(c, 1, (0, -6.6, 2.9), (0.05, 1, 2.2), lens=28); cam_key(c, N, (0.35, -4.9, 2.7), (0.35, 1, 2.1), lens=28)

    elif name == "starfish":
        rest(); D = dale((0, 0, 0)); r_ = D["root"]; D["hips"].location = (0, 0, 0.3); [setattr(lp, "rotation_euler", (R(-82), 0, R(s_ * 14))) for s_, lp in zip((-1, 1), D["legs"])]; arms(D, 1, l=(25, 12), r=(25, 12)); K(r_, "location", 1, (-2.3, BY + 0.2, BZ), "LINEAR"); K(r_, "location", f(0.5), (-0.2, BY + 0.2, BZ), "LINEAR"); K(r_, "location", N, (0.2, BY + 0.2, BZ), "LINEAR")
        ST = starfish(D["neck"], (0, -0.5, 0.35), 0.95); drips(D["torso"], [(-0.5, -0.3, 0.4), (0.5, -0.3, 0.3), (0.3, -0.5, 0.0), (-0.3, -0.5, 0.1)], 1, N, fall=1.2, size=0.09); mouth_go(ST["mouth"], f(0.72), f(0.97)); v = veil(ST); appear_at(v, f(0.76)); [K(ST["root"], "rotation_euler", fr, (0, R(6 if j % 2 else -6), 0)) for j, fr in enumerate(range(1, N + 12, 12))]
        ld = lady((1.5, 0.8, 0), -20); expr(ld, f(0.4), eyes="wide"); pd = [cyl(0.4, 0.02, LBLUE, (-1.5 + k * 0.6, BY - 0.5, 0.02)) for k in range(4)]
        for k in range(5): hg = empty("heart", None, (0, 0, 0)); [ball((0.2, 0.1, 0.2), PINK, (s * 0.08, 0, 0.05), hg) for s in (-1, 1)]; cone(0.15, 0, 0.22, PINK, (0, 0, -0.08), hg, rot=(R(180), 0, 0), verts=4); a = f(0.77 + k * 0.03); appear_at(hg, a); x = -1.2 + k * 0.6; K(hg, "location", a, (x, BY, 2.7)); K(hg, "location", a + 40, (x * 1.3, BY, 4.4))
        caps3("BACK AROUND", "STARFISH ON\nHIS FACE", "SHE'S HIS\nWIFE NOW", (WHITE, STAR, PINK), cuts=(0.4, 0.74))
        cam_key(c, 1, (-0.5, -7.0, 2.7), (-0.3, 0, 2.1), lens=28); cam_key(c, N, (0.15, -5.4, 2.6), (0.1, 0, 2.15), lens=28)

    elif name == "leaves":
        rest(block=False, belt=False, guests=False); box((1.9, 0.2, 3.3), WOODD, (1.15, 4.0, 1.65)); dr = empty("dr", None, (0.4, 3.85, 0)); box((1.5, 0.1, 3.0), (0.75, 0.35, 0.25), (0.75, 0, 1.5), dr); ball((0.14,) * 3, GOLD, (1.3, -0.1, 1.5), dr); box((1.5, 0.12, 3.0), INK, (1.15, 3.92, 1.5)); sign("RESTROOM", (1.15, 3.78, 3.65), size=(1.8, 0.08, 0.5), color=(0.1, 0.25, 0.5), tcol=WHITE, tsize=0.38)
        D = dale((-1.15, 0.2, 0), 15, sockfoot=True); arms(D, 1, l=(10, 12), r=(10, 12)); ST = starfish(None, (0.75, -0.6, 1.65), 0.9); cyl(0.4, 0.12, RED, (0.75, -0.6, 0.95), verts=14); cyl(0.07, 0.9, METAL, (0.75, -0.6, 0.45)); cyl(0.3, 0.05, METAL, (0.75, -0.6, 0.03), verts=14); v = veil(ST); s_ = ST["root"]; [K(s_, "rotation_euler", f(t), (0, 0, R(a))) for t, a in ((0.02, -40), (0.12, 45), (0.22, -20), (0.28, 0), (0.44, 0))]; mouth_go(ST["mouth"], f(0.26), f(0.46)); hide_from(v, f(0.46)); vl = cone(0.5, 0.12, 0.5, WHITE, (0.2, -1.1, 0.2), verts=10); appear_at(vl, f(0.47)); drips(D["torso"], [(-0.5, -0.3, 0.4), (0.5, -0.3, 0.3)], 1, N, fall=1.2, size=0.08)
        K(s_, "rotation_euler", f(0.5), (0, 0, R(170)));
        for j, fr in enumerate(range(f(0.5), f(0.74), 5)): t = (fr - f(0.5)) / (f(0.74) - f(0.5)); K(s_, "location", fr, (0.75 + 0.4 * t, -0.6 + 5.0 * t, max(0.85, 1.65 - 3 * t) + 0.08 * (j % 2))); K(s_, "rotation_euler", fr, (0, R(14 if j % 2 else -14), R(170)))
        K(s_, "location", f(0.44), (0.75, -0.6, 1.65)); K(s_, "location", f(0.75), (1.15, 4.6, 0.85)); K(dr, "rotation_euler", 1, (0, 0, R(0))); K(dr, "rotation_euler", f(0.5), (0, 0, 0)); K(dr, "rotation_euler", f(0.58), (0, 0, R(100))); K(dr, "rotation_euler", f(0.76), (0, 0, R(100))); K(dr, "rotation_euler", f(0.79), (0, 0, 0)); oc = sign("OCCUPIED\nFOREVER", (1.15, 3.7, 1.95), size=(1.15, 0.05, 0.75), color=RED, tcol=WHITE, tsize=0.32); appear_at(oc, f(0.82))
        K(D["neck"], "rotation_euler", f(0.3), (0, 0, R(20))); K(D["neck"], "rotation_euler", f(0.6), (0, 0, R(60))); K(D["neck"], "rotation_euler", f(0.9), (0, 0, 0)); expr(D, 1, eyes="normal"); expr(D, f(0.92), eyes="closed")
        caps3("NOT LIVING\nLIKE THIS", "BATHROOM.\nFOREVER.", "STUCK-UP\nBITCH", (STAR, WHITE, RED), cuts=(0.48, 0.82))
        cam_key(c, 1, (0.0, -6.4, 2.4), (0.0, 0, 1.8), lens=28); cam_key(c, f(0.46), (0.0, -5.8, 2.4), (0.0, 0, 1.8), lens=28); cam_key(c, N, (0.2, -5.6, 2.6), (0.3, 2, 2.1), lens=28)

    elif name == "sloth":
        rest(block=False); D = dale((1.15, 0.2, 0)); arms(D, 1, l=(62, -25), r=(45, 0)); SL = empty("sl", None, (-1.05, 2.0, 0)); K(SL, "location", 1, (-1.15, 2.3, 0), "LINEAR"); K(SL, "location", N, (-1.05, 2.0, 0), "LINEAR"); SL.scale = (1.15,) * 3
        ball((1.0, 0.75, 1.5), FURS, (0, 0, 1.15), SL, sub=2); box((0.5, 0.06, 0.8), WHITE, (0, -0.36, 1.15), SL); [cone(0.11, 0.02, 0.17, RED, (x * 0.09, -0.42, 1.6), SL, rot=(0, R(-90 * x), 0), verts=4) for x in (-1, 1)]
        hd = empty("slh", SL, (0, -0.1, 2.05)); ball((0.85, 0.75, 0.75), FURS, (0, 0, 0), hd, sub=2); ball((0.68, 0.3, 0.55), CREAM, (0, -0.27, -0.02), hd, sub=2); [ball((0.24, 0.08, 0.16), BROWN, (x * 0.18, -0.4, 0.04), hd, rot=(0, R(x * 25), 0)) for x in (-1, 1)]; [box((0.12, 0.05, 0.03), BLACK, (x * 0.17, -0.45, 0.04), hd) for x in (-1, 1)]; ball((0.16, 0.1, 0.1), INK, (0, -0.45, -0.07), hd); box((0.26, 0.04, 0.03), MOUTH, (0, -0.41, -0.18), hd); K(hd, "rotation_euler", 1, (0, R(-6), R(10))); K(hd, "rotation_euler", N, (0, R(8), R(22)))
        lg = []
        for x in (-1, 1): l_ = empty("l", SL, (x * 0.25, 0, 0.6)); box((0.28, 0.3, 0.55), FURS, (0, 0, -0.28), l_); [cone(0.04, 0, 0.18, CREAM, (d, -0.22, -0.5), l_, rot=(R(90), 0, 0), verts=4) for d in (-0.08, 0, 0.08)]; lg.append(l_)
        K(lg[1], "rotation_euler", 1, (R(0), 0, 0), "LINEAR"); K(lg[1], "rotation_euler", N, (R(-42), 0, 0), "LINEAR"); aL = empty("a", SL, (-0.45, -0.1, 1.65)); cyl(0.12, 1.2, FURS, (0, 0, -0.55), aL, verts=8); aL.rotation_euler = (R(-10), R(8), 0); aR = empty("a", SL, (0.45, -0.1, 1.65)); cyl(0.12, 0.7, FURS, (0, 0, -0.3), aR, verts=8); aR.rotation_euler = (R(-75), 0, 0); nt = box((0.4, 0.05, 0.5), YEL, (0.42, -0.85, 1.75), SL); [box((0.3, 0.06, 0.03), INK, (0.42, -0.86, 1.85 - k * 0.1), SL) for k in range(3)]
        bar((-0.45, 0.5, 2.2), (-0.2, 1.0, 2.7), 0.008, WHITE, SL); ck = empty("ck", None, (1.4, 4.0, 4.3)); cyl(0.62, 0.1, INK, (0, 0.03, 0), ck, rot=(R(90), 0, 0), verts=20); cyl(0.55, 0.14, WHITE, (0, 0, 0), ck, rot=(R(90), 0, 0), verts=20); hm = empty("hm", ck, (0, -0.1, 0)); box((0.06, 0.03, 0.46), INK, (0, 0, 0.2), hm); hh = empty("hh", ck, (0, -0.12, 0)); box((0.08, 0.03, 0.3), RED, (0, 0, 0.13), hh); K(hm, "rotation_euler", 1, (0, 0, 0), "LINEAR"); K(hm, "rotation_euler", N, (0, R(360 * 5), 0), "LINEAR"); K(hh, "rotation_euler", 1, (0, 0, 0), "LINEAR"); K(hh, "rotation_euler", N, (0, R(150), 0), "LINEAR")
        for i in range(4): p = plate((LBLUE, YEL, PINK, GREEN)[i]); nigiri(p, col=(TUNA, SALM)[i % 2]); slide(p, -2 - i * 1.6, 6 - i * 1.6)
        K(D["neck"], "rotation_euler", 1, (0, 0, 0)); K(D["neck"], "rotation_euler", f(0.3), (0, 0, R(-50))); K(D["neck"], "rotation_euler", f(0.6), (0, 0, R(-50))); K(D["neck"], "rotation_euler", f(0.7), (R(10), 0, 0)); expr(D, f(0.72), eyes="closed"); expr(D, f(0.84), eyes="normal")
        caps3("THE WAITER", "WALKING OVER\nSINCE HE SAT DOWN", "STILL NOT\nFUCKING THERE", (WHITE, YEL, RED), cuts=(0.24, 0.72))
        cam_key(c, 1, (-0.2, -6.4, 2.6), (-0.05, 1, 2.05), lens=28); cam_key(c, N, (-0.2, -5.2, 2.5), (-0.05, 1, 2.05), lens=28)

    elif name == "stack":
        rest(guests=False); D = dale((-0.65, 0.3, 0), 8); arms(D, 1, l=(40, 5), r=(40, 5)); cols = (LBLUE, YEL, PINK, GREEN, RED, WHITE); sg = None; par = None; segs = []; base = empty("stk", None, (1.2, -0.1, 1.05)); box((1.1, 1.1, 1.0), WOOD, (1.2, -0.1, 0.53)); prev = base; rnd = random.Random(4)
        for i in range(9):
            e = empty("sg", prev, (0, 0, 0 if i == 0 else 0.52)); segs.append(e)
            for k in range(4): dx = rnd.uniform(-0.03, 0.03); cyl(0.44, 0.07, WHITE, (dx, 0, 0.04 + k * 0.13), e, verts=14); cyl(0.46, 0.04, cols[(i * 4 + k) % 6], (dx, 0, 0.09 + k * 0.13), e, verts=14)
            prev = e
        for t, a in ((0.0, 0), (0.14, 1.5), (0.26, -1.2), (0.4, 0.6), (0.52, -4.4), (0.66, -5.6), (0.74, -4.8), (0.84, -6.2), (1.0, -5.2)): [K(e, "rotation_euler", f(t) + min(i, 3), (0, R(a), 0)) for i, e in enumerate(segs)]
        FC = empty("fc", segs[2], (0, -0.47, 0.35)); mS = facebits(FC, (0, 0, 0), s=1.15, brow="angry"); expr(D, f(0.46), eyes="wide"); K(D["neck"], "rotation_euler", 1, (0, 0, R(30))); K(D["neck"], "rotation_euler", f(0.45), (0, 0, R(30))); K(D["neck"], "rotation_euler", f(0.55), (R(-22), 0, R(30)))
        K(D["torso"], "rotation_euler", f(0.45), (0, 0, 0)); K(D["torso"], "rotation_euler", f(0.6), (0, R(-12), 0)); drips(D["neck"], [(-0.42, -0.2, 0.6), (0.42, -0.2, 0.6)], f(0.5), N, fall=0.6, size=0.07); arms(D, f(0.46), l=(40, 5), r=(40, 5)); arms(D, f(0.56), l=(60, 25), r=(95, 10))
        caps3("STACKED TO\nTHE CEILING", "IT LEANS ON\nPURPOSE", "PASSIVE-AGGRESSIVE\nPRICK", (WHITE, YEL, RED), cuts=(0.36, 0.74))
        cam_key(c, 1, (0.3, -6.2, 2.0), (0.3, 0, 2.0), lens=28); cam_key(c, f(0.4), (0.2, -7.6, 2.5), (0.25, 0, 2.7), lens=28); cam_key(c, N, (0.1, -6.8, 2.2), (0.15, 0, 2.2), lens=28)

    elif name == "check":
        rest(guests=False); D = dale((0.55, 0.5, 0)); arms(D, 1, l=(30, 0), r=(30, 0)); p = plate(INK, 1.4); slide(p, -2.6, -0.95, 1, f(0.2)); K(p, "location", N, (-0.72, BY, BZ)); ck = empty("ck", p, (0, 0, 0.1)); ck.scale = (0.6,) * 3; box((1.5, 0.04, 2.1), WHITE, (0, 0, 1.1), ck); text("CHECK", 0.3, RED, (0, -0.03, 1.95), ck, extrude=0.005)
        for tx, z, t0, sz in (("$312.00", 1.55, 0.28, 0.4), ("+ 1 BOOT", 1.08, 0.54, 0.28), ("+ 1 STARFISH", 0.7, 0.72, 0.25), ("(EMOTIONAL)", 0.4, 0.78, 0.22)): o = text(tx, sz, INK, (0, -0.03, z), ck, extrude=0.005); appear_at(o, f(t0), pop=False)
        q = plate(YEL, 1.2); boot(q, 1.0); slide(q, -5.0, 1.35, 1, f(0.56)); K(q, "location", N, (1.45, BY, BZ)); ST = starfish(None, (1.65, 1.2, 2.45), 0.65); drips(ST["root"], [(-0.13, -0.25, 0.0), (0.13, -0.25, 0.0)], 1, N, fall=0.6, size=0.08); mouth_go(ST["mouth"], f(0.72), N, amt=3); appear_at(ST["root"], f(0.72))
        K(D["neck"], "rotation_euler", 1, (R(15), 0, R(-25))); expr(D, f(0.3), eyes="wide"); expr(D, f(0.58), eyes="normal"); expr(D, f(0.8), eyes="closed")
        caps3("$312", "PLUS ONE BOOT", "PLUS ONE EMOTIONAL\nSTARFISH", (RED, WHITE, STAR), cuts=(0.52, 0.7))
        cam_key(c, 1, (0.0, -6.0, 2.5), (0.05, 0, 1.85), lens=28); cam_key(c, N, (0.15, -4.9, 2.3), (0.15, 0, 1.85), lens=28)

    elif name == "pay":
        rest(guests=False); D = dale((-0.45, 0.2, 0), 5); V = person("vic", shirt=(0.6, 0.6, 0.4), hat=None, mustache=False, hair=None, belly=False); V["root"].location = (1.35, 1.4, 0); face(V, -5); arms(D, 1, l=(72, -8), r=(72, -8)); arms(D, f(0.3), l=(72, -8), r=(72, -8))
        w = empty("w", None, (-0.45, -0.85, 1.32)); wallet(w, 1.1); bl = []
        for k in range(7): b = empty("bl", None, (-0.45, -0.8, 1.7)); box((0.6, 0.03, 0.3), (0.45, 0.72, 0.45), (0, 0, 0), b); box((0.5, 0.035, 0.2), (0.7, 0.88, 0.68), (0, 0, 0), b); text("$100", 0.15, (0.1, 0.4, 0.2), (0, -0.025, 0), b, extrude=0.003); a = f(0.22 + k * 0.05); K(b, "location", a, (-0.45, -0.8, 1.6)); K(b, "location", a + 7, (0.2, -0.9, 2.1)); K(b, "location", a + 16, (0.75 + 0.05 * (k % 3), BY, BZ + 0.1 + 0.04 * k)); K(b, "rotation_euler", a + 7, (0, 0, 0)); K(b, "rotation_euler", a + 16, (R(-90), 0, R(k * 17)))
        p = plate(INK, 1.4); p.location = (0.8, BY, BZ); idc = empty("id", None, (-0.82, -1.35, 1.72)); box((1.15, 0.05, 0.72), (0.85, 0.92, 1.0), (0, 0, 0), idc); box((0.4, 0.06, 0.48), LBLUE, (-0.32, -0.01, -0.04), idc); ball((0.22, 0.05, 0.28), SKIN, (-0.32, -0.05, -0.02), idc, sub=2); [box((0.03, 0.03, 0.04), INK, (-0.32 + dx, -0.08, 0.02), idc) for dx in (-0.05, 0.05)]; text("IOWA", 0.13, RED, (0.22, -0.035, 0.22), idc, extrude=0.003); text("KEVIN", 0.22, INK, (0.22, -0.035, 0.0), idc, extrude=0.003); text("NOT DALE", 0.12, GRAY, (0.22, -0.035, -0.2), idc, extrude=0.003); appear_at(idc, f(0.56))
        expr(V, f(0.55), eyes="wide"); [arms(V, fr, l=(-15, 12 if i % 2 else 2), r=(-15, 2 if i % 2 else 12)) for i, fr in enumerate(range(1, N, 6))]; K(V["neck"], "rotation_euler", f(0.4), (R(15), 0, 0)); K(V["neck"], "rotation_euler", f(0.8), (R(15), 0, R(30))); K(D["neck"], "rotation_euler", f(0.6), (R(8), 0, 0)); K(D["neck"], "rotation_euler", f(0.7), (R(8), 0, R(-30))); expr(D, f(0.62), eyes="wide"); expr(D, f(0.78), eyes="normal"); nm = sign("KEVIN", (1.35, 1.0, 1.35), size=(0.6, 0.05, 0.24), color=WHITE, tcol=INK, tsize=0.18); appear_at(nm, f(0.6))
        caps3("HE PAYS", "WAIT. THAT'S NOT\nHIS MONEY.", "POOR BASTARD", (GREEN, WHITE, RED), cuts=(0.4, 0.78))
        cam_key(c, 1, (0.1, -6.4, 2.6), (0.1, 0, 1.9), lens=28); cam_key(c, N, (0.05, -5.2, 2.5), (0.05, 0, 1.95), lens=28)

    elif name == "again":
        t1 = f(0.28); tr = f(0.52); rest(speed=1.2, guests=False); ex = empty("ex", None, (3.0, 2.4, 0)); box((1.6, 0.2, 3.2), WOODD, (0, 0, 1.6), ex); box((1.35, 0.22, 2.9), (0.75, 0.9, 1.1), (0, 0, 1.5), ex); sign("EXIT", (0, -0.15, 3.5), size=(1.0, 0.08, 0.45), color=RED, tcol=WHITE, tsize=0.36, parent=ex)
        D = dale((0.35, 0.9, 0), 60, sockfoot=True); r_ = D["root"]; walk(D, 1, t1, (0.35, 0.9, 0), (2.0, 1.4, 0), step=6); K(r_, "rotation_euler", 1, (0, 0, R(75))); K(r_, "rotation_euler", f(0.4), (0, 0, R(75))); K(D["neck"], "rotation_euler", f(0.34), (0, 0, 0)); K(D["neck"], "rotation_euler", f(0.4), (0, 0, R(-70))); expr(D, f(0.4), eyes="wide"); K(r_, "rotation_euler", tr, (0, 0, R(75))); K(r_, "rotation_euler", tr + 5, (0, 0, R(-70))); K(D["neck"], "rotation_euler", tr, (0, 0, R(-70))); K(D["neck"], "rotation_euler", tr + 5, (0, 0, 0))
        K(r_, "location", tr, (2.0, 1.4, 0)); walk(D, tr + 6, f(0.76), (2.0, 1.4, 0), (0.35, 0.5, 0), step=5); K(r_, "rotation_euler", f(0.74), (0, 0, R(-70))); K(r_, "rotation_euler", f(0.82), (0, 0, 0)); K(r_, "location", f(0.8), (0.35, 0.3, 0)); arms(D, f(0.84), l=(45, -5), r=(45, -5)); expr(D, f(0.84), eyes="normal")
        p = plate(RED, 1.3); nigiri(p, -0.0, s=1.0, y=0.15); nigiri(p, 0.0, s=1.0, y=-0.15); [cone(0.05, 0.01, 0.22, RED, (x, -0.3, 0.2), p, rot=(0, R(a), 0), verts=6) for x, a in ((-0.28, 30), (0.28, -30))]; fl_ = [cone(0.09, 0, 0.3, ORANGE, (x, 0.1, 0.62), p, verts=5) for x in (-0.15, 0.05, 0.2)]; [K(o, "scale", fr, (1, 1, 0.6 + 0.8 * ((j + i) % 2))) for i, o in enumerate(fl_) for j, fr in enumerate(range(1, N + 4, 4))]
        K(p, "location", 1, (-3.6, BY, BZ), "LINEAR"); K(p, "location", f(0.28), (-2.2, BY, BZ), "LINEAR"); K(p, "location", f(0.5), (-0.7, BY, BZ), "LINEAR"); K(p, "location", N, (0.2, BY, BZ), "LINEAR"); rays = empty("rays", p, (0, 0.3, 0.4)); [box((0.06, 0.02, 0.45), YEL, (0.75 * math.sin(a * 0.6), 0, 0.75 * math.cos(a * 0.6)), rays, rot=(0, a * 0.6, 0)) for a in range(-2, 3)]; appear_at(rays, f(0.34)); hide_from(rays, f(0.6))
        tg = sign("SPICY TUNA", (-0.95, BY + 0.1, 2.45), size=(1.5, 0.05, 0.38), color=RED, tcol=YEL, tsize=0.3); appear_at(tg, f(0.34)); hide_from(tg, f(0.54))
        caps3("HALFWAY OUT\nTHE DOOR", "SPICY TUNA", "SAME DAMN SEAT", (WHITE, RED, YEL), cuts=(0.3, 0.62))
        cam_key(c, 1, (0.7, -7.6, 2.8), (0.9, 0.2, 1.95), lens=28); cam_key(c, f(0.3), (0.8, -7.4, 2.8), (0.9, 0.2, 1.95), lens=28); cam_key(c, f(0.42), (0.3, -7.2, 2.7), (0.35, 0.2, 1.95), lens=28); cam_key(c, f(0.6), (0.5, -7.4, 2.8), (0.6, 0.2, 1.95), lens=28); cam_key(c, N, (0.3, -8.2, 3.0), (0.15, 0.2, 2.0), lens=28)

    h.finalize_caps()
    bpy.context.scene.frame_set(1)
    return N


if __name__ == "__main__":
    k = int(sys.argv[1]); N = int(sys.argv[2]); out = sys.argv[3]
    build(SHOTS[k][1], N)
    from kit import render_frames
    render_frames(out, N)
# composed with cap_y=1300
