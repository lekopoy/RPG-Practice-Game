import pygame as pg

pg.init()

title = pg.image.load("assets/lekopoyCompany.png")
title2 = pg.image.load("assets/lekoGamesCompany.png")

def buttons(mouseCords, currentState, running, current):
    if 188 <= mouseCords[0] <= 388 and 200 <= mouseCords[1] <= 260:
        currentState = "game"
    elif 413 <= mouseCords[0] <= 613 and 200 <= mouseCords[1] <= 260:
        current = "settings"
    if 188 <= mouseCords[0] <= 388 and 275 <= mouseCords[1] <= 325:
        print("Clicked")
    elif 413 <= mouseCords[0] <= 613 and 275 <= mouseCords[1] <= 325:
        running = False
        
    return running, currentState, current

def draw(screen, play, settings, quitText, mouseCords):
    pg.draw.rect(screen, (36,36,36), (188, 200, 200, 60), 0, 20) # Play Button
    pg.draw.rect(screen, (36,36,36), (188, 275, 200, 60), 0, 20) # Settings Button
    pg.draw.rect(screen, (36,36,36), (413, 200, 200, 60), 0, 20) # Idk Yet Button
    pg.draw.rect(screen, (36,36,36), (413, 275, 200, 60), 0, 20) # Quit Button
    
    screen.blit(play, (252, 213))
    screen.blit(settings, (441, 213))
    screen.blit(quitText, (477, 288))
    
    if 188 <= mouseCords[0] <= 388 and 200 <= mouseCords[1] <= 260:
        pg.draw.rect(screen, (0, 128, 128), (188, 200, 200, 60), 1, 20)
    elif 413 <= mouseCords[0] <= 613 and 200 <= mouseCords[1] <= 260:
        pg.draw.rect(screen, (0, 128, 128), (413, 200, 200, 60), 1, 20)
    if 188 <= mouseCords[0] <= 388 and 275 <= mouseCords[1] <= 335:
        pg.draw.rect(screen, (0, 128, 128), (188, 275, 200, 60), 1, 20)
    elif 413 <= mouseCords[0] <= 613 and 275 <= mouseCords[1] <= 335:
        pg.draw.rect(screen, (0, 128, 128), (413, 275, 200, 60), 1, 20)
        
    #screen.blit(title, (280,50))
    screen.blit(title2, (275,25))