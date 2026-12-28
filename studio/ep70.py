"""Episode 70: Night Crew (random pick 2026-12-25-D)."""
import sys, random, math
sys.path.insert(0, "/home/claude/deadhead-dale/studio")

S = [l for l in '''Dale's working overnights stocking shelves at a grocery store in Lubbock, Texas, ten PM to six AM, when the whole place gets weird as shit.
The second the doors lock, the frozen turkeys climb out of the case and jog laps around the store to stay warm, the naked little bastards.
Dale's boss is Ron, who nobody has ever seen, and who only talks through the intercom, like a goddamn burning bush.
Ron says aisle seven, and the soup won't stack, because the chicken noodle and the cream of mushroom hate each other, the salty canned assholes.
The floor-scrubber guy is a hermit crab in a hard hat doing two miles an hour, and he's still the fastest damn thing on the night crew.
At three AM, a lady in a bathrobe bangs on the locked door for one lime, then just stares at Dale through the glass, the stubborn old bat.
Dale gets sick of the intercom, climbs the shelves in the cereal aisle and goes up into the ceiling to find Ron, the faceless jerk.
He crawls across the whole damn store in the drop ceiling, past three Frisbees and a family of bats watching the security cameras like it's reality TV.
Over the deli is a little room with a microphone, and Ron is a parrot in a manager's tie who has never once seen the sun, the pale feathered son of a bitch.
Ron says he's worked overnights so long, he thinks daylight is a rumor corporate made up.
So at a quarter to six, Dale takes Ron, the turkeys, the soup and the hermit crab up the roof ladder to watch the sun come up over Lubbock.
The sun comes up, and every one of them screams and covers their eyes like goddamn vampires.
Ron says it's overrated and goes right back down the hatch, and the turkeys start thawing and panic like hell.
Down below, the day shift unlocks the doors, and the lady in the bathrobe buys her one lime with a hundred-dollar bill, the cold-blooded menace.
Aisle seven is a war zone of soup, and the day manager writes Dale up, the chipper little prick.
Dale drives home at seven with the sun in his eyes, pulls the blackout curtains and sleeps like a rock in a coffin.
At nine-thirty PM his alarm goes off, and Ron's voice crackles out of it: aisle seven, Dale.'''.split("\n")]

SHOTS = list(enumerate(['overnight', 'turkeys', 'intercom', 'soup', 'scrubber', 'lime', 'climb', 'crawl', 'ron', 'rumor',
                        'roof', 'sunrise', 'hatch', 'dayshift', 'writeup', 'home', 'alarm']))

SFX = {"overnight": [(0.08, "beep", 0.4), (0.55, "cartroll", 0.5)],
       "turkeys": [(0.12, "slam", 0.4), (0.35, "turkeyjog", 0.9), (0.85, "gasp", 0.3)],
       "intercom": [(0.1, "intercom", 0.8), (0.6, "choir", 0.4)],
       "soup": [(0.25, "intercom", 0.5), (0.55, "soupfight", 0.9)],
       "scrubber": [(0.05, "floorscrubber", 0.8), (0.75, "slowmo", 0.3)],
       "lime": [(0.15, "knock", 0.8), (0.4, "knock", 0.6), (0.8, "crow", 0.3)],
       "climb": [(0.3, "ladderrun", 0.6), (0.75, "splinter", 0.4)],
       "crawl": [(0.15, "steps", 0.4), (0.5, "frisbee", 0.4), (0.8, "laugh", 0.3)],
       "ron": [(0.2, "parrot", 0.7), (0.7, "scratch", 0.3)],
       "rumor": [(0.15, "parrot", 0.5), (0.7, "whispers", 0.4)],
       "roof": [(0.15, "creakstairs", 0.4), (0.7, "westwind", 0.4)],
       "sunrise": [(0.15, "choir", 0.5), (0.45, "vampscream", 0.9)],
       "hatch": [(0.3, "slam", 0.6), (0.6, "panicalarm", 0.4), (0.8, "meltgloop", 0.5)],
       "dayshift": [(0.1, "keyjingle", 0.6), (0.6, "receipt", 0.5), (0.85, "cha", 0.4)],
       "writeup": [(0.1, "canroll", 0.6), (0.6, "stamp", 0.6), (0.85, "trombone", 0.3)],
       "home": [(0.1, "highwaywind", 0.3), (0.45, "blanketrip", 0.4), (0.8, "snore", 0.6)],
       "alarm": [(0.08, "alarm", 0.7), (0.5, "intercom", 0.7)]}
SFX = {k: [x for x in v if x[2] > 0] for k, v in SFX.items()}

INK = (0.08, 0.08, 0.1); GOLD = (0.95, 0.75, 0.15); RED = (0.85, 0.1, 0.08); YEL = (0.98, 0.82, 0.15); ORNG = (0.95, 0.5, 0.1)
TILE = (0.82, 0.82, 0.78); WALL = (0.9, 0.9, 0.84); NIGHT = (0.05, 0.07, 0.16); TURK = (0.98, 0.86, 0.72); CRAB = (0.9, 0.35, 0.15)
SHELL = (0.75, 0.6, 0.4); CANR = (0.85, 0.15, 0.12); CANW = (0.92, 0.9, 0.85); PRED = (0.15, 0.7, 0.3); BLUE = (0.2, 0.4, 0.85)
ROBE = (0.95, 0.6, 0.75); LIME = (0.45, 0.85, 0.2); CEIL = (0.88, 0.88, 0.84); DAWN = (0.98, 0.65, 0.4); ROOF = (0.5, 0.5, 0.52)
GREEN = (0.2, 0.6, 0.3); WOOD = (0.45, 0.28, 0.12); BILL = (0.55, 0.75, 0.45); PURP = (0.35, 0.2, 0.45)


