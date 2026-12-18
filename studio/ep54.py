"""Episode 54: The Doorbell Camera (random pick 2026-12-14-D)."""
import sys, random, math
sys.path.insert(0, "/home/claude/deadhead-dale/studio")

S = [l for l in '''Dale's in his recliner at midnight, watching the doorbell camera on his phone like it's a goddamn soap opera.
A deer in a brown delivery uniform walks up, drops a package on the porch, and kicks it, the hoofed little prick.
Then the deer leans in, licks the camera lens, and walks off into the dark.
Two minutes later a goose in a ski mask waddles up, grabs the package and runs, and Dale screams at his phone, drop it, you feathered piece of shit.
The goose stops, turns around, flips off the camera with one wing, and keeps on running.
Next come Christmas carolers, and they're all mailboxes, and the song is just a list of Dale's overdue bills, the tin bastards.
Then the moon rings the doorbell, says it's lost, and asks the camera if this is Delaware.
Dale's porch light is flicking on and off at the neighbor's porch light, flirting like a couple of horny goddamn teenagers.
That's it, Dale's going out there, and he opens the front door, and his porch is a nightclub, packed, bass thumping, velvet rope.
The bouncer is his own doormat, the one that says WELCOME, and it looks him up and down and says, not tonight, big man.
The deer and the goose are in the VIP section, they opened his package, it's a toaster, and they're making toast for the whole damn club.
The porch swing is DJing, swinging back and forth over the turntables, sweating its ass off.
Dale tries to sneak in behind the moon, and the doormat throws him off his own porch into a hedge, the scratchy bitch.
He lies in that hedge till two AM, when the club closes and everybody stumbles home across his lawn, the drunk assholes.
The goose leaves the empty package box on his chest, with a little note that says, thx.
The doormat flips itself over, and on the back it says GO AWAY, which is the most honest it's been all fucking year.
Back inside, Dale watches the replay, and on camera it's just him in a hedge, legs in the air, looking like a goddamn idiot.
He cracks a beer, cranks the recliner all the way back, and his phone dings: motion at the front door.'''.split("\n")]

SHOTS = list(enumerate(['recliner', 'deer', 'lick', 'goose', 'flip', 'carolers', 'moon', 'lights', 'club', 'bouncer', 'vip', 'dj',
                        'thrown', 'hedge', 'note', 'goaway', 'replay', 'again']))

SFX = {"recliner": [(0.03, "doorbell", 0.5), (0.4, "typing", 0.3), (0.75, "organ", 0.4)],
       "deer": [(0.05, "hooves", 0.7), (0.5, "thud", 0.8), (0.72, "punch", 0.8)],
       "lick": [(0.15, "squeak", 0.7), (0.4, "gurgle", 0.6), (0.78, "hooves", 0.5)],
       "goose": [(0.08, "honk", 0.8), (0.3, "steps", 0.6), (0.62, "sob", 0.3)],
       "flip": [(0.1, "honk", 0.6), (0.45, "rimshot", 0.5), (0.75, "flock", 0.4)],
       "carolers": [(0.05, "tincarol", 1.0), (0.7, "receipt", 0.6)],
       "moon": [(0.08, "doorbell", 1.0), (0.45, "windmachine", 0.3), (0.78, "trombone", 0.4)],
       "lights": [(0.05, "bulbpop", 0.6), (0.35, "kiss", 0.7), (0.7, "bulbpop", 0.5)],
       "club": [(0.06, "steps", 0.5), (0.4, "clubopen", 1.0)],
       "bouncer": [(0.05, "clubopen", 0.4), (0.4, "glass", 0.3), (0.8, "scratch", 0.6)],
       "vip": [(0.05, "clubopen", 0.4), (0.45, "toastpop", 1.0), (0.82, "crowd", 0.4)],
       "dj": [(0.04, "jukebox", 0.7), (0.4, "scratch", 0.5), (0.8, "applause", 0.4)],
       "thrown": [(0.1, "steps", 0.4), (0.46, "whoosh", 0.6), (0.62, "crash", 0.8)],
       "hedge": [(0.05, "snore", 0.4), (0.4, "snowsteps", 0.4), (0.7, "brawl", 0.4)],
       "note": [(0.08, "honk", 0.5), (0.4, "thud", 0.5), (0.72, "pageflip", 0.7)],
       "goaway": [(0.1, "blanketrip", 0.6), (0.5, "slam", 0.7), (0.8, "slowclap", 0.4)],
       "replay": [(0.06, "beep", 0.5), (0.5, "gallery", 0.3), (0.8, "laugh", 0.4)],
       "again": [(0.08, "beercan", 0.9), (0.4, "dresserdrag", 0.5), (0.82, "doorbell", 0.7)]}

INK = (0.08, 0.08, 0.1); GOLD = (0.95, 0.75, 0.15); RED = (0.85, 0.12, 0.1); YEL = (0.98, 0.8, 0.1); GREEN = (0.15, 0.5, 0.25); LBLUE = (0.5, 0.78, 1.0); PINK = (0.98, 0.5, 0.7)
WOOD = (0.62, 0.42, 0.24); WOODD = (0.34, 0.21, 0.13); METAL = (0.72, 0.74, 0.78); GRAY = (0.45, 0.45, 0.48); CREAM = (0.95, 0.9, 0.75); UPS = (0.36, 0.22, 0.1); FUR = (0.66, 0.45, 0.26)
HEDGE = (0.12, 0.38, 0.16); LAWN = (0.13, 0.3, 0.14); NIGHT = (0.05, 0.06, 0.14); MAT = (0.55, 0.36, 0.16); MOON = (1.0, 0.95, 0.68); RECL = (0.45, 0.28, 0.18); WALL = (0.55, 0.52, 0.45)
CARPET = (0.35, 0.3, 0.25); PURP = (0.55, 0.2, 0.75); CYAN = (0.1, 0.85, 0.9); MAG = (0.95, 0.15, 0.6); BOX = (0.72, 0.55, 0.32); SIDING = (0.7, 0.65, 0.5)
CAMLENS = 15


