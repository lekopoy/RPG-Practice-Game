import pygame
from src.levelHandler.collisonHandler import collsion

def changeDirection(key, worldX, worldY, currentChar, game):
    if key == pygame.K_w:
        velocityX = -3
        currentChar = 2

def move(worldX, worldY, currentChar, game):
    keys = pygame.key.get_pressed()
    if keys[pygame.K_w]:
        currentChar = 2
        newCord = worldY - 3
        if not collsion(worldX, newCord, game):
            worldY -= 3
    elif keys[pygame.K_s]:
        currentChar = 0
        newCord = worldY + 3
        if not collsion(worldX, newCord, game):
            worldY += 3
    elif keys[pygame.K_a]:
        currentChar = 1
        newCord = worldX - 3
        if not collsion(newCord, worldY, game):
            worldX -= 3
    elif keys[pygame.K_d]:
        currentChar = 3
        newCord = worldX + 3
        if not collsion(newCord, worldY, game):
            worldX += 3
    return worldX, worldY, currentChar