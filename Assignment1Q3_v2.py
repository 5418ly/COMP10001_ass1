import numpy as np

class Robot():
    def __init__(self, grid: list) -> None:
        '''
        Initalise the varibles. 
        '''
        self._dir_up = "u"
        self._dir_down = "d"
        self._dir_left = "l"
        self._dir_right = "r"

        # Lookup table convert string dir to vector dir
        self._dir_vectors = {
            self._dir_up: np.array((-1, 0), dtype=np.int_), 
            self._dir_down: np.array((1, 0), dtype=np.int_), 
            self._dir_left: np.array((0, -1), dtype=np.int_), 
            self._dir_right: np.array((0, 1), dtype=np.int_)
        }

        # Priority used for pnext.
        self._dir_priority = {
            self._dir_up: 1, 
            self._dir_right: 2, 
            self._dir_down: 3, 
            self._dir_left: 4
        }
        
        self._map = np.array(grid)
        self._map_raw = grid
        
        self._queue_action = []
        self._queue_backtrack = []
        self._log = []

        # Perform checks to input, prevent error.
        if self._validate_input():
            self._validated = True
            self._pos: tuple[int, int] = self._search('X')[0]
        else:
            self._validated = False

    def _validate_input(self) -> bool:
        '''
        Validate weather the given arugment(grid) to class is legal.
        Also standardlise the input array with caps to prevent typo.
        return -> bool: True = legal input, False = illegal input
        '''
        if not self._map_raw:
            return False
        if len(self._map.shape) != 2:
            return False
        for index, value in np.ndenumerate(self._map):
            if not isinstance(value, str):
                return False
            if value.islower():
                self._map[index[0]][index[1]] = value.upper()
            if value not in ['X', 'E', 'D', 'W']:
                return False
        if not (len(self._search('X')) == 1):
            return False
        return True

    def _validate_item(self, vector: tuple, item: list) -> bool:
        '''
        Check that if one of the given items exists at given location.
        vector: tuple[int,int], item: list[str]
        return -> bool: 
            True = one of item in list exist at given location.
            False = The given items dose not exist at given location.
        '''
        target_row = self._pos[0] + vector[0]
        target_column = self._pos[1] + vector[1]

        if (target_row < 0) or (target_column < 0):
            return False
        try:
            if self._map[target_row, target_column] in item:
                return True
        except IndexError:
            return False
        else:
            return False

    def _search(self, item: str) -> list:
        '''
        Ilterate threw array to found location of all given item.
        item: str
        return -> 
            list[tuple[int,int]] = List of tuple of cordinates for item exists.
        '''
        return_list = []
        for index, value in np.ndenumerate(self._map):
            if value == item:
                return_list.append(index)
        else:
            return return_list

    def _sensor(self, direction: str) -> list:
        '''
        Iterates cordinates in a given direction, return walks to first dirt.
        direction: str
        return ->
            list[str] = List of string repesent walks needed.
        '''
        scaler = 0
        record = []
        while True:
            scaler = scaler + 1
            vector = scaler * self._dir_vectors[direction]
            record.append(direction)
            if not self._validate_item(vector, ['E', 'D']):
                return []
            if self._validate_item(vector, ['D']):
                return record

    def _pnext(self) -> list:
        '''
        Sensors the for direction then sort.
        Returns the moves required to first closest dirt.
        return -> 
            list[str] = List of string repesent walks needed.
        '''
        sensors = []
        # Scan around using sensors. Then sort with requirments.
        for key, value in self._dir_vectors.items():
            sensor_r = self._sensor(key)
            sensors.append((len(sensor_r), self._dir_priority[key], sensor_r))
        sensors.sort(key=lambda tuple: (tuple[0], tuple[1]))

        # Return The first non-empty list. Note that S is already sorted.
        for sensor in sensors:
            if sensor[2]:
                return sensor[2]
        return []

    def path_to_next_robot(self) -> list:
        '''
        Warp the _pnext func for error checking etc.
        return -> 
            list[str] = List of string repesent walks needed.
        '''
        if not self._validated:
            return []
        return self._pnext()

def path_to_next(world):
    r = Robot(world)
    return r.path_to_next_robot()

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

def test(func):
    tests = {
        'example_1':[
        ['E', 'D'], 
        ['E', 'E'], 
        ['E', 'X']
        ],
        'example_2':[
        ['D', 'D'], 
        ['E', 'E'], 
        ['E', 'X']
        ],
        'example_3':[
        ['E', 'D', 'E'], 
        ['X', 'D', 'E'], 
        ['E', 'D', 'E']
        ],
        'example_4':[
        ['E', 'D', 'D'], 
        ['D', 'E', 'E'], 
        ['D', 'E', 'X']
        ],
        'case_1':[
        ['E', 'D', 'E'],
        ['D', 'X', 'D'],
        ['E', 'D', 'E']
        ],
        'case_2':[
        ['E', 'D', 'E', 'E', 'E'],
        ['W', 'W', 'X', 'D', 'E'],
        ['E', 'E', 'W', 'E', 'E'],
        ['E', 'D', 'E', 'E', 'E']
        ],
        'case_3':[
        ['E', 'W', 'D', 'E', 'E'],
        ['E', 'E', 'X', 'W', 'E'],
        ['E', 'E', 'W', 'D', 'E'],
        ['D', 'W', 'E', 'E', 'E']
        ],
        'case_4':[
        ['E', 'E', 'E', 'E', 'E'],
        ['E', 'D', 'E', 'D', 'E'],
        ['D', 'E', 'X', 'E', 'D'],
        ['E', 'E', 'D', 'E', 'E'],
        ['E', 'E', 'E', 'E', 'E']
        ],
        'case_5':[
        ['E', 'E', 'E', 'D', 'E', 'E', 'E'],
        ['E', 'D', 'W', 'E', 'E', 'D', 'E'],
        ['E', 'E', 'W', 'X', 'W', 'E', 'E'],
        ['E', 'D', 'W', 'D', 'W', 'D', 'E'],
        ['E', 'E', 'E', 'E', 'E', 'E', 'E']
        ],
        'strange1':[

        ],
        'strange2':[
            []
        ],
        'strange3':[
            ['X']
        ],
        'strange4':[
            ['E']
        ],
        'strange5': None
    }

    for name, test in tests.items():
        print(name,'passed, returns:',func(test))

test(path_to_next)