# WRITE YOUR SOLUTION HERE:
import pygame

pygame.init()
window = pygame.display.set_mode((640, 480))
width = 640
height = 480

window.fill((0,0,0))

# logic for printing robot images in the window
robot = pygame.image.load("robot.png")

robot_width = robot.get_width()
robot_height = robot.get_height()
dest_x = robot_width
dest_y = robot_height
dx = 0
dy = 0
for i in range(10):
    for j in range(10):
        window.blit(robot, (dest_x, dest_y))
        dest_x += robot_width
    dx += 7
    dy += 17
    dest_x = robot_width + dx
    dest_y = robot_height + dy
    


# rendering your game
pygame.display.flip()


while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit()


