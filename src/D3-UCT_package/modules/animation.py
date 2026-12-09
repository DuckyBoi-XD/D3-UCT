import main
from scenes import uncrossable

class game_animation:
    def __init__(self):
        self.duck_FPS = 12
        self.duck_frames_ms = 1000 / self.duck_FPS
        self.duck_timer = 0.0
        self.duck_index = 0

        self.finished = False
        self.loop = True


    def animation_render(self, surface, dt_ms, pos, animation):
        self.duck_timer += dt_ms
        while self.duck_timer >= self.duck_frames_ms:
            self.duck_timer -= self.duck_frames_ms

            if self.duck_index < len(animation) - 1:
                self.duck_index += 1
            elif self.loop:
                self.duck_index = 0
            else:
                if animation == uncrossable.DA.lose_frames:
                    uncrossable.DA.current_animation = uncrossable.DA.falling_frames
                    self.loop = True
                break

        rect = animation[self.duck_index].get_rect(center=(pos))
        surface.blit(animation[self.duck_index], rect)

GA = game_animation()