import json
import csv

from src.classes import game as gm

def loadLevel(levelData):
    try:
        with open(levelData, "r") as file:
            content = json.load(file)
            levelMap = content[0]["level"]
            mapMetaData = content[0]["metadata"]
    except FileNotFoundError:
        print(f"File does not exist '/{levelData}'")
    except PermissionError:
        print(f"Permission is denied for '/{levelData}'")

    game = gm.Game()

    try:
        with open(levelMap, "r") as file:
            content = csv.reader(file)
            for line in content:
                game.levelMap.append(line)
    except FileNotFoundError:
        print(f"File does not exist '/{levelMap}'")
    except PermissionError:
        print(f"Permission is denied for '/{levelMap}'")
        
    try:
        with open(mapMetaData, "r") as file:
            content = csv.reader(file)
            for line in content:
                game.metadata.append(line)
    except FileNotFoundError:
        print(f"File does not exist '/{mapMetaData}'")
    except PermissionError:
        print(f"Permission is denied for '/{mapMetaData}'")
        
    return game