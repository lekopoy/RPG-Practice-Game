import pygame as pg

from src.menu import home
from src.menu import settings
from src.menu import characterSelector

pg.init()

font = pg.font.SysFont("Courier New", 30, True, False)

play = font.render("Play", True, (255,255,255))
settingsText = font.render("Settings", True, (255,255,255))
quitText = font.render("Quit", True, (255,255,255))
xText = font.render("X", True, (255,255,255))

current = "home"

def click(mouseCords, currentState, running):
    global current
    if current == "home":
        running, currentState, current = home.buttons(mouseCords, currentState, running, current)
    elif current == "settings":
        current = settings.buttons(mouseCords, current)
        
    return running, currentState

def logic():    
    pass
        

def draw(screen, mouseCords):
    if current == "home":
        home.draw(screen, play, settingsText, quitText, mouseCords)
    elif current == "settings":
        settings.draw(screen, settingsText, mouseCords, xText)