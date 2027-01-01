import pygame, savefile, setting, animation, math, random
from scenes import index

import random

pygame.font.init()

chance = (47/49, 43/46, 45/49, 19/21, 17/19, 23/26, 7/8, 33/38, 37/43, 35/41,
    39/46, 37/44, 41/49, 39/47, 33/40, 41/50, 35/43, 17/21, 33/41, 4/5,
    39/49, 19/24, 26/33, 29/37, 39/50, 38/49, 17/22, 10/13, 36/47,)

class crash_game:
    def __init__(self):
        self.small_screen_outline_colour = [255, 255, 255]
        self.confimation_colour = setting.dirty_white
        self.bet_indicating_colour = setting.dirty_white

        self.game_frame_time = 0
        self.game_time = self.game_frame_time/60

        self.game_multipler = math.floor(math.exp(math.log(200) * (self.game_time/30) ** 1.5)*100)/100
        self.game_multipler_cashout = 0
        self.game_outcome_bet = 0
        self.lose_conditioning = False
        self.cashout_conditioning = False

        self.bet_control_colours = [setting.green_colour, setting.gold, setting.gold, setting.gold, setting.gold]
        self.bet_control = [False, False, False, False, False]

        self.rocket_point = ()
        self.rocket_angle = 90
        self.trace_list = [[250, 600]]
        self.plus_trace_list = [[251, 599]]
        self.minus_trace_list = [[249, 601]]

        self.losing_time = 0
        self.lose_warning = False

        self.rocket_countdown = 4
        self.cooldown_end_game_start = False

        self.game_continue = False
        self.multiplier_colour = setting.dirty_white

        self.small_screen_outline_count = 60

    def page_display(self, surface):
        rect_surface = pygame.Surface((1200, 700), pygame.SRCALPHA)
        rect_surface.set_alpha(75)
        pygame.draw.rect(rect_surface, (0, 0, 0), (10, 10, 1180, 680))
        surface.blit(rect_surface, (0, 0))

        pygame.draw.rect(surface, setting.space_black, (45, 85, 1110, 575), 0, 20)

        pygame.draw.rect(surface, setting.soft_black, (250, 110, 700, 150), 0, 20)
        pygame.draw.rect(surface, self.small_screen_outline_colour, (250, 110, 700, 150), 5, 20)

        wallet = index.bet_simplificator(str(savefile.GLOBAL_STATS["money"]))

        text = setting.p1_game_font.render(f"Money: ${wallet}", True, setting.dirty_white)
        text_rect = text.get_rect(midleft=(280, 140))
        surface.blit(text, text_rect)

        text = setting.p2_game_font.render(f"Betting:", True, setting.dirty_white)
        text_rect = text.get_rect(center=(600, 140))
        surface.blit(text, text_rect)

        if self.cashout_conditioning:
            text = setting.p1_game_font.render(f"Multiplier: {self.game_multipler_cashout}x", True, setting.dirty_white)
            text_rect = text.get_rect(midright=(920, 140))
            surface.blit(text, text_rect)

            text = setting.p1_game_font.render(f"Outcome: ${self.game_outcome_bet}", True, setting.dirty_white)
            text_rect = text.get_rect(midright=(920, 170))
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

        text = setting.p1_game_font.render(f"{self.game_multipler:.2f}", True, self.multiplier_colour)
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

            elif self.rocket_countdown > 1:
                if self.bet_control_colours[0] == setting.bright_orange: pass
                else:
                    self.bet_control_colours[0] = setting.bright_orange
                    self.bet_control[0] = False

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
        else:
            if index.bet_overflow or self.game_continue:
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
                    if i == 0:
                        if index.betting:
                            self.bet_pass()
                        elif index.game_running and not self.lose_conditioning and not self.cashout_conditioning:
                            savefile.GLOBAL_STATS["money"] += float(math.floor((float(index.original_bet) * self.game_multipler)*100)/100)
                            self.cashout_conditioning = True
                            self.glow_active = True
                            self.small_screen_outline_count = 0
                            index.game_running = False

                            self.game_continue = True
                            self.multiplier_colour = setting.highlight_yellow

                            self.game_multipler_cashout = self.game_multipler
                            self.game_outcome_bet = index.bet_simplificator(index.outcome_bet)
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

    def bet_pass(self):
        if not index.bet_overflow:
            self.game_reset_var_assignment()

            index.betting = False
            index.game_running = True
            index.simplified_bet = index.bet_simplificator(index.original_bet)
            
            if index.original_bet == "":
                index.original_bet = "0"
                index.outcome_bet = "0"
            else:
                index.outcome_bet = str(self.game_multipler * float(index.original_bet))
            savefile.GLOBAL_STATS["money"] -= float(index.original_bet)
            savefile.CRASH_STATS["money spent"] += float(index.original_bet)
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

        animation.GA.current_animation = animation.GA.fly_frames
        animation.GA.duck_index = 0

        self.rocket_point = ()
        self.rocket_angle = 90
        self.trace_list = [[250, 600]]
        self.plus_trace_list = [[251, 599]]
        self.minus_trace_list = [[249, 601]]
        self.game_time = 0
        self.game_frame_time = 0
        self.game_multipler = 1.00
        animation.GA.current_animation = animation.GA.fly_frames
        animation.GA.loop = True

        self.lose_warning = False
        self.rocket_countdown = 4
        self.cooldown_end_game_start = False
        self.multiplier_colour = setting.dirty_white

        self.small_screen_outline_colour = [255, 255, 255]
        self.small_screen_outline_count = 60
        self.glow_active = False
        self.colour_steps = []

        index.bet_overflow_checker()

    def page_border(self, surface):
        pygame.draw.rect(surface, setting.dirty_white, (45, 85, 1110, 575), 10, 25)

    def game_rocket_roll_step(self):
        roll = random.random()
        if self.game_time >= 1:
            if roll < chance[int(self.game_time//1)]:
                pass
            else:
                decimal_place_value = float(f"{random.random():.2f}")
                self.lose_warning = True
                self.losing_time = self.game_time//1 + decimal_place_value


    def game_logic(self):
        self.game_time = self.game_frame_time/60
        self.game_multipler = math.floor(math.exp(math.log(200) * (self.game_time/30) ** 1.5)*100)/100

        if self.game_multipler >= 200:
            self.game_multipler = 200.00
            savefile.GLOBAL_STATS["money"] += float(math.floor((float(index.original_bet) * self.game_multipler)*100)/100)
            self.cashout_conditioning = True
            self.float_pass_tracker = False
            self.glow_active = True
            self.small_screen_outline_count = 0
            index.game_running = False

            savefile.CRASH_STATS["wins"] += 1
            savefile.CRASH_STATS["rounds"] += 1
            savefile.CRASH_STATS["money won"] += float(index.original_bet)
            savefile.CRASH_STATS["money profit"] += float(index.original_bet)

            savefile.GLOBAL_STATS["wins"] += 1
            if savefile.GLOBAL_STATS["money peak"] < savefile.GLOBAL_STATS["money"]:
                savefile.GLOBAL_STATS["money peak"] = savefile.GLOBAL_STATS["money"]
            savefile.GLOBAL_STATS["money peak"] += 1
            savefile.save_game()

        x_value = 250 + (self.game_time/12.5) * 650
        
        if self.game_time > 12.5:
            x_value = 900
            y_value = 300
            for index_var, i in enumerate(self.trace_list):
                x_multi = 0.0005
                y_multi = 0.004
                self.plus_trace_list[index_var][0] -= ((i[0]-250)*x_multi)
                self.plus_trace_list[index_var][1] += ((600-i[1])*y_multi)

                self.trace_list[index_var][0] -= ((i[0]-250)*x_multi)
                self.trace_list[index_var][1] += ((600-i[1])*y_multi)

                self.minus_trace_list[index_var][0] -= ((i[0]-250)*x_multi)
                self.minus_trace_list[index_var][1] += ((600-i[1])*y_multi)
        else:
            y_value = 600 - ((math.exp(0.5 * self.game_time) - 1)/ (math.exp(0.5 * 12.5) - 1)) * 300

        if self.game_frame_time % 1 == 0:
            self.plus_trace_list.append([x_value+1, y_value-1])
            self.trace_list.append([x_value, y_value])
            self.minus_trace_list.append([x_value-1, y_value+1])

        self.rocket_point = x_value, y_value
        dx = self.trace_list[-1][0] - self.trace_list[-2][0]
        dy = self.trace_list[-2][1] - self.trace_list[-1][1]
        self.rocket_angle = math.degrees(math.atan2(dx, dy)) -3

        index.outcome_bet = str(self.game_multipler * float(index.original_bet))
        self.game_frame_time += 1

        if self.game_time >= self.losing_time and self.lose_warning == True:
            animation.GA.current_animation = animation.GA.expload_frames
            animation.GA.duck_index = 0
            animation.GA.loop = False
            index.game_running = False
            index.betting = True

            self.game_continue = False

            if not self.cashout_conditioning:
                self.lose_conditioning = True
                self.multiplier_colour = setting.bright_red 
                self.small_screen_outline_count = 0
                savefile.GLOBAL_STATS["loses"] += 1
                savefile.CRASH_STATS["loses"] += 1
                savefile.CRASH_STATS["rounds"] += 1
                savefile.UNCROSSABLE_STATS["money profit"] -= float(index.original_bet)
            else:
                self.lose_conditioning = True
                self.multiplier_colour = setting.highlight_yellow
                self.small_screen_outline_count = 0
                self.colour_steps = []

            savefile.save_game()


    def rocket_countdown_logic(self, surface):
        countdown_surface = pygame.Surface((1200, 700), pygame.SRCALPHA)
        text = setting.p3_game_font.render(f"{int(self.rocket_countdown//1)}", True, setting.dirty_white)
        text_rect = text.get_rect(center=(600, 340))
        countdown_surface.blit(text, text_rect)

        if self.rocket_countdown%1 == 0:
            scale_width = 1200 * 2
            scale_height = 700 * 2
        else:
            scale_width = 1200 * (1+(self.rocket_countdown%1))
            scale_height = 700 * (1+(self.rocket_countdown%1))

        countdown_surface = pygame.transform.smoothscale(countdown_surface, (scale_width, scale_height))
        surface_center = countdown_surface.get_rect(center=(600, 350))
        surface.blit(countdown_surface, surface_center)

        self.rocket_countdown -= 1/60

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
                colour_step_value = (self.small_screen_outline_colour[i] - 255)/44
                self.colour_steps.append(colour_step_value)
            if len(self.colour_steps) == 4:
                self.colour_steps = self.colour_steps[:3]

        if self.small_screen_outline_count < 5 or 15 < self.small_screen_outline_count <= 60:
            for index_var, _ in enumerate(self.small_screen_outline_colour):
                self.small_screen_outline_colour[index_var] -= self.colour_steps[index_var]
                if self.small_screen_outline_colour[index_var] > 255:
                    self.small_screen_outline_colour[index_var] = 255
        
        self.small_screen_outline_count += 1

    def game_display(self, surface, dt):
        if self.small_screen_outline_count != 60:
            if self.cashout_conditioning and self.lose_conditioning:
                self.small_screen_outline_change(setting.highlight_yellow)
            elif self.lose_conditioning:
                self.small_screen_outline_change(setting.bright_red)
            elif self.cashout_conditioning:
                self.small_screen_outline_change(setting.bright_green)
            elif self.glow_active:
                self.small_screen_outline_change(setting.highlight_yellow)
            else:
                self.small_screen_outline_change((255, 255, 255))
        else:
            self.glow_active = False

        self.page_display(surface)
        self.betting_control_trigger()
        self.game_controls(surface)
        if index.game_running or self.game_continue:
            if self.rocket_countdown > 1 :
                self.rocket_countdown_logic(surface)
            else:
                if self.game_time%1 == 0:
                    self.game_rocket_roll_step()
                self.game_logic()
        if (self.lose_conditioning or self.cashout_conditioning or index.game_running or self.game_continue) and not self.rocket_countdown > 1:
            if not self.cooldown_end_game_start:
                self.cooldown_end_game_start = True
            else:
                pygame.draw.aalines(surface, setting.white, False, self.plus_trace_list, 5)
                pygame.draw.aalines(surface, setting.white, False, self.trace_list, 5)
                pygame.draw.aalines(surface, setting.white, False, self.minus_trace_list, 5)
                animation.GA.animation_render(surface, dt, self.rocket_point, self.rocket_angle)

        self.page_border(surface)


CG = crash_game()