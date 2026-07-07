import pygame

tiles = [
    (pygame.transform.scale(pygame.image.load("assets/tiles/grass.jpg"), [64,64]), False),
    (pygame.transform.scale(pygame.image.load("assets/tiles/water1.jpg"), [64,64]), True),
    (pygame.transform.scale(pygame.image.load("assets/tiles/water2.jpg"), [64,64]), True),
    (pygame.transform.scale(pygame.image.load("assets/tiles/water3.jpg"), [64,64]), True),
    (pygame.transform.scale(pygame.image.load("assets/tiles/water4.jpg"), [64,64]), True),
]

props = [
    (pygame.transform.scale(pygame.image.load("assets/props/smallBush.png"), [64,64]), True),
    (pygame.transform.scale(pygame.image.load("assets/props/bigBush.png"), [64,64]), True),
    (pygame.transform.scale(pygame.image.load("assets/props/tree.png"), [64,64]), True),
    (pygame.transform.scale(pygame.image.load("assets/props/log.png"), [64,64]), False),
    (pygame.transform.scale(pygame.image.load("assets/props/logRotated.png"), [64,64]), False)
]