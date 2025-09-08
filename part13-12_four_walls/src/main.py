# WRITE YOUR SOLUTION HERE:
import pygame
pygame.init()

display = pygame.display.set_mode((640,480))
robot = pygame.image.load("robot.png")
x = 320 - robot.get_width() //2
y = 240 -robot.get_height() //2
increment = 4

to_left = False
to_right = False
to_above = False
to_below = False
clock = pygame.time.Clock()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            quit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                to_left = True
            if event.key == pygame.K_RIGHT:
                to_right = True
            if event.key ==pygame.K_UP:
                to_above = True
            if event.key == pygame.K_DOWN:
                to_below = True
        
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_LEFT:
                to_left = False
            if event.key == pygame.K_RIGHT:
                to_right = False
            if event.key == pygame.K_UP:
                to_above = False
            if event.key ==pygame.K_DOWN:
                to_below = False
    
    if to_left and x >= 0:
        x -= increment
    if to_right and x + robot.get_width() <=640:
        x += increment
    if to_above and y >=0:
        y -= increment
    if to_below and y + robot.get_height() <= 480:
        y += increment




    display.fill((0,0,0))
    display.blit(robot, (x,y))
    pygame.display.flip()

    clock.tick(60)