# WRITE YOUR SOLUTION HERE:
import pygame
pygame.init()

window = pygame.display.set_mode((640, 480))

robot1 = pygame.image.load("robot.png")
robot2 = pygame.image.load("robot.png")

y1 = robot1.get_height()//2
y2 = robot2.get_height() * 1.5
x1 = 0
x2 = 0
robot1_velocity = 2
robot2_velocity = 4
clock = pygame.time.Clock()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            quit()
    x1 += robot1_velocity
    x2 += robot2_velocity
    if x1 + robot1.get_width() >= 640  and robot1_velocity > 0:
        x1 = 640 - robot1.get_width()
        robot1_velocity = - robot1_velocity
    elif x1 <= 0 and robot1_velocity < 0:
        x1 = 0
        robot1_velocity = - robot1_velocity
    
    if x2 + robot2.get_width() >= 640  and robot2_velocity > 0:
        x2 = 640 - robot2.get_width()
        robot2_velocity = -robot2_velocity
    elif x2 <=0 and robot2_velocity < 0:
        x2 = 0
        robot2_velocity = - robot2_velocity
    
    window.fill((0,0,0))
    window.blit(robot1, (x1,y1))
    window.blit(robot2, (x2,y2))
    pygame.display.flip()


    clock.tick(60)






