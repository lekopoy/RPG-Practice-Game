import pygame as pg

pg.init()

tick = 0

def buttons(mouseCords, current):
    if 550 <= mouseCords[0] <= 582 and 20 <= mouseCords[1] <= 52:
        current = "home"
        
    return current

def draw(screen, settingsText, mouseCords, xText):
    global tick
    pg.draw.rect(screen, (36,36,36), (188, 15, 400, 420), 0, 20)
    
    if 550 <= mouseCords[0] <= 582 and 20 <= mouseCords[1] <= 52:
        tick += 1 if tick < 2 else tick == 2
        pg.draw.rect(screen, (15,15,15), (550, 20, 32, 32), 0, 10 + tick)
        pg.draw.rect(screen, (0, 128, 128), (550, 20, 32, 32), 1, 10 + tick)
    else:
        tick -= 1 if tick > 0 else tick == 0
        pg.draw.rect(screen, (23,23,23), (550, 20, 32, 32), 0, 10 + tick)
    
        
    screen.blit(xText, (557, 20))
        
    screen.blit(settingsText, (200, 20))