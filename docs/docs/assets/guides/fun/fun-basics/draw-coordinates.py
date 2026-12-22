from PIL import Image, ImageDraw, ImageFont

SCALE = 8          # integer factor keeps pixels sharp
GRID = 4           # 4x4 tiles
TILE_W, TILE_H = 32, 16   # tile size in the original image

img = Image.open("../../../resources/building-templates/4x4.png").convert("RGBA")
img = img.resize((img.width * SCALE, img.height * SCALE), Image.NEAREST)
draw = ImageDraw.Draw(img)
font = ImageFont.load_default(size=5 * SCALE)   # Pillow 10.1+

ORIGIN = (1, 2)   # grid (col, row) that is labeled 0,0
HIGHLIGHT = [(1, 1), (1, 2), (2, 1), (2, 2)]   # (col, row)

def center(col, row):
    # isometric tile center, in original pixels, then scaled
    x = (64 + (col - row) * TILE_W / 2) * SCALE
    y = (8.5 + (col + row) * TILE_H / 2) * SCALE
    return x, y

# one outline around the whole highlighted block (must be a rectangle of tiles)
cols = [c for c, r in HIGHLIGHT]
rows = [r for c, r in HIGHLIGHT]
w, h = TILE_W / 2 * SCALE, TILE_H / 2 * SCALE

x, y = center(min(cols), min(rows)); top = (x, y - h)
x, y = center(max(cols), min(rows)); right = (x + w, y)
x, y = center(max(cols), max(rows)); bottom = (x, y + h)
x, y = center(min(cols), max(rows)); left = (x - w, y)
draw.line([top, right, bottom, left, top, right], fill="yellow",
          width=SCALE, joint="curve")

for row in range(GRID):
    for col in range(GRID):
        x, y = center(col, row)

        text = f"{col - ORIGIN[0]},{ORIGIN[1] - row}"   # second number goes up as row goes down
        draw.text((x, y), text, font=font, anchor="mm", fill="white",
                  stroke_width=SCALE // 2, stroke_fill="black")

# legend in the empty top-left corner
style = dict(font=font, fill="white", stroke_width=SCALE // 2, stroke_fill="black")
draw.text((2 * SCALE, 1 * SCALE), "coords: x,y", **style)

def arrow(start, end, name):
    (x0, y0), (x1, y1) = start, end
    length = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
    ux, uy = (x1 - x0) / length, (y1 - y0) / length   # unit direction
    bx, by = x1 - ux * 2.5 * SCALE, y1 - uy * 2.5 * SCALE   # base of the head
    head = [(x1, y1),
            (bx - uy * 1.5 * SCALE, by + ux * 1.5 * SCALE),
            (bx + uy * 1.5 * SCALE, by - ux * 1.5 * SCALE)]
    draw.line([start, (bx, by)], fill="black", width=SCALE)
    draw.polygon(head, fill="black")
    draw.text((x1 + 2 * SCALE, y1), name, anchor="lm", **style)

origin = (4 * SCALE, 14 * SCALE)
arrow(origin, (origin[0] + 12 * SCALE, origin[1] + 6 * SCALE), "x")   # lower right
arrow(origin, (origin[0] + 12 * SCALE, origin[1] - 6 * SCALE), "y")   # upper right

img.save("coordinates.png")
