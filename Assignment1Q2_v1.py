DIR_UP = "u"
DIR_DOWN = "d"
DIR_LEFT = "l"
DIR_RIGHT = "r"

# Repesent the moves in terms of vectors
MOVE_KEYS={
    DIR_UP: (-1, 0), 
    DIR_DOWN: (1, 0), 
    DIR_LEFT: (0, -1), 
    DIR_RIGHT: (0, 1)
}

def search_item(grid: list, item: str) -> tuple:
    '''
    Ilterate threw array to found location of all given item.
    grid: list[list[str]], item: str
    return -> 
        tuple[int,int] = tuple of cordinates for item exists.
    '''
    for y in range(0, len(grid)):  # Y: Units going down.
        for x in range(0, len(grid[y])):  # X: Units going across.
            if grid[y][x] == item:
                return (y, x)
    return None

def is_empty(grid: list, pos: tuple, vector: tuple) -> bool:
    '''
    Check that if one of the given items exists at given location.
    grid: list[list[str]], pos: tuple[int, int], vector: tuple[int, int]
    return -> bool: 
        True = one of item in list exist at given location.
        False = The given items dose not exist at given location.
    '''

    # Prevent Negative list index, cuz it caouse problems.
    if pos[0] + vector[0] < 0:
        return False
    if pos[1] + vector[1] < 0:
        return 
    
    try:  # provents posiable index error.
        if grid[pos[0] + vector[0]][pos[1] + vector[1]] == 'E':
            return True
        else:
            return False
    except IndexError:
        return False

def validate_input(grid: list, direction: str) -> bool:
    '''
    Validate weather the given arugment(grid) to class is legal.
    grid: list[list[str]], direction: str
    return -> bool: True = legal input, False = illegal input
    '''
    if not grid:
        return False

    if not isinstance(grid, list):
        return False
    for row in grid:
        if not isinstance(row, list):
            return False
        for element in row:
            if not isinstance(element, str):
                return False

    # Validate weather has a robot.
    if not search_item(grid, 'X'):
        return False
    
    # Validate move if valid.
    try:
        MOVE_KEYS[direction]
    except IndexError:
        return True
    return True
    
# Function as qusition required.
def make_move(grid: list, direction: str) -> list:
    '''
    Swap the position of 'X' and a nearby location in given direction.
    Function will only do swap when it a dirt or empty space.
    grid: list[list[str]], direction: str
    return -> List of map after move was made.
    '''
    if not validate_input(grid, direction):
        return grid
    self = search_item(grid, 'X')
    vector = MOVE_KEYS[direction]  # Convert direction into vector

    # Swap the posiition of robot and empty space to move
    # only if the move in poissable.
    if is_empty(grid, self, vector):
        grid[self[0]][self[1]] = 'E'
        grid[self[0] + vector[0]][self[1] + vector[1]] = 'X'
    return grid
        
# For debug purpose:
# print( make_move([['E', 'W'], ['E', 'X']], 'l') )
# print( make_move([['E', 'W'], ['E', 'X']], 'r') )
# print( make_move([['E', 'W'], ['E', 'X']], 'u') )