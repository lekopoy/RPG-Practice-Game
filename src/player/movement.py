import pygame
from src.levelHandler.collisonHandler import collsion

validKeys = [pygame.K_w, pygame.K_s, pygame.K_a, pygame.K_d]
validKeys = set(validKeys)

def keyAssignment(key, velocityX, velocityY, changedVelocity, numChange):    
    numChange = 3 if numChange else 0
    if key == pygame.K_w:
        velocityY = -numChange
        changedVelocity = "Y"
    elif key == pygame.K_s:
        velocityY = numChange
        changedVelocity = "Y"
    elif key == pygame.K_a:
        velocityX = -numChange
        changedVelocity = "X"
    elif key == pygame.K_d:
        velocityX = numChange
        changedVelocity = "X"
    
    return velocityX, velocityY, changedVelocity

def keyReleased(key, velocityX, velocityY, keysList):
    print(keysList)
    changedVelocity = None
    if not len(keysList) > 1:
        del keysList[0]
        velocityX, velocityY, changedVelocity = keyAssignment(key, velocityX, velocityY, changedVelocity, False)
        return velocityX, velocityY, keysList
        
    if key in keysList:
        idx = keysList.index(key)
        if not idx + 1 == len(keysList):
            velocityX, velocityY, changedVelocity = keyAssignment(key, velocityX, velocityY, changedVelocity, False)
            del keysList[idx]
            return velocityX, velocityY, keysList
        
        del keysList[idx]
        lastKey = keysList[idx - 1]
        velocityX, velocityY, changedVelocity = keyAssignment(key, velocityX, velocityY, changedVelocity, False)
        velocityX, velocityY, changedVelocity = keyAssignment(lastKey, velocityX, velocityY, changedVelocity, True)
            
    return velocityX, velocityY, keysList

def changeDirection(key, velocityX, velocityY, keysList):
    changedVelocity = None
    
    if not key in validKeys:
        return velocityX, velocityY, keysList
    
    if key in keysList:
        return velocityX, velocityY, keysList
    
    keysList.append(key)
    
    velocityX, velocityY, changedVelocity = keyAssignment(key, velocityX, velocityY, changedVelocity, True)
    
    if changedVelocity is None:
        return velocityX, velocityY, keysList
    elif changedVelocity == "Y":
        velocityX = 0
    elif changedVelocity == "X":
        velocityY = 0
    
    return velocityX, velocityY, keysList

def move(worldX, worldY, velocityX, velocityY, currentChar, game):
    if velocityX == 0 and velocityY == 0:
        return worldX, worldY, currentChar
    
    worldX += velocityX if not collsion(worldX + velocityX, worldY, game) else 0
    worldY += velocityY if not collsion(worldX, worldY + velocityY, game) else 0
    
    return worldX, worldY, currentChar