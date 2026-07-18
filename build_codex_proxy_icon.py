from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter


ROOT = Path(__file__).resolve().parent
BASE = Path("/Applications/ChatGPT.app/Contents/Resources/icon-codex-dark-color.png")
OUTPUT = ROOT / "Codex Proxy.icon-v2.png"

base = Image.open(BASE).convert("RGBA")
badge_size = 164
scale = 4
canvas_size = badge_size * scale

badge = Image.new("RGBA", (canvas_size, canvas_size), (0, 0, 0, 0))
pixels = badge.load()
center = (canvas_size - 1) / 2
radius = canvas_size * 0.46

for y in range(canvas_size):
    t = y / (canvas_size - 1)
    color = (
        int(72 * (1 - t) + 35 * t),
        int(153 * (1 - t) + 79 * t),
        int(255 * (1 - t) + 219 * t),
        255,
    )
    for x in range(canvas_size):
        distance = ((x - center) ** 2 + (y - center) ** 2) ** 0.5
        if distance <= radius:
            edge_alpha = min(1.0, max(0.0, radius - distance))
            pixels[x, y] = (*color[:3], int(255 * edge_alpha))

draw = ImageDraw.Draw(badge)
ring = int(4 * scale)
inset = int(canvas_size * 0.04)
draw.ellipse(
    (inset, inset, canvas_size - inset, canvas_size - inset),
    outline=(204, 229, 255, 220),
    width=ring,
)

white = (247, 250, 255, 255)
line_width = int(9 * scale)
arrow_length = int(76 * scale)
head = int(17 * scale)
left = (canvas_size - arrow_length) // 2
right = left + arrow_length
upper_y = int(62 * scale)
lower_y = int(102 * scale)

draw.line((left, upper_y, right, upper_y), fill=white, width=line_width)
draw.polygon(
    ((right, upper_y), (right - head, upper_y - head), (right - head, upper_y + head)),
    fill=white,
)
draw.line((right, lower_y, left, lower_y), fill=white, width=line_width)
draw.polygon(
    ((left, lower_y), (left + head, lower_y - head), (left + head, lower_y + head)),
    fill=white,
)

badge = badge.resize((badge_size, badge_size), Image.Resampling.LANCZOS)
position = (782, 770)

shadow = Image.new("RGBA", base.size, (0, 0, 0, 0))
shadow_mask = badge.getchannel("A")
shadow_patch = Image.new("RGBA", badge.size, (0, 0, 0, 180))
shadow_patch.putalpha(shadow_mask)
shadow.alpha_composite(shadow_patch, (position[0] + 4, position[1] + 8))
shadow = shadow.filter(ImageFilter.GaussianBlur(13))

base = Image.alpha_composite(base, shadow)
base.alpha_composite(badge, position)
base.save(OUTPUT)
