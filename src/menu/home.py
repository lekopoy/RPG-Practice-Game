import pygame as pg

pg.init()

title = pg.image.load("assets/lekopoyCompany.png")
title2 = pg.image.load("assets/lekoGamesCompany.png")
background = pg.transform.gaussian_blur(pg.image.load("assets/menu/tempBackground.png"), radius=5)
border = pg.image.load("assets/menu/border.png")

playButton = pg.Surface((125, 30), pg.SRCALPHA) # original length was 200 pixels, just a note in case I want to remake something with that
playTick = 0

settingsButton = pg.Surface((125, 30), pg.SRCALPHA)
settingsTick = 0

creditsButton = pg.Surface((125, 30), pg.SRCALPHA)
creditsTick = 0

quitButton = pg.Surface((125, 30), pg.SRCALPHA)
quitTick = 0

playButton.fill((36, 36, 36, playTick))
settingsButton.fill((36, 36, 36, settingsTick))
creditsButton.fill((36, 36, 36, creditsTick))
quitButton.fill((36, 36, 36, quitTick))

def buttons(mouseCords, currentState, running, current, inTransition):
    if 10 <= mouseCords[0] <= 135 and 125 <= mouseCords[1] <= 155:
        currentState = "game"
        pg.mouse.set_cursor(pg.SYSTEM_CURSOR_ARROW)
    elif 10 <= mouseCords[0] <= 135 and 165 <= mouseCords[1] <= 195:
        current = "settings"
        inTransition = True
        pg.mouse.set_cursor(pg.SYSTEM_CURSOR_ARROW)
    if 10 <= mouseCords[0] <= 135 and 205 <= mouseCords[1] <= 235:
        print("Clicked")
        pg.mouse.set_cursor(pg.SYSTEM_CURSOR_ARROW)
    elif 10 <= mouseCords[0] <= 135 and 245 <= mouseCords[1] <= 275:
        running = False
        pg.mouse.set_cursor(pg.SYSTEM_CURSOR_ARROW)
        
    return running, currentState, current, inTransition

def draw(screen, play, settings, credits, quitText, mouseCords):
    global playTick
    global settingsTick
    global creditsTick
    global quitTick
        
    # Handles hover effect
    if 10 <= mouseCords[0] <= 135 and 125 <= mouseCords[1] <= 155: # Checks if actively hovering
        pg.mouse.set_cursor(pg.SYSTEM_CURSOR_HAND)
        playTick += 4 if playTick <= 64 else playTick == 64
        playButton.fill((36, 36, 36, playTick))
    elif playTick != 0: # Checks if was just hovered
        pg.mouse.set_cursor(pg.SYSTEM_CURSOR_ARROW)
        playTick -= 4
        playButton.fill((36, 36, 36, playTick))
    if 10 <= mouseCords[0] <= 135 and 165 <= mouseCords[1] <= 195:
        pg.mouse.set_cursor(pg.SYSTEM_CURSOR_HAND)
        settingsTick += 4 if settingsTick <= 64 else settingsTick == 64
        settingsButton.fill((36, 36, 36, settingsTick))
    elif settingsTick != 0:
        pg.mouse.set_cursor(pg.SYSTEM_CURSOR_ARROW)
        settingsTick -= 4
        settingsButton.fill((36, 36, 36, settingsTick))
    if 10 <= mouseCords[0] <= 135 and 205 <= mouseCords[1] <= 235:
        pg.mouse.set_cursor(pg.SYSTEM_CURSOR_NO)
        creditsTick += 4 if creditsTick <= 64 else creditsTick == 64
        creditsButton.fill((36, 36, 36, creditsTick))
    elif creditsTick != 0:
        pg.mouse.set_cursor(pg.SYSTEM_CURSOR_ARROW)
        creditsTick -= 4
        creditsButton.fill((36, 36, 36, creditsTick))
    if 10 <= mouseCords[0] <= 135 and 245 <= mouseCords[1] <= 275:
        pg.mouse.set_cursor(pg.SYSTEM_CURSOR_HAND)
        quitTick += 4 if quitTick <= 64 else quitTick == 64
        quitButton.fill((36, 36, 36, quitTick))
    elif quitTick != 0:
        pg.mouse.set_cursor(pg.SYSTEM_CURSOR_ARROW)
        quitTick -= 4
        quitButton.fill((36, 36, 36, quitTick))
    
    # Draw Menu
    
    screen.blit(background, (0,0))
    screen.blit(border, (0,0))
    
    screen.blit(playButton, (10, 125)) # Play Button
    screen.blit(settingsButton, (10, 165)) # Settings Button
    screen.blit(creditsButton, (10, 205)) # Credits Button
    screen.blit(quitButton, (10, 245)) # Quit Button
    
    screen.blit(play, (16, 127))
    screen.blit(settings, (16, 167))
    screen.blit(credits, (16, 207))
    screen.blit(quitText, (16, 247))
        
    screen.blit(title, (0,-40))