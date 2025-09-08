# # WRITE YOUR SOLUTION HERE:
import pygame
pygame.init()

window = pygame.display.set_mode((640,480))
robot = pygame.image.load("robot.png")
x= 0
y = 0
velocity = 2
direction = "right"


# setting the fps function
clock = pygame.time.Clock()


while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            quit()
    # managing robot's states
    # the states are right, down, left, up

    # the initial direction of robot traveling would be right
    
    if direction == "right":
        if x + robot.get_width() >= 640:
            direction = "down"
            x = 640-robot.get_width()
        x += velocity
    
    elif direction == "down":
        if y + robot.get_height() >= 480:
            direction = "left"
            y = 480- robot.get_height()
        y += velocity
        

    elif direction == "left":
        if x <= 0:
            direction = "up"
            x = 0
        x-=velocity
    
    elif direction =="up":
        if y<=0:
            direction = "right"
            y= 0
        y -= velocity
    window.fill((0,0,0))
    window.blit(robot, (x,y))
    pygame.display.flip()
    clock.tick(60)