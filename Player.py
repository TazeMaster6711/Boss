import pygame
import random


class Player:
    def __init__(self, position, display, grass):
        self.pos = position
        self.display = display
        self.greenstuff = grass
        self.ded = 0
        self.y_sped = 1
        self.x_sped = 0

    def movement(self):
        keys= pygame.key.get_pressed()
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            self.x_sped -= 1

        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            self.x_sped += 1

        self.pos.x += self.x_sped
        self.x_sped = self.x_sped * 0.9

        self.pos.y += self.y_sped

        if self.get_rect().colliderect(self.greenstuff):
            self.pos.y +=  self.y_sped * -1
            self.y_sped = 0

            if keys [pygame.K_SPACE]:
                self.y_sped = -18

        else:
            self.y_sped += 1


        if self.get_rect().left > 1900:
            self.pos.x = -49
        
        elif self.get_rect().right < 0:
            self.pos.x = 1899
    


    def get_rect(self):
        return pygame.Rect(self.pos.x, self.pos.y, 50, 50)
    
    def update(self, damage_rects):

        if self.get_rect().collidelistall(damage_rects):
            self.ded += 1
            print("DIED", self.ded)

        self.movement()
        pygame.draw.rect(self.display, (0,0,125), self.get_rect())