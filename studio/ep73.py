"""Episode 73: Engine Brake (random pick 2026-12-22-A)."""
import sys, random, math
sys.path.insert(0, "/home/claude/deadhead-dale/studio")

S = [l for l in '''Dale's coming down a hill into Chama, New Mexico, at two in the morning with forty thousand pounds of goddamn drywall.
The sign at the town line says NO ENGINE BRAKES, and under it, in crayon: we are sleeping, don't you fucking dare.
Dale's Jake brake is named Jake, and Jake lives under the hood with a bullhorn, and he's been waiting all damn night for this hill.
Dale whispers, Jake, buddy, not here. Jake says, I've got one job, you plaid coward.
Every house in town is dark except one, where an old lady in curlers sits on her porch with a slingshot and a bag of hard candy, waiting for some asshole to try it.
Jake starts humming. Low. Brap. The old lady's porch light clicks on.
Then Jake lets it rip, BRAAAAP, and the whole town of Chama sits straight up in bed at the same goddamn time.
It bounces off the mountains so hard it wakes up a volcano that's been asleep for nine thousand years, and it is cranky as hell.
The volcano wants to know who the fuck is making that racket, and every finger in town points at Dale.
Dale says it was the truck behind him. There is no truck behind him. There's a llama on a moped, and the llama is pissed too.
So Dale hikes up the volcano in cowboy boots with a thermos of coffee and a sleeve of Fig Newtons to say sorry, which is a long-ass walk.
The volcano eats the Fig Newtons, burps a little lava, and says, eh, I was up anyway, and goes back to sleep for another nine thousand years.
Back in town, the old lady makes the whole street pancakes on Dale's hood, because the engine's still hot as shit.
Jake is signing autographs for kids in pajamas, like a smug little rock star who did fuck-all.
At sunrise, Dale rolls out the far side of town quiet as a church mouse, and the old lady waves him off with the slingshot.
Then dispatch calls with his next load: drywall, back the other way, over the hill, at two in the morning.'''.split("\n")]

SHOTS = list(enumerate(['hill', 'sign', 'jake', 'whisper', 'porch', 'hum', 'rip', 'volcano', 'point', 'llama',
                        'hike', 'eats', 'pancakes', 'autographs', 'sunrise', 'dispatch']))

SFX = {"hill": [(0.1, "truckstart", 0.4), (0.6, "prairiechirp", 0.4)],
       "sign": [(0.3, "marker", 0.5), (0.8, "gasp", 0.3)],
       "jake": [(0.2, "squeak", 0.4), (0.6, "tinymegaphone", 0.6)],
       "whisper": [(0.1, "whispers", 0.4), (0.7, "rimshot", 0.35)],
       "porch": [(0.2, "crow", 0.3), (0.7, "slingshot", 0.6)],
       "hum": [(0.3, "hornsigh", 0.4), (0.8, "bulbpop", 0.5)],
       "rip": [(0.05, "jakebrake", 1.0), (0.6, "gasp", 0.5)],
       "volcano": [(0.1, "jakebrake", 0.4), (0.4, "mountainwake", 0.9), (0.8, "volcano", 0.4)],
       "point": [(0.2, "mountainwake", 0.6), (0.7, "scratch", 0.4)],
       "llama": [(0.45, "mopedllama", 0.9), (0.85, "spit", 0.4)],
       "hike": [(0.1, "steps", 0.5), (0.5, "westwind", 0.3)],
       "eats": [(0.2, "chomp", 0.7), (0.5, "burp", 0.6), (0.85, "snore", 0.5)],
       "pancakes": [(0.2, "sizzle", 0.6), (0.65, "spatclang", 0.4)],
       "autographs": [(0.2, "marker", 0.5), (0.6, "camera", 0.5), (0.85, "laugh", 0.3)],
       "sunrise": [(0.2, "rooster", 0.0), (0.3, "truckstart", 0.3), (0.7, "slingshot", 0.4)],
       "dispatch": [(0.1, "dispatchradio", 0.9), (0.75, "trombone", 0.35)]}
SFX = {k: [x for x in v if x[2] > 0] for k, v in SFX.items()}

INK = (0.08, 0.08, 0.1); GOLD = (0.95, 0.75, 0.15); RED = (0.85, 0.1, 0.08); YEL = (0.98, 0.82, 0.15); ORNG = (0.95, 0.5, 0.1)
NIGHT = (0.06, 0.07, 0.16); DIRT = (0.35, 0.28, 0.22); ROCK = (0.42, 0.33, 0.28); LAVA = (1.0, 0.35, 0.05); ADOBE = (0.78, 0.55, 0.38)
LIGHT = (1.0, 0.9, 0.5); DARKW = (0.1, 0.1, 0.15); PINE = (0.12, 0.3, 0.18); DRYW = (0.9, 0.9, 0.88); FIG = (0.55, 0.35, 0.15)
DAWN = (0.98, 0.7, 0.5); CURL = (0.7, 0.7, 0.85); PJ = (0.55, 0.7, 0.95); LLAMA = (0.92, 0.88, 0.78); MOPED = (0.2, 0.6, 0.85)


