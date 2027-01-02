"""Episode 81: Eleven Foot Eight (random pick 2026-12-31-A)."""
import sys, random, math
sys.path.insert(0, "/home/claude/deadhead-dale/studio")

S = [l for l in '''Dale's GPS sends him down a side street in Lock Haven, Pennsylvania, straight at a railroad bridge marked eleven foot eight, and his trailer is thirteen-six, goddamn it.
The bridge has a face carved in the stone, grinning, with strips of peeled-off truck roof stuck in its teeth like spinach.
It says, come on in, big boy, I've opened up nicer trucks than this rusty piece of shit.
The GPS says, in a sweet lady voice, continue straight, and Dale tells it to shut up, you lying bitch.
He can't back up, because a minivan, a school bus and a hearse are lined up behind him, laying on their horns like assholes.
Half the town comes out with lawn chairs and popcorn, because this bridge eats a truck every Tuesday, and it's goddamn Tuesday.
A possum is selling T-shirts that say I SAW THE BRIDGE WIN, and he's already sold out of Dale's size, the rude little shit.
Dale calls dispatch, and dispatch asks if he can just kind of squeeze, which is the dumbest fucking thing anybody's said to him all year.
He walks across the street to the diner, and the waitress is a little covered bridge from Vermont, and it turns out she's the bridge's ex-wife.
She pours him a coffee and says that stone bastard was never any good with trucks, but he's ticklish as hell, right under the third arch.
A freight train stops on top of the bridge so the crew can watch, and the engineer yells down, twenty bucks says he scalps it.
Dale lets the air out of all eighteen tires, which every trucker knows buys you about three damn inches, and it's still not enough.
So he climbs up on the trailer with a feather duster from the diner and goes to work under the third arch.
The bridge giggles, then snorts, then laughs so hard it arches up like a cat, with the whole damn freight train bouncing on top.
Dale jumps in the cab and creeps through at four miles an hour, the roof scraping one long squeal, and the whole town holding its goddamn breath.
He pops out the other side with his roof still on, and the town boos like hell, because the possum's stuck with three hundred T-shirts.
Two blocks later the GPS says, recalculating, turn left, and Dale, like a goddamn idiot, turns left.'''.split("\n")]

SHOTS = list(enumerate(['gps', 'grin', 'bigboy', 'lady', 'behind', 'town', 'possum', 'dispatch', 'diner',
                        'coffee', 'train', 'tires', 'duster', 'laugh', 'creep', 'boo', 'left']))

SFX = {"gps": [(0.05, "truckstart", 0.4), (0.55, "signbend", 0.3)],
       "grin": [(0.2, "stonerumble", 0.5), (0.7, "paperrip", 0.3)],
       "bigboy": [(0.1, "bridgelaugh", 0.35), (0.8, "trombone", 0.3)],
       "lady": [(0.1, "ding", 0.3), (0.6, "truckerargue", 0.25)],
       "behind": [(0.05, "vanhonks", 0.8), (0.55, "horn", 0.4)],
       "town": [(0.1, "chairfold", 0.5), (0.45, "crowd", 0.3), (0.8, "clockchime", 0.35)],
       "possum": [(0.15, "ferretchitter", 0.6), (0.7, "receipt", 0.4)],
       "dispatch": [(0.05, "dispatchradio", 0.6), (0.8, "rimshot", 0.3)],
       "diner": [(0.05, "doorbell", 0.4), (0.3, "tinydiner", 0.4), (0.75, "gasp", 0.4)],
       "coffee": [(0.1, "funnelflush", 0.25), (0.7, "whispers", 0.4)],
       "train": [(0.05, "jakebrake", 0.3), (0.3, "grind", 0.4), (0.75, "truckerargue", 0.2)],
       "tires": [(0.05, "tirehiss", 0.8), (0.7, "youlose", 0.4)],
       "duster": [(0.05, "ladderrun", 0.4), (0.4, "featherpoof", 0.5)],
       "laugh": [(0.05, "bridgelaugh", 0.9), (0.6, "houseshake", 0.4)],
       "creep": [(0.08, "roofsqueal", 0.8), (0.75, "slowmo", 0.3)],
       "boo": [(0.05, "tada", 0.3), (0.25, "townboo", 0.8), (0.8, "sob", 0.3)],
       "left": [(0.2, "intercom", 0.4), (0.6, "whoosh", 0.3), (0.85, "scratch", 0.3)]}

STONE = (0.55, 0.52, 0.48); STONE2 = (0.45, 0.42, 0.38); ASPH = (0.28, 0.28, 0.3); BRICK = (0.62, 0.3, 0.22)
RED = (0.88, 0.1, 0.08); YEL = (0.98, 0.82, 0.15); BLUE = (0.15, 0.3, 0.7); COVER = (0.7, 0.15, 0.12)
POSSUM = (0.62, 0.62, 0.64); PINK = (0.98, 0.6, 0.7); TRAIN = (0.15, 0.2, 0.35); RUST = (0.55, 0.3, 0.15)
SKY = (0.62, 0.75, 0.9); COFFEE = (0.3, 0.18, 0.08); GRASS = (0.42, 0.6, 0.32); BUSY = (0.98, 0.75, 0.1)


def build(name, N):
    import bpy
    from kit import (reset, person, cam_key, arms, walk, expr, talk, face, hide_from, K, box, ball, cyl, cone, plane, text, empty,
                     R, WHITE, BLACK, SKIN, BROWN, MOUTH, sign, confetti, shake, car, semi, phone)
    from common import tools
    h = tools(N); f = h.f; appear_at = h.appear_at; caps3 = h.caps3; mouth_go = h.mouth_go; facebits = h.facebits
    hop = h.hop; puff = h.puff; sparks = h.sparks; bubble = h.bubble; c = None

    def dale(loc, rot=0):
        D = person("dale"); D["root"].location = loc; face(D, rot); return D

    def towny(k, loc, rot=180):
        sh = [(0.2, 0.3, 0.6), (0.7, 0.2, 0.3), (0.2, 0.5, 0.3), (0.55, 0.35, 0.2), (0.4, 0.4, 0.45), (0.95, 0.5, 0.1)][k % 6]
        P = person(f"t{k}", shirt=sh, pants=(0.2, 0.2, 0.25), hat=None, belly=k % 3 == 0, mustache=k % 4 == 0,
                   hair=[(0.85, 0.85, 0.85), (0.9, 0.75, 0.3), BROWN, (0.15, 0.1, 0.05)][k % 4])
        P["root"].location = loc; face(P, rot); return P

    def bridge(loc=(0, 0, 0), face_on=True, train=False):
        """Stone railroad bridge across a road running along y. Center arch (the third of five) over the road at x=0."""
        g = empty("bridge", None, loc)
        top = empty("deck", g, (0, 0, 0))
        box((30, 3.0, 1.8), STONE, (0, 0, 4.5), top)
        box((30, 3.2, 0.3), STONE2, (0, 0, 5.5), top)
        for k, x in enumerate((-12.5, -7.5, -2.5, 2.5, 7.5, 12.5)):
            box((1.2, 3.0, 3.6), STONE2, (x + (0.6 if x < 0 else -0.6), 0, 1.8), g)
        for k, x in enumerate((-10, -5, 0, 5, 10)):
            for s_ in (-1, 1): box((0.9, 3.0, 0.9), STONE, (x + s_ * 1.7, 0, 3.5), top, rot=(0, R(45), 0))
            text(str(k + 1), 0.35, (0.9, 0.9, 0.85), (x, -1.55, 4.9), top, extrude=0.01)
        sign("CLEARANCE 11'-8\"", (0, -1.6, 4.2), size=(3.4, 0.08, 0.5), color=YEL, tcol=BLACK, tsize=0.28, parent=top)
        parts = dict(root=g, top=top)
        if face_on:
            fc = empty("bface", top, (0, -1.55, 4.75))
            for x in (-1.6, 1.6):
                box((0.9, 0.08, 0.5), (0.9, 0.9, 0.85), (x, 0, 0.35), fc); box((0.4, 0.1, 0.4), BLACK, (x, -0.02, 0.33), fc)
                box((1.0, 0.1, 0.15), STONE2, (x, -0.02, 0.72), fc, rot=(0, R(12 if x < 0 else -12), 0))
            mth = empty("bm", fc, (0, 0, -0.3)); box((5.0, 0.1, 0.5), (0.2, 0.05, 0.05), (0, -0.02, 0), mth)
            for k in range(9):
                box((0.42, 0.12, 0.3), WHITE, (-2.0 + k * 0.5, -0.04, 0.12), mth)
                if k % 3 == 1: box((0.15, 0.14, 0.55), (0.9, 0.9, 0.92) if k != 4 else RED, (-2.0 + k * 0.5, -0.06, 0.0), mth, rot=(0, R(20), 0))
            parts["mouth"] = mth; parts["face"] = fc
        if train:
            tr = empty("train", top, (0, 0, 5.65))
            for k in range(6):
                cx = -12 + k * 4.6
                box((4.2, 2.4, 2.4 if k else 3.0), TRAIN if k == 0 else RUST, (cx, 0, 1.3 if k else 1.6), tr)
                for wx in (-1.4, 1.4): cyl(0.35, 2.5, BLACK, (cx + wx, 0, 0.3), tr, rot=(R(90), 0, 0), verts=10)
            text("PRR", 0.5, YEL, (-12, -1.22, 1.9), tr, extrude=0.01)
            parts["train"] = tr
        return parts

    def town_street(exp=0.6, bridge_face=True, train=False):
        reset(SKY); bpy.context.scene.view_settings.exposure = exp
        plane((300, 300), GRASS); plane((10, 300), ASPH, (0, 0, 0.01))
        for y in range(-120, 120, 8): box((0.2, 3, 0.01), YEL, (0, y, 0.02))
        box((3, 300, 0.2), (0.7, 0.7, 0.7), (-6.5, 0, 0.1)); box((3, 300, 0.2), (0.7, 0.7, 0.7), (6.5, 0, 0.1))
        rnd = random.Random(5)
        for k in range(10):
            for s_ in (-1, 1):
                x = s_ * 12; y = -70 + k * 9
                box((7, 7, rnd.uniform(4, 8)), rnd.choice([BRICK, (0.75, 0.7, 0.6), (0.5, 0.55, 0.6)]), (x, y, 2.5))
        return bridge((0, 8, 0), face_on=bridge_face, train=train)

    def gps_unit(loc, parent=None, s=1.0):
        g = empty("gps", parent, loc); g.scale = (s,) * 3
        box((1.2, 0.15, 0.8), (0.1, 0.1, 0.12), (0, 0, 0), g); box((1.1, 0.05, 0.7), (0.5, 0.8, 0.95), (0, -0.08, 0), g)
        for x in (-0.18, 0.18): box((0.1, 0.03, 0.12), BLACK, (x, -0.11, 0.12), g)
        box((0.24, 0.03, 0.06), PINK, (0, -0.11, -0.12), g)
        for x in (-0.3, 0.3): box((0.1, 0.03, 0.08), (0.98, 0.5, 0.6), (x, -0.11, -0.02), g)  # blush
        return g

    def possum(loc, rot=0, s=1.0):
        g = empty("possum", None, loc); g.scale = (s,) * 3; g.rotation_euler = (0, 0, R(rot))
        ball((0.6, 0.55, 0.75), POSSUM, (0, 0, 0.45), g)
        hd = empty("ph", g, (0, -0.1, 0.9)); ball((0.45, 0.5, 0.4), WHITE, (0, 0, 0), hd)
        cone(0.14, 0.02, 0.35, WHITE, (0, -0.35, -0.05), hd, rot=(R(90), 0, 0), verts=6); ball((0.08, 0.08, 0.08), PINK, (0, -0.53, -0.05), hd)
        for x in (-0.12, 0.12): box((0.07, 0.04, 0.08), BLACK, (x, -0.22, 0.08), hd); ball((0.15, 0.05, 0.15), PINK, (x * 1.8, 0, 0.2), hd)
        cyl(0.05, 0.9, PINK, (0, 0.5, 0.25), g, rot=(R(70), 0, 0), verts=6)
        return dict(root=g, head=hd)

    def covered(loc, rot=0):
        """Little covered bridge waitress."""
        g = empty("cov", None, loc); g.rotation_euler = (0, 0, R(rot))
        box((1.4, 0.9, 1.2), COVER, (0, 0, 1.2), g)
        for s_ in (-1, 1): box((0.9, 1.0, 0.1), (0.25, 0.25, 0.28), (s_ * 0.38, 0, 1.98), g, rot=(0, R(-s_ * 35), 0))
        box((0.9, 0.1, 0.8), (0.15, 0.08, 0.05), (0, -0.46, 1.05), g)  # portal
        for x in (-0.3, 0.3):
            box((0.12, 0.12, 0.6), COVER, (x, 0, 0.3), g)
        box((0.8, 0.05, 0.5), WHITE, (0, -0.5, 0.9), g)  # apron
        m = facebits(g, (0, -0.47, 1.5), s=0.7)
        arms_ = []
        for s_ in (-1, 1):
            a = empty("ca", g, (s_ * 0.75, 0, 1.4)); box((0.15, 0.15, 0.6), COVER, (0, 0, -0.3), a); arms_.append(a)
        text("VT", 0.2, WHITE, (0.5, -0.46, 0.75), g, extrude=0.01)
        return dict(root=g, mouth=m, arms=arms_)

    def dash_cab(exp=0.6):
        reset(SKY); bpy.context.scene.view_settings.exposure = exp
        plane((300, 300), GRASS, (0, 0, -1)); plane((10, 300), ASPH, (0, 0, -0.99))
        b = bridge((0, 30, -1), face_on=True)
        cab = empty("cab", None, (0, 0, 0))
        box((3.0, 0.2, 1.0), (0.6, 0.1, 0.08), (0, -0.8, 0.2), cab)
        for x in (-1.5, 1.5): box((0.15, 0.2, 2.8), (0.6, 0.1, 0.08), (x, -0.8, 1.5), cab)
        box((3.0, 0.8, 0.5), (0.15, 0.15, 0.17), (0, -0.3, 0.9), cab)  # dash
        box((3.2, 0.2, 3.5), (0.5, 0.1, 0.08), (0, 2.2, 1.5), cab)  # back wall
        D = dale((0, 1.0, -0.2), 0)
        wh = cyl(0.38, 0.08, (0.1, 0.1, 0.1), (0, 0.35, 1.2), cab, rot=(R(75), 0, 0), verts=14)
        arms(D, 1, l=(70, 0), r=(70, 0))
        return D, b

    # ------------------------------------------------------------ shots
    if name == "gps":
        b = town_street(); T = semi((0, -20, 0), 180, label="DALE FREIGHT")
        K(T, "location", 1, (1.5, -16, 0)); K(T, "location", f(0.8), (1.5, 1, 0))
        bb = sign("11'-8\"", (1.5, 6.4, 3.6), size=(1.6, 0.08, 0.6), color=YEL, tcol=BLACK, tsize=0.4)
        t136 = text("13'-6\"", 0.6, RED, (-1.5, -4, 5.0), extrude=0.03); appear_at(t136, f(0.7))
        g = gps_unit((0, 0, 0), None, 1.0); g.location = (-3.2, -1, 5.2); appear_at(g, f(0.15))
        ar = cone(0.3, 0, 0.7, (0.2, 0.9, 0.3), (-3.2, -1.2, 6.0), rot=(0, 0, 0), verts=3); appear_at(ar, f(0.15))
        caps3("LOCK HAVEN,\nPENNSYLVANIA", "ELEVEN FOOT EIGHT", "HIS TRAILER IS\nTHIRTEEN-SIX, GODDAMN IT", (WHITE, YEL, RED), cuts=(0.35, 0.62))
        cam_key(c, 1, (-7.5, -10, 3.6), (0.5, 4, 3.6), lens=22); cam_key(c, N, (-7.0, -8, 3.4), (0.5, 5, 3.8), lens=22)

    elif name == "grin":
        b = town_street()
        for j, fr in enumerate(range(f(0.1), N, 10)): K(b["mouth"], "rotation_euler", fr, (0, R(2 if j % 2 else -2), 0))
        sp = text("LIKE SPINACH", 0.35, (0.4, 0.9, 0.4), (3.5, 6.2, 3.0), extrude=0.02); appear_at(sp, f(0.7))
        caps3("A FACE CARVED\nIN THE STONE", "GRINNING", "TRUCK ROOF\nIN ITS TEETH", (WHITE, YEL, (0.4, 0.9, 0.4)), cuts=(0.3, 0.5))
        cam_key(c, 1, (0, -4, 3.2), (0, 8, 4.8), lens=26); cam_key(c, N, (0, -1.5, 3.6), (0, 8, 4.8), lens=28)

    elif name == "bigboy":
        b = town_street(); T = semi((1.5, 1, 0), 180)
        for j, fr in enumerate(range(f(0.05), f(0.85), 4)): K(b["mouth"], "scale", fr, (1, 1, 2.2 if j % 2 else 1), "CONSTANT")
        K(b["mouth"], "scale", f(0.86), (1, 1, 1), "CONSTANT")
        bb = bubble("COME ON IN,\nBIG BOY.", (-0.8, 6.0, 6.8), col=RED, w=3.4, h=1.1, ts=0.38); appear_at(bb, f(0.08))
        b2 = bubble("NICER TRUCKS THAN\nTHIS RUSTY PIECE OF SHIT", (-0.8, 6.0, 6.8), col=RED, w=4.2, h=1.1, ts=0.32); appear_at(b2, f(0.45)); hide_from(bb, f(0.45))
        caps3("COME ON IN,\nBIG BOY", "I'VE OPENED UP\nNICER TRUCKS", "THIS RUSTY\nPIECE OF SHIT", (YEL, WHITE, RED), cuts=(0.3, 0.6))
        cam_key(c, 1, (-3.5, -6, 2.0), (0.0, 8, 5.0), lens=24); cam_key(c, N, (-3.0, -4.5, 2.0), (0.0, 8, 5.2), lens=24)

    elif name == "lady":
        D, b = dash_cab()
        g = gps_unit((1.0, -0.4, 1.6), None, 0.6)
        m = box((0.24, 0.03, 0.12), PINK, (1.0, -0.48, 1.53)); m["_s"] = (0.24, 0.03, 0.12); mouth_go(m, f(0.05), f(0.35), amt=2.0)
        bl = bubble("CONTINUE\nSTRAIGHT", (1.0, -0.6, 2.3), col=(0.8, 0.2, 0.5), w=1.4, h=0.55, ts=0.17)
        appear_at(bl, f(0.08)); hide_from(bl, f(0.45))
        talk(D, f(0.5), f(0.9)); expr(D, f(0.5), eyes="wide", mouth="huge")
        bd = bubble("SHUT UP, YOU\nLYING BITCH.", (-0.7, 0.6, 2.9), col=RED, w=1.8, h=0.6, ts=0.19); appear_at(bd, f(0.5))
        caps3("IN A SWEET\nLADY VOICE", "CONTINUE\nSTRAIGHT", "SHUT UP, YOU\nLYING BITCH", ((1.0, 0.6, 0.8), WHITE, RED), cuts=(0.25, 0.48))
        cam_key(c, 1, (0.5, -3.2, 2.2), (0.3, 0.6, 2.0), lens=22); cam_key(c, N, (0.4, -2.8, 2.2), (0.2, 0.6, 2.1), lens=24)

    elif name == "behind":
        town_street()
        T = semi((1.5, 1, 0), 180)
        vans = []
        v = empty("van", None, (1.5, -17, 0)); box((2.0, 4.4, 1.6), (0.55, 0.6, 0.65), (0, 0, 1.2), v); box((1.9, 2.5, 0.7), (0.55, 0.75, 0.9), (0, -0.4, 1.9), v)
        bus = empty("bus", None, (1.5, -24, 0)); box((2.6, 8, 3.0), BUSY, (0, 0, 1.9), bus); box((2.65, 6, 0.6), (0.55, 0.75, 0.9), (0, 0, 2.6), bus)
        text("SCHOOL BUS", 0.35, BLACK, (0, 4.02, 3.1), bus, rot=(R(90), 0, R(180)), extrude=0.01)
        hr = empty("hearse", None, (1.5, -33, 0)); box((2.0, 5.5, 1.5), BLACK, (0, 0, 1.2), hr); box((1.9, 3.5, 0.8), (0.1, 0.1, 0.1), (0, 0.6, 2.2), hr)
        for x in (-0.6, 0.6): box((0.3, 0.05, 0.3), WHITE, (x, 2.76, 2.2), hr)
        for k, (o, z) in enumerate(((v, 3.0), (bus, 4.2), (hr, 3.0))):
            for j in range(3):
                t = text("HONK", 0.45, RED if j % 2 else YEL, (o.location.x - 1.6 + j * 1.6, o.location.y + 3, z + (j % 2) * 0.4), rot=(R(90), 0, R(180)), extrude=0.02)
                appear_at(t, f(0.05 + k * 0.12 + j * 0.05))
        caps3("CAN'T\nBACK UP", "MINIVAN, SCHOOL BUS\nAND A HEARSE", "LAYING ON THEIR\nHORNS LIKE ASSHOLES", (WHITE, YEL, RED), cuts=(0.2, 0.5))
        # rear view from above the trailer looking back (+y is behind the truck)
        cam_key(c, 1, (-4.5, -9, 7.0), (1.5, -24, 1.5), lens=22); cam_key(c, N, (-4.5, -10, 6.5), (1.5, -26, 1.5), lens=24)

    elif name == "town":
        b = town_street(); T = semi((1.5, 1, 0), 180)
        rnd = random.Random(8)
        for k in range(16):
            x = -6.5 + (k % 2) * 0.0 + (k // 8) * 13; y = -12 + (k % 8) * 1.4
            P = towny(k, (x if k < 8 else 6.5, y, 0.2), 90 if k < 8 else -90)
            ch = box((0.8, 0.8, 0.1), (0.2, 0.6, 0.4), (0, 0, -0.5), P["hips"])
            K(P["root"], "location", 1, (P["root"].location.x, y, 0.2)); P["root"].location.z = -0.2; K(P["root"], "location", f(0.1 + k * 0.02), (P["root"].location.x, y, -0.2))
            pc = box((0.25, 0.25, 0.3), (0.95, 0.95, 0.9), (0, -0.2, 0), P["hands"][0]); arms(P, 1, l=(70, 0))
        sg = sign("TUESDAY", (-4.5, 6.3, 3.5), size=(2.6, 0.1, 0.8), color=RED, tcol=WHITE, tsize=0.45); appear_at(sg, f(0.7))
        cnt = text("TRUCKS EATEN: 312", 0.3, YEL, (3.5, 6.3, 3.2), extrude=0.01)
        caps3("HALF THE TOWN\nCOMES OUT", "LAWN CHAIRS\nAND POPCORN", "IT'S GODDAMN\nTUESDAY", (WHITE, YEL, RED), cuts=(0.3, 0.6))
        cam_key(c, 1, (-3.5, -16, 3.5), (-3.5, -4, 1.2), lens=24); cam_key(c, N, (-3.0, -15, 3.3), (-3.0, -3, 1.3), lens=26)

    elif name == "possum":
        town_street()
        box((2.8, 1.0, 1.0), (0.5, 0.32, 0.15), (0, 0, 0.5)); sign("I SAW THE\nBRIDGE WIN", (0, 1.8, 3.1), size=(2.8, 0.08, 1.0), color=WHITE, tcol=RED, tsize=0.32)
        for k in range(5):
            tsh = box((0.5, 0.05, 0.55), [RED, BLUE, (0.2, 0.5, 0.3), BUSY, WHITE][k], (-1.1 + k * 0.55, -0.52, 0.75))
        Pm = possum((0, 0.6, 1.0), 0, 1.4)
        for j, fr in enumerate(range(f(0.1), N, 8)): K(Pm["head"], "rotation_euler", fr, (0, R(10 if j % 2 else -10), 0))
        D = dale((-1.8, -1.6, 0), 0); face(D, 150); expr(D, f(0.6), eyes="closed")
        so = sign("3XL:\nSOLD OUT", (1.8, -0.2, 1.9), size=(1.2, 0.08, 0.7), color=RED, tcol=WHITE, tsize=0.22); appear_at(so, f(0.55))
        caps3("A POSSUM SELLING\nT-SHIRTS", "SOLD OUT OF\nDALE'S SIZE", "THE RUDE\nLITTLE SHIT", (WHITE, YEL, RED), cuts=(0.35, 0.65))
        cam_key(c, 1, (1.6, -5.8, 2.4), (0.0, 0.3, 1.5), lens=24); cam_key(c, N, (1.4, -5.0, 2.4), (0.0, 0.3, 1.6), lens=26)

    elif name == "dispatch":
        town_street(); T = semi((1.5, 1, 0), 180)
        D = dale((-3.5, -13, 0.2), -30); ph = phone(D["hands"][1]); arms(D, 1, r=(150, -30))
        talk(D, f(0.05), f(0.2)); expr(D, f(0.5), eyes="closed")
        b = bubble("CAN YOU JUST\nKIND OF SQUEEZE?", (-2.0, -14.5, 3.3), col=(0.2, 0.3, 0.7), w=2.2, h=0.7, ts=0.19); appear_at(b, f(0.15))
        caps3("DALE CALLS\nDISPATCH", "CAN YOU JUST\nKIND OF SQUEEZE", "THE DUMBEST FUCKING\nTHING ALL YEAR", (WHITE, (0.6, 0.8, 1.0), RED), cuts=(0.2, 0.55))
        cam_key(c, 1, (-6.5, -19, 2.6), (-2.6, -12, 2.2), lens=26); cam_key(c, N, (-6.0, -17.5, 2.5), (-3.0, -12.5, 2.3), lens=28)

    elif name == "diner":
        reset((0.9, 0.85, 0.75)); bpy.context.scene.view_settings.exposure = 0.58
        plane((60, 60), (0.9, 0.9, 0.9))
        for i in range(12):
            for j in range(12):
                if (i + j) % 2: box((1, 1, 0.01), BLACK, (-6 + i, -6 + j, 0.01))
        box((20, 0.3, 6), (0.55, 0.8, 0.75), (0, 4, 3)); sign("DINER", (0, 3.8, 4.3), size=(3, 0.1, 0.8), color=RED, tcol=WHITE, tsize=0.5)
        box((7, 1.0, 1.1), RED, (0, 1.2, 0.55)); box((7.2, 1.2, 0.1), (0.85, 0.85, 0.88), (0, 1.2, 1.15))
        for k in range(5): cyl(0.3, 0.7, RED, (-2.5 + k * 1.2, 0.0, 0.35), verts=10)
        D = dale((0, -1.2, 0), 180); walk(D, 1, f(0.3), (-4.5, -3, 0), (-1.3, -0.8, 0)); face(D, 160, f(0.3))
        W = covered((1.6, 2.1, 0), 0); W["root"].scale = (1.3,) * 3; face_ = None
        mouth_go(W["mouth"], f(0.4), f(0.6))
        ex = sign("THE BRIDGE'S\nEX-WIFE", (2.6, 1.6, 3.0), size=(2.0, 0.08, 0.8), color=YEL, tcol=BLACK, tsize=0.24); appear_at(ex, f(0.72))
        expr(D, f(0.72), eyes="wide")
        caps3("ACROSS THE STREET\nTO THE DINER", "A LITTLE COVERED\nBRIDGE FROM VERMONT", "THE BRIDGE'S\nEX-WIFE", (WHITE, (1.0, 0.5, 0.4), YEL), cuts=(0.3, 0.65))
        cam_key(c, 1, (-3.0, -6.5, 2.8), (0.2, 1.0, 1.6), lens=24); cam_key(c, N, (-2.2, -5.5, 2.7), (0.5, 1.2, 1.7), lens=26)

    elif name == "coffee":
        reset((0.9, 0.85, 0.75)); bpy.context.scene.view_settings.exposure = 0.58
        plane((60, 60), (0.9, 0.9, 0.9)); box((20, 0.3, 6), (0.55, 0.8, 0.75), (0, 4, 3))
        box((7, 1.0, 1.1), RED, (0, 1.2, 0.55)); box((7.2, 1.2, 0.1), (0.85, 0.85, 0.88), (0, 1.2, 1.15))
        W = covered((1.2, 2.1, 0), 0); W["root"].scale = (1.3,) * 3; K(W["arms"][1], "rotation_euler", f(0.05), (R(-80), 0, 0))
        pot = empty("pot", W["arms"][1], (0, -0.1, -0.65)); ball((0.35, 0.35, 0.4), (0.3, 0.3, 0.32), (0, 0, 0), pot); cyl(0.15, 0.1, BLACK, (0, 0, 0.22), pot, verts=8)
        mug = cyl(0.14, 0.25, WHITE, (0.4, 1.0, 1.33), verts=10)
        for k in range(6):
            d = box((0.05, 0.05, 0.12), COFFEE, (0.45, 1.05, 1.6))
            for fr in range(f(0.08) + k * 3, f(0.35), 18): K(d, "location", fr, (0.45, 1.05, 1.75), "LINEAR"); K(d, "location", fr + 8, (0.42, 1.0, 1.35), "LINEAR")
            hide_from(d, f(0.36))
        mouth_go(W["mouth"], f(0.15), f(0.95))
        D = dale((-0.9, -0.2, 0), 160)
        b = bubble("TICKLISH AS HELL,\nUNDER THE THIRD ARCH", (0.8, 1.3, 3.2), col=RED, w=2.6, h=0.7, ts=0.18); appear_at(b, f(0.55))
        caps3("THAT STONE\nBASTARD", "NEVER ANY GOOD\nWITH TRUCKS", "TICKLISH\nAS HELL", (WHITE, YEL, RED), cuts=(0.3, 0.55))
        cam_key(c, 1, (2.2, -3.8, 2.6), (0.3, 1.4, 1.8), lens=26); cam_key(c, N, (1.8, -3.2, 2.6), (0.3, 1.4, 1.9), lens=28)

    elif name == "train":
        b = town_street(train=True); T = semi((1.5, 1, 0), 180)
        K(b["train"], "location", 1, (-25, 0, 5.65)); K(b["train"], "location", f(0.3), (0, 0, 5.65))
        E = person("eng", shirt=(0.2, 0.3, 0.55), pants=(0.2, 0.3, 0.55), hat=None, belly=True, mustache=True, hair=(0.5, 0.5, 0.5))
        box((0.9, 0.85, 0.3), (0.2, 0.3, 0.55), (0, 0.02, 0.76), E["neck"]); E["root"].parent = b["train"]; E["root"].location = (-12, -1.3, 1.0)
        arms(E, f(0.4), r=(150, 10)); talk(E, f(0.5), f(0.85))
        bb = bubble("TWENTY BUCKS SAYS\nHE SCALPS IT!", (-3, 6.2, 11.0), col=RED, w=3.2, h=0.9, ts=0.24); appear_at(bb, f(0.5))
        for k in range(4):
            P = towny(k, (-3 + k * 1.2, 5.5, 5.65 + 2.4), 0); P["root"].parent = b["top"]; P["root"].location = (-7.5 + k * 1.3, -0.5, 8.0)
            arms(P, f(0.55), r=(160, 10))
        caps3("A FREIGHT TRAIN\nSTOPS ON TOP", "SO THE CREW\nCAN WATCH", "TWENTY BUCKS SAYS\nHE SCALPS IT", (WHITE, YEL, RED), cuts=(0.3, 0.55))
        cam_key(c, 1, (-6, -14, 4.0), (-4, 8, 7.0), lens=22); cam_key(c, N, (-6, -12, 4.0), (-5, 8, 7.5), lens=22)

    elif name == "tires":
        b = town_street(); T = semi((1.5, 1, 0), 180)
        K(T, "location", f(0.1), (1.5, 1, 0)); K(T, "location", f(0.7), (1.5, 1, -0.28))
        D = dale((-1.6, -11.6, 0), -90); arms(D, f(0.05), r=(60, 0))
        for k in range(5): puff((-0.2, -12.4 + k * 0.5, 0.55), f(0.05 + k * 0.08), n=3, col=(0.92, 0.95, 1.0), seed=k, rise=0.8, size=0.4, life=24)
        cnt = text("18 TIRES", 0.45, WHITE, (-2.5, -11, 3.6), extrude=0.02); appear_at(cnt, f(0.15))
        ins = text("+3 INCHES", 0.5, (0.4, 0.9, 0.4), (-2.5, -11, 2.9), extrude=0.02); appear_at(ins, f(0.5))
        ne = text("NOT ENOUGH", 0.5, RED, (-2.5, -11, 2.2), extrude=0.02); appear_at(ne, f(0.75))
        caps3("LETS THE AIR OUT\nOF ALL 18 TIRES", "ABOUT THREE\nDAMN INCHES", "STILL NOT\nENOUGH", (WHITE, (0.4, 0.9, 0.4), RED), cuts=(0.35, 0.65))
        cam_key(c, 1, (-6.5, -17, 2.2), (-0.5, -11, 1.5), lens=24); cam_key(c, N, (-6.0, -16, 2.2), (-0.5, -11, 1.6), lens=26)

    elif name == "duster":
        b = town_street(); T = semi((1.5, 3.4, -0.28), 180)
        D = dale((1.5, 4.2, 3.15), 180)
        du = empty("duster", D["hands"][1], (0, -0.2, 0)); cyl(0.04, 0.8, (0.5, 0.3, 0.1), (0, 0, 0.35), du, verts=6); ball((0.35, 0.35, 0.45), (0.98, 0.6, 0.75), (0, 0, 0.9), du)
        for j, fr in enumerate(range(f(0.3), N, 5)): arms(D, fr, r=(160 if j % 2 else 130, 20 if j % 2 else -10))
        K(D["root"], "location", 1, (-1.2, 4.2, 0)); K(D["root"], "location", f(0.25), (1.5, 4.2, 3.15))
        feath = sparks(f(0.4), f(0.4) + 40, (1.5, 5.5, 6.2), n=14, color=(0.98, 0.6, 0.75), spread=1.5)
        t3 = text("ARCH 3", 0.4, YEL, (-2.5, 6.3, 3.0), extrude=0.02)
        caps3("CLIMBS UP ON\nTHE TRAILER", "A FEATHER DUSTER\nFROM THE DINER", "UNDER THE\nTHIRD ARCH", (WHITE, (1.0, 0.6, 0.75), YEL), cuts=(0.3, 0.6))
        cam_key(c, 1, (-5.5, -3.0, 4.2), (1.0, 6.0, 4.6), lens=24); cam_key(c, N, (-5.0, -1.5, 4.8), (1.0, 6.0, 5.2), lens=26)

    elif name == "laugh":
        b = town_street(train=True); T = semi((1.5, 1, -0.28), 180)
        top = b["top"]
        K(top, "location", f(0.05), (0, 0, 0)); K(top, "location", f(0.35), (0, 0, 0.6)); K(top, "location", f(0.5), (0, 0, 3.0))
        K(top, "rotation_euler", f(0.35), (0, 0, 0))
        for j, fr in enumerate(range(f(0.5), N, 5)): K(top, "location", fr, (0, 0, 3.0 + (0.4 if j % 2 else 0)))
        for j, fr in enumerate(range(f(0.05), N, 4)): K(b["mouth"], "scale", fr, (1, 1, 2.8 if j % 2 else 1.4), "CONSTANT")
        for j, fr in enumerate(range(f(0.5), N, 6)): K(b["train"], "location", fr, (0, 0, 5.65 + (0.7 if j % 2 else 0)))
        for k, w in enumerate(["HEE", "SNRK", "HA HA HA"]):
            t = text(w, 0.55 + k * 0.15, YEL, (-5 + k * 4.5, 6.2, 9.0 + k * 0.5), extrude=0.02); appear_at(t, f(0.08 + k * 0.18))
        caps3("GIGGLES,\nTHEN SNORTS", "ARCHES UP\nLIKE A CAT", "THE WHOLE DAMN\nFREIGHT TRAIN BOUNCING", (YEL, WHITE, RED), cuts=(0.3, 0.55))
        cam_key(c, 1, (-3, -16, 5.0), (0, 8, 7.0), lens=22); cam_key(c, N, (-3.5, -18, 6.0), (0, 8, 8.0), lens=22)

    elif name == "creep":
        b = town_street(train=True); T = semi((1.5, 1, -0.28), 180)
        top = b["top"]; top.location = (0, 0, 0.45)
        K(T, "location", f(0.05), (1.5, 1, -0.28), "LINEAR"); K(T, "location", N, (1.5, 22, -0.28), "LINEAR")
        sparks(f(0.3), f(0.3) + 60, (1.5, 6.5, 4.6), n=30, color=(1, 0.8, 0.2), spread=2.0)
        for k in range(10):
            P = towny(k, (-6.5 if k % 2 else 6.5, -8 + k * 1.3, 0.2), 90 if k % 2 else -90)
            arms(P, f(0.2), l=(120, -30), r=(120, -30)); expr(P, f(0.2), eyes="wide", mouth="huge")
        sp = text("4 MPH", 0.5, WHITE, (-3, -2, 4.5), extrude=0.02); appear_at(sp, f(0.1))
        caps3("CREEPS THROUGH\nAT FOUR MILES AN HOUR", "ONE LONG\nSQUEAL", "HOLDING ITS\nGODDAMN BREATH", (WHITE, YEL, RED), cuts=(0.3, 0.55))
        cam_key(c, 1, (-6, -12, 4.0), (1.5, 6, 3.8), lens=22); cam_key(c, N, (-6, -10, 4.5), (1.5, 8, 4.2), lens=22)

    elif name == "boo":
        town_street(); T = semi((1.5, 24, -0.28), 180)
        for k in range(12):
            P = towny(k, (-6.5 if k % 2 else 6.5, 9 + k * 0.9, 0.2), 90 if k % 2 else -90)
            arms(P, f(0.25), l=(60, 0), r=(60, 0)); expr(P, f(0.25), eyes="closed", mouth="open")
            for j, fr in enumerate(range(f(0.25), N, 8)): arms(P, fr, r=(90 if j % 2 else 50, 0))
        for k in range(4):
            t = text("BOOO", 0.55, RED, (-5 + k * 3.2, 12 + k, 4.0 + (k % 2) * 0.5), rot=(R(90), 0, R(180)), extrude=0.02); appear_at(t, f(0.25 + k * 0.06))
        Pm = possum((-3.2, 20, 0.2), 150, 1.2)
        for k in range(12): box((0.6, 0.6, 0.12), [RED, BLUE, WHITE][k % 3], (-3.8 + (k % 3) * 0.2, 21 + (k % 2) * 0.2, 0.1 + k * 0.12))
        t300 = text("300 T-SHIRTS", 0.4, YEL, (-3.5, 21.5, 2.6), rot=(R(90), 0, R(180)), extrude=0.02); appear_at(t300, f(0.7))
        caps3("ROOF STILL ON", "THE TOWN BOOS\nLIKE HELL", "STUCK WITH THREE\nHUNDRED T-SHIRTS", (WHITE, RED, YEL), cuts=(0.25, 0.6))
        cam_key(c, 1, (4.0, 42, 5.0), (0.0, 16, 2.0), lens=22); cam_key(c, N, (3.0, 40, 4.6), (-1.5, 17, 2.0), lens=24)

    elif name == "left":
        reset(SKY); bpy.context.scene.view_settings.exposure = 0.6
        plane((300, 300), GRASS); plane((10, 300), ASPH, (0, 0, 0.01)); plane((300, 10), ASPH, (0, 20, 0.015))
        for k in range(6): box((7, 7, 5), [BRICK, (0.75, 0.7, 0.6)][k % 2], (-12 if k % 2 else 12, -20 + k * 7, 2.5))
        sg = sign("DEAD END\nLOW BRIDGE AHEAD", (-7, 24, 2.6), size=(2.8, 0.1, 1.0), color=YEL, tcol=BLACK, tsize=0.24)
        T = semi((1.5, -10, 0), 180)
        K(T, "location", 1, (1.5, -10, 0)); K(T, "location", f(0.6), (1.5, 17, 0)); K(T, "location", N, (-14, 20, 0))
        K(T, "rotation_euler", f(0.6), (0, 0, R(180))); K(T, "rotation_euler", f(0.85), (0, 0, R(270)))
        g = gps_unit((-2.0, 4, 4.5), None, 1.2)
        b = bubble("RECALCULATING.\nTURN LEFT.", (-2.0, 3.9, 5.8), col=(0.8, 0.2, 0.5), w=2.2, h=0.7, ts=0.2); appear_at(b, f(0.15))
        ar = cone(0.4, 0, 0.9, (0.2, 0.9, 0.3), (-3.4, 3.9, 4.5), rot=(0, R(-90), 0), verts=3); appear_at(ar, f(0.2))
        caps3("TWO BLOCKS\nLATER", "RECALCULATING,\nTURN LEFT", "LIKE A GODDAMN IDIOT,\nTURNS LEFT", (WHITE, (1.0, 0.6, 0.8), RED), cuts=(0.2, 0.5))
        cam_key(c, 1, (7, -6, 7), (0, 12, 2.0), lens=24); cam_key(c, N, (6, -2, 8), (-4, 18, 2.0), lens=24)

    h.finalize_caps()
    bpy.context.scene.frame_set(1)
    return N


if __name__ == "__main__":
    k = int(sys.argv[1]); N = int(sys.argv[2]); out = sys.argv[3]
    build(SHOTS[k][1], N)
    from kit import render_frames
    render_frames(out, N)
