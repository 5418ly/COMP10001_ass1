from itertools import permutations
def change_to_pos(world):
    number_world = []
    for i in range(0,len(world)):
        temp_list = []
        for j in range(0, len(world[i])):
            temp_list.append((i,j))
        number_world.append(temp_list)

    return(number_world)



from Assignment1Q5copy import Robot
def valid_input(in_val):
    r = Robot(in_val)
    return r._validate_input()

'''
def valid_input_list(in_val):
    if in_val == '':
        return False  # check if input is empty
    elif len(in_val) == 0:
        return False
    elif len(in_val[0]) == 0:
        return False
    elif in_val == None:
        return False
    elif len(in_val) == 1 and len(in_val[0]) == 1:
        return False  # check whether world is big enough
    elif isinstance(in_val, list):
        if all(isinstance(ele, list) for ele in in_val):  # check input in list
            for small_lists in in_val:
                if all(isinstance(letters, str) for letters in small_lists):
                    return True  # check if all element in list is a list
                else:
                    return False
        else:
            return False
    else:
        return False

def valid_input_letter(in_val):
    if in_val == '':
        return False  # check if input is empty
    elif len(in_val) == 1 and len(in_val[0]) == 1:
        return False  # check whether world is big enough
    elif isinstance(in_val, list):
        if all(isinstance(ele, list) for ele in in_val):  # check input in list
            for small_lists in in_val:
                if all(isinstance(letters, str) for letters in small_lists):
                    return True  # check if all element in list is a list
                else:
                    return False
        else:
            return False
    else:
        return False
'''

def cap(in_list):
    cap_list = [[x.upper() for x in a] for a in in_list]
    return cap_list


def find_x(world):  # locatre X
    for row in range(0, len(world)):  # Iterating through all world
        try:
            location = world[row].index('X')  # check all grid
            try:
                return (row, location)  # Return X location
            except ValueError:
                return None

        except ValueError:  # prevent x does not exist error
            pass


def create_adj(world):  # Breadth First Search(BFS)
    for i in range(0,len(world)):
        for j in range(0,len(world[i])):
            adj[world[i][j]] = []

            if 0 <= j-1 <= len(world[i])-1:
                adj[world[i][j]].append(world[i][j-1])
            if 0 <= j + 1 <= len(world[i]) - 1:
                adj[world[i][j]].append(world[i][j+1])
            if 0 <= i - 1 <= len(world)-1:
                adj[world[i][j]].append(world[i-1][j])
            if 0 <= i + 1 <= len(world) - 1:
                adj[world[i][j]].append(world[i+1][j])


def matrices(LeWorld):
    adj_matrix = []
    node_list = []
    INF = 9999
    for i in adj:
        node_list.append(i)

    for i in node_list:
        temp_list = []
        for j in node_list:
            if j in adj[i]:
                if LeWorld[j[0]][j[1]] == 'W' or LeWorld[i[0]][i[1]] == 'W':
                    temp_list.append(INF)
                else:
                    temp_list.append(1)
            else:
                temp_list.append(INF)
        adj_matrix.append(temp_list)


    for i in range(len(adj_matrix)):
            adj_matrix[i][i] = 0

    return adj_matrix


def floydWarshall(graph,nodes):


    dist = list(map(lambda i: list(map(lambda j: j, i)), graph))

    for k in range(nodes):

        # pick all vertices as source one by one
        for i in range(nodes):

            # Pick all vertices as destination for the
            # above picked source
            for j in range(nodes):

                # If vertex k is on the shortest path from
                # i to j, then update the value of dist[i][j]
                dist[i][j] = min(dist[i][j],
                                 dist[i][k] + dist[k][j]
                                 )
    return dist


def find_x(world):  # locatre X
    for row in range(0, len(world)):  # Iterating through all world
        try:
            location = world[row].index('X')  # check all grid
            try:
                return (row, location)  # Return X location
            except ValueError:
                return None

        except ValueError:  # prevent x does not exist error
            pass


