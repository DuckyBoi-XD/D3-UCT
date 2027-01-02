import pygame, savefile, setting, animation, math, random
from scenes import index

import random

pygame.font.init()

class tower_game:
    def __init__(self):
        self.multiplier_list = (1.5, 1.75, 3.5, 7, 28, 112)

        self.small_screen_outline_colour = [255, 255, 255]
        self.confimation_colour = setting.dirty_white
        self.bet_indicating_colour = setting.dirty_white

        self.game_multipler = 0
        self.game_multipler_cashout = 0
        self.game_outcome_bet = 0
        self.lose_conditioning = False
        self.cashout_conditioning = False

        self.bet_control_colours = [setting.green_colour, setting.gold, setting.gold, setting.gold, setting.gold]
        self.bet_control = [False, False, False, False, False]

        self.small_screen_outline_count = 60

        self.game_squares = [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]

    def page_display(self, surface):
        rect_surface = pygame.Surface((1200, 700), pygame.SRCALPHA)
        rect_surface.set_alpha(75)
        pygame.draw.rect(rect_surface, (0, 0, 0), (10, 10, 1180, 680))
        surface.blit(rect_surface, (0, 0))

        pygame.draw.rect(surface, setting.mid_grey, (45, 85, 1110, 575), 0, 20)

        pygame.draw.rect(surface, setting.soft_black, (250, 110, 700, 150), 0, 20)
        pygame.draw.rect(surface, self.small_screen_outline_colour, (250, 110, 700, 150), 5, 20)

        wallet = index.bet_simplificator(str(savefile.GLOBAL_STATS["money"]))

        text = setting.p1_game_font.render(f"Money: ${wallet}", True, setting.dirty_white)
        text_rect = text.get_rect(midleft=(280, 140))
        surface.blit(text, text_rect)

        text = setting.p2_game_font.render(f"Betting:", True, setting.dirty_white)
        text_rect = text.get_rect(center=(600, 140))
        surface.blit(text, text_rect)

        if index.original_bet == "":
            index.original_bet_modified = "0"
        else:
            if "." in index.original_bet:
                if len(index.original_bet) == 1:
                    index.original_bet = "0."
                value, decimal_value = index.original_bet.split(".")
                if value == "":
                    value = "0"
                index.original_bet_modified = f"{math.floor(float(value)*100)/100:,.0f}" + "." + decimal_value
            else:
                index.original_bet_modified = f"{math.floor(float(index.original_bet)*100)/100:,.0f}"
        text = setting.p1_game_font.render(index.original_bet_modified, True, self.bet_indicating_colour)
        text_rect = text.get_rect(center=(600, 180))
        surface.blit(text, text_rect)

        if index.simplified_bet == None:
            index.simplified_bet = "0.00"

        if index.simplified_bet == "___":
            text = setting.p1_game_font.render(f"{index.simplified_bet}", True, setting.dirty_white)
        else:
            text = setting.p1_game_font.render(f"{index.simplified_bet}", True, setting.dirty_white)
        text_rect = text.get_rect(midright=(600, 205))
        surface.blit(text, text_rect)

        text = setting.p1_game_font.render(f" x", True, setting.dirty_white)
        text_rect = text.get_rect(center=(606, 205))
        surface.blit(text, text_rect)

        text = setting.p1_game_font.render(f"{self.game_multipler:.2f}", True, setting.dirty_white)
        text_rect = text.get_rect(midleft=(618, 205))
        surface.blit(text, text_rect)

        if index.outcome_bet == "___":
            index.outcome_bet = "0.00"

        if index.outcome_bet == "___" or index.outcome_bet[-1].isalpha():
            text = setting.p1_game_font.render(f"${index.outcome_bet}", True, setting.bright_green)
        else:
            text = setting.p1_game_font.render(f"${index.bet_simplificator(index.outcome_bet)}", True, setting.bright_green)
        text_rect = text.get_rect(center=(600, 230))
        surface.blit(text, text_rect)

    def game_logic(self):
        pass

    def game_working_display(self, surface):
        pygame.draw.rect(surface, setting.dark_grey, (320, 280, 560, 350), 0, 10)

        for indexa, ia in enumerate(self.game_squares):
            for indexb, ib in enumerate (ia):
                x_value = (indexa*70) + ((indexa*2)*10) + 20 + 320
                y_value = (indexb*70) + (indexb*10) + 20 + 280
                if ib == 0: # Rest
                    pygame.draw.rect(surface, setting.dirty_white, (x_value, y_value, 70, 70), 0, 5)
                elif ib == 1: # Highlight-Option
                    pygame.draw.rect(surface, setting.highlight_yellow, (x_value, y_value, 70, 70), 0, 5)
                elif ib == 2: # Highlight-Row
                    pygame.draw.rect(surface, setting.yellow_colour, (x_value, y_value, 70, 70), 0, 5)
                elif ib == 3: # Correct-Guess
                    pygame.draw.rect(surface, setting.bright_green, (x_value, y_value, 70, 70), 0, 5)
                elif ib == 4: # Wrong-Guess
                    pygame.draw.rect(surface, setting.bright_red, (x_value, y_value, 70, 70), 0, 5)
                elif ib == 5: # Past
                    pygame.draw.rect(surface, setting.oblivious_grey, (x_value, y_value, 70, 70), 0, 5)
                pygame.draw.rect(surface, setting.dirty_white, (x_value, y_value, 70, 70), 0, 5)

    def page_border(self, surface):
        pygame.draw.rect(surface, setting.dirty_white, (45, 85, 1110, 575), 10, 25)

    def game_display(self, surface, dt):
        self.page_display(surface)
        self.game_working_display(surface)
        self.page_border(surface)


TG = tower_game()