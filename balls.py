import pygame


class Ball():
    def __init__(self, height, x):
        self.y = 3*height/4
        self.x = x
        self.radius = 5
        return

    def draw(self, surface):
        pygame.draw.circle(surface, (255, 0, 0), (self.x, self.y), self.radius)
        return


class Balls():
    def __init__(self, height):
        self.ball0 = Ball(height, 135)
        self.ball1 = Ball(height, 405)
        return

    def draw(self, surface):
        self.ball0.draw(surface)
        self.ball1.draw(surface)
        return