def bfs(world):  # Breadth First Search(BFS)

    world = cap(world)

    queue = []
    visited = []  # Establishing basic requirements of BFS
    node_order = []
    depth = [0]

    x_location = find_x(world)  # Get X position
    if x_location is None:
        return None


    visited.append(x_location)  # enter x pos
    queue.append(x_location)  # To initiate BFS using X as root

    while queue:  # Run untill all nodes are visited

        node = queue.pop(0)  # Visit a node on the next depth
        node_order.append(world[node[0]][node[1]])  # prevent rechecking

        for i in [-1, 1]:  # Add the neighbouring
            if 0 <= node[1] + i <= len(world[node[0]]) - 1:  # Check node valid
                if (node[0], (node[1] + i)) not in visited:
                    y = abs(node[1] - x_location[1] + i)
                    x = abs(node[0] - x_location[0])
                    temp_length =  y + x
                    depth.append(temp_length)
                    queue.append((node[0], node[1] + i))
                    visited.append((node[0], node[1] + i))



        for i in [-1, 1]:  # search near neighbour
            if 0 <= node[0] + i <= len(world) - 1:  # if node in grid size
                if ((node[0] + i), node[1]) not in visited:
                    y = abs(node[1] - x_location[1])
                    x = abs(node[0] - x_location[0] + i)
                    temp_length =  y + x
                    depth.append(temp_length)
                    queue.append((node[0] + i, node[1]))
                    visited.append((node[0] + i, node[1]))
    return(node_order,visited)


def condense_matrix(world,path,or_world):

    location_list = []
    reference_list = []

    for i in range(len(or_world)):
        for j in range(len(or_world[0])):
            reference_list.append((i,j))


    for i in range(len(world[0])):
        if world[0][i] == 'D' or world[0][i] == 'X':
            location_list.append(world[1][i])

    matrix = []

    for i in location_list:
        matrix.append([])

    for i in location_list:
        for j in location_list:
            y = reference_list.index(i)
            x = reference_list.index(j)
            matrix[location_list.index(i)].append(path[y][x])

    return (matrix,location_list)

def prims(world,nodes, le_world):

    matrix = []
    reference_list = le_world


    mst = {}
    reachability = 1

    visited = []
    for i in world:
        visited.append(0)
    edges = 0
    visited[0] = True

    for i in range(len(world)):
        for j in range(len(world[0])):
            if world[i][j] == 9999:
                reachability = 0
                world[i][j] = 0
            else:
                pass




    while (edges < nodes - 1):
        minimum = 99999
        x = 0
        y = 0
        for i in range(nodes):
            if visited[i]:
                for j in range(nodes):
                    if ((not visited[j]) and world[i][j]):
                        # not in selected and there is an edge
                        if minimum > world[i][j]:
                            minimum = world[i][j]
                            x = i
                            y = j
        if reference_list[x] in mst:
            mst[reference_list[x]].append((reference_list[y],world[x][y]))
        else:
            mst[reference_list[x]] = [(reference_list[y],world[x][y])]
        visited[y] = True
        edges += 1

    for i in reference_list:
        matrix.append([])
        for j in reference_list:
            matrix[reference_list.index(i)].append(0)

    for i in mst:
        for j in mst[i]:

            matrix[reference_list.index(i)][reference_list.index(j[0])] = j[1]
            matrix[reference_list.index(j[0])][reference_list.index(i)] = j[1]



    return matrix


def eliminate_even(mst,le_world,path,original):
    reference_list = []
    odd_nodes = []


    for i in range(len(original)):
        for j in range(len(original[0])):
            reference_list.append((i,j))


    if len(mst[0]) % 2 == 0:
        for i in range(len(mst)):
            if (len(mst[i])-mst[i].count(0)) % 2 == 0 or (len(mst[i])-mst[i].count(0)) == (len(mst[i])):
                pass
            else:
                odd_nodes.append(le_world[i])
    else:
        for i in range(len(mst)):
            if (len(mst[i])-mst[i].count(0)) % 2 == 1 or (len(mst[i])-mst[i].count(0)) == (len(mst[i])):
                odd_nodes.append(le_world[i])
            else:
                 pass

    matrix = []

    for i in odd_nodes:
        matrix.append([])

    for i in odd_nodes:
        for j in odd_nodes:

            y = reference_list.index((i))


            x = reference_list.index((j))



            matrix[odd_nodes.index(i)].append(path[y][x])


    return (matrix,odd_nodes)


