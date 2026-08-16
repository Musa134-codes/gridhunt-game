import random

def createEmptyGrid(gridDimensions):
    grid = {}
    for i in range(gridDimensions):
        for j in range(gridDimensions):
            grid[i,j] = 'H'

    return grid

def pickItemPosition(gridDimensions, numItems):
    row = random.sample(range(gridDimensions), numItems)
    column = random.sample(range(gridDimensions), numItems)

    positions = []
    for i in range(numItems):
        position = (row[i], column[i])
        positions.append(position)

    return positions

def placeItems(grid, items):
    for position in items:
        grid[position] = 'I'

    return grid

def displayGrid(grid, gridDimensions):
    for i in range(gridDimensions):
        for j in range(gridDimensions):
            print(grid[i,j], end = '  ')
        print()

def getClue(cell, items):
    pickedRow = cell[0]
    pickedColumn = cell[1]
    clue = 0

    for item in items:
        if item[0] == pickedRow:
            clue += 1
        if item[1] == pickedColumn:
            clue += 1

    return clue

def digCell(items, cell):
    if cell in items:
        return "HIT"
    else:
        return getClue(cell, items)

def flagCell(grid, cell):
    if grid[cell] == 'H':
        grid[cell] = 'F'
    elif grid[cell] == 'F':
        grid[cell] = 'H'

    return grid

def checkGameState(itemsFound, numItems, digsLeft):
    if itemsFound == numItems:
        return 'YOU WIN'
    if digsLeft < 1:
        return 'YOU LOSE'
    else:
        return 'PLAYING'

def playGame(gridDimensions, numItems, spareDigs):
    playerGrid = createEmptyGrid(gridDimensions)
    items = pickItemPosition(gridDimensions, numItems)
    digs = numItems + spareDigs
    itemsFound = 0
    gameState = 'PLAYING'

    while gameState == 'PLAYING':
        displayGrid(playerGrid, gridDimensions)
        print('DIGS LEFT: ', digs, 'ITEMS FOUND: ', itemsFound)

        action = input("Dig or flag? ")
        row = int(input("Row? "))
        column = int(input("Column? "))
        cell = (row, column)

        if action == "dig":
            result = digCell(items, cell)
            if result == "HIT":
                playerGrid[cell] = '*'
                itemsFound = itemsFound + 1
            else:
                playerGrid[cell] = result
            digs = digs - 1
        elif action == "flag":
            playerGrid = flagCell(playerGrid, cell)

        gameState = checkGameState(itemsFound, numItems, digs)

    displayGrid(playerGrid, gridDimensions)
    print(gameState)
    return gameState

def playAllLevels():
    for level in range(1, 11):
        print("===== LEVEL", level, "=====")

        if level <= 3:
            gridDimensions = 5
            numItems = 4
            spareDigs = 3
        elif level <= 6:
            gridDimensions = 7
            numItems = 6
            spareDigs = 3
        elif level <= 9:
            gridDimensions = 9
            numItems = 8
            spareDigs = 2
        else:
            gridDimensions = 9
            numItems = 8
            spareDigs = 1

        result = playGame(gridDimensions, numItems, spareDigs)

        if result == "YOU LOSE":
            print("Game over! You reached level", level)
            break

    else:
        print("You beat all 10 levels! Legend.")

playAllLevels()