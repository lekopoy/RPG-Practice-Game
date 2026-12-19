import pygame as pg

from src.menu import transitions
from src.menu import home
from src.menu import settings
from src.menu import characterSelector

pg.init()

font = pg.font.SysFont("Courier New", 22, True, False)

play = font.render("Play", True, (255,255,255))
settingsText = font.render("Settings", True, (255,255,255))
creditsText = font.render("Credits", True, (255,255,255))
quitText = font.render("Quit", True, (255,255,255))
xText = font.render("X", True, (255,255,255))

current = "home"

inTransition = False

def click(mouseCords, currentState, running):
    global current
    global inTransition
    
    if inTransition:
        inTransition = transitions.execute(current, currentState, inTransition)
        return running, currentState
    
    if current == "home":
        running, currentState, current, inTransition = home.buttons(mouseCords, currentState, running, current, inTransition)
    elif current == "settings":
        current = settings.buttons(mouseCords, current)
        
    return running, currentState

def logic():    
    pass
        

def draw(screen, mouseCords):
    if current == "home":
        home.draw(screen, play, settingsText, creditsText, quitText, mouseCords)
    elif current == "settings":
        settings.draw(screen, settingsText, mouseCords, xText)