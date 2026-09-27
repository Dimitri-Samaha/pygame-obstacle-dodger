import pygame
import balls
import obstacles

WIDTH = 540
HEIGHT = 620
FPS = 30


class Game():
    def __init__(self):                
        self.clock = pygame.time.Clock()
        self.WINDOW = pygame.display.set_mode((WIDTH, HEIGHT))
        self.balls = balls.Balls(HEIGHT)
        self.obstacles = obstacles.Obstacles(self.WINDOW)

    def loop(self):
        self.playing = True
        while self.playing:

            self.clock.tick(FPS)
            self.WINDOW.fill((0, 0, 0))
            self.balls.draw(self.WINDOW)
            self.obstacles.draw()

            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.playing = False


game = Game()
game.loop()
