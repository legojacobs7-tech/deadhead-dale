"""Episode 72: Two Dollar Ticket (random pick 2026-12-23-C)."""
import sys, random, math
sys.path.insert(0, "/home/claude/deadhead-dale/studio")

S = [l for l in '''Dale's in line at a gas station in Bakersfield behind a guy scratching forty goddamn lottery tickets at the counter.
The guy's a turtle in a tank top, and he scratches every ticket with one long toenail, slow as shit.
Each ticket yells YOU LOSE in a little casino voice, and the turtle says, thank you, sweetheart, every damn time.
Behind Dale, the line's out the door: a trucker, a bride in full gown, and a hot dog that got sick of the roller grill and wants to buy its own damn ticket.
The turtle wins two dollars and cashes it in for two more tickets, the shell-backed degenerate.
The cashier is a teenager who's grown a full beard waiting, and he's too damn tired to care.
Dale buys one ticket just to keep the line moving, Desert Millionaire, with a little cowboy on the front who winks.
Dale scratches it, and he's sucked straight into the ticket, standing in a desert of silver scratch-off dust, and the little cowboy hands him a shovel.
The cowboy says every ticket's a gold mine, but all the money got dug out years ago by some asshole with a nickel.
Dale digs for three days with a shovel and a Slim Jim, and finds one bottle cap and a dead man's sunglasses, which is just his shit luck.
Then a giant toenail comes over the dunes, scraping the whole sky silver, and it's the goddamn turtle, scratching.
The toenail scrapes Dale right out of the ticket and back onto the counter, covered in silver dust, holding a Slim Jim.
Back in line, the hot dog won a hundred bucks, bought a tiny sports car and ran over the bride's foot, the greasy little showoff.
The turtle's still scratching. The sun goes down. The cashier's beard reaches the floor.
Dale finally looks at his ticket, and it says WINNER, five thousand bucks.
But the little cowboy on the front is gone, and so is the money, the lying little shit.
So Dale gets back in line to complain, behind the turtle, who just bought forty more tickets.'''.split("\n")]

SHOTS = list(enumerate(['line', 'turtle', 'youlose', 'queue', 'wins', 'beard', 'buys', 'sucked', 'goldmine', 'dig',
                        'toenail', 'scraped', 'hotdog', 'still', 'winner', 'gone', 'complain']))

SFX = {"line": [(0.1, "doorbell", 0.5), (0.5, "scratchoff", 0.7)],
       "turtle": [(0.3, "scratchoff", 0.8), (0.8, "slowmo", 0.3)],
       "youlose": [(0.12, "youlose", 0.9), (0.42, "youlose", 0.7), (0.75, "kiss", 0.3)],
       "queue": [(0.2, "doorbell", 0.4), (0.75, "sizzle", 0.4)],
       "wins": [(0.2, "cha", 0.6), (0.75, "rimshot", 0.4)],
       "beard": [(0.3, "snore", 0.4), (0.8, "sweatgulp", 0.3)],
       "buys": [(0.3, "receipt", 0.5), (0.75, "kiss", 0.4)],
       "sucked": [(0.05, "scratchoff", 0.6), (0.2, "whoosh", 0.6), (0.6, "westwind", 0.5)],
       "goldmine": [(0.3, "westwind", 0.3), (0.75, "trombone", 0.35)],
       "dig": [(0.1, "sanddig", 0.8), (0.55, "sanddig", 0.6), (0.85, "glass", 0.3)],
       "toenail": [(0.1, "skyscrape", 0.9), (0.55, "stonerumble", 0.5)],
       "scraped": [(0.05, "skyscrape", 0.7), (0.45, "thud", 0.6)],
       "hotdog": [(0.25, "toycar", 0.8), (0.6, "crash", 0.4), (0.8, "gasp", 0.4)],
       "still": [(0.1, "scratchoff", 0.5), (0.5, "clockchime", 0.4), (0.85, "scratchoff", 0.4)],
       "winner": [(0.3, "tada", 0.6)],
       "gone": [(0.2, "scratch", 0.5), (0.6, "sob", 0.3)],
       "complain": [(0.2, "steps", 0.4), (0.7, "youlose", 0.5)]}
SFX = {k: [x for x in v if x[2] > 0] for k, v in SFX.items()}

INK = (0.08, 0.08, 0.1); GOLD = (0.95, 0.75, 0.15); RED = (0.85, 0.1, 0.08); YEL = (0.98, 0.82, 0.15); ORNG = (0.95, 0.5, 0.1)
TURT = (0.35, 0.6, 0.3); SHELL = (0.45, 0.32, 0.15); TANK = (0.95, 0.95, 0.9); SILVER = (0.78, 0.78, 0.82); SAND = (0.75, 0.75, 0.8)
FLOOR = (0.8, 0.78, 0.72); WALL = (0.92, 0.9, 0.82); CTR = (0.55, 0.15, 0.12); TICK = (0.2, 0.55, 0.85); SAUS = (0.8, 0.35, 0.25)
BUN = (0.9, 0.7, 0.4); NIGHT = (0.12, 0.12, 0.25); SUNSET = (0.95, 0.5, 0.25); SKY = (0.55, 0.78, 0.98); HAT = (0.6, 0.4, 0.2)
GREEN = (0.2, 0.7, 0.3); BEARD = (0.35, 0.2, 0.08)


