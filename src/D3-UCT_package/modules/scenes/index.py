import pygame
import setting
import savefile
from pathlib import Path

pygame.font.init()



# Variables
game_button_colour1 = setting.table_accent_colour
game_button_colour2 = setting.table_accent_colour
game_button_colour3 = setting.table_accent_colour

game_button_values = [False, False, False, False]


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
            game_button_values[0] = True
    else:
        game_button_colour1 = setting.table_accent_colour
        game_button_values[0] = False
            
    if 450 < mousePos_x < 750 and 0 < mousePos_y < 50:
        if game_button_colour2 == setting.table_hover_colour:
            pass
        else:
            game_button_colour2 = setting.table_hover_colour
            game_button_values[1] = True
    else:
        game_button_colour2 = setting.table_accent_colour
        game_button_values[1] = False

    if 825 < mousePos_x < 1125 and 0 < mousePos_y < 50:
        if game_button_colour3 == setting.table_hover_colour:
            pass
        else:
            game_button_colour3 = setting.table_hover_colour
            game_button_values[2] = True
    else:
        game_button_colour3 = setting.table_accent_colour
        game_button_values[2] = False

def game_option_buttons(surface):
    pygame.draw.rect(surface, game_button_colour1, (75, 0, 300, 50), 0, 0, 0, 0, 5, 5)
    pygame.draw.rect(surface, game_button_colour2, (450, 0, 300, 50), 0, 0, 0, 0, 5, 5)
    pygame.draw.rect(surface, game_button_colour3, (825, 0, 300, 50), 0, 0, 0, 0, 5, 5)

    text = casino_font.render("Uncrossable", True, setting.white)
    text_rect = text.get_rect(center=(225, 25))
    surface.blit(text, text_rect)

    text = casino_font.render("Crash", True, setting.white)
    text_rect = text.get_rect(center=(600, 25))
    surface.blit(text, text_rect)

    text = casino_font.render("Tower", True, setting.white)
    text_rect = text.get_rect(center=(975, 25))
    surface.blit(text, text_rect)

    pygame.draw.rect(surface, setting.white, (75, -5, 300, 55), 3, 0, 0, 0, 5, 5)
    pygame.draw.rect(surface, setting.white, (450, -5, 300, 55), 3, 0, 0, 0, 5, 5)
    pygame.draw.rect(surface, setting.white, (825, -5, 300, 55), 3, 0, 0, 0, 5, 5)

def page_display_title(surface):

    rect_surface = pygame.Surface((1200, 700), pygame.SRCALPHA)
    rect_surface.set_alpha(100)
    pygame.draw.rect(rect_surface, (0, 0, 0), (10, 10, 1180, 680))
    surface.blit(rect_surface, (0, 0))
    
    text = h1_casino_font.render("D3 - UCT", True, setting.gold_white)
    text_box = text.get_rect(center=(600, 250))
    surface.blit(text, text_box)

    text = p1_casino_font.render("Uncrossable", True, setting.white)
    text_box = text.get_rect(center=(655, 305))
    surface.blit(text, text_box)

    text = p1_casino_font.render("Crash", True, setting.white)
    text_box = text.get_rect(center=(768, 305))
    surface.blit(text, text_box)

    text = p1_casino_font.render("Tower", True, setting.white)
    text_box = text.get_rect(center=(852, 305))
    surface.blit(text, text_box)

    text = p2_casino_font.render("A  3 in 1 gambling game", True, setting.white)
    text_box = text.get_rect(center=(740, 329))
    surface.blit(text, text_box)

    text = casino_font.render("By DuckyBoi_XD", True, setting.gold_white)
    text = pygame.transform.rotozoom(text, -5, 1.0)
    text_box = text.get_rect(center=(432, 330))
    surface.blit(text, text_box)

