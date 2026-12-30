"""
LAZY - the main character of TrippyToon, drawn entirely in code.

SETUP   pip install pycairo
RUN     python lazy.py                      -> lazy.png (yellow background) and lazy_transparent.png
        python lazy.py panic                -> the same two pictures with another face
FACES   smile, panic, confident, betrayed, dead_inside, high, talking

USE IN YOUR OWN CODE
        from lazy import draw_lazy, FACES
        draw_lazy(ctx, x, y, scale, FACES["panic"])     # x, y = the point on the floor between his feet

He is about 262 units tall, so scale 6 makes him about 1570 pixels tall.
"""
import math
import sys
import cairo

# ------------------------------------------------------------------ colours: change these to restyle him
SKIN, SKIN_DARK, EAR = "#F6C7A0", "#D9966B", "#E9AF85"
HAIR, HAIR_LINE, HAIR_SHINE, STREAK = "#1C1C24", "#08080C", "#3A3A48", "#22C3C0"
JACKET, JACKET_DARK, SHIRT = "#1FA5A5", "#0E6B6B", "#FFFFFF"
TROUSERS, TROUSERS_DARK = "#2E2E3B", "#1A1A22"
SHOE, SHOE_LINE = "#FFFFFF", "#C9CEDA"
IRIS, PUPIL, CHEEK, MOUTH = "#3A2418", "#0F0A08", "#F0886F", "#7A3526"

# ------------------------------------------------------------------ faces
# look  = where he looks (x, y from -1 to 1)      lid  = eyelids, 0 open to 1 closed
# wide  = eye size (1 normal, 1.27 shocked)       brow = eyebrow height (minus = lower)
# angle = eyebrows, minus angry, plus sad         one_brow = raise his left eyebrow
# mouth = smile, grin, teeth, flat, frown, smirk, talk
FACES = {
    "smile":       dict(mouth="smile", brow=0.3),
    "panic":       dict(mouth="teeth", wide=1.27, brow=1.2, sweat=True),
    "confident":   dict(mouth="smirk", lid=0.28, brow=0.4, one_brow=True, tilt=-0.06),
    "betrayed":    dict(mouth="frown", wide=1.08, brow=-0.4, angle=-1, look=(-0.6, 0.7)),
    "dead_inside": dict(mouth="flat", lid=0.47, brow=-0.3),
    "high":        dict(mouth="smirk", lid=0.45, brow=0.2, red=True, tilt=0.05),
    "talking":     dict(mouth="talk", wide=1.05, brow=0.7),
}
DEFAULT = dict(look=(0, 0), lid=0, wide=1, brow=0, angle=0, one_brow=False,
               mouth="smile", red=False, sweat=False, tilt=0)


# ------------------------------------------------------------------ small drawing helpers
def rgb(h):
    return tuple(int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))


def fill(c, colour, alpha=1, line=None, width=1.6):
    c.set_source_rgba(*rgb(colour), alpha)
    if line:
        c.fill_preserve()
        c.set_source_rgba(*rgb(line), alpha)
        c.set_line_width(width)
        c.set_line_join(cairo.LINE_JOIN_ROUND)
        c.stroke()
    else:
        c.fill()


def stroke(c, colour, width, alpha=1):
    c.set_source_rgba(*rgb(colour), alpha)
    c.set_line_width(width)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.stroke()


def oval(c, x, y, rx, ry):
    c.save()
    c.translate(x, y)
    c.scale(rx, ry)
    c.new_sub_path()
    c.arc(0, 0, 1, 0, 2 * math.pi)
    c.restore()


def box(c, x, y, w, h, r):
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    c.close_path()


def shape(c, *points):
    c.move_to(*points[0])
    for p in points[1:]:
        c.line_to(*p)
    c.close_path()


def quad(c, x0, y0, x1, y1, x2, y2):
    """quadratic curve from (x0, y0) to (x2, y2)"""
    c.curve_to(x0 + 2 / 3 * (x1 - x0), y0 + 2 / 3 * (y1 - y0),
               x2 + 2 / 3 * (x1 - x2), y2 + 2 / 3 * (y1 - y2), x2, y2)


# ------------------------------------------------------------------ body parts (his middle line is x = 72)
def legs(c):
    for side in (-1, 1):
        x = 72 + side * 14
        for colour, w in ((TROUSERS_DARK, 25), (TROUSERS, 22)):
            c.move_to(x, 262)
            c.line_to(x + side * 2, 318)
            stroke(c, colour, w)
        oval(c, x + side * 6, 332, 18, 9.5)
        fill(c, SHOE, 1, SHOE_LINE, 1.6)


