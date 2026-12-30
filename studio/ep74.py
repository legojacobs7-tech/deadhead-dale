"""Episode 74: Slide the Tandems (random pick 2026-12-28-A)."""
import sys, random, math
sys.path.insert(0, "/home/claude/deadhead-dale/studio")

S = [l for l in '''Dale's at the big truck stop in Walcott, Iowa, and he's got to slide his goddamn tandems.
He yanks the release handle, and the pins don't move, because they're asleep in there like two little old men.
One of them opens an eye and says, it's nine degrees, Dale, go fuck yourself.
He whacks them with a hammer, and they put on tiny earmuffs, the lazy little bastards.
Then the drivers start showing up, because nothing on God's earth draws truckers like a stuck tandem pin.
First a guy from Tennessee who says spray some WD-40 on it, then just stands there eating a corn dog, the useless prick.
Then a lady driver says bounce the trailer, a bald guy says that's bullshit, rock it, and they scream at each other for an hour.
By noon there are two hundred truckers in folding chairs, and some asshole is selling programs.
Meanwhile the pins sneak out the back of the trailer in tiny bathrobes and get a couples massage on Dale's goddamn fuel card.
Dale finds them in the truck stop chapel, getting married, and the dentist from upstairs is doing the ceremony.
He stands up and objects, and the whole chapel turns around and calls him a heartless piece of shit.
So he walks them both back to the trailer, crying a little, like a goddamn father of the bride.
They climb back in holding hands, and the tandems slide forty-one holes in one smooth, beautiful motion.
Two hundred truckers stand up and cheer, and the corn-dog guy says, told you, WD-40, the know-it-all dick.
Dale pulls back onto the scale for the honeymoon weigh-in.
The ticket says he's eight hundred goddamn pounds over on his drives, and from deep in the trailer, somebody snores.'''.split("\n")]

SHOTS = list(enumerate(['truckstop', 'handle', 'eye', 'hammer', 'drivers', 'tennessee', 'argue', 'crowd',
                        'massage', 'chapel', 'objects', 'walkback', 'slide', 'cheer', 'scale', 'ticket']))

SFX = {"truckstop": [(0.1, "truckstart", 0.4), (0.6, "highwaywind", 0.3)],
       "handle": [(0.12, "pinhandle", 0.9), (0.6, "snore", 0.5)],
       "eye": [(0.2, "squeak", 0.4), (0.85, "rimshot", 0.35)],
       "hammer": [(0.05, "hammerclang", 0.9), (0.7, "squeak", 0.3)],
       "drivers": [(0.1, "steps", 0.5), (0.5, "crowd", 0.35)],
       "tennessee": [(0.6, "chomp", 0.6)],
       "argue": [(0.35, "truckerargue", 0.9)],
       "crowd": [(0.1, "chairfold", 0.5), (0.5, "crowd", 0.4)],
       "massage": [(0.3, "slowsax", 0.45), (0.8, "kiss", 0.4)],
       "chapel": [(0.1, "organ", 0.6)],
       "objects": [(0.35, "chapelgasp", 0.9)],
       "walkback": [(0.1, "steps", 0.3), (0.3, "tinysobs", 0.6)],
       "slide": [(0.45, "trailerroll", 0.8), (0.85, "tada", 0.4)],
       "cheer": [(0.05, "applause", 0.7), (0.8, "laugh", 0.3)],
       "scale": [(0.15, "canroll", 0.6), (0.6, "horn", 0.4)],
       "ticket": [(0.05, "scaleticket", 0.8), (0.7, "snore", 0.6), (0.92, "trombone", 0.3)]}

INK = (0.08, 0.08, 0.1); RED = (0.85, 0.1, 0.08); YEL = (0.98, 0.82, 0.15); ORNG = (0.95, 0.5, 0.1)
SNOW = (0.92, 0.94, 0.98); SKY = (0.62, 0.72, 0.86); ASPH = (0.28, 0.28, 0.3); STEEL = (0.62, 0.64, 0.68)
FRAME = (0.18, 0.18, 0.2); ROBE = (0.98, 0.98, 0.98); PINK = (0.95, 0.6, 0.7); CORN = (0.85, 0.6, 0.25)
WOOD = (0.5, 0.33, 0.2); STAIN = (0.55, 0.75, 0.95); CHAIRB = (0.2, 0.35, 0.6); MUFF = (0.9, 0.15, 0.2)


