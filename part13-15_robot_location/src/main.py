# WRITE YOUR SOLUTION HERE:
import random
import pygame
pygame.init()

display = pygame.display.set_mode((640, 480))
robot = pygame.image.load("robot.png")
x = random.randint(robot.get_width(), 640-robot.get_width())
y = random.randint(robot.get_height(), 480-robot.get_height())
clock = pygame.time.Clock()
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit()
        if event.type == pygame.MOUSEBUTTONDOWN:
            print(f"mouse coordinates: x:{event.pos[0]}, y:{event.pos[1]}")
            print(f"robot coordinates: x:{x}, y:{y}")  
            for i in range(40):
                if event.pos[0] + i == x or event.pos[0] - i == x:
                    x = random.randint(robot.get_width(), 640-robot.get_width()) 
                    break
            for i in range(40):
                if event.pos[1] + i == y or event.pos[1] - i == y:
                    y = random.randint(robot.get_height(), 480-robot.get_height())
                    break

        display.fill((0,0,0))
        display.blit(robot, (x,y))
        pygame.display.flip()

        clock.tick(60)