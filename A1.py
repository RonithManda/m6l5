import math
import random
import pygame
scrwidth=800
scrheight=700
player_start_x=350
player_start_y=380
enemy_start_y_min=50
enemy_start_y_max=150
enemy_speed_x=4
enemy_speed_y=40
bullet_speed_y=10
collision_distance=27

pygame.init()
screen=pygame.display.set_mode((scrwidth,scrheight))
background=pygame.image.load("background.png")
pygame.display.set_caption("space Invader Game")

playerImg=pygame.image.load("player.png")
playerX=player_start_x
playerY=player_start_y
playerX_change=0

enemyImg=[]
enemyX=[]
enemyY=[]
enemyX_change=[]
enemyY_change=[]
num_of_enemies=6

for i in range (num_of_enemies):
    enemyImg.append(pygame.image.load("enemy.png"))
    enemyX.append(random.randint(0,scrwidth-64))
    enemyY.append(random.randint(enemy_start_y_min,enemy_start_y_max))
    enemyX_change.append(enemy_speed_x)
    enemyY_change.append(enemy_speed_y)

bulletImg=pygame.image.load("bullet.png")
bulletX=0
bulletY=player_start_y
bulletX_change=0
bulletY_change=bullet_speed_y
bullet_state="ready"

score_value=0
font=pygame.font.Font("freesansbold.ttf",30)
textX=10
textY=10
over_font=pygame.font.Font("freessansbold.ttf",60)
