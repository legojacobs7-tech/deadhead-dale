"""Episode 71: Year, Make and Model (random pick 2026-12-22-C)."""
import sys, random, math
sys.path.insert(0, "/home/claude/deadhead-dale/studio")

S = [l for l in '''Dale walks into an auto parts store in Lafayette, Louisiana, for one goddamn windshield wiper.
The guy behind the counter is a crawfish in a mechanic's shirt that says RANDY, and Randy doesn't even look up.
Randy says, year, make and model, and Dale has no fucking idea.
Dale says, it's red. Randy says, everything's red, dumbass. I'm red.
The computer on the counter has a smoker's cough and wants the VIN, the nosy plastic prick.
Dale goes out to read the VIN off the dash, and the truck covers it with its sun visor like it's hiding a bad tattoo.
Back inside, a pine-tree air freshener on the rack begs Dale to take it home, because it's smelled like New Car for six years and has never once seen a goddamn new car.
Randy says wipers are in aisle nine. Aisle nine isn't an aisle. It's a swamp.
Dale wades in past a gator in a lawn chair selling motor oil out of a canoe, who says he can do you a real good deal, big boy, the slippery bastard.
There's a goose back there stealing spark plugs and honking at anybody who looks at him, and Dale decides that's none of his damn business.
At the very back of the swamp, one wiper hangs from a cypress tree, glowing, like the sword in the goddamn stone.
Dale pulls it free, and every crawdad in the swamp stands up and claps.
Back at the counter, Randy says, wrong size, chief, and Dale says some things to a crawfish he's not proud of.
Randy reaches under the counter and pulls out the right one, which was sitting there the whole fucking time.
Out in the lot, Dale can't get the old wiper off, so Randy walks out, pops it off in one second and walks back in without a word, which is so much worse.
Dale drives home on brand-new wipers, and it's sunny for forty days straight, which is just his shit luck.
On day forty-one, it pours, the new wipers snap clean off, and Dale turns the truck around.'''.split("\n")]

SHOTS = list(enumerate(['store', 'randy', 'ymm', 'red', 'computer', 'visor', 'freshener', 'swamp', 'gator', 'goose',
                        'sword', 'clap', 'wrong', 'under', 'lot', 'sunny', 'pours']))

SFX = {"store": [(0.12, "doorbell", 0.5), (0.6, "steps", 0.4)],
       "randy": [(0.3, "pageflip", 0.6), (0.75, "gnaw", 0.3)],
       "ymm": [(0.3, "countcrickets", 0.5), (0.8, "sweatgulp", 0.4)],
       "red": [(0.75, "rimshot", 0.4)],
       "computer": [(0.12, "pccough", 0.9), (0.7, "beep", 0.4)],
       "visor": [(0.15, "exitdoor", 0.5), (0.55, "squeak", 0.6)],
       "freshener": [(0.3, "sob", 0.4), (0.75, "whispers", 0.3)],
       "swamp": [(0.45, "swamp", 0.8), (0.75, "slowmo", 0.3)],
       "gator": [(0.15, "swamp", 0.4), (0.55, "kiss", 0.3), (0.8, "growl", 0.4)],
       "goose": [(0.2, "honk", 0.8), (0.6, "honk", 0.6)],
       "sword": [(0.25, "choir", 0.5), (0.7, "swordpull", 0.8)],
       "clap": [(0.05, "swordpull", 0.5), (0.45, "slowclap", 0.6), (0.7, "applause", 0.5)],
       "wrong": [(0.3, "trombone", 0.3), (0.7, "punch", 0.3)],
       "under": [(0.35, "drawer", 0.0), (0.4, "squeak", 0.5), (0.75, "ding", 0.4)],
       "lot": [(0.3, "steps", 0.4), (0.5, "wipersnap", 0.8), (0.85, "slam", 0.5)],
       "sunny": [(0.1, "truckstart", 0.4), (0.5, "tinybeach", 0.3)],
       "pours": [(0.05, "downpour", 0.9), (0.55, "wipersnap", 0.8), (0.85, "brakefail", 0.4)]}
SFX = {k: [x for x in v if x[2] > 0] for k, v in SFX.items()}

INK = (0.08, 0.08, 0.1); GOLD = (0.95, 0.75, 0.15); RED = (0.85, 0.1, 0.08); YEL = (0.98, 0.82, 0.15); ORNG = (0.95, 0.5, 0.1)
CRAWF = (0.85, 0.2, 0.1); SHIRT = (0.35, 0.45, 0.6); STORE = (0.9, 0.88, 0.82); COUNTER = (0.25, 0.3, 0.45); SWAMPW = (0.25, 0.35, 0.2)
MOSS = (0.5, 0.6, 0.4); TRUNK = (0.4, 0.3, 0.2); GATOR = (0.3, 0.5, 0.2); CANOE = (0.75, 0.35, 0.15); PINE = (0.15, 0.6, 0.25)
SKYB = (0.55, 0.78, 0.98); GLOW = (1.0, 1.0, 0.6); BLUE = (0.2, 0.4, 0.85); OIL = (0.15, 0.3, 0.6); GRAY = (0.4, 0.4, 0.42)


