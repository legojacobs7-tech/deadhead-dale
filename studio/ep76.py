"""Episode 76: The Bird Count (random pick 2026-12-24-B)."""
import sys, random, math
sys.path.insert(0, "/home/claude/deadhead-dale/studio")

S = [l for l in '''Dale's at the Christmas bird count at a wildlife refuge outside Socorro, New Mexico, at five in the goddamn morning, with a clipboard and borrowed binoculars.
The team leader is Bev, who has four-thousand-dollar binoculars and a life list longer than the damn phone book.
Fifty thousand sandhill cranes lift off the pond at once, and every one of them looks Dale dead in the eye and says, don't you fucking dare count me, fatso.
Dale counts them anyway, one at a time, and at crane four thousand and six, one of them swaps hats with another one, the cheating little shit.
Then Bev hears a rustle in the bushes, whispers "lifer," and nearly passes out from pure goddamn joy.
It's a tiny yellow bird nobody's seen in New Mexico in a hundred years, and it's wearing sunglasses, like it's too damn cool to be counted.
The bird says, you saw nothing, pal, and tucks a twenty in Dale's pocket, the bribing little bastard.
A rival team from Albuquerque rolls up in matching vests with a spotting scope the size of a cannon, the smug khaki pricks.
Bev cracks her knuckles and says this bird is ours, and the Albuquerque guy says over my dead body, and Bev says, fine.
Then the cranes grab Dale by the plaid and haul him two hundred miles south, honking like assholes the whole way.
They drop him in a field in Mexico where the birds are doing their own count, and the birds are counting people.
A heron with a clipboard writes it down: one large trucker, red cap, mustache, dumb as shit, first one ever seen here.
Every bird in the field loses its damn mind, and a roadrunner takes forty pictures of Dale's belly.
The yellow bird in sunglasses flies down and carries Dale home by the cap, because the son of a gun owes him for that twenty.
Back at the refuge, the final tally goes in: fifty thousand cranes, one yellow bird in sunglasses, and Bev with a black eye and a smile.
The bird-count committee rejects the yellow bird because nobody got a photo, the paperwork-loving bastards.
Bev cries into her binoculars, and fifty thousand cranes laugh at her like a stadium of dickheads.
Next December, Bev calls at 4:30 AM and says, grab the clipboard, Dale, the cranes are back on the pond.'''.split("\n")]

SHOTS = list(enumerate(['refuge', 'bev', 'liftoff', 'count', 'rustle', 'yellowbird', 'bribe', 'rivals', 'standoff',
                        'haul', 'mexico', 'heron', 'frenzy', 'carry', 'tally', 'committee', 'laugh', 'phone']))

SFX = {"refuge": [(0.05, "westwind", 0.5), (0.5, "prairiechirp", 0.35)],
       "bev": [(0.45, "pageflip", 0.6)],
       "liftoff": [(0.02, "craneflock", 0.9)],
       "count": [(0.05, "tallyclick", 0.7), (0.72, "slide", 0.35)],
       "rustle": [(0.05, "bushchirp", 0.8), (0.75, "gasp", 0.35)],
       "yellowbird": [(0.55, "tada", 0.35)],
       "bribe": [(0.55, "pocket", 0.6)],
       "rivals": [(0.1, "trailerroll", 0.6)],
       "standoff": [(0.05, "kneepop", 0.6), (0.88, "punch", 0.6)],
       "haul": [(0.02, "craneflock", 0.7), (0.35, "highwaywind", 0.4), (0.05, "whoosh", 0.3)],
       "mexico": [(0.1, "mariachi", 0.45)],
       "heron": [(0.2, "pageflip", 0.5), (0.8, "rimshot", 0.35)],
       "frenzy": [(0.05, "flock", 0.5), (0.45, "photoburst", 0.8)],
       "carry": [(0.05, "whoosh", 0.35), (0.3, "windmachine", 0.4)],
       "tally": [(0.6, "applause", 0.4)],
       "committee": [(0.55, "stamp", 0.7), (0.85, "trombone", 0.3)],
       "laugh": [(0.05, "sob", 0.4), (0.3, "cranelaugh", 0.8)],
       "phone": [(0.1, "ring", 0.6), (0.8, "craneflock", 0.4)]}

INK = (0.08, 0.08, 0.1); RED = (0.85, 0.1, 0.08); YEL = (0.98, 0.82, 0.15); ORNG = (0.95, 0.5, 0.1)
DAWN = (0.98, 0.72, 0.55); DIRT = (0.72, 0.6, 0.42); POND = (0.35, 0.55, 0.75); SAGE = (0.45, 0.55, 0.35)
CRANE = (0.62, 0.62, 0.66); CROWN = (0.85, 0.12, 0.1); VEST = (0.3, 0.42, 0.25); KHAKI = (0.78, 0.7, 0.5)
MONEY = (0.45, 0.7, 0.4); GRASS = (0.5, 0.7, 0.3); HERON = (0.45, 0.55, 0.7); BEVH = (0.8, 0.8, 0.82)


