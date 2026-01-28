#!/usr/bin/env python3
from PIL import Image

WIDTH = 32
HEIGHT = 32

TRANSPARENT = (0, 0, 0, 0)
SKIN = (255, 220, 185, 255)
SKIN_SHADOW = (235, 195, 160, 255)
HAIR = (148, 103, 189, 255)
HAIR_HIGHLIGHT = (180, 140, 210, 255)
BERET = (189, 103, 148, 255)
EYES = (60, 60, 80, 255)
BLUSH = (255, 180, 180, 255)
SHIRT = (255, 255, 255, 255)
APRON = (240, 240, 235, 255)
PAINT_BLUE = (100, 180, 255, 255)
PAINT_YELLOW = (255, 220, 100, 255)
PAINT_RED = (255, 120, 120, 255)
PANTS = (80, 80, 100, 255)
SHOES = (60, 50, 50, 255)
OUTLINE = (50, 40, 60, 255)

COLOR_MAP = {
    '.': TRANSPARENT, 'O': OUTLINE, 'H': HAIR, 'h': HAIR_HIGHLIGHT,
    'B': BERET, 'S': SKIN, 's': SKIN_SHADOW, 'E': EYES, 'b': BLUSH,
    'W': SHIRT, 'A': APRON, '1': PAINT_BLUE, '2': PAINT_YELLOW,
    '3': PAINT_RED, 'P': PANTS, 'X': SHOES,
}

GRACE_FRONT = [
    "................................",
    "................................",
    "................................",
    "...........BBBBBBB..............",
    "..........BBBBBBBBB.............",
    ".........BBBBBBBBBBh............",
    "........OHHHHhHHHHHO............",
    ".......OHHHHhhHHHHHHO...........",
    ".......OHHSSSSSSSSHhO...........",
    "......OHHSSSSSSSSSSHhO..........",
    "......OHHSE.SS.ESSSHHO..........",
    "......OHHS.SSSS.SSHHO...........",
    "......OHHSb.SS.bSSHHO...........",
    ".......OHSSS..SSSHO.............",
    ".......OHHSSSSSSHHO.............",
    "........OHHHHHHHHO..............",
    ".........OWWWWWWO...............",
    "........OWWWWWWWWO..............",
    ".......OAAAAAAAAAAO.............",
    ".......OAA1AAA2AAAO.............",
    ".......OAAAAAAAAAO..............",
    ".......OAA3AA1AAAO..............",
    "........OAAAAAAO................",
    "........OPPPPPPPO...............",
    "........OPPPPPPO................",
    ".........OPPPPPO................",
    ".........OP..PPO................",
    ".........OX..OXO................",
    "..........X...X.................",
    "................................",
    "................................",
    "................................",
]

GRACE_SIDE = [
    "................................",
    "................................",
    "................................",
    "............BBBBB...............",
    "...........BBBBBBB..............",
    "..........BBBBBBBBB.............",
    ".........OHHHHHHhO..............",
    "........OHHHHHHHhHO.............",
    "........OHSSSSSSHHO.............",
    ".......OHSSSSSSSSHhO............",
    ".......OHSSE.SSSSHHO............",
    ".......OHSS.SSSSSHHO............",
    ".......OHSSb.SSSSHHO............",
    "........OHSS.SSHHO..............",
    "........OHHSSSSHHO..............",
    ".........OHHHHHHO...............",
    "..........OWWWWO................",
    ".........OWWWWWWO...............",
    "........OAAAAAAAAAO.............",
    "........OAA1AA2AAO..............",
    "........OAAAAAAAAO..............",
    ".........OA3AAAAO...............",
    ".........OAAAAAAO...............",
    ".........OPPPPPPO...............",
    "..........OPPPPO................",
    "..........OPPPPO................",
    "..........OP.PPO................",
    "..........OX.OXO................",
    "...........X..X.................",
    "................................",
    "................................",
    "................................",
]

def render_sprite(sprite_data: list[str]) -> Image.Image:
    img = Image.new('RGBA', (WIDTH, HEIGHT), TRANSPARENT)
    pixels = img.load()
    for y, row in enumerate(sprite_data):
        for x, char in enumerate(row):
            if char in COLOR_MAP and pixels is not None:
                pixels[x, y] = COLOR_MAP[char]
    return img

def create_spritesheet() -> Image.Image:
    sheet = Image.new('RGBA', (WIDTH * 4, HEIGHT), TRANSPARENT)
    front = render_sprite(GRACE_FRONT)
    side_right = render_sprite(GRACE_SIDE)
    side_left = side_right.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    back = front
    sheet.paste(front, (0, 0))
    sheet.paste(side_left, (WIDTH, 0))
    sheet.paste(side_right, (WIDTH * 2, 0))
    sheet.paste(back, (WIDTH * 3, 0))
    return sheet

if __name__ == "__main__":
    output_dir = "/Users/jachi/Desktop/AgentValley/assets/sprites/agents"
    front = render_sprite(GRACE_FRONT)
    front.save(f"{output_dir}/grace_front.png")
    print(f"Created: {output_dir}/grace_front.png")
    sheet = create_spritesheet()
    sheet.save(f"{output_dir}/grace_spritesheet.png")
    print(f"Created: {output_dir}/grace_spritesheet.png")
    print("Grace sprite generation complete!")
