def search_item(grid: list, item: str) -> tuple:
    '''
    Ilterate threw array to found first given item.
    grid: list[list[str]], item: str
    return -> tuple = cordinate of item founeded
    '''
    for y in range(0, len(grid)):  # Y: Units going down.
        for x in range(0, len(grid[y])):  # X: Units going across.
            if grid[y][x] == item:
                return (y, x)
    return None

def get_max_manhattan_distance(grid: list) -> int:
    '''
    Found the max distance of the grid ro prevent program run infinity.
    The worest possiable case in a m*n map: distance = m + n
    grid: list[list[str]]
    return -> int = max distance possiable for map
    '''
    # In case the input grid is non-rectangular
    row_length = [len(i) for i in grid]
    return len(grid) + max(row_length) + 1  # Since range() in not inclusive

def get_vector_from_manhattan_distance(distance: int) -> list:
    '''
    Found all posiable vectors with given length
    For given manhattan distance from a point
    abs(y_compmnet) + abs(x_compnment) == distance for the vector
    from orgion to point of given distance.
    grid: list[list[str]]
    return -> list = list of tuple of cordinates
    '''

    x = [i for i in range(0, distance + 1, 1)]
    y = [i for i in range(distance, -1, -1)]
    vector_tlist = []
    dupe_list = []
    
    # Hence the posiable componments are founded.
    # The posiablle vector can be constructed.
    for i in range(distance + 1): 
        vector_tlist.append((y[i], x[i]))
        vector_tlist.append((-y[i], x[i]))
        vector_tlist.append((y[i], -x[i]))
        vector_tlist.append((-y[i], -x[i]))
        
    # Remove dupe vectors from the list as patch of above then return.
    vector_tlist.sort()
    for i in range(len(vector_tlist) - 1):
        if vector_tlist[i] == vector_tlist[i + 1]:
            dupe_list.append(i)
    dupe_list.reverse()
    for items in dupe_list:
        vector_tlist.pop(items)
    return vector_tlist

def is_wall(grid: list, pos: tuple, vector: tuple) -> bool:
    '''
    Use given point and vector to check weather is a wall there.
    grid: list[list[str]], pos: tuple[int,int], vector: tuple[int,int]
    return -> True = is a wall, False = not a wall
    '''
    # Prevent Negative list index, cuz it caouse problems.
    if pos[0] + vector[0] < 0:
        return False
    if pos[1] + vector[1] < 0:
        return 
    
    try:  # provents posiable index error.
        if grid[pos[0] + vector[0]][pos[1] + vector[1]] == 'W':
            return True
        else:
            return False
    except IndexError:
        return False

def validate_input(grid) -> bool:
    '''
    grid: list[list[str]]
    return -> False = Invalid input, True = Valid Input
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
    return True
    
def distance_to_wall(grid: list) -> int:
    '''
    Function as qusition required.
    grid: list[list[str]]
    return -> int
    '''
    
    # Prevent Illegal inputs
    if not validate_input(grid):
        return None

    self = search_item(grid, 'X')
    max_dist = get_max_manhattan_distance(grid)

    # Iterate threw from closet to furthest.
    for i in range(1, max_dist):
        vectors = get_vector_from_manhattan_distance(i)
        for vector in vectors:
            if is_wall(grid, self, vector):
                return i
    return None

# For debug purpose:
# print(get_vector_from_manhattan_distance(3))
print(distance_to_wall([['X','D'],['D','W']]))