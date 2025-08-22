import pygame

BLACK, WHITE, RED, GREEN, BLUE = (0,0,0), (255,255,255), (255,0,0), (0,255,0), (0,0,255)
WINDOW_WIDTH, WINDOW_HEIGHT = 800, 600
pygame.init()

pygame.display.set_caption("Game Structure")
screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))

clock = pygame.time.Clock()

done = False
while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True

    # Game Logic
    screen.fill(WHITE)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()