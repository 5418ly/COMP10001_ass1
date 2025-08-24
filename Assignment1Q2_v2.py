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

    def move(self, dir: str) -> list:
        '''
        Warp the _swap func for error checking etc.
        return -> 
            list[str] = map that made after move has made.
        '''
        if not self._validated:
            return list(self._map)
        self._swap(dir)
        return list(self._map)

def make_move(world,direection):
    '''
    Function as qusition required.
    '''
    r = Robot(world)
    return r.move(direection)

print( make_move([['E', 'D', 'E'],['D', 'X', 'D'],['E', 'D', 'E']], 'u'))