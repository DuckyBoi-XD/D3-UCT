import pygame, savefile, setting, animation

from pathlib import Path

from PIL import Image

pygame.font.init()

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
            