def build(name, N):
    import bpy
    from kit import (reset, person, cam_key, arms, walk, expr, talk, face, hide_from, K, box, ball, cyl, cone, plane, text, empty,
                     R, WHITE, BLACK, SKIN, BROWN, MOUTH, sign, confetti, shake, semi)
    from common import tools
    h = tools(N); f = h.f; appear_at = h.appear_at; caps3 = h.caps3; mouth_go = h.mouth_go
    facebits = h.facebits; hop = h.hop; puff = h.puff; sparks = h.sparks; bubble = h.bubble; c = None

    def dale(loc, rot=0, s=1.0):
        D = person("dale"); D["root"].location = loc; D["root"].scale = (s,) * 3; face(D, rot); return D

    def night(bg=NIGHT, exp=0.55, ground=DIRT):
        reset(bg); bpy.context.scene.view_settings.exposure = exp
        plane((300, 300), ground)
        rnd = random.Random(9)
        for k in range(40): box((0.12, 0.12, 0.12), WHITE, (rnd.uniform(-60, 60), 90, rnd.uniform(15, 50)))
        ball((3, 3, 3), (0.95, 0.95, 0.85), (-25, 85, 38))

    def mountains(y=70, col=(0.22, 0.2, 0.3)):
        rnd = random.Random(3)
        for k in range(9): cone(rnd.uniform(14, 22), 0, rnd.uniform(14, 26), col, (-70 + k * 18, y + rnd.uniform(-5, 5), 0), verts=6)

    def house(loc, rot=0, lit=False, s=1.0):
        g = empty("house", None, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s,) * 3
        box((4, 3.5, 2.8), ADOBE, (0, 0, 1.4), g); box((4.3, 3.8, 0.3), (0.6, 0.4, 0.3), (0, 0, 2.9), g)
        wins = []
        for x in (-1.1, 1.1):
            w = box((0.9, 0.08, 0.8), LIGHT if lit else DARKW, (x, -1.76, 1.7), g); wins.append(w)
        box((0.8, 0.08, 1.6), (0.4, 0.25, 0.15), (0, -1.76, 0.8), g)
        return g, wins

    def lit_window(g, x, fr):
        w = box((0.9, 0.08, 0.8), LIGHT, (x, -1.8, 1.7), g); appear_at(w, fr, pop=False); return w

    def town(lit_at=None, y0=8):
        hs = []
        for i, (x, y) in enumerate([(-12, y0), (-6, y0 + 2), (6, y0 + 1), (12, y0 + 3), (-9, y0 + 9), (0, y0 + 10), (9, y0 + 9)]):
            g, w = house((x, y, 0), 0); hs.append(g)
            if lit_at is not None:
                for x2 in (-1.1, 1.1): lit_window(g, x2, lit_at + i * 2)
        return hs

    def jake(loc, s=1.0, parent=None, rot=0):
        P = person("jake", shirt=(0.3, 0.3, 0.32), pants=(0.15, 0.15, 0.18), belly=False, mustache=True, hat=None, hair=(0.1, 0.1, 0.1))
        hm = empty("jhat", P["neck"]); box((0.84, 0.8, 0.26), ORNG, (0, 0.02, 0.74), hm); box((0.6, 0.4, 0.05), ORNG, (0, -0.52, 0.63), hm)
        horn = empty("horn", P["hands"][1], (0, -0.2, 0.1)); cone(0.08, 0.32, 0.6, WHITE, (0, -0.3, 0), horn, rot=(R(90), 0, 0), verts=10)
        P["root"].location = loc; P["root"].scale = (s,) * 3; face(P, rot)
        if parent: P["root"].parent = parent
        arms(P, 1, r=(80, -10))
        return P

    def granny(loc, rot=0):
        P = person("granny", shirt=(0.75, 0.45, 0.65), pants=(0.75, 0.45, 0.65), belly=False, mustache=False, hat=None, hair=(0.85, 0.85, 0.85))
        for k in range(5): cyl(0.1, 0.3, CURL, (-0.3 + k * 0.15, 0.0, 0.78), P["neck"], rot=(0, R(90), 0), verts=8)
        for d in (-1, 1): box((0.18, 0.04, 0.12), (0.5, 0.5, 0.6), (d * 0.15, -0.42, 0.42), P["neck"])
        sl = empty("sling", P["hands"][1], (0, -0.1, 0)); box((0.05, 0.05, 0.4), BROWN, (0, 0, 0.1), sl)
        for d in (-1, 1): box((0.05, 0.05, 0.3), BROWN, (d * 0.1, 0, 0.4), sl, rot=(0, R(d * 25), 0))
        P["root"].location = loc; face(P, rot); return P

    def volcano(loc, s=1.0):
        g = empty("volc", None, loc); g.scale = (s,) * 3
        cone(28, 7, 26, ROCK, (0, 0, 13), g, verts=10); cyl(6.5, 0.6, LAVA, (0, 0, 26), g, verts=10)
        fc = empty("vface", g, (0, -15.5, 12))
        eyes = []
        for d in (-1, 1):
            e = box((3.2, 0.4, 0.4), BLACK, (d * 4, 0, 4), fc); eyes.append(e)
            box((3.6, 0.5, 0.6), BLACK, (d * 4, -0.1, 5.4), fc, rot=(0, R(d * -18), 0))
        m = box((6, 0.5, 0.8), (0.25, 0.05, 0.03), (0, 0, -1.5), fc); m["_s"] = (6, 0.5, 0.8)
        return g, eyes, m

    def llama(loc, rot=0, s=1.0):
        g = empty("llama", None, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s,) * 3
        mp = empty("moped", g, (0, 0, 0))
        for y in (-0.8, 0.8): cyl(0.35, 0.15, BLACK, (0, y, 0.35), mp, rot=(0, R(90), 0), verts=12)
        box((0.4, 1.6, 0.25), MOPED, (0, 0, 0.6), mp); box((0.35, 0.3, 0.9), MOPED, (0, -0.8, 0.95), mp); box((0.8, 0.08, 0.08), BLACK, (0, -0.85, 1.45), mp)
        box((0.6, 1.1, 0.6), LLAMA, (0, 0.2, 1.2), g)
        nk = empty("lneck", g, (0, -0.25, 1.4)); box((0.3, 0.3, 1.2), LLAMA, (0, 0, 0.6), nk)
        hd = empty("lhead", nk, (0, -0.1, 1.3)); box((0.4, 0.6, 0.35), LLAMA, (0, -0.1, 0), hd)
        for d in (-1, 1): box((0.08, 0.08, 0.3), LLAMA, (d * 0.12, 0.1, 0.3), hd); box((0.06, 0.04, 0.08), BLACK, (d * 0.13, -0.3, 0.07), hd)
        for d in (-1, 1): box((0.12, 0.04, 0.04), BLACK, (d * 0.13, -0.32, 0.15), hd, rot=(0, R(d * -25), 0))
        hel = ball((0.48, 0.5, 0.3), RED, (0, 0, 0.2), hd)
        return g, hd

    def kid(name_, loc, rot=0, seed=0):
        rnd = random.Random(seed)
        P = person(name_, shirt=PJ if seed % 2 else (0.95, 0.6, 0.7), pants=PJ if seed % 2 else (0.95, 0.6, 0.7), belly=False, mustache=False, hat=None,
                   hair=rnd.choice([(0.15, 0.1, 0.05), (0.8, 0.6, 0.2), (0.4, 0.2, 0.1)]))
        P["root"].location = loc; P["root"].scale = (0.6,) * 3; face(P, rot); return P

    # ------------------------------------------------------------ shots
    if name == "hill":
        night(); mountains(); town(y0=40)
        for k in range(12): cyl(0.15, 6, (0.4, 0.4, 0.42), (-6, -20 + k * 6, 3), verts=6)
        rd = box((7, 120, 0.05), (0.25, 0.25, 0.27), (0, 0, 0.03))
        t = semi((0, 0, 0), 180, label="DRYWALL")
        K(t, "location", 1, (0, -12, 0), "LINEAR"); K(t, "location", N, (0, 6, 0), "LINEAR")
        caps3("CHAMA,\nNEW MEXICO", "TWO IN\nTHE MORNING", "40,000 POUNDS OF\nGODDAMN DRYWALL", (WHITE, YEL, DRYW), cuts=(0.3, 0.55))
        cam_key(c, 1, (9, -24, 6), (0, -4, 2), lens=26); cam_key(c, N, (8, -8, 5), (0, 14, 2), lens=26)

    elif name == "sign":
        night(exp=0.6)
        cyl(0.1, 2.4, (0.6, 0.6, 0.62), (0, 0, 1.2), verts=6)
        sign("NO ENGINE\nBRAKES", (0, 0, 2.5), size=(2.6, 0.1, 1.2), color=WHITE, tcol=RED, tsize=0.42)
        cr = empty("crayon", None, (0, -0.06, 1.25)); box((2.6, 0.04, 1.1), (0.98, 0.95, 0.85), (0, 0, 0), cr)
        text("we are sleeping.\ndon't you\nfucking dare", 0.24, (0.9, 0.2, 0.55), (0, -0.04, 0), cr, extrude=0.005)
        appear_at(cr, f(0.35))
        for k in range(6): ball((0.4, 0.4, 0.4), (0.9, 0.85, 0.3), (-4 + k * 1.6, 12, 0.4))
        caps3("THE SIGN SAYS", "NO ENGINE\nBRAKES", "IN CRAYON", (WHITE, RED, (0.9, 0.3, 0.6)), cuts=(0.15, 0.32))
        cam_key(c, 1, (0.5, -6.0, 2.2), (0, 0, 2.3), lens=30); cam_key(c, N, (0.2, -4.4, 1.9), (0, 0, 1.6), lens=32)

    elif name == "jake":
        night(exp=0.6)
        eng = empty("engine", None, (0, 0, 0)); box((2.6, 2.2, 1.4), (0.35, 0.35, 0.38), (0, 0, 0.7), eng)
        for k in range(6): cyl(0.18, 0.4, (0.5, 0.5, 0.55), (-1.0 + k * 0.4, 0, 1.55), eng, verts=8)
        box((2.8, 0.3, 2.2), (0.85, 0.1, 0.08), (0, 1.5, 2.2), eng, rot=(R(-30), 0, 0))
        J = jake((0.2, -0.4, 1.4), 0.5, None, 0)
        nm = sign("JAKE", (-0.4, -0.95, 1.2), size=(0.6, 0.05, 0.25), color=WHITE, tcol=RED, tsize=0.16)
        for j, fr in enumerate(range(f(0.6), N, 6)): K(J["root"], "location", fr, (0.2, -0.4, 1.4 + (0.08 if j % 2 else 0)))
        caps3("HIS JAKE BRAKE\nIS NAMED JAKE", "LIVES UNDER THE\nHOOD, BULLHORN", "WAITING ALL\nDAMN NIGHT", (WHITE, ORNG, YEL), cuts=(0.3, 0.62))
        cam_key(c, 1, (0.6, -4.5, 2.6), (0, 0, 1.6), lens=28); cam_key(c, N, (0.3, -3.0, 2.3), (0.1, -0.2, 1.8), lens=32)

    elif name == "whisper":
        reset(NIGHT); bpy.context.scene.view_settings.exposure = 0.6
        cab = empty("cab", None, (0, 0, 0)); box((5, 4, 0.2), (0.3, 0.3, 0.32), (0, 0, 0), cab); box((5, 0.2, 3), (0.5, 0.1, 0.08), (0, 1.8, 1.5), cab)
        box((3.5, 0.1, 1.6), (0.12, 0.14, 0.25), (0, 1.7, 2.2), cab)
        D = dale((0, 0, 0.2), 0); arms(D, 1, l=(60, -10), r=(60, 10))
        wh = cyl(0.3, 0.08, BLACK, (0, -0.7, 1.15), rot=(R(70), 0, 0), verts=16)
        talk(D, f(0.02), f(0.35), rate=6)
        b1 = bubble("jake, buddy,\nnot here.", (-1.0, -0.8, 2.7), col=INK, w=1.4, h=0.55, ts=0.15); appear_at(b1, f(0.05)); hide_from(b1, f(0.42))
        J = jake((1.0, -1.0, 1.6), 0.3, None, -20)
        b2 = bubble("ONE JOB, YOU\nPLAID COWARD.", (0.6, -1.3, 2.75), col=RED, w=1.5, h=0.55, ts=0.16); appear_at(b2, f(0.48))
        caps3("DALE WHISPERS", "JAKE, BUDDY,\nNOT HERE", "YOU PLAID\nCOWARD", (WHITE, YEL, RED), cuts=(0.2, 0.45))
        cam_key(c, 1, (0.4, -4.5, 2.6), (0.2, 0, 2.3), lens=28); cam_key(c, N, (0.8, -3.6, 2.6), (0.6, -0.5, 2.4), lens=30)

    elif name == "porch":
        night(exp=0.6); mountains()
        town(y0=10)
        g, w = house((0, 0, 0), 0, lit=False)
        box((5, 2.4, 0.3), (0.5, 0.35, 0.25), (0, -3.0, 0.15)); box((5, 0.1, 0.1), (0.5, 0.35, 0.25), (0, -4.1, 2.6))
        chair = empty("rock", None, (0.8, -2.8, 0.3)); box((0.9, 0.8, 0.1), BROWN, (0, 0, 0.45), chair); box((0.9, 0.1, 1.0), BROWN, (0, 0.4, 0.9), chair)
        G = granny((0.8, -2.8, 0.25), 0)
        K(G["hips"], "location", 1, (0, 0, 0.7)); arms(G, 1, l=(50, 10), r=(70, -10))
        bag = empty("bag", None, (1.6, -3.1, 0.3)); box((0.4, 0.4, 0.5), (0.9, 0.9, 0.8), (0, 0, 0.25), bag)
        for k in range(5): ball((0.12, 0.12, 0.12), [RED, YEL, (0.3, 0.8, 0.4)][k % 3], (-0.1 + k * 0.05, 0, 0.55 + (k % 2) * 0.05), bag)
        for j, fr in enumerate(range(1, N, 14)): K(chair, "rotation_euler", fr, (R(6 if j % 2 else -6), 0, 0))
        caps3("EVERY HOUSE\nIS DARK", "AN OLD LADY,\nA SLINGSHOT", "WAITING FOR\nSOME ASSHOLE", (WHITE, CURL, RED), cuts=(0.3, 0.62))
        cam_key(c, 1, (-3, -14, 4), (0, 0, 2), lens=26); cam_key(c, N, (-1.0, -7.0, 2.0), (0.8, -2.8, 1.3), lens=30)

    elif name == "hum":
        night(exp=0.6)
        g, w = house((0, 0, 0), 0, lit=False)
        box((5, 2.4, 0.3), (0.5, 0.35, 0.25), (0, -3.0, 0.15))
        bulb = box((0.25, 0.25, 0.3), DARKW, (-1.5, -1.9, 2.4)); bon = box((0.3, 0.3, 0.35), LIGHT, (-1.5, -1.92, 2.4)); appear_at(bon, f(0.78), pop=False)
        glow = ball((1.6, 0.2, 1.6), (0.9, 0.8, 0.4), (-1.5, -1.85, 2.0)); appear_at(glow, f(0.78), pop=False)
        G = granny((0.8, -2.8, 0.25), 0); K(G["hips"], "location", 1, (0, 0, 0.7)); expr(G, f(0.5), eyes="wide")
        hm = text("hmmmmm", 0.3, ORNG, (-1.8, -4, 3.5), extrude=0.02); appear_at(hm, f(0.05)); hide_from(hm, f(0.4))
        br = text("brap.", 0.4, ORNG, (-1.5, -4, 3.5), extrude=0.02); appear_at(br, f(0.42))
        K(G["neck"], "rotation_euler", f(0.45), (0, 0, 0)); K(G["neck"], "rotation_euler", f(0.55), (0, 0, R(-40)))
        caps3("JAKE STARTS\nHUMMING", "LOW. BRAP.", "PORCH LIGHT\nCLICKS ON", (ORNG, ORNG, LIGHT), cuts=(0.3, 0.62))
        cam_key(c, 1, (2.5, -8.5, 2.2), (0.2, -2.5, 1.8), lens=28); cam_key(c, N, (1.8, -6.8, 2.0), (0.4, -2.6, 1.6), lens=30)

    elif name == "rip":
        night(exp=0.6); mountains()
        hs = town(lit_at=f(0.15), y0=4)
        for i, g in enumerate(hs):
            hd = ball((0.6, 0.6, 0.6), (0.92, 0.62, 0.45), (0, 0, 2.6), g); K(hd, "location", 1, (0, 0, 2.0)); K(hd, "location", f(0.2) + i * 2, (0, 0, 3.6))
        bp = text("BRAAAAAP", 3.2, ORNG, (0, -2, 9), extrude=0.2)
        K(bp, "scale", 1, (0, 0, 0)); K(bp, "scale", f(0.08), (1.2, 1.2, 1.2)); K(bp, "scale", f(0.5), (1, 1, 1))
        caps3("JAKE LETS\nIT RIP", "THE WHOLE TOWN\nSITS STRAIGHT UP", "SAME GODDAMN\nTIME", (ORNG, WHITE, YEL), cuts=(0.25, 0.62))
        cam_key(c, 1, (0, -26, 6), (0, 6, 4), lens=26); cam_key(c, N, (0, -22, 5), (0, 6, 4), lens=26)
        shake(None, f(0.05), f(0.4), amp=0.12)

    elif name == "volcano":
        night(exp=0.6); mountains(y=90)
        V, eyes, m = volcano((0, 40, 0), 1.0)
        for e in eyes: K(e, "scale", 1, (3.2, 0.4, 0.15)); K(e, "scale", f(0.45), (3.2, 0.4, 0.15)); K(e, "scale", f(0.5), (3.2, 0.4, 1.6))
        puff((0, 40, 27), f(0.5), n=10, col=(0.4, 0.38, 0.4), size=4, rise=10, gap=5)
        sparks(f(0.55), N, (0, 40, 27), n=24, color=LAVA, spread=8, size=0.6)
        zz = text("ZZZ...", 3, WHITE, (6, 22, 30), extrude=0.1); hide_from(zz, f(0.4))
        nk = text("9,000 YEARS", 2.2, YEL, (0, 20, 30), extrude=0.1); appear_at(nk, f(0.15)); hide_from(nk, f(0.45))
        caps3("BOUNCES OFF\nTHE MOUNTAINS", "WAKES UP\nA VOLCANO", "CRANKY AS HELL", (WHITE, LAVA, RED), cuts=(0.3, 0.6))
        cam_key(c, 1, (0, -30, 8), (0, 40, 16), lens=28); cam_key(c, N, (0, -22, 6), (0, 40, 18), lens=28)
        shake(None, f(0.5), f(0.7), amp=0.1)

    elif name == "point":
        night(exp=0.6)
        V, eyes, m = volcano((0, 60, 0), 1.0); mouth_go(m, f(0.05), f(0.4), rate=5, amt=4)
        b = bubble("WHO THE FUCK IS\nMAKING THAT RACKET", (0, 44, 40), col=RED, w=22, h=6, ts=2.2); appear_at(b, f(0.08))
        D = dale((0, -2, 0), 0); expr(D, f(0.55), eyes="wide")
        rnd = random.Random(2)
        for k in range(8):
            a = -1.3 + k * 0.37; x = math.sin(a) * 5; y = -2 + math.cos(a) * 3.5 + 1.5
            P = person(f"town{k}", shirt=PJ if k % 2 else (0.95, 0.75, 0.7), pants=PJ, belly=k % 3 == 0, mustache=k % 2 == 0, hat=None, hair=rnd.choice([(0.85, 0.85, 0.85), BROWN]))
            P["root"].location = (x, y, 0); face(P, math.degrees(math.atan2(x - 0, -(y + 2))) * -1 + 180 if False else 0)
            P["root"].rotation_euler = (0, 0, math.atan2(-(x), (y + 2)) + math.pi)
            arms(P, f(0.55) + k, r=(85, 0))
        caps3("WHO THE FUCK IS\nMAKING THAT RACKET", "EVERY FINGER\nIN TOWN", "POINTS AT DALE", (LAVA, WHITE, YEL), cuts=(0.42, 0.62))
        cam_key(c, 1, (0, -9, 2), (0, 30, 14), lens=24); cam_key(c, f(0.5), (0, -9, 2), (0, 30, 14), lens=24, kind="CONSTANT")
        cam_key(c, f(0.5) + 1, (4, -10, 4), (0, -1, 1.6), lens=26); cam_key(c, N, (3, -8, 3.4), (0, -1, 1.6), lens=28)

    elif name == "llama":
        night(exp=0.6)
        rd = box((7, 120, 0.05), (0.25, 0.25, 0.27), (0, 0, 0.03))
        D = dale((-1.4, 0, 0), 0); arms(D, f(0.05), r=(80, -60)); talk(D, f(0.02), f(0.25))
        nt = text("NO TRUCK", 0.6, WHITE, (2.5, 3, 3.2), extrude=0.03); appear_at(nt, f(0.3)); hide_from(nt, f(0.48))
        L, hd = llama((2.2, 4, 0), 0, 1.0)
        K(L, "location", 1, (2.2, 30, 0)); K(L, "location", f(0.48), (2.2, 30, 0)); K(L, "location", f(0.62), (2.2, 2.5, 0))
        K(hd, "rotation_euler", f(0.7), (0, 0, 0)); K(hd, "rotation_euler", f(0.75), (0, 0, R(-35)))
        ang = text("PISSED", 0.45, RED, (2.2, 2.5, 3.8), extrude=0.03); appear_at(ang, f(0.8))
        caps3("IT WAS THE\nTRUCK BEHIND HIM", "THERE IS\nNO TRUCK", "A LLAMA\nON A MOPED", (WHITE, YEL, LLAMA), cuts=(0.28, 0.5))
        cam_key(c, 1, (0.4, -7, 2.4), (0.4, 2, 1.8), lens=26); cam_key(c, N, (0.8, -6, 2.2), (1.2, 2, 1.8), lens=28)

    elif name == "hike":
        night(exp=0.6)
        V, eyes, m = volcano((0, 30, 0), 0.9)
        for e in eyes: e.scale = (3.2, 0.4, 0.15)
        D = dale((0, 0, 0), 180); walk(D, 1, N, (0, -2, 0), (0, 5, 2.0), step=8)
        th = empty("thermos", D["hands"][1], (0, 0, 0)); cyl(0.12, 0.5, (0.2, 0.5, 0.3), (0, 0, -0.1), th, verts=8)
        fg = box((0.5, 0.15, 0.15), FIG, (0, 0, -0.1), D["hands"][0])
        slope = box((8, 40, 1), ROCK, (0, 20, -0.5), rot=(R(14), 0, 0))
        caps3("DALE HIKES\nUP THE VOLCANO", "COFFEE AND\nFIG NEWTONS", "A LONG-ASS WALK", (WHITE, FIG, YEL), cuts=(0.3, 0.62))
        cam_key(c, 1, (4, -6, 2.5), (0, 2, 2), lens=24); cam_key(c, N, (4, -2, 4.0), (0, 8, 3), lens=24)

    elif name == "eats":
        night(exp=0.6)
        V, eyes, m = volcano((0, 34, 0), 1.0)
        D = dale((-2, 15, 12.5), -10)
        pk = empty("figs", None, (-1.4, 15.5, 14)); box((0.6, 0.2, 0.2), FIG, (0, 0, 0), pk)
        K(pk, "location", f(0.1), (-1.4, 15.5, 14)); K(pk, "location", f(0.22), (0, 18.4, 10.5)); hide_from(pk, f(0.23))
        mouth_go(m, f(0.2), f(0.4), rate=4, amt=4)
        sparks(f(0.42), f(0.6), (0, 18.4, 10.5), n=12, color=LAVA, spread=3, size=0.4)
        bp = text("BURP", 1.4, LAVA, (3, 16, 16), extrude=0.08); appear_at(bp, f(0.42)); hide_from(bp, f(0.6))
        eh = bubble("EH, I WAS\nUP ANYWAY.", (-1.0, 16, 18.5), col=INK, w=6, h=2.6, ts=0.75); appear_at(eh, f(0.6))
        for e in eyes: K(e, "scale", 1, (3.2, 0.4, 1.6)); K(e, "scale", f(0.82), (3.2, 0.4, 1.6)); K(e, "scale", f(0.86), (3.2, 0.4, 0.15))
        zz = text("ZZZ", 2.4, WHITE, (-5, 18, 22), extrude=0.08); appear_at(zz, f(0.86))
        caps3("EATS THE\nFIG NEWTONS", "BURPS A\nLITTLE LAVA", "BACK TO SLEEP", (FIG, LAVA, WHITE), cuts=(0.3, 0.6))
        cam_key(c, 1, (-6, 2, 12), (0, 18, 14), lens=26); cam_key(c, N, (-5, 4, 12), (0, 18, 14), lens=26)

    elif name == "pancakes":
        night(bg=(0.12, 0.13, 0.25), exp=0.62); town(y0=12)
        t = semi((0, 3, 0), 0, label="DRYWALL")
        G = granny((1.8, -1.0, 0), 140)
        sp = empty("spat", G["hands"][1], (0, -0.1, -0.1)); box((0.06, 0.06, 0.5), BLACK, (0, 0, 0.1), sp); box((0.3, 0.3, 0.03), (0.6, 0.6, 0.62), (0, -0.1, -0.15), sp)
        for j, fr in enumerate(range(1, N, 10)): arms(G, fr, r=(90 if j % 2 else 50, -10))
        for k in range(5):
            pc = cyl(0.3, 0.06, (0.85, 0.6, 0.3), (-0.8 + k * 0.4, 1.0, 2.1), verts=12)
            K(pc, "location", f(0.1) + k * 9, (-0.8 + k * 0.4, 1.0, 2.1)); K(pc, "location", f(0.1) + k * 9 + 4, (-0.8 + k * 0.4, 1.0, 2.9)); K(pc, "location", f(0.1) + k * 9 + 8, (-0.8 + k * 0.4, 1.0, 2.1))
        puff((0, 1.0, 2.2), 1, n=10, col=(0.7, 0.7, 0.72), size=0.4, gap=8)
        for k in range(5):
            P = person(f"n{k}", shirt=PJ if k % 2 else (0.95, 0.75, 0.7), pants=PJ, belly=k % 2 == 0, mustache=k % 2 == 0, hat=None)
            P["root"].location = (-4 + k * 1.6 + (0.8 if k > 1 else 0), -2.5 - (k % 2), 0); face(P, 0)
            pl = cyl(0.3, 0.04, WHITE, (0, -0.2, 0), P["hands"][1], verts=12)
        caps3("BACK IN TOWN", "PANCAKES ON\nDALE'S HOOD", "HOT AS SHIT", (WHITE, (0.85, 0.6, 0.3), RED), cuts=(0.2, 0.6))
        cam_key(c, 1, (5, -9, 6.5), (0, 0.5, 1.8), lens=24); cam_key(c, N, (3.5, -7.5, 6), (0, 0.8, 1.8), lens=26)

    elif name == "autographs":
        night(bg=(0.12, 0.13, 0.25), exp=0.62)
        t = semi((0, 3, 0), 0, label="DRYWALL")
        J = jake((0, 0.15, 2.05), 0.5, None, 0)
        shades = box((0.6, 0.05, 0.15), BLACK, (0, -0.42, 0.42), J["neck"])
        for k in range(6): K_ = kid(f"kid{k}", (-1.8 + k * 0.7, -1.8 - (k % 2) * 0.5, 0), 180, seed=k)
        for k in range(4):
            fl = box((0.4, 0.05, 0.3), WHITE, (random.Random(k).uniform(-2.5, 2.5), -1.5, 2.2 + k * 0.2)); appear_at(fl, f(0.3) + k * 8); hide_from(fl, f(0.3) + k * 8 + 4)
        au = bubble("TO MY #1 FAN\n- JAKE", (1.3, -0.5, 2.9), col=INK, w=1.6, h=0.6, ts=0.16); appear_at(au, f(0.2))
        caps3("JAKE SIGNS\nAUTOGRAPHS", "KIDS IN\nPAJAMAS", "DID FUCK-ALL", (ORNG, PJ, RED), cuts=(0.3, 0.6))
        cam_key(c, 1, (2.0, -5.5, 4.2), (0, 0, 2.2), lens=26); cam_key(c, N, (1.2, -4.2, 3.8), (0, 0.2, 2.4), lens=28)

    elif name == "sunrise":
        night(bg=DAWN, exp=0.68, ground=(0.45, 0.38, 0.28)); mountains(col=(0.45, 0.35, 0.45)); town(y0=10)
        sun = ball((6, 6, 6), (1, 0.75, 0.3), (20, 85, 2)); K(sun, "location", 1, (20, 85, 0)); K(sun, "location", N, (20, 85, 8))
        rd = box((7, 160, 0.05), (0.3, 0.3, 0.32), (0, 0, 0.03), rot=(0, 0, R(90)))
        t = semi((0, 0, 0), 90, label="DALE FREIGHT"); K(t, "location", 1, (6, 0, 0), "LINEAR"); K(t, "location", N, (-16, 0, 0), "LINEAR")
        G = granny((-2, -5, 0), 0)
        for j, fr in enumerate(range(f(0.5), N, 8)): arms(G, fr, r=(150, -30 if j % 2 else 10))
        sh = text("shhh", 0.6, WHITE, (0, -2, 5.5), extrude=0.02); appear_at(sh, f(0.2))
        caps3("AT SUNRISE", "QUIET AS A\nCHURCH MOUSE", "WAVES HIM OFF\nWITH THE SLINGSHOT", (DAWN, WHITE, CURL), cuts=(0.2, 0.55))
        cam_key(c, 1, (2, -16, 3.5), (0, 0, 2), lens=24); cam_key(c, N, (-2, -15, 3.0), (-6, 0, 2), lens=24)

    elif name == "dispatch":
        reset((0.98, 0.8, 0.55)); bpy.context.scene.view_settings.exposure = 0.68
        cab = empty("cab", None, (0, 0, 0)); box((5, 4, 0.2), (0.3, 0.3, 0.32), (0, 0, 0), cab); box((5, 0.2, 3), (0.5, 0.1, 0.08), (0, 1.8, 1.5), cab)
        box((3.5, 0.1, 1.6), (0.98, 0.8, 0.55), (0, 1.7, 2.2), cab)
        D = dale((0, 0, 0.2), 0); arms(D, 1, l=(60, -10), r=(60, 10))
        radio = empty("radio", None, (1.6, -0.6, 2.0)); box((0.6, 0.3, 0.3), BLACK, (0, 0, 0), radio)
        for k in range(4): box((0.04, 0.05, 0.15), (0.4, 1, 0.4), (-0.18 + k * 0.1, -0.16, 0), radio)
        lns = ["DRYWALL", "BACK THE\nOTHER WAY", "OVER THE HILL", "2 A.M."]
        for i, l in enumerate(lns):
            tt = bubble(l, (0.6, -1.3, 2.6), col=RED if i == 3 else INK, w=1.4, h=0.55, ts=0.18); appear_at(tt, f(0.15 + i * 0.2))
            if i < 3: hide_from(tt, f(0.35 + i * 0.2))
        expr(D, f(0.75), eyes="wide", mouth="open")
        caps3("DISPATCH\nCALLS", "DRYWALL,\nBACK THE OTHER WAY", "TWO IN\nTHE MORNING", (WHITE, DRYW, YEL), cuts=(0.2, 0.62))
        cam_key(c, 1, (0.4, -4.5, 2.6), (0.4, 0, 2.3), lens=28); cam_key(c, N, (0.6, -3.6, 2.6), (0.6, -0.4, 2.4), lens=30)

    h.finalize_caps()
    bpy.context.scene.frame_set(1)
    return N


if __name__ == "__main__":
    k = int(sys.argv[1]); N = int(sys.argv[2]); out = sys.argv[3]
    build(SHOTS[k][1], N)
    from kit import render_frames
    render_frames(out, N)
