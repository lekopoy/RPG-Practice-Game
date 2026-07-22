import json
import random as rng
import pygame as pg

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
    pg.transform.scale(pg.image.load("assets/characters/characterFront.png"), [48,48]),
    pg.transform.scale(pg.image.load("assets/characters/characterLeft.png"), [48,48]),
    pg.transform.scale(pg.image.load("assets/characters/characterBack.png"), [48,48]),
    pg.transform.scale(pg.image.load("assets/characters/characterRight.png"), [48,48]),
]

currentChar = 0

velocityX = 0
velocityY = 0
validMovementKeys = [pg.K_w, pg.K_s, pg.K_a, pg.K_d]
validMovementKeys = set(validMovementKeys)
movementKeys = []

worldX = SIZE[0]/2
worldY = SIZE[1]/2

currentLevel = 0
running = True

JSONDATA = [
  {
    "Id" : 0
  },
  {
    "Id" : 1
  },
  {
    "Id" : 2
  }
]

class Menu():
    def __init__(self):
        pass

def levelSwitch():
    pass

game = levelLoader.loadLevel(levelData)

try:
    with open(savesData, "w") as file:
        json.dump(JSONDATA, file, indent=2)
except FileNotFoundError:
    print("File not found")

while running:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False
        elif event.type == pg.KEYDOWN:
            if event.key in validMovementKeys:
                velocityX, velocityY, movementKeys, currentChar = movement.changeDirection(event.key, velocityX, velocityY, movementKeys, currentChar)
        elif event.type == pg.KEYUP:
            if event.key in validMovementKeys:
                velocityX, velocityY, movementKeys, currentChar = movement.keyReleased(event.key, velocityX, velocityY, movementKeys, currentChar)

    worldX, worldY, currentChar = movement.move(worldX, worldY, velocityX, velocityY, currentChar, game)
            
    screen.fill((119,202,254))
    
    drawMap.draw(game, screen, worldX, worldY, SIZE)
            
    screen.blit(character[currentChar], (SIZE[0]/2 - 24, SIZE[1]/2 - 24))
    
    pg.display.flip()
    Clock.tick(frameRate)

pg.quit()