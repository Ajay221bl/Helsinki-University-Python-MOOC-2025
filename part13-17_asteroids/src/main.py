import pygame
pygame.init()
import random

display = pygame.display.set_mode((640,480))

# drawing text
game_font = pygame.font.SysFont("Arial", 24)
points = 0
points_string = f"Points: {points}"
text = game_font.render(points_string, False, (255, 0, 0))



# creating the robot object and placing it 
robot_img = pygame.image.load("robot.png")
class Robot:
    def __init__(self):
        self.image = robot_img
        self.speed = 10
        self.rect = self.image.get_rect(topleft=(self.image.get_width(), 480- self.image.get_height()))
        self.is_right = False
        self.is_left = False

robot = Robot()

# creating rocks
rock = pygame.image.load("rock.png")
class Rock:
    def __init__(self):
        self.image = rock
        self.speed = 1
        self.rect = self.image.get_rect(topleft=(random.randint(self.image.get_width(), 640- self.image.get_width()), random.randint(-2500, -500)))

        

rocks = []
for i in range(20):
    rocks.append(Rock())


# solution for frame rate
clock = pygame.time.Clock()

while True:
    display.fill((0,0,0))
    display.blit(text, (530,20))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                robot.is_left = True
            if event.key == pygame.K_RIGHT:
                robot.is_right = True
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_RIGHT:
                robot.is_right = False
            if event.key == pygame.K_LEFT:
                robot.is_left = False
    
    if robot.is_left:
        robot.rect.x -=10
      
    if robot.is_right:
        robot.rect.x += 10
   
    

    for rock in rocks:
        is_collided = False
        if rock.rect.y <= 480:
            rock.rect.y+=1

        if rock.rect.colliderect(robot.rect):
            rock.rect.x = random.randint(rock.image.get_width(), 640- rock.image.get_width())
            rock.rect.y = random.randint(-2500, -500)
            is_collided = True
            if is_collided:
                points += 1 
                points_string = f"Points: {points}"
                text = game_font.render(points_string, False, (255, 0,0 ))
                display.blit(text, (530, 20))

        
        if not is_collided:
            display.blit(rock.image, rock.rect)
            if rock.rect.y >= 480 - rock.image.get_height():
                exit()
    
    
    display.blit( robot.image, robot.rect)
    
    pygame.display.flip()


    clock.tick(60)