import pygame as pg

pg.init()

def draw(screen, settingsText, mouseCords):
    pg.draw.rect(screen, (36,36,36), (188, 15, 400, 420), 0, 20)
    
    if 550 <= mouseCords[0] <= 582 and 20 <= mouseCords[1] <= 52:
        pg.draw.rect(screen, (15,15,15), (550, 20, 32, 32), 0, 10)
    else:
        pg.draw.rect(screen, (23,23,23), (550, 20, 32, 32), 0, 10)
        
    screen.blit(settingsText, (200, 20))