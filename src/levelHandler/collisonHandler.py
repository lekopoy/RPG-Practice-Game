import pygame
from src.levelHandler import tileprop

SIZE = [800,450]

playerRect = pygame.Rect(
    SIZE[0]//2 - 24,
    SIZE[1]//2 - 24,
    48,
    48
)

def collsion(newWorldX, newWorldY, game, worldX, worldY):
    print(newWorldX > ((len(game.levelMap[0])) - worldX), newWorldY > ((len(game.levelMap) * 64) - worldY))
    if newWorldX > ((len(game.levelMap[0])) - worldX) or newWorldY > ((len(game.levelMap) * 64) - worldY):
        return True
    for i, line in enumerate(game.levelMap):
        for f, tile in enumerate(line):
            tile = int(tile)
            
            if not tileprop.tiles[tile][1]:
                continue

            if not int(game.metadata[i][f]) == -1 and not tileprop.props[int(game.metadata[i][f])][1]:
                continue
            
            tileRect = pygame.Rect((64 * f) - newWorldX, (64 * i) - newWorldY, 64, 64)
            if playerRect.colliderect(tileRect):
                return True
    for i, line in enumerate(game.metadata):
        for f, prop in enumerate(line):
            prop = int(prop)
            
            if not tileprop.props[prop][1]:
                continue
            
            propRect = pygame.Rect((64 * f) - newWorldX, (64 * i) - newWorldY, 64, 64)
            if playerRect.colliderect(propRect):
                return True
    return False