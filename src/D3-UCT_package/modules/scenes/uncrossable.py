import pygame, savefile, setting, animation, math
from scenes import index

import random

pygame.font.init()

multiplyer = (1.0, 1.2, 1.5, 2.0, 3.0, 5.0, 10.0, 25.0, 75.0, 100.0)
chance = (19/24, 4/5, 3/4, 2/3, 3/5, 1/2, 2/5, 1/3, 3/10)
chance = (3/4, 19/25, 7/10, 5/8, 4/7, 9/20, 3/8, 3/10, 1/4)
duck_game_pos = ((110, 340), (220, 340), (330, 340), (440, 340), (550, 340), 
                 (660, 340), (770, 340), (880, 340), (1000, 340), (1110, 340))
ease_values = (1/10, 2/10, 3/10, 4/10, 5/10, 6/10, 7/10, 8/10, 9/10, 10/10)
reverse_ease_values = (10/10, 9/10, 8/10, 7/10, 6/10, 5/10, 4/10, 3/10, 2/10, 1/10)

ease_count = 0
ease_stepping = False
reversed_ease_stepping = False
stepping = False

fall_stepping = False
lose_conditioning = False
cashout_conditioning = False



class uncrossable_game:
    def __init__(self):
        self.game_stage = 0
        self.game_multipler = str(multiplyer[self.game_stage])

        self.outcome_bet = "___"
        self.game_running = False

        self.main_button_text = ""

        self.bet_control_colours = [setting.green_colour, setting.gold, setting.gold, setting.gold, setting.gold, setting.gold]
        self.bet_control = [False, False, False, False, False, False]
        self.confimation_colour = setting.dirty_white

        self.movement_values = (duck_game_pos[self.game_stage-1][0]) + 11/3
        self.fall_values = (duck_game_pos[self.game_stage][1])

        self.bet_indicating_colour = setting.dirty_white

        self.small_screen_outline_colour = [255, 255, 255]
        self.small_screen_outline_count = 0
        self.colour_steps = []

        self.float_pass_tracker = False
        
    def page_display(self, surface):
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

        pygame.draw.rect(surface, setting.soft_black, (250, 110, 700, 150), 0, 20)
        pygame.draw.rect(surface, self.small_screen_outline_colour, (250, 110, 700, 150), 5, 20)

        wallet = index.bet_simplificator(str(savefile.GLOBAL_STATS["money"]))

        text = setting.p1_game_font.render(f"Money: {float(wallet):.2f}", True, setting.dirty_white)
        text_rect = text.get_rect(midleft=(280, 140))
        surface.blit(text, text_rect)

        text = setting.p2_game_font.render(f"Betting:", True, setting.dirty_white)
        text_rect = text.get_rect(center=(600, 140))
        surface.blit(text, text_rect)

        text = setting.p1_game_font.render(f"Confirmation", True, self.confimation_colour)
        text_rect = text.get_rect(midright=(920, 140))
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

        text = setting.p1_game_font.render(f"{self.game_multipler}", True, setting.dirty_white)
        text_rect = text.get_rect(midleft=(618, 205))
        surface.blit(text, text_rect)

        if index.outcome_bet == "___":
            index.outcome_bet = "0.00"

        if index.outcome_bet == "___" or index.outcome_bet[-1].isalpha():
            text = setting.p1_game_font.render(f"{index.outcome_bet}", True, setting.bright_green)
        else:
            text = setting.p1_game_font.render(f"{math.floor(float(index.outcome_bet)*100)/100:.2f}", True, setting.bright_green)
        text_rect = text.get_rect(center=(600, 230))
        surface.blit(text, text_rect)
        

        multiplyer_txt = ["1.0x", "1.2x", "1.5x", "2.0x", "3.0x", "5.0x", "10.0x", "25.0x", "75.0x", "250.0x"]
        multiplyer_pos = [105, 215, 325, 435, 545, 655, 765, 875, 985, 1095]
        multiplyer_colour = [(64, 64, 64), (56, 56, 56,), (48, 48, 48), (255, 255, 255), (255, 255, 255), 
                            (255, 255, 255), (255, 255, 255), (255, 255, 255), (255, 255, 255), (255, 255, 255)]

        for i, _ in enumerate(multiplyer_txt):
            text = setting.p1_game_font.render(multiplyer_txt[i], True, multiplyer_colour[i])
            text_rect = text.get_rect(center=(multiplyer_pos[i], 450))
            surface.blit(text, text_rect)

    def page_display_ocean(self, surface):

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
        pygame.draw.rect(ocean_surface, setting.abyss, (1040, 360, 110, 300), 0, 0, 0, 0, 0, 25)

        surface.blit(ocean_surface, (0, 0))

    def game_controls(self, surface):
        pygame.draw.rect(surface, self.bet_control_colours[0], (970, 112, 158, 74), 0, 0, 10, 10, 0, 0)
        pygame.draw.rect(surface, setting.dirty_white, (970, 112, 158, 74), 2, 0, 10, 10, 0, 0)

        if (lose_conditioning and animation.GA.current_animation == animation.GA.falling_frames and not fall_stepping) or cashout_conditioning:
            text = setting.p2_game_font.render("AGAIN", True, setting.dirty_white)
        elif index.bet_confirmation:
            text = setting.p2_game_font.render("CONFIRM", True, setting.dirty_white)
        elif not self.game_running and index.betting:
            text = setting.p2_game_font.render("BET", True, setting.dirty_white)
        else:
            text = setting.p2_game_font.render("FLOAT", True, setting.dirty_white)
        text_rect = text.get_rect(center=(1049, 149))
        surface.blit(text, text_rect)

        pygame.draw.rect(surface, self.bet_control_colours[1], (970, 184, 158, 74), 0, 0, 0, 0, 10, 10)
        pygame.draw.rect(surface, setting.dirty_white, (970, 184, 158, 74), 2, 0, 0, 0, 10, 10)
        text = setting.p2_game_font.render("CASHOUT", True, setting.dirty_white)
        text_rect = text.get_rect(center=(1049, 221))
        surface.blit(text, text_rect)

        pygame.draw.rect(surface, self.bet_control_colours[2], (70, 112, 79, 74), 0, 0, 10, 0, 0, 0)
        pygame.draw.rect(surface, self.bet_control_colours[3], (70, 184, 79, 74), 0, 0, 0, 0, 10, 0)
        pygame.draw.rect(surface, self.bet_control_colours[4], (147, 112, 79, 74), 0, 0, 0, 10, 0, 0)
        pygame.draw.rect(surface, self.bet_control_colours[5], (147, 184, 79, 74), 0, 0, 0, 0, 0, 10)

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

    def page_border(self, surface):
        pygame.draw.rect(surface, setting.dirty_white, (45, 85, 1110, 575), 10, 25)

    def betting_control_trigger(self):
        mousePos_x, mousePos_y = pygame.mouse.get_pos()
        if self.game_running:
            if stepping:
                if self.bet_control_colours[0] == setting.bright_orange: pass
                else:
                    self.bet_control_colours[0] = setting.bright_orange
                    self.bet_control[0] = False
                if self.bet_control_colours[1] == setting.bright_orange: pass
                else:
                    self.bet_control_colours[1] = setting.bright_orange
                    self.bet_control[1] = False

            elif fall_stepping:
                if self.bet_control_colours[0] == setting.red_colour: pass
                else:
                    self.bet_control_colours[0] = setting.red_colour
                    self.bet_control[0] = False
                if self.bet_control_colours[1] == setting.red_colour: pass
                else:
                    self.bet_control_colours[1] = setting.red_colour
                    self.bet_control[1] = False
            elif lose_conditioning or cashout_conditioning:
                if 970 < mousePos_x < 1128 and 112 < mousePos_y < 185:
                    if self.bet_control_colours[0] == setting.bright_green: pass
                    else:
                        self.bet_control_colours[0] = setting.bright_green
                        self.bet_control[0] = True
                else:
                    if self.bet_control_colours[0] == setting.green_colour: pass
                    else:
                        self.bet_control_colours[0] = setting.green_colour
                        self.bet_control[0] = False

                if self.bet_control_colours[1] == setting.red_colour: pass
                else:
                    self.bet_control_colours[1] = setting.red_colour
                    self.bet_control[1] = False
            else:
                if 970 < mousePos_x < 1128 and 112 < mousePos_y < 185:
                    if self.bet_control_colours[0] == setting.bright_green: pass
                    else:
                        self.bet_control_colours[0] = setting.bright_green
                        self.bet_control[0] = True
                else:
                    if self.bet_control_colours[0] == setting.green_colour: pass
                    else:
                        self.bet_control_colours[0] = setting.green_colour
                        self.bet_control[0] = False
                        
                if 970 < mousePos_x < 1128 and 185 < mousePos_y < 258:
                    if self.bet_control_colours[1] == setting.highlight_yellow: pass
                    else:
                        self.bet_control_colours[1] = setting.highlight_yellow
                        self.bet_control[1] = True
                else:
                    if self.bet_control_colours[1] == setting.gold: pass
                    else:
                        self.bet_control_colours[1] = setting.gold
                        self.bet_control[1] = False
        else:
            if index.bet_overflow:
                if self.bet_control_colours[0] == setting.red_colour: pass
                else:
                    self.bet_control_colours[0] = setting.red_colour
                    self.bet_control[0] = False
            if 970 < mousePos_x < 1128 and 112 < mousePos_y < 185:
                if self.bet_control_colours[0] != setting.bright_green:
                    self.bet_control[0] = True
                    self.bet_control_colours[0] = setting.bright_green
            else:
                if self.bet_control_colours[0] == setting.green_colour: pass
                else:
                    self.bet_control_colours[0] = setting.green_colour
                    self.bet_control[0] = False

            if self.bet_control_colours[1] == setting.red_colour: pass
            else:
                self.bet_control_colours[1] = setting.red_colour
                self.bet_control[1] = False

        if not index.betting:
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

            if self.bet_control_colours[5] == setting.red_colour: pass
            else:
                self.bet_control_colours[5] = setting.red_colour
                self.bet_control[5] = False
            
            self.bet_control_colours[3] = setting.red_colour
            self.bet_control_colours[4] = setting.red_colour
            self.bet_control_colours[5] = setting.red_colour
            return

        if 70 < mousePos_x < 148 and 112 < mousePos_y < 185:
            if self.bet_control_colours[2] == setting.yellow_colour: pass
            else:
                self.bet_control_colours[2] = setting.yellow_colour
                self.bet_control[2] = True
        else:
            if self.bet_control_colours[2] == setting.gold: pass
            else:
                self.bet_control_colours[2] = setting.gold
                self.bet_control[2] = False

        if 70 < mousePos_x < 148 and 185 < mousePos_y < 258:
            if self.bet_control_colours[3] == setting.yellow_colour: pass
            else:
                self.bet_control_colours[3] = setting.yellow_colour
                self.bet_control[3] = True
        else:
            if self.bet_control_colours[3] == setting.gold: pass
            else:
                self.bet_control_colours[3] = setting.gold
                self.bet_control[3] = False

        if 148 < mousePos_x < 226 and 112 < mousePos_y < 185:
            if self.bet_control_colours[4] == setting.yellow_colour: pass
            else:
                self.bet_control_colours[4] = setting.yellow_colour
                self.bet_control[4] = True
        else:
            if self.bet_control_colours[4] == setting.gold: pass
            else:
                self.bet_control_colours[4] = setting.gold
                self.bet_control[4] = False

        if 148 < mousePos_x < 226 and 185 < mousePos_y < 258:
            if self.bet_control_colours[5] == setting.yellow_colour: pass
            else:
                self.bet_control_colours[5] = setting.yellow_colour
                self.bet_control[5] = True
        else:
            if self.bet_control_colours[5] == setting.gold: pass
            else:
                self.bet_control_colours[5] = setting.gold
                self.bet_control[5] = False

    def game_float_chance(self):
        roll = random.random()
        if roll < chance[self.game_stage]:
            return "win"
        else:
            return "lose"

    def bet_first_pass(self):
        if not index.bet_overflow:
            index.betting = False
            index.bet_confirmation = True
            index.simplified_bet = index.bet_simplificator(index.original_bet)
            self.confimation_colour = setting.gold
            if index.original_bet == "":
                index.original_bet == "0"
                index.outcome_bet == "0"
            else:
                index.outcome_bet = str(multiplyer[self.game_stage] * float(index.original_bet))
            if "." in index.outcome_bet:
                reg_value, decimal_value = str(index.outcome_bet).split(".")
                if len(decimal_value) != 2:
                    adding_decimal_point = len(decimal_value) - 2
                    if adding_decimal_point > 0:
                        decimal_value = decimal_value[:2]
                    elif adding_decimal_point < 0:
                        for i in range(abs(adding_decimal_point)):
                            decimal_value += "0"
                    index.outcome_bet = reg_value + "." + decimal_value
            else:
                index.outcome_bet += ".00"
            index.outcome_bet = index.bet_simplificator(index.outcome_bet)

    def game_reset_var_assignment(self):
        global ease_count, fall_stepping, lose_conditioning, cashout_conditioning
        self.game_stage = 0
        
        index.original_bet_modified = 0.0
        index.simplified_bet = "___"
        index.betting = True
        index.bet_confirmation = False
        index.outcome_bet = "___"

        ease_count = 0
        fall_stepping = False
        lose_conditioning = False
        cashout_conditioning = False
        self.game_running = False

        animation.GA.current_animation = animation.GA.float_frames
        animation.GA.duck_index = 0

        self.confimation_colour = setting.dirty_white

        self.bet_overflow_checker()

    def button_action_logic(self):
        global ease_stepping, fall_stepping, ease_count, reversed_ease_stepping, lose_conditioning, stepping, cashout_conditioning
        for i, value in enumerate(self.bet_control):
            if value:
                if i == 0 or i == 1:
                    if i == 0:
                        self.action_button_key_code()
                    elif i == 1:
                        if self.game_running and not stepping and not lose_conditioning and not cashout_conditioning:
                            savefile.GLOBAL_STATS["money"] += float(math.floor((float(index.original_bet) * multiplyer[self.game_stage])*100)/100)
                            cashout_conditioning = True
                            savefile.save_game()
                            
                elif (i == 2 or i == 3 or i == 4 or i == 5) and index.betting:
                    if i == 2:
                        index.original_bet = str(f"{math.floor(savefile.GLOBAL_STATS['money']*100)/100:.2f}")
                    elif i == 3:
                        index.original_bet = str(f"{math.floor((savefile.GLOBAL_STATS['money']/4)*100)/100:.2f}")
                    elif i == 4:
                        index.original_bet = str(f"{math.floor((savefile.GLOBAL_STATS['money']/10)*100)/100:.2f}")
                    elif i == 5:
                        index.original_bet = str(f"{math.floor((savefile.GLOBAL_STATS['money']/50)*100)/100:.2f}")
                    index.betting = False
                    index.bet_confirmation = True
                    index.simplified_bet = index.bet_simplificator(index.original_bet)
                    self.confimation_colour = setting.gold
                    index.outcome_bet = str(multiplyer[self.game_stage] * float(index.original_bet))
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

    def game_float_action(self):
        global ease_stepping, fall_stepping, ease_count, reversed_ease_stepping, lose_conditioning, stepping
        outcome = self.game_float_chance()
        self.small_screen_outline_count = 0
        self.float_pass_tracker = False
        if outcome == "win":
            self.game_stage += 1
            stepping = True
            ease_stepping = True
            reversed_ease_stepping = False
            self.movement_values = (duck_game_pos[self.game_stage-1][0])
            ease_count = 0
        else:
            self.game_stage += 1
            stepping = True
            ease_stepping = True
            reversed_ease_stepping = False
            self.movement_values = (duck_game_pos[self.game_stage-1][0])
            ease_count = 0

            fall_stepping = True
            self.fall_values = (duck_game_pos[self.game_stage][1])
            lose_conditioning = True

    def action_button_key_code(self):
        if index.betting:
            self.bet_first_pass()

        elif index.bet_confirmation and not index.bet_overflow:
            self.confimation_colour = setting.bright_green
            self.game_running = True
            index.bet_confirmation = False

            if index.original_bet == "":
                index.original_bet = "0"
            savefile.GLOBAL_STATS["money"] -= float(index.original_bet)
            savefile.save_game()

        elif (lose_conditioning and not fall_stepping and not stepping) or cashout_conditioning:
            self.game_reset_var_assignment()

        elif self.game_running and not stepping and not lose_conditioning and not cashout_conditioning:
            self.game_float_action()

    def backspace_code(self):
        if index.betting:
            index.original_bet = index.original_bet[:-1]
            self.bet_overflow_checker()

        elif index.bet_confirmation:
            index.bet_confirmation = False
            index.betting = True
            index.simplified_bet = "___"
            index.outcome_bet = "___"
            self.confimation_colour = setting.white
            self.game_running = False

    def game_display(self, surface, dt):
        global ease_stepping, fall_stepping, ease_count, reversed_ease_stepping, lose_conditioning, stepping

        self.page_display(surface)
        if stepping:
            animation.GA.animation_render(surface, dt, (self.movement_values, 340), animation.GA.current_animation)
            animation.GA.uncrossable_step_animation()

        elif fall_stepping:
            if animation.GA.current_animation != animation.GA.falling_frames:
                animation.GA.current_animation = animation.GA.falling_frames

            animation.GA.animation_render(surface, dt, (duck_game_pos[self.game_stage][0], self.fall_values), animation.GA.current_animation)

            if ease_stepping:
                self.fall_values += (11/6*ease_values[ease_count])
                ease_count += 1

            else:
                self.fall_values += 11/6

            if self.fall_values >= 550:
                fall_stepping = False

            if ease_count == 10 and ease_stepping:
                ease_stepping = False

        elif lose_conditioning:
            animation.GA.animation_render(surface, dt, (duck_game_pos[self.game_stage][0], self.fall_values), animation.GA.current_animation)
            
        else:
            animation.GA.animation_render(surface, dt, duck_game_pos[self.game_stage], animation.GA.current_animation)

        if self.small_screen_outline_count != 60:
            if cashout_conditioning:
                self.small_screen_outline_change(setting.bright_green)
            elif lose_conditioning and fall_stepping and not stepping:
                self.small_screen_outline_change(setting.bright_red)
            elif stepping and not lose_conditioning:
                self.float_pass_tracker = True
            if self.float_pass_tracker and not stepping and not lose_conditioning:
                self.small_screen_outline_change(setting.highlight_yellow)

        self.page_display_ocean(surface)
        self.page_border(surface)
        self.betting_control_trigger()
        self.game_controls(surface)


    def bet_overflow_checker(self):
        if len(index.original_bet) >= 1:
            pass
        else:
            index.original_bet = "0"
        if index.original_bet[-1] == ".":
            temp_compare_value = index.original_bet + "0"
        else:
            temp_compare_value = index.original_bet
        compare_value = float(temp_compare_value)
        if compare_value <= savefile.GLOBAL_STATS["money"]:
            if self.bet_indicating_colour == setting.dirty_white: pass
            else:
                index.bet_overflow = False
                self.bet_indicating_colour = setting.dirty_white
        else:
            if self.bet_indicating_colour == setting.bright_red: pass
            else:
                index.bet_overflow = True
                self.bet_indicating_colour = setting.bright_red

    def small_screen_outline_change(self, colour):
        if self.small_screen_outline_count == 0:
            colour_compare = colour
            self.colour_steps = []
            for i in range(3):
                colour_step_value = (self.small_screen_outline_colour[i] - colour_compare[i])/5
                self.colour_steps.append(colour_step_value)
            if len(self.colour_steps) == 4:
                self.colour_steps = self.colour_steps[:3]

        elif self.small_screen_outline_count == 15:
            self.colour_steps = []
            for i in range(3):
                colour_step_value = (self.small_screen_outline_colour[i] - 255)/45
                self.colour_steps.append(colour_step_value)
            if len(self.colour_steps) == 4:
                self.colour_steps = self.colour_steps[:3]

        if self.small_screen_outline_count < 5 or 15 < self.small_screen_outline_count <= 60:
            for index, _ in enumerate(self.small_screen_outline_colour):
                self.small_screen_outline_colour[index] -= self.colour_steps[index]
                if self.small_screen_outline_colour[index] > 255:
                    self.small_screen_outline_colour[index] = 255
        
        self.small_screen_outline_count += 1
        


UG = uncrossable_game()
            