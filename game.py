import pygame
import random
import math
from Player import *
from boss import *

pygame.init() # initaiize pie game

#scare = pygame.mixer.music.load()

font = pygame.font.Font('freesansbold.ttf', 32)

clock = pygame.time.Clock()
display = pygame.display.set_mode((1900,900)) # create the display

grass = pygame.Rect(-10, 800, 3000, 3000)

player = Player(pygame.Vector2(1900/2, 500), display,grass)
boss = Boss(pygame.Vector2(1900/2, 175), display, player)

score = 0

dvd_logo = pygame.transform.scale(pygame.image.load('dvd.png'), (50, 50))
movement_test = pygame.Rect( 1700, 450, 50, 50)
x_sped = 2
y_sped = 2


direction = 2
tick = 0


running = True
while running: 

    mouse_pos = pygame.mouse.get_pos()

    for event in pygame.event.get():          # loop through all the events happening
        if event.type == pygame.QUIT:         # if the event is QUIT
            pygame.mixer.music.load("scare.mp3")
            pygame.mixer.music.play()
            score -= 999
            print("Haha")   # running = False # stop the loop if you werent cruel

        if event.type == pygame.MOUSEBUTTONDOWN and pygame.Rect(mouse_pos[0], mouse_pos[1], 15, 15).colliderect(movement_test):
            score += 5

        
     
    movement_test.x += x_sped
    if movement_test.x >= 1850 or movement_test.x <= 0:
         x_sped *= -1

    movement_test.y += y_sped
    if movement_test.y <= 0 or movement_test.y >= 850:
         y_sped *= -1

    tick += 1
    if tick == 60:
        score += 1 
        tick = 0

    display.fill((66,66,66))
    pygame.draw.rect(display, (0, 175, 0), grass)

    
    boss.update()
    
    damage_rekts = [movement_test]
    for rect in boss.damaging_rects:
        damage_rekts.append(rect)
    player.update(damage_rekts)

    
    #pygame.draw.rect(display, (255, 9, 10), movement_test)
    display.blit(dvd_logo, (movement_test.x, movement_test.y))

    score_text = font.render(f'score: {score}', True, (0, 255, 0))
    display.blit(score_text, (10, 10))

    clock.tick(60)
    pygame.display.flip()

    if player.ded > 0:
        while True:
            for event in pygame.event.get():          # loop through all the events happening
                if event.type == pygame.QUIT:         # if the event is QUIT
                    pygame.mixer.music.load("scare.mp3")
                    pygame.mixer.music.play()