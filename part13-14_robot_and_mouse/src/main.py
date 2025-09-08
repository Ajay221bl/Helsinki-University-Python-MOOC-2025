# WRITE YOUR SOLUTION HERE:
import pygame
pygame.init()

display = pygame.display.set_mode((640, 480))
robot = pygame.image.load("robot.png")

clock= pygame.time.Clock()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit()
        if event.type == pygame.MOUSEMOTION:
            x = event.pos[0] - robot.get_width()//2
            y = event.pos[1] - robot.get_height()//2
        
    

            display.fill((0,0,0))
            display.blit(robot, (x,y))
            pygame.display.flip()
            clock.tick(60)
