import pygame

tiles = [
    (pygame.transform.scale(pygame.image.load("assets/tiles/grass_extra.jpg"), [64,64]), False),
    (pygame.transform.scale(pygame.image.load("assets/tiles/water_main.jpg"), [64,64]), True),
    (pygame.transform.scale(pygame.image.load("assets/tiles/water_no_sides.jpg"), [64,64]), True),
    (pygame.transform.scale(pygame.image.load("assets/tiles/water_tb.jpg"), [64,64]), True),
    (pygame.transform.scale(pygame.image.load("assets/tiles/water_sides.jpg"), [64,64]), True),
    (pygame.transform.scale(pygame.image.load("assets/tiles/water_top.jpg"), [64,64]), True),
    (pygame.transform.scale(pygame.image.load("assets/tiles/water_right.jpg"), [64,64]), True),
    (pygame.transform.scale(pygame.image.load("assets/tiles/water_left.jpg"), [64,64]), True),
    (pygame.transform.scale(pygame.image.load("assets/tiles/water_bottom.jpg"), [64,64]), True),
    (pygame.transform.scale(pygame.image.load("assets/tiles/water_c1.jpg"), [64,64]), True),
    (pygame.transform.scale(pygame.image.load("assets/tiles/water_c2.jpg"), [64,64]), True),
    (pygame.transform.scale(pygame.image.load("assets/tiles/water_c3.jpg"), [64,64]), True),
    (pygame.transform.scale(pygame.image.load("assets/tiles/water_c4.jpg"), [64,64]), True),
    (pygame.transform.scale(pygame.image.load("assets/tiles/water_single_top.jpg"), [64,64]), True),
    (pygame.transform.scale(pygame.image.load("assets/tiles/water_single_right.jpg"), [64,64]), True),
    (pygame.transform.scale(pygame.image.load("assets/tiles/water_single_left.jpg"), [64,64]), True),
    (pygame.transform.scale(pygame.image.load("assets/tiles/water_single_bottom.jpg"), [64,64]), True),
    (pygame.transform.scale(pygame.image.load("assets/tiles/brick.jpg"), [64,64]), True),
]

props = [
    (pygame.transform.scale(pygame.image.load("assets/props/smallBush.png"), [64,64]), True),
    (pygame.transform.scale(pygame.image.load("assets/props/bigBush.png"), [64,64]), True),
    (pygame.transform.scale(pygame.image.load("assets/props/tree.png"), [64,64]), True),
    (pygame.transform.scale(pygame.image.load("assets/props/log.png"), [64,64]), False),
    (pygame.transform.scale(pygame.image.load("assets/props/logRotated.png"), [64,64]), False)
]