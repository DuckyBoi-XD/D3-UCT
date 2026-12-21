import pygame, math, platform, random, setting, savefile, animation
from pathlib import Path
from pygame.locals import *
from scenes import uncrossable, index, crash, tower

class game_variable:
    def __init__(self):
        pygame.init()
        self.display = pygame.display.set_mode((setting.displaywidth, setting.displayheight), pygame.HWSURFACE | pygame.DOUBLEBUF)
        self._running = False

        self.gamemode_options = ["uncrossable", "crash", "tower", "index"]
        self.gamemode = "index"

        self.gamemode_animations = [animation.GA.uncrossable_animation, animation.GA.crash_animation, animation.GA.tower_animation]

GV = game_variable()

class game_objects:
    def __init__(self):
        pass
    def on_init(self):
        pass
GO = game_objects()


class pygame_function:
    def __init__(self):
        self.FPS = pygame.time.Clock()
        pygame.display.set_caption("D3 - UCT")
        GV._running = False

    def on_init(self):
        GV._running = True

    def index_page_display(self):
        index.page_display_title(GV.display)
        index.page_display_stats(GV.display)
        index.game_option_buttons(GV.display)

    def event_handler(self):
        for event in pygame.event.get(): 
            index.game_option_buttons_hover()
            if event.type == pygame.QUIT:
                GV._running = False

            elif event.type == pygame.KEYDOWN:
                if event.key == K_SPACE:
                    print(pygame.mouse.get_pos())
                    animation.GA.current_animation = animation.GA.lose_frames
                    animation.GA.duck_index = 0
                    animation.GA.loop = False

                elif event.key == K_ESCAPE:
                    GV.gamemode = "index"

                elif event.key == K_RETURN:
                    if index.betting:
                        index.betting = False
                        index.bet_confirmation = True
                        index.simplified_bet = index.bet_simplificator(index.original_bet)

                        if GV.gamemode == "uncrossable":
                            uncrossable.UG.confimation_colour = setting.gold
                            if index.original_bet == "":
                                index.original_bet == "0"
                                index.outcome_bet == "0"
                            else:
                                index.outcome_bet = str(uncrossable.multiplyer[uncrossable.UG.game_stage] * float(index.original_bet))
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
                    elif index.bet_confirmation:
                        if GV.gamemode == "uncrossable":
                            uncrossable.UG.confimation_colour = setting.bright_green
                            uncrossable.UG.game_running = True
                            index.bet_confirmation = False
                    elif uncrossable.lose_conditioning and not uncrossable.fall_stepping and not uncrossable.stepping:
                        uncrossable.UG.game_stage = 0

                        index.original_bet = ""
                        index.original_bet_modified = 0.0
                        index.simplified_bet = "___"
                        index.betting = True
                        index.bet_confirmation = False
                        index.outcome_bet = "___"

                        uncrossable.ease_count = 0
                        uncrossable.fall_stepping = False
                        uncrossable.lose_conditioning = False
                        uncrossable.UG.game_running = False

                        animation.GA.current_animation = animation.GA.float_frames
                        animation.GA.duck_index = 0
                    elif uncrossable.UG.game_running and not uncrossable.stepping and not uncrossable.lose_conditioning:
                        outcome = uncrossable.UG.game_float_chance()
                        if outcome == "win":
                            uncrossable.UG.game_stage += 1
                            uncrossable.stepping = True
                            uncrossable.ease_stepping = True
                            uncrossable.reversed_ease_stepping = False
                            uncrossable.UG.movement_values = (uncrossable.duck_game_pos[uncrossable.UG.game_stage-1][0])
                            uncrossable.ease_count = 0
                        else:
                            uncrossable.UG.game_stage += 1
                            uncrossable.stepping = True
                            uncrossable.ease_stepping = True
                            uncrossable.reversed_ease_stepping = False
                            uncrossable.UG.movement_values = (uncrossable.duck_game_pos[uncrossable.UG.game_stage-1][0])
                            uncrossable.ease_count = 0

                            uncrossable.fall_stepping = True
                            uncrossable.UG.fall_values = (uncrossable.duck_game_pos[uncrossable.UG.game_stage][1])
                            uncrossable.lose_conditioning = True


                elif event.key == K_BACKSPACE:
                    if index.betting:
                        index.original_bet = index.original_bet[:-1]
                    elif index.bet_confirmation:
                        index.bet_confirmation = False
                        index.betting = True
                        index.simplified_bet = "___"
                        index.outcome_bet = "___"
                        uncrossable.UG.confimation_colour = setting.white
                        uncrossable.UG.game_running = False

            elif event.type == pygame.TEXTINPUT and index.betting:
                for ch in event.text:
                    if ch.isdigit() or ch == ".":
                        if "." in index.original_bet:
                            if ch == ".":
                                break
                            _, ob_last = index.original_bet.split(".")
                            if len(ob_last) == 2:
                                break
                        if len(index.original_bet) == 0 and ch == ".":
                            index.original_bet += "0"
                        index.original_bet += ch
                        for i in index.original_bet:
                            if i == "0" and len(index.original_bet) != 1:
                                if (len(index.original_bet) == 2 or len(index.original_bet) == 3) and "." in index.original_bet:
                                    pass
                                elif len(index.original_bet) == 4 and index.original_bet[-2:] == "00":
                                    index.original_bet = "0.0"
                                else:
                                    index.original_bet = index.original_bet[1:]
                            else:
                                break

            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    for i, value in enumerate(index.game_button_values):
                        if value:
                            GV.gamemode = GV.gamemode_options[i]
                            GV.gamemode_animations[i]()
                            index.betting = True
                            index.simplified_bet = "___"
                    if GV.gamemode == "uncrossable":
                        for i, value in enumerate(uncrossable.UG.bet_control):
                            if value:
                                if i == 0 or i == 1:
                                    if i == 0:
                                        if index.betting:
                                            index.betting = False
                                            index.bet_confirmation = True
                                            index.simplified_bet = index.bet_simplificator(index.original_bet)
                    
                                            uncrossable.UG.confimation_colour = setting.gold
                                            if index.original_bet == "":
                                                index.outcome_bet == "0"
                                            else:
                                                index.outcome_bet = str(uncrossable.multiplyer[uncrossable.UG.game_stage] * float(index.original_bet))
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
                                        elif index.bet_confirmation:
                                            uncrossable.UG.confimation_colour = setting.bright_green
                                            uncrossable.UG.game_running = True
                                            index.bet_confirmation = False
                                        elif uncrossable.lose_conditioning:
                                            uncrossable.UG.game_stage = 0

                                            index.original_bet = ""
                                            index.original_bet_modified = 0.0
                                            index.simplified_bet = "___"
                                            index.betting = True
                                            index.bet_confirmation = False
                                            index.outcome_bet = "___"

                                            uncrossable.ease_count = 0
                                            uncrossable.fall_stepping = False
                                            uncrossable.lose_conditioning = False
                                            uncrossable.UG.game_running = False

                                            animation.GA.current_animation = animation.GA.float_frames
                                            animation.GA.duck_index = 0
                                        elif uncrossable.UG.game_running and not uncrossable.stepping and not uncrossable.lose_conditioning:
                                            outcome = uncrossable.UG.game_float_chance()
                                            if outcome == "win":
                                                uncrossable.UG.game_stage += 1
                                                uncrossable.stepping = True
                                                uncrossable.ease_stepping = True
                                                uncrossable.reversed_ease_stepping = False
                                                uncrossable.UG.movement_values = (uncrossable.duck_game_pos[uncrossable.UG.game_stage-1][0])
                                                uncrossable.ease_count = 0


                                            else:
                                                uncrossable.UG.game_stage += 1
                                                uncrossable.stepping = True
                                                uncrossable.ease_stepping = True
                                                uncrossable.reversed_ease_stepping = False
                                                uncrossable.UG.movement_values = (uncrossable.duck_game_pos[uncrossable.UG.game_stage-1][0])
                                                uncrossable.ease_count = 0

                                                uncrossable.fall_stepping = True
                                                uncrossable.UG.fall_values = (uncrossable.duck_game_pos[uncrossable.UG.game_stage][1])
                                                uncrossable.lose_conditioning = True
                                    elif i == 1:
                                        pass
                                elif (i == 2 or i == 3 or i == 4 or i == 5) and index.betting:
                                    if i == 2:
                                        index.original_bet = str(savefile.GLOBAL_STATS["money"])
                                    elif i == 3:
                                        index.original_bet = str(savefile.GLOBAL_STATS["money"]/4)
                                    elif i == 4:
                                        index.original_bet = str(savefile.GLOBAL_STATS["money"]/10)
                                    elif i == 5:
                                        index.original_bet = str(savefile.GLOBAL_STATS["money"]/50)
                                    index.betting = False
                                    index.bet_confirmation = True
                                    index.simplified_bet = index.bet_simplificator(index.original_bet)
                                    uncrossable.UG.confimation_colour = setting.gold
                                    index.outcome_bet = str(uncrossable.multiplyer[uncrossable.UG.game_stage] * float(index.original_bet))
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
                                    
                    

    def on_render(self):
        GV.display.fill(setting.table_colour)
        if GV.gamemode == "index":
            self.index_page_display()

        elif GV.gamemode == "uncrossable":
            uncrossable.UG.page_display(GV.display)
            if uncrossable.stepping:
                animation.GA.animation_render(GV.display, self.dt, (uncrossable.UG.movement_values, 340), animation.GA.current_animation)
                animation.GA.uncrossable_step_animation()

            elif uncrossable.fall_stepping:
                if animation.GA.current_animation != animation.GA.falling_frames:
                    animation.GA.current_animation = animation.GA.falling_frames

                animation.GA.animation_render(GV.display, self.dt, (uncrossable.duck_game_pos[uncrossable.UG.game_stage][0], uncrossable.UG.fall_values), animation.GA.current_animation)

                if uncrossable.ease_stepping:
                    uncrossable.UG.fall_values += (11/6*uncrossable.ease_values[uncrossable.ease_count])
                    uncrossable.ease_count += 1

                else:
                    uncrossable.UG.fall_values += 11/6

                if uncrossable.UG.fall_values >= 550:
                    uncrossable.fall_stepping = False

                if uncrossable.ease_count == 10 and uncrossable.ease_stepping:
                    uncrossable.ease_stepping = False

            elif uncrossable.lose_conditioning:
                animation.GA.animation_render(GV.display, self.dt, (uncrossable.duck_game_pos[uncrossable.UG.game_stage][0], uncrossable.UG.fall_values), animation.GA.current_animation)
                
            else:
                animation.GA.animation_render(GV.display, self.dt, uncrossable.duck_game_pos[uncrossable.UG.game_stage], animation.GA.current_animation)

            uncrossable.UG.page_display_ocean(GV.display)
            uncrossable.UG.page_border(GV.display)
            uncrossable.UG.betting_control_trigger()
            uncrossable.UG.game_controls(GV.display)
            index.game_option_buttons(GV.display)

        elif GV.gamemode == "crash":
            crash.page_display(GV.display)
            index.game_option_buttons(GV.display)
            
        elif GV.gamemode == "tower":
            tower.page_display(GV.display)
            index.game_option_buttons(GV.display)

        pygame.display.flip()

    def on_cleanup(self):
        pygame.quit()

    def on_execute(self):
        self.on_init()
        while(GV._running):
            self.dt = self.FPS.tick(setting.fps)
            self.event_handler()
            self.on_render()
        self.on_cleanup()

PF = pygame_function()

if __name__ == "__main__":
    PF.on_execute()