def bipartite(nodes,odd_graph):


    for i in range(len(odd_graph)):
            odd_graph[i][i] = 9999


    remaining_ops = []
    pair = {}
    paird_up = []
    for i in nodes:
        remaining_ops.append(i)
    while len(paird_up) != len(nodes):
        for i in range(len(remaining_ops)):
            if remaining_ops[i] not in paird_up:
                min_dist = min(odd_graph[i])
                min_location = odd_graph[i].index(min_dist)
                if remaining_ops[min_location] not in paird_up:
                    pair[remaining_ops[i]] = (remaining_ops[min_location],min_dist)
                    paird_up.append(remaining_ops[i])
                    paird_up.append(remaining_ops[min_location])
                    break
                else:
                    odd_graph[i][min_location] = 9999


    return pair


def merge_bi_mst(bipartite,mst,le_world):
    reference_list = le_world


    for i in bipartite:

        loc_start = reference_list.index(i)
        loc_end = reference_list.index(bipartite[i][0])

        mst[loc_start][loc_end] = bipartite[i][1]
        mst[loc_end][loc_start] = bipartite[i][1]



from Assignment1Q5copy import Robot

def path_return(mst, start, le_world, actual_world,dirt_list):
    r = Robot(actual_world)
    return r.clean()
'''
def path_return(mst, start, le_world, actual_world, dirt_list):
    n = len(mst)

    x_loc = find_x(actual_world)

    x_colume = dirt_list.index(x_loc)

    accessbility = []

    check = 1

    for i in range(n):
        accessbility.append([])

    for i in range(len(mst)):
        for j in range(len(mst[0])):
            if mst[i][j] != 0:
                accessbility[i].append(1)
            else:
                accessbility[i].append(0)
    for i in range(len(accessbility)):
        if sum(accessbility[i]) != 0:
            accessbility[i][x_colume] = 1
        else:
            check = 0

    for i in range(len(accessbility[0])):
        if check != 0:
            accessbility[x_colume][i] = 1

    start_point = le_world.index(start)

    return_path = []
    stack = []
    path = []
    current = start_point


    while len(stack) > 0 or sum(accessbility[current]) != 0:
        if sum(accessbility[current]) == 0:
            path.append(current)
            current = stack.pop()
        else:
            for i in range(n):
                if accessbility[current][i] == 1:
                    stack.append(current)
                    accessbility[current][i] = 0
                    accessbility[i][current] = 0
                    current = i
                    break
    visited = []

    for element in path:
        if dirt_list[element] in visited:
            pass
        else:
            return_path.append(dirt_list[element])
            visited.append(dirt_list[element])

    return return_path

'''

def count_dirt(tup):
    return tup[0].count('D') + tup[0].count('X')

def count_total_grid(matrix):

    return len(matrix) * len(matrix[0])


