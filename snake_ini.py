import pygame
import random
import os
import sys
from time import sleep

SCREEN_WIDTH, SCREEN_HEIGHT = 800, 600
GRID_SIZE = 20
GRID_WIDTH, GRID_HEIGHT = int(SCREEN_WIDTH / GRID_SIZE), int(SCREEN_HEIGHT / GRID_SIZE)
UP, DOWN, LEFT, RIGHT = (0,-1), (0,1), (-1,0), (1,0)

WHITE, ORANGE, GRAY = (255,255,255), (250,150,0), (100,100,100)

# snake object
class Snake():
    def __init__(self):
        self.create()

    def create(self):
        self.length = 2
        self.position = [(int(SCREEN_WIDTH/2), int(SCREEN_HEIGHT/2))]
        self.direction = random.choice([UP, DOWN, LEFT, RIGHT])

    def control(self, xy):
        pass

    def move(self):
        pass

    def eat(self):
        pass

    def draw(self, screen):
        pass

class Feed():
    def __init__(self):
        self.position = (0,0)
        self.color = ORANGE
        self.create()

    def create(self):
        x, y = random.randint(0, GRID_WIDTH-1), random.randint(0, GRID_HEIGHT-1)
        self.position = x * GRID_SIZE, y * GRID_SIZE

    def draw(self, screen):
        rect = pygame.Rect((self.position[0], self.position[1]), (GRID_SIZE, GRID_SIZE))
        pygame.draw.rect(screen, self.color, rect)

class Game():
    def __init__(self):
        self.snake = Snake()
        self.feed = Feed()
        self.speed = 20

    def process_events(self):
        pass

    def run_logic(self):
        pass

    def check_eat(self, snake, feed):
        pass

    def draw_info(self, length, speed, screen):
        pass

    def display_frame(self, screen):
        pass


def game_main():
    pygame.init()
    pygame.display.set_caption('Snake Game')
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    game = Game()

    done = False
    while not done:
        # escape logic
        # game logic
        pygame.display.flip()
        clock.tick(game.speed)
        pass

    pygame.quit()

if __name__ == '__main__':
    game_main()