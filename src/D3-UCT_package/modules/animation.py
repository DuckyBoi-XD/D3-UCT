import pygame
from scenes import uncrossable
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

        self.animation_list = [self.float_frames, self.falling_frames, self.lose_frames]
        self.current_animation = self.float_frames

    def crash_animation(self):
        pass

    def tower_animation(self):
        pass

    def animation_render(self, surface, dt_ms, pos, animation):
        self.duck_timer += dt_ms
        while self.duck_timer >= self.duck_frames_ms:
            self.duck_timer -= self.duck_frames_ms

            if self.duck_index < len(animation) - 1:
                self.duck_index += 1
            elif self.loop:
                self.duck_index = 0
            else:
                if animation == self.lose_frames:
                    self.current_animation = self.falling_frames
                    self.loop = True
                break

        rect = animation[self.duck_index].get_rect(center=(pos))
        surface.blit(animation[self.duck_index], rect)

GA = game_animation()