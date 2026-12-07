import pygame
import setting
import savefile
from pathlib import Path

from PIL import Image

pygame.font.init()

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
