import numpy as np
from itertools import permutations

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
        
        self._map = np.array(grid)
        self._map_raw = grid
        
        self._queue_action = []
        self._queue_backtrack = []
        self._log = []

        # Perform checks to input, prevent error.
        if self._validate_input():
            self._validated = True
            self._pos: tuple[int, int] = self._search('X')[0]
            self._darray_i = [self._pos] + self._search('D')   
            self._darray = np.zeros([len(self._darray_i), len(self._darray_i)])
        else:
            self._validated = False

    def _validate_input(self) -> bool:
        '''
        Validate weather the given arugment(grid) to class is legal.
        Also standardlise the input array with caps to prevent typo.
        return -> bool: True = legal input, False = illegal input
        '''
        if not self._map_raw:
            # raise ValueError('Empty input')
            return False
        if len(self._map.shape) != 2:
            # raise ValueError('bad shape')
            return False
        for index, value in np.ndenumerate(self._map):
            if not isinstance(value, str):
                # raise ValueError('Non string at', index)
                return False
            if value.islower():
                self._map[index[0]][index[1]] = value.upper()
            if value not in ['X', 'E', 'D', 'W']:
                # raise ValueError('Value not in list')
                return False
        if not (len(self._search('X')) == 1):
            # raise ValueError('No robot')
            return False
        return True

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

    def _bfs(self, start: tuple, target: tuple) -> list:
        queue = [start]
        plist = [[]]
        visted = []

        while queue:
            y, x = queue.pop(0)
            path = plist.pop(0)
            visted.append((y, x))
            if (y, x) == target:
                return path        
            for key, value in self._dir_vectors.items():
                dy, dx = value
                ny, nx = y + dy, x + dx
                if ny < 0 or nx < 0:
                    continue
                try:
                    value = self._map[ny, nx]
                except IndexError:
                    continue
                if value == 'W':
                    continue
                if (ny, nx) in visted:
                    continue
                queue.append((ny, nx))
                plist.append(path + [key])
                
        return np.inf  # No path found

    def clean(self):
        if not self._validated:
            return None

        for index, value in np.ndenumerate(self._darray):
            row, column = index
            if row == column:  # Path self-to-self
                self._darray[row, column] = 0
            dist = self._bfs(self._darray_i[row], self._darray_i[column])
            if dist == np.inf:
                self._darray[row, column] = np.inf
                return None
            else:
                self._darray[row, column] = len(dist)
        
        routes = []
        min_val = np.inf
        for path in permutations(self._darray_i[1:]):
            path = list((self._pos,) + path)

            sum_dist = 0
            for key, verties in enumerate(path):
                if key == len(path) - 1:
                    break
                start = self._darray_i.index(verties)
                dest = self._darray_i.index(path[key + 1])
                dist = self._darray[start, dest]
                # print(( start,dest, dist))
                sum_dist = sum_dist + dist
            routes.append((sum_dist, path))
            if sum_dist < min_val:
                min_val = sum_dist
        best_route = min(routes, key=lambda tuple: tuple[0])
        return best_route[1]

        if best_route[0] == 0:
            return None

        path = []
        for key, value in enumerate(best_route[1]):
            if key == len(best_route[1]) - 1:
                break
            path = path + self._bfs(best_route[1][key], best_route[1][key + 1])
        return path

def optimal_vacuuminator(world):
    r = Robot(world)
    return r.clean()


test_case_2 = [
    ['E', 'D', 'E', 'E', 'D'],
    ['W', 'W', 'X', 'E', 'E'],
    ['E', 'E', 'W', 'E', 'E'],
    ['E', 'D', 'E', 'E', 'E']
]
test_case_3 = [
    ['X', 'D', 'E', 'D', 'E'],
    ['E', 'D', 'E', 'D', 'E'],
    ['D', 'E', 'D', 'E', 'D'],
    ['E', 'D', 'E', 'D', 'E'],
    ['D', 'E', 'D', 'E', 'D']
]
'''
 X  D1  D2  D3
X [[0. 2. 1. 5.]
D1 [2. 0. 3. 7.]
D2 [1. 3. 0. 4.]
D3 [5. 7. 4. 0.]]
 '''

# print(optimal_vacuuminator(test_case_2))