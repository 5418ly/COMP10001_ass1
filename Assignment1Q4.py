# from task3 import path_to_next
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

        # Lookup table convert string dir to oppsite vector dir
        self._dir_oppsite = {
            self._dir_up: self._dir_down, 
            self._dir_down: self._dir_up, 
            self._dir_left: self._dir_right, 
            self._dir_right: self._dir_left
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
        vector: tuple[int, int], item: list[str]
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

    def _swap(self, direction: str) -> None:
        '''
        Swap the position of 'X' and a nearby location in given direction.
        Function will only do swap when it a dirt or empty space.
        Changes made onto self._map, dirts will be cleaned after the swap, 
        and the movement made will be logged to self._log.
        direction: str
        return -> None  # No output
        '''
        vector = self._dir_vectors[direction]  # Convert direction into vector
        target_row = self._pos[0] + vector[0]
        target_column = self._pos[1] + vector[1]
        if not self._validate_item(vector, ['E', 'D']):
            return None
        self._map[target_row, target_column] = 'X'
        self._map[self._pos[0], self._pos[1]] = 'E'
        self._pos = (target_row, target_column)
        self._log.append(direction)
        return None

    def _pnext(self) -> list:
        '''
        Function from task3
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

    def _scan(self) -> bool:
        '''
        Use self._pnext() scan for next dirt.
        If any path is founded, add them to self._queue_action
        and self._queue_backtrack.
        return -> bool
            True = Dirt founded.
            False = No dirt founeded.
        '''
        moves = self._pnext()
        if not moves:
            return False
        for move in moves:
            self._queue_action.append(move)
            self._queue_backtrack.append(self._dir_oppsite[move])
        return True

    def _backtrack(self) -> None:
        '''
        State 2:
        When action queue is empty but backtrack queue is non-empty.
        Perform move if no dirt was found, 
        otherwise backtrack from the back of backtrack queue
        '''
        if not self._scan():
            self._swap(self._queue_backtrack.pop(-1))
        if not self._queue_backtrack:
            self._scan()

    def _move(self) -> None:
        '''
        State 1:
        When action queue is non-empty:
        take a move from start of move queue and move.
        '''
        self._swap(self._queue_action.pop(0))

    def clean(self) -> list:
        '''
        Assume that the robot is a tri-state machine.
        state 1: 
            Dirt dected, since self._queue_action is non-empty.
            goto the founded dirt without scanning.
        state 2: 
            No diret dected, performing backtrack with scaning.
            since self._queue_backtrack is non-empty.
        state 3: 
            No moves avlible, hault.

        return ->
            list = The resoulting moves of the tri-state machine.
        '''
        if not self._validated:
            return []
        self._scan()
        while True:
            if self._queue_action:
                self._move()
            elif self._queue_backtrack:
                self._backtrack()
            else:
                break
        return self._log

def clean_path(world):
    '''
    Function as qusition required.
    '''
    r = Robot(world)
    return r.clean()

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

test(clean_path)