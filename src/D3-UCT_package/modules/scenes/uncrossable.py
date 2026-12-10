import pygame, savefile, setting, animation
from scenes import index

from pathlib import Path

from PIL import Image

pygame.font.init()

multiplyer = [1, 1.2, 1.5, 2.0, 3.0, 5.0, 10.0, 25.0, 75.0, 100.0]

class duck_animation:
    def __init__(self, scale=3):
        self.float_frames, self.falling_frames, self.lose_frames = [], [], []

        with Image.open(Path(__file__).resolve().parent.parent / "assets"/ "animation" / "uncrossable" / "float.gif") as duck_image:
            for i in range(getattr(duck_image, "n_frames", 1)):
                duck_image.seek(i)
                frame = duck_image.convert("RGBA")
                self.float_frames.append(pygame.image.frombytes(frame.tobytes(), frame.size, "RGBA"))

        with Image.open(Path(__file__).resolve().parent.parent / "assets"/ "animation" / "uncrossable" / "falling.gif") as duck_image:
            for i in range(getattr(duck_image, "n_frames", 1)):
                duck_image.seek(i)
                frame = duck_image.convert("RGBA")
                self.falling_frames.append(pygame.image.frombytes(frame.tobytes(), frame.size, "RGBA"))

        with Image.open(Path(__file__).resolve().parent.parent / "assets"/ "animation" / "uncrossable" / "lose.gif") as duck_image:
            for i in range(getattr(duck_image, "n_frames", 1)):
                duck_image.seek(i)
                frame = duck_image.convert("RGBA")
                self.lose_frames.append(pygame.image.frombytes(frame.tobytes(), frame.size, "RGBA"))

        if scale != 1:
            self.float_frames = [pygame.transform.scale(f, (f.get_width() * scale, f.get_height() * scale)) for f in self.float_frames]
            self.falling_frames = [pygame.transform.scale(f, (f.get_width() * scale, f.get_height() * scale)) for f in self.falling_frames]
            self.lose_frames = [pygame.transform.scale(f, (f.get_width() * scale, f.get_height() * scale)) for f in self.lose_frames]

        self.animation_list = [self.float_frames, self.falling_frames, self.lose_frames]
        self.current_animation = self.float_frames


DA = duck_animation(scale=2.5)

def page_display(surface):
    rect_surface = pygame.Surface((1200, 700), pygame.SRCALPHA)
    rect_surface.set_alpha(75)
    pygame.draw.rect(rect_surface, (0, 0, 0), (10, 10, 1180, 680))
    surface.blit(rect_surface, (0, 0))

    pygame.draw.rect(surface, setting.golden_sky, (45, 90, 1110, 270), 0, 0, 25, 25, 0, 0)

    pygame.draw.rect(surface, setting.sea_mist, (50, 360, 110, 300), 0, 0, 0, 0, 25, 0)
    pygame.draw.rect(surface, setting.tropical_blue, (160, 360, 110, 300))
    pygame.draw.rect(surface, setting.ocean_blue, (270, 360, 110, 300))
    pygame.draw.rect(surface, setting.azure, (380, 360, 110, 300))
    pygame.draw.rect(surface, setting.deep_azure, (490, 360, 110, 300))

    pygame.draw.rect(surface, setting.ocean_depth, (600, 360, 110, 300))
    pygame.draw.rect(surface, setting.atlantic_blue, (710, 360, 110, 300))
    pygame.draw.rect(surface, setting.deep_sea, (820, 360, 110, 300))
    pygame.draw.rect(surface, setting.midnight_ocean, (930, 360, 110, 300))
    pygame.draw.rect(surface, setting.abyss, (1040, 360, 110, 300), 0, 0, 0, 0, 0, 25)

    text1 = index.p2_casino_font.render("1.0x", True, setting.dirty_white)
    text_rect1 = text1.get_rect(center=(105, 450))
    text2 = index.p2_casino_font.render("1.2x", True, setting.dirty_white)
    text_rect2 = text2.get_rect(center=(215, 450))
    text3 = index.p2_casino_font.render("1.5x", True, setting.dirty_white)
    text_rect3 = text3.get_rect(center=(325, 450))
    text4 = index.p2_casino_font.render("2.0x", True, setting.dirty_white)
    text_rect4 = text4.get_rect(center=(435, 450))
    text5 = index.p2_casino_font.render("3.0x", True, setting.dirty_white)
    text_rect5 = text5.get_rect(center=(545, 450))
    text6 = index.p2_casino_font.render("5.0x", True, setting.dirty_white)
    text_rect6 = text6.get_rect(center=(655, 450))
    text7 = index.p2_casino_font.render("10.0x", True, setting.dirty_white)
    text_rect7 = text7.get_rect(center=(765, 450))
    text8 = index.p2_casino_font.render("25.0x", True, setting.dirty_white)
    text_rect8 = text8.get_rect(center=(875, 450))
    text9 = index.p2_casino_font.render("75.0x", True, setting.dirty_white)
    text_rect9 = text9.get_rect(center=(985, 450))
    text10 = index.p2_casino_font.render("100.0x", True, setting.dirty_white)
    text_rect10 = text10.get_rect(center=(1095, 450))

    text_list = [text1, text2, text3, text4, text5, text6, text7, text8, text9, text10]
    text_rect_list = [text_rect1, text_rect2, text_rect3, text_rect4, text_rect5, text_rect6, text_rect7, text_rect8, text_rect9, text_rect10]

    for i, _ in enumerate(text_list):
        surface.blit(text_list[i], text_rect_list[i])

    pygame.draw.rect(surface, setting.dirty_white, (45, 85, 1110, 575), 10, 25)

def page_display_ocean(surface):

    ocean_surface = pygame.Surface((1200, 700), pygame.SRCALPHA)
    ocean_surface.set_alpha(75)

    pygame.draw.rect(ocean_surface, setting.sea_mist, (50, 360, 110, 300), 0, 0, 0, 0, 25, 0)
    pygame.draw.rect(ocean_surface, setting.tropical_blue, (160, 360, 110, 300))
    pygame.draw.rect(ocean_surface, setting.ocean_blue, (270, 360, 110, 300))
    pygame.draw.rect(ocean_surface, setting.azure, (380, 360, 110, 300))
    pygame.draw.rect(ocean_surface, setting.deep_azure, (490, 360, 110, 300))

    pygame.draw.rect(ocean_surface, setting.ocean_depth, (600, 360, 110, 300))
    pygame.draw.rect(ocean_surface, setting.atlantic_blue, (710, 360, 110, 300))
    pygame.draw.rect(ocean_surface, setting.deep_sea, (820, 360, 110, 300))
    pygame.draw.rect(ocean_surface, setting.midnight_ocean, (930, 360, 110, 300))
    pygame.draw.rect(ocean_surface, setting.abyss, (1040, 360, 110, 310), 0, 0, 0, 0, 0, 25)

    surface.blit(ocean_surface, (0, 0))
            