def astar(start,end,world):
    """Create relaxed edges"""
    f_matrix = []
    parent={}
    for i in range(len(world)):
        f_matrix.append([])
    for i in range(len(world)):
        for j in range(len(world[0])):
            if world[i][j] != 'W':
                #[check state, F,G,wall]
                f_matrix[i].append([0,9999,9999,0])
            else:
                f_matrix[i].append([0, 9999, 9999, 1])

    f_matrix[start[0]][start[1]][2]=0

    current = start
    while current != end:
        for i in [-1,1]: # y-axis change
            old_g = f_matrix[current[0]][current[1]][2]
            if 0 <= current[0] + i <= len(world)-1:
                new_node = (current[0] + i,current[1])
                if new_node == start or f_matrix[new_node[0]][new_node[1]][3] == 1 or f_matrix[new_node[0]][new_node[1]][0] == 1:
                    pass
                else:
                    G = old_g + (current[0]- new_node[0])**2 + (current[1]-new_node[1])**2
                    H = old_g + (end[0]-new_node[0])**2 + (end[1]-new_node[1])**2
                    F = H + G
                    parent[new_node] = current
                    if F < f_matrix[new_node[0]][new_node[1]][1]:
                        f_matrix[new_node[0]][new_node[1]][1] = F
                        f_matrix[new_node[0]][new_node[1]][2] = G
                        parent[new_node]=current
                    else:
                        pass
            else:
                pass

            if 0 <= current[1] + i <= len(world[0])-1:
                new_node = (current[0],current[1] + i )
                if new_node == start or f_matrix[new_node[0]][new_node[1]][3] == 1 or f_matrix[new_node[0]][new_node[1]][0] == 1:
                    pass
                else:
                    G = old_g + (current[0]-new_node[0])**2 + (current[1]-new_node[1])**2
                    H = (end[0]-new_node[0])**2 + (end[1]-new_node[1])**2
                    F = H + G
                    parent[new_node] = current
                    if F < f_matrix[new_node[0]][new_node[1]][1]:
                        f_matrix[new_node[0]][new_node[1]][1] = F
                        f_matrix[new_node[0]][new_node[1]][2] = G
                        parent[new_node] = current
                    else:
                        pass
            else:
                pass

        unvisited = []
        unvisited_loc = []
        for i in range(len(f_matrix)):
            for j in range(len(f_matrix[i])):
                if f_matrix[i][j] != [0,9999,9999,1] and f_matrix[i][j][0] != 1 and f_matrix[i][j] != [0,9999,9999,0] and f_matrix[i][j] != [0,9999,0,0]:
                    unvisited .append(f_matrix[i][j])
                    unvisited_loc.append((i,j))

        min_f = sorted(unvisited, key=lambda x:x[1])[0]
        current_pos = unvisited.index(min_f)
        current = unvisited_loc[current_pos]
        f_matrix[current[0]][current[1]][0] = 1

    path = []
    path.append(end)
    parent_node = 0
    while parent_node != start:
        try:
            parent_node = parent[path[-1]]
            path.append(parent_node)
        except KeyError:
            pass






    return path





adj = {}


def optimal_vacuuminator(world):
    if not valid_input(world):
        return None

    world = cap(world)
    position_matrix = change_to_pos(world)
    create_adj(position_matrix)
    adj_matrix = matrices(world)
    total_size = count_total_grid(world)
    floyd = floydWarshall(adj_matrix,total_size)


    actual_num_dirt = bfs(world)[0].count('D')

    dirts = bfs(world)

    condensed = condense_matrix(dirts, floyd ,world)[0]

    dirt_list = condense_matrix(dirts, floyd ,world)[1]



    dirt_no = count_dirt(dirts)




    min_span_tree = prims(condensed,dirt_no,dirt_list)



    odd_graph = eliminate_even(min_span_tree,dirt_list,floyd,world)[0]


    odd_list = eliminate_even(min_span_tree,dirt_list,floyd,world)[1]



    pair = bipartite(odd_list,odd_graph)

    merge_bi_mst(pair,min_span_tree,dirt_list)



    x_loc = find_x(world)


    dirt_cycle = path_return(min_span_tree,x_loc,dirt_list,world,dirt_list)


    if len(dirt_cycle) == 0:
        if bfs(world)[0].count('D') == 0:
            return []
        else:
            return None
    else:
        pass

    dirt_cycle.remove(x_loc)

    perm = permutations(dirt_cycle)


    # for i in perm:
    #     print(i)

    perm_list = []




    print('INFO:','LEN trigg', len(dirt_cycle), actual_num_dirt)
    if len(dirt_cycle) != actual_num_dirt:
        return None
    else:
        pass
    print('INFO:','LEN dect end')


    for i in perm:
        perm_list.append(i)

    for i in range(len(perm_list)):
        perm_list[i] = (x_loc,) + perm_list[i]


    move_perm = []
    for i in perm_list:
        temp_list = []
        for j in range(len(i)-1):
            a = astar(i[j], i[j + 1], world)
            a.reverse()
            temp_list.append(a)
        move_perm.append(temp_list)


    combined_moves = []
    for j in move_perm:
        total_move = []
        for i in j:
            total_move += i
        combined_moves.append(total_move)

    move_dist = []
    for i in combined_moves:
        move_dist.append(len(i))

    min_dist = min(move_dist)
    min_dist_loc = move_dist.index(min_dist)
    min_moves = move_perm[min_dist_loc]


    total_move = []
    for i in min_moves:
        total_move += i


    simplified_move = []
    for  i in range(len(total_move)-1):
        simplified_move.append(((total_move[i+1][0] - total_move[i][0]),(total_move[i+1][1] - total_move[i][1])))

    final_move = []

    for i in simplified_move:
        if i == (0,-1):
            final_move.append('l')
        elif i == (0,1):
            final_move.append('r')
        elif i == (-1,0):
            final_move.append('u')
        elif i == (1,0):
            final_move.append('d')
        else:
            pass
    
    print('INFO:',final_move)
    if final_move == []:
        return None
    else:
        return final_move