def body(c):
    box(c, 44, 196, 56, 76, 16)
    fill(c, JACKET, 1, JACKET_DARK)
    shape(c, (61, 196), (83, 196), (78, 271), (66, 271))
    fill(c, SHIRT)
    for a, b in (((61, 197), (66, 271)), ((83, 197), (78, 271))):      # zip lines
        c.move_to(*a)
        c.line_to(*b)
    stroke(c, JACKET_DARK, 1.6)
    box(c, 44, 262, 22, 10, 4)                                         # waistband
    box(c, 78, 262, 22, 10, 4)
    fill(c, JACKET_DARK)
    shape(c, (56, 196), (64, 214), (68, 196))                          # collar
    shape(c, (88, 196), (80, 214), (76, 196))
    fill(c, JACKET_DARK)
    box(c, 86, 232, 8, 3, 1)                                           # pocket
    fill(c, JACKET_DARK)


def arms(c):
    for side in (-1, 1):
        sx, sy, hx, hy = 72 + side * 23, 212, 72 + side * 37, 266      # shoulder and hand
        for colour, w in ((JACKET_DARK, 20), (JACKET, 17)):
            c.move_to(sx, sy)
            c.curve_to(sx + side * 14, sy + 12, hx + side * 3, hy - 22, hx, hy - 4)
            stroke(c, colour, w)
        oval(c, hx, hy + 3, 9.5, 9.5)
        fill(c, SKIN, 1, SKIN_DARK, 1.5)


def eyes(c, f):
    for i, ex in enumerate((55, 89)):
        ey, rx, ry = 156, 13 * f["wide"], 15 * f["wide"]
        c.save()
        oval(c, ex, ey, rx, ry)
        c.clip_preserve()
        fill(c, "#FFDCD6" if f["red"] else "#FFFFFF")
        if f["red"]:                                                   # tired red veins
            for side in (-1, 1):
                for j in (-1, 0, 1):
                    c.move_to(ex + side * rx, ey + j * 6)
                    c.curve_to(ex + side * rx * .8, ey + j * 6 + 2, ex + side * rx * .7,
                               ey + j * 5 - 2, ex + side * rx * .5, ey + j * 4)
                    stroke(c, "#E4574A", .9, .75)
        r = 8 * (.72 if f["wide"] >= 1.12 else 1)                      # small pupils = shock
        px = ex + (2 if i == 0 else -2) + f["look"][0] * 5
        py = ey + 2 + f["look"][1] * 5
        for colour, dx, dy, size in ((IRIS, 0, 0, 1), (PUPIL, 0, 0, .55), ("#FFFFFF", 3, -4, .36)):
            oval(c, px + dx, py + dy, r * size, r * size)
            fill(c, colour)
        if f["lid"] > 0:                                               # eyelid slides down
            edge = ey - ry + 2 * ry * f["lid"]
            c.rectangle(ex - rx - 2, ey - ry - 2, 2 * rx + 4, edge - ey + ry + 2)
            fill(c, SKIN)
            c.move_to(ex - rx, edge)
            c.line_to(ex + rx, edge)
            stroke(c, SKIN_DARK, 2)
        c.restore()
        oval(c, ex, ey, rx, ry)
        stroke(c, "#5A3A2A", 1.3, .55)


def eyebrows(c, f):
    for i, ex in enumerate((55, 89)):
        y = 138 - f["brow"] * 7 - (8 if f["one_brow"] and i == 1 else 0)
        slope = f["angle"] * 4 * (1 if i == 0 else -1)
        c.move_to(ex - 11, y + slope)
        c.line_to(ex + 11, y - slope)
        stroke(c, HAIR, 4)


