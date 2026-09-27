from random import randint
import pygame


class obstacle():
    def __init__(self, side : int, surface):
        if side == 0:
            self.middle = 135
        if side == 1:
            self.middle = 405

        self.limit = (self.middle-135, self.middle+135)
        self.surface = surface

        self.direction = 1 # 1 or -1 to change direction by multiplication
        self.variation = 1
        
        self.startx = randint(self.limit[0], self.middle)
        self.endx = randint(self.startx, self.limit[1])
        self.starty = int((3*620/4))-20
        self.endy = self.startx + self.endx - self.starty

        self.lines = [[[self.startx, self.starty], [self.endx, self.endy]]]

        
    def create_trajectory(self):        
        while len(self.lines) < 10:
            pass
        return

    def draw(self):
        for line in self.lines:
            pygame.draw.line(self.surface, [255, 255, 255], line[0], line[1])
        return


class Obstacles():
    def __init__(self, surface):
        self.obstacle0 = obstacle(0, surface)
        self.obstacle1 = obstacle(1, surface)
        return

    def draw(self):
        self.obstacle0.draw()
        self.obstacle1.draw()