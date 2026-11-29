import json
import random as rng
import pygame as pg

from src.menu import menu
from src.levelHandler import loader as levelLoader
from src.levelHandler import drawMap
from src.player import movement

pg.init()

SIZE = [800, 450]

screen = pg.display.set_mode(SIZE)
Clock = pg.time.Clock()
frameRate = 60

pg.display.set_caption("RPG Game")

levelData = "data/levels.json"
savesData = "data/saves.json"

font = pg.font.SysFont("Calibri", 50, True, False)

character = [
    pg.transform.scale(pg.image.load("assets/characters/characterFront.png"), [60,60]),
    pg.transform.scale(pg.image.load("assets/characters/characterLeft.png"), [60,60]),
    pg.transform.scale(pg.image.load("assets/characters/characterBack.png"), [60,60]),
    pg.transform.scale(pg.image.load("assets/characters/characterRight.png"), [60,60]),
]

currentChar = 0

velocityX = 0
velocityY = 0
validMovementKeys = [pg.K_w, pg.K_s, pg.K_a, pg.K_d]
validMovementKeys = set(validMovementKeys)
movementKeys = []

worldX = SIZE[0]/2
worldY = SIZE[1]/2

running = True

class Menu():
    def __init__(self):
        pass

def levelSwitch():
    pass

currentState = "menu"

game = levelLoader.loadLevel(levelData)

while running:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False
        elif event.type == pg.KEYDOWN and currentState == "game":
            if event.key in validMovementKeys:
                velocityX, velocityY, movementKeys, currentChar = movement.changeDirection(event.key, velocityX, velocityY, movementKeys, currentChar)
        elif event.type == pg.KEYUP and currentState == "game":
            if event.key in validMovementKeys:
                velocityX, velocityY, movementKeys, currentChar = movement.keyReleased(event.key, velocityX, velocityY, movementKeys, currentChar)
        elif event.type == pg.MOUSEBUTTONDOWN and currentState == "menu":
            if event.button == 1:
                running, currentState = menu.click(pg.mouse.get_pos(), currentState, running)

    if currentState == "menu":
        menu.logic()
    elif currentState == "game":
        worldX, worldY, currentChar = movement.move(worldX, worldY, velocityX, velocityY, currentChar, game)
            
    if currentState == "menu":
        screen.fill((12, 12, 12))
        menu.draw(screen, pg.mouse.get_pos())
    elif currentState == "game":
        screen.fill((119,202,254))
        drawMap.draw(game, screen, worldX, worldY, SIZE)
            
        #pg.draw.rect(screen, [255, 0, 0], (SIZE[0]/2 - 10, SIZE[1]/2 - 10, 20, 20)) // Debug line for center of screen
        screen.blit(character[currentChar], (SIZE[0]/2 - 30, SIZE[1]/2 - 30))
    
    pg.display.flip()
    Clock.tick(frameRate)

pg.quit()