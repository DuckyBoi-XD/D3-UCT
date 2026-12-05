import pygame
import setting
import savefile
from pathlib import Path

pygame.font.init()

def page_display(surface):
    rect_surface = pygame.Surface((1200, 700), pygame.SRCALPHA)
    rect_surface.set_alpha(100)

    pygame.draw.rect(rect_surface, (0, 0, 0), (10, 10, 1180, 680))

    surface.blit(rect_surface, (0, 0))