def mouth(c, f):
    x, y, w, kind = 72, 181, 13, f["mouth"]
    if kind == "smile":
        c.move_to(x - w, y - 2)
        c.curve_to(x - w / 2, y + 7, x + w / 2, y + 7, x + w, y - 2)
        stroke(c, MOUTH, 3)
    elif kind == "flat":
        c.move_to(x - w * .8, y + 2)
        c.line_to(x + w * .8, y + 2)
        stroke(c, MOUTH, 3)
    elif kind == "frown":
        c.move_to(x - w * .9, y + 6)
        c.curve_to(x - w / 2, y - 4, x + w / 2, y - 4, x + w * .9, y + 6)
        stroke(c, MOUTH, 3)
    elif kind == "smirk":
        c.move_to(x - w * .8, y + 4)
        c.curve_to(x - 2, y + 7, x + w * .6, y + 3, x + w, y - 6)
        stroke(c, MOUTH, 3)
    elif kind == "teeth":
        box(c, x - w * 1.25, y - 5, w * 2.5, 13, 5)
        fill(c, "#FFFFFF", 1, MOUTH, 2.4)
        for i in range(-2, 3):
            c.move_to(x + i * w * .45, y - 4)
            c.line_to(x + i * w * .45, y + 7)
        c.move_to(x - w * 1.15, y + 1.5)
        c.line_to(x + w * 1.15, y + 1.5)
        stroke(c, "#C9C9D4", 1.1)
    elif kind == "talk":
        c.save()
        oval(c, x, y + 2, w * .72, 9)
        c.clip_preserve()
        fill(c, "#6B1F26")
        oval(c, x, y + 11, w * .6, 6)
        fill(c, "#E8747C")
        c.rectangle(x - w, y - 12, 2 * w, 8)
        fill(c, "#FFFFFF")
        c.restore()
    elif kind == "grin":
        c.move_to(x - 15, y - 4)
        quad(c, x - 15, y - 4, x, y, x + 15, y - 4)
        quad(c, x + 15, y - 4, x + 13, y + 13, x, y + 13)
        quad(c, x, y + 13, x - 13, y + 13, x - 15, y - 4)
        fill(c, "#FFFFFF", 1, MOUTH, 2.2)


def hair(c):
    spikes = [(27, 146), (20, 116), (36, 122), (34, 92), (54, 108), (64, 78), (78, 104),
              (98, 84), (100, 110), (122, 104), (114, 126), (118, 146)]
    c.move_to(*spikes[0])
    for p in spikes[1:]:
        c.line_to(*p)
    quad(c, 118, 146, 104, 124, 86, 126)                               # hairline
    quad(c, 86, 126, 60, 124, 27, 146)
    c.close_path()
    fill(c, HAIR, 1, HAIR_LINE)
    shape(c, (64, 78), (78, 104), (74, 128), (60, 126))                # teal streak
    fill(c, STREAK)
    for a, b in (((100, 112), (112, 110)), ((40, 124), (48, 114))):    # shine
        c.move_to(*a)
        c.line_to(*b)
        stroke(c, HAIR_SHINE, 2.4)


def head(c, f):
    for ex in (27, 117):
        oval(c, ex, 158, 8, 9)
        fill(c, EAR, 1, SKIN_DARK)
    oval(c, 72, 152, 45, 47)
    fill(c, SKIN, 1, SKIN_DARK)
    c.save()                                                           # soft shadow on one side
    oval(c, 72, 152, 45, 47)
    c.clip()
    oval(c, 60, 144, 50, 52)
    c.rectangle(0, 60, 150, 170)
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    fill(c, SKIN_DARK, .22)
    c.restore()
    for x in (44, 100):
        oval(c, x, 172, 6.5, 4.5)
        fill(c, CHEEK, .38)
    eyes(c, f)
    eyebrows(c, f)
    oval(c, 72, 168, 5, 4.5)                                           # nose
    fill(c, SKIN_DARK, .75)
    mouth(c, f)
    hair(c)
    if f["sweat"]:
        c.move_to(112, 136)
        c.curve_to(119, 147, 117, 153, 112, 153)
        c.curve_to(107, 153, 105, 147, 112, 136)
        fill(c, "#7FD3F2", .95, "#3C9CC4", 1.2)


# ------------------------------------------------------------------ the whole character
def draw_lazy(c, x, y, scale=1, face=None):
    f = {**DEFAULT, **(face or {})}
    c.save()
    c.translate(x, y)
    c.scale(scale, scale)
    c.translate(-72, -341)
    legs(c)
    body(c)
    arms(c)
    c.translate(72, 198)                                               # tilt his head from the neck
    c.rotate(f["tilt"])
    c.translate(-72, -198)
    head(c, f)
    c.restore()


def picture(path, face, background=True, size=(1400, 1900)):
    w, h = size
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    c = cairo.Context(s)
    if background:
        c.set_source_rgb(*rgb("#FFD766"))
        c.paint()
        c.save()
        c.translate(w / 2, h * .42)
        for _ in range(12):
            c.rotate(math.pi / 6)
            shape(c, (0, 0), (2000, -230), (2000, 230))
            fill(c, "#FFFFFF", .16)
        c.restore()
        oval(c, w / 2, h - 128, 330, 42)
        fill(c, "#B5831B", .4)
    draw_lazy(c, w / 2, h - 125, 6.2, face)
    s.write_to_png(path)


if __name__ == "__main__":
    name = sys.argv[1] if len(sys.argv) > 1 else "smile"
    if name not in FACES:
        raise SystemExit("Choose a face: " + ", ".join(FACES))
    picture("lazy.png", FACES[name])
    picture("lazy_transparent.png", FACES[name], background=False)
    print("Saved lazy.png and lazy_transparent.png")
