import pygame
from src.levelHandler.collisonHandler import collsion

def keyAssignment(key, velocityX, velocityY, changedVelocity, numChange, currentChar):    
    
    numChange = 3 if numChange else 0
    
    if key == pygame.K_w:
        currentChar = 2
        velocityY = -numChange
        changedVelocity = "Y"
    elif key == pygame.K_s:
        currentChar = 0
        velocityY = numChange
        changedVelocity = "Y"
    elif key == pygame.K_a:
        currentChar = 1
        velocityX = -numChange
        changedVelocity = "X"
    elif key == pygame.K_d:
        currentChar = 3
        velocityX = numChange
        changedVelocity = "X"
    
    return velocityX, velocityY, changedVelocity, currentChar

def keyReleased(key, velocityX, velocityY, keysList, currentChar):
    
    changedVelocity = None
    
    if not len(keysList) > 1:
        del keysList[0]
        
        velocityX, velocityY, changedVelocity, currentChar = keyAssignment(key, velocityX, velocityY, changedVelocity, False, currentChar)
        
        return velocityX, velocityY, keysList, currentChar
        
    if key in keysList:
        idx = keysList.index(key)
        if not idx + 1 == len(keysList):
            del keysList[idx]
            return velocityX, velocityY, keysList, currentChar
        
        del keysList[idx]
        lastKey = keysList[idx - 1]
        
        velocityX, velocityY, changedVelocity, currentChar = keyAssignment(key, velocityX, velocityY, changedVelocity, False, currentChar)
        velocityX, velocityY, changedVelocity, currentChar = keyAssignment(lastKey, velocityX, velocityY, changedVelocity, True, currentChar)
            
    return velocityX, velocityY, keysList, currentChar

def changeDirection(key, velocityX, velocityY, keysList, currentChar):
    changedVelocity = None
    
    if key in keysList:
        return velocityX, velocityY, keysList, currentChar
    
    keysList.append(key)
    
    velocityX, velocityY, changedVelocity, currentChar = keyAssignment(key, velocityX, velocityY, changedVelocity, True, currentChar)
    
    if changedVelocity is None:
        return velocityX, velocityY, keysList, currentChar
    elif changedVelocity == "Y":
        velocityX = 0
    elif changedVelocity == "X":
        velocityY = 0
    
    return velocityX, velocityY, keysList, currentChar

def move(worldX, worldY, velocityX, velocityY, currentChar, game):
    if velocityX == 0 and velocityY == 0:
        return worldX, worldY, currentChar
    
    worldX += velocityX if not collsion(worldX + velocityX, worldY, game, worldX, worldY) else 0
    worldY += velocityY if not collsion(worldX, worldY + velocityY, game, worldX, worldY) else 0
    
    return worldX, worldY, currentChar