# WRITE YOUR SOLUTION HERE:
import pygame
pygame.init()

display = pygame.display.set_mode((640, 480))
robot_image = pygame.image.load("robot.png")
robot_height = robot_image.get_height()


class Robot:
    increment = 4
    robot_img = robot_image
    is_right = False
    is_left = False
    is_up = False
    is_down = False

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def right(self):
        if not self.is_right:
            self.is_right = True
        else:
            self.is_right = False
    
    def left(self):
        if not self.is_left:
            self.is_left = True
        else:
            self.is_left = False
    
    def up(self):
        if not self.is_up:
            self.is_up = True
        else:
            self.is_up = False
    
    def down(self):
        if not self.is_down:
            self.is_down = True
        else:
            self.is_down = False

   

robot1 = Robot(40, robot_height)
robot2 = Robot(500, 300)




clock = pygame.time.Clock()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            quit()

        if event.type == pygame.KEYUP:
            if event.key == pygame.K_d:
                robot1.right()
            if event.key == pygame.K_a:
                robot1.left()
            if event.key == pygame.K_s:
                robot1.down()
            if event.key == pygame.K_w:
                robot1.up()
            
            if event.key == pygame.K_RIGHT:
                robot2.right()
            if event.key == pygame.K_LEFT:
                robot2.left()
            if event.key == pygame.K_UP:
                robot2.up()
            if event.key == pygame.K_DOWN:
                robot2.down()
        
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_d:
                robot1.right()
            if event.key == pygame.K_a:
                robot1.left()
            if event.key == pygame.K_s:
                robot1.down()
            if event.key == pygame.K_w:
                robot1.up()
            
            if event.key == pygame.K_RIGHT:
                robot2.right()
            if event.key == pygame.K_LEFT:
                robot2.left()
            if event.key == pygame.K_UP:
                robot2.up()
            if event.key == pygame.K_DOWN:
                robot2.down()

    if robot1.is_right:
        robot1.x += Robot.increment
    if robot1.is_left:
        robot1.x -= Robot.increment
    if robot1.is_up:
        robot1.y -= Robot.increment
    if robot1.is_down:
        robot1.y += Robot.increment
    
    if robot2.is_right:
        robot2.x += Robot.increment
    if robot2.is_left:
        robot2.x -= Robot.increment
    if robot2.is_up:
        robot2.y -= Robot.increment
    if robot2.is_down:
        robot2.y += Robot.increment
    
    display.fill((0,0,0))
    display.blit(robot_image, (robot1.x, robot1.y))
    display.blit(robot_image, (robot2.x, robot2.y))
    pygame.display.flip()
    clock.tick(60)

