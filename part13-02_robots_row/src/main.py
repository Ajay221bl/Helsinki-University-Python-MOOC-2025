# WRITE YOUR SOLUTION HERE:
import pygame

pygame.init()
window = pygame.display.set_mode((640, 480))
width= 640
height = 480

robot = pygame.image.load("robot.png")
robot_width = robot.get_width()
robot_height = robot.get_height()


window.fill((0,0,0))
dest_x=  robot_width
dest_y= robot_height
for i in range(10):
    window.blit(robot, (dest_x, dest_y))
    dest_x += robot_width
    



# render your game
pygame.display.flip()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit()

