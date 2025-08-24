import Assignment1Q5 as comparision
# Import your func here:
# from filename import yourfunc as test_func
# from Assignment1Q5 import optimal_vacuuminator as test_func
from BruteForce import optimal_vacuuminator as test_func

def automated_test(func):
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

    expected = {
        'example_1': ['u','u'],
        'example_2': ['u', 'u', 'l'],
        'example_3': ['u', 'r', 'd', 'd'],
        'example_4': ['u', 'u', 'l', 'd', 'l', 'd'],
        'case_1': ['u', 'd', 'l', 'r', 'r', 'd', 'l'],
        'case_2': ['u', 'l', 'r', 'd', 'r', 'd', 'd', 'l', 'l'],
        'case_3': ['l', 'd', 'l', 'd', 'u', 'u', 'r', 'r', 'u', 'r', 'r', 'd', 'd', 'l'],
        'case_4': ['d', 'u', 'l', 'l', 'u', 'r', 'r', 'r', 'd', 'r'],
        'case_5': ['d', 'd', 'l', 'l', 'u', 'u', 'u', 'u', 'r', 'r', 'd', 'r', 'r', 'd', 'd'],
        'strange1': None,
        'strange2': None,
        'strange3': None,
        'strange4': None,
        'strange5': None
    }

    for name, test in tests.items():
        try:
            return_val = func(test)
            if (return_val == None) or (expected[name] == None):
                assert return_val == expected[name]
            else:
                assert len(return_val) == len(expected[name])
        #except AssertionError:
        except:
            print(name,'failed, your function returned: ',return_val)
            print('It meant to return:',expected[name])
        else:
            print(name, 'passed, return val:',return_val)

automated_test(test_func)