def build(name, N):
    import bpy
    from mathutils import Vector
    from common import tools
    from kit import (reset, person, cam_key, arms, walk, expr, talk, face, hide_from, K, box, ball, cyl, cone, plane, text, empty, mat,
                     R, WHITE, BLACK, SKIN, BROWN, BOOT, MOUTH, sign, goose, honk, goose_bob, bread)
    h = tools(N); f = h.f; appear_at = h.appear_at; caps3 = h.caps3; cut = h.cut; mouth_go = h.mouth_go
    facebits = h.facebits; drips = h.drips; hop = h.hop; puff = h.puff; sparks = h.sparks; bubble = h.bubble; c = None

    def bar(p, q, r, col, parent=None, verts=6):
        p, q = Vector(p), Vector(q); o = cyl(r, (q - p).length, col, (p + q) / 2, parent, verts=verts); o.rotation_euler = (q - p).to_track_quat("Z", "Y").to_euler(); return o

    # ------------------------------------------------------------ HUD (doorbell-camera overlay, parented to the camera)
    def hud(label="FRONT DOOR", stamp="12:04 AM", replay=False):
        cam = bpy.context.scene.camera; hh = 18.0 / CAMLENS; hw = hh * 720 / 1280; z = -1.0
        def t(body, x, y, sz, col, align="LEFT"):
            o = text(body, sz * hh, col, (x * hw, y * hh, z), cam, rot=(0, 0, 0), extrude=0.0); o.data.align_x = align; return o
        dot = ball((0.05 * hh,) * 3, RED, (-0.86 * hw, 0.9 * hh, z), cam); [K(dot, "scale", fr, (0.05 * hh,) * 3 if j % 2 == 0 else (0, 0, 0), "CONSTANT") for j, fr in enumerate(range(1, N + 12, 12))]
        t("REPLAY" if replay else "LIVE", -0.78, 0.885, 0.055, WHITE); t(stamp, 0.9, 0.885, 0.055, WHITE, "RIGHT"); t(label, -0.9, -0.92, 0.05, WHITE)
        for x, y, w_, h_ in ((-0.94, 0.8, 0.1, 0.01), (-0.94, 0.8, 0.01, 0.06), (0.94, 0.8, 0.1, 0.01), (0.94, 0.8, 0.01, 0.06)):
            box((w_ * hw, h_ * hh, 0.001), WHITE, ((x + (w_ / 2 if x < 0 else -w_ / 2)) * hw, (y - h_ / 2) * hh, z), cam)

    # ------------------------------------------------------------ sets
    def porch(bg=NIGHT, swing=True, mat_down=True, nb=True):
        """Dale's porch seen from the doorbell: door/camera at y=-3, porch to y=0, lawn beyond, neighbor's house at y=18."""
        reset(bg); bpy.context.scene.view_settings.exposure = 0.3
        plane((80, 80), LAWN); box((8, 3.2, 0.3), WOOD, (0, -1.6, 0.15)); [box((8, 0.04, 0.02), WOODD, (0, -3 + k * 0.4, 0.305)) for k in range(8)]
        box((2.2, 0.6, 0.15), WOOD, (0, 0.3, 0.08)); plane((1.6, 14), (0.4, 0.38, 0.36), (0, 7.4, 0.01))
        for x in (-3.8, 3.8): box((0.2, 0.2, 2.8), WHITE, (x, -0.1, 1.6)); box((0.15, 3.2, 0.12), WHITE, (x, -1.6, 1.0)); [box((0.06, 0.06, 0.7), WHITE, (x, -2.9 + k * 0.4, 0.65)) for k in range(8)]
        box((8.4, 3.4, 0.2), (0.3, 0.2, 0.18), (0, -1.6, 3.05))
        for x in (-2.5, 3.0, 5.6): hedge((x if x != -2.5 else -5.6, 0.8, 0))
        plane((80, 5), (0.22, 0.22, 0.24), (0, 13, 0.02))
        if nb:
            g = empty("nbh", None, (1.5, 20, 0)); box((12, 5, 5), SIDING, (0, 0, 2.5), g); [box((7, 5.4, 0.3), (0.3, 0.15, 0.12), (d * 3.0, 0, 6.0), g, rot=(0, R(d * 30), 0)) for d in (-1, 1)]
            box((1.3, 0.1, 2.4), WOODD, (0, -2.52, 1.2), g); [box((1.6, 0.1, 1.1), (1.0, 0.85, 0.4), (x, -2.52, 2.6), g) for x in (-3.5, 3.5)]
        rnd = random.Random(7); [ball((0.07,) * 3, WHITE, (rnd.uniform(-18, 18), rnd.uniform(28, 40), rnd.uniform(8, 22))) for _ in range(40)]
        if swing: porch_swing((-2.6, -1.6, 0))
        if mat_down: m = box((1.3, 0.8, 0.04), MAT, (0, -2.4, 0.32)); text("WELCOME", 0.2, CREAM, (0, -2.4, 0.345), rot=(0, 0, R(180)), extrude=0.005)

    def porch_cam(f0=1, f1=None, look=(0, 2.5, 0.9), loc=(0.2, -3.1, 2.05)):
        cam_key(c, f0, loc, look, lens=CAMLENS)
        if f1: cam_key(c, f1, loc, look, lens=CAMLENS)

    def hedge(loc, s=1.0):
        g = empty("hedge", None, loc); g.scale = (s,) * 3; box((2.4, 1.2, 1.1), HEDGE, (0, 0, 0.55), g); rnd = random.Random(int(loc[0] * 10))
        for k in range(9): ball((0.6, 0.6, 0.55), (0.1 + rnd.uniform(0, 0.08), 0.36 + rnd.uniform(0, 0.1), 0.15), (-1.0 + k * 0.25, rnd.uniform(-0.4, 0.4), 1.1), g)
        return g

    def porch_swing(loc, faced=False):
        g = empty("swg", None, (loc[0], loc[1], 2.9)); s_ = empty("seat", g, (0, 0, 0)); [bar((x, 0, 0), (x, 0, -2.0), 0.02, METAL, s_) for x in (-0.8, 0.8)]
        box((1.9, 0.6, 0.1), WOOD, (0, 0, -2.05), s_); box((1.9, 0.1, 0.7), WOOD, (0, 0.28, -1.7), s_); [box((0.08, 0.6, 0.35), WOODD, (x, 0, -1.85), s_) for x in (-0.92, 0.92)]
        m = facebits(s_, (0, 0.2, -1.6), s=1.2, brow="angry") if faced else None
        return dict(root=g, seat=s_, mouth=m)

    def living(lamp=True):
        reset((0.06, 0.05, 0.08)); bpy.context.scene.view_settings.exposure = 0.2
        plane((40, 40), CARPET); box((30, 0.3, 8), WALL, (0, 4, 4)); box((2.4, 0.1, 1.6), (0.08, 0.1, 0.25), (-3, 3.84, 2.6)); box((2.6, 0.12, 0.1), WHITE, (-3, 3.8, 2.6)); box((0.1, 0.12, 1.7), WHITE, (-3, 3.8, 2.6))
        box((1.6, 0.6, 1.1), (0.2, 0.2, 0.22), (3.2, 3.4, 0.55)); box((1.4, 0.1, 0.8), (0.1, 0.2, 0.35), (3.2, 3.08, 1.5))
        if lamp: cyl(0.06, 1.6, METAL, (-1.9, 1.5, 0.8)); cone(0.45, 0.25, 0.5, (1.0, 0.9, 0.6), (-1.9, 1.5, 1.75), verts=10)
        rc = empty("recl", None, (0, 0.6, 0)); box((1.6, 1.4, 0.75), RECL, (0, 0, 0.38), rc); bk = empty("bk", rc, (0, 0.55, 0.7)); box((1.5, 0.4, 1.6), RECL, (0, 0, 0.75), bk); bk.rotation_euler = (R(-12), 0, 0)
        [box((0.28, 1.4, 1.0), RECL, (x, 0, 0.62), rc) for x in (-0.78, 0.78)]; fr = empty("foot", rc, (0, -0.7, 0.55)); box((1.2, 0.2, 0.7), RECL, (0, 0, -0.3), fr); fr.rotation_euler = (R(-20), 0, 0)
        return rc, bk, fr

    def dale(loc=(0, 0, 0), rot=0, **kw):
        D = person("dale", **kw); D["root"].location = loc; face(D, rot); return D

    def sit(D, loc):
        D["root"].location = loc
        for lp in D["legs"]: lp.rotation_euler = (R(85), 0, 0)

    def phone(D, side=1, screen=LBLUE):
        g = empty("ph", D["hands"][side], (0, -0.1, 0.0)); box((0.2, 0.04, 0.34), BLACK, (0, 0, 0), g); sc = box((0.17, 0.05, 0.29), screen, (0, -0.01, 0), g); g.rotation_euler = (R(80), 0, 0); return g, sc

    def deer(loc, rot=0, uniform=True):
        D = person("deer", shirt=UPS if uniform else FUR, pants=UPS if uniform else FUR, skin=FUR, hat=None, belly=False, mustache=False, hair=None)
        n = D["neck"]; ball((0.42, 0.62, 0.38), FUR, (0, -0.42, 0.22), n); ball((0.16, 0.1, 0.12), BLACK, (0, -0.74, 0.3), n); ball((0.36, 0.1, 0.2), CREAM, (0, -0.68, 0.12), n)
        for s in (-1, 1): box((0.12, 0.08, 0.32), FUR, (s * 0.42, 0, 0.62), n, rot=(0, R(s * 55), 0)); bar((s * 0.2, 0, 0.75), (s * 0.45, 0, 1.25), 0.035, CREAM, n); bar((s * 0.36, 0, 1.05), (s * 0.18, -0.05, 1.3), 0.03, CREAM, n)
        if uniform: box((0.86, 0.82, 0.16), UPS, (0, 0.02, 0.74), n); box((0.6, 0.35, 0.04), UPS, (0, -0.5, 0.68), n); box((0.3, 0.05, 0.2), GOLD, (0, -0.7, 0.3) if False else (-0.2, -0.32, 0.55), D["torso"])
        tg = box((0.16, 0.12, 0.3), PINK, (0, -0.8, -0.02), n); tg.scale = (0, 0, 0); D["tongue"] = tg
        D["root"].location = loc; face(D, rot); return D

    def skigoose(loc, rot=0, s=1.0, wing=False):
        G = goose(loc, rot, s); n = G["neck"]; ball((0.26, 0.34, 0.25), (0.75, 0.08, 0.1), (0, -0.07, 0.57), n); ball((0.12,) * 3, WHITE, (0, -0.04, 0.72), n)
        for x in (-0.06, 0.06): box((0.07, 0.04, 0.05), WHITE, (x, -0.24, 0.6), n); box((0.03, 0.05, 0.03), BLACK, (x, -0.26, 0.6), n)
        box((0.6, 0.04, 0.05), WHITE, (0, -0.17, 0.5), n) if False else None
        if wing:
            w = empty("wing", G["root"], (0.28, 0.05, 0.55)); box((0.08, 0.55, 0.28), (0.4, 0.36, 0.3), (0.0, 0.1, 0.0), w); fg = box((0.06, 0.06, 0.32), (0.4, 0.36, 0.3), (0.0, -0.12, 0.2), w); G["wing"] = w; G["finger"] = fg
        return G

    def pkg(loc, parent=None, s=1.0, label=True):
        g = empty("pkg", parent, loc); g.scale = (s,) * 3; box((0.8, 0.6, 0.5), BOX, (0, 0, 0.25), g); box((0.82, 0.12, 0.51), (0.85, 0.75, 0.5), (0, 0, 0.25), g)
        if label: box((0.25, 0.02, 0.18), WHITE, (0.2, -0.31, 0.3), g); text("DALE", 0.08, INK, (0.2, -0.33, 0.3), g, extrude=0.003)
        return g

    def mailbox(loc, s=1.0, col=METAL, seed=0):
        g = empty("mbox", None, loc); g.scale = (s,) * 3; b = empty("mb", g, (0, 0, 1.15)); box((0.55, 0.9, 0.45), col, (0, 0, 0), b); cyl(0.275, 0.9, col, (0, 0, 0.22), b, rot=(R(90), 0, 0), verts=12)
        box((0.5, 0.03, 0.6), (0.6, 0.62, 0.66), (0, -0.46, 0.08), b); flag = empty("flag", b, (0.3, 0.2, 0.1)); box((0.04, 0.04, 0.5), RED, (0, 0, 0.25), flag); box((0.04, 0.25, 0.18), RED, (0, -0.12, 0.42), flag)
        m = facebits(b, (0, -0.49, 0.12), s=0.9, brow="sad" if seed % 2 else None); [bar((x, 0, 0.92), (x, 0, 0.0), 0.04, WOODD, g) for x in (-0.12, 0.12)]; [box((0.12, 0.2, 0.06), BOOT, (x, -0.05, 0.03), g) for x in (-0.12, 0.12)]
        return dict(root=g, body=b, mouth=m, flag=flag)

    def moon(loc, s=1.0):
        g = empty("moon", None, loc); g.scale = (s,) * 3; ball((2.0, 1.8, 2.0), MOON, (0, 0, 0), g, sub=2); rnd = random.Random(1)
        for k in range(6): a = rnd.uniform(0, 6.28); r_ = rnd.uniform(0.35, 0.8); cyl(rnd.uniform(0.1, 0.22), 0.1, (0.85, 0.82, 0.55), (r_ * math.cos(a), -0.9 + 0.12 * r_, r_ * math.sin(a)), g, rot=(R(90), 0, 0), verts=8)
        m = facebits(g, (0, -0.92, 0.1), s=1.6, brow="sad"); return dict(root=g, mouth=m)

    def doormat(loc, rot=0, back=False):
        g = empty("dmat", None, loc); g.rotation_euler = (0, 0, R(rot)); b = empty("mb", g, (0, 0, 0)); box((1.3, 0.1, 1.9), MAT, (0, 0, 1.15), b)
        text("WELCOME", 0.27, CREAM, (0, -0.06, 0.75), b, extrude=0.005); text("GO AWAY", 0.42, YEL, (0, 0.06, 0.85), b, rot=(R(90), 0, R(180)), extrude=0.005)
        m = facebits(b, (0, -0.06, 1.55), s=1.2, shades=True); bm = facebits(b, (0, 0.06, 1.55), s=1.2, brow="angry"); bm.parent.rotation_euler = (0, 0, R(180))
        A = []
        for s in (-1, 1): a = empty("arm", b, (s * 0.68, 0, 1.4)); cyl(0.08, 0.9, MAT, (0, 0, -0.42), a, verts=6); ball((0.2,) * 3, MAT, (0, 0, -0.9), a); a.rotation_euler = (0, R(-s * 20), 0); A.append(a)
        [cyl(0.07, 0.25, MAT, (x, 0, 0.12), b, verts=6) for x in (-0.3, 0.3)]; [box((0.2, 0.3, 0.08), BOOT, (x, -0.05, 0.04), b) for x in (-0.3, 0.3)]
        return dict(root=g, body=b, mouth=m, bmouth=bm, arms=A)

    def clubber(loc, seed=0, rot=0):
        rnd = random.Random(seed); P = person("cl%d" % seed, shirt=rnd.choice([PURP, CYAN, MAG, YEL, (0.2, 0.8, 0.3), WHITE]), pants=rnd.choice([(0.1, 0.1, 0.15), (0.2, 0.25, 0.5)]),
                                                skin=rnd.choice([SKIN, (0.75, 0.5, 0.35), (0.55, 0.36, 0.24), (0.95, 0.75, 0.6)]), hat=None, belly=rnd.random() < 0.4, mustache=rnd.random() < 0.3,
                                                hair=rnd.choice([(0.2, 0.12, 0.05), (0.9, 0.75, 0.3), (0.05, 0.05, 0.05), (0.7, 0.2, 0.1)]))
        P["root"].location = loc; face(P, rot); return P

    def dance(P, f0, f1, seed=0, rate=6):
        rnd = random.Random(seed); ph = rnd.randint(0, rate)
        hop(P["root"], f0 + ph, f1, h=0.12, rate=rate)
        for j, fr in enumerate(range(f0 + ph, f1, rate * 2)):
            u = 150 if j % 2 else 40; arms(P, fr, l=(u, 20), r=(190 - u, 20))

    def club_lights(f0, f1, center=(0, -1.5, 3.0)):
        db = empty("disco", None, center); ball((0.5,) * 3, METAL, (0, 0, 0), db, sub=1); K(db, "rotation_euler", f0, (0, 0, 0), "LINEAR"); K(db, "rotation_euler", f1, (0, 0, R(720)), "LINEAR"); bar(center, (center[0], center[1], 3.0), 0.01, INK)
        rnd = random.Random(5)
        for k in range(14):
            col = (PURP, CYAN, MAG, YEL)[k % 4]; o = box((0.5, 0.5, 0.02), col, (rnd.uniform(-3.6, 3.6), rnd.uniform(-2.8, -0.2), 0.32))
            [K(o, "scale", fr, (1, 1, 1) if (j + k) % 3 else (0, 0, 0), "CONSTANT") for j, fr in enumerate(range(f0, f1 + 6, 6))]
        for k, x in enumerate((-3.5, 3.5)):
            sp = empty("spot", None, (x, -0.2, 2.9)); cone(0.08, 0.6, 2.6, (MAG, CYAN)[k], (0, 0, -1.3), sp, verts=8); [K(sp, "rotation_euler", fr, (R(20 if j % 2 else -20), R((30 if j % 2 else 0) * (1 if k else -1)), 0)) for j, fr in enumerate(range(f0, f1 + 12, 12))]

    def rope(x0, x1, y, z=0.3):
        for x in (x0, x1): cyl(0.06, 1.0, GOLD, (x, y, z + 0.5)); ball((0.18,) * 3, GOLD, (x, y, z + 1.05)); cyl(0.22, 0.05, GOLD, (x, y, z + 0.02))
        n = 8
        for k in range(n): a = (x0 + (x1 - x0) * k / n, y, z + 0.9 - 0.25 * math.sin(math.pi * k / n)); b = (x0 + (x1 - x0) * (k + 1) / n, y, z + 0.9 - 0.25 * math.sin(math.pi * (k + 1) / n)); bar(a, b, 0.05, (0.7, 0.05, 0.12))

    def notes(f0, f1, loc, n=5, col=GOLD):
        for k in range(n):
            o = empty("note", None, loc); box((0.06, 0.02, 0.4), col, (0.1, 0, 0.2), o); ball((0.18, 0.06, 0.14), col, (0, 0, 0), o); a = f0 + k * 10
            appear_at(o, a); K(o, "location", a, loc); K(o, "location", min(f1, a + 40), (loc[0] + (k % 2 - 0.5) * 1.6, loc[1], loc[2] + 1.6)); hide_from(o, min(f1, a + 40))

    def hearts(f0, loc, n=5):
        for k in range(n):
            hg = empty("heart", None, (0, 0, 0)); [ball((0.22, 0.1, 0.22), PINK, (s * 0.09, 0, 0.05), hg) for s in (-1, 1)]; cone(0.17, 0, 0.24, PINK, (0, 0, -0.09), hg, rot=(R(180), 0, 0), verts=4)
            a = f0 + k * 8; appear_at(hg, a); x = loc[0] + (k - n / 2) * 0.35; K(hg, "location", a, (x, loc[1], loc[2])); K(hg, "location", a + 40, (x * 1.4, loc[1], loc[2] + 2.0))

    # ------------------------------------------------------------ shots
    if name == "recliner":
        rc, bk, fr = living(); D = dale(); sit(D, (0, 0.45, 0.72)); arms(D, 1, l=(60, -10), r=(70, -15)); ph, sc = phone(D, 1)
        tv = empty("glow", None, (0.35, -0.9, 1.9)); expr(D, f(0.3), eyes="wide"); expr(D, f(0.55), eyes="normal"); expr(D, f(0.7), eyes="wide")
        K(D["neck"], "rotation_euler", 1, (R(22), 0, R(-8))); K(D["neck"], "rotation_euler", N, (R(22), 0, R(-8)))
        for j, fr_ in enumerate(range(1, N, 18)): K(sc, "scale", fr_, (0.17, 0.05, 0.29) if j % 2 else (0.15, 0.05, 0.26), "CONSTANT")
        pop = empty("pop", D["hands"][0], (0, -0.12, -0.05)); cyl(0.17, 0.4, RED, (0, 0, 0.1), pop, verts=10); [ball((0.1,) * 3, CREAM, (0.06 * math.cos(k), 0.06 * math.sin(k), 0.34), pop) for k in range(5)]
        caps3("RECLINER.\nMIDNIGHT.", "THE DOORBELL\nCAMERA", "LIKE A GODDAMN\nSOAP OPERA", (WHITE, LBLUE, RED), cuts=(0.3, 0.6))
        cam_key(c, 1, (0.1, -5.8, 2.4), (0, 0.4, 1.6), lens=28); cam_key(c, N, (0.3, -3.6, 2.2), (0.15, 0.4, 1.7), lens=28)

    elif name == "deer":
        porch(); porch_cam(1, N); hud(stamp="12:04 AM"); dp = f(0.42); kk = f(0.68)
        D = deer((0, 9, 0)); walk(D, 1, dp - 8, (0.4, 9, 0), (0.1, -1.2, 0.3), step=5); arms(D, dp - 8, l=(70, 0), r=(70, 0)); arms(D, dp, l=(10, 5), r=(10, 5))
        P = pkg((0, 0, 0)); P.parent = D["hands"][0]; P.location = (0.57, -0.3, -0.05); P2 = pkg((0.1, -1.75, 0.3)); appear_at(P2, dp, pop=False); hide_from(P, dp)
        K(P2, "location", kk, (0.1, -1.75, 0.3)); K(P2, "location", kk + 8, (-1.3, -2.3, 0.9)); K(P2, "location", kk + 14, (-1.9, -2.5, 0.3)); K(P2, "rotation_euler", kk, (0, 0, 0)); K(P2, "rotation_euler", kk + 14, (R(80), R(40), R(30)))
        K(D["legs"][1], "rotation_euler", kk - 4, (R(30), 0, 0)); K(D["legs"][1], "rotation_euler", kk, (R(-70), 0, 0)); K(D["legs"][1], "rotation_euler", kk + 8, (0, 0, 0)); expr(D, kk, eyes="closed")
        sparks(kk, kk + 12, (-0.3, -1.9, 0.9), n=10, color=YEL, spread=1.0, size=0.08)
        caps3("A DEER", "DELIVERY\nUNIFORM", "KICKS IT.\nHOOFED LITTLE PRICK", (FUR, UPS if False else GOLD, RED), cuts=(0.3, 0.64))

    elif name == "lick":
        porch(); porch_cam(1, N); hud(stamp="12:05 AM"); D = deer((0.2, -1.6, 0.3), 0); lk = f(0.18); lv = f(0.62)
        arms(D, 1, l=(10, 5), r=(10, 5)); K(D["torso"], "rotation_euler", 1, (0, 0, 0)); K(D["torso"], "rotation_euler", f(0.12), (R(22), 0, 0)); K(D["torso"], "rotation_euler", lv - 6, (R(22), 0, 0)); K(D["torso"], "rotation_euler", lv, (0, 0, 0))
        K(D["root"], "location", f(0.12), (0.2, -1.75, 0.3)); K(D["root"], "location", lv, (0.2, -1.75, 0.3)); walk(D, lv + 2, N, (0.2, -1.75, 0.3), (2.6, 6.0, 0), step=5); K(D["root"], "rotation_euler", lv, (0, 0, 0)); K(D["root"], "rotation_euler", lv + 6, (0, 0, R(160)))
        tg = D["tongue"]; tg.scale = (0, 0, 0); [K(tg, "scale", fr, (0.2, 0.14, 0.6) if j % 2 == 0 else (0.16, 0.12, 0.3), "CONSTANT") for j, fr in enumerate(range(lk, lv - 6, 5))]; K(tg, "scale", lv - 6, (0, 0, 0), "CONSTANT")
        smear = empty("smear", bpy.context.scene.camera, (0.04, -0.06, -0.3)); ball((0.16, 0.1, 0.01), (0.85, 0.75, 0.85), (0, 0, 0), smear); appear_at(smear, lk + 10, pop=False)
        caps3("LEANS IN", "LICKS THE LENS", "INTO THE DARK", (WHITE, PINK, LBLUE), cuts=(0.18, 0.62))

    elif name == "goose":
        porch(); P2 = pkg((-1.9, -2.5, 0.3)); P2.rotation_euler = (R(80), R(40), R(30)); hud(stamp="12:07 AM"); gb = f(0.3); yl = f(0.6)
        G = skigoose((1.6, 6.0, 0.0), 0, 1.25); r_ = G["root"]; K(r_, "location", 1, (1.6, 6.0, 0)); K(r_, "location", gb - 4, (-1.6, -1.9, 0.3)); goose_bob(G, 1, gb, rate=5)
        K(P2, "location", gb, (-1.9, -2.5, 0.3)); K(P2, "location", gb + 4, (-1.6, -2.1, 0.75)); K(P2, "rotation_euler", gb + 4, (0, 0, 0)); P2.parent = None
        K(r_, "location", gb + 4, (-1.6, -1.9, 0.3)); K(r_, "rotation_euler", gb + 4, (0, 0, 0)); K(r_, "rotation_euler", gb + 8, (0, 0, R(160))); K(r_, "location", yl - 1, (0.2, 8.0, 0), "LINEAR")
        K(P2, "location", yl - 1, (0.25, 8.1, 0.45), "LINEAR"); honk(G, 1, gb, rate=6)
        cut(yl, (0.2, -3.1, 2.05), (0, 2.5, 0.9), CAMLENS, (0.1, -4.2, 2.3), (0, 0.4, 1.65), 28)
        L = empty("liv", None, (0, 40, 0)); rc = empty("rc", L, (0, 0.6, 0)); box((1.6, 1.4, 0.75), RECL, (0, 0, 0.38), rc); box((1.5, 0.4, 1.6), RECL, (0, 0.55, 1.45), rc); plane((20, 20), CARPET, (0, 0, 0.0), parent=L); box((20, 0.3, 8), WALL, (0, 4, 4), L)
        D = dale((0, 40.45, 0.72)); [setattr(lp, "rotation_euler", (R(85), 0, 0)) for lp in D["legs"]]; ph, sc = phone(D, 1); arms(D, 1, l=(60, -10), r=(80, -15)); expr(D, yl, eyes="wide", mouth="huge")
        for j, fr in enumerate(range(yl, N, 4)): K(D["torso"], "rotation_euler", fr, (R(-8 if j % 2 else 4), 0, 0)); arms(D, fr, l=(120 if j % 2 else 80, 30), r=(80, -15))
        cam_key(c, yl, (0.1, 35.4, 2.6), (0, 40.4, 2.3), lens=28); cam_key(c, N, (0.15, 36.2, 2.5), (0, 40.4, 2.3), lens=28)
        caps3("GOOSE.\nSKI MASK.", "GRABS IT\nAND RUNS", "YOU FEATHERED\nPIECE OF SHIT", (WHITE, RED, RED), cuts=(0.3, 0.6))

    elif name == "flip":
        porch(); porch_cam(1, N); hud(stamp="12:07 AM"); st = f(0.15); fl = f(0.38); go = f(0.7)
        G = skigoose((0.4, -0.6, 0.3), 180, 1.8, wing=True); r_ = G["root"]; P2 = pkg((0, 0, 0), s=0.8); P2.parent = r_; P2.location = (0, 0.55, 0.2)
        K(r_, "location", 1, (0.4, -0.6, 0.3)); K(r_, "location", st, (0.4, 0.5, 0.08)); K(r_, "rotation_euler", st, (0, 0, R(180))); K(r_, "rotation_euler", st + 6, (0, 0, R(0)))
        w = G["wing"]; K(w, "rotation_euler", fl - 4, (0, 0, 0)); K(w, "rotation_euler", fl, (0, R(-80), 0)); K(w, "rotation_euler", go - 4, (0, R(-80), 0)); K(w, "rotation_euler", go, (0, 0, 0)); [K(w, "location", fr, (0.28, 0.05, 0.55 + (0.06 if j % 2 else 0))) for j, fr in enumerate(range(fl, go, 4))]
        K(r_, "rotation_euler", go, (0, 0, 0)); K(r_, "rotation_euler", go + 5, (0, 0, R(180))); K(r_, "location", go, (0.4, 0.5, 0.08)); K(r_, "location", N, (-1.5, 10, 0), "LINEAR"); honk(G, go, N, rate=5)
        caps3("STOPS.\nTURNS AROUND.", "ONE WING", "KEEPS ON\nRUNNING", (WHITE, RED, YEL), cuts=(0.36, 0.7))
        cam_key(c, 1, (0.2, -3.1, 2.05), (0.2, 2.5, 0.9), lens=CAMLENS); cam_key(c, fl, (0.2, -3.1, 2.05), (0.3, 2.5, 0.9), lens=CAMLENS); cam_key(c, go, (0.2, -3.1, 2.05), (0.3, 2.5, 0.9), lens=CAMLENS)

    elif name == "carolers":
        porch(); porch_cam(1, N); hud(stamp="12:31 AM"); M = []
        for k, (x, y) in enumerate(((-2.1, -0.6), (-0.7, -0.3), (0.7, -0.4), (2.1, -0.7))):
            m_ = mailbox((x, y + 3, 0.3 if y < 0 else 0), 1.05, col=(METAL, (0.2, 0.3, 0.6), (0.15, 0.4, 0.2), METAL)[k], seed=k); M.append(m_); K(m_["root"], "location", 1, (x, y + 4, 0)); K(m_["root"], "location", f(0.25), (x, y, 0.3))
            mouth_go(m_["mouth"], f(0.2), N, rate=5, amt=3.5); hop(m_["root"], f(0.25), N, h=0.06, rate=8, phase=k * 2); [K(m_["flag"], "rotation_euler", fr, (R(-80 if j % 2 else 0), 0, 0), "CONSTANT") for j, fr in enumerate(range(f(0.25) + k * 3, N, 12))]
            hat = empty("sh", m_["body"], (0, 0, 0.5)); cone(0.25, 0, 0.45, RED, (0, 0, 0.2), hat, verts=8); ball((0.12,) * 3, WHITE, (0, 0, 0.45), hat)
        sh = sign("ELECTRIC $212\nCABLE $189\nCREDIT CARD $$$$", (0, -0.9, 2.15), size=(2.4, 0.05, 1.1), color=CREAM, tcol=RED, tsize=0.26); appear_at(sh, f(0.5)); notes(f(0.2), N, (-1.2, -0.5, 2.0), n=6)
        caps3("CHRISTMAS\nCAROLERS", "ALL MAILBOXES", "OVERDUE BILLS.\nTIN BASTARDS.", (GREEN if False else WHITE, LBLUE, RED), cuts=(0.24, 0.5))

    elif name == "moon":
        porch(); porch_cam(1, N); hud(stamp="1:12 AM"); Mo = moon((0.3, -0.6, 1.9), 0.95); r_ = Mo["root"]; K(r_, "location", 1, (0.8, 12, 9)); K(r_, "location", f(0.2), (0.3, -0.6, 1.9))
        [K(r_, "location", fr, (0.3, -0.6, 1.9 + (0.1 if j % 2 else 0))) for j, fr in enumerate(range(f(0.22), N, 10))]; mouth_go(Mo["mouth"], f(0.32), N, rate=4)
        dd = text("DING DONG", 0.32, YEL, (1.9, -1.8, 2.4), extrude=0.02); appear_at(dd, f(0.18)); hide_from(dd, f(0.4)); sparks(f(0.18), f(0.18) + 12, (1.6, -2.3, 1.9), n=8, color=YEL, spread=0.8, size=0.07)
        b1 = bubble("I'M LOST", (0.4, -1.7, 0.95), w=1.6, h=0.5, ts=0.26); appear_at(b1, f(0.38)); hide_from(b1, f(0.6)); b2 = bubble("IS THIS\nDELAWARE?", (0.4, -1.7, 0.95), w=1.6, h=0.8, ts=0.26); appear_at(b2, f(0.62))
        caps3("THE MOON", "RINGS THE\nDOORBELL", "IS THIS\nDELAWARE?", (YEL, WHITE, LBLUE), cuts=(0.2, 0.6))

    elif name == "lights":
        porch(swing=False, mat_down=False); g_ = empty("pl", None, (-1.2, -1.8, 2.3)); box((0.3, 0.3, 0.45), INK, (0, 0, 0), g_); glow = ball((0.32,) * 3, (1.0, 0.9, 0.5), (0, -0.08, -0.05), g_); mA = facebits(g_, (0, -0.2, 0.0), s=0.55)
        n_ = empty("npl", None, (1.0, 17.4, 2.5)); n_.scale = (3, 3, 3); box((0.3, 0.3, 0.45), INK, (0, 0, 0), n_); glow2 = ball((0.32,) * 3, (1.0, 0.75, 0.85), (0, -0.08, -0.05), n_); mB = facebits(n_, (0, -0.2, 0.0), s=0.55)
        for j, fr in enumerate(range(1, N, 9)): K(glow, "scale", fr, (0.32,) * 3 if j % 2 == 0 else (0.0,) * 3, "CONSTANT")
        for j, fr in enumerate(range(5, N, 11)): K(glow2, "scale", fr, (0.32,) * 3 if j % 2 == 0 else (0.0,) * 3, "CONSTANT")
        hearts(f(0.35), (-1.0, -1.5, 2.6), n=4); hearts(f(0.55), (1.0, 16.5, 4.2), n=5); mouth_go(mA, f(0.5), f(0.7), rate=5); mouth_go(mB, f(0.3), f(0.5), rate=5)
        caps3("PORCH LIGHT", "FLIRTING WITH\nTHE NEIGHBOR'S", "HORNY GODDAMN\nTEENAGERS", (YEL, PINK, RED), cuts=(0.32, 0.62))
        cam_key(c, 1, (-2.6, -4.6, 2.2), (-0.2, 6, 2.4), lens=24); cam_key(c, N, (-1.9, -3.8, 2.3), (0.4, 8, 2.6), lens=26)

    elif name == "club":
        op = f(0.4); porch(bg=(0.12, 0.02, 0.18), swing=False, mat_down=False); bpy.context.scene.view_settings.exposure = 0.35
        box((8, 0.3, 4), WALL, (-5.45, -3.15, 2)); box((8, 0.3, 4), WALL, (5.45, -3.15, 2)); box((2.9, 0.3, 1.0), WALL, (0, -3.15, 3.5)); box((40, 0.3, 4), WALL, (0, -3.2, 6))
        plane((12, 10), CARPET, (0, -8.2, 0.31)); dr = empty("door", None, (-1.45, -3.15, 0.3)); box((1.6, 0.12, 2.7), (0.55, 0.15, 0.12), (0.8, 0, 1.35), dr); ball((0.12,) * 3, GOLD, (1.4, -0.08, 1.3), dr)
        K(dr, "rotation_euler", op - 4, (0, 0, 0)); K(dr, "rotation_euler", op + 4, (0, 0, R(-105)))
        D = dale((0.2, -6.2, 0.3), 180); walk(D, 1, op - 6, (0.2, -6.2, 0.3), (-0.75, -4.0, 0.3), step=5); arms(D, op - 4, l=(10, 5), r=(75, 0)); arms(D, op + 4, l=(10, 5), r=(20, 5)); arms(D, f(0.6), l=(20, 60), r=(20, 60))
        K(D["torso"], "rotation_euler", f(0.55), (0, 0, 0)); K(D["torso"], "rotation_euler", f(0.62), (R(-10), 0, 0))
        for k in range(10): P = clubber((-3.0 + (k % 5) * 1.5, -1.4 + (k // 5) * 1.3, 0.3), seed=k + 3, rot=random.Random(k).uniform(-30, 30)); dance(P, op, N, seed=k)
        club_lights(op, N); rope(-0.9, 0.9, -2.5); sg = sign("CLUB DALE", (0, -0.1, 3.4), size=(2.6, 0.1, 0.6), color=INK, tcol=MAG, tsize=0.45)
        caps3("THAT'S IT.", "HIS PORCH IS\nA NIGHTCLUB", "BASS. VELVET\nROPE. PACKED.", (WHITE, MAG, CYAN), cuts=(0.4, 0.7))
        cam_key(c, 1, (0.3, -10.0, 2.6), (0.1, -3, 1.9), lens=26); cam_key(c, op, (0.3, -8.6, 2.5), (0.1, -2, 1.9), lens=26); cam_key(c, N, (0.7, -8.6, 3.0), (0.5, -1, 1.7), lens=26)

    elif name == "bouncer":
        porch(bg=(0.12, 0.02, 0.18), swing=False, mat_down=False); bpy.context.scene.view_settings.exposure = 0.35; rope(-1.8, 0.0, -1.8)
        Mt = doormat((-0.9, -0.9, 0.3), 0); b = Mt["body"]; mouth_go(Mt["mouth"], f(0.72), N, rate=4)
        D = dale((0.9, -2.4, 0.3), 120); arms(D, 1, l=(10, 5), r=(10, 5)); expr(D, f(0.5), eyes="wide")
        for t, a in ((0.38, 0), (0.46, -18), (0.54, 10), (0.62, -18), (0.7, 0)): K(b, "rotation_euler", f(t), (R(a), 0, 0))
        [K(a, "rotation_euler", f(0.7), (R(-60), R(-s * 25), 0)) for s, a in zip((-1, 1), Mt["arms"])]
        for k in range(6): P = clubber((-3.0 + k * 1.2, 1.6, 0.3), seed=k + 20); dance(P, 1, N, seed=k)
        club_lights(1, N); b1 = bubble("NOT TONIGHT,\nBIG MAN.", (-0.9, -1.6, 3.15), w=1.9, h=0.75, ts=0.25); appear_at(b1, f(0.72))
        caps3("THE BOUNCER", "HIS OWN\nDOORMAT", "NOT TONIGHT,\nBIG MAN", (WHITE, MAT if False else GOLD, RED), cuts=(0.22, 0.7))
        cam_key(c, 1, (0.6, -7.2, 2.4), (-0.3, -1, 1.8), lens=28); cam_key(c, f(0.38), (0.2, -6.3, 2.3), (-0.6, -1, 1.75), lens=28); cam_key(c, f(0.62), (0.2, -6.0, 2.0), (-0.7, -1, 1.3), lens=28); cam_key(c, N, (0.1, -5.6, 2.3), (-0.6, -1, 1.9), lens=28)

    elif name == "vip":
        porch(bg=(0.12, 0.02, 0.18), swing=False, mat_down=False); bpy.context.scene.view_settings.exposure = 0.35; club_lights(1, N)
        box((3.2, 0.9, 0.5), (0.6, 0.05, 0.12), (0, -0.6, 0.55)); box((3.2, 0.3, 0.9), (0.6, 0.05, 0.12), (0, -0.2, 0.95)); sign("VIP", (0, 0.0, 2.7), size=(1.4, 0.1, 0.6), color=INK, tcol=GOLD, tsize=0.5); rope(-1.9, 1.9, -2.6)
        D = deer((-0.8, -0.8, 0.3), 0, uniform=True); [setattr(lp, "rotation_euler", (R(85), 0, 0)) for lp in D["legs"]]; D["root"].location = (-0.85, -0.75, 0.55)
        G = skigoose((0.9, -0.75, 0.8), 0, 1.25); goose_bob(G, 1, N, rate=6)
        tb = box((1.4, 0.7, 0.5), WOOD, (0, -1.6, 0.55)); ts = empty("toaster", None, (0, -1.6, 0.8)); box((0.6, 0.4, 0.4), METAL, (0, 0, 0.2), ts); [box((0.08, 0.3, 0.02), INK, (x, 0, 0.41), ts) for x in (-0.12, 0.12)]; P2 = pkg((0.9, -1.75, 0.8), s=0.6); P2.rotation_euler = (R(70), 0, R(20))
        for k in range(6):
            b_ = bread((0, 0, 0), rot=(0, 0, 0), s=1.3); a = f(0.42 + k * 0.08); appear_at(b_, a, pop=False); x = (-3 + k * 1.2)
            K(b_, "location", a, (0.1 * (k % 2), -1.6, 1.0)); K(b_, "location", a + 7, (x * 0.6, -1.9, 2.9)); K(b_, "location", a + 16, (x, -2.0, 1.9)); K(b_, "rotation_euler", a + 16, (R(360), R(180), 0))
        arms(D, 1, l=(40, 0), r=(40, 0)); arms(D, f(0.5), l=(150, 10), r=(150, 10)); expr(D, f(0.5), mouth="open")
        for k in range(6): P = clubber((-3.0 + k * 1.2, 1.4, 0.3), seed=k + 40); dance(P, 1, N, seed=k + 3)
        caps3("THE VIP SECTION", "IT'S A TOASTER", "TOAST FOR THE\nWHOLE DAMN CLUB", (GOLD, WHITE, YEL), cuts=(0.3, 0.55))
        cam_key(c, 1, (0.0, -7.4, 2.5), (0, -0.8, 1.4), lens=28); cam_key(c, N, (0.2, -6.0, 2.3), (0.1, -0.8, 1.4), lens=28)

    elif name == "dj":
        porch(bg=(0.12, 0.02, 0.18), swing=False, mat_down=False); bpy.context.scene.view_settings.exposure = 0.35; club_lights(1, N)
        box((3.6, 0.2, 0.2), WOODD, (0, -1.3, 3.0)); Sw = porch_swing((0, -1.3, 0), faced=True); s_ = Sw["root"]; s_.location = (0, -1.3, 3.0)
        for j, fr in enumerate(range(1, N + 16, 16)): K(s_, "rotation_euler", fr, (R(24 if j % 2 else -24), 0, 0))
        tbl = box((2.6, 0.9, 0.8), INK, (0, -1.3, 0.7)); text("DJ PORCH SWING", 0.18, CYAN, (0, -1.76, 0.75), extrude=0.005)
        for x in (-0.7, 0.7): tt = cyl(0.33, 0.05, (0.15, 0.15, 0.17), (x, -1.3, 1.13), verts=16); lab = box((0.14, 0.14, 0.01), MAG, (x + 0.15, -1.3, 1.16)); K(tt, "rotation_euler", 1, (0, 0, 0), "LINEAR"); K(tt, "rotation_euler", N, (0, 0, R(1440)), "LINEAR")
        mouth_go(Sw["mouth"], f(0.3), f(0.6), rate=5); drips(Sw["seat"], [(-0.4, -0.05, -1.45), (0.4, -0.05, -1.45), (0.0, -0.05, -1.35)], f(0.55), N, fall=0.7, size=0.07)
        for k in range(6): P = clubber(((-3.3, -2.3, 2.3, 3.3, -3.0, 3.0)[k], (-0.6, 0.6, 0.6, -0.6, -2.4, -2.4)[k], 0.3), seed=k + 60); dance(P, 1, N, seed=k + 6)
        caps3("THE PORCH\nSWING IS DJING", "BACK AND\nFORTH", "SWEATING ITS\nASS OFF", (CYAN, WHITE, RED), cuts=(0.3, 0.55))
        cam_key(c, 1, (0.6, -8.2, 2.4), (0, -1.3, 1.7), lens=28); cam_key(c, N, (0.1, -6.6, 2.3), (0, -1.3, 1.8), lens=28)

    elif name == "thrown":
        porch(bg=(0.12, 0.02, 0.18), swing=False, mat_down=False); bpy.context.scene.view_settings.exposure = 0.35; club_lights(1, N); rope(-1.8, 0.0, -1.5)
        Mt = doormat((-0.9, -0.6, 0.3), 0); th = f(0.5); Mo = moon((2.6, -1.8, 1.2), 0.55); mr = Mo["root"]; K(mr, "location", 1, (3.2, -1.9, 1.2)); K(mr, "location", th - 8, (0.6, -1.9, 1.2))
        D = dale((3.4, -1.9, 0.3), 120); r_ = D["root"]; K(D["torso"], "rotation_euler", 1, (R(35), 0, 0)); walk(D, 1, th - 10, (3.6, -1.6, 0.3), (0.9, -1.6, 0.3), step=7, bob=0.03); arms(D, 1, l=(40, 10), r=(40, 10))
        [K(a, "rotation_euler", th - 4, (R(-70), 0, 0)) for a in Mt["arms"]]; [K(a, "rotation_euler", th, (R(-150), 0, 0)) for a in Mt["arms"]]; [K(a, "rotation_euler", th + 10, (R(-20), 0, 0)) for a in Mt["arms"]]
        K(r_, "location", th, (0.9, -1.6, 0.3)); K(r_, "location", th + 8, (3.0, -0.4, 3.2)); K(r_, "location", th + 16, (5.6, 0.8, 0.9)); K(r_, "rotation_euler", th, (0, 0, R(120))); K(r_, "rotation_euler", th + 16, (R(160), R(200), R(120)))
        expr(D, th, eyes="wide", mouth="huge"); arms(D, th + 2, l=(170, 40), r=(170, 40)); [K(lp, "rotation_euler", th + 4, (R(40 * s), 0, 0)) for s, lp in zip((-1, 1), D["legs"])]
        sparks(th + 15, th + 30, (5.6, 0.8, 1.3), n=18, color=(0.2, 0.6, 0.25), spread=1.6, size=0.14)
        for k in range(5): P = clubber((-3.6 + k * 1.3, 1.4, 0.3), seed=k + 80); dance(P, 1, N, seed=k + 9)
        caps3("SNEAKS IN\nBEHIND THE MOON", "OFF HIS\nOWN PORCH", "SCRATCHY\nBITCH", (WHITE, YEL, RED), cuts=(0.46, 0.72))
        cam_key(c, 1, (0.8, -8.4, 2.6), (1.2, -1, 1.6), lens=26); cam_key(c, th, (0.8, -8.4, 2.6), (1.2, -1, 1.6), lens=26); cam_key(c, N, (2.2, -7.6, 2.4), (4.0, 0.5, 1.3), lens=26)

    elif name == "hedge":
        porch(swing=False, mat_down=False); bpy.context.scene.view_settings.exposure = 0.3; hedge((0.0, 3.0, 0), 1.4)
        D = dale((0, 3.0, 2.95)); D["root"].rotation_euler = (0, R(180), 0); [setattr(lp, "rotation_euler", (0, R(s * 18), 0)) for s, lp in zip((-1, 1), D["legs"])]
        for j, fr in enumerate(range(1, N, 20)): [K(lp, "rotation_euler", fr, (R(8 if j % 2 else -8), R(s * 18), 0)) for s, lp in zip((-1, 1), D["legs"])]
        ck = sign("2:00 AM", (-2.4, 6.0, 3.4), size=(1.6, 0.08, 0.55), color=INK, tcol=RED, tsize=0.42); appear_at(ck, f(0.18))
        for k in range(6):
            P = clubber((0, 0, 0), seed=k + 100); a = f(0.35 + k * 0.08); x0 = -6 + (k % 2) * 0.5; y0 = 4.8 + k * 0.6
            walk(P, a, min(N, a + 60), (-1.5, y0 - 2, 0), (7, y0 + 2, 0), step=6); face(P, -70); K(P["root"], "rotation_euler", a, (0, R(12), R(-70))); K(P["root"], "rotation_euler", a + 30, (0, R(-12), R(-60)))
            [K(P["root"], "rotation_euler", fr, (0, R(14 if j % 2 else -14), R(-70))) for j, fr in enumerate(range(a, min(N, a + 60), 10))]; expr(P, a, eyes="closed")
        caps3("IN THE HEDGE", "TILL 2 AM", "THE DRUNK\nASSHOLES", (HEDGE if False else (0.4, 0.9, 0.4), RED, RED), cuts=(0.3, 0.6))
        cam_key(c, 1, (-0.6, -2.4, 2.6), (0.2, 3, 1.9), lens=26); cam_key(c, N, (-0.4, -0.4, 2.4), (0.2, 3, 1.9), lens=26)

    elif name == "note":
        reset(NIGHT); bpy.context.scene.view_settings.exposure = 0.3; plane((60, 60), LAWN); hedge((0, 1.1, 0), 1.3); hedge((-2.9, 1.1, 0), 1.3); hedge((2.9, 1.1, 0), 1.3)
        D = dale((0, 0.0, 1.75)); D["root"].rotation_euler = (R(-90), 0, 0); arms(D, 1, l=(0, 40), r=(0, 40)); expr(D, 1, eyes="closed"); expr(D, f(0.35), eyes="wide"); expr(D, f(0.5), eyes="normal")
        dp = f(0.3); G = skigoose((2.8, -1.5, 0), 60, 1.3); r_ = G["root"]; K(r_, "location", 1, (3.6, -2.0, 0)); K(r_, "location", dp - 6, (1.1, 0.1, 0.0)); goose_bob(G, 1, N, rate=6); K(r_, "location", N, (1.1, 0.1, 0))
        P2 = pkg((0, 0, 0), s=0.7); K(P2, "location", 1, (1.0, -0.6, 0.0)); K(P2, "location", dp - 6, (1.0, -0.6, 0.0)); K(P2, "location", dp + 4, (0.0, 0.95, 2.2)); appear_at(P2, 1, pop=False)
        nt = empty("nt", None, (0.2, 0.95, 2.75)); box((0.5, 0.02, 0.35), WHITE, (0, 0, 0), nt); text("thx", 0.2, INK, (0, -0.02, 0), nt, extrude=0.003); nt.rotation_euler = (R(-50), 0, R(8)); appear_at(nt, f(0.62))
        honk(G, f(0.62), f(0.78), rate=4)
        caps3("THE GOOSE", "EMPTY BOX.\nON HIS CHEST.", "THX", (WHITE, GOLD, YEL), cuts=(0.3, 0.6))
        cam_key(c, 1, (0.6, -3.4, 4.6), (0.2, 1.0, 1.6), lens=24); cam_key(c, f(0.6), (0.4, -2.8, 4.4), (0.3, 1.0, 1.7), lens=24); cam_key(c, N, (0.3, -2.5, 4.3), (0.3, 1.0, 1.8), lens=24)

    elif name == "goaway":
        porch(swing=False, mat_down=False); bpy.context.scene.view_settings.exposure = 0.3; Mt = doormat((0, -1.5, 0.3), 0); r_ = Mt["root"]; fl = f(0.2)
        K(r_, "rotation_euler", fl, (0, 0, 0)); K(r_, "rotation_euler", fl + 8, (0, 0, R(190))); K(r_, "rotation_euler", fl + 12, (0, 0, R(180))); hop(r_, fl, fl + 10, h=0.5, rate=5)
        mouth_go(Mt["bmouth"], f(0.5), f(0.7), rate=5); sparks(fl + 10, fl + 22, (0, -1.6, 1.5), n=10, color=RED, spread=1.2, size=0.08)
        caps3("FLIPS ITSELF\nOVER", "GO AWAY", "MOST HONEST\nALL FUCKING YEAR", (WHITE, RED, YEL), cuts=(0.3, 0.6))
        cam_key(c, 1, (0.4, -6.6, 2.2), (0, -1.5, 1.4), lens=28); cam_key(c, N, (0.1, -5.0, 2.0), (0, -1.5, 1.5), lens=28)

    elif name == "replay":
        porch(mat_down=True); bpy.context.scene.view_settings.exposure = 0.25; hedge((1.8, 1.2, 0), 1.0)
        D = dale((1.8, 1.2, 2.5)); D["root"].rotation_euler = (0, R(180), 0); [setattr(lp, "rotation_euler", (0, R(s * 18), 0)) for s, lp in zip((-1, 1), D["legs"])]
        for j, fr in enumerate(range(1, N, 14)): [K(lp, "rotation_euler", fr, (R(10 if j % 2 else -10), R(s * 22), 0)) for s, lp in zip((-1, 1), D["legs"])]
        hud(stamp="2:14 AM", replay=True); porch_cam(1, f(0.4)); cam_key(c, N, (0.2, -3.1, 2.05), (2.0, 2.0, 1.0), lens=CAMLENS)
        caps3("THE REPLAY", "LEGS IN\nTHE AIR", "GODDAMN\nIDIOT", (WHITE, LBLUE, RED), cuts=(0.3, 0.62))

    elif name == "again":
        rc, bk, fr = living(); D = dale(); sit(D, (0, 0.45, 0.72)); arms(D, 1, l=(60, -10), r=(70, -15)); ph, sc = phone(D, 1); cr = f(0.12); lb = f(0.4); dg = f(0.78)
        can = empty("can", D["hands"][0], (0, -0.1, -0.05)); cyl(0.12, 0.36, (0.75, 0.1, 0.12), (0, 0, 0.1), can, verts=10); cyl(0.12, 0.03, METAL, (0, 0, 0.29), can, verts=10)
        puff((-0.6, -0.4, 1.9), cr, n=4, col=WHITE, size=0.2, rise=0.6, life=18); arms(D, cr + 6, l=(110, -20), r=(70, -15)); arms(D, cr + 20, l=(60, -10), r=(70, -15))
        K(bk, "rotation_euler", lb, (R(-12), 0, 0)); K(bk, "rotation_euler", lb + 12, (R(-55), 0, 0)); K(fr, "rotation_euler", lb, (R(-20), 0, 0)); K(fr, "rotation_euler", lb + 12, (R(-85), 0, 0))
        K(D["torso"], "rotation_euler", lb, (0, 0, 0)); K(D["torso"], "rotation_euler", lb + 12, (R(30), 0, 0)); [K(lp, "rotation_euler", lb + 12, (R(65), 0, 0)) for lp in D["legs"]]; K(D["root"], "location", lb + 12, (0, 0.6, 0.75)); expr(D, lb + 12, eyes="closed")
        bl = bubble("MOTION AT\nFRONT DOOR", (0.9, -0.6, 2.7), col=RED, w=1.7, h=0.7, ts=0.22); appear_at(bl, dg); sparks(dg, dg + 10, (0.6, -0.6, 1.9), n=8, color=YEL, spread=0.7, size=0.06); expr(D, dg + 4, eyes="wide")
        caps3("CRACKS A BEER", "ALL THE\nWAY BACK", "DING.", (GOLD, WHITE, YEL), cuts=(0.38, 0.76))
        cam_key(c, 1, (0.4, -4.6, 2.4), (0.1, 0.4, 1.6), lens=28); cam_key(c, N, (0.2, -5.4, 2.6), (0.1, 0.4, 1.5), lens=28)

    h.finalize_caps()
    bpy.context.scene.frame_set(1)
    return N


if __name__ == "__main__":
    k = int(sys.argv[1]); N = int(sys.argv[2]); out = sys.argv[3]
    build(SHOTS[k][1], N)
    from kit import render_frames
    render_frames(out, N)
# composed with cap_y=1300