'''
print('Execute case 2')
case = [
        ['E', 'D', 'E', 'E', 'E'],
        ['W', 'W', 'X', 'D', 'E'],
        ['E', 'E', 'W', 'E', 'E'],
        ['E', 'D', 'E', 'E', 'E']
        ]

print(optimal_vacuuminator(case))
print('Execute case 2 end')
'''

#
#
#
# def testing(func):
#     tests = {
#         'example_1': [
#             ['E', 'D'],
#             ['E', 'E'],
#             ['E', 'X']
#         ],
#         'example_2': [
#             ['D', 'D'],
#             ['E', 'E'],
#             ['E', 'X']
#         ],
#         'example_3': [
#             ['E', 'D', 'E'],
#             ['X', 'D', 'E'],
#             ['E', 'D', 'E']
#         ],
#         'example_4': [
#             ['E', 'D', 'D'],
#             ['D', 'E', 'E'],
#             ['D', 'E', 'X']
#         ],
#         'case_1': [
#             ['E', 'D', 'E'],
#             ['D', 'X', 'D'],
#             ['E', 'D', 'E']
#         ],
#         'case_2': [
#             ['E', 'D', 'E', 'E', 'E'],
#             ['W', 'W', 'X', 'D', 'E'],
#             ['E', 'E', 'W', 'E', 'E'],
#             ['E', 'D', 'E', 'E', 'E']
#         ],
#         'case_3': [
#             ['E', 'W', 'D', 'E', 'E'],
#             ['E', 'E', 'X', 'W', 'E'],
#             ['E', 'E', 'W', 'D', 'E'],
#             ['D', 'W', 'E', 'E', 'E']
#         ],
#         'case_4': [
#             ['E', 'E', 'E', 'E', 'E'],
#             ['E', 'D', 'E', 'D', 'E'],
#             ['D', 'E', 'X', 'E', 'D'],
#             ['E', 'E', 'D', 'E', 'E'],
#             ['E', 'E', 'E', 'E', 'E']
#         ],
#         'case_5': [
#             ['E', 'E', 'E', 'D', 'E', 'E', 'E'],
#             ['E', 'D', 'W', 'E', 'E', 'D', 'E'],
#             ['E', 'E', 'W', 'X', 'W', 'E', 'E'],
#             ['E', 'D', 'W', 'D', 'W', 'D', 'E'],
#             ['E', 'E', 'E', 'E', 'E', 'E', 'E']
#         ],
#         'strange1': [
#
#         ],
#         'strange2': [
#             []
#         ],
#         'strange3': [
#             ['X']
#         ],
#         'strange4': [
#             ['E']
#         ],
#         'strange5': None
#     }
#
#     for name, test in tests.items():
#         print(name, 'passed, returns:', func(test))
#
# testing(optimal_vacuuminator)
#
#
#