def build(name, N):
    import bpy
    from kit import (reset, person, cam_key, arms, walk, expr, talk, face, hide_from, K, box, ball, cyl, cone, plane, text, empty,
                     R, WHITE, BLACK, SKIN, BROWN, MOUTH, sign, confetti, shake, shelf_unit)
    from common import tools
    h = tools(N); f = h.f; appear_at = h.appear_at; caps3 = h.caps3; mouth_go = h.mouth_go
    facebits = h.facebits; hop = h.hop; puff = h.puff; sparks = h.sparks; bubble = h.bubble; c = None

    # ------------------------------------------------------------ props
    def store(bg=NIGHT, exp=0.7, lights=True):
        reset(bg); bpy.context.scene.view_settings.exposure = exp
        plane((60, 60), TILE)
        for x in range(-20, 21, 2): box((0.03, 60, 0.01), (0.7, 0.7, 0.68), (x, 0, 0.005))
        box((60, 0.3, 9), WALL, (0, 14, 4.5)); box((40, 0.3, 1.0), RED, (0, 13.8, 6.5)); text("GROCERY", 1.0, WHITE, (0, 13.6, 6.5))
        for x in (-30, 30): box((0.3, 40, 9), WALL, (x, 0, 4.5))
        if lights:
            for x in (-6, 0, 6):
                for y in (-2, 5, 12): box((2.5, 0.6, 0.08), (1, 1, 0.95), (x, y, 7.9))
        box((60, 40, 0.3), CEIL, (0, 0, 8.2))

    def dale(loc, rot=0, s=1.0, vest=False):
        D = person("dale", apron=(0.2, 0.45, 0.25) if vest else None); D["root"].location = loc; D["root"].scale = (s,) * 3; face(D, rot); return D

    def turkey(loc, rot=0, s=1.0, wet=False):
        g = empty("turkey", None, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s,) * 3
        ball((0.9, 1.1, 0.75), TURK, (0, 0, 0.75), g)
        legs = []
        for d in (-1, 1):
            lg = empty("tl", g, (d * 0.25, 0, 0.6)); ball((0.3, 0.3, 0.5), TURK, (0, 0, -0.2), lg); cyl(0.05, 0.25, WHITE, (0, 0, -0.5), lg, verts=6); legs.append(lg)
        for d in (-1, 1): ball((0.25, 0.4, 0.2), TURK, (d * 0.45, -0.1, 0.85), g)
        box((0.5, 0.05, 0.25), (0.9, 0.9, 0.9), (0, -0.52, 0.85), g)  # label sticker
        for d in (-1, 1): box((0.06, 0.03, 0.08), BLACK, (d * 0.12, -0.55, 0.92), g)
        if wet:
            for k in range(5): box((0.06, 0.06, 0.1), (0.4, 0.7, 1.0), (random.Random(k).uniform(-0.4, 0.4), -0.3, 0.3), g)
        return g, legs

    def jog(legs, f0, f1, rate=3):
        for k, fr in enumerate(range(f0, f1, rate)):
            for i, lg in enumerate(legs): K(lg, "rotation_euler", fr, (R(40 if (k + i) % 2 else -40), 0, 0))

    def run_loop(g, legs, f0, f1, center, rad, ph=0.0, speed=1.0, z=0):
        n = 0
        for fr in range(f0, f1 + 1, 3):
            a = ph + (fr - f0) * 0.04 * speed
            K(g, "location", fr, (center[0] + math.cos(a) * rad, center[1] + math.sin(a) * rad * 0.6, z), "LINEAR")
            K(g, "rotation_euler", fr, (0, 0, a), "LINEAR"); n += 1
        jog(legs, f0, f1)

    def speaker(loc, s=1.0, glow=False):
        g = empty("spk", None, loc); g.scale = (s,) * 3
        cyl(0.6, 0.15, WHITE, (0, 0, 0), g, verts=16); cyl(0.45, 0.16, (0.35, 0.35, 0.38), (0, 0, -0.01), g, verts=16)
        return g

    def can(loc, kind=0, s=1.0, parent=None, angry=True):
        g = empty("can", parent, loc); g.scale = (s,) * 3
        cyl(0.3, 0.75, CANR if kind == 0 else (0.75, 0.65, 0.4), (0, 0, 0.375), g, verts=12); cyl(0.31, 0.3, CANW, (0, 0, 0.45), g, verts=12)
        text("NOODLE" if kind == 0 else "MUSHRM", 0.09, RED if kind == 0 else BROWN, (0, -0.32, 0.45), g)
        if angry:
            for d in (-1, 1): box((0.07, 0.03, 0.08), BLACK, (d * 0.09, -0.31, 0.63), g); box((0.12, 0.03, 0.03), BLACK, (d * 0.09, -0.31, 0.71), g, rot=(0, R(d * 25), 0))
        return g

    def crab(loc, rot=0, s=1.0):
        g = empty("crab", None, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s,) * 3
        cone(0.35, 0.05, 0.7, SHELL, (0, 0.35, 0.75), g, rot=(R(30), 0, 0), verts=10)
        ball((0.7, 0.5, 0.5), CRAB, (0, -0.15, 0.4), g)
        for d in (-1, 1):
            cyl(0.03, 0.3, CRAB, (d * 0.12, -0.3, 0.7), g, verts=6); ball((0.1, 0.1, 0.1), BLACK, (d * 0.12, -0.32, 0.88), g)
            box((0.22, 0.18, 0.18), CRAB, (d * 0.35, -0.4, 0.35), g)
        ball((0.55, 0.5, 0.3), (0.98, 0.8, 0.05), (0, -0.15, 1.0), g)  # hard hat
        return g

    def scrubber(loc, rot=0):
        g = empty("scrub", None, loc); g.rotation_euler = (0, 0, R(rot))
        box((1.4, 1.8, 0.8), (0.95, 0.75, 0.1), (0, 0, 0.5), g); cyl(0.7, 0.15, (0.2, 0.2, 0.25), (0, -0.4, 0.1), g, verts=16)
        box((0.1, 0.1, 1.0), BLACK, (0, -0.8, 1.2), g); box((0.9, 0.1, 0.1), BLACK, (0, -0.8, 1.7), g)
        return g

    def lady(loc, rot=0, s=1.0):
        L = person("lady", shirt=ROBE, pants=ROBE, hat=None, belly=False, mustache=False, hair=(0.75, 0.75, 0.8))
        L["root"].location = loc; L["root"].scale = (s,) * 3; face(L, rot)
        for k in range(4): ball((0.18, 0.18, 0.18), (0.4, 0.6, 0.9), (-0.25 + k * 0.17, 0.0, 0.78), L["neck"])  # curlers
        return L

    def lime(parent, loc=(0, -0.15, 0), s=1.0):
        return ball((0.28 * s, 0.28 * s, 0.24 * s), LIME, loc, parent)

    def parrot(loc, rot=0, s=1.0, pale=True):
        body = (0.75, 0.9, 0.75) if pale else PRED
        g = empty("parrot", None, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s, s, s)
        ball((0.5, 0.5, 0.8), body, (0, 0, 0.5), g, sub=2)
        wings = []
        for x in (-1, 1):
            w = empty("wing", g, (x * 0.26, 0.05, 0.75)); box((0.12, 0.35, 0.6), (0.6, 0.75, 0.9), (0, 0, -0.28), w, rot=(R(10), 0, 0)); wings.append(w)
        box((0.2, 0.1, 0.6), (0.9, 0.85, 0.6), (0, 0.2, 0.05), g, rot=(R(-25), 0, 0))
        box((0.1, 0.05, 0.45), RED, (0, -0.26, 0.5), g); box((0.18, 0.05, 0.1), RED, (0, -0.26, 0.75), g)  # tie
        hd = empty("prh", g, (0, -0.05, 1.0))
        ball((0.45, 0.45, 0.45), body, (0, 0, 0), hd, sub=2)
        for x in (-0.12, 0.12): ball((0.14, 0.04, 0.14), WHITE, (x, -0.2, 0.05), hd); ball((0.06, 0.04, 0.06), INK, (x, -0.22, 0.05), hd)
        beak = empty("beak", hd, (0, -0.22, -0.05))
        cone(0.1, 0.0, 0.22, (0.25, 0.25, 0.25), (0, -0.08, 0.02), beak, rot=(R(110), 0, 0), verts=5)
        return g, beak, wings

    def squawk(beak, f0, f1, rate=4):
        for i, fr in enumerate(range(f0, f1, rate)): K(beak, "rotation_euler", fr, (R(-25 if i % 2 == 0 else 0), 0, 0), "CONSTANT")
        K(beak, "rotation_euler", f1, (0, 0, 0), "CONSTANT")

    def bat(loc, s=1.0, rot=0):
        g = empty("bat", None, loc); g.scale = (s,) * 3; g.rotation_euler = (0, 0, R(rot))
        ball((0.3, 0.3, 0.4), (0.15, 0.12, 0.15), (0, 0, 0), g)
        for d in (-1, 1): box((0.4, 0.04, 0.25), (0.2, 0.15, 0.2), (d * 0.3, 0.05, 0.05), g, rot=(0, R(d * 20), 0)); cone(0.06, 0, 0.15, (0.15, 0.12, 0.15), (d * 0.08, 0, 0.25), g, verts=4)
        for d in (-1, 1): box((0.05, 0.02, 0.05), (1, 0.9, 0.3), (d * 0.07, -0.16, 0.05), g)
        return g

    def monitor(loc, s=1.0, col=(0.3, 0.4, 0.5), label=None):
        g = empty("mon", None, loc); g.scale = (s,) * 3
        box((1.2, 0.6, 0.9), (0.2, 0.2, 0.22), (0, 0, 0), g); box((1.0, 0.05, 0.7), col, (0, -0.31, 0), g)
        if label: text(label, 0.12, WHITE, (0, -0.35, 0.2), g)
        return g

    def ceiling_space(bg=(0.1, 0.1, 0.12), exp=0.75):
        reset(bg); bpy.context.scene.view_settings.exposure = exp
        for x in range(-10, 11, 2):
            for y in range(-4, 30, 2):
                box((1.9, 1.9, 0.06), CEIL, (x, y, 0))
        for x in range(-10, 12, 2): box((0.06, 40, 0.1), (0.6, 0.6, 0.6), (x - 1, 10, 0.05))
        for y in range(-4, 32, 2): box((24, 0.06, 0.1), (0.6, 0.6, 0.6), (0, y - 1, 0.05))
        cyl(0.4, 30, (0.7, 0.7, 0.72), (3, 10, 1.8), rot=(R(90), 0, 0), verts=10)  # duct
        box((24, 40, 0.2), (0.25, 0.22, 0.2), (0, 10, 3.2))

    def roof(bg=DAWN, exp=0.65):
        reset(bg); bpy.context.scene.view_settings.exposure = exp
        plane((60, 60), ROOF); box((6, 0.4, 1.2), (0.6, 0.6, 0.6), (-6, 4, 0.6)); box((2, 2, 1.2), (0.55, 0.55, 0.58), (6, 5, 0.6))
        hatch = empty("hatch", None, (3.5, 1.5, 0)); box((1.4, 1.4, 0.5), (0.5, 0.5, 0.52), (0, 0, 0.25), hatch)
        lid = empty("lid", hatch, (0, 0.7, 0.5)); box((1.4, 1.4, 0.1), (0.45, 0.45, 0.48), (0, -0.7, 0.05), lid); lid.rotation_euler = (R(110), 0, 0)
        for k in range(6): box((random.Random(k).uniform(2, 4), 1.5, random.Random(k + 5).uniform(2, 5)), (0.35, 0.3, 0.3), (-20 + k * 8, 30, 1.5))
        return lid

    def door(loc, open_=False):
        g = empty("door", None, loc)
        box((4.4, 0.3, 0.2), (0.3, 0.3, 0.32), (0, 0, 4.3), g)
        panes = []
        for x in (-1.05, 1.05):
            p = empty("pane", g, (x, 0, 0)); box((2.0, 0.1, 0.1), (0.3, 0.3, 0.32), (0, -0.2, 2.6), p); box((2.0, 0.1, 0.12), (0.3, 0.3, 0.32), (0, -0.2, 4.05), p); box((0.1, 0.12, 4.0), (0.3, 0.3, 0.32), (0.95 if x < 0 else -0.95, -0.2, 2.1), p); panes.append(p)
        sign("CLOSED", (-1.05, -0.3, 2.8), size=(1.2, 0.04, 0.4), color=RED, tcol=WHITE, tsize=0.25)
        return panes

    # ------------------------------------------------------------ shots
    if name == "overnight":
        store(); shelf_unit(-3.2, 3.0, 9, rot=90, seed=1); shelf_unit(3.2, 3.0, 9, rot=-90, seed=2)
        D = dale((0.4, -0.5, 0), 30); arms(D, 1, l=(70, 10), r=(70, -10))
        bx = box((0.9, 0.7, 0.6), (0.7, 0.55, 0.35), (0.2, -1.2, 0.3)); cb = box((0.5, 0.45, 0.4), (0.7, 0.55, 0.35), (0.5, -0.9, 1.0))
        cl = empty("clk", None, (0, 13.5, 5.0)); cyl(1.0, 0.2, WHITE, (0, 0, 0), cl, rot=(R(90), 0, 0), verts=20); box((0.08, 0.05, 0.7), BLACK, (0, -0.15, 0.3), cl); box((0.5, 0.05, 0.08), BLACK, (-0.25, -0.15, 0), cl)
        K(D["root"], "location", f(0.4), (0.4, -0.5, 0)); K(D["root"], "rotation_euler", f(0.4), (0, 0, R(30)))
        K(D["root"], "rotation_euler", f(0.55), (0, 0, R(-80))); K(cb, "location", f(0.4), (0.5, -0.9, 1.0)); K(cb, "location", f(0.6), (-2.4, -0.5, 1.55))
        caps3("OVERNIGHTS,\nGROCERY STORE", "LUBBOCK, TEXAS\n10 PM - 6 AM", "WEIRD AS SHIT", (WHITE, YEL, RED), cuts=(0.3, 0.62))
        cam_key(c, 1, (2.4, -7.5, 2.6), (0, 2, 1.6), lens=26); cam_key(c, N, (1.6, -5.8, 2.2), (0, 0.5, 1.5), lens=28)

    elif name == "turkeys":
        store(); shelf_unit(-6, 6, 7, seed=3); shelf_unit(6, 6, 7, seed=4)
        cs = empty("case", None, (0, 7, 0)); box((6, 2.2, 1.2), WHITE, (0, 0, 0.6), cs); box((5.8, 2.0, 0.05), (0.6, 0.85, 1.0), (0, 0, 1.22), cs); sign("FROZEN", (0, -1.15, 0.8), size=(2.0, 0.05, 0.5), color=BLUE, tcol=WHITE, tsize=0.32, parent=cs)
        tks = []
        for k in range(6):
            g, legs = turkey((-2 + k * 0.8, 7, 1.0), 0, 0.9); tks.append((g, legs))
            st = f(0.12) + k * 4
            K(g, "location", st, (-2 + k * 0.8, 7, 1.0)); K(g, "location", st + 6, (-2 + k * 0.8, 5.2, 0))
            run_loop(g, legs, st + 6, N, (0, 1.5, 0), 5.0, ph=1.57 + k * 0.5, speed=1.0)
        D = dale((-4.5, -2.5, 0), 60); expr(D, f(0.3), eyes="wide")
        caps3("THE DOORS LOCK", "FROZEN TURKEYS\nJOG LAPS", "THE NAKED LITTLE\nBASTARDS", (WHITE, (0.6, 0.85, 1.0), RED), cuts=(0.25, 0.6))
        cam_key(c, 1, (0, -7, 2.6), (0, 3, 1.0), lens=26); cam_key(c, N, (1.2, -6.5, 2.2), (0, 2, 0.8), lens=28)

    elif name == "intercom":
        store(); shelf_unit(-3.2, 3.0, 9, rot=90, seed=1); shelf_unit(3.2, 3.0, 9, rot=-90, seed=2)
        sp = speaker((0, 1.5, 7.9), 1.2)
        for k in range(10):
            r_ = box((0.12, 0.12, 8), (1, 0.9, 0.5), (0, 1.5, 4.0), rot=(R(math.cos(k * 0.63) * 18), R(math.sin(k * 0.63) * 18), 0)); appear_at(r_, f(0.55) + k)
        D = dale((0, -0.8, 0), 0); K(D["neck"], "rotation_euler", f(0.2), (R(-40), 0, 0)); expr(D, f(0.55), eyes="wide", mouth="open"); arms(D, f(0.6), l=(150, 10), r=(150, -10))
        tg = text("RON", 0.6, YEL, (0, 1.0, 6.4), extrude=0.03); appear_at(tg, f(0.3))
        nv = sign("NOBODY HAS\nEVER SEEN HIM", (-1.8, -0.4, 2.6), size=(2.2, 0.05, 0.8), color=WHITE, tcol=INK, tsize=0.2); appear_at(nv, f(0.35))
        caps3("THE BOSS IS RON", "ONLY TALKS THROUGH\nTHE INTERCOM", "LIKE A GODDAMN\nBURNING BUSH", (YEL, WHITE, ORNG), cuts=(0.3, 0.6))
        cam_key(c, 1, (1.5, -6.5, 1.0), (0, 1, 4.0), lens=24); cam_key(c, N, (1.0, -5.5, 0.8), (0, 1.2, 5.0), lens=24)

    elif name == "soup":
        store(); sh = empty("sh", None, (0, 1.5, 0)); box((7, 1.2, 0.08), (0.5, 0.5, 0.52), (0, 0, 1.0), sh); box((7, 0.1, 3), (0.4, 0.4, 0.42), (0, 0.6, 1.5), sh); box((7, 1.2, 0.08), (0.5, 0.5, 0.52), (0, 0, 2.2), sh)
        sign("AISLE 7", (-2.6, 1.4, 2.9), size=(1.4, 0.1, 0.45), color=BLUE, tcol=WHITE, tsize=0.4)
        cans = []
        for k in range(5):
            a = can((-1.6 + k * 0.4, 1.2, 1.05), 0, 0.9); b = can((0.4 + k * 0.4, 1.2, 1.05), 1, 0.9); cans += [a, b]
        fight = f(0.42)
        for i, cc in enumerate(cans):
            base = tuple(cc.location)
            for j, fr in enumerate(range(fight, N, 3)):
                dx = (0.25 if (j + i) % 2 else -0.15) * (1 if i % 2 == 0 else -1)
                K(cc, "location", fr, (base[0] + dx * (1 if i < 5 else -1) + (0.6 if i % 2 == 0 else -0.6) * min(1, (fr - fight) / 20), base[1], base[2] + (0.25 if j % 3 == 0 else 0)))
        D = dale((2.6, -1.2, 0), -20); arms(D, 1, l=(40, 10), r=(70, -10))
        cg = can((0, 0, 0), 0, 0.9, D["hands"][1], angry=False)
        sparks(fight, N, (0, 0.9, 1.9), n=8, spread=1.0, size=0.06)
        caps3("RON SAYS\nAISLE SEVEN", "CHICKEN NOODLE vs\nCREAM OF MUSHROOM", "THE SALTY CANNED\nASSHOLES", (YEL, WHITE, RED), cuts=(0.25, 0.6))
        cam_key(c, 1, (1.2, -2.2, 1.9), (0.2, 1.2, 1.45), lens=30); cam_key(c, N, (0.7, -1.7, 1.8), (0.1, 1.2, 1.45), lens=32)

    elif name == "scrubber":
        store(); shelf_unit(-3.2, 3.0, 9, rot=90, seed=1); shelf_unit(3.2, 3.0, 9, rot=-90, seed=2)
        sc = scrubber((0, 4, 0), 180); cr = crab((0, 1.0, 0.9), 0, 1.1); cr.parent = sc; cr.location = (0, 0.3, 0.9); cr.rotation_euler = (0, 0, R(180))
        K(sc, "location", 1, (0, 4, 0), "LINEAR"); K(sc, "location", N, (0, 2.2, 0), "LINEAR")
        sg = sign("2 MPH", (1.6, 0.5, 2.6), size=(1.4, 0.05, 0.5), color=YEL, tcol=INK, tsize=0.35); appear_at(sg, f(0.3))
        tr = text("FASTEST ON\nTHE NIGHT CREW", 0.32, WHITE, (-1.5, 0.5, 3.2), extrude=0.02); appear_at(tr, f(0.65))
        D = dale((-1.8, -1.5, 0), 20)
        caps3("THE FLOOR-SCRUBBER\nGUY", "A HERMIT CRAB\nIN A HARD HAT", "FASTEST DAMN\nTHING HERE", (WHITE, ORNG, YEL), cuts=(0.3, 0.6))
        cam_key(c, 1, (1.4, -2.0, 1.5), (0, 3, 1.1), lens=28); cam_key(c, N, (1.0, -1.4, 1.4), (0, 2.2, 1.2), lens=30)

    elif name == "lime":
        reset(NIGHT); bpy.context.scene.view_settings.exposure = 0.7
        plane((60, 60), TILE); box((30, 0.3, 9), WALL, (-17.5, 6, 4.5)); box((30, 0.3, 9), WALL, (17.5, 6, 4.5)); box((5, 0.3, 4.5), WALL, (0, 6, 6.75))
        door((0, 6, 0))
        box((20, 20, 0.1), (0.2, 0.2, 0.22), (0, 16, 0)); box((0.15, 0.15, 5), (0.4, 0.4, 0.4), (-4, 12, 2.5)); ball((0.6, 0.6, 0.6), (1, 0.9, 0.6), (-4, 12, 5.0))
        L = lady((0.3, 7.0, 0), 180); arms(L, 1, l=(10, 10), r=(110, -5)); lm = lime(L["hands"][0], (0, -0.1, -0.05), 1.3)
        for j, fr in enumerate(range(f(0.08), f(0.45), 4)): K(L["arms"][1], "rotation_euler", fr, (R(-100 - (15 if j % 2 else 0)), R(5), 0))
        K(L["arms"][1], "rotation_euler", f(0.5), (R(-10), R(-10), 0)); K(L["arms"][0], "rotation_euler", f(0.5), (R(-100), R(10), 0))
        expr(L, f(0.5), eyes="wide")
        D = dale((-1.4, 3.6, 0), 0); D["root"].rotation_euler = (0, 0, R(160))
        t3 = text("3:00 AM", 0.5, WHITE, (-3.5, 5.6, 5.5), extrude=0.02)
        caps3("3 AM, A LADY\nIN A BATHROBE", "ONE LIME", "THE STUBBORN\nOLD BAT", (ROBE, LIME, RED), cuts=(0.3, 0.55))
        cam_key(c, 1, (3.2, -0.5, 2.0), (0.3, 5.5, 1.8), lens=26); cam_key(c, N, (2.4, 0.6, 1.9), (0.3, 6, 1.9), lens=28)

    elif name == "climb":
        store(); shelf_unit(-1.6, 3.0, 9, rot=90, seed=5); shelf_unit(4.6, 3.0, 9, rot=-90, seed=6)
        sign("CEREAL", (1.5, 3.0, 6.8), size=(2.2, 0.1, 0.6), color=YEL, tcol=RED, tsize=0.4)
        hole = box((2.0, 2.0, 0.32), (0.08, 0.08, 0.1), (-0.6, 1.0, 8.2)); appear_at(hole, f(0.6))
        tile = box((1.9, 1.9, 0.06), CEIL, (-0.6, 1.0, 8.0)); K(tile, "location", f(0.58), (-0.6, 1.0, 8.0)); K(tile, "location", f(0.66), (1.5, 1.0, 0.03)); K(tile, "rotation_euler", f(0.66), (R(20), R(40), 0))
        D = dale((-0.6, 1.0, 0), 90)
        K(D["root"], "location", f(0.05), (-0.6, 1.0, 0)); K(D["root"], "location", f(0.6), (-0.6, 1.0, 5.6)); K(D["root"], "location", f(0.85), (-0.6, 1.0, 8.6))
        for j, fr in enumerate(range(f(0.05), f(0.6), 5)): arms(D, fr, l=(170 if j % 2 else 120, 0), r=(120 if j % 2 else 170, 0))
        for k in range(5): bx = box((0.45, 0.2, 0.6), random.Random(k).choice([RED, YEL, BLUE, ORNG]), (-0.9 + k * 0.1, 1.8, 2.5 + k * 0.3)); K(bx, "location", f(0.2) + k * 6, tuple(bx.location)); K(bx, "location", f(0.2) + k * 6 + 8, (bx.location[0] + 1.5, -0.5, 0.1))
        caps3("SICK OF\nTHE INTERCOM", "UP THE\nCEREAL AISLE", "TO FIND RON,\nTHE FACELESS JERK", (WHITE, YEL, RED), cuts=(0.3, 0.6))
        cam_key(c, 1, (4.0, -5.0, 2.0), (-0.6, 1, 2.5), lens=24); cam_key(c, N, (3.5, -5.5, 4.5), (-0.6, 1, 6.5), lens=24)

    elif name == "crawl":
        ceiling_space()
        D = dale((0, -1, 0.1), 0)
        D["root"].rotation_euler = (R(-80), 0, 0)
        K(D["root"], "location", 1, (0, -2, 0.55), "LINEAR"); K(D["root"], "location", N, (0, 6, 0.55), "LINEAR")
        for j, fr in enumerate(range(1, N, 6)): arms(D, fr, l=(150 if j % 2 else 190, 10), r=(190 if j % 2 else 150, -10))
        for k, x in enumerate((-2.5, 2.2, -1.8)):
            cyl(0.5, 0.08, [RED, YEL, BLUE][k], (x, 2 + k * 3, 0.12), verts=16)
        bats = []
        for k in range(4): b = bat((-1.3 + k * 0.7, 9.0, 2.6 - (k % 2) * 0.1), 1.0, 180); b.rotation_euler = (R(180), 0, R(180)); bats.append(b)
        for k, x in enumerate((-2.2, -0.8, 0.6, 2.0)): monitor((x, 11.5, 1.0), 1.0, (0.3, 0.45 + k * 0.05, 0.4), ["AISLE 7", "FROZEN", "DOOR", "DELI"][k])
        for k in range(4): b = bat((-2.0 + k * 1.2, 10.3, 0.5), 1.2, 0); expr_ = None
        lol = text("HA HA", 0.35, WHITE, (0.8, 10.3, 1.7), extrude=0.02); appear_at(lol, f(0.78))
        caps3("ACROSS THE WHOLE\nDAMN STORE", "THREE FRISBEES", "BATS WATCHING\nSECURITY CAMERAS", (WHITE, YEL, PURP), cuts=(0.35, 0.6))
        cam_key(c, 1, (2.5, -5.5, 2.2), (0, 1, 0.5), lens=22); cam_key(c, f(0.6), (2.5, 1.5, 2.2), (0, 6, 0.6), lens=22)
        cam_key(c, N, (1.5, 4.5, 2.2), (0, 10.8, 1.0), lens=24)

    elif name == "ron":
        reset((0.2, 0.2, 0.25)); bpy.context.scene.view_settings.exposure = 0.75
        plane((30, 30), (0.4, 0.38, 0.35)); box((12, 0.3, 6), (0.55, 0.6, 0.55), (0, 3, 3)); box((0.3, 12, 6), (0.55, 0.6, 0.55), (-4, -2, 3))
        box((3.0, 1.2, 1.0), WOOD, (0, 1.2, 0.5)); mic = empty("mic", None, (0.4, 0.9, 1.0)); cyl(0.03, 0.6, BLACK, (0, 0, 0.3), mic, verts=6); ball((0.15, 0.15, 0.2), (0.3, 0.3, 0.32), (0, 0, 0.65), mic)
        sign("RON - MGR", (-1.2, 0.58, 0.7), size=(1.2, 0.05, 0.35), color=WHITE, tcol=INK, tsize=0.2)
        P_, beak, wings = parrot((0, 1.6, 1.0), 180 + 180, 1.2); P_.rotation_euler = (0, 0, 0)
        squawk(beak, f(0.05), f(0.3)); squawk(beak, f(0.75), N)
        sun = text("SUN: NEVER", 0.3, YEL, (1.8, 2.8, 3.2), extrude=0.02); appear_at(sun, f(0.55))
        sg = sign("DELI", (0, 2.8, 4.8), size=(1.6, 0.1, 0.5), color=RED, tcol=WHITE, tsize=0.35)
        D = dale((-2.2, -0.6, 0), -50); expr(D, f(0.3), eyes="wide", mouth="open")
        caps3("A LITTLE ROOM\nOVER THE DELI", "RON IS A PARROT\nIN A TIE", "THE PALE FEATHERED\nSON OF A BITCH", (WHITE, PRED, RED), cuts=(0.3, 0.62))
        cam_key(c, 1, (-1.0, -5.0, 2.4), (0, 1.5, 1.6), lens=26); cam_key(c, N, (0.4, -3.4, 2.2), (0, 1.5, 2.0), lens=30)

    elif name == "rumor":
        reset((0.2, 0.2, 0.25)); bpy.context.scene.view_settings.exposure = 0.75
        plane((30, 30), (0.4, 0.38, 0.35)); box((12, 0.3, 6), (0.55, 0.6, 0.55), (0, 3, 3)); box((3.0, 1.2, 1.0), WOOD, (0, 1.2, 0.5))
        P_, beak, wings = parrot((0, 1.6, 1.0), 0, 1.2); talk_ = squawk(beak, f(0.03), f(0.9))
        for j, fr in enumerate(range(f(0.3), f(0.9), 6)):
            for w in wings: K(w, "rotation_euler", fr, (0, R(40 if j % 2 else 0) * (1 if w.location[0] > 0 else -1), 0))
        bd = empty("board", None, (2.4, 2.7, 2.8)); box((2.4, 0.1, 1.8), WHITE, (0, 0, 0), bd)
        t1 = text("DAYLIGHT", 0.3, INK, (0, -0.1, 0.4), bd); t2 = text("= A RUMOR", 0.3, RED, (0, -0.1, -0.05), bd); t3 = text("- corporate", 0.18, BLUE, (0.3, -0.1, -0.5), bd)
        appear_at(t2, f(0.55)); appear_at(t3, f(0.75))
        cal = sign("DAY SHIFT?\nNEVER HEARD\nOF IT", (-2.4, 2.75, 3.0), size=(1.8, 0.05, 1.0), color=YEL, tcol=INK, tsize=0.18)
        caps3("OVERNIGHTS\nSO LONG", "DAYLIGHT IS\nA RUMOR", "CORPORATE\nMADE IT UP", (WHITE, YEL, BLUE), cuts=(0.3, 0.62))
        cam_key(c, 1, (0.6, -3.0, 2.2), (0.6, 1.8, 2.2), lens=26); cam_key(c, N, (0.8, -3.6, 2.4), (0.8, 2.0, 2.4), lens=24)

    elif name == "roof":
        lid = roof(bg=(0.25, 0.25, 0.45), exp=0.65)
        sky = ball((80, 1, 30), (0.95, 0.55, 0.35), (0, 40, 0))
        lad = empty("lad", None, (3.5, 1.5, 0))
        D = dale((3.5, 1.5, -2.2), 180); K(D["root"], "location", 1, (3.5, 1.5, -2.2)); K(D["root"], "location", f(0.3), (3.5, 1.5, 0)); K(D["root"], "location", f(0.45), (1.5, 1.8, 0)); face(D, 0, f(0.45))
        P_, beak, wings = parrot((0, 0, 0), 0, 0.5); P_.parent = D["torso"]; P_.location = (0.5, 0, 1.0)
        tks = []
        for k in range(4):
            g, legs = turkey((3.5, 1.5, -1.5), 0, 0.7); st = f(0.35) + k * 5
            K(g, "location", st, (3.5, 1.5, -1.5)); K(g, "location", st + 8, (-1.5 + k * 0.9, 2.6, 0)); jog(legs, st, st + 10)
        for k in range(3):
            cc = can((3.5, 1.5, -1.0), k % 2, 0.8); st = f(0.55) + k * 4; K(cc, "location", st, (3.5, 1.5, -1.0)); K(cc, "location", st + 8, (-0.6 + k * 0.5, 0.6, 0))
        cr = crab((3.5, 1.5, -1.0), 0, 0.6); K(cr, "location", f(0.75), (3.5, 1.5, -1.0)); K(cr, "location", N, (3.5, 0.5, 0))
        t = text("5:45 AM", 0.5, WHITE, (-5, 6, 4.0), extrude=0.02)
        caps3("A QUARTER\nTO SIX", "UP THE\nROOF LADDER", "SUNRISE OVER\nLUBBOCK", (WHITE, YEL, ORNG), cuts=(0.3, 0.6))
        cam_key(c, 1, (0, -7.5, 2.4), (2, 2, 0.8), lens=24); cam_key(c, N, (-1, -7.0, 2.0), (1, 2, 1.0), lens=24)

    elif name == "sunrise":
        roof(bg=DAWN, exp=0.6)
        sun = ball((8, 8, 8), (1.0, 0.85, 0.2), (0, 30, -4)); K(sun, "location", f(0.05), (0, 30, -4)); K(sun, "location", f(0.4), (0, 30, 4.5))
        for k in range(12):
            r_ = box((0.3, 0.3, 14), (1, 0.9, 0.4), (0, 30, 4.5), rot=(R(90), 0, R(k * 30)))
            appear_at(r_, f(0.42))
        D = dale((0, 0, 0), 180); P_, beak, wings = parrot((-1.6, 0.2, 0), 180, 0.7); cr = crab((2.2, -0.5, 0), 180, 0.7)
        tks = [turkey((-3 + k * 1.2, 1.5, 0), 180, 0.7) for k in range(3)] + [turkey((1.5 + k * 1.2, 1.5, 0), 180, 0.7) for k in range(2)]
        cs = [can((-0.8 + k * 0.6, -1.0, 0), k % 2, 0.7) for k in range(3)]
        sc = f(0.45)
        expr(D, sc, eyes="closed", mouth="huge"); arms(D, sc, l=(165, -25), r=(165, 25)); squawk(beak, sc, N)
        for w in wings: K(w, "rotation_euler", sc, (R(-150), 0, 0))
        for g, legs in tks: hop(g, sc, N, h=0.3)
        for cc in cs: hop(cc, sc, N, h=0.4, rate=4)
        aa = text("AAAAAAA!", 0.8, RED, (0, -2.5, 3.6), extrude=0.03); appear_at(aa, sc + 2)
        puff((0, 0, 2.0), sc, n=8, col=(0.9, 0.9, 0.9), size=0.4)
        caps3("THE SUN\nCOMES UP", "EVERY ONE OF\nTHEM SCREAMS", "LIKE GODDAMN\nVAMPIRES", (YEL, WHITE, RED), cuts=(0.3, 0.6))
        cam_key(c, 1, (0, 9, 2.0), (0, 0, 1.4), lens=24); cam_key(c, N, (0, 7, 1.6), (0, 0, 1.4), lens=26)
        shake(None, sc, sc + 20, amp=0.12)

    elif name == "hatch":
        lid = roof(bg=DAWN, exp=0.6)
        P_, beak, wings = parrot((2.5, 0.5, 0), 60, 0.8); K(P_, "location", f(0.15), (2.5, 0.5, 0)); K(P_, "location", f(0.3), (3.5, 1.5, 0.6)); K(P_, "location", f(0.4), (3.5, 1.5, -1.5)); squawk(beak, 1, f(0.3))
        K(lid, "rotation_euler", f(0.4), (R(110), 0, 0)); K(lid, "rotation_euler", f(0.45), (0, 0, 0))
        tx = bubble("OVERRATED.", (3.5, 0.5, 2.6), col=INK, w=1.8, h=0.5, ts=0.24); appear_at(tx, f(0.08)); hide_from(tx, f(0.42))
        for k in range(5):
            g, legs = turkey((-3 + k * 1.3, 0.5, 0), 0, 0.8, wet=True); run_loop(g, legs, f(0.5), N, (-1, 0.5, 0), 2.2, ph=k * 1.2, speed=2.0)
            h.drips(g, [(0, -0.2, 0.6), (0.3, 0, 0.5)], f(0.5), N)
        pn = text("PANIC", 0.7, RED, (-1, -1.5, 3.0), extrude=0.03); appear_at(pn, f(0.6))
        D = dale((0.5, -2.0, 0), 0)
        caps3("IT'S OVERRATED", "BACK DOWN\nTHE HATCH", "TURKEYS THAWING,\nPANICKING LIKE HELL", (WHITE, PRED, (0.5, 0.8, 1.0)), cuts=(0.3, 0.5))
        cam_key(c, 1, (0.5, -8.0, 2.8), (1.5, 0.8, 0.8), lens=26); cam_key(c, N, (-0.5, -8.0, 3.0), (-0.5, 0.5, 0.8), lens=24)

    elif name == "dayshift":
        reset((0.6, 0.8, 0.98)); bpy.context.scene.view_settings.exposure = 0.7
        plane((60, 60), TILE); box((30, 0.3, 9), WALL, (-17.5, 6, 4.5)); box((30, 0.3, 9), WALL, (17.5, 6, 4.5)); box((5, 0.3, 4.5), WALL, (0, 6, 6.75))
        panes = door((0, 6, 0)); box((20, 20, 0.1), (0.4, 0.4, 0.42), (0, 16, 0))
        for i, p in enumerate(panes): K(p, "location", f(0.08), tuple(p.location)); K(p, "location", f(0.2), (p.location[0] + (-1.9 if i == 0 else 1.9), 0, 0))
        reg = empty("reg", None, (2.0, 1.0, 0)); box((2.4, 1.0, 1.0), (0.3, 0.3, 0.32), (0, 0, 0.5), reg); box((0.6, 0.5, 0.4), BLACK, (0, 0, 1.2), reg)
        M = person("mgr", shirt=(0.95, 0.85, 0.2), pants=(0.2, 0.2, 0.25), hat=None, belly=False, mustache=False, hair=(0.9, 0.75, 0.3), tie=BLUE)
        M["root"].location = (2.0, 2.0, 0); face(M, 180); expr(M, 1, mouth="open")
        L = lady((0.3, 7.5, 0), 180); K(L["root"], "location", f(0.2), (0.3, 7.5, 0)); K(L["root"], "location", f(0.45), (1.6, 0.0, 0)); face(L, 120, f(0.45))
        lime(L["hands"][0], (0, -0.1, -0.05), 1.3); arms(L, f(0.5), l=(80, 10), r=(80, -10))
        bl = sign("$100", (0, -0.15, -0.05), size=(0.6, 0.02, 0.3), color=BILL, tcol=(0.1, 0.3, 0.1), tsize=0.15, parent=L["hands"][1]); appear_at(bl, f(0.55))
        ch = text("CHANGE: $99.71", 0.25, (0.2, 0.6, 0.2), (2.0, 0.4, 2.2), extrude=0.02); appear_at(ch, f(0.75))
        caps3("THE DAY SHIFT\nUNLOCKS THE DOORS", "ONE LIME,\nA HUNDRED-DOLLAR BILL", "THE COLD-BLOODED\nMENACE", (YEL, LIME, RED), cuts=(0.3, 0.62))
        cam_key(c, 1, (-1.5, -5.5, 2.4), (0.8, 4, 1.6), lens=26); cam_key(c, N, (-0.5, -4.5, 2.2), (1.4, 0.8, 1.5), lens=28)

    elif name == "writeup":
        reset((0.6, 0.8, 0.98)); bpy.context.scene.view_settings.exposure = 0.7
        plane((60, 60), TILE); box((60, 0.3, 9), WALL, (0, 14, 4.5)); shelf_unit(-3.2, 3.0, 9, rot=90, empty_shelf=True, seed=1); shelf_unit(3.2, 3.0, 9, rot=-90, empty_shelf=True, seed=2)
        sign("AISLE 7", (0, 6, 4.0), size=(2, 0.1, 0.6), color=BLUE, tcol=WHITE, tsize=0.4)
        rnd = random.Random(4)
        for k in range(36):
            cc = can((rnd.uniform(-2.5, 2.5), rnd.uniform(-1, 6), 0.3), k % 2, 0.8, angry=(k % 3 == 0)); cc.rotation_euler = (R(90 if k % 2 else rnd.uniform(0, 30)), 0, R(rnd.uniform(0, 360)))
        for k in range(5): box((rnd.uniform(0.6, 1.4), rnd.uniform(0.6, 1.4), 0.02), (0.9, 0.8, 0.45) if k % 2 else (0.85, 0.3, 0.2), (rnd.uniform(-2, 2), rnd.uniform(0, 5), 0.02))
        D = dale((-0.8, -1.0, 0), 20); expr(D, 1, eyes="closed")
        M = person("mgr", shirt=(0.95, 0.85, 0.2), pants=(0.2, 0.2, 0.25), hat=None, belly=False, mustache=False, hair=(0.9, 0.75, 0.3), tie=BLUE)
        M["root"].location = (0.9, -1.2, 0); face(M, -30); expr(M, 1, mouth="open"); arms(M, 1, l=(70, 0), r=(80, -10))
        cb = sign("WRITE-UP", (0, -0.2, 0), size=(0.6, 0.05, 0.8), color=WHITE, tcol=RED, tsize=0.12, parent=M["hands"][0])
        for j, fr in enumerate(range(1, N, 8)): K(M["root"], "location", fr, (0.9, -1.2, 0.15 if j % 2 else 0))
        sm = text(":)", 0.4, YEL, (1.4, -1.2, 2.8), extrude=0.02); appear_at(sm, f(0.4))
        st = text("WRITTEN UP", 0.5, RED, (0, -1.9, 3.0), extrude=0.03); appear_at(st, f(0.62))
        caps3("AISLE SEVEN:\nA WAR ZONE OF SOUP", "THE DAY MANAGER\nWRITES DALE UP", "THE CHIPPER\nLITTLE PRICK", (WHITE, YEL, RED), cuts=(0.32, 0.62))
        cam_key(c, 1, (2.5, -6.5, 3.4), (0, 2, 0.6), lens=24); cam_key(c, N, (1.4, -5.2, 2.4), (0, -0.8, 1.6), lens=28)

    elif name == "home":
        reset((0.3, 0.25, 0.25)); bpy.context.scene.view_settings.exposure = 0.7
        plane((30, 30), (0.4, 0.3, 0.25)); box((12, 0.3, 6), (0.6, 0.55, 0.65), (0, 3, 3)); box((0.3, 12, 6), (0.6, 0.55, 0.65), (-4, -2, 3))
        win = box((2.4, 0.32, 1.8), (1.0, 0.92, 0.5), (1.5, 2.95, 3.2))
        sunb = box((2.0, 3.0, 0.03), (1.0, 0.9, 0.5), (1.5, 0.8, 0.02)); hide_from(sunb, f(0.45))
        cur = []
        for d in (-1, 1):
            cc = box((1.4, 0.2, 2.6), BLACK, (1.5 + d * 2.0, 2.8, 3.2)); K(cc, "location", f(0.3), tuple(cc.location)); K(cc, "location", f(0.45), (1.5 + d * 0.65, 2.8, 3.2)); cur.append(cc)
        bed = empty("bed", None, (-1.0, 0.5, 0)); box((2.2, 3.6, 0.7), WOOD, (0, 0, 0.35), bed); box((2.1, 3.4, 0.3), (0.3, 0.35, 0.5), (0, 0, 0.8), bed); box((1.2, 0.5, 0.3), WHITE, (0, 1.4, 0.95), bed)
        D = dale((1.5, -1.5, 0), 180); K(D["root"], "location", f(0.5), (1.5, -1.5, 0)); K(D["root"], "location", f(0.62), (-1.0, 0.3, 1.3)); K(D["root"], "rotation_euler", f(0.5), (0, 0, R(180)))
        K(D["root"], "rotation_euler", f(0.62), (R(-90), 0, R(180))); expr(D, f(0.62), eyes="closed", mouth="open")
        arms(D, f(0.62), l=(0, 5), r=(0, 5))
        t7 = text("7:00 AM", 0.4, YEL, (-2.5, 2.8, 4.4), extrude=0.02)
        for k in range(3): z_ = text("Z", 0.35 + k * 0.1, WHITE, (-0.6 + k * 0.4, 0.5, 2.0 + k * 0.5), extrude=0.02); appear_at(z_, f(0.72) + k * 5)
        caps3("HOME AT SEVEN,\nSUN IN HIS EYES", "BLACKOUT\nCURTAINS", "LIKE A ROCK\nIN A COFFIN", (YEL, WHITE, PURP), cuts=(0.3, 0.6))
        cam_key(c, 1, (3.0, -5.5, 2.6), (0.5, 0.5, 1.6), lens=24); cam_key(c, N, (2.2, -4.8, 2.6), (-0.5, 0.5, 1.2), lens=26)

    elif name == "alarm":
        reset((0.05, 0.05, 0.1)); bpy.context.scene.view_settings.exposure = 0.8
        plane((30, 30), (0.3, 0.22, 0.2)); box((12, 0.3, 6), (0.35, 0.32, 0.4), (0, 3, 3))
        bed = empty("bed", None, (-1.0, 0.5, 0)); box((2.2, 3.6, 0.7), WOOD, (0, 0, 0.35), bed); box((2.1, 3.4, 0.3), (0.3, 0.35, 0.5), (0, 0, 0.8), bed); box((1.2, 0.5, 0.3), WHITE, (0, 1.4, 0.95), bed)
        D = dale((-1.0, 0.3, 1.3), 180); D["root"].rotation_euler = (R(-90), 0, R(180)); expr(D, 1, eyes="closed")
        K(D["root"], "rotation_euler", f(0.12), (R(-90), 0, R(180))); K(D["root"], "rotation_euler", f(0.2), (0, 0, R(180))); K(D["root"], "location", f(0.2), (-1.0, 0.3, 0.6)); expr(D, f(0.18), eyes="wide", mouth="open")
        ns = empty("ns", None, (1.0, 1.0, 0)); box((0.9, 0.9, 1.0), WOOD, (0, 0, 0.5), ns)
        ck = empty("ck", None, (1.0, 1.0, 1.0)); box((0.8, 0.35, 0.45), BLACK, (0, 0, 0.22), ck); tm = text("9:30 PM", 0.16, RED, (0, -0.19, 0.22), ck, extrude=0.01)
        for j, fr in enumerate(range(f(0.02), f(0.35), 3)): K(ck, "location", fr, (1.0 + (0.04 if j % 2 else -0.04), 1.0, 1.0))
        bu = bubble("AISLE SEVEN,\nDALE.", (1.0, 0.4, 2.3), col=INK, w=1.6, h=0.7, ts=0.3); appear_at(bu, f(0.55))
        for k in range(5): zz = text("~", 0.3, YEL, (1.0 + random.Random(k).uniform(-0.6, 0.6), 0.6, 1.6 + k * 0.1), extrude=0.02); appear_at(zz, f(0.5) + k * 3)
        caps3("9:30 PM,\nTHE ALARM", "RON'S VOICE\nCRACKLES OUT", "AISLE SEVEN,\nDALE", (RED, WHITE, YEL), cuts=(0.3, 0.58))
        cam_key(c, 1, (1.8, -5.0, 2.2), (-0.2, 0.8, 1.4), lens=26); cam_key(c, N, (1.4, -4.3, 2.0), (0.0, 0.8, 1.5), lens=28)

    h.finalize_caps()
    bpy.context.scene.frame_set(1)
    return N


if __name__ == "__main__":
    k = int(sys.argv[1]); N = int(sys.argv[2]); out = sys.argv[3]
    build(SHOTS[k][1], N)
    from kit import render_frames
    render_frames(out, N)
