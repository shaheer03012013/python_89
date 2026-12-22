import math 
import random
import pygame

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 500
PLAYER_START_X = 370
PLAYER_START_Y = 380
ENEMY_START_Y_MIN = 50
ENEMY_START_Y_MAX = 150
ENEMY_SPEED_X = 4
ENEMY_SPEED_Y = 40
BULLET_SPEED_Y = 10
COLLISION_DISTANCE = 27

pygame.init()

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
background_image = pygame.image.load('https://tse1.mm.bing.net/th/id/OIP.xRGYhhP6KtHvYWlRVcvWhwHaHk?r=0&pid=Api&h=220&P=0')

pygame.display.set_caption("Space Invaders")
icon = pygame.image.load('https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQTCM5joQrpdtRUZLT6OKF032MoCz7cH_L0N_yRgJy_oA&s=10')
pygame.display.set_icon(icon)

playerImg = pygame.image.load('https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSC_13CuIRl0Jp4tVHGSln2bKPz_saBHHt3V5NfKBdlGg&s=10')
playerX = PLAYER_START_X
playerY = PLAYER_START_Y
playerXchange = 0

enemyImg = []
enemyX = []
enemyY = []
enemyXchange = []
enemyYchange = []
num_of_enemies = 6

for _i in range(num_of_enemies):
   enemyImg.append(pygame.image.load('data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAJ8AAACUCAMAAAC6AgsRAAAAVFBMVEX///8AAABKSkrFxcWlpaWtra36+vp7e3tQUFCCgoLk5OTo6OiQkJAqKiq5ublGRkZ0dHSzs7PLy8s/Pz+Xl5diYmIdHR3S0tLu7u41NTXY2NidnZ1UcLEGAAAB0klEQVR4nO2cW4+CMBBGXVYQhZWL65X//z/3kflMhjS06KrnPGmYTg/VhDqZuloBAAAAAABAGPVmpO2j0/WtyVfH6xXNlyGPzpfbdE0R75ct6Jfhhx9++OH3tn4Hm7CLztfZdId4v1W3Nvya10PoZqEfnAzr+Nu9Y2vvPnT3UdtB29RK+OGHH3744feOfv33SH+0U7X2kk/f2kFHyRevp/urxCTYX+n+NDHJ98/44Ycffvj9F7/Von7zlmxnkfr96cdwCrTwBzUyU+hi7vyppCCxD/Tb20GdH7eL95P61Sy/3I/DDz/88MPvtf0qP8Wiz7fKVyoqw9lPMVzGsMvEUgi5HTT4cWcroZuFfZONNH6KazmGlddAv9BB4iCLPvWteBI5flHgFwd+ceAXB35xvLBfVrn1jcRIfaOa6GQRv1IuPa4+VM7xe2B9DT/88MMPP/ye5FeHtURMNEtIM0dyv8T9p8n9Fu3fxQ8//PDD77X95Fepnh9M/HzT84MTK3Gzpx7u1O2lQd7JUQk7VdF5Yfkg7/yZbrPuXvpPBWmFnGi6fGB/rCAfVeEXbfDDDz/88PtEv407b+jzbbOoX2f/XUGoxa/2wtrkRy4BAAAAAAA+gz/OgD0ZgBWJQQAAAABJRU5ErkJggg=='))
   enemyX.append(random.randint(0, SCREEN_WIDTH - 64))
   enemyY.append(random.randint(ENEMY_START_Y_MIN, ENEMY_START_Y_MAX))
   enemyXchange.append(ENEMY_SPEED_X)
   enemyYchange.append(ENEMY_SPEED_Y)

bulletImg = pygame.image.load('https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSpG2laxrbkgWzeflqs8CHrqHShJbaazwn49wI_aUUqNw&s=10')
bulletX = 0
bulletY = PLAYER_START_Y
bulletXchange = 0
bulletYchange = BULLET_SPEED_Y
bullet_state = "ready"

score_value = 0
font = pygame.font.Font('freesansbold.ttf', 32)
textX = 10
textY = 10
over_font = pygame.font.Font('freesansbold.ttf', 64)

def show