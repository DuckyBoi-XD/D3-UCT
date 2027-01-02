import pygame, savefile, setting, animation, math, random
from scenes import index

import random

pygame.font.init()

class tower_game:
    def __init__(self):
        self.multiplier_list = (1, 1.5, 2, 4, 10, 40, 120)

        self.small_screen_outline_colour = [255, 255, 255]
        self.confimation_colour = setting.dirty_white
        self.bet_indicating_colour = setting.dirty_white

        self.game_stage = 0
        self.game_multipler = 0
        self.lose_conditioning = False
        self.cashout_conditioning = False

        self.bet_control_colours = [setting.green_colour, setting.gold, setting.gold, setting.gold, setting.gold]
        self.bet_control = [False, False, False, False, False]

        self.small_screen_outline_count = 60

        self.game_squares = [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]
        self.hover_square_row_values = (340, 430, 520, 610, 700, 790)
        self.game_roll_start = False
        self.game_button_seed = ([4], [4], [4, 4], [4, 4], [4, 4, 4], [4, 4, 4])
        self.game_button_hover = 4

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

    def game_controls(self, surface):
        pygame.draw.rect(surface, self.bet_control_colours[0], (970, 112, 158, 148), 0, 10)
        pygame.draw.rect(surface, setting.dirty_white, (970, 112, 158, 148), 2, 10)
        if index.betting:
            text = setting.p3_game_font.render("BET", True, setting.dirty_white)
        else:
            text = setting.p3_game_font.render("CASHOUT", True, setting.dirty_white)
        text_rect = text.get_rect(center=(1049, 186))
        surface.blit(text, text_rect)

        pygame.draw.rect(surface, self.bet_control_colours[1], (70, 112, 79, 74), 0, 0, 10, 0, 0, 0)
        pygame.draw.rect(surface, self.bet_control_colours[2], (70, 184, 79, 74), 0, 0, 0, 0, 10, 0)
        pygame.draw.rect(surface, self.bet_control_colours[3], (147, 112, 79, 74), 0, 0, 0, 10, 0, 0)
        pygame.draw.rect(surface, self.bet_control_colours[4], (147, 184, 79, 74), 0, 0, 0, 0, 0, 10)

        pygame.draw.rect(surface, setting.dirty_white, (70, 112, 79, 74), 2, 0, 10, 0, 0, 0)
        pygame.draw.rect(surface, setting.dirty_white, (70, 184, 79, 74), 2, 0, 0, 0, 10, 0)
        pygame.draw.rect(surface, setting.dirty_white, (147, 112, 79, 74), 2, 0, 0, 10, 0, 0)
        pygame.draw.rect(surface, setting.dirty_white, (147, 184, 79, 74), 2, 0, 0, 0, 0, 10)

        quick_bet_text = ("ALL-IN", "1/4", "1/10", "1/50")
        quick_bet_text_pos = ((109.5, 149), (109.5, 221), (186.5, 149), (186.5, 221))

        for i, value in enumerate(quick_bet_text):
            text = setting.p1_game_font.render(value, True, setting.soft_black)
            text_rect = text.get_rect(center=quick_bet_text_pos[i])
            surface.blit(text, text_rect)

    def betting_control_trigger(self):
        mousePos_x, mousePos_y = pygame.mouse.get_pos()
        if index.game_running:
            if self.lose_conditioning or self.cashout_conditioning:
                if 970 < mousePos_x < 1128 and 112 < mousePos_y < 260:
                    if self.bet_control_colours[0] == setting.bright_green: pass
                    else:
                        self.bet_control_colours[0] = setting.bright_green
                        self.bet_control[0] = True
                else:
                    if self.bet_control_colours[0] == setting.green_colour: pass
                    else:
                        self.bet_control_colours[0] = setting.green_colour
                        self.bet_control[0] = False

                '''
                elif self.rocket_countdown > 1:
                    if self.bet_control_colours[0] == setting.bright_orange: pass
                    else:
                        self.bet_control_colours[0] = setting.bright_orange
                        self.bet_control[0] = False
                '''

            else:
                if 970 < mousePos_x < 1128 and 112 < mousePos_y < 260:
                    if self.bet_control_colours[0] == setting.bright_green: pass
                    else:
                        self.bet_control_colours[0] = setting.bright_green
                        self.bet_control[0] = True
                else:
                    if self.bet_control_colours[0] == setting.green_colour: pass
                    else:
                        self.bet_control_colours[0] = setting.green_colour
                        self.bet_control[0] = False

                button_hover_change = False
                pos_x_value = self.hover_square_row_values[self.game_stage]
                if pos_x_value < mousePos_x < pos_x_value+70:
                    if 300 < mousePos_y < 370:
                        self.game_squares[self.game_stage][0] = 1
                        self.game_button_hover = 0
                        button_hover_change = True
                    else: 
                        self.game_squares[self.game_stage][0] = 2

                    if 380 < mousePos_y < 450:
                        self.game_squares[self.game_stage][1] = 1
                        self.game_button_hover = 1
                    else: 
                        self.game_squares[self.game_stage][1] = 2
                        button_hover_change = True

                    if 460 < mousePos_y < 530:
                        self.game_squares[self.game_stage][2] = 1
                        self.game_button_hover = 2
                    else: 
                        self.game_squares[self.game_stage][2] = 2
                        button_hover_change = True

                    if 540 < mousePos_y < 610:
                        self.game_squares[self.game_stage][3] = 1
                        self.game_button_hover = 3
                    else: 
                        self.game_squares[self.game_stage][3] = 2
                        button_hover_change = True

                    if not button_hover_change:
                        self.game_button_hover = 4
                        for indexa, _ in enumerate(self.game_squares[self.game_stage]):
                            self.game_squares[self.game_stage][indexa] = 2
                else:
                    self.game_button_hover = 4
                    for indexa, _ in enumerate(self.game_squares[self.game_stage]):
                        self.game_squares[self.game_stage][indexa] = 2

        else:
            if index.bet_overflow:
                if self.bet_control_colours[0] == setting.red_colour: pass
                else:
                    self.bet_control_colours[0] = setting.red_colour
                    self.bet_control[0] = False

            elif 970 < mousePos_x < 1128 and 112 < mousePos_y < 260:
                if self.bet_control_colours[0] != setting.bright_green:
                    self.bet_control[0] = True
                    self.bet_control_colours[0] = setting.bright_green

            else:
                if self.bet_control_colours[0] == setting.green_colour: pass
                else:
                    self.bet_control_colours[0] = setting.green_colour
                    self.bet_control[0] = False

        if not index.betting:
            if self.bet_control_colours[1] == setting.red_colour: pass
            else:
                self.bet_control_colours[1] = setting.red_colour
                self.bet_control[1] = False

            if self.bet_control_colours[2] == setting.red_colour: pass
            else:
                self.bet_control_colours[2] = setting.red_colour
                self.bet_control[2] = False

            if self.bet_control_colours[3] == setting.red_colour: pass
            else:
                self.bet_control_colours[3] = setting.red_colour
                self.bet_control[3] = False

            if self.bet_control_colours[4] == setting.red_colour: pass
            else:
                self.bet_control_colours[4] = setting.red_colour
                self.bet_control[4] = False

            self.bet_control_colours[1] = setting.red_colour
            self.bet_control_colours[2] = setting.red_colour
            self.bet_control_colours[3] = setting.red_colour
            self.bet_control_colours[4] = setting.red_colour
            return

        if 70 < mousePos_x < 148 and 112 < mousePos_y < 185:
            if self.bet_control_colours[1] == setting.yellow_colour: pass
            else:
                self.bet_control_colours[1] = setting.yellow_colour
                self.bet_control[1] = True
        else:
            if self.bet_control_colours[1] == setting.gold: pass
            else:
                self.bet_control_colours[1] = setting.gold
                self.bet_control[1] = False

        if 70 < mousePos_x < 148 and 185 < mousePos_y < 258:
            if self.bet_control_colours[2] == setting.yellow_colour: pass
            else:
                self.bet_control_colours[2] = setting.yellow_colour
                self.bet_control[2] = True
        else:
            if self.bet_control_colours[2] == setting.gold: pass
            else:
                self.bet_control_colours[2] = setting.gold
                self.bet_control[2] = False

        if 148 < mousePos_x < 226 and 112 < mousePos_y < 185:
            if self.bet_control_colours[3] == setting.yellow_colour: pass
            else:
                self.bet_control_colours[3] = setting.yellow_colour
                self.bet_control[3] = True
        else:
            if self.bet_control_colours[3] == setting.gold: pass
            else:
                self.bet_control_colours[3] = setting.gold
                self.bet_control[3] = False

        if 148 < mousePos_x < 226 and 185 < mousePos_y < 258:
            if self.bet_control_colours[4] == setting.yellow_colour: pass
            else:
                self.bet_control_colours[4] = setting.yellow_colour
                self.bet_control[4] = True
        else:
            if self.bet_control_colours[4] == setting.gold: pass
            else:
                self.bet_control_colours[4] = setting.gold
                self.bet_control[4] = False

    def button_action_logic(self):
        for i, value in enumerate(self.bet_control):
            if value:
                if i == 0:
                    if index.betting:
                        self.bet_pass()
                    elif index.game_running and not self.lose_conditioning and not self.cashout_conditioning:
                        savefile.GLOBAL_STATS["money"] += float(math.floor((float(index.original_bet) * self.game_multipler)*100)/100)
                        self.cashout_conditioning = True
                        self.glow_active = True
                        self.small_screen_outline_count = 0
                        index.game_running = False
                        index.betting = True

                        for indexa, ia in enumerate(self.game_button_seed):
                            for _, ib in enumerate(ia):
                                self.game_squares[indexa][ib] = 4
                        for indexa, ia in enumerate(self.game_squares):
                            for indexb, ib in enumerate(ia):
                                if ib not in (3, 4, 6):
                                    self.game_squares[indexa][indexb] = 5

                        savefile.save_game()
                            
                elif (i == 1 or i == 2 or i == 3 or i == 4) and index.betting:
                    if i == 1:
                        index.original_bet = str(f"{math.floor(savefile.GLOBAL_STATS['money']*100)/100:.2f}")
                    elif i == 2:
                        index.original_bet = str(f"{math.floor((savefile.GLOBAL_STATS['money']/4)*100)/100:.2f}")
                    elif i == 3:
                        index.original_bet = str(f"{math.floor((savefile.GLOBAL_STATS['money']/10)*100)/100:.2f}")
                    elif i == 4:
                        index.original_bet = str(f"{math.floor((savefile.GLOBAL_STATS['money']/50)*100)/100:.2f}")
                    
                    self.bet_pass()

        if self.game_button_hover != 4:
            for i in self.game_button_seed[self.game_stage]:
                if self.game_button_hover == i:
                    self.game_squares[self.game_stage][self.game_button_hover] = 6
                    self.lose_conditioning = True
                    index.betting = True

                    for indexa, ia in enumerate(self.game_button_seed):
                        for _, ib in enumerate(ia):
                            if self.game_squares[indexa][ib] != 6:
                                self.game_squares[indexa][ib] = 4
                    for indexa, ia in enumerate(self.game_squares):
                        for indexb, ib in enumerate(ia):
                            if ib not in (3, 4, 6):
                                self.game_squares[indexa][indexb] = 5
                    break
            if not self.lose_conditioning:
                self.game_squares[self.game_stage][self.game_button_hover] = 3
                self.game_stage += 1
                self.game_multipler = self.multiplier_list[self.game_stage]

                index.outcome_bet = str(self.multiplier_list[self.game_stage] * float(index.original_bet))

    def bet_pass(self):
        if not index.bet_overflow:
            self.game_reset_var_assignment()

            index.betting = False
            index.game_running = True
            self.game_roll_start = True
            index.simplified_bet = index.bet_simplificator(index.original_bet)
            
            if index.original_bet == "":
                index.original_bet = "0"
                index.outcome_bet = "0"
            else:
                index.outcome_bet = str(self.game_multipler * float(index.original_bet))
            savefile.GLOBAL_STATS["money"] -= float(index.original_bet)
            savefile.TOWER_STATS["money spent"] += float(index.original_bet)
            savefile.save_game()

            if "." in index.outcome_bet:
                reg_value, decimal_value = str(index.outcome_bet).split(".")
                if len(decimal_value) != 2:
                    adding_decimal_point = len(decimal_value) - 2
                    if adding_decimal_point > 0:
                        decimal_value = decimal_value[:2]
                    elif adding_decimal_point < 0:
                        for _ in range(abs(adding_decimal_point)):
                            decimal_value += "0"
                    index.outcome_bet = reg_value + "." + decimal_value
            else:
                index.outcome_bet += ".00"
            index.outcome_bet = index.bet_simplificator(index.outcome_bet)

    def game_reset_var_assignment(self):
        self.game_stage = 0

        self.lose_conditioning = False
        self.cashout_conditioning = False

        animation.GA.duck_index = 0

        self.game_multipler = 1.00
        animation.GA.loop = True

        self.cooldown_end_game_start = False
        self.multiplier_colour = setting.dirty_white

        self.small_screen_outline_colour = [255, 255, 255]
        self.small_screen_outline_count = 60
        self.glow_active = False
        self.colour_steps = []

        self.game_squares = [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]
        self.game_button_seed = ([4], [4], [4, 4], [4, 4], [4, 4, 4], [4, 4, 4])
        self.game_button_hover = 4

        index.bet_overflow_checker()

    def game_logic(self):
        if index.game_running and not self.lose_conditioning:

            '''game seed roll'''
            if self.game_roll_start:
                self.game_roll_start = False

                self.game_button_seed = ([4], [4], [4, 4], [4, 4], [4, 4, 4], [4, 4, 4]) # 4 for blank

                for indexa, ia in enumerate(self.game_button_seed):
                    for indexb in range(len(ia)):
                        while True:
                            random_number = random.randint(0, 3)
                            if random_number in ia:
                                continue
                            else:
                                self.game_button_seed[indexa][indexb] = random_number
                                break
                print(self.game_button_seed)

            '''colouring the squares'''   
            if 2 in self.game_squares[self.game_stage]:
                pass
            else:
                for indexa, i in enumerate(self.game_squares[self.game_stage]):
                    if i != 1:
                        self.game_squares[self.game_stage][indexa] = 2

            for indexa in range(self.game_stage+1, 6):
                for indexb, ia in enumerate(self.game_squares[indexa]):
                    if ia != 3 and ia != 4:
                        self.game_squares[indexa][indexb] = 0

            for indexa in range(self.game_stage):
                for indexb, ia in enumerate(self.game_squares[indexa]):
                    if ia != 3 and ia != 4:
                        self.game_squares[indexa][indexb] = 5

    def game_working_display(self, surface):
        pygame.draw.rect(surface, setting.dark_grey, (320, 280, 560, 350), 0, 10)

        for indexa, ia in enumerate(self.game_squares):
            for indexb, ib in enumerate (ia):
                x_value = (indexa*70) + ((indexa*2)*10) + 20 + 320
                y_value = (indexb*70) + (indexb*10) + 20 + 280
                if ib == 0: # Rest
                    pygame.draw.rect(surface, setting.dirty_white, (x_value, y_value, 70, 70), 0, 5)
                elif ib == 1: # Highlight-Option
                    pygame.draw.rect(surface, setting.selecting_yellow, (x_value, y_value, 70, 70), 0, 5)
                elif ib == 2: # Highlight-Row
                    pygame.draw.rect(surface, setting.yellow_colour, (x_value, y_value, 70, 70), 0, 5)
                elif ib == 3: # Correct-Guess
                    pygame.draw.rect(surface, setting.bright_green, (x_value, y_value, 70, 70), 0, 5)
                elif ib == 4: # Losing-Squares
                    pygame.draw.rect(surface, setting.bright_red, (x_value, y_value, 70, 70), 0, 5)
                elif ib == 5: # Past
                    pygame.draw.rect(surface, setting.oblivious_grey, (x_value, y_value, 70, 70), 0, 5)
                elif ib == 6: # Wrong-Square
                    pygame.draw.rect(surface, setting.red_colour, (x_value, y_value, 70, 70), 0, 5)

    def page_border(self, surface):
        pygame.draw.rect(surface, setting.dirty_white, (45, 85, 1110, 575), 10, 25)

    def game_display(self, surface, dt):
        self.page_display(surface)
        self.betting_control_trigger()
        self.game_logic()
        self.game_working_display(surface)
        self.game_controls(surface)
        self.page_border(surface)


TG = tower_game()