def build(name, N):
    import bpy
    from kit import (reset, person, cam_key, arms, walk, expr, talk, face, hide_from, K, box, ball, cyl, cone, plane, text, empty,
                     R, WHITE, BLACK, SKIN, BROWN, MOUTH, sign, confetti, shake, shelf_unit, semi, goose, honk, goose_bob)
    from common import tools
    h = tools(N); f = h.f; appear_at = h.appear_at; caps3 = h.caps3; mouth_go = h.mouth_go
    facebits = h.facebits; hop = h.hop; puff = h.puff; sparks = h.sparks; bubble = h.bubble; c = None

    # ------------------------------------------------------------ props
    def dale(loc, rot=0, s=1.0):
        D = person("dale"); D["root"].location = loc; D["root"].scale = (s,) * 3; face(D, rot); return D

    def crawfish(loc, rot=0, s=1.0, shirt=True, label="RANDY"):
        g = empty("craw", None, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s,) * 3
        body = ball((0.6, 0.5, 1.1), CRAWF, (0, 0, 0.9), g)
        if shirt:
            box((0.7, 0.55, 0.6), SHIRT, (0, 0, 0.75), g)
            if label: box((0.36, 0.04, 0.14), WHITE, (0.12, -0.29, 0.88), g); text(label, 0.08, RED, (0.12, -0.32, 0.88), g)
        hd = empty("chead", g, (0, -0.05, 1.45)); ball((0.45, 0.5, 0.4), CRAWF, (0, 0, 0), hd)
        for d in (-1, 1):
            cyl(0.03, 0.2, CRAWF, (d * 0.1, -0.15, 0.2), hd, verts=6); ball((0.1, 0.1, 0.1), BLACK, (d * 0.1, -0.17, 0.32), hd)
            cyl(0.015, 1.2, CRAWF, (d * 0.25, -0.3, 0.6), hd, rot=(R(-35), R(d * 25), 0), verts=4)
        mouth = box((0.16, 0.03, 0.04), BLACK, (0, -0.25, -0.05), hd); mouth["_s"] = (0.16, 0.03, 0.04)
        claws = []
        for d in (-1, 1):
            cl = empty("claw", g, (d * 0.38, -0.1, 1.0))
            box((0.12, 0.12, 0.45), CRAWF, (0, -0.1, -0.15), cl); box((0.28, 0.2, 0.35), CRAWF, (0, -0.25, -0.4), cl); box((0.1, 0.15, 0.3), CRAWF, (d * -0.08, -0.32, -0.62), cl)
            claws.append(cl)
        for k in range(3): box((0.5 - k * 0.1, 0.35, 0.15), CRAWF, (0, 0.15, 0.3 - k * 0.12), g)
        for d in (-1, 1): box((0.06, 0.06, 0.45), CRAWF, (d * 0.18, 0, 0.2), g)
        return g, hd, mouth, claws

    def store(bg=SKYB, exp=0.7):
        reset(bg); bpy.context.scene.view_settings.exposure = exp
        plane((60, 60), (0.7, 0.7, 0.68)); box((60, 0.3, 9), STORE, (0, 14, 4.5)); box((40, 0.3, 1.0), RED, (0, 13.8, 6.5)); text("AUTO PARTS", 0.9, WHITE, (0, 13.6, 6.5))
        for x in (-30, 30): box((0.3, 40, 9), STORE, (x, 0, 4.5))
        box((60, 40, 0.3), (0.85, 0.85, 0.8), (0, 0, 8.2))
        for x in (-6, 0, 6): box((2.5, 0.6, 0.08), (1, 1, 0.95), (x, 4, 7.9))

    def counter(loc=(0, 2.0, 0)):
        g = empty("ctr", None, loc); box((5, 1.2, 1.1), COUNTER, (0, 0, 0.55), g); box((5.2, 1.4, 0.1), GRAY, (0, 0, 1.15), g)
        return g

    def comp(loc, rot=0, s=1.0):
        g = empty("comp", None, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s,) * 3
        box((0.9, 0.8, 0.75), (0.88, 0.85, 0.75), (0, 0, 0.45), g); box((0.7, 0.05, 0.55), (0.1, 0.3, 0.15), (0, -0.42, 0.47), g)
        box((0.5, 0.4, 0.1), (0.85, 0.82, 0.72), (0, 0, 0.05), g)
        return g

    def wiper(loc, s=1.0, parent=None, rot=(0, 0, 0), glow=False):
        g = empty("wiper", parent, loc); g.scale = (s,) * 3; g.rotation_euler = rot
        box((0.06, 0.06, 1.6), BLACK, (0, 0, 0), g); box((0.1, 0.04, 1.6), GLOW if glow else (0.25, 0.25, 0.25), (0, -0.05, 0), g)
        return g

    def swamp(bg=(0.55, 0.65, 0.5), exp=0.65):
        reset(bg); bpy.context.scene.view_settings.exposure = exp
        plane((80, 80), SWAMPW, (0, 0, 0.0))
        rnd = random.Random(7)
        for k in range(14):
            x = rnd.uniform(-14, 14); y = rnd.uniform(4, 30)
            cyl(0.5, 9, TRUNK, (x, y, 4.5), verts=8); cone(0.9, 0.5, 1.2, TRUNK, (x, y, 0.6), verts=8)
            ball((4, 4, 2), (0.25, 0.4, 0.2), (x, y, 9.2))
            for j in range(3): box((0.15, 0.15, 2.0), MOSS, (x + rnd.uniform(-1.5, 1.5), y + rnd.uniform(-1, 1), 7.3))
        for k in range(10): cyl(0.4, 0.05, (0.3, 0.6, 0.25), (rnd.uniform(-6, 6), rnd.uniform(-3, 8), 0.03), verts=8)

    def gator(loc, rot=0, s=1.0):
        g = empty("gator", None, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s,) * 3
        ch = empty("chair", g, (0, 0, 0))
        for x in (-0.5, 0.5): box((0.06, 0.06, 0.7), (0.8, 0.8, 0.8), (x, 0, 0.35), ch)
        box((1.1, 0.9, 0.08), (0.95, 0.5, 0.2), (0, 0, 0.7), ch); box((1.1, 0.08, 1.0), (0.95, 0.5, 0.2), (0, 0.45, 1.2), ch, rot=(R(-15), 0, 0))
        box((0.8, 0.8, 1.2), GATOR, (0, 0.1, 1.3), g); box((0.6, 0.1, 0.9), (0.85, 0.85, 0.6), (0, -0.31, 1.25), g)
        hd = empty("ghead", g, (0, -0.1, 2.0)); box((0.6, 0.6, 0.4), GATOR, (0, 0, 0), hd); box((0.5, 1.0, 0.25), GATOR, (0, -0.7, -0.05), hd)
        for d in (-1, 1): ball((0.15, 0.15, 0.15), YEL, (d * 0.18, -0.1, 0.25), hd); ball((0.06, 0.06, 0.08), BLACK, (d * 0.18, -0.17, 0.27), hd)
        for k in range(5): cone(0.04, 0, 0.1, WHITE, (-0.2 + k * 0.1, -0.9, -0.17), hd, rot=(R(180), 0, 0), verts=3)
        box((1.2, 0.3, 0.3), GATOR, (0, 0.6, 0.4), g)
        arms_ = []
        for d in (-1, 1): a = empty("garm", g, (d * 0.5, -0.1, 1.7)); box((0.18, 0.18, 0.6), GATOR, (0, -0.1, -0.2), a); arms_.append(a)
        return g, hd, arms_

    def canoe(loc, rot=0):
        g = empty("canoe", None, loc); g.rotation_euler = (0, 0, R(rot))
        box((1.2, 4.0, 0.6), CANOE, (0, 0, 0.3), g); cone(0.6, 0, 1.0, CANOE, (0, -2.5, 0.3), g, rot=(R(90), 0, 0), verts=4); cone(0.6, 0, 1.0, CANOE, (0, 2.5, 0.3), g, rot=(R(-90), 0, 0), verts=4)
        for k in range(8): box((0.3, 0.2, 0.5), OIL if k % 2 else (0.85, 0.7, 0.1), (-0.3 + (k % 3) * 0.3, -1.2 + (k // 3) * 0.8, 0.8), g)
        sign("MOTOR OIL\nCHEAP", (0, -2.0, 1.3), size=(1.2, 0.05, 0.6), color=WHITE, tcol=RED, tsize=0.18, parent=g)
        return g

    def freshener(loc, s=1.0, parent=None):
        g = empty("fresh", parent, loc); g.scale = (s,) * 3
        for k in range(3): cone(0.5 - k * 0.12, 0.05, 0.5, PINE, (0, 0, 0.2 + k * 0.35), g, rot=(0, 0, 0), verts=3)
        box((0.15, 0.08, 0.25), PINE, (0, 0, 0.0), g); cyl(0.01, 0.5, WHITE, (0, 0, 1.2), g, verts=4)
        for d in (-1, 1): box((0.07, 0.03, 0.1), BLACK, (d * 0.08, -0.12, 0.55), g)
        m = box((0.12, 0.03, 0.08), MOUTH, (0, -0.12, 0.38), g); m["_s"] = (0.12, 0.03, 0.08)
        return g, m

    def truck(loc, rot=0):
        t = semi(loc, rot, trailer=False)
        wps = []
        for x in (-0.55, 0.55):
            w = empty("wp", t, (x, -1.37, 2.08)); box((0.05, 0.05, 0.9), BLACK, (0, 0, 0.45), w); w.rotation_euler = (0, R(70 if x < 0 else 70), 0); wps.append(w)
        return t, wps

    def lot(bg=SKYB, exp=0.7):
        reset(bg); bpy.context.scene.view_settings.exposure = exp
        plane((80, 80), (0.35, 0.35, 0.37))
        for x in range(-12, 13, 4): box((0.12, 4, 0.01), WHITE, (x, 2, 0.01))
        sf = empty("sf", None, (0, 16, 0)); box((20, 4, 6), STORE, (0, 0, 3), sf); box((10, 0.2, 1.2), RED, (0, -2.1, 5.0), sf); text("AUTO PARTS", 0.8, WHITE, (0, -2.25, 5.0), sf)
        box((2, 0.1, 3), (0.5, 0.7, 0.9), (0, -2.05, 1.5), sf)

    # ------------------------------------------------------------ shots
    if name == "store":
        store(); counter((0, 6, 0)); shelf_unit(-5, 3, 6, rot=90, seed=11); shelf_unit(5, 3, 6, rot=-90, seed=12)
        D = dale((0, -3.0, 0), 180); walk(D, 1, f(0.6), (0, -6.5, 0), (0, -1.0, 0)); face(D, 180, f(0.6)); face(D, 0, f(0.75))
        wp = wiper((0, 0, 0), 0.5); wp.location = (-0.9, -0.6, 2.4); appear_at(wp, f(0.55))
        caps3("AN AUTO PARTS STORE", "LAFAYETTE,\nLOUISIANA", "ONE GODDAMN\nWIPER", (WHITE, YEL, RED), cuts=(0.3, 0.6))
        cam_key(c, 1, (2.2, -9.5, 2.6), (0, 0, 1.6), lens=26); cam_key(c, N, (1.2, -5.0, 2.0), (0, -1.0, 1.8), lens=28)

    elif name == "randy":
        store(); counter()
        Cg, hd, m, claws = crawfish((0, 3.0, 0.0), 0, 1.6)
        mag = sign("BASS\nMONTHLY", (0, -0.4, -0.5), size=(0.7, 0.05, 0.5), color=YEL, tcol=INK, tsize=0.12, parent=claws[0]); mag.rotation_euler = (R(-20), 0, 0)
        hd.rotation_euler = (R(25), 0, 0)
        D = dale((1.2, -0.8, 0), 160)
        caps3("BEHIND THE COUNTER", "A CRAWFISH\nNAMED RANDY", "DOESN'T EVEN\nLOOK UP", (WHITE, RED, YEL), cuts=(0.3, 0.6))
        cam_key(c, 1, (-1.0, -1.2, 2.3), (0, 3.0, 2.0), lens=28); cam_key(c, N, (-0.6, -0.4, 2.2), (0, 3.0, 2.1), lens=30)

    elif name == "ymm":
        store(); counter()
        Cg, hd, m, claws = crawfish((0, 3.0, 0.0), 0, 1.6); mouth_go(m, f(0.05), f(0.35))
        D = dale((0, 0.3, 0), 0); expr(D, f(0.4), eyes="wide")
        for k, t_ in enumerate(("YEAR?", "MAKE?", "MODEL?")): b = bubble(t_, (-1.3 + k * 1.3, 2.0, 3.4), col=INK, w=1.1, h=0.4, ts=0.2); appear_at(b, f(0.08) + k * 6)
        q = text("???", 0.7, YEL, (0, 0.0, 2.8), extrude=0.03); appear_at(q, f(0.5))
        caps3("YEAR, MAKE\nAND MODEL", "DALE HAS", "NO FUCKING\nIDEA", (WHITE, YEL, RED), cuts=(0.35, 0.55))
        cam_key(c, 1, (0.5, -4.0, 2.4), (0, 1.0, 2.2), lens=26); cam_key(c, N, (0.3, -2.8, 2.2), (0, 0.5, 2.3), lens=28)

    elif name == "red":
        store(); counter()
        Cg, hd, m, claws = crawfish((0, 3.0, 0.0), 0, 1.6); mouth_go(m, f(0.3), f(0.9))
        D = dale((-1.2, 0.6, 0), 30); talk(D, f(0.02), f(0.25))
        b1 = bubble("IT'S RED.", (-1.4, 0.0, 3.0), col=INK, w=1.3, h=0.4, ts=0.22); appear_at(b1, f(0.05))
        b2 = bubble("EVERYTHING'S RED,\nDUMBASS.", (0.8, 2.0, 3.8), col=INK, w=2.1, h=0.7, ts=0.2); appear_at(b2, f(0.3))
        b3 = bubble("I'M RED.", (0.8, 2.0, 3.1), col=RED, w=1.2, h=0.4, ts=0.24); appear_at(b3, f(0.65))
        for cl in claws: K(cl, "rotation_euler", f(0.65), (R(-60), 0, 0))
        caps3("IT'S RED", "EVERYTHING'S\nRED, DUMBASS", "I'M RED", (RED, WHITE, RED), cuts=(0.28, 0.62))
        cam_key(c, 1, (0.9, -3.0, 2.4), (-0.3, 2.0, 2.2), lens=26); cam_key(c, N, (0.6, -2.4, 2.4), (-0.2, 2.2, 2.4), lens=28)

    elif name == "computer":
        store(); counter()
        cp = comp((0.6, 1.9, 1.2), 0, 1.0)
        for j, fr in enumerate(range(f(0.08), f(0.5), 5)): K(cp, "location", fr, (0.6, 1.9 - (0.08 if j % 2 else 0), 1.2 + (0.05 if j % 2 else 0)))
        puff((0.6, 1.3, 1.8), f(0.1), n=6, col=(0.6, 0.6, 0.6), size=0.25, gap=5)
        vn = text("ENTER VIN:_", 0.1, (0.4, 1.0, 0.4), (0.6, 1.45, 1.75), extrude=0.005); appear_at(vn, f(0.45))
        cg = text("*HACK* *HACK*", 0.22, WHITE, (0.6, 1.3, 2.7), extrude=0.02); appear_at(cg, f(0.12)); hide_from(cg, f(0.5))
        Cg, hd, m, claws = crawfish((-1.4, 3.0, 0.0), 0, 1.6)
        caps3("THE COMPUTER HAS\nA SMOKER'S COUGH", "WANTS THE VIN", "THE NOSY\nPLASTIC PRICK", (WHITE, (0.4, 1.0, 0.4), RED), cuts=(0.35, 0.6))
        cam_key(c, 1, (0.6, -1.6, 2.2), (0.0, 2.4, 1.9), lens=26); cam_key(c, N, (0.5, -0.9, 2.1), (0.2, 2.2, 1.8), lens=28)

    elif name == "visor":
        lot(); t, wps = truck((0, 0, 0), 0)
        vs = box((2.0, 0.1, 0.5), (0.3, 0.3, 0.32), (0, -1.25, 3.4))
        K(vs, "location", f(0.5), (0, -1.25, 3.4)); K(vs, "location", f(0.58), (0, -1.36, 2.3))
        vin = sign("VIN 1FUJ...", (0, -1.36, 2.3), size=(1.0, 0.03, 0.3), color=WHITE, tcol=INK, tsize=0.12)
        D = dale((-1.5, -4.0, 0), 180); walk(D, 1, f(0.35), (-3, -6.5, 0), (-0.6, -3.6, 0)); face(D, 180, f(0.36)); K(D["neck"], "rotation_euler", f(0.4), (R(25), 0, 0))
        expr(D, f(0.6), eyes="wide")
        tt = text("(like a bad tattoo)", 0.25, WHITE, (0, -3.0, 4.5), extrude=0.02); appear_at(tt, f(0.7))
        caps3("OUT TO READ\nTHE VIN", "THE TRUCK COVERS IT\nWITH ITS VISOR", "LIKE A BAD\nTATTOO", (WHITE, YEL, RED), cuts=(0.3, 0.62))
        cam_key(c, 1, (3.5, -9, 2.6), (0, -1, 2.0), lens=26); cam_key(c, f(0.45), (2.5, -7.5, 2.6), (0, -1.3, 2.4), lens=28)
        cam_key(c, N, (1.8, -4.8, 2.8), (0, -1.3, 2.4), lens=30)

    elif name == "freshener":
        store()
        rack = empty("rack", None, (0, 2.0, 0)); box((2.6, 0.3, 3.4), (0.3, 0.3, 0.32), (0, 0.3, 1.7), rack)
        for i in range(3):
            for j in range(3):
                if (i, j) == (1, 1): continue
                fr_, _ = freshener((-0.8 + i * 0.8, 1.9, 0.9 + j * 0.9), 0.55)
        fr_, m = freshener((0, 1.85, 1.75), 0.8); mouth_go(m, f(0.05), f(0.85))
        for j, fr in enumerate(range(f(0.05), f(0.9), 6)): K(fr_, "rotation_euler", fr, (0, R(10 if j % 2 else -10), 0))
        lb = sign("NEW CAR\nSCENT", (0, 1.65, 1.5), size=(0.6, 0.03, 0.35), color=WHITE, tcol=PINE, tsize=0.09)
        b6 = bubble("SIX YEARS.\nNEVER SEEN ONE.", (1.4, 1.4, 3.1), col=INK, w=1.8, h=0.6, ts=0.17); appear_at(b6, f(0.45))
        D = dale((-1.5, 0.2, 0), -40)
        caps3("A PINE-TREE\nAIR FRESHENER", "BEGS DALE\nTO TAKE IT HOME", "NEVER SEEN A\nGODDAMN NEW CAR", (PINE, WHITE, RED), cuts=(0.3, 0.6))
        cam_key(c, 1, (0.8, -2.8, 2.2), (0, 1.8, 2.0), lens=28); cam_key(c, N, (0.4, -1.8, 2.1), (0.2, 1.8, 2.1), lens=30)

    elif name == "swamp":
        swamp(); bpy.context.scene.view_settings.exposure = 0.65
        ar = empty("arch", None, (0, -2, 0)); [box((0.4, 0.4, 4.5), (0.5, 0.5, 0.52), (x, 0, 2.25), ar) for x in (-2.5, 2.5)]
        sign("AISLE 9", (0, -2, 4.8), size=(2.4, 0.15, 0.7), color=BLUE, tcol=WHITE, tsize=0.45)
        for x in (-6, 6): box((7, 0.3, 6), STORE, (x, -2.2, 3.0))
        D = dale((0, -5, 0), 180); walk(D, f(0.1), f(0.4), (0, -6, 0), (0, -3.3, 0)); expr(D, f(0.45), eyes="wide", mouth="open"); face(D, 0, f(0.5))
        ns = text("ISN'T AN AISLE.", 0.4, WHITE, (0, -1.8, 3.7), extrude=0.02); appear_at(ns, f(0.45))
        caps3("WIPERS ARE IN\nAISLE NINE", "AISLE NINE\nISN'T AN AISLE", "IT'S A SWAMP", (WHITE, YEL, (0.5, 0.9, 0.5)), cuts=(0.35, 0.65))
        cam_key(c, 1, (0, -11, 2.4), (0, -2, 2.4), lens=26); cam_key(c, f(0.6), (0, -8, 2.2), (0, 0, 2.4), lens=24); cam_key(c, N, (1.2, -1, 2.0), (0, 8, 2.0), lens=22)

    elif name == "gator":
        swamp(); cn = canoe((1.2, 2.0, 0), 90)
        G, hd, ga = gator((1.4, 0.2, 0.5), -10, 1.0)
        for j, fr in enumerate(range(f(0.3), N, 5)): K(hd, "rotation_euler", fr, (R(-10 if j % 2 else 0), 0, 0))
        oil = box((0.3, 0.2, 0.5), OIL, (0, -0.2, -0.4)); oil.parent = ga[0]; ga[0].rotation_euler = (R(-70), 0, 0)
        D = dale((-1.4, -1.2, -0.7), -40)
        b = bubble("REAL GOOD DEAL,\nBIG BOY", (1.4, -0.5, 3.4), col=INK, w=2.0, h=0.65, ts=0.2); appear_at(b, f(0.45))
        caps3("A GATOR\nIN A LAWN CHAIR", "MOTOR OIL\nOUT OF A CANOE", "THE SLIPPERY\nBASTARD", (GATOR, WHITE, RED), cuts=(0.3, 0.62))
        cam_key(c, 1, (3.2, -5.5, 2.2), (0.3, 0.5, 1.6), lens=26); cam_key(c, N, (2.4, -4.4, 2.1), (0.6, 0.5, 1.8), lens=28)

    elif name == "goose":
        swamp()
        log_ = cyl(0.6, 4, TRUNK, (0, 1.5, 0.3), rot=(0, R(90), 0), verts=10)
        G = goose((0.5, 1.1, 0.85), -20, 2.0); honk(G, f(0.15), f(0.35)); honk(G, f(0.55), f(0.75)); goose_bob(G, 1, N)
        for k in range(6):
            sp = empty("plug", None, (-1.2 + k * 0.25, 1.2, 0.9)); cyl(0.05, 0.3, WHITE, (0, 0, 0.15), sp, verts=6); cyl(0.04, 0.15, (0.7, 0.7, 0.72), (0, 0, -0.05), sp, verts=6)
        pk = sign("SPARK\nPLUGS", (-0.6, 1.8, 0.9), size=(0.8, 0.05, 0.5), color=ORNG, tcol=WHITE, tsize=0.15)
        D = dale((-2.5, -1.5, -0.7), 30); K(D["neck"], "rotation_euler", f(0.6), (0, 0, R(60)))
        nb = text("NONE OF HIS\nDAMN BUSINESS", 0.25, WHITE, (-2.5, -1.5, 2.9), extrude=0.02); appear_at(nb, f(0.65))
        caps3("A GOOSE STEALING\nSPARK PLUGS", "HONKING AT\nANYBODY", "NONE OF HIS\nDAMN BUSINESS", (WHITE, YEL, RED), cuts=(0.3, 0.6))
        cam_key(c, 1, (1.4, -4.2, 2.3), (0.3, 1.0, 2.0), lens=26); cam_key(c, N, (0.8, -4.8, 2.3), (-0.3, 0.6, 1.8), lens=24)

    elif name == "sword":
        swamp(bg=(0.3, 0.35, 0.3), exp=0.7)
        cyl(1.2, 12, TRUNK, (0, 6, 6), verts=10); cone(2.0, 1.0, 2, TRUNK, (0, 6, 1), verts=10); ball((7, 7, 3), (0.25, 0.4, 0.2), (0, 6, 12))
        br = box((4, 0.4, 0.4), TRUNK, (-1.8, 5.2, 7.0))
        wp = wiper((-2.6, 5.0, 5.6), 1.2, glow=True)
        for k in range(14):
            r_ = box((0.08, 0.08, 3.0), GLOW, (-2.6, 4.9, 5.6), rot=(R(90 + math.cos(k * 0.45) * 60), R(math.sin(k * 0.45) * 60), 0)); appear_at(r_, f(0.15) + k)
        sparks(f(0.3), N, (-2.6, 4.8, 5.6), n=20, color=GLOW, spread=1.5, size=0.08)
        D = dale((-1.4, 2.8, -0.7), 170)
        caps3("AT THE VERY BACK\nOF THE SWAMP", "ONE WIPER,\nGLOWING", "THE SWORD IN THE\nGODDAMN STONE", (WHITE, GLOW, YEL), cuts=(0.3, 0.55))
        cam_key(c, 1, (-1.0, -4.5, 1.2), (-2.0, 4.0, 4.5), lens=24); cam_key(c, N, (-1.4, -2.5, 1.4), (-2.3, 4.5, 4.6), lens=26)

    elif name == "clap":
        swamp(bg=(0.3, 0.35, 0.3), exp=0.7)
        D = dale((0, 0, -0.5), 0); arms(D, f(0.05), l=(10, 10), r=(175, -5))
        wp = wiper((0, -0.1, 0.8), 1.2, D["hands"][1], glow=True)
        rnd = random.Random(3); crs = []
        for k in range(14):
            a = rnd.uniform(-1.2, 1.2); d = rnd.uniform(3, 6)
            g, hd, m, claws = crawfish((math.sin(a) * d, -math.cos(a) * d * 0.4 + 3.0, -0.9), math.degrees(-a) * 0.3 + 180 + 180, 0.6, shirt=False)
            K(g, "location", f(0.2) + k, (g.location[0], g.location[1], -1.6)); K(g, "location", f(0.3) + k, (g.location[0], g.location[1], -0.3))
            for j, fr in enumerate(range(f(0.35) + k, N, 4)):
                for cl in claws: K(cl, "rotation_euler", fr, (R(-90), 0, R(25 if j % 2 else -5) * (1 if cl.location[0] > 0 else -1)))
        caps3("DALE PULLS\nIT FREE", "EVERY CRAWDAD\nSTANDS UP", "AND CLAPS", (GLOW, CRAWF, WHITE), cuts=(0.3, 0.6))
        cam_key(c, 1, (0, -6.5, 1.2), (0, 0.5, 2.0), lens=24); cam_key(c, N, (0.5, -7.5, 2.2), (0, 1.5, 1.4), lens=24)

    elif name == "wrong":
        store(); counter()
        Cg, hd, m, claws = crawfish((0, 3.0, 0.0), 0, 1.6); mouth_go(m, f(0.05), f(0.3))
        D = dale((0, 0.3, 0), 0); arms(D, 1, l=(60, 10), r=(60, -10)); wp = wiper((0, 0.6, 1.4), 0.9, rot=(0, R(90), 0), glow=False); wp.location = (0, -0.4, 1.5)
        b = bubble("WRONG SIZE,\nCHIEF.", (1.3, 2.2, 3.4), col=INK, w=1.6, h=0.6, ts=0.2); appear_at(b, f(0.06)); hide_from(b, f(0.4))
        sw = bubble("#@%&! $#@&!", (-0.6, 0.0, 3.2), col=RED, w=2.0, h=0.5, ts=0.26); appear_at(sw, f(0.45))
        talk(D, f(0.42), N, rate=3); K(D["root"], "rotation_euler", f(0.42), (0, 0, 0))
        for j, fr in enumerate(range(f(0.42), N, 6)): arms(D, fr, l=(120 if j % 2 else 70, 20), r=(70 if j % 2 else 120, -20))
        caps3("WRONG SIZE,\nCHIEF", "DALE SAYS\nSOME THINGS", "TO A CRAWFISH", (WHITE, RED, CRAWF), cuts=(0.35, 0.65))
        cam_key(c, 1, (2.4, -3.6, 2.6), (0, 1.6, 2.2), lens=26); cam_key(c, N, (1.8, -3.0, 2.6), (0, 1.4, 2.3), lens=28)

    elif name == "under":
        store(); counter()
        Cg, hd, m, claws = crawfish((0, 3.0, 0.0), 0, 1.6)
        wp = wiper((0, -0.5, -0.5), 0.8, claws[1], rot=(0, R(90), 0)); K(claws[1], "rotation_euler", f(0.2), (R(30), 0, 0)); K(claws[1], "rotation_euler", f(0.4), (R(-80), 0, 0))
        K(wp, "scale", 1, (0, 0, 0), "CONSTANT"); K(wp, "scale", f(0.3), (0.8, 0.8, 0.8), "CONSTANT")
        D = dale((1.0, 0.4, 0), -20); expr(D, f(0.55), eyes="wide", mouth="open")
        tm = text("THE WHOLE\nFUCKING TIME", 0.3, YEL, (1.4, 1.6, 3.2), extrude=0.02); appear_at(tm, f(0.62))
        caps3("RANDY REACHES\nUNDER THE COUNTER", "THE RIGHT ONE", "THE WHOLE\nFUCKING TIME", (WHITE, YEL, RED), cuts=(0.3, 0.58))
        cam_key(c, 1, (-2.2, -1.4, 2.3), (0, 2.8, 1.9), lens=26); cam_key(c, N, (-1.6, -0.8, 2.3), (0, 2.8, 2.0), lens=28)

    elif name == "lot":
        lot(); t, wps = truck((0, 0, 0), 0)
        D = dale((2.2, -2.2, 0), 90); arms(D, 1, l=(80, 10), r=(80, -10))
        for j, fr in enumerate(range(1, f(0.4), 5)): K(D["root"], "location", fr, (2.2, -2.2, 0.08 if j % 2 else 0))
        Cg, hd, m, claws = crawfish((0, 13, 0), 180, 1.1)
        K(Cg, "location", f(0.25), (0, 13, 0)); K(Cg, "location", f(0.45), (0.6, -2.6, 0)); K(Cg, "rotation_euler", f(0.45), (0, 0, R(180)))
        K(wps[1], "location", f(0.5), tuple(wps[1].location)); K(wps[1], "location", f(0.53), (0.8, -2.4, 3.0))
        K(Cg, "rotation_euler", f(0.6), (0, 0, R(0))); K(Cg, "location", f(0.6), (0.6, -2.6, 0)); K(Cg, "location", N, (0, 12, 0))
        expr(D, f(0.55), eyes="wide"); sw = text("ONE SECOND.", 0.35, WHITE, (0.6, -2.6, 3.4), extrude=0.02); appear_at(sw, f(0.52))
        nw = text("(not a word)", 0.3, (0.8, 0.8, 0.8), (0, 4, 3.0), extrude=0.02); appear_at(nw, f(0.72))
        caps3("CAN'T GET THE\nOLD WIPER OFF", "RANDY POPS IT\nIN ONE SECOND", "SO MUCH\nWORSE", (WHITE, CRAWF, RED), cuts=(0.3, 0.62))
        cam_key(c, 1, (4.5, -7.5, 3.0), (0.5, -1.5, 2.0), lens=26); cam_key(c, N, (4.0, -8.5, 3.6), (0.5, 1.0, 1.8), lens=24)

    elif name == "sunny":
        reset(SKYB); bpy.context.scene.view_settings.exposure = 0.7
        plane((200, 200), (0.75, 0.6, 0.35)); rd = box((8, 200, 0.02), (0.3, 0.3, 0.32), (0, 0, 0.01))
        for y in range(-100, 100, 6): ln = box((0.2, 2.5, 0.02), YEL, (0, y, 0.02)); K(ln, "location", 1, (0, y, 0.02), "LINEAR"); K(ln, "location", N, (0, y + 30, 0.02), "LINEAR")
        sun = ball((6, 6, 6), (1.0, 0.85, 0.2), (8, -60, 22)); t, wps = truck((0, 0, 0), 0)
        for k in range(5): cl = cyl(0.8, 2.5, (0.3, 0.6, 0.25), (random.Random(k).choice([-8, 8]) + random.Random(k + 3).uniform(-3, 3), -20 + k * 12, 1.2), verts=8); K(cl, "location", 1, tuple(cl.location), "LINEAR"); K(cl, "location", N, (cl.location[0], cl.location[1] + 30, 1.2), "LINEAR")
        D = dale((0, 0, 0), 0); D["root"].parent = t; D["root"].location = (-0.5, -0.3, 1.2)
        ct = text("DAY 1", 0.6, YEL, (-0.9, -3.4, 4.1), extrude=0.03)
        dy = [text(f"DAY {d}", 0.6, YEL, (-0.9, -3.45, 4.1), extrude=0.03) for d in (12, 27, 40)]
        hide_from(ct, f(0.3))
        for i, d_ in enumerate(dy):
            appear_at(d_, f(0.3 + i * 0.2), pop=False)
            if i < 2: hide_from(d_, f(0.5 + i * 0.2))
        caps3("BRAND-NEW\nWIPERS", "SUNNY FOR\nFORTY DAYS", "HIS SHIT LUCK", (WHITE, YEL, RED), cuts=(0.3, 0.62))
        cam_key(c, 1, (3.5, -10, 3.2), (0, -1, 2.4), lens=26); cam_key(c, N, (2.5, -9, 3.0), (0, -1, 2.6), lens=28)

    elif name == "pours":
        reset((0.3, 0.33, 0.38)); bpy.context.scene.view_settings.exposure = 0.7
        plane((200, 200), (0.3, 0.32, 0.3)); box((8, 200, 0.02), (0.2, 0.2, 0.22), (0, 0, 0.01))
        t, wps = truck((0, 0, 0), 0)
        rnd = random.Random(5)
        for k in range(110):
            x = rnd.uniform(-8, 8); y = rnd.uniform(-10, 4); dr = box((0.03, 0.03, 0.6), (0.6, 0.75, 0.95), (x, y, 8))
            ph = rnd.randint(0, 12)
            for fr in range(1 + ph, N, 13): K(dr, "location", fr, (x, y, 8), "CONSTANT"); K(dr, "location", fr + 1, (x, y, 8), "LINEAR"); K(dr, "location", fr + 12, (x, y, 0), "LINEAR")
        sn = f(0.5)
        for j, fr in enumerate(range(f(0.08), sn, 4)):
            for w in wps: K(w, "rotation_euler", fr, (0, R(70 if j % 2 else -70), 0))
        for i, w in enumerate(wps): K(w, "location", sn, tuple(w.location)); K(w, "location", sn + 10, (w.location[0] + (-3 if i == 0 else 3), -5, 0.1)); K(w, "rotation_euler", sn + 10, (R(80), R(30), R(90)))
        d41 = text("DAY 41", 0.6, (0.6, 0.75, 0.95), (-0.9, -3.4, 4.1), extrude=0.03)
        K(t, "rotation_euler", f(0.78), (0, 0, 0)); K(t, "rotation_euler", N, (0, 0, R(160))); K(t, "location", f(0.78), (0, 0, 0)); K(t, "location", N, (2.5, 1.5, 0))
        caps3("DAY FORTY-ONE,\nIT POURS", "THE NEW WIPERS\nSNAP CLEAN OFF", "DALE TURNS\nTHE TRUCK AROUND", ((0.6, 0.75, 0.95), WHITE, RED), cuts=(0.3, 0.65))
        cam_key(c, 1, (3.5, -10, 3.2), (0, -1, 2.4), lens=26); cam_key(c, N, (4.5, -11, 4.0), (0.5, 0, 2.2), lens=26)
        shake(None, sn, sn + 12, amp=0.08)

    h.finalize_caps()
    bpy.context.scene.frame_set(1)
    return N


if __name__ == "__main__":
    k = int(sys.argv[1]); N = int(sys.argv[2]); out = sys.argv[3]
    build(SHOTS[k][1], N)
    from kit import render_frames
    render_frames(out, N)
