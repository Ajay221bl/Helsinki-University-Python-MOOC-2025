# WRITE YOUR SOLUTION HERE:
import pygame
pygame.init()

window = pygame.display.set_mode((640,480))

ball = pygame.image.load("ball.png")
x = 320
y = 240
speed_x = 4
speed_y = 4
clock = pygame.time.Clock()
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            quit()
    x += speed_x
    y += speed_y
    if y + ball.get_height() >= 480:
        speed_y = -speed_y

    elif y <= 0:
        speed_y = -speed_y
    
    if x + ball.get_width() >= 640:
        speed_x = -speed_x
    
    elif x  <= 0:
        speed_x = -speed_x
    


    window.fill((0,0,0))
    window.blit(ball, (x,y))

    
    pygame.display.flip()
    clock.tick(60)



    
