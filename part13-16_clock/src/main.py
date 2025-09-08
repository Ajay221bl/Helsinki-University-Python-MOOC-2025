# WRITE YOUR SOLUTION HERE:
import pygame
pygame.init()

display = pygame.display.set_mode((640,480))
# centre coordinates
centre_x, centre_y = 320, 240
display.fill((0,0,0))
circle = pygame.draw.circle(display, "Red", (centre_x, centre_y),200, 3)
inner_dot = pygame.draw.circle(display, "Red", (centre_x, centre_y),10)
hour_needle = pygame.draw.line(display, (0,0,255), (centre_x, centre_y),(centre_x + 150, centre_y), 4 )
minute_needle = pygame.draw.line(display, (0,0,255), (centre_x, centre_y) ,(centre_x + 170, centre_y - 80), 2)
second_needle = pygame.draw.line(display, (0,0,255), (centre_x, centre_y), (centre_x - 180, centre_y), 1)
while True:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit()
        
    pygame.display.flip()
pygame.draw.line()