# WRITE YOUR SOLUTION HERE:
import pygame

pygame.init()

window = pygame.display.set_mode((640, 480))

robot = pygame.image.load("robot.png")
x = 0
y = 0
velocity = 1
clock = pygame.time.Clock()


while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            quit()
    
    window.fill((0,0,0))
    window.blit(robot, (x,y))
    pygame.display.flip()

    if velocity == 1 and y + robot.get_height() >= 480:
        velocity = -velocity
    if velocity == -1 and y <=0:
        velocity = -velocity
    y += velocity
    clock.tick(60)
    