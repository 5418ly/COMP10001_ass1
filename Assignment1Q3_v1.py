import numpy as np

DIR_UP = "u"
DIR_DOWN = "d"
DIR_LEFT = "l"
DIR_RIGHT = "r"

MOVE_KEYS={
    DIR_UP: (-1, 0), 
    DIR_DOWN: (1, 0), 
    DIR_LEFT: (0, -1), 
    DIR_RIGHT: (0, 1)
}

# Ilterate threw array to found first given item.
def search_item(grid: list, item: str) -> tuple:
    for y in range(0, len(grid)):  # Y: Units going down.
        for x in range(0, len(grid[y])):  # X: Units going across.
            if grid[y][x] == item:
                return (y, x)
    return None

# Use given point and vector to check weather is a empty there.
def validate_item(grid: list, pos: tuple, vector: tuple, items: list) -> bool:
    # Prevent Negative list index, cuz it caouse problems.
    if pos[0] + vector[0] < 0:
        return False
    if pos[1] + vector[1] < 0:
        return 
    
    try:  # provents posiable index error.
        if grid[pos[0] + vector[0]][pos[1] + vector[1]] in items:
            return True
        else:
            return False
    except IndexError:
        return False
    
# return False: Invalid input, True: Valid Input
def validate_input(grid) -> bool:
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

# Sensor function scans the given direction
def sensor(grid: list, pos: tuple, direction: str):
    scaler = 0
    standard_basis = np.array(MOVE_KEYS[direction])
    record = []

    while True:
        scaler = scaler + 1
        vector = scaler * standard_basis
        record.append(direction)

        if validate_item(grid, pos, vector, ['D']):
            return record
        if not validate_item(grid, pos, vector, ['E', 'D']):
            return []


# Function as required.
def path_to_next(grid):
    if not validate_input(grid):
        return []
    
    self = search_item(grid, 'X')
    sensors = []
    directions = [DIR_UP, DIR_RIGHT, DIR_DOWN, DIR_LEFT]
    directions_sort = {DIR_UP: 1, DIR_RIGHT: 2, DIR_DOWN: 3, DIR_LEFT: 4}

    # Scan around using sensors,and them sort with requirments.
    for direction in directions:
        s = sensor(grid, self, direction)
        sensors.append((len(s), directions_sort[direction], s))
    sensors.sort(key=lambda tuple: (tuple[0], tuple[1]))
    for s in sensors:
        if s[2]:
            return s[2]
    return []


def test_path_to_next():
    tests = [
        # Test 1: Simple straight path
        {
            "grid": 
[
    ['E', 'D', 'E'],
    ['D', 'X', 'D'],
    ['E', 'D', 'E']
],
            "expected": ["u"]
        },
        # Test 2: Diagonal destination
        {
            "grid": 
[
    ['E', 'D', 'W', 'E', 'E'],
    ['W', 'W', 'X', 'W', 'D'],
    ['E', 'E', 'W', 'E', 'E'],
    ['E', 'D', 'E', 'E', 'E']
],
            "expected": []
        },
        # Test 3: Obstacles present
        {
            "grid": 
[
    ['E', 'W', 'D', 'E', 'E'],
    ['E', 'E', 'X', 'W', 'E'],
    ['E', 'E', 'W', 'D', 'E'],
    ['D', 'W', 'E', 'E', 'E']
],
            "expected": ['u']
        },
        # Test 4: Edge case, robot starts on the border
        {
            "grid": 
[
    ['E', 'E', 'E', 'E', 'E'],
    ['E', 'D', 'E', 'D', 'E'],
    ['D', 'E', 'X', 'E', 'D'],
    ['E', 'E', 'D', 'E', 'E'],
    ['E', 'E', 'E', 'E', 'E']
],
            "expected": ['d']
        },
        # Test 5: No path available
        {
            "grid": 
[
    ['E', 'E', 'E', 'D', 'E', 'E', 'E'],
    ['E', 'D', 'W', 'W', 'E', 'D', 'E'],
    ['E', 'D', 'W', 'X', 'W', 'D', 'E'],
    ['E', 'D', 'W', 'E', 'W', 'D', 'E'],
    ['E', 'E', 'E', 'D', 'E', 'E', 'E']
],
            "expected": ['d','d']
        },
        # Test 6: Empty grid or invalid grid
        {
            "grid": [],
            "expected": []
        },
        # Test 7: No 'X' or 'D'
        {
            "grid": [["E", "E", "E"], ["E", "E", "E"], ["E", "E", "E"]],
            "expected": []
        }
    ]

    for i, test in enumerate(tests, 1):
        result = path_to_next(test["grid"])
        assert result == test["expected"], f"Test {i} Failed: Expected {test['expected']}, got {result}"
        print(f"Test {i}: Passed")

# Run the test cases
test_path_to_next()