def build(name, N):
    import bpy
    from kit import (reset, person, cam_key, arms, walk, expr, talk, face, hide_from, K, box, ball, cyl, cone, plane, text, empty,
                     R, WHITE, BLACK, SKIN, BROWN, MOUTH, sign, confetti, shake, cry)
    from common import tools
    h = tools(N); f = h.f; appear_at = h.appear_at; caps3 = h.caps3; mouth_go = h.mouth_go; facebits = h.facebits
    hop = h.hop; puff = h.puff; sparks = h.sparks; bubble = h.bubble; drips = h.drips; c = None

    def dale(loc, rot=0, s=1.0, tears=False):
        D = person("dale", tears=tears); D["root"].location = loc; D["root"].scale = (s,) * 3; face(D, rot); return D

    def binoc(parent, loc=(0, 0, 0), s=1.0, col=BLACK):
        g = empty("binoc", parent, loc); g.scale = (s,) * 3
        for x in (-0.09, 0.09): cyl(0.07, 0.25, col, (x, 0, 0), g, rot=(R(90), 0, 0), verts=8)
        box((0.1, 0.08, 0.06), col, (0, 0, 0), g); return g

    def clipboard(parent, loc=(0, 0, 0), s=1.0, label=None, ts=0.06):
        g = empty("clip", parent, loc); g.scale = (s,) * 3
        box((0.4, 0.04, 0.55), (0.6, 0.45, 0.3), (0, 0, 0), g); box((0.33, 0.05, 0.45), WHITE, (0, -0.01, -0.03), g)
        box((0.14, 0.06, 0.05), (0.7, 0.7, 0.72), (0, -0.01, 0.26), g)
        if label: text(label, ts, INK, (0, -0.045, -0.03), g, extrude=0.003)
        return g

    def bev(loc, rot=0, black_eye=False):
        B = person("bev", shirt=(0.75, 0.55, 0.35), pants=KHAKI, hat=None, belly=False, mustache=False, hair=BEVH, tears=True)
        box((0.86, 0.6, 0.6), VEST, (0, -0.02, 0.45), B["torso"])
        bn = binoc(B["neck"], (0, -0.5, -0.15), 1.5)
        if black_eye: box((0.2, 0.03, 0.2), (0.3, 0.15, 0.4), (0.15, -0.395, 0.4), B["neck"])
        B["root"].location = loc; face(B, rot); B["binoc"] = bn; return B

    def refuge(sky=DAWN, exp=0.6, pond=True):
        reset(sky); bpy.context.scene.view_settings.exposure = exp
        plane((300, 300), DIRT)
        if pond: plane((40, 14), POND, (0, 14, 0.02))
        rnd = random.Random(7)
        for k in range(9): cone(rnd.uniform(10, 18), 0, rnd.uniform(6, 12), (0.55, 0.45, 0.5), (-80 + k * 20, 90, 0), verts=5)
        for k in range(22):
            x, y = rnd.uniform(-20, 20), rnd.uniform(-6, 6)
            if abs(x) < 3 and y < 2: continue
            ball((rnd.uniform(0.8, 1.4), rnd.uniform(0.8, 1.4), 0.7), SAGE, (x, y, 0.3))
        ball((14, 14, 14), (1.0, 0.85, 0.5), (30, 150, 6))
        sign("BOSQUE DEL APACHE\nWILDLIFE REFUGE", (7, 3, 1.6), size=(3.6, 0.12, 1.1), color=(0.45, 0.3, 0.15), tcol=YEL, tsize=0.33)
        cyl(0.07, 1.2, (0.45, 0.3, 0.15), (6, 3, 0.6)); cyl(0.07, 1.2, (0.45, 0.3, 0.15), (8, 3, 0.6))

    def crane(loc, rot=0, s=1.0, hat=None, parent=None):
        g = empty("crane", parent, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s,) * 3
        for x in (-0.12, 0.12): cyl(0.03, 1.3, BLACK, (x, 0, 0.65), g, verts=5)
        body = empty("cb", g, (0, 0, 1.5)); ball((0.6, 1.0, 0.55), CRANE, (0, 0.1, 0), body)
        box((0.4, 0.4, 0.3), (0.5, 0.5, 0.55), (0, 0.6, -0.05), body)
        wings = []
        for x in (-1, 1):
            w = empty("wing", body, (x * 0.28, 0.1, 0.1)); box((0.9, 0.6, 0.06), CRANE, (x * 0.45, 0, 0), w); wings.append(w)
        nk = empty("cn", body, (0, -0.35, 0.2))
        for k in range(6): ball((0.16, 0.16, 0.2), CRANE, (0, -0.02 * k, 0.14 * k), nk)
        hd = empty("ch", nk, (0, -0.12, 0.95)); ball((0.26, 0.3, 0.26), (0.9, 0.9, 0.9), (0, 0, 0), hd)
        box((0.2, 0.2, 0.06), CROWN, (0, -0.05, 0.12), hd)
        cone(0.05, 0.01, 0.45, (0.2, 0.2, 0.2), (0, -0.33, -0.02), hd, rot=(R(-90), 0, 0), verts=5)
        eyes = [box((0.05, 0.04, 0.06), BLACK, (x, -0.13, 0.04), hd) for x in (-0.08, 0.08)]
        hh = None
        if hat == "cowboy":
            hh = empty("hat", hd, (0, 0, 0.18)); cyl(0.3, 0.03, (0.5, 0.3, 0.12), (0, 0, 0), hh, verts=10); cyl(0.15, 0.2, (0.5, 0.3, 0.12), (0, 0, 0.1), hh, verts=10)
        elif hat == "beanie":
            hh = empty("hat", hd, (0, 0, 0.16)); ball((0.3, 0.3, 0.2), (0.2, 0.45, 0.85), (0, 0, 0), hh); ball((0.1, 0.1, 0.1), WHITE, (0, 0, 0.12), hh)
        return dict(root=g, body=body, wings=wings, neck=nk, head=hd, hat=hh)

    def flap(C, f0, f1, rate=4, amp=45):
        for j, fr in enumerate(range(f0, f1, rate)):
            a = amp if j % 2 else -amp * 0.4
            K(C["wings"][0], "rotation_euler", fr, (0, R(-a), 0)); K(C["wings"][1], "rotation_euler", fr, (0, R(a), 0))

    def yellow(loc, s=1.0, parent=None, rot=0):
        g = empty("ybird", parent, loc); g.scale = (s,) * 3; g.rotation_euler = (0, 0, R(rot))
        ball((0.4, 0.45, 0.38), YEL, (0, 0, 0.25), g); ball((0.3, 0.3, 0.3), YEL, (0, -0.15, 0.52), g)
        cone(0.06, 0.0, 0.15, ORNG, (0, -0.33, 0.5), g, rot=(R(90), 0, 0), verts=5)
        box((0.36, 0.05, 0.09), BLACK, (0, -0.29, 0.57), g)
        for x in (-1, 1): box((0.05, 0.08, 0.02), BLACK, (x * 0.17, -0.25, 0.58), g)
        ws = []
        for x in (-1, 1): w = empty("yw", g, (x * 0.2, 0, 0.3)); box((0.25, 0.22, 0.05), (0.9, 0.7, 0.1), (x * 0.12, 0, 0), w); ws.append(w)
        box((0.1, 0.2, 0.05), (0.85, 0.65, 0.1), (0, 0.25, 0.2), g)
        m = box((0.1, 0.03, 0.03), MOUTH, (0, -0.31, 0.44), g); m["_s"] = (0.1, 0.03, 0.03)
        return g, ws, m

    def yflap(ws, f0, f1, rate=2):
        for j, fr in enumerate(range(f0, f1, rate)):
            a = 60 if j % 2 else -20
            K(ws[0], "rotation_euler", fr, (0, R(-a), 0)); K(ws[1], "rotation_euler", fr, (0, R(a), 0))

    def heron(loc, rot=0, s=1.0):
        C = crane(loc, rot, s)
        return C

    def field_mx():
        reset((0.55, 0.78, 0.98)); bpy.context.scene.view_settings.exposure = 0.62
        plane((300, 300), GRASS)
        rnd = random.Random(3)
        for k in range(30): cyl(0.15, rnd.uniform(1, 2.5), (0.3, 0.6, 0.3), (rnd.uniform(-25, 25), rnd.uniform(8, 40), 0.6), verts=6)
        for k in range(6): cone(rnd.uniform(12, 20), 0, rnd.uniform(10, 18), (0.4, 0.5, 0.45), (-60 + k * 25, 100, 0), verts=5)
        sign("MÉXICO", (-6, 6, 2), size=(2.6, 0.12, 0.8), color=(0.1, 0.5, 0.25), tcol=WHITE, tsize=0.5); cyl(0.08, 1.6, (0.4, 0.3, 0.2), (-6, 6, 0.8))

    def birds_field(n=14, seed=4, f0=1, f1=None, hopping=False):
        rnd = random.Random(seed); out = []
        cols = [(0.3, 0.45, 0.8), (0.85, 0.3, 0.2), (0.2, 0.6, 0.4), (0.95, 0.75, 0.2), (0.6, 0.35, 0.7), WHITE]
        for k in range(n):
            g = empty("fb", None, (rnd.uniform(-6, 6), rnd.uniform(-1, 6), 0)); g.scale = (rnd.uniform(0.9, 1.4),) * 3
            col = rnd.choice(cols); ball((0.4, 0.5, 0.4), col, (0, 0, 0.3), g); ball((0.28, 0.28, 0.28), col, (0, -0.22, 0.58), g)
            cone(0.07, 0.0, 0.2, ORNG, (0, -0.4, 0.58), g, rot=(R(90), 0, 0), verts=5)
            for x in (-0.07, 0.07): box((0.05, 0.03, 0.06), BLACK, (x, -0.36, 0.64), g)
            for x in (-0.08, 0.08): cyl(0.02, 0.2, ORNG, (x, 0, 0.08), g, verts=4)
            if k % 3 == 0: clipboard(g, (0.22, -0.3, 0.35), 0.5)
            g.rotation_euler = (0, 0, R(rnd.uniform(-30, 30)))
            if hopping: hop(g, f0, f1 or N, h=0.35, rate=rnd.choice([4, 5, 6]), phase=rnd.randint(0, 4))
            out.append(g)
        return out

    def flyover(D, f0, f1):
        """sky backdrop with ground streaming below for flight shots"""
        reset((0.6, 0.8, 0.98)); bpy.context.scene.view_settings.exposure = 0.62
        gr = empty("ground", None, (0, 0, -40)); plane((600, 600), DIRT, (0, 0, 0), parent=gr)
        rnd = random.Random(9)
        for k in range(60): ball((rnd.uniform(2, 5),) * 2 + (1.0,), SAGE, (rnd.uniform(-120, 120), rnd.uniform(-120, 120), 0.4), gr)
        for k in range(10): cone(rnd.uniform(10, 16), 0, rnd.uniform(8, 14), (0.6, 0.48, 0.45), (rnd.uniform(-150, 150), rnd.uniform(-150, 150), 0), gr, verts=5)
        K(gr, "location", f0, (0, 0, -40), "LINEAR"); K(gr, "location", f1, (0, -160, -40), "LINEAR")
        for k in range(6):
            cl = empty("cloud", None, (rnd.uniform(-12, 12), rnd.uniform(5, 30), rnd.uniform(-2, 8)))
            for j in range(3): ball((2.2, 1.4, 1.0), WHITE, (j * 1.4 - 1.4, 0, rnd.uniform(-0.2, 0.3)), cl)
            K(cl, "location", f0, cl.location.copy(), "LINEAR"); K(cl, "location", f1, (cl.location[0], cl.location[1] - 30, cl.location[2]), "LINEAR")

    # ------------------------------------------------------------ shots
    if name == "refuge":
        refuge(); D = dale((0, 0, 0), -15)
        clipboard(D["hands"][1], (0, -0.2, 0.1), 0.9); arms(D, 1, r=(50, 10), l=(150, -15))
        binoc(D["hands"][0], (0.1, -0.15, 0.1), 0.9)
        rnd = random.Random(2)
        for k in range(14): crane((rnd.uniform(-10, 10), rnd.uniform(9, 18), 0), rnd.uniform(-40, 40), 0.9)
        clk = sign("5:00 AM", (-2.2, -0.6, 3.6), size=(1.5, 0.1, 0.55), color=INK, tcol=RED, tsize=0.36); appear_at(clk, f(0.45))
        caps3("SOCORRO,\nNEW MEXICO", "FIVE IN THE\nGODDAMN MORNING", "CLIPBOARD +\nBORROWED BINOCULARS", (WHITE, YEL, ORNG), cuts=(0.3, 0.62))
        cam_key(c, 1, (2, -11, 3.6), (0, 6, 1.8), lens=24); cam_key(c, N, (1.0, -7.2, 2.8), (0, 2, 2.0), lens=26)

    elif name == "bev":
        refuge(pond=True); B = bev((0, 0, 0), -10); D = dale((2.2, 0.6, 0), -30)
        clipboard(D["hands"][1], (0, -0.2, 0.1), 0.9); arms(D, 1, r=(50, 10))
        K(B["binoc"], "location", 1, (0, -0.5, -0.15)); K(B["binoc"], "location", f(0.15), (0, -0.55, 0.35))
        tag = sign("$4,000", (-1.3, -0.6, 2.5), size=(1.2, 0.08, 0.45), color=WHITE, tcol=(0.2, 0.6, 0.2), tsize=0.32); appear_at(tag, f(0.2))
        scroll = empty("scroll", B["hands"][1], (0, -0.2, 0)); arms(B, 1, r=(40, 10))
        pap = box((0.5, 0.02, 1.0), (0.98, 0.96, 0.9), (0, 0, -0.5), scroll)
        K(pap, "scale", 1, (1, 1, 0.01)); K(pap, "scale", f(0.45), (1, 1, 0.01)); K(pap, "scale", N, (1, 1, 9))
        K(pap, "location", f(0.45), (0, 0, 0)); K(pap, "location", N, (0, 0, -4.5))
        ll = text("LIFE LIST", 0.12, INK, (0, -0.25, 0.25), scroll, extrude=0.005); appear_at(ll, f(0.45))
        pb = sign("PHONE\nBOOK", (-2.4, 0.2, 0.35), size=(0.6, 0.6, 0.7), color=(0.95, 0.85, 0.2), tcol=INK, tsize=0.15); appear_at(pb, f(0.6))
        caps3("TEAM LEADER:\nBEV", "FOUR-THOUSAND-DOLLAR\nBINOCULARS", "LONGER THAN THE\nDAMN PHONE BOOK", (BEVH, (0.4, 0.85, 0.4), YEL), cuts=(0.2, 0.5))
        cam_key(c, 1, (0.6, -5.5, 2.6), (0, 0, 2.0), lens=28); cam_key(c, f(0.5), (0.3, -5.0, 2.4), (0, 0, 1.9), lens=30)
        cam_key(c, N, (-0.8, -6.5, 1.6), (-0.6, 0, 0.8), lens=26)

    elif name == "liftoff":
        refuge(); rnd = random.Random(5); cs = []
        for k in range(40):
            x, y = rnd.uniform(-14, 14), rnd.uniform(8, 20); C = crane((x, y, 0), rnd.uniform(-20, 20) + 180 * 0, rnd.uniform(0.8, 1.1))
            t0 = f(0.03) + rnd.randint(0, int(N * 0.25))
            K(C["root"], "location", t0, (x, y, 0)); K(C["root"], "location", t0 + int(N * 0.35), (x * 0.6, y - 6, rnd.uniform(5, 9)))
            flap(C, t0, N, rate=4); cs.append(C)
        hero = crane((0.4, 2.6, 0), 0, 1.0)
        flap(hero, f(0.5), N, rate=4, amp=30)
        for e in hero["head"].children:
            pass
        br = [box((0.12, 0.03, 0.03), BLACK, (x * 0.08, -0.15, 0.1), hero["head"], rot=(0, R(x * -25), 0)) for x in (-1, 1)]
        for o in br: appear_at(o, f(0.45))
        D = dale((0.4, -2.0, 0), 180); clipboard(D["hands"][1], (0, -0.2, 0.1), 0.9)
        caps3("50,000\nSANDHILL CRANES", "DEAD IN\nTHE EYE", "DON'T YOU\nFUCKING DARE\nCOUNT ME, FATSO", (WHITE, YEL, RED), cuts=(0.33, 0.55))
        cam_key(c, 1, (0, -10, 3), (0, 10, 3), lens=22); cam_key(c, f(0.42), (0.5, -6, 3.5), (0.5, 8, 4.5), lens=22)
        cam_key(c, f(0.43), (1.1, -0.2, 2.75), (0.4, 2.4, 2.6), lens=34, kind="CONSTANT"); cam_key(c, N, (1.0, 0.1, 2.75), (0.4, 2.4, 2.65), lens=36)

    elif name == "count":
        refuge(); D = dale((0, 0, 0), 180)
        tc = empty("tally", D["hands"][1], (0, -0.1, 0)); cyl(0.12, 0.08, (0.7, 0.7, 0.72), (0, 0, 0), tc, rot=(R(90), 0, 0), verts=12)
        arms(D, 1, r=(70, 10))
        nums = ["1", "2", "3", "...", "4,005", "4,006"]
        for k, s_ in enumerate(nums):
            t = text(s_, 0.5, YEL, (0, 3.2, 4.4), extrude=0.03)
            a = f(0.05 + k * 0.08); appear_at(t, a)
            if k < len(nums) - 1: hide_from(t, f(0.05 + (k + 1) * 0.08))
        c1 = crane((-1.2, 6, 3.5), 180, 1.0); c2 = crane((1.2, 6, 3.5), 180, 1.0)
        flap(c1, 1, N, rate=5, amp=25); flap(c2, 1, N, rate=5, amp=25)
        hA = empty("hatA", None, (-1.2, 6.47, 6.35)); cyl(0.3, 0.03, (0.5, 0.3, 0.12), (0, 0, 0), hA, verts=10); cyl(0.15, 0.2, (0.5, 0.3, 0.12), (0, 0, 0.1), hA, verts=10)
        hB = empty("hatB", None, (1.2, 6.47, 6.33)); ball((0.3, 0.3, 0.2), (0.2, 0.45, 0.85), (0, 0, 0), hB); ball((0.1, 0.1, 0.1), WHITE, (0, 0, 0.12), hB)
        sw = f(0.62)
        for hh, x0, x1 in ((hA, -1.2, 1.2), (hB, 1.2, -1.2)):
            z = hh.location[2]
            K(hh, "location", sw, (x0, 6.47, z)); K(hh, "location", sw + 7, ((x0 + x1) / 2, 6.47, z + (0.9 if x0 < 0 else -0.3))); K(hh, "location", sw + 14, (x1, 6.47, z))
        caps3("ONE AT\nA TIME", "CRANE\n4,006", "THE CHEATING\nLITTLE SHIT", (WHITE, YEL, RED), cuts=(0.3, 0.6))
        cam_key(c, 1, (2.4, -3.4, 1.8), (0, 6, 4.6), lens=22); cam_key(c, N, (2.0, -2.6, 1.8), (0, 6, 4.8), lens=24)

    elif name == "rustle":
        refuge(); B = bev((0.4, -0.2, 0), 60); D = dale((-1.4, 0.4, 0), 30)
        bush = empty("bush", None, (2.6, 1.0, 0)); [ball((1.3, 1.1, 1.0), SAGE, (x, 0, 0.5), bush) for x in (-0.5, 0.5)]
        for k, fr in enumerate(range(1, f(0.3), 2)): K(bush, "rotation_euler", fr, (0, 0, R(6 if k % 2 else -6)))
        K(bush, "rotation_euler", f(0.3), (0, 0, 0))
        wh = bubble("lifer.", (1.3, -0.6, 3.0), col=INK, w=0.9, h=0.4, ts=0.2); appear_at(wh, f(0.28)); hide_from(wh, f(0.55))
        hearts = [text("♥", 0.3, RED, (0.4 + x, -0.5, 2.9 + abs(x)), extrude=0.02) for x in (-0.4, 0, 0.4)]
        for t in hearts: appear_at(t, f(0.6))
        K(B["root"], "rotation_euler", f(0.6), (0, 0, R(60))); K(B["root"], "rotation_euler", f(0.8), (R(-25), R(15), R(60)))
        expr(B, f(0.6), eyes="closed", mouth="open")
        caps3("A RUSTLE IN\nTHE BUSHES", "\"LIFER.\"", "PURE GODDAMN\nJOY", (SAGE, WHITE, RED), cuts=(0.25, 0.55))
        cam_key(c, 1, (1.6, -6.2, 2.2), (1.4, 0.5, 1.4), lens=24); cam_key(c, N, (1.0, -5.6, 2.1), (0.8, 0, 1.4), lens=24)

    elif name == "yellowbird":
        refuge(); bush = empty("bush", None, (0, 1.2, 0)); [ball((1.5, 1.2, 1.1), SAGE, (x, 0, 0.55), bush) for x in (-0.6, 0.6)]
        yb, ws, ym = yellow((0, 0.9, 1.1), 1.0)
        hop(yb, f(0.6), N, h=0.06, rate=8)
        yr = sign("LAST SEEN: 1926", (0, 0.3, 0.9), size=(0.8, 0.05, 0.2), color=WHITE, tcol=RED, tsize=0.1); appear_at(yr, f(0.25))
        cool = text("COOL.", 0.16, (0.4, 0.8, 1.0), (0.6, 0.4, 1.95), extrude=0.01); appear_at(cool, f(0.7))
        caps3("A TINY\nYELLOW BIRD", "NOBODY'S SEEN\nIN 100 YEARS", "TOO DAMN COOL\nTO BE COUNTED", (YEL, WHITE, (0.4, 0.8, 1.0)), cuts=(0.25, 0.55))
        cam_key(c, 1, (0, -3.0, 1.8), (0, 1, 1.45), lens=40); cam_key(c, N, (0, -2.4, 1.7), (0, 0.9, 1.5), lens=44)

    elif name == "bribe":
        refuge(); D = dale((0, 0, 0), -10)
        yb, ws, ym = yellow((0, 0, 0), 0.7); yflap(ws, 1, N)
        K(yb, "location", 1, (1.2, -1.0, 2.4)); K(yb, "location", f(0.4), (0.6, -0.9, 2.2)); K(yb, "location", f(0.6), (0.3, -0.75, 1.7)); K(yb, "location", N, (1.0, -1.0, 2.3))
        mouth_go(ym, f(0.02), f(0.35), rate=3)
        bb = bubble("YOU SAW\nNOTHING, PAL.", (1.6, -1.2, 3.2), col=INK, w=1.4, h=0.55, ts=0.16); appear_at(bb, f(0.03)); hide_from(bb, f(0.45))
        pk = box((0.3, 0.03, 0.25), (0.65, 0.05, 0.04), (0.2, -0.44, 1.75)); 
        bill = empty("bill", None, (0, 0, 0)); box((0.36, 0.01, 0.17), MONEY, (0, 0, 0), bill); text("20", 0.08, (0.1, 0.3, 0.1), (0, -0.01, 0), bill, extrude=0.002)
        K(bill, "location", f(0.4), (0.6, -0.95, 2.1)); K(bill, "location", f(0.6), (0.2, -0.5, 1.85)); K(bill, "location", N, (0.2, -0.47, 1.8))
        expr(D, f(0.65), eyes="wide")
        caps3("YOU SAW\nNOTHING, PAL", "A TWENTY IN\nDALE'S POCKET", "THE BRIBING\nLITTLE BASTARD", (YEL, MONEY, RED), cuts=(0.35, 0.65))
        cam_key(c, 1, (0.4, -4.0, 2.3), (0.3, 0, 2.0), lens=30); cam_key(c, N, (0.3, -3.0, 2.2), (0.3, 0, 2.0), lens=32)

    elif name == "rivals":
        refuge()
        team = empty("team", None, (0, 0, 0))
        for k in range(4):
            P = person(f"r{k}", shirt=KHAKI, pants=KHAKI, hat=None, belly=False, mustache=k % 2 == 0, hair=[BROWN, (0.15, 0.1, 0.05), (0.85, 0.85, 0.85), BROWN][k])
            box((0.86, 0.6, 0.6), (0.85, 0.55, 0.1), (0, -0.02, 0.45), P["torso"]); text("ABQ", 0.14, INK, (0, -0.33, 0.5), P["torso"], extrude=0.005)
            P["root"].parent = team; P["root"].location = (-2.6 + k * 1.2 + (2.0 if k > 1 else 0), 0.6 if k % 2 else 0, 0); face(P, 180 + 0)
            face(P, 0)
            for j, fr in enumerate(range(1, f(0.6), 6)): K(P["legs"][0], "rotation_euler", fr, (R(20 if j % 2 else -20), 0, 0)); K(P["legs"][1], "rotation_euler", fr, (R(-20 if j % 2 else 20), 0, 0))
        sc_ = empty("scope", team, (0, 0.2, 0))
        cyl(0.55, 4.5, (0.25, 0.3, 0.25), (0, 0, 2.2), sc_, rot=(R(70), 0, 0), verts=12); cyl(0.65, 0.4, BLACK, (0, -2.05, 2.95), sc_, rot=(R(70), 0, 0), verts=12)
        for x in (-1, 1): cyl(0.6, 0.25, (0.3, 0.2, 0.1), (x * 0.9, 0.4, 0.6), sc_, rot=(0, R(90), 0), verts=12)
        box((1.4, 1.2, 0.3), (0.35, 0.25, 0.12), (0, 0.4, 0.7), sc_)
        K(team, "location", 1, (0, 14, 0), "LINEAR"); K(team, "location", f(0.6), (0, 2, 0))
        cn = sign("THE SIZE OF\nA CANNON", (2.6, 1.2, 4.3), size=(1.8, 0.08, 0.7), color=WHITE, tcol=RED, tsize=0.22); appear_at(cn, f(0.55))
        caps3("A RIVAL TEAM FROM\nALBUQUERQUE", "MATCHING\nVESTS", "THE SMUG\nKHAKI PRICKS", (WHITE, ORNG, RED), cuts=(0.3, 0.6))
        cam_key(c, 1, (2, -9, 2.6), (0, 6, 2.0), lens=24); cam_key(c, N, (1.5, -7, 2.4), (0, 2, 2.0), lens=24)

    elif name == "standoff":
        refuge(); B = bev((-1.0, 0, 0), -60)
        G = person("abq", shirt=KHAKI, pants=KHAKI, hat=None, belly=False, mustache=True, hair=BROWN)
        box((0.86, 0.6, 0.6), (0.85, 0.55, 0.1), (0, -0.02, 0.45), G["torso"]); G["root"].location = (1.0, 0, 0); face(G, 60)
        arms(B, 1, l=(80, -20), r=(80, 20)); arms(B, f(0.08), l=(85, -30), r=(85, 30)); arms(B, f(0.14), l=(80, -20), r=(80, 20))
        k1 = text("CRACK", 0.25, WHITE, (-1.0, -0.8, 2.3), extrude=0.02); appear_at(k1, f(0.06)); hide_from(k1, f(0.18))
        b1 = bubble("THIS BIRD\nIS OURS.", (-1.6, -0.8, 3.2), col=INK, w=1.2, h=0.5, ts=0.16); appear_at(b1, f(0.18)); hide_from(b1, f(0.45))
        talk(B, f(0.18), f(0.4))
        b2 = bubble("OVER MY\nDEAD BODY.", (1.6, -0.8, 3.2), col=INK, w=1.2, h=0.5, ts=0.16); appear_at(b2, f(0.45)); hide_from(b2, f(0.72))
        talk(G, f(0.45), f(0.7))
        b3 = bubble("FINE.", (-1.6, -0.8, 3.2), col=RED, w=0.9, h=0.45, ts=0.24); appear_at(b3, f(0.76))
        arms(B, f(0.84), r=(80, 20)); arms(B, f(0.88), r=(90, -40))
        sparks(f(0.88), f(0.88) + 14, (0.6, -0.3, 2.3), n=16, color=YEL)
        K(G["root"], "rotation_euler", f(0.88), (0, 0, R(60))); K(G["root"], "rotation_euler", f(0.95), (R(70), 0, R(60)))
        K(G["root"], "location", f(0.88), (1.0, 0, 0)); K(G["root"], "location", f(0.95), (2.0, 0.5, 0.3))
        caps3("BEV CRACKS\nHER KNUCKLES", "OVER MY\nDEAD BODY", "FINE.", (BEVH, ORNG, RED), cuts=(0.4, 0.74))
        cam_key(c, 1, (0, -5.5, 2.4), (0, 0, 1.9), lens=28); cam_key(c, N, (0, -4.6, 2.3), (0, 0, 1.9), lens=30)

    elif name == "haul":
        flyover(None, 1, N)
        D = dale((0, 0, 0), 0); arms(D, 1, l=(170, -20), r=(170, 20)); expr(D, 1, eyes="wide", mouth="open")
        K(D["root"], "rotation_euler", 1, (R(10), 0, 0))
        for j, fr in enumerate(range(1, N, 8)):
            K(D["legs"][0], "rotation_euler", fr, (R(25 if j % 2 else -15), 0, 0)); K(D["legs"][1], "rotation_euler", fr, (R(-15 if j % 2 else 25), 0, 0))
        cr = []
        for k, (x, z) in enumerate([(-1.2, 3.4), (0, 3.7), (1.2, 3.4), (-0.6, 4.4), (0.6, 4.4)]):
            C = crane((x, 0.4, z - 1.2), 0, 0.8); flap(C, 1 + k, N, rate=4, amp=50); cr.append(C)
        rnd = random.Random(3)
        for k in range(7):
            ht = text("HONK", 0.3, WHITE, (rnd.uniform(-2, 2), -0.6, rnd.uniform(3.5, 5)), extrude=0.02); appear_at(ht, f(0.25 + k * 0.08)); hide_from(ht, f(0.25 + k * 0.08) + 10)
        mi = sign("MEXICO 200 MI \u2192", (0, 0, 0), size=(2.2, 0.1, 0.5), color=(0.1, 0.4, 0.2), tcol=WHITE, tsize=0.24)
        K(mi, "location", 1, (2.5, 8, -6), "LINEAR"); K(mi, "location", f(0.5), (2.5, -6, -6), "LINEAR")
        for o in [D["root"]] + [C["root"] for C in cr]:
            pass
        rig = empty("rig", None, (0, 0, 0)); D["root"].parent = rig
        for C in cr: C["root"].parent = rig
        for j, fr in enumerate(range(1, N, 12)): K(rig, "location", fr, (0, 0, 0.25 if j % 2 else 0))
        caps3("BY THE\nPLAID", "TWO HUNDRED\nMILES SOUTH", "HONKING LIKE\nASSHOLES", (RED, WHITE, YEL), cuts=(0.25, 0.55))
        cam_key(c, 1, (3.5, -8, 3.0), (0, 0, 2.4), lens=26); cam_key(c, N, (-3.0, -7.5, 2.4), (0, 0, 2.6), lens=26)

    elif name == "mexico":
        field_mx(); bs = birds_field(16, 4)
        D = dale((0, 0, 0), 0)
        K(D["root"], "location", 1, (0, 0, 6)); K(D["root"], "location", f(0.2), (0, 0, 0)); expr(D, f(0.2), eyes="wide")
        puff((0, 0, 0.2), f(0.2), n=6, col=(0.7, 0.6, 0.4), size=0.8)
        bd = sign("CONTEO DE\nPERSONAS", (2.8, 3, 2.5), size=(2.0, 0.1, 0.8), color=WHITE, tcol=INK, tsize=0.26); cyl(0.06, 1.6, (0.4, 0.3, 0.2), (2.8, 3, 0.8))
        for k in range(4): box((0.05, 0.12, 0.4), INK, (2.3 + k * 0.15, 2.94, 2.25))
        appear_at(bd, f(0.45))
        caps3("A FIELD\nIN MEXICO", "THEIR OWN\nCOUNT", "THE BIRDS ARE\nCOUNTING PEOPLE", ((0.4, 0.9, 0.5), WHITE, YEL), cuts=(0.3, 0.55))
        cam_key(c, 1, (1, -9, 3.2), (0, 3, 2.0), lens=24); cam_key(c, N, (0.5, -7, 2.4), (0.5, 2, 1.6), lens=26)

    elif name == "heron":
        field_mx(); D = dale((-1.4, 0.6, 0), 20)
        Hn = crane((0.9, -0.3, 0), -40, 1.0)
        for x in (-1, 1): pass
        cbp = empty("hcb", Hn["body"], (0.3, -0.5, -0.1))
        cb = clipboard(cbp, (0, 0, 0), 1.6)
        lines = ["1 LARGE TRUCKER", "RED CAP", "MUSTACHE", "DUMB AS SHIT", "FIRST ONE EVER"]
        for k, ln in enumerate(lines):
            t = text(ln, 0.042, RED if k == 3 else INK, (0, -0.05, 0.15 - k * 0.07), cb, extrude=0.003); appear_at(t, f(0.12 + k * 0.15), pop=False)
        for j, fr in enumerate(range(f(0.1), N, 4)): K(Hn["head"], "rotation_euler", fr, (R(-12 if j % 2 else -4), 0, 0))
        caps3("A HERON WITH\nA CLIPBOARD", "RED CAP,\nMUSTACHE", "DUMB AS SHIT", (HERON, WHITE, RED), cuts=(0.3, 0.6))
        cam_key(c, 1, (-0.6, -4.2, 2.4), (0, 0, 1.9), lens=28)
        cam_key(c, f(0.25), (-0.6, -4.2, 2.4), (0, 0, 1.9), lens=28, kind="CONSTANT")
        cam_key(c, f(0.26), (0.0, -3.2, 1.9), (0.9, -0.3, 1.6), lens=30); cam_key(c, N, (0.1, -2.9, 1.9), (0.9, -0.3, 1.6), lens=32)

    elif name == "frenzy":
        field_mx(); bs = birds_field(22, 6, hopping=True)
        D = dale((0, 0.4, 0), 0); expr(D, 1, eyes="wide")
        rr = empty("roadrunner", None, (1.3, -0.5, 0)); RRC = (0.55, 0.45, 0.35)
        for x in (-0.08, 0.08): cyl(0.03, 0.5, (0.4, 0.5, 0.7), (x, 0, 0.25), rr, verts=4)
        ball((0.35, 0.7, 0.35), RRC, (0, 0.1, 0.65), rr, rot=(R(-20), 0, 0)); box((0.1, 0.8, 0.1), RRC, (0, 0.75, 0.9), rr, rot=(R(-35), 0, 0))
        ball((0.25, 0.3, 0.25), RRC, (0, -0.25, 0.95), rr); cone(0.05, 0.0, 0.3, BLACK, (0, -0.48, 0.93), rr, rot=(R(90), 0, 0), verts=5)
        for k in range(3): box((0.06, 0.12, 0.18), (0.3, 0.25, 0.4), (0, -0.15 + k * 0.08, 1.15), rr)
        cam_ = empty("cam", rr, (0, -0.45, 0.85)); box((0.25, 0.15, 0.18), BLACK, (0, 0, 0), cam_); cyl(0.06, 0.12, (0.3, 0.3, 0.32), (0, -0.12, 0), cam_, rot=(R(90), 0, 0), verts=8)
        rr.rotation_euler = (0, 0, R(-125))
        fl = ball((0.5, 0.5, 0.5), WHITE, (0.85, -0.2, 1.4))
        for j, fr in enumerate(range(f(0.4), N, 3)): K(fl, "scale", fr, (1, 1, 1) if j % 2 == 0 else (0, 0, 0), "CONSTANT")
        K(fl, "scale", 1, (0, 0, 0), "CONSTANT"); K(fl, "scale", f(0.4) - 1, (0, 0, 0), "CONSTANT")
        cnt = text("40", 0.4, YEL, (1.3, -0.6, 2.8), extrude=0.02); appear_at(cnt, f(0.75))
        caps3("EVERY BIRD\nLOSES ITS MIND", "A ROADRUNNER", "FORTY PICTURES OF\nDALE'S BELLY", (WHITE, RRC, YEL), cuts=(0.3, 0.45))
        cam_key(c, 1, (0, -9, 3.2), (0, 2, 1.5), lens=22); cam_key(c, f(0.4), (1.0, -4.5, 2.0), (0, 0, 1.4), lens=26)
        cam_key(c, N, (0.8, -3.6, 1.7), (0, 0.3, 1.3), lens=28)

    elif name == "carry":
        flyover(None, 1, N)
        yb, ws, ym = yellow((0, 0, 3.05), 0.9); yflap(ws, 1, N, rate=2)
        D = dale((0, 0.1, 0.4), 0); arms(D, 1, l=(20, -10), r=(20, 10)); expr(D, 1, eyes="closed")
        K(D["hat"], "location", 1, (0, 0, 0.25))
        rig = empty("rig", None, (0, 0, 0)); D["root"].parent = rig; yb.parent = rig
        for j, fr in enumerate(range(1, N, 10)): K(rig, "location", fr, (0, 0, 0.3 if j % 2 else 0))
        hm = sign("HOME \u2192", (0, 0, 0), size=(1.6, 0.1, 0.5), color=(0.1, 0.3, 0.6), tcol=WHITE, tsize=0.3)
        K(hm, "location", f(0.4), (2.2, 9, -5), "LINEAR"); K(hm, "location", N, (2.2, -6, -5), "LINEAR")
        tw = text("$20", 0.3, MONEY, (1.1, -0.5, 4.6), extrude=0.02); appear_at(tw, f(0.6))
        caps3("THE YELLOW BIRD\nIN SUNGLASSES", "CARRIES DALE HOME\nBY THE CAP", "THE SON OF A GUN\nOWES HIM", (YEL, WHITE, MONEY), cuts=(0.3, 0.6))
        cam_key(c, 1, (2.0, -6.5, 3.0), (0, 0, 2.4), lens=28); cam_key(c, N, (-2.0, -6.0, 2.8), (0, 0, 2.4), lens=28)

    elif name == "tally":
        refuge(exp=0.62); B = bev((-1.2, 0, 0), 10, black_eye=True); D = dale((1.2, 0.2, 0), -10)
        expr(B, 1, mouth="open")
        bd = empty("board", None, (0, 2.6, 0)); box((4.4, 0.15, 2.4), (0.15, 0.25, 0.18), (0, 0, 2.6), bd)
        for x in (-2, 2): cyl(0.08, 1.6, (0.4, 0.3, 0.2), (x, 0, 0.8), bd)
        rows = ["SANDHILL CRANE ..... 50,000", "YELLOW BIRD (SUNGLASSES) ... 1", "BEV: 1 BLACK EYE, 1 SMILE"]
        for k, rw in enumerate(rows):
            t = text(rw, 0.2, WHITE if k < 2 else YEL, (0, -0.1, 3.3 - k * 0.55), bd, extrude=0.005); appear_at(t, f(0.15 + k * 0.25), pop=False)
        caps3("THE FINAL\nTALLY", "ONE YELLOW BIRD\nIN SUNGLASSES", "A BLACK EYE\nAND A SMILE", (WHITE, YEL, (0.75, 0.5, 0.9)), cuts=(0.3, 0.6))
        cam_key(c, 1, (0, -7, 3.0), (0, 2, 2.4), lens=26); cam_key(c, f(0.7), (0, -6, 2.8), (0, 2, 2.4), lens=26)
        cam_key(c, f(0.71), (-1.0, -2.6, 2.2), (-1.2, 0, 2.1), lens=30, kind="CONSTANT"); cam_key(c, N, (-1.05, -2.3, 2.2), (-1.2, 0, 2.15), lens=32)

    elif name == "committee":
        reset((0.85, 0.82, 0.75)); bpy.context.scene.view_settings.exposure = 0.6
        plane((60, 60), (0.55, 0.45, 0.35)); box((40, 0.3, 9), (0.8, 0.75, 0.6), (0, 6, 4.5))
        sign("RARE BIRD\nCOMMITTEE", (0, 5.8, 4.2), size=(3.4, 0.1, 1.0), color=(0.3, 0.2, 0.12), tcol=YEL, tsize=0.36)
        box((5.5, 1.4, 0.15), (0.45, 0.3, 0.15), (0, 1.5, 1.2)); box((5.5, 0.1, 1.1), (0.4, 0.26, 0.12), (0, 0.85, 0.6))
        for k, x in enumerate((-1.7, 0, 1.7)):
            P = person(f"cm{k}", shirt=[(0.4, 0.4, 0.45), (0.5, 0.35, 0.3), (0.3, 0.35, 0.5)][k], hat=None, belly=False, mustache=k == 1,
                       hair=[(0.85, 0.85, 0.85), BROWN, (0.15, 0.1, 0.05)][k], tie=RED)
            P["root"].location = (x, 2.4, 0); face(P, 0)
            for s_ in (-1, 1): box((0.14, 0.04, 0.1), BLACK, (s_ * 0.15, -0.4, 0.4), P["neck"])
            if k == 1:
                st = empty("stamp", P["hands"][1], (0, -0.1, -0.1)); cyl(0.06, 0.3, (0.4, 0.2, 0.1), (0, 0, 0.15), st, verts=6); box((0.3, 0.2, 0.08), BLACK, (0, 0, 0), st)
                arms(P, f(0.45), r=(100, 0)); arms(P, f(0.55), r=(40, 0))
        ph = empty("photo", None, (0, 1.3, 1.3)); box((1.0, 0.7, 0.02), WHITE, (0, 0, 0), ph)
        text("PHOTO:", 0.1, INK, (0, -0.05, 0.02), ph, rot=(0, 0, 0), extrude=0.002)
        text("NONE", 0.16, RED, (0, -0.15, 0.02), ph, rot=(0, 0, 0), extrude=0.002)
        rj = text("REJECTED", 0.32, RED, (0, 1.2, 1.36), rot=(0, 0, R(12)), extrude=0.02); appear_at(rj, f(0.56))
        caps3("THE BIRD-COUNT\nCOMMITTEE", "NOBODY GOT\nA PHOTO", "THE PAPERWORK-LOVING\nBASTARDS", (WHITE, YEL, RED), cuts=(0.3, 0.55))
        cam_key(c, 1, (0, -4.5, 3.2), (0, 2, 1.9), lens=26); cam_key(c, f(0.5), (0, -3.6, 3.0), (0, 1.8, 1.7), lens=26)
        cam_key(c, f(0.51), (0, -0.5, 3.4), (0, 1.3, 1.25), lens=30, kind="CONSTANT"); cam_key(c, N, (0, -0.3, 3.3), (0, 1.3, 1.25), lens=32)

    elif name == "laugh":
        refuge(); B = bev((0, 0, 0), -5, black_eye=True)
        arms(B, 1, l=(150, -25), r=(150, 25)); K(B["binoc"], "location", 1, (0, -0.55, 0.38))
        cry(B, 1, N)
        rnd = random.Random(11); crs = []
        for k in range(36):
            x, y = rnd.uniform(-12, 12), rnd.uniform(5, 18)
            C = crane((x, y, 0), 180 + rnd.uniform(-20, 20) - 180, rnd.uniform(0.8, 1.1)); crs.append(C)
            for j, fr in enumerate(range(f(0.25) + rnd.randint(0, 6), N, 5)): K(C["neck"], "rotation_euler", fr, (R(25 if j % 2 else -5), 0, 0))
        for k in range(6):
            t = text("HA", 0.5, WHITE, (rnd.uniform(-5, 5), rnd.uniform(4, 8), rnd.uniform(3, 5)), extrude=0.03); appear_at(t, f(0.3 + k * 0.08))
        caps3("BEV CRIES INTO\nHER BINOCULARS", "50,000\nCRANES LAUGH", "A STADIUM\nOF DICKHEADS", ((0.5, 0.7, 1.0), WHITE, RED), cuts=(0.3, 0.55))
        cam_key(c, 1, (0.4, -3.6, 2.3), (0, 0, 2.1), lens=30); cam_key(c, f(0.3), (0.4, -3.6, 2.3), (0, 0, 2.1), lens=30, kind="CONSTANT")
        cam_key(c, f(0.31), (0, -6, 3.0), (0, 8, 2.2), lens=22); cam_key(c, N, (0, -7.5, 3.6), (0, 8, 2.4), lens=22)

    elif name == "phone":
        reset((0.08, 0.1, 0.2)); bpy.context.scene.view_settings.exposure = 0.55
        plane((60, 60), (0.35, 0.28, 0.22)); box((30, 0.3, 8), (0.3, 0.35, 0.5), (0, 4, 4))
        win = empty("win", None, (2.5, 3.8, 3.2)); box((2.2, 0.1, 1.6), (0.05, 0.05, 0.15), (0, 0, 0), win)
        for k in range(8): ball((0.04, 0.04, 0.04), WHITE, (-0.9 + k * 0.25, -0.06, -0.5 + (k * 37 % 10) / 10), win)
        bed = empty("bed", None, (0, 0, 0)); box((2.6, 4.0, 0.6), (0.4, 0.25, 0.12), (0, 1.0, 0.3), bed); box((2.5, 3.6, 0.3), WHITE, (0, 1.0, 0.75), bed)
        box((2.5, 2.6, 0.35), (0.6, 0.15, 0.12), (0, 0.3, 0.95), bed); box((1.4, 0.8, 0.3), WHITE, (0, 2.5, 1.05), bed)
        D = dale((0, 2.2, 1.3), 180); D["root"].rotation_euler = (R(-80), 0, R(180)); expr(D, 1, eyes="closed")
        K(D["root"], "rotation_euler", f(0.25), (R(-80), 0, R(180))); K(D["root"], "rotation_euler", f(0.35), (R(-30), 0, R(180))); expr(D, f(0.3), eyes="wide")
        nt = empty("nightstand", None, (-2.0, 2.0, 0)); box((0.9, 0.8, 1.0), (0.45, 0.3, 0.15), (0, 0, 0.5), nt)
        ph = empty("ph", nt, (0, 0, 1.05)); box((0.25, 0.45, 0.05), BLACK, (0, 0, 0), ph); box((0.2, 0.38, 0.06), (0.4, 0.8, 0.5), (0, 0, 0.01), ph)
        for j, fr in enumerate(range(1, f(0.3), 2)): K(ph, "rotation_euler", fr, (0, 0, R(8 if j % 2 else -8)))
        K(ph, "rotation_euler", f(0.3), (0, 0, 0))
        clk = sign("4:30 AM", (-2.0, 1.8, 1.4), size=(0.8, 0.3, 0.35), color=BLACK, tcol=RED, tsize=0.2)
        cal = sign("DECEMBER", (1.8, 3.8, 3.2), size=(1.2, 0.08, 0.9), color=WHITE, tcol=RED, tsize=0.22)
        bb = bubble("GRAB THE CLIPBOARD,\nDALE. THE CRANES ARE\nBACK ON THE POND.", (-1.4, 0.4, 2.7), col=INK, w=2.4, h=0.9, ts=0.16); appear_at(bb, f(0.4))
        caps3("NEXT\nDECEMBER", "4:30 AM", "THE CRANES ARE BACK\nON THE POND", (WHITE, RED, YEL), cuts=(0.2, 0.42))
        cam_key(c, 1, (0, -4.5, 3.0), (-0.6, 2, 1.6), lens=24); cam_key(c, N, (0, -3.6, 3.0), (-0.6, 2, 1.8), lens=26)

    h.finalize_caps()
    bpy.context.scene.frame_set(1)
    return N


if __name__ == "__main__":
    k = int(sys.argv[1]); N = int(sys.argv[2]); out = sys.argv[3]
    build(SHOTS[k][1], N)
    from kit import render_frames
    render_frames(out, N)