def build(name, N):
    import bpy
    from kit import (reset, person, cam_key, arms, walk, expr, talk, face, hide_from, K, box, ball, cyl, cone, plane, text, empty,
                     R, WHITE, BLACK, SKIN, BROWN, MOUTH, sign, confetti, shake, semi, trucker, cry)
    from common import tools
    h = tools(N); f = h.f; appear_at = h.appear_at; caps3 = h.caps3; mouth_go = h.mouth_go
    hop = h.hop; puff = h.puff; sparks = h.sparks; bubble = h.bubble; c = None

    def dale(loc, rot=0, s=1.0):
        D = person("dale"); D["root"].location = loc; D["root"].scale = (s,) * 3; face(D, rot); return D

    def winter(exp=0.62):
        reset(SKY); bpy.context.scene.view_settings.exposure = exp
        plane((300, 300), SNOW); plane((60, 80), ASPH, (0, 10, 0.01))
        for y in range(-20, 40, 6): box((0.2, 3, 0.01), YEL, (5, y, 0.02))

    def truckstop_bldg(loc=(0, 30, 0)):
        g = empty("ts", None, loc)
        box((30, 10, 6), (0.85, 0.8, 0.7), (0, 0, 3), g); box((31, 11, 0.6), RED, (0, 0, 6.2), g)
        text("TRUCK STOP", 2.0, WHITE, (0, -5.6, 6.2), g, extrude=0.08)
        for x in (-10, -4, 4, 10): box((3, 0.1, 2.2), (0.45, 0.65, 0.85), (x, -5.05, 2.4), g)
        cyl(0.3, 14, STEEL, (17, 2, 7)); sign("FUEL\nFOOD\nCHAPEL", (17, 2, 15), size=(5, 0.3, 4), color=RED, tcol=WHITE, tsize=0.9)
        return g

    def pin(nm, loc, s=1.0, robe=None, nightcap=True, parent=None, rot=0):
        g = empty(nm, parent, loc); g.scale = (s,) * 3; g.rotation_euler = (0, 0, R(rot))
        body = robe if robe else STEEL
        cyl(0.24, 0.85, body, (0, 0, 0.42), g, verts=12)
        if robe: box((0.08, 0.05, 0.5), (0.85, 0.85, 0.85), (0, -0.24, 0.45), g)
        hd = ball((0.5, 0.48, 0.48), STEEL, (0, 0, 1.05), g)
        op = []; cl = []
        for x in (-0.11, 0.11):
            op.append(box((0.1, 0.04, 0.12), WHITE, (x, -0.23, 1.1), g)); op.append(box((0.05, 0.05, 0.07), BLACK, (x, -0.25, 1.09), g))
            cl.append(box((0.12, 0.04, 0.03), BLACK, (x, -0.24, 1.08), g))
        for o in op: o["_s"] = tuple(o.scale)
        for o in cl: o["_s"] = tuple(o.scale)
        box((0.3, 0.06, 0.07), WHITE, (0, -0.25, 0.96), g)  # old-man mustache
        m = box((0.14, 0.04, 0.03), MOUTH, (0, -0.25, 0.9), g); m["_s"] = (0.14, 0.04, 0.03)
        for x in (-1, 1): cyl(0.05, 0.5, body, (x * 0.28, 0, 0.55), g, rot=(0, R(x * 20), 0), verts=6)
        cap_ = None
        if nightcap:
            cap_ = cone(0.26, 0.02, 0.5, (0.35, 0.45, 0.85), (0.08, 0.05, 1.38), g, rot=(0, R(25), 0), verts=10)
            ball((0.1, 0.1, 0.1), WHITE, (0.22, 0.05, 1.6), g)
        return dict(g=g, op=op, cl=cl, m=m)

    def eyes(P, fr, opened):
        for o in P["op"]: K(o, "scale", fr, o["_s"] if opened else (0, 0, 0), "CONSTANT")
        for o in P["cl"]: K(o, "scale", fr, (0, 0, 0) if opened else o["_s"], "CONSTANT")

    def earmuffs(P, fr):
        mf = empty("muff", P["g"], (0, 0, 1.05))
        for x in (-1, 1): ball((0.14, 0.16, 0.16), MUFF, (x * 0.27, 0, 0), mf)
        box((0.56, 0.05, 0.05), BLACK, (0, 0, 0.27), mf)
        appear_at(mf, fr)

    def tandem_rig(pins_y=0.0, sleeping=True):
        """Close-up of the trailer rear underside: slider rail with holes, two sleeping pins in it, handle."""
        g = empty("rig", None, (0, 0, 0))
        box((6, 3, 0.4), WHITE, (0, 0.5, 3.3), g)                        # trailer floor edge
        box((6, 0.25, 0.5), FRAME, (0, -0.9, 2.6), g)                    # slider rail
        for k in range(14): box((0.16, 0.05, 0.16), BLACK, (-2.8 + k * 0.43, -1.04, 2.6), g)
        for x in (-1.6, 1.6): cyl(0.9, 0.5, BLACK, (x, 0.3, 0.9), g, rot=(R(90), 0, 0), verts=14); cyl(0.4, 0.52, STEEL, (x, 0.3, 0.9), g, rot=(R(90), 0, 0))
        box((1.6, 0.6, 0.9), (0.3, 0.3, 0.33), (0, -1.0, 1.75), g)       # pin house
        hnd = empty("handle", g, (1.3, -1.25, 1.75)); box((1.2, 0.08, 0.08), RED, (0.5, 0, 0), hnd); box((0.08, 0.08, 0.35), RED, (1.1, 0, -0.15), hnd)
        P1 = pin("pinA", (-0.35, -1.35, 1.35), 0.55, rot=0); P2 = pin("pinB", (0.35, -1.35, 1.35), 0.55, rot=0)
        if sleeping:
            eyes(P1, 1, False); eyes(P2, 1, False)
        return g, hnd, P1, P2

    def crowd(n, x0, y0, cols=8, dx=1.4, dy=1.6, seated=True, seed=0, rot=180, cheer_at=None):
        ps = []
        for k in range(n):
            P = trucker(f"tr{seed}_{k}", seed=seed * 50 + k)
            x = x0 + (k % cols) * dx + (0.7 if (k // cols) % 2 else 0); y = y0 + (k // cols) * dy
            P["root"].location = (x, y, 0); face(P, rot)
            if seated:
                ch = empty("chair", None, (x, y, 0)); box((0.8, 0.8, 0.06), CHAIRB, (0, 0, 0.5), ch); box((0.8, 0.06, 0.8), CHAIRB, (0, -0.4 if rot == 180 else 0.4, 0.9), ch)
                K(P["hips"], "location", 1, (0, 0, 0.62))
            if cheer_at is not None:
                if seated: K(P["hips"], "location", cheer_at + k % 5, (0, 0, 0.92))
                arms(P, cheer_at + k % 5, l=(170, 10), r=(170, 10))
            ps.append(P)
        return ps

    def chapel_set():
        reset((0.85, 0.8, 0.7)); bpy.context.scene.view_settings.exposure = 0.62
        plane((40, 40), (0.55, 0.15, 0.15))
        box((20, 0.4, 10), (0.9, 0.86, 0.78), (0, 8, 5))
        for x in (-5, 0, 5): box((2.2, 0.1, 4.5), [STAIN, (0.95, 0.75, 0.3), (0.7, 0.4, 0.8)][(x // 5) % 3], (x, 7.75, 5.5))
        box((4, 1.2, 1.4), WOOD, (0, 5.5, 0.7))
        cyl(0.05, 0.9, YEL, (0, 5.5, 1.85), verts=6); box((0.6, 0.05, 0.05), YEL, (0, 5.5, 2.1))
        for y in (-1, -3, -5):
            for x in (-3.2, 3.2): box((4.5, 0.8, 0.9), WOOD, (x, y, 0.45)); box((4.5, 0.15, 1.6), WOOD, (x, y + 0.45, 0.8))
        sign("TRUCK STOP CHAPEL", (0, 7.7, 8.6), size=(8, 0.1, 1), color=WOOD, tcol=WHITE, tsize=0.6)

    def dentist(loc, rot=0):
        P = person("dentist", shirt=WHITE, pants=(0.4, 0.6, 0.75), hat=None, belly=False, mustache=False, hair=(0.3, 0.2, 0.1))
        tb = empty("tbrush", P["hands"][1], (0, -0.1, 0)); box((0.08, 0.08, 1.2), (0.2, 0.7, 0.9), (0, 0, 0.3), tb); box((0.14, 0.2, 0.2), WHITE, (0, 0, 0.95), tb)
        box((0.25, 0.05, 0.2), (0.4, 0.6, 0.75), (0.2, -0.31, 0.55), P["torso"])
        P["root"].location = loc; face(P, rot); return P

    # ------------------------------------------------------------ shots
    if name == "truckstop":
        winter(); truckstop_bldg()
        for k, x in enumerate((-14, -8, 8, 14)): semi((x, 14, 0), 0, label="", cab=[(0.2, 0.4, 0.8), (0.3, 0.6, 0.3), WHITE, ORNG][k])
        t = semi((0, -2, 0), 0, label="DALE FREIGHT")
        D = dale((2.4, 10.5, 0), 180); arms(D, 1, l=(10, 10), r=(10, 10))
        sparks(1, N, (0, 4, 10), n=40, color=WHITE, spread=14, size=0.12)
        caps3("WALCOTT,\nIOWA", "THE BIG\nTRUCK STOP", "SLIDE HIS GODDAMN\nTANDEMS", (WHITE, YEL, RED), cuts=(0.25, 0.55))
        cam_key(c, 1, (16, -18, 9), (0, 8, 3), lens=24); cam_key(c, N, (10, -2, 4), (1.5, 11, 2), lens=26)

    elif name == "handle":
        winter(); g, hnd, P1, P2 = tandem_rig()
        D = dale((3.4, -2.6, 0), 30); arms(D, 1, r=(70, 20))
        for fr, ang in ((f(0.08), 0), (f(0.15), -35), (f(0.22), 0), (f(0.3), -35), (f(0.37), 0)):
            K(hnd, "rotation_euler", fr, (0, R(ang), 0)); arms(D, fr, r=(70 if ang == 0 else 40, 20))
        zz = text("zzz", 0.3, WHITE, (0, -1.6, 2.4), extrude=0.02); appear_at(zz, f(0.5))
        hop(P1["g"], f(0.5), N, h=0.03, rate=12); hop(P2["g"], f(0.5), N, h=0.03, rate=12, phase=6)
        caps3("YANKS THE\nRELEASE HANDLE", "THE PINS\nDON'T MOVE", "ASLEEP LIKE TWO\nLITTLE OLD MEN", (WHITE, RED, YEL), cuts=(0.25, 0.45))
        cam_key(c, 1, (3.5, -7.5, 2.8), (1.2, -1, 1.9), lens=28)
        cam_key(c, f(0.45), (3.0, -6.0, 2.4), (0.8, -1, 1.9), lens=30); cam_key(c, f(0.46), (0.5, -3.6, 2.0), (0, -1.3, 1.9), lens=32)
        cam_key(c, N, (0.4, -3.2, 2.0), (0, -1.3, 1.9), lens=34)

    elif name == "eye":
        winter(); g, hnd, P1, P2 = tandem_rig()
        for o in P1["op"][:2]: K(o, "scale", f(0.18), (0, 0, 0), "CONSTANT")
        K(P1["op"][2], "scale", 1, (0, 0, 0), "CONSTANT"); K(P1["op"][3], "scale", 1, (0, 0, 0), "CONSTANT")
        K(P1["op"][2], "scale", f(0.18), P1["op"][2]["_s"], "CONSTANT"); K(P1["op"][3], "scale", f(0.18), P1["op"][3]["_s"], "CONSTANT")
        K(P1["cl"][1], "scale", f(0.18), (0, 0, 0), "CONSTANT")
        mouth_go(P1["m"], f(0.25), f(0.9), rate=4, amt=3)
        th = text("9°", 0.35, (0.4, 0.7, 1.0), (-0.95, -1.5, 2.55), extrude=0.02); appear_at(th, f(0.2))
        caps3("ONE OPENS\nAN EYE", "IT'S NINE\nDEGREES, DALE", "GO FUCK\nYOURSELF", (WHITE, (0.5, 0.8, 1.0), RED), cuts=(0.25, 0.55))
        cam_key(c, 1, (0.0, -3.9, 2.05), (-0.1, -1.3, 2.1), lens=34); cam_key(c, N, (0.0, -3.6, 2.1), (-0.05, -1.3, 2.15), lens=34)

    elif name == "hammer":
        winter(); g, hnd, P1, P2 = tandem_rig()
        D = dale((1.8, -2.8, 0), 20)
        hm = empty("hammer", D["hands"][1], (0, -0.1, 0)); box((0.07, 0.07, 0.7), WOOD, (0, 0, 0.2), hm); box((0.35, 0.15, 0.15), STEEL, (0, 0, 0.55), hm)
        for j, fr in enumerate(range(1, f(0.4), 6)): arms(D, fr, r=(140 if j % 2 == 0 else 60, 10))
        for j, fr in enumerate(range(1, f(0.4), 6)):
            if j % 2: sparks(fr, fr + 4, (0, -1.4, 1.8), n=6, color=YEL, spread=0.6, size=0.06)
        earmuffs(P1, f(0.5)); earmuffs(P2, f(0.56))
        caps3("WHACKS THEM\nWITH A HAMMER", "TINY EARMUFFS", "LAZY LITTLE\nBASTARDS", (WHITE, MUFF, YEL), cuts=(0.4, 0.68))
        cam_key(c, 1, (2.2, -6.0, 2.6), (0.6, -1.3, 1.8), lens=28); cam_key(c, f(0.45), (2.0, -5.5, 2.4), (0.6, -1.3, 1.8), lens=28)
        cam_key(c, f(0.46), (0.1, -3.3, 2.0), (0, -1.3, 1.95), lens=34); cam_key(c, N, (0.1, -3.0, 2.0), (0, -1.3, 1.95), lens=36)

    elif name == "drivers":
        winter(); truckstop_bldg((0, 34, 0))
        t = semi((-3, 0, 0), 0, label="DALE FREIGHT")
        D = dale((-1.4, 12, 0), 90)
        for k in range(10):
            P = trucker(f"dr{k}", seed=k + 3); a = -1.2 + k * 0.27
            st = (math.sin(a) * 26, 12 + math.cos(a) * 22, 0); en = (math.sin(a) * 4.5 + 1.5, 12 + math.cos(a) * 3, 0)
            walk(P, 1 + k * 3, N, st, en, step=8)
        caps3("THEN THE DRIVERS\nSTART SHOWING UP", "NOTHING ON\nGOD'S EARTH", "DRAWS TRUCKERS LIKE\nA STUCK TANDEM PIN", (WHITE, YEL, ORNG), cuts=(0.3, 0.55))
        cam_key(c, 1, (12, -4, 9), (0, 14, 1.5), lens=22); cam_key(c, N, (9, 2, 6), (0, 13, 1.5), lens=24)

    elif name == "tennessee":
        winter(); g, hnd, P1, P2 = tandem_rig()
        T = trucker("tenn", seed=7); T["root"].location = (-1.6, -2.9, 0); face(T, -20)
        tn = sign("TENNESSEE", (0, -0.32, 0.4), size=(0.8, 0.05, 0.2), color=ORNG, tcol=WHITE, tsize=0.13, parent=T["torso"])
        talk(T, f(0.02), f(0.4))
        b = bubble("SPRAY SOME\nWD-40 ON IT", (-2.4, -3.2, 3.0), col=INK, w=1.4, h=0.55, ts=0.15); appear_at(b, f(0.05)); hide_from(b, f(0.45))
        cd = empty("corndog", T["hands"][1], (0, -0.15, 0.1)); cyl(0.02, 0.5, (0.85, 0.75, 0.55), (0, 0, 0), cd, verts=6); cyl(0.09, 0.35, CORN, (0, 0, 0.35), cd, verts=10)
        appear_at(cd, f(0.48))
        for j, fr in enumerate(range(f(0.48), N, 8)): arms(T, fr, r=(150 if j % 2 == 0 else 110, 10))
        caps3("A GUY FROM\nTENNESSEE", "SPRAY SOME\nWD-40 ON IT", "THE USELESS\nPRICK", (WHITE, YEL, CORN), cuts=(0.2, 0.5))
        cam_key(c, 1, (-0.4, -7.5, 2.6), (-1.2, -1.5, 2.0), lens=28); cam_key(c, N, (-0.8, -6.2, 2.4), (-1.5, -2.2, 2.1), lens=30)

    elif name == "argue":
        winter(); g, hnd, P1, P2 = tandem_rig()
        L = person("lady", shirt=(0.6, 0.2, 0.5), hat=None, belly=False, mustache=False, hair=(0.75, 0.55, 0.2)); L["root"].location = (-1.6, -3.2, 0); face(L, -70)
        for x in (-1, 1): box((0.1, 0.1, 0.7), (0.75, 0.55, 0.2), (x * 0.38, 0.1, 0.4), L["neck"])
        B = person("bald", shirt=(0.3, 0.45, 0.3), hat=None, belly=True, mustache=True, hair=None); B["root"].location = (1.0, -3.2, 0); face(B, 70)
        b1 = bubble("BOUNCE THE\nTRAILER", (-1.9, -3.4, 3.0), col=INK, w=1.3, h=0.5, ts=0.15); appear_at(b1, f(0.02)); hide_from(b1, f(0.3))
        b2 = bubble("THAT'S BULLSHIT.\nROCK IT.", (1.2, -3.4, 3.0), col=RED, w=1.5, h=0.5, ts=0.15); appear_at(b2, f(0.18)); hide_from(b2, f(0.45))
        talk(L, f(0.02), f(0.25)); talk(B, f(0.18), f(0.4))
        for P in (L, B):
            expr(P, f(0.45), eyes="wide", mouth="huge")
            for j, fr in enumerate(range(f(0.45), N, 5)): arms(P, fr, l=(80 if j % 2 else 120, 20), r=(120 if j % 2 else 80, 20))
        clk = text("1 HOUR LATER", 0.3, WHITE, (-0.3, -3.5, 3.4), extrude=0.02); appear_at(clk, f(0.75))
        caps3("BOUNCE THE\nTRAILER", "THAT'S BULLSHIT,\nROCK IT", "SCREAM FOR\nAN HOUR", (PINK, RED, YEL), cuts=(0.22, 0.45))
        cam_key(c, 1, (-0.3, -9.0, 2.4), (-0.3, -2.5, 1.8), lens=28); cam_key(c, N, (-0.3, -7.6, 2.2), (-0.3, -3, 1.9), lens=30)

    elif name == "crowd":
        winter(); g, hnd, P1, P2 = tandem_rig()
        ps = crowd(32, -6.5, -13, cols=8, dx=1.7, dy=1.8, seated=True, seed=1, rot=180)
        V = trucker("vendor", seed=99); walk(V, 1, N, (7, -9, 0), (-6, -9, 0), step=8)
        tray = empty("tray", V["torso"], (0, -0.5, 0.3)); box((1.0, 0.6, 0.06), WOOD, (0, 0, 0), tray)
        for k in range(4): box((0.2, 0.3, 0.03), [YEL, RED, WHITE, ORNG][k], (-0.35 + k * 0.23, 0, 0.05), tray)
        pg = sign("PROGRAMS\n$5", (0, -0.4, 1.2), size=(0.9, 0.05, 0.5), color=YEL, tcol=INK, tsize=0.15, parent=V["torso"])
        nn = text("NOON", 0.6, WHITE, (4, -4, 5), extrude=0.03); appear_at(nn, f(0.05))
        caps3("BY NOON", "200 TRUCKERS IN\nFOLDING CHAIRS", "SOME ASSHOLE IS\nSELLING PROGRAMS", (WHITE, YEL, ORNG), cuts=(0.15, 0.5))
        cam_key(c, 1, (9, 3, 6.5), (0, -8, 1.2), lens=22); cam_key(c, N, (7, 1, 5.5), (0, -9, 1.3), lens=24)

    elif name == "massage":
        reset((0.9, 0.82, 0.8)); bpy.context.scene.view_settings.exposure = 0.62
        plane((40, 40), (0.75, 0.68, 0.6)); box((20, 0.3, 8), (0.95, 0.88, 0.85), (0, 5, 4))
        sign("TRUCK STOP SPA", (0, 4.8, 3.4), size=(5, 0.1, 0.9), color=PINK, tcol=WHITE, tsize=0.5)
        for k, x in enumerate((-1.2, 1.2)):
            box((1.6, 3.2, 0.15), WHITE, (x, 0, 0.9)); cyl(0.08, 0.8, STEEL, (x, 0, 0.45), verts=6)
            P = pin(f"pm{k}", (x, 0.4, 1.0), 0.8, robe=ROBE, nightcap=False); P["g"].rotation_euler = (R(-90), 0, 0); P["g"].location = (x, -0.9, 1.25)
            eyes(P, 1, False)
            M = person(f"mass{k}", shirt=(0.3, 0.6, 0.55), hat=None, belly=False, mustache=k == 1, hair=BROWN); M["root"].location = (x + (1.3 if k else -1.3), 0, 0); face(M, 90 if k == 0 else -90)
            for j, fr in enumerate(range(1, N, 7)): arms(M, fr, l=(80 if j % 2 else 60, 0), r=(60 if j % 2 else 80, 0))
        for k in range(5): cyl(0.08, 0.3, (0.95, 0.9, 0.7), (-3 + k * 0.4, 3, 1.2), verts=8)
        cd = empty("card", None, (0, -2.2, 2.0)); box((1.6, 0.05, 1.0), (0.2, 0.3, 0.6), (0, 0, 0), cd)
        text("DALE'S\nFUEL CARD", 0.2, WHITE, (0, -0.04, 0.05), cd, extrude=0.01); box((0.3, 0.06, 0.2), YEL, (-0.5, -0.03, -0.25), cd)
        appear_at(cd, f(0.6))
        caps3("PINS SNEAK OUT\nIN TINY BATHROBES", "A COUPLES\nMASSAGE", "ON DALE'S GODDAMN\nFUEL CARD", (WHITE, PINK, YEL), cuts=(0.3, 0.6))
        cam_key(c, 1, (0, -5.0, 2.6), (0, -0.4, 1.4), lens=28); cam_key(c, N, (0, -4.4, 2.5), (0, -0.8, 1.5), lens=30)

    elif name == "chapel":
        chapel_set()
        P1 = pin("bride", (-0.6, 3.8, 0), 0.9, robe=WHITE, nightcap=False, rot=0); P2 = pin("groom", (0.6, 3.8, 0), 0.9, robe=BLACK, nightcap=False, rot=0)
        vl = cone(0.35, 0.1, 0.9, WHITE, (-0.6, 3.9, 1.1), verts=10)
        for P in (P1, P2): P["g"].rotation_euler = (0, 0, R(180))
        Dn = dentist((0, 6.2, 0), 180)
        mouth_go(Dn["mouths"]["flat"][0], f(0.6), N, rate=5)
        D = dale((3.2, -4.6, 0), 180)
        caps3("THE TRUCK STOP\nCHAPEL", "GETTING\nMARRIED", "THE DENTIST FROM\nUPSTAIRS", (WHITE, PINK, STAIN), cuts=(0.25, 0.55))
        cam_key(c, 1, (-2.5, -8, 4), (0, 3, 1.5), lens=24); cam_key(c, f(0.55), (1.6, -1.0, 2.2), (0, 4.5, 1.6), lens=28)
        cam_key(c, N, (1.2, 0.0, 2.2), (0, 5.2, 1.8), lens=30)

    elif name == "objects":
        chapel_set()
        P1 = pin("bride", (-0.6, 3.8, 0), 0.9, robe=WHITE, nightcap=False); P2 = pin("groom", (0.6, 3.8, 0), 0.9, robe=BLACK, nightcap=False)
        Dn = dentist((0, 6.2, 0), 180)
        D = dale((3.2, -4.6, 0), 180); K(D["hips"], "location", 1, (0, 0, 0.62)); K(D["hips"], "location", f(0.05), (0, 0, 0.62)); K(D["hips"], "location", f(0.12), (0, 0, 0.92))
        arms(D, f(0.12), r=(170, -10)); talk(D, f(0.12), f(0.3))
        ob = bubble("I OBJECT.", (2.3, -4.8, 3.2), col=INK, w=1.4, h=0.5, ts=0.2); appear_at(ob, f(0.12)); hide_from(ob, f(0.32))
        gs = []
        for k in range(8):
            G = trucker(f"g{k}", seed=k + 20); x = [-4.5, -3.2, -1.9, 1.9, 4.5, -4.5, -1.9, 1.9][k]; y = [-1, -1, -1, -1, -1, -3, -3, -3][k]
            G["root"].location = (x, y - 0.1, 0); K(G["hips"], "location", 1, (0, 0, 0.62)); face(G, 180)
            face(G, 180, f(0.32)); face(G, 0, f(0.36) + k); expr(G, f(0.4), eyes="wide", mouth="open"); gs.append(G)
        for P in (P1, P2): P["g"].rotation_euler = (0, 0, R(180)); K(P["g"], "rotation_euler", f(0.32), (0, 0, R(180))); K(P["g"], "rotation_euler", f(0.38), (0, 0, 0))
        hb = bubble("HEARTLESS\nPIECE OF SHIT", (0, 1.5, 3.6), col=RED, w=2.4, h=0.8, ts=0.28); appear_at(hb, f(0.55))
        caps3("HE STANDS UP\nAND OBJECTS", "THE WHOLE CHAPEL\nTURNS AROUND", "HEARTLESS\nPIECE OF SHIT", (WHITE, YEL, RED), cuts=(0.3, 0.55))
        cam_key(c, 1, (1.5, -9.5, 2.4), (2.0, -4.6, 2.0), lens=30); cam_key(c, f(0.32), (1.5, -9.0, 2.4), (2.0, -4.6, 2.0), lens=30, kind="CONSTANT")
        cam_key(c, f(0.32) + 1, (3.6, -9.5, 3.6), (0, 1, 1.4), lens=24); cam_key(c, N, (3.2, -8.5, 3.4), (0, 1, 1.4), lens=24)

    elif name == "walkback":
        winter(); truckstop_bldg((0, 30, 0))
        t = semi((-4, -10, 0), 0, label="DALE FREIGHT")
        D = person("dale", tears=True); face(D, 180); walk(D, 1, N, (0, 14, 0), (0, 2, 0), step=8); cry(D, f(0.2), N)
        P1 = pin("bride", (0, 0, 0), 0.8, robe=WHITE, nightcap=False); P2 = pin("groom", (0, 0, 0), 0.8, robe=BLACK, nightcap=False)
        for k, P in enumerate((P1, P2)):
            P["g"].rotation_euler = (0, 0, R(180))
            K(P["g"], "location", 1, (-0.9 + k * 1.8, 14, 0), "LINEAR"); K(P["g"], "location", N, (-0.9 + k * 1.8, 2, 0), "LINEAR")
            hop(P["g"], 1, N, h=0.1, rate=8, phase=k * 4)
        vl = cone(0.3, 0.1, 0.8, WHITE, (0, 0, 0)); vl.parent = P1["g"]; vl.location = (0, 0, 1.15)
        caps3("WALKS THEM BACK\nTO THE TRAILER", "CRYING\nA LITTLE", "GODDAMN FATHER\nOF THE BRIDE", (WHITE, (0.5, 0.8, 1.0), PINK), cuts=(0.3, 0.55))
        cam_key(c, 1, (0, -6, 2.8), (0, 10, 1.6), lens=30); cam_key(c, N, (0, -5, 2.6), (0, 2, 1.6), lens=30)

    elif name == "slide":
        winter()
        t = semi((0, 0, 0), 90, label="DALE FREIGHT")   # side view, trailer toward -x
        tdm = empty("tandem", None, (-12.0, 0, 0))
        for x in (-0.65, 0.65):
            for y in (-1.15, 1.15): cyl(0.55, 0.45, BLACK, (x, y, 0.55), tdm, rot=(0, R(90), 0), verts=12)
        box((2.6, 2.4, 0.3), FRAME, (0, 0, 1.25), tdm)
        for o in list(bpy.data.objects):   # hide the semi's own trailer wheels; the sliding tandem replaces them
            if o.parent is not None and o.parent.name.startswith("trailer") and o.type == "MESH" and min(abs(o.location.y - 4.5), abs(o.location.y - 5.8)) < 0.01:
                o.hide_render = True
        K(tdm, "location", 1, (-13.2, 0, 0)); K(tdm, "location", f(0.4), (-13.2, 0, 0)); K(tdm, "location", f(0.75), (-6.2, 0, 0))
        P1 = pin("bride", (-11.5, -2.4, 0), 0.8, robe=WHITE, nightcap=False); P2 = pin("groom", (-10.9, -2.4, 0), 0.8, robe=BLACK, nightcap=False)
        for P in (P1, P2):
            K(P["g"], "location", f(0.32), (P["g"].location[0], -2.4, 0)); K(P["g"], "location", f(0.4), (P["g"].location[0], -0.5, 1.2)); hide_from(P["g"], f(0.41))
        hd = box((0.15, 0.1, 0.15), SKIN, (-11.2, -2.4, 0.55)); hide_from(hd, f(0.4))
        ct = text("41 HOLES", 0.7, YEL, (-9, -2, 4.0), extrude=0.04); appear_at(ct, f(0.75))
        sparks(f(0.75), N, (-6.2, -1.5, 3), n=24, color=YEL, spread=2, size=0.1)
        caps3("CLIMB BACK IN\nHOLDING HANDS", "FORTY-ONE\nHOLES", "ONE SMOOTH,\nBEAUTIFUL MOTION", (WHITE, YEL, PINK), cuts=(0.4, 0.75))
        cam_key(c, 1, (-11, -7.5, 2.2), (-11.5, 0, 1.4), lens=28); cam_key(c, f(0.4), (-10.5, -8, 2.4), (-11, 0, 1.6), lens=28); cam_key(c, N, (-8, -11, 3.0), (-8.5, 0, 1.8), lens=26)

    elif name == "cheer":
        winter(); g, hnd, P1, P2 = tandem_rig(sleeping=False)
        ps = crowd(32, -6.5, -13, cols=8, dx=1.7, dy=1.8, seated=True, seed=1, rot=180, cheer_at=f(0.02))
        T = trucker("tenn", seed=7); T["root"].location = (2.5, -5.0, 0); face(T, 160)
        cd = empty("corndog", T["hands"][1], (0, -0.15, 0.1)); cyl(0.02, 0.5, (0.85, 0.75, 0.55), (0, 0, 0), cd, verts=6); cyl(0.09, 0.35, CORN, (0, 0, 0.35), cd, verts=10)
        arms(T, 1, r=(100, 10)); talk(T, f(0.45), f(0.85))
        b = bubble("TOLD YOU.\nWD-40.", (1.3, -4.8, 3.05), col=INK, w=1.0, h=0.45, ts=0.14, rot=180); appear_at(b, f(0.45))
        confetti(1, f(0.4), (0, -8, 6), n=40, h=4)
        caps3("200 TRUCKERS\nSTAND UP AND CHEER", "TOLD YOU,\nWD-40", "THE KNOW-IT-ALL\nDICK", (WHITE, YEL, CORN), cuts=(0.4, 0.68))
        cam_key(c, 1, (9, 3, 6.5), (0, -8, 1.4), lens=22); cam_key(c, f(0.42), (8, 2, 6), (0, -8, 1.4), lens=22, kind="CONSTANT")
        cam_key(c, f(0.42) + 1, (1.2, -0.6, 2.7), (2.0, -5.0, 2.4), lens=30); cam_key(c, N, (1.3, -1.0, 2.7), (2.0, -5.0, 2.45), lens=31)

    elif name == "scale":
        winter()
        box((4, 26, 0.25), (0.55, 0.55, 0.58), (0, 6, 0.12))
        for y in (-3, 6, 15): box((4.2, 0.15, 0.27), YEL, (0, y, 0.13))
        sign("CERTIFIED SCALE", (5, 0, 4), size=(4, 0.2, 1), color=(0.1, 0.5, 0.25), tcol=WHITE, tsize=0.4); cyl(0.12, 3.5, STEEL, (5, 0, 1.75))
        t = semi((0, 0, 0), 0, label="DALE FREIGHT")
        K(t, "location", 1, (0, -20, 0), "LINEAR"); K(t, "location", f(0.6), (0, -3, 0)); K(t, "location", N, (0, -2.5, 0))
        jm = sign("JUST\nMARRIED", (0, 14.2, 2.4), size=(2.2, 0.1, 1.0), color=WHITE, tcol=PINK, tsize=0.35, parent=t, rot=(0, 0, R(180)))
        for k in range(5):
            cn = cyl(0.18, 0.4, STEEL, (-1 + k * 0.5, 16.5 + (k % 2) * 0.6, 0.2), t, rot=(R(90), 0, 0), verts=8)
            box((0.02, 2.2, 0.02), WHITE, (-1 + k * 0.5, 15.3, 0.4), t)
        caps3("BACK ONTO\nTHE SCALE", "THE HONEYMOON", "WEIGH-IN", (WHITE, PINK, YEL), cuts=(0.35, 0.65))
        cam_key(c, 1, (9, 22, 6), (0, 4, 1.8), lens=24); cam_key(c, N, (7, 20, 5), (0, 6, 1.8), lens=26)

    elif name == "ticket":
        reset((0.75, 0.82, 0.9)); bpy.context.scene.view_settings.exposure = 0.62
        cab = empty("cab", None, (0, 0, 0)); box((5, 4, 0.2), (0.3, 0.3, 0.32), (0, 0, 0), cab); box((5, 0.2, 3), (0.5, 0.1, 0.08), (0, 1.8, 1.5), cab)
        box((3.5, 0.1, 1.6), SNOW, (0, 1.7, 2.2), cab)
        D = dale((0, 0, 0.2), 0); arms(D, 1, l=(80, -15), r=(80, 15))
        tk = empty("tk", None, (0.5, -0.9, 1.9)); box((0.9, 0.03, 1.3), WHITE, (0, 0, 0), tk)
        text("SCALE TICKET\n\nDRIVES:\n800 LBS OVER", 0.11, INK, (0, -0.03, 0.1), tk, extrude=0.005)
        box((0.8, 0.03, 0.05), RED, (0, -0.02, -0.42), tk)
        K(tk, "location", 1, (0.5, -0.9, 1.0)); K(tk, "location", f(0.15), (0.5, -0.9, 1.75))
        expr(D, f(0.35), eyes="wide")
        zz = text("zzz", 0.3, WHITE, (1.4, 0.6, 3.0), extrude=0.02); appear_at(zz, f(0.7))
        hop(zz, f(0.7), N, h=0.15, rate=10)
        caps3("THE TICKET\nSAYS", "800 GODDAMN\nPOUNDS OVER", "SOMEBODY\nSNORES", (WHITE, RED, (0.6, 0.8, 1.0)), cuts=(0.2, 0.62))
        cam_key(c, 1, (0.3, -4.0, 2.4), (0, -0.6, 2.0), lens=30); cam_key(c, f(0.6), (0.2, -3.2, 2.2), (0, -0.8, 1.9), lens=34)
        cam_key(c, f(0.6) + 1, (2.5, -3.5, 2.8), (0.4, 0.2, 2.3), lens=28); cam_key(c, N, (2.3, -3.2, 2.8), (0.6, 0.4, 2.4), lens=28)

    h.finalize_caps()
    bpy.context.scene.frame_set(1)
    return N


if __name__ == "__main__":
    k = int(sys.argv[1]); N = int(sys.argv[2]); out = sys.argv[3]
    build(SHOTS[k][1], N)
    from kit import render_frames
    render_frames(out, N)
