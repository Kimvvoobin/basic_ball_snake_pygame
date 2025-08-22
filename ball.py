import pygame

BLACK, WHITE, RED, GREEN, BLUE = (0,0,0), (255,255,255), (255,0,0), (0,255,0), (0,0,255)
YELLOW = (255, 222, 33)
WINDOW_WIDTH, WINDOW_HEIGHT = 800, 600

ball_x1, ball_y1 = int(WINDOW_WIDTH/2), int(WINDOW_HEIGHT/2)
ball_size1, ball_size2, ball_size3, ball_size4, ball_size5 = 40, 30, 20, 50, 10
ball_dx1, ball_dy1 = 3, 7
ball_dx2, ball_dy2 = 8, 8
ball_dx3, ball_dy3 = 4, 2
ball_dx4, ball_dy4 = 3, 6
ball_dx5, ball_dy5 = 7, 9

pygame.init()

pygame.display.set_caption("Ball Play")
screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))

clock = pygame.time.Clock()

done = False
while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True

    # Game Logic
    ball_x1 += ball_dx1
    ball_y1 += ball_dy1

    if (ball_x1 + ball_size1) > WINDOW_WIDTH or (ball_x1 - ball_size1) < 0:
        ball_dx1 = ball_dx1 * -1

    if (ball_y1 + ball_size1) > WINDOW_HEIGHT or (ball_y1 - ball_size1) < 0:
        ball_dy1 = ball_dy1 * -1

    screen.fill(WHITE)

    pygame.draw.circle(screen, YELLOW, [ball_x1, ball_y1], ball_size1, 0)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()