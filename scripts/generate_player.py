#!/usr/bin/env python3
from PIL import Image

WIDTH = 32
HEIGHT = 32
FRAMES_PER_DIR = 4

TRANSPARENT = (0, 0, 0, 0)
SKIN = (255, 213, 170, 255)
HAIR = (101, 67, 33, 255)
HAIR_HIGHLIGHT = (139, 90, 43, 255)
EYES = (50, 50, 60, 255)
SHIRT = (65, 155, 220, 255)
SHIRT_SHADOW = (50, 130, 190, 255)
PANTS = (70, 70, 90, 255)
PANTS_SHADOW = (55, 55, 75, 255)
SHOES = (50, 40, 35, 255)
OUTLINE = (40, 35, 45, 255)
BACKPACK = (180, 100, 60, 255)

COLOR_MAP = {
    '.': TRANSPARENT, 'O': OUTLINE, 'H': HAIR, 'h': HAIR_HIGHLIGHT,
    'S': SKIN, 'E': EYES, 'T': SHIRT, 't': SHIRT_SHADOW,
    'P': PANTS, 'p': PANTS_SHADOW, 'X': SHOES, 'B': BACKPACK,
}

PLAYER_DOWN_1 = [
    "................................",
    "................................",
    "................................",
    "...........OHHHHHO..............",
    "..........OHHhHHHHO.............",
    ".........OHHHhHHHHHO............",
    ".........OHHHHHHHHO.............",
    "........OHSSSSSSSSSHO...........",
    "........OHSE.SS.ESSHO...........",
    "........OHS.SSSS.SSHO...........",
    "........OHSS.SS.SSSHO...........",
    ".........OHSSSSSSSHO............",
    ".........OHHSSSSHHO.............",
    "..........OTTTTTTTO.............",
    ".........OTTTTTTTTO.............",
    ".........OTTTTTTTTO.............",
    "........OTTTTTTTTTO.............",
    "........OTTTTTTTTO..............",
    ".........OPPPPPPPO..............",
    ".........OPPPPPPO...............",
    ".........OPPPPPPO...............",
    "..........OPPPPO................",
    "..........OP..PO................",
    "..........OX..XO................",
    "...........X..X.................",
    "................................",
    "................................",
    "................................",
    "................................",
    "................................",
    "................................",
    "................................",
]

PLAYER_DOWN_2 = [
    "................................",
    "................................",
    "................................",
    "...........OHHHHHO..............",
    "..........OHHhHHHHO.............",
    ".........OHHHhHHHHHO............",
    ".........OHHHHHHHHO.............",
    "........OHSSSSSSSSSHO...........",
    "........OHSE.SS.ESSHO...........",
    "........OHS.SSSS.SSHO...........",
    "........OHSS.SS.SSSHO...........",
    ".........OHSSSSSSSHO............",
    ".........OHHSSSSHHO.............",
    "..........OTTTTTTTO.............",
    ".........OTTTTTTTTO.............",
    ".........OTTTTTTTTO.............",
    "........OTTTTTTTTTO.............",
    "........OTTTTTTTTO..............",
    ".........OPPPPPPPO..............",
    ".........OPPPPPPO...............",
    ".........OPPPPPPO...............",
    "..........OPPPPO................",
    ".........OP....PO...............",
    ".........OX....XO...............",
    "..........X....X................",
    "................................",
    "................................",
    "................................",
    "................................",
    "................................",
    "................................",
    "................................",
]

PLAYER_SIDE = [
    "................................",
    "................................",
    "................................",
    "............OHHHHO..............",
    "...........OHHhHHHO.............",
    "..........OHHHhHHHHO............",
    "..........OHHHHHHHHO............",
    ".........OHSSSSSSSSHO...........",
    ".........OHSE.SSSSSHO...........",
    ".........OHS.SSSSSSHO...........",
    ".........OHSS.SSSSHO............",
    "..........OHSSSSSHO.............",
    "..........OHHSSSHO..............",
    "...........OTTTTO...............",
    "..........OTTTTBBO..............",
    "..........OTTTTTBO..............",
    ".........OTTTTTTTO..............",
    ".........OTTTTTTO...............",
    "..........OPPPPO................",
    "..........OPPPPO................",
    "..........OPPPPO................",
    "...........OPPPO................",
    "...........OP.PO................",
    "...........OX.XO................",
    "............X.X.................",
    "................................",
    "................................",
    "................................",
    "................................",
    "................................",
    "................................",
    "................................",
]

PLAYER_UP = [
    "................................",
    "................................",
    "................................",
    "...........OHHHHHO..............",
    "..........OHHHHHHHHO............",
    ".........OHHHHHHHHHO............",
    ".........OHHHHHHHHO.............",
    "........OHHHHHHHHHHHO...........",
    "........OHHHHHHHHHHO............",
    "........OHHHHHHHHHO.............",
    "........OHHHHHHHHO..............",
    ".........OHHHHHHHO..............",
    ".........OHHHHHHO...............",
    "..........OTTTTTO...............",
    ".........OTTTTTTTO..............",
    ".........OTTTTTTTO..............",
    "........OTTTTTTTTO..............",
    "........OTTTTTTTO...............",
    ".........OPPPPPO................",
    ".........OPPPPPPO...............",
    ".........OPPPPPPO...............",
    "..........OPPPPO................",
    "..........OP..PO................",
    "..........OX..XO................",
    "...........X..X.................",
    "................................",
    "................................",
    "................................",
    "................................",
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

def create_walk_animation(base_sprite: list[str], offset: int = 1) -> list[Image.Image]:
    frames = []
    for i in range(FRAMES_PER_DIR):
        img = render_sprite(base_sprite)
        frames.append(img)
    return frames

def create_full_spritesheet() -> Image.Image:
    sheet = Image.new('RGBA', (WIDTH * FRAMES_PER_DIR, HEIGHT * 4), TRANSPARENT)
    
    down1 = render_sprite(PLAYER_DOWN_1)
    down2 = render_sprite(PLAYER_DOWN_2)
    for i in range(FRAMES_PER_DIR):
        frame = down1 if i % 2 == 0 else down2
        sheet.paste(frame, (i * WIDTH, 0))
    
    side_right = render_sprite(PLAYER_SIDE)
    side_left = side_right.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    for i in range(FRAMES_PER_DIR):
        sheet.paste(side_left, (i * WIDTH, HEIGHT))
    
    for i in range(FRAMES_PER_DIR):
        sheet.paste(side_right, (i * WIDTH, HEIGHT * 2))
    
    up = render_sprite(PLAYER_UP)
    for i in range(FRAMES_PER_DIR):
        sheet.paste(up, (i * WIDTH, HEIGHT * 3))
    
    return sheet

if __name__ == "__main__":
    output_dir = "/Users/jachi/Desktop/AgentValley/assets/sprites/player"
    
    front = render_sprite(PLAYER_DOWN_1)
    front.save(f"{output_dir}/player_front.png")
    print(f"Created: {output_dir}/player_front.png")
    
    sheet = create_full_spritesheet()
    sheet.save(f"{output_dir}/player_spritesheet.png")
    print(f"Created: {output_dir}/player_spritesheet.png")
    
    print("Player sprite generation complete!")
