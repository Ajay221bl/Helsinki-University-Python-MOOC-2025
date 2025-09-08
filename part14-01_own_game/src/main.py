# Complete your game here
import pygame
import random

class CoinsRaining:
    def __init__(self):
        pygame.init()
        pygame.display.set_caption("Raining of Coins")
        self.width = 640
        self.height = 480
        self.object_width = 50
        self.object_height = 50
        self.display = pygame.display.set_mode((self.width, self.height))
        self.game_font = pygame.font.SysFont("Arial", 24)

        self.clock = pygame.time.Clock()

        self.score = 0

        self.loading_images()
        
        self.robot_configuration()

        self.coins = []
        self.create_new_coins(15)
        self.coin_speed = 1

        
        self.monsters = []
        self.create_new_monsters(5)
        self.monster_speed = 1

        self.game_over = False
    
        


    def check_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RIGHT:
                    self.is_right = True
                if event.key == pygame.K_LEFT:
                    self.is_left = True
                if event.key == pygame.K_ESCAPE:
                    exit()
                if event.key == pygame.K_r and self.game_over:
                    self.new_game()
            
            if event.type == pygame.KEYUP:
                if event.key == pygame.K_RIGHT:
                    self.is_right = False
                if event.key == pygame.K_LEFT:
                    self.is_left = False
            
            
            
            
        
        

    def move_robot(self):
        if self.is_right:
            if self.robot_rect.x  + self.speed >= self.width - self.robot.get_width():
                pass
            else:
                self.robot_rect.x += self.speed
        if self.is_left:
            if self.robot_rect.x <0:
                pass
            else:
                self.robot_rect.x -= self.speed 
        
    
    def robot_configuration(self):
        self.robot_rect = self.robot.get_rect(midbottom=(self.width/2, self.height- self.coin.get_height()))
        self.is_right = False
        self.is_left = False
        self.speed = 3
    
    def loading_images(self):
        self.monster = pygame.image.load("monster.png")
        self.coin = pygame.image.load("coin.png")
        self.robot = pygame.image.load("robot.png")


    def draw_window(self):
        self.display.fill((255,255,255))

        if not self.game_over:
            self.display.blit(self.robot, self.robot_rect)
            

            for coin_rect in self.coins:
                self.display.blit(self.coin, coin_rect)
            for monster_rect in self.monsters:
                self.display.blit(self.monster, monster_rect)
            game_text = self.game_font.render("Score: " + str(self.score), True, (255, 0, 0))
            game_text_rect = game_text.get_rect(topright=(self.width-10 ,self.height-30))
            self.display.blit(game_text, game_text_rect)


        else:
            text = self.game_font.render("GAME OVER!", True, (0, 0, 0))
            text_rect = text.get_rect(center = (self.width/2, self.height/2))
            self.display.blit(text, text_rect)
            score_text= self.game_font.render(f"SCORE: {self.score}", True, (0, 0, 0))
            score_text_rect = score_text.get_rect(center= (self.width/2, self.height-180))
            self.display.blit(score_text, score_text_rect)
            restart_instruct_text = self.game_font.render("Press R to restart", True, (255, 0, 0))
            restart_instruct_text_rect = restart_instruct_text.get_rect(topright= (self.width-10, self.height-30))
            self.display.blit(restart_instruct_text, restart_instruct_text_rect)

        exit_instruct_text = self.game_font.render("Press ESC to exit", True, (255,0,0))
        exit_instruct_text_rect = exit_instruct_text.get_rect(topleft= (30, 450))
        self.display.blit(exit_instruct_text, exit_instruct_text_rect) 

        bottom_line = pygame.draw.line(self.display, "Red", (0, self.height-self.coin.get_height()), (self.width, self.height-self.coin.get_height()))
        pygame.display.flip()




    def create_new_coins(self, number_of_coins):
        for _ in range(number_of_coins):
            coin_x = random.randint(0, self.width- self.coin.get_width())
            coin_y = random.randint(-400, -50)
            self.coins.append(self.coin.get_rect(topleft=(coin_x, coin_y)))
    
    def create_new_monsters(self, number_of_monsters):
        for _ in range(number_of_monsters):
            monster_x = random.randint(0, self.width-self.monster.get_width())
            monster_y = random.randint(-100, -50)
            self.monsters.append(self.monster.get_rect(topleft=(monster_x, monster_y)))

    def move_coins(self):
        for coin_rect in self.coins:
            coin_rect.y += self.coin_speed

            if coin_rect.bottom > self.height- self.coin.get_height():
                coin_rect.y = random.randint(-100, -50)
                coin_rect.x = random.randint(0, self.width - self.coin.get_width())
    
            if coin_rect.colliderect(self.robot_rect):
                if not self.game_over:
                    self.score += 1
                 
                    coin_rect.y = random.randint(-100, -50)
                    coin_rect.x = random.randint(0, self.width-self.coin.get_width())
            
    def move_monsters(self):
        for monster_rect in self.monsters:
            monster_rect.y += self.monster_speed

            if monster_rect.bottom > self.height - self.coin.get_height():
                monster_rect.y = random.randint(-100,-50)
                monster_rect.x= random.randint(0, self.width-self.monster.get_width())
            
            if monster_rect.colliderect(self.robot_rect):
                self.game_over = True
            

    def new_game(self):
        self.score = 0
        self.game_over = False
        self.monsters = []
        self.coins = []
        self.robot_configuration()
        self.create_new_coins(15)
        self.create_new_monsters(5)



    def main_loop(self):
        while True:

            self.check_events()
            self.move_robot()

            self.move_coins()
            self.move_monsters()
            self.draw_window()
            self.clock.tick(60)


if __name__ == "__main__":
    game = CoinsRaining()
    game.main_loop()

            