import pygame
from pathlib import Path

pygame.font.init()

displaywidth = 1200
displayheight = 700
fps = 60

table_colour = (15, 66, 50)
table_accent_colour = (23, 99, 76)
table_accent_select = (7, 140, 96)
table_hover_colour = (26, 117, 89)

# Colours
white = (255, 255, 255)
gold_white = (255, 221, 107)
dirty_white = (240, 232, 218)
gold = (255, 195, 0)

soft_black = (10, 10, 10)
space_black = (10, 10, 30)
mid_grey = (163, 163, 163)
dark_grey = (82, 82, 82)
stone_grey = ()
oblivious_grey = (128, 128, 128)

selecting_yellow = (255, 225, 115)

sea_mist = (166, 220, 239)
tropical_blue = (120, 200, 232)
ocean_blue = (74, 174, 219)
azure = (40, 143, 203)
deep_azure = (22, 120, 181)
ocean_depth = (16, 102, 159)
atlantic_blue = (12, 84, 136)
deep_sea = (8, 68, 115)
midnight_ocean = (6, 52, 94)
abyss = (3, 36, 72)

pale_sky = (190, 224, 242)
golden_sky = (153, 207, 237)

#Chip Colours
red_colour = (159, 27, 39)
blue_colour = (21, 38, 110)
green_colour = (27, 120, 75)
black_colour = (9, 14, 18)
bright_purple_colour = (127, 101, 227)
yellow_colour = (255, 206, 48)
orange_colour = (255, 176, 60)
dark_blue = (62, 72, 161)
light_blue = (110, 177, 255)
bright_green = (109, 255, 108)
highlight_yellow = (255, 230, 100)
yellow_green = (183, 255, 0)
bright_red = (255, 49, 49)
bright_blue = (14, 142, 255)
bright_orange = (255, 127, 14)
semi_black_colour = (60, 60, 60)
semi_red_colour = (215, 49, 64)
semi_bright_green = (30, 180, 30)


casino_font = pygame.font.Font(Path(__file__).resolve().parent / "assets"/ "fonts" / "CinzelDecorative-Black.ttf", 20)
h1_casino_font = pygame.font.Font(Path(__file__).resolve().parent / "assets"/ "fonts" / "CinzelDecorative-Black.ttf", 120)
p1_casino_font = pygame.font.Font(Path(__file__).resolve().parent / "assets"/ "fonts" / "CinzelDecorative-Black.ttf", 15)
p2_casino_font = pygame.font.Font(Path(__file__).resolve().parent / "assets"/ "fonts" / "CinzelDecorative-Black.ttf", 25)

p1_game_font = pygame.font.Font(Path(__file__).resolve().parent / "assets"/ "fonts" / "GeistPixel-Regular.ttf", 20)
p2_game_font = pygame.font.Font(Path(__file__).resolve().parent / "assets"/ "fonts" / "GeistPixel-Regular.ttf", 25)
p3_game_font = pygame.font.Font(Path(__file__).resolve().parent / "assets"/ "fonts" / "GeistPixel-Regular.ttf", 30)

