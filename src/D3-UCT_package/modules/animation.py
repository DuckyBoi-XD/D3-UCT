import pygame
from scenes import uncrossable, index
from PIL import Image
from pathlib import Path

class game_animation:
    def __init__(self):
        self.duck_FPS = 12
        self.duck_frames_ms = 1000 / self.duck_FPS
        self.duck_timer = 0.0
        self.duck_index = 0

        self.finished = False
        self.loop = True

        self.current_animation = []

    def animation_render(self, surface, dt_ms, pos, angle=0.0):
        self.duck_timer += dt_ms
        while self.duck_timer >= self.duck_frames_ms:
            self.duck_timer -= self.duck_frames_ms

            if self.duck_index < len(self.current_animation) - 1:
                self.duck_index += 1
            elif self.loop:
                self.duck_index = 0
            else:
                if self.current_animation == self.lose_frames:
                    self.current_animation = self.falling_frames
                    self.loop = True
                break

        frame = self.current_animation[self.duck_index]
        if angle:
            frame = pygame.transform.rotozoom(frame, -angle, 1.0)

        rect = frame.get_rect(center=(pos))
        surface.blit(frame, rect)

    def uncrossable_animation(self):
        self.float_frames, self.falling_frames, self.lose_frames = [], [], []

        with Image.open(Path(__file__).resolve().parent / "assets"/ "animation" / "uncrossable" / "float.gif") as duck_image:
            for i in range(getattr(duck_image, "n_frames", 1)):
                duck_image.seek(i)
                frame = duck_image.convert("RGBA")
                self.float_frames.append(pygame.image.frombytes(frame.tobytes(), frame.size, "RGBA"))

        with Image.open(Path(__file__).resolve().parent / "assets"/ "animation" / "uncrossable" / "falling.gif") as duck_image:
            for i in range(getattr(duck_image, "n_frames", 1)):
                duck_image.seek(i)
                frame = duck_image.convert("RGBA")
                self.falling_frames.append(pygame.image.frombytes(frame.tobytes(), frame.size, "RGBA"))

        with Image.open(Path(__file__).resolve().parent / "assets"/ "animation" / "uncrossable" / "lose.gif") as duck_image:
            for i in range(getattr(duck_image, "n_frames", 1)):
                duck_image.seek(i)
                frame = duck_image.convert("RGBA")
                self.lose_frames.append(pygame.image.frombytes(frame.tobytes(), frame.size, "RGBA"))

        self.float_frames = [pygame.transform.scale(f, (f.get_width() * 2.5, f.get_height() * 2.5)) for f in self.float_frames]
        self.falling_frames = [pygame.transform.scale(f, (f.get_width() * 2.5, f.get_height() * 2.5)) for f in self.falling_frames]
        self.lose_frames = [pygame.transform.scale(f, (f.get_width() * 2.5, f.get_height() * 2.5)) for f in self.lose_frames]

        self.current_animation = self.float_frames

    def uncrossable_step_animation(self):
        if uncrossable.ease_stepping:
            uncrossable.UG.movement_values += (11/4.5*uncrossable.ease_values[uncrossable.ease_count])
            uncrossable.ease_count += 1

        elif uncrossable.UG.movement_values >= (uncrossable.duck_game_pos[uncrossable.UG.game_stage][0]-(121/9)) and not uncrossable.reversed_ease_stepping:
            uncrossable.reversed_ease_stepping = True
            uncrossable.ease_count = 0

        elif uncrossable.reversed_ease_stepping:
            uncrossable.UG.movement_values += (11/4.5*uncrossable.reverse_ease_values[uncrossable.ease_count])
            uncrossable.ease_count += 1

        else:
            uncrossable.UG.movement_values += 11/4.5
            
        if uncrossable.UG.movement_values >= uncrossable.duck_game_pos[uncrossable.UG.game_stage][0]:
            uncrossable.stepping = False
            uncrossable.ease_stepping = True
            uncrossable.ease_count = 0

            if not uncrossable.UG.lose_conditioning:
                if index.original_bet == "" or index.original_bet == "___":
                    index.outcome_bet = "0.00"
                else:
                    index.outcome_bet = str(uncrossable.multiplyer[uncrossable.UG.game_stage] * float(index.original_bet))
                    index.outcome_bet = index.bet_simplificator(index.outcome_bet)
                    uncrossable.UG.game_multipler = str(uncrossable.multiplyer[uncrossable.UG.game_stage])

        elif uncrossable.ease_count == 10 and uncrossable.ease_stepping:
            uncrossable.ease_stepping = False

        elif uncrossable.ease_count == 10 and uncrossable.reversed_ease_stepping:
            uncrossable.reversed_ease_stepping = False
            uncrossable.ease_count = 0

    def crash_animation(self):
        self.fly_frames, self.expload_frames = [], []

        with Image.open(Path(__file__).resolve().parent / "assets"/ "animation" / "crash" / "fly.gif") as duck_image:
            for i in range(getattr(duck_image, "n_frames", 1)):
                duck_image.seek(i)
                frame = duck_image.convert("RGBA")
                self.fly_frames.append(pygame.image.frombytes(frame.tobytes(), frame.size, "RGBA"))

        with Image.open(Path(__file__).resolve().parent / "assets"/ "animation" / "crash" / "expload.gif") as duck_image:
            for i in range(getattr(duck_image, "n_frames", 1)):
                duck_image.seek(i)
                frame = duck_image.convert("RGBA")
                self.expload_frames.append(pygame.image.frombytes(frame.tobytes(), frame.size, "RGBA"))

        self.fly_frames = [pygame.transform.scale(f, (f.get_width() * 2.5, f.get_height() * 2.5)) for f in self.fly_frames]
        self.expload_frames = [pygame.transform.scale(f, (f.get_width() * 2.5, f.get_height() * 2.5)) for f in self.expload_frames]

        self.current_animation = self.fly_frames

    def tower_animation(self):
        pass

GA = game_animation()