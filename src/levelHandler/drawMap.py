from src.levelHandler import tileprop as map

def draw(game, screen, worldX, worldY, SIZE):
    for i, line in enumerate(game.levelMap):
            for f, tile in enumerate(line):
                if not (-64 <= ((64 * f) - worldX) <= SIZE[0] and -64 <= ((64 * i) - worldY) <= SIZE[1]):
                    continue
                tile = int(tile)
                screen.blit(map.tiles[tile][0], ((64 * f) - worldX, (64 * i) - worldY))
                
    for i, line in enumerate(game.metadata):
        for f, prop in enumerate(line):
            prop = int(prop)
            if prop == -1 or not (-64 <= ((64 * f) - worldX) <= SIZE[0] and -64 <= ((64 * i) - worldY) <= SIZE[1]):
                continue
            screen.blit(map.props[prop][0], ((64 * f) - worldX, (64 * i) - worldY))