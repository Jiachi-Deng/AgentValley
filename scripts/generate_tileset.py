#!/usr/bin/env python3
from PIL import Image

TILE_SIZE = 16
SHEET_WIDTH = 4
SHEET_HEIGHT = 4

TRANSPARENT = (0, 0, 0, 0)
GRASS_LIGHT = (124, 185, 100, 255)
GRASS_DARK = (100, 160, 80, 255)
GRASS_ACCENT = (140, 200, 115, 255)
DIRT = (160, 120, 80, 255)
DIRT_DARK = (140, 100, 65, 255)
WATER = (80, 150, 200, 255)
WATER_LIGHT = (100, 180, 220, 255)
STONE = (140, 140, 150, 255)
STONE_DARK = (110, 110, 120, 255)

def create_grass_tile() -> Image.Image:
    img = Image.new('RGBA', (TILE_SIZE, TILE_SIZE), GRASS_LIGHT)
    pixels = img.load()
    if pixels is None:
        return img
    for y in range(TILE_SIZE):
        for x in range(TILE_SIZE):
            if (x + y) % 7 == 0:
                pixels[x, y] = GRASS_DARK
            elif (x * y) % 11 == 0:
                pixels[x, y] = GRASS_ACCENT
    return img

def create_dirt_tile() -> Image.Image:
    img = Image.new('RGBA', (TILE_SIZE, TILE_SIZE), DIRT)
    pixels = img.load()
    if pixels is None:
        return img
    for y in range(TILE_SIZE):
        for x in range(TILE_SIZE):
            if (x + y) % 5 == 0:
                pixels[x, y] = DIRT_DARK
    return img

def create_water_tile() -> Image.Image:
    img = Image.new('RGBA', (TILE_SIZE, TILE_SIZE), WATER)
    pixels = img.load()
    if pixels is None:
        return img
    for y in range(TILE_SIZE):
        for x in range(TILE_SIZE):
            if (x + y) % 4 == 0:
                pixels[x, y] = WATER_LIGHT
    return img

def create_stone_tile() -> Image.Image:
    img = Image.new('RGBA', (TILE_SIZE, TILE_SIZE), STONE)
    pixels = img.load()
    if pixels is None:
        return img
    for y in range(TILE_SIZE):
        for x in range(TILE_SIZE):
            if (x * 3 + y * 2) % 8 == 0:
                pixels[x, y] = STONE_DARK
    return img

def create_tileset() -> Image.Image:
    sheet = Image.new('RGBA', (TILE_SIZE * SHEET_WIDTH, TILE_SIZE * SHEET_HEIGHT), TRANSPARENT)
    
    sheet.paste(create_grass_tile(), (0, 0))
    sheet.paste(create_dirt_tile(), (TILE_SIZE, 0))
    sheet.paste(create_water_tile(), (TILE_SIZE * 2, 0))
    sheet.paste(create_stone_tile(), (TILE_SIZE * 3, 0))
    
    return sheet

if __name__ == "__main__":
    output_dir = "/Users/jachi/Desktop/AgentValley/assets/sprites"
    
    tileset = create_tileset()
    tileset.save(f"{output_dir}/tileset.png")
    print(f"Created: {output_dir}/tileset.png")
    
    print("Tileset generation complete!")
