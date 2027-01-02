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

        self.gamemode_animations = [animation.GA.uncrossable_animation(), animation.GA.crash_animation(), animation.GA.tower_animation()]
        animation.GA.uncrossable_animation()
        animation.GA.crash_animation()
        animation.GA.tower_animation()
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
        GV.gamemode = "index"

    def event_handler(self):
        for event in pygame.event.get(): 
            index.game_option_buttons_hover(GV.gamemode)
            if event.type == pygame.QUIT:
                GV._running = False

            elif event.type == pygame.KEYDOWN:
                if event.key == K_SPACE:
                    print(pygame.mouse.get_pos())

                elif event.key == K_ESCAPE:
                    GV.gamemode = "index"
                    index.betting = False

                elif event.key == K_RETURN:
                    if GV.gamemode == "uncrossable":
                        uncrossable.UG.action_button_key_code()
                    elif GV.gamemode == "crash":
                        crash.CG.bet_pass()

                elif event.key == K_BACKSPACE:
                    if index.betting:
                        index.original_bet = index.original_bet[:-1]
                        if GV.gamemode == "uncrossable":
                            index.bet_overflow_checker()
                        elif GV.gamemode == "crash":
                            index.bet_overflow_checker()
                    if index.revolk_bet_leeway:
                        index.revolk_bet()
                            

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
                            if i == "0":
                                if len(index.original_bet) >= 2 and "." not in index.original_bet:
                                    index.original_bet = index.original_bet[1:]
                                elif "." in index.original_bet:
                                    pass
                            else:
                                break

                        if GV.gamemode == "uncrossable":
                            index.bet_overflow_checker()
                        elif GV.gamemode == "crash":
                            index.bet_overflow_checker()

            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    if not index.game_running:
                        for i, value in enumerate(index.game_button_values):
                            if value:
                                GV.gamemode = GV.gamemode_options[i]
                                index.betting = True
                                index.simplified_bet = "___"
                                if GV.gamemode == "uncrossable":
                                    animation.GA.current_animation = animation.GA.float_frames
                                    animation.GA.loop = True
                                elif GV.gamemode == "crash":
                                    animation.GA.current_animation = animation.GA.fly_frames
                                    animation.GA.loop = True
                    if GV.gamemode == "uncrossable":
                        uncrossable.UG.button_action_logic()
                    elif GV.gamemode == "crash":
                        crash.CG.button_action_logic()
                    elif GV.gamemode == "tower":
                        tower.TG.button_action_logic()
                                    
                    
    def on_render(self):
        GV.display.fill(setting.table_colour)
        if GV.gamemode == "index":
            index.index_page_display(GV.display)

        elif GV.gamemode == "uncrossable":
            uncrossable.UG.game_display(GV.display, self.dt)
            index.game_option_buttons(GV.display)

        elif GV.gamemode == "crash":
            crash.CG.game_display(GV.display, self.dt)
            index.game_option_buttons(GV.display)
            
        elif GV.gamemode == "tower":
            tower.TG.game_display(GV.display, self.dt)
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