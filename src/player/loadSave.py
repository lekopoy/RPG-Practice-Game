import json

def loadSave(data):
    try:
        with open(data, "w") as file:
            json.dump(JSONDATA, file, indent=2)
    except FileNotFoundError:
        print("File not found")

def save(data, newInformation):
    try:
        with open(data, "w") as file:
            json.dump(newInformation, file, indent=2)
    except FileNotFoundError:
        print("File not found")