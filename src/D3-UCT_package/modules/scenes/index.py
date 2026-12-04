import pygame
import setting
from pathlib import Path

pygame.font.init()



# Variables
game_button_colour1 = setting.table_accent_colour
game_button_colour2 = setting.table_accent_colour
game_button_colour3 = setting.table_accent_colour


casino_font = pygame.font.Font(Path(__file__).resolve().parent.parent / "assets"/ "fonts" / "CinzelDecorative-Black.ttf", 20)
h1_casino_font = pygame.font.Font(Path(__file__).resolve().parent.parent / "assets"/ "fonts" / "CinzelDecorative-Black.ttf", 120)
p1_casino_font = pygame.font.Font(Path(__file__).resolve().parent.parent / "assets"/ "fonts" / "CinzelDecorative-Black.ttf", 15)
p2_casino_font = pygame.font.Font(Path(__file__).resolve().parent.parent / "assets"/ "fonts" / "CinzelDecorative-Black.ttf", 25)


game_button_colours = [game_button_colour1, game_button_colour2, game_button_colour3]

def game_option_buttons_hover():
    global game_button_colour1, game_button_colour2, game_button_colour3, game_button_colours
    mousePos_x, mousePos_y = pygame.mouse.get_pos()
    if 75 < mousePos_x < 375 and 0 < mousePos_y < 50:
        if game_button_colour1 == setting.table_hover_colour:
            pass
        else:
            game_button_colour1 = setting.table_hover_colour
    else:
        game_button_colour1 = setting.table_accent_colour
            
    if 450 < mousePos_x < 750 and 0 < mousePos_y < 50:
        if game_button_colour2 == setting.table_hover_colour:
            pass
        else:
            game_button_colour2 = setting.table_hover_colour
    else:
        game_button_colour2 = setting.table_accent_colour

    if 825 < mousePos_x < 1125 and 0 < mousePos_y < 50:
        if game_button_colour3 == setting.table_hover_colour:
            pass
        else:
            game_button_colour3 = setting.table_hover_colour
    else:
        game_button_colour3 = setting.table_accent_colour

def game_option_buttons(surface):
    pygame.draw.rect(surface, game_button_colour1, (75, 0, 300, 50), 0, 0, 0, 0, 5, 5)
    pygame.draw.rect(surface, game_button_colour2, (450, 0, 300, 50), 0, 0, 0, 0, 5, 5)
    pygame.draw.rect(surface, game_button_colour3, (825, 0, 300, 50), 0, 0, 0, 0, 5, 5)

    box1_text = casino_font.render("Uncrossable", True, setting.white)
    box1_text_rect = box1_text.get_rect(center=(225, 25))
    surface.blit(box1_text, box1_text_rect)

    box2_text = casino_font.render("Crash", True, setting.white)
    box2_text_rect = box2_text.get_rect(center=(600, 25))
    surface.blit(box2_text, box2_text_rect)

    box3_text = casino_font.render("Tower", True, setting.white)
    box3_text_rect = box3_text.get_rect(center=(975, 25))
    surface.blit(box3_text, box3_text_rect)

    pygame.draw.rect(surface, setting.white, (75, -5, 300, 55), 3, 0, 0, 0, 5, 5)
    pygame.draw.rect(surface, setting.white, (450, -5, 300, 55), 3, 0, 0, 0, 5, 5)
    pygame.draw.rect(surface, setting.white, (825, -5, 300, 55), 3, 0, 0, 0, 5, 5)

def page_display_title(surface):
    h1_text = h1_casino_font.render("D3 - UCT", True, setting.gold_white)
    h1_text_box = h1_text.get_rect(center=(600, 250))
    surface.blit(h1_text, h1_text_box)

    p1_text = p1_casino_font.render("Uncrossable", True, setting.white)
    p1_text_box = p1_text.get_rect(center=(655, 305))
    surface.blit(p1_text, p1_text_box)

    p1_text = p1_casino_font.render("Crash", True, setting.white)
    p1_text_box = p1_text.get_rect(center=(768, 305))
    surface.blit(p1_text, p1_text_box)

    p1_text = p1_casino_font.render("Tower", True, setting.white)
    p1_text_box = p1_text.get_rect(center=(852, 305))
    surface.blit(p1_text, p1_text_box)

    p2_text = p2_casino_font.render("A  3 in 1 gambling game", True, setting.white)
    p2_text_box = p2_text.get_rect(center=(740, 329))
    surface.blit(p2_text, p2_text_box)

    casino_text = casino_font.render("By DuckyBoi_XD", True, setting.gold_white)
    casino_text = pygame.transform.rotozoom(casino_text, -5, 1.0)
    casino_text_box = casino_text.get_rect(center=(432, 330))
    surface.blit(casino_text, casino_text_box)

def page_display_stats(surface):
    p2_text = casino_font.render("Uncrossable Stats", True, setting.white)
    p2_text_box = p2_text.get_rect(center=(225, 450))
    surface.blit(p2_text, p2_text_box)

    p2_text = casino_font.render("Crash Stats", True, setting.white)
    p2_text_box = p2_text.get_rect(center=(600, 450))
    surface.blit(p2_text, p2_text_box)

    p2_text = casino_font.render("Tower Stats", True, setting.white)
    p2_text_box = p2_text.get_rect(center=(975, 450))
    surface.blit(p2_text, p2_text_box)

def page_display(surface):
    game_option_buttons(surface)
    page_display_title(surface)
    page_display_stats(surface)