def build(name, N):
    import bpy
    from kit import (reset, person, cam_key, arms, walk, expr, talk, face, hide_from, K, box, ball, cyl, cone, plane, text, empty,
                     R, WHITE, BLACK, SKIN, BROWN, MOUTH, sign, confetti, shake, shelf_unit, trucker)
    from common import tools
    h = tools(N); f = h.f; appear_at = h.appear_at; caps3 = h.caps3; mouth_go = h.mouth_go
    facebits = h.facebits; hop = h.hop; puff = h.puff; sparks = h.sparks; bubble = h.bubble; c = None

    # ------------------------------------------------------------ props
    def dale(loc, rot=0, s=1.0):
        D = person("dale"); D["root"].location = loc; D["root"].scale = (s,) * 3; face(D, rot); return D

    def shop(bg=SKY, exp=0.7, window=SKY):
        reset(bg); bpy.context.scene.view_settings.exposure = exp
        plane((60, 60), FLOOR); box((60, 0.3, 8), WALL, (0, 9, 4)); box((0.3, 40, 8), WALL, (-12, 0, 4)); box((0.3, 40, 8), WALL, (12, 0, 4))
        box((40, 40, 0.3), (0.85, 0.85, 0.8), (0, 0, 7.5))
        box((10, 0.2, 0.9), RED, (0, 8.8, 5.8)); text("GAS  N  GO", 0.6, WHITE, (0, 8.65, 5.8))
        for x in (-4, 0, 4): box((2.5, 0.6, 0.08), (1, 1, 0.95), (x, 2, 7.3))
        # lottery case on the back wall
        box((4, 0.3, 1.6), (0.15, 0.15, 0.2), (0, 8.8, 3.8))
        for i in range(8): box((0.4, 0.05, 0.6), [TICK, GOLD, RED, GREEN][i % 4], (-1.6 + i * 0.45, 8.62, 3.8))
        text("LOTTO", 0.35, YEL, (0, 8.6, 4.85))

    def counter(loc=(0, 3.5, 0)):
        g = empty("ctr", None, loc); box((4.5, 1.2, 1.1), CTR, (0, 0, 0.55), g); box((4.7, 1.4, 0.1), (0.4, 0.4, 0.42), (0, 0, 1.15), g)
        box((0.7, 0.5, 0.4), (0.2, 0.2, 0.22), (1.5, 0.1, 1.4), g)
        return g

    def ticket(loc, s=1.0, parent=None, label="", col=TICK, rot=(R(90), 0, 0)):
        g = empty("tkt", parent, loc); g.scale = (s,) * 3; g.rotation_euler = rot
        box((0.5, 0.75, 0.02), col, (0, 0, 0), g); box((0.38, 0.35, 0.025), SILVER, (0, -0.12, 0.002), g)
        if label: text(label, 0.07, WHITE, (0, 0.24, 0.02), g, rot=(0, 0, 0), extrude=0.005)
        return g

    def turtle(loc, rot=0, s=1.0):
        g = empty("turtle", None, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s,) * 3
        sh = ball((1.3, 1.0, 1.4), SHELL, (0, 0.35, 1.25), g)
        for k in range(5): box((0.3, 0.05, 0.3), (0.35, 0.25, 0.1), ((k - 2) * 0.25, 0.86, 1.25 + (k % 2) * 0.3), g)
        box((0.95, 0.6, 1.0), TANK, (0, -0.05, 1.15), g); box((0.85, 0.55, 0.5), TURT, (0, -0.05, 0.45), g)
        for d in (-1, 1): box((0.28, 0.32, 0.6), TURT, (d * 0.25, -0.05, 0.1), g)
        nk = empty("tneck", g, (0, -0.1, 1.75)); cyl(0.17, 0.4, TURT, (0, 0, 0.15), nk, verts=8)
        hd = empty("thead", nk, (0, -0.1, 0.45)); ball((0.48, 0.55, 0.42), TURT, (0, 0, 0), hd)
        for d in (-1, 1): ball((0.13, 0.08, 0.13), WHITE, (d * 0.13, -0.25, 0.07), hd); ball((0.06, 0.05, 0.07), BLACK, (d * 0.13, -0.29, 0.07), hd)
        for d in (-1, 1): box((0.14, 0.04, 0.04), TURT, (d * 0.13, -0.29, 0.13), hd)
        m = box((0.2, 0.03, 0.03), BLACK, (0, -0.27, -0.1), hd); m["_s"] = (0.2, 0.03, 0.03)
        ar = []
        for d in (-1, 1):
            a = empty("tarm", g, (d * 0.55, -0.1, 1.5)); box((0.2, 0.2, 0.6), TURT, (0, 0, -0.25), a)
            ar.append(a)
        nail = box((0.04, 0.35, 0.04), (0.9, 0.85, 0.6), (0, -0.2, -0.55), ar[1]); nail.rotation_euler = (R(20), 0, 0)
        return g, hd, m, ar

    def scratching(ar, f0, f1, rate=8):
        for j, fr in enumerate(range(f0, f1, rate)): K(ar[1], "rotation_euler", fr, (R(-60 if j % 2 else -45), 0, R(15 if j % 2 else -15)))

    def hotdog(loc, rot=0, s=1.0):
        g = empty("hotdog", None, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s,) * 3
        box((0.7, 0.55, 0.8), BUN, (0, 0.05, 0.9), g); cyl(0.25, 1.6, SAUS, (0, -0.15, 1.1), g, verts=10)
        ball((0.5, 0.5, 0.5), SAUS, (0, -0.15, 1.9), g)
        for k in range(4): box((0.05, 0.02, 0.12), YEL, (0.0, -0.4, 1.4 - k * 0.2), g, rot=(0, R(30 if k % 2 else -30), 0))
        for d in (-1, 1): box((0.1, 0.1, 0.5), BLACK, (d * 0.18, 0, 0.25), g); box((0.15, 0.2, 0.08), BLACK, (d * 0.18, -0.05, 0.02), g)
        m = facebits(g, (0, -0.42, 1.8), 0.6)
        return g, m

    def bride(loc, rot=0):
        P = person("bride", shirt=WHITE, pants=WHITE, belly=False, mustache=False, hat=None, hair=(0.6, 0.4, 0.15))
        cone(0.9, 0.3, 1.0, WHITE, (0, 0, 0.45), P["root"], verts=10)
        box((0.9, 0.05, 1.3), (0.97, 0.97, 1.0), (0, 0.42, 0.4), P["neck"])
        P["root"].location = loc; face(P, rot); return P

    def cashier(loc, rot=0):
        P = person("kid", shirt=(0.2, 0.5, 0.25), belly=False, mustache=False, hat=None, hair=(0.15, 0.1, 0.05))
        bd = empty("beard", P["neck"], (0, -0.38, 0.05)); box((0.7, 0.2, 0.5), BEARD, (0, 0, -0.25), bd); P["root"].location = loc; face(P, rot)
        box((0.4, 0.05, 0.2), WHITE, (0.2, -0.32, 0.6), P["torso"])
        return P, bd

    def cowboy(loc, s=1.0, parent=None, rot=0):
        P = person("cowboy", shirt=(0.75, 0.55, 0.2), pants=(0.3, 0.2, 0.15), belly=False, hat=None, hair=None)
        hh = empty("chat", P["neck"]); cyl(0.6, 0.06, HAT, (0, 0, 0.68), hh, verts=12); cyl(0.32, 0.4, HAT, (0, 0, 0.88), hh, verts=10)
        P["root"].location = loc; P["root"].scale = (s,) * 3; face(P, rot)
        if parent: P["root"].parent = parent
        return P

    def bigticket(loc, s=1.0, rot=0, cow=True):
        g = empty("bigt", None, loc); g.rotation_euler = (0, 0, R(rot)); g.scale = (s,) * 3
        box((2.4, 0.08, 3.4), (0.95, 0.65, 0.25), (0, 0, 1.7), g)
        text("DESERT\nMILLIONAIRE", 0.28, RED, (0, -0.06, 2.9), g, extrude=0.01)
        sc = empty("scw", g, (0, -0.02, 0.75)); box((1.9, 0.1, 1.0), SILVER, (0, 0, 0), sc)
        P = cowboy((0, -0.1, 1.4), 0.45, g, 0) if cow else None
        return g, sc, P

    def desert(bg=(0.85, 0.85, 0.92), exp=0.65):
        reset(bg); bpy.context.scene.view_settings.exposure = exp
        plane((200, 200), SAND)
        rnd = random.Random(4)
        for k in range(14):
            ball((rnd.uniform(6, 14), rnd.uniform(4, 8), rnd.uniform(1.5, 3.5)), (0.7, 0.7, 0.76), (rnd.uniform(-30, 30), rnd.uniform(12, 45), 0))
        for k in range(6):
            x = rnd.choice([-1, 1]) * rnd.uniform(4, 12); y = rnd.uniform(3, 16)
            cyl(0.3, 2.5, GREEN, (x, y, 1.25), verts=8); cyl(0.18, 1.0, GREEN, (x + 0.45, y, 1.6), rot=(0, R(90), 0), verts=6)
        ball((3, 3, 3), (1, 0.9, 0.5), (12, 60, 22))

    # ------------------------------------------------------------ shots
    if name == "line":
        shop(); counter(); shelf_unit(-7, -1, 6, rot=90, seed=3); shelf_unit(7, -1, 6, rot=-90, seed=4)
        T, hd, m, ar = turtle((0, 2.3, 0), 180, 1.0); scratching(ar, f(0.2), N)
        tk = [ticket((-1.6 + k * 0.32, 3.2, 1.22), 0.5, rot=(0, 0, R(k * 9))) for k in range(10)]
        D = dale((0, -1.0, 0), 0); walk(D, 1, f(0.3), (0, -3.5, 0), (0, -0.6, 0)); face(D, 0)
        caps3("A GAS STATION\nIN BAKERSFIELD", "FORTY GODDAMN\nLOTTERY TICKETS", "AT THE COUNTER", (WHITE, YEL, TICK), cuts=(0.33, 0.66))
        cam_key(c, 1, (4.5, -6.5, 3.2), (0, 1.5, 1.6), lens=24); cam_key(c, N, (3.4, -4.6, 2.9), (0, 1.6, 1.6), lens=26)

    elif name == "turtle":
        shop(); counter()
        T, hd, m, ar = turtle((0, 2.4, 0), 180, 1.0); scratching(ar, 1, N, rate=14)
        tk = ticket((0.4, 2.2, 1.21), 0.8, rot=(0, 0, R(10)))
        caps3("A TURTLE\nIN A TANK TOP", "ONE LONG\nTOENAIL", "SLOW AS SHIT", (TURT, WHITE, RED), cuts=(0.33, 0.66))
        cam_key(c, 1, (1.8, 6.6, 2.9), (0, 2.6, 1.6), lens=28); cam_key(c, N, (1.0, 5.6, 2.5), (0.2, 3.0, 1.3), lens=30)

    elif name == "youlose":
        shop(); counter()
        T, hd, m, ar = turtle((0, 2.4, 0), 180, 1.0); scratching(ar, 1, N, rate=10)
        for k in range(3):
            tk = ticket((-0.7 + k * 0.7, 3.0, 1.22), 0.9, rot=(0, 0, R(180 + (k - 1) * 10))); appear_at(tk, f(0.05 + k * 0.28))
            yl = text("YOU LOSE", 0.24, RED, (-0.7 + k * 0.7, 3.0, 1.9), rot=(R(90), 0, R(180)), extrude=0.02); appear_at(yl, f(0.08 + k * 0.28)); hide_from(yl, f(0.3 + k * 0.28))
        mouth_go(m, f(0.55), f(0.85))
        caps3("YOU LOSE", "THANK YOU,\nSWEETHEART", "EVERY DAMN TIME", (RED, WHITE, YEL), cuts=(0.4, 0.7))
        cam_key(c, 1, (0.6, 7.4, 3.0), (0, 2.6, 2.0), lens=26); cam_key(c, N, (0.4, 6.6, 2.9), (0.2, 2.6, 2.1), lens=28)

    elif name == "queue":
        shop()
        D = dale((0, 0, 0), 0)
        Tk = trucker("trk", seed=5); Tk["root"].location = (0.3, -2.0, 0); face(Tk, 0)
        B = bride((-0.2, -4.0, 0), 0)
        HD, hm = hotdog((0.2, -6.0, 0), 10, 0.9); mouth_go(hm, f(0.6), f(0.95))
        box((3, 0.2, 5), (0.6, 0.85, 1.0), (0, -7.5, 2.5))
        rg = empty("grill", None, (-3.2, -2, 0)); box((1.4, 0.8, 1.0), (0.6, 0.6, 0.62), (0, 0, 0.5), rg)
        for k in range(5): cyl(0.1, 1.1, SAUS, (0, -0.25 + k * 0.12, 1.08), rg, rot=(0, R(90), 0), verts=6)
        tt = text("ROLLER GRILL\nREFUGEE", 0.25, YEL, (0.2, -6.0, 2.8), extrude=0.02); appear_at(tt, f(0.65))
        caps3("THE LINE'S\nOUT THE DOOR", "A TRUCKER,\nA BRIDE", "AND A HOT DOG", (WHITE, YEL, SAUS), cuts=(0.3, 0.6))
        cam_key(c, 1, (7.5, -1.5, 3.4), (0, -2.5, 1.3), lens=22); cam_key(c, N, (6.0, -4.5, 2.8), (0, -4.5, 1.3), lens=24)

    elif name == "wins":
        shop(); counter()
        T, hd, m, ar = turtle((0, 2.4, 0), 180, 1.0)
        K(ar[0], "rotation_euler", f(0.1), (R(-100), 0, 0))
        bill = box((0.6, 0.02, 0.3), GREEN, (0, -0.2, -0.65), ar[0]); text("$2", 0.15, WHITE, (0, -0.22, -0.65), ar[0], extrude=0.01)
        hide_from(bill, f(0.45))
        t1 = ticket((-0.4, 2.3, 1.22), 0.7, rot=(0, 0, R(-8))); appear_at(t1, f(0.45)); t2 = ticket((0.4, 2.3, 1.22), 0.7, rot=(0, 0, R(12))); appear_at(t2, f(0.5))
        scratching(ar, f(0.55), N)
        caps3("WINS TWO\nDOLLARS", "TWO MORE\nTICKETS", "THE SHELL-BACKED\nDEGENERATE", (GREEN, WHITE, RED), cuts=(0.33, 0.6))
        cam_key(c, 1, (-1.4, 6.8, 2.9), (0, 2.6, 1.7), lens=28); cam_key(c, N, (-0.8, 5.8, 2.6), (0, 2.8, 1.6), lens=30)

    elif name == "beard":
        shop(); counter()
        C, bd = cashier((0, 5.0, 0), 0); expr(C, 1, eyes="closed")
        K(bd, "scale", 1, (0.6, 0.6, 0.3)); K(bd, "scale", f(0.6), (1.0, 1.0, 2.6))
        K(C["neck"], "rotation_euler", 1, (0, 0, 0)); K(C["neck"], "rotation_euler", f(0.7), (R(15), 0, R(8)))
        zz = text("z z z", 0.35, WHITE, (0.8, 4.5, 3.2), extrude=0.02); appear_at(zz, f(0.7))
        caps3("THE CASHIER'S\nA TEENAGER", "GREW A FULL\nBEARD WAITING", "TOO DAMN TIRED\nTO CARE", (WHITE, BEARD, YEL), cuts=(0.3, 0.62))
        cam_key(c, 1, (0.2, 0.5, 2.6), (0, 5.0, 2.2), lens=28); cam_key(c, N, (0.1, 1.6, 2.5), (0, 5.0, 2.1), lens=30)

    elif name == "buys":
        shop(); counter()
        D = dale((0, 1.8, 0), 0); arms(D, f(0.1), l=(10, 10), r=(80, -5))
        g, sc, P = bigticket((0, 0.6, 0.8), 0.6, 180 + 180)
        K(g, "scale", 1, (0, 0, 0)); K(g, "scale", f(0.2), (0.6, 0.6, 0.6))
        expr(P, f(0.7), eyes="closed"); expr(P, f(0.78), eyes="normal"); expr(P, f(0.86), eyes="closed"); expr(P, f(0.92), eyes="normal")
        wk = text("*wink*", 0.25, YEL, (0.9, 0.3, 2.6), extrude=0.02); appear_at(wk, f(0.7))
        caps3("ONE TICKET", "DESERT\nMILLIONAIRE", "A LITTLE COWBOY\nWHO WINKS", (WHITE, ORNG, YEL), cuts=(0.3, 0.6))
        cam_key(c, 1, (0.6, -2.5, 2.2), (0, 0.6, 1.8), lens=28); cam_key(c, N, (0.2, -1.2, 2.0), (0, 0.6, 1.9), lens=32)

    elif name == "sucked":
        desert()
        D = dale((0, 0, 0), 0)
        K(D["root"], "location", 1, (0, 0, 12)); K(D["root"], "location", f(0.2), (0, 0, 0))
        K(D["root"], "rotation_euler", 1, (0, 0, R(720))); K(D["root"], "rotation_euler", f(0.2), (0, 0, 0))
        expr(D, f(0.22), eyes="wide", mouth="open"); puff((0, 0, 0.2), f(0.2), n=8, col=SILVER, size=0.8)
        P = cowboy((1.4, -0.6, 0), 0.6, None, -60)
        sv = empty("shovel", None, (1.0, -0.6, 0.6)); cyl(0.04, 1.6, BROWN, (0, 0, 0.8), sv, verts=6); box((0.35, 0.05, 0.4), (0.5, 0.5, 0.55), (0, 0, 0), sv)
        K(sv, "location", f(0.6), (1.0, -0.6, 0.6)); K(sv, "location", f(0.75), (0.5, -0.5, 0.6)); appear_at(sv, f(0.6))
        caps3("SUCKED STRAIGHT\nINTO THE TICKET", "A DESERT OF\nSILVER DUST", "HANDS HIM\nA SHOVEL", (WHITE, SILVER, YEL), cuts=(0.3, 0.6))
        cam_key(c, 1, (0, -9, 6), (0, 0, 4), lens=24); cam_key(c, f(0.3), (2, -7, 2.4), (0, 0, 1.4), lens=26); cam_key(c, N, (2.5, -5, 1.8), (0.6, 0, 1.2), lens=28)

    elif name == "goldmine":
        desert()
        P = cowboy((0, 0, 0), 0.9, None, 0); talk(P, f(0.05), f(0.85))
        for x, y in ((-3, 3), (2.5, 4), (-1, 6), (4, 1.5), (-4.5, 1)):
            cyl(0.9, 0.05, (0.35, 0.35, 0.4), (x, y, 0.03), verts=10); ball((1.2, 1.2, 0.4), (0.7, 0.7, 0.76), (x + 1.2, y, 0.1))
        nk = cyl(0.8, 0.12, (0.75, 0.75, 0.78), (-2.5, 2.5, 2.4), rot=(R(90), 0, 0), verts=24); text("5¢", 0.5, (0.4, 0.4, 0.45), (-2.5, 2.42, 2.4), extrude=0.02)
        appear_at(nk, f(0.55))
        b = bubble("EVERY TICKET'S\nA GOLD MINE", (1.4, 0.3, 2.8), col=INK, w=2.1, h=0.65, ts=0.2); appear_at(b, f(0.05)); hide_from(b, f(0.5))
        caps3("EVERY TICKET'S\nA GOLD MINE", "DUG OUT\nYEARS AGO", "SOME ASSHOLE\nWITH A NICKEL", (GOLD, WHITE, RED), cuts=(0.35, 0.6))
        cam_key(c, 1, (0.5, -5, 1.8), (0, 1, 1.4), lens=26); cam_key(c, N, (-0.5, -6.5, 2.4), (-1, 2, 1.6), lens=24)

    elif name == "dig":
        desert()
        D = dale((0, 0, 0), 20)
        sv = empty("shovel", D["hands"][1], (0, -0.1, -0.1)); cyl(0.04, 1.6, BROWN, (0, 0, 0.3), sv, verts=6); box((0.35, 0.05, 0.4), (0.5, 0.5, 0.55), (0, 0, -0.5), sv)
        for j, fr in enumerate(range(1, f(0.8), 10)):
            arms(D, fr, l=(60 if j % 2 else 20, 10), r=(70 if j % 2 else 10, -10)); K(D["torso"], "rotation_euler", fr, (R(25 if j % 2 else 5), 0, 0))
        sj = box((0.08, 0.08, 0.6), (0.55, 0.2, 0.1), (0, -0.1, -0.2), D["hands"][0])
        pile = empty("pile", None, (1.8, 0.6, 0)); ball((1.5, 1.5, 0.8), (0.7, 0.7, 0.76), (0, 0, 0), pile); K(pile, "scale", 1, (0.3, 0.3, 0.3)); K(pile, "scale", f(0.7), (1.6, 1.6, 1.6))
        days = [text(f"DAY {d}", 0.5, YEL, (-1.6, 0, 3.0), extrude=0.03) for d in (1, 2, 3)]
        for i, d_ in enumerate(days):
            appear_at(d_, f(0.02 + i * 0.22), pop=False)
            if i < 2: hide_from(d_, f(0.24 + i * 0.22))
        cap_ = cyl(0.12, 0.04, (0.8, 0.1, 0.1), (-0.8, -1.0, 0.1), verts=12); appear_at(cap_, f(0.6))
        gl = empty("shades", None, (0.2, -1.2, 0.1)); box((0.5, 0.05, 0.15), BLACK, (0, 0, 0), gl); appear_at(gl, f(0.7))
        caps3("THREE DAYS,\nA SHOVEL", "ONE BOTTLE CAP,\nDEAD MAN'S SHADES", "JUST HIS\nSHIT LUCK", (WHITE, YEL, RED), cuts=(0.4, 0.75))
        cam_key(c, 1, (3, -6, 2.6), (0.3, 0, 1.2), lens=26); cam_key(c, N, (1.6, -4, 1.6), (0, -0.6, 0.6), lens=28)

    elif name == "toenail":
        desert(bg=(0.85, 0.85, 0.92))
        D = dale((0, 0, 0), 180); expr(D, f(0.3), eyes="wide", mouth="huge")
        nail = empty("nail", None, (-40, 30, 20)); box((14, 3, 3), (0.9, 0.85, 0.6), (0, 0, 0), nail, rot=(0, R(-15), 0))
        toe = ball((10, 8, 8), (0.35, 0.6, 0.3), (-9, 0, 4), nail)
        K(nail, "location", 1, (-60, 40, 30)); K(nail, "location", f(0.4), (-10, 30, 12)); K(nail, "location", N, (25, 30, 10))
        for k in range(10):
            st = box((60, 0.5, 1.2), SILVER, (0, 46, 12 + k * 3)); appear_at(st, f(0.3) + k * 4)
        caps3("A GIANT\nTOENAIL", "SCRAPING THE\nSKY SILVER", "THE GODDAMN\nTURTLE", (YEL, SILVER, TURT), cuts=(0.3, 0.62))
        cam_key(c, 1, (0, -6, 1.2), (0, 20, 9), lens=22); cam_key(c, N, (1, -7, 1.6), (0, 20, 10), lens=22)
        shake(None, f(0.35), N, amp=0.06)

    elif name == "scraped":
        shop(); counter()
        T, hd, m, ar = turtle((1.6, 2.3, 0), 180, 1.0); scratching(ar, 1, N, rate=10)
        D = dale((0, 3.5, 1.2), 0); K(D["root"], "location", 1, (0, 3.6, 4.0)); K(D["root"], "location", f(0.4), (0, 3.5, 1.2))
        K(D["root"], "rotation_euler", 1, (R(70), 0, 0)); K(D["root"], "rotation_euler", f(0.4), (0, 0, 0))
        expr(D, f(0.42), eyes="wide"); puff((0, 3.4, 1.5), f(0.4), n=10, col=SILVER, size=0.6)
        for k in range(12): sp_ = box((0.1, 0.1, 0.1), SILVER, (random.Random(k).uniform(-0.5, 0.5), 3.1, random.Random(k + 9).uniform(1.4, 3.0))); appear_at(sp_, f(0.4))
        sj = box((0.08, 0.08, 0.6), (0.55, 0.2, 0.1), (0, -0.1, -0.2), D["hands"][0]); arms(D, f(0.5), l=(80, 10))
        caps3("SCRAPED RIGHT\nOUT OF THE TICKET", "COVERED IN\nSILVER DUST", "HOLDING A\nSLIM JIM", (WHITE, SILVER, (0.85, 0.35, 0.2)), cuts=(0.3, 0.62))
        cam_key(c, 1, (2.5, -3.5, 3.0), (0, 3.6, 2.2), lens=24); cam_key(c, N, (2.0, -2.5, 2.8), (0, 3.6, 2.0), lens=26)
        shake(None, f(0.38), f(0.48), amp=0.06)

    elif name == "hotdog":
        shop()
        B = bride((-1.2, 0, 0), 30); expr(B, f(0.6), eyes="wide", mouth="huge")
        car = empty("car", None, (6, -0.5, 0)); box((1.6, 0.8, 0.35), RED, (0, 0, 0.3), car); box((0.7, 0.7, 0.3), RED, (-0.1, 0, 0.6), car)
        for x in (-0.55, 0.55):
            for y in (-0.42, 0.42): cyl(0.18, 0.12, BLACK, (x, y, 0.18), car, rot=(R(90), 0, 0), verts=10)
        HD, hm = hotdog((0, 0, 0.3), -90, 0.5); HD.parent = car
        K(car, "location", 1, (6, -0.5, 0)); K(car, "location", f(0.4), (-0.6, -0.5, 0)); K(car, "location", f(0.55), (-1.0, -0.5, 0.25)); K(car, "location", N, (-8, -0.5, 0))
        K(B["legs"][0], "rotation_euler", f(0.5), (0, 0, 0)); K(B["legs"][0], "rotation_euler", f(0.55), (R(-60), 0, 0))
        mn = text("$100", 0.4, GREEN, (4, -0.5, 2.2), extrude=0.02); appear_at(mn, f(0.05)); hide_from(mn, f(0.3))
        caps3("HOT DOG\nWON A HUNDRED", "TINY SPORTS CAR,\nBRIDE'S FOOT", "THE GREASY\nLITTLE SHOWOFF", (SAUS, RED, YEL), cuts=(0.3, 0.62))
        cam_key(c, 1, (2.5, -5.5, 1.8), (1, 0, 0.8), lens=26); cam_key(c, N, (0.5, -5.0, 1.6), (-1, 0, 1.0), lens=26)

    elif name == "still":
        shop(bg=SUNSET, window=SUNSET)
        counter()
        win = box((4, 0.1, 2.6), SUNSET, (-7, 8.8, 3.6))
        for k in range(3): st_ = box((0.15, 0.05, 0.15), WHITE, (-8.3 + k * 1.3, 8.6, 4.2 + (k % 2) * 0.5)); appear_at(st_, f(0.7))
        T, hd, m, ar = turtle((0, 2.4, 0), 180, 1.0); scratching(ar, 1, N, rate=10)
        C, bd = cashier((1.6, 5.0, 0), 0); expr(C, 1, eyes="closed")
        K(bd, "scale", 1, (1.0, 1.0, 2.6)); K(bd, "scale", f(0.9), (1.0, 1.0, 7.2))
        win2 = box((4, 0.1, 2.6), NIGHT, (-7, 8.7, 3.6)); appear_at(win2, f(0.62), pop=False)
        sun = ball((0.9, 0.2, 0.9), (1, 0.85, 0.3), (-7, 8.7, 4.2)); hide_from(sun, f(0.62)); K(sun, "location", 1, (-7, 8.7, 4.4)); K(sun, "location", f(0.6), (-7, 8.7, 2.5))
        caps3("STILL\nSCRATCHING", "THE SUN\nGOES DOWN", "BEARD REACHES\nTHE FLOOR", (TURT, SUNSET, BEARD), cuts=(0.3, 0.6))
        cam_key(c, 1, (1.5, -6.5, 3.2), (-2.5, 3.0, 2.2), lens=22); cam_key(c, N, (1.0, -5.0, 3.0), (-2.0, 3.0, 2.0), lens=24)

    elif name == "winner":
        shop(bg=NIGHT, exp=0.7)
        g, sc, P = bigticket((0, 1.0, 0.2), 0.9, 0)
        K(sc, "scale", 1, (1, 1, 1)); K(sc, "scale", f(0.25), (0, 1, 1))
        wt = text("WINNER\n$5,000", 0.42, GREEN, (0, 0.86, 0.95), extrude=0.02); appear_at(wt, f(0.25))
        D = dale((1.8, -0.8, 0), -30); expr(D, f(0.3), eyes="wide", mouth="open")
        sparks(f(0.3), N, (0, 0.6, 1.4), n=24, color=GOLD, spread=2.0, size=0.08)
        caps3("DALE FINALLY\nLOOKS AT IT", "WINNER", "FIVE THOUSAND\nBUCKS", (WHITE, GREEN, GOLD), cuts=(0.3, 0.55))
        cam_key(c, 1, (0.4, -3.5, 2.0), (0, 1.0, 1.8), lens=26); cam_key(c, N, (0.2, -2.6, 1.9), (0, 1.0, 1.6), lens=28)

    elif name == "gone":
        shop(bg=NIGHT, exp=0.7)
        g, sc, P = bigticket((0, 1.0, 0.2), 0.9, 0, cow=False)
        K(sc, "scale", 1, (0, 1, 1))
        ol = box((0.6, 0.09, 1.2), (0.85, 0.55, 0.2), (0, 0.96, 1.6))
        for k, t_ in enumerate(("GONE", "$0")):
            tt = text(t_, 0.4, RED, (0, 0.85, 1.0 - k * 0.5), extrude=0.02); appear_at(tt, f(0.15 + k * 0.3))
        P = cowboy((5, 2, 0), 0.45, None, -90); walk(P, f(0.1), N, (1.6, 1.5, 0), (4.6, 2.5, 0))
        bag = ball((0.35, 0.35, 0.4), (0.6, 0.5, 0.3), (0.3, 0, -0.1), P["hands"][1]); text("$", 0.25, GREEN, (0.3, -0.2, -0.1), P["hands"][1], extrude=0.01)
        caps3("THE LITTLE\nCOWBOY'S GONE", "SO IS\nTHE MONEY", "THE LYING\nLITTLE SHIT", (WHITE, GREEN, RED), cuts=(0.3, 0.6))
        cam_key(c, 1, (0.4, -3.5, 2.0), (0, 1.0, 1.8), lens=26); cam_key(c, N, (2.5, -4.0, 2.0), (2.5, 1.5, 1.2), lens=26)

    elif name == "complain":
        shop(); counter()
        T, hd, m, ar = turtle((0, 2.3, 0), 180, 1.0); scratching(ar, f(0.5), N)
        for k in range(16): ticket((-1.8 + (k % 8) * 0.45, 3.2 + (k // 8) * 0.3, 1.22), 0.5, rot=(0, 0, R(k * 13)))
        D = dale((0, -1.0, 0), 0); walk(D, 1, f(0.4), (-3, -3.5, 0), (0, -0.6, 0)); face(D, 0, f(0.42)); arms(D, f(0.5), l=(10, 10), r=(70, -5))
        tk = ticket((0, -0.4, 0), 0.8, D["hands"][1], col=(0.95, 0.65, 0.25))
        ft = text("+40 MORE", 0.35, YEL, (1.3, 2.4, 2.8), extrude=0.02); appear_at(ft, f(0.6))
        caps3("BACK IN LINE\nTO COMPLAIN", "BEHIND\nTHE TURTLE", "FORTY MORE\nTICKETS", (WHITE, TURT, YEL), cuts=(0.33, 0.62))
        cam_key(c, 1, (4.5, -6.5, 3.2), (0, 1.0, 1.6), lens=24); cam_key(c, N, (3.4, -4.6, 2.9), (0, 1.2, 1.6), lens=26)

    h.finalize_caps()
    bpy.context.scene.frame_set(1)
    return N


if __name__ == "__main__":
    k = int(sys.argv[1]); N = int(sys.argv[2]); out = sys.argv[3]
    build(SHOTS[k][1], N)
    from kit import render_frames
    render_frames(out, N)
