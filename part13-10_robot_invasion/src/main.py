# WRITE YOUR SOLUTION HERE:
import pygame
pygame.init()
import random
window = pygame.display.set_mode((640,480))
robot = pygame.image.load("robot.png")

class Robot:
    def __init__(self):
        self.robot_image = robot
        self.x = random.randint(self.robot_image.get_width(), 640-(2*self.robot_image.get_width()))
        self.y = random.randint(-1000, -10)
        self.x_increment = random.choice([1,-1])

robots = []
for i in range(10):
    robots.append(Robot())

for robot in robots:
    print(robot)



clock = pygame.time.Clock()
x = random.randint(10,640)
y = 0
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            quit()
    
    
    
    window.fill((0,0,0)) 
    for robot in robots:
        robot_image = robot.robot_image.get_width()
        window.blit(robot.robot_image, (robot.x,robot.y))
        if robot.y + robot.robot_image.get_height() <= 480:
            robot.y += 1
        if robot.y + robot.robot_image.get_height() >= 480:
            robot.x+= robot.x_increment
      
    pygame.display.flip()

    
    clock.tick(60)