def page_display_stats(surface):

    text = casino_font.render("Uncrossable Stats", True, setting.gold_white)
    text_box = text.get_rect(center=(225, 450))
    surface.blit(text, text_box)

    text = p1_casino_font.render(f"Rounds Played: {savefile.UNCROSSABLE_STATS["rounds"]}", True, setting.white)
    text_box = text.get_rect(midleft=(110, 480))
    surface.blit(text, text_box)

    text = p1_casino_font.render(f"Rounds Won: {savefile.UNCROSSABLE_STATS["wins"]}", True, setting.white)
    text_box = text.get_rect(midleft=(110, 500))
    surface.blit(text, text_box)

    text = p1_casino_font.render(f"Rounds Lost: {savefile.UNCROSSABLE_STATS["loses"]}", True, setting.white)
    text_box = text.get_rect(midleft=(110, 520))
    surface.blit(text, text_box)

    text = p1_casino_font.render(f"Money Gained: {savefile.UNCROSSABLE_STATS["money won"]}", True, setting.white)
    text_box = text.get_rect(midleft=(110, 540))
    surface.blit(text, text_box)

    text = p1_casino_font.render(f"Money Spent: {savefile.UNCROSSABLE_STATS["money spent"]}", True, setting.white)
    text_box = text.get_rect(midleft=(110, 560))
    surface.blit(text, text_box)

    text = p1_casino_font.render(f"Profit: {savefile.UNCROSSABLE_STATS["money profit"]}", True, setting.white)
    text_box = text.get_rect(midleft=(110, 580))
    surface.blit(text, text_box)



    text = casino_font.render("Crash Stats", True, setting.gold_white)
    text_box = text.get_rect(center=(600, 450))
    surface.blit(text, text_box)

    text = p1_casino_font.render(f"Rounds Played: {savefile.CRASH_STATS["rounds"]}", True, setting.white)
    text_box = text.get_rect(midleft=(530, 480))
    surface.blit(text, text_box)

    text = p1_casino_font.render(f"Rounds Won: {savefile.CRASH_STATS["wins"]}", True, setting.white)
    text_box = text.get_rect(midleft=(530, 500))
    surface.blit(text, text_box)

    text = p1_casino_font.render(f"Rounds Lost: {savefile.CRASH_STATS["loses"]}", True, setting.white)
    text_box = text.get_rect(midleft=(530, 520))
    surface.blit(text, text_box)

    text = p1_casino_font.render(f"Money Gained: {savefile.CRASH_STATS["money won"]}", True, setting.white)
    text_box = text.get_rect(midleft=(530, 540))
    surface.blit(text, text_box)

    text = p1_casino_font.render(f"Money Spent: {savefile.CRASH_STATS["money spent"]}", True, setting.white)
    text_box = text.get_rect(midleft=(530, 560))
    surface.blit(text, text_box)

    text = p1_casino_font.render(f"Profit: {savefile.CRASH_STATS["money profit"]}", True, setting.white)
    text_box = text.get_rect(midleft=(530, 580))
    surface.blit(text, text_box)



    text = casino_font.render("Tower Stats", True, setting.gold_white)
    text_box = text.get_rect(center=(975, 450))
    surface.blit(text, text_box)

    text = p1_casino_font.render(f"Rounds Played: {savefile.TOWER_STATS["rounds"]}", True, setting.white)
    text_box = text.get_rect(midleft=(905, 480))
    surface.blit(text, text_box)

    text = p1_casino_font.render(f"Rounds Won: {savefile.TOWER_STATS["wins"]}", True, setting.white)
    text_box = text.get_rect(midleft=(905, 500))
    surface.blit(text, text_box)

    text = p1_casino_font.render(f"Rounds Lost: {savefile.TOWER_STATS["loses"]}", True, setting.white)
    text_box = text.get_rect(midleft=(905, 520))
    surface.blit(text, text_box)

    text = p1_casino_font.render(f"Money Gained: {savefile.TOWER_STATS["money won"]}", True, setting.white)
    text_box = text.get_rect(midleft=(905, 540))
    surface.blit(text, text_box)

    text = p1_casino_font.render(f"Money Spent: {savefile.TOWER_STATS["money spent"]}", True, setting.white)
    text_box = text.get_rect(midleft=(905, 560))
    surface.blit(text, text_box)

    text = p1_casino_font.render(f"Profit: {savefile.TOWER_STATS["money profit"]}", True, setting.white)
    text_box = text.get_rect(midleft=(905, 580))
    surface.blit(text, text_box)


    text = casino_font.render(f"Total Money: {savefile.GLOBAL_STATS["money"]}", True, setting.gold_white)
    text_box = text.get_rect(center=(225, 645))
    surface.blit(text, text_box)

    text = casino_font.render(f"Total Rounds Played: {savefile.GLOBAL_STATS["rounds"]}", True, setting.gold_white)
    text_box = text.get_rect(center=(600, 645))
    surface.blit(text, text_box)

    text = casino_font.render(f"Money Peak: {savefile.GLOBAL_STATS["money peak"]}", True, setting.gold_white)
    text_box = text.get_rect(center=(975, 645))
    surface.blit(text, text_box)
