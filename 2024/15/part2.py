input = """##############
##......##..##
##..........##
##....[][]@.##
##....[]....##
##..........##
##############

<vv<<^^<<^^"""

from pathlib import Path

def get_file_as_str(path='input.txt'):
    p = Path(__file__).with_name(path)

    with p.open("r") as f:
        file = f.read()
        
    return file

#input = get_file_as_str()


def find_robot(map):
    for i, row in enumerate(map):
        if "@" in row:
            return i, row.index("@")

def transpose(input):
    t = []    
    for i in range(len(input)):
        row = []
        for j in range(len(input[0])):
            row.append(input[j][i])
        t.append(row)    
    return t
    
def _is_there_space_at_left(row):
    r = row.index("@")
    while row[r] != '#':
        if row[r] == '.':
            return True
        r -= 1
    return False

def _is_there_space_at_right(row):
    r = row.index("@")
    while row[r] != '#':
        if row[r] == '.':
            return True
        r += 1
    return False

def _is_there_space_at_top(col_from_bottom):
    r = col_from_bottom.index("@")
    while col_from_bottom[r] != '#':
        if col_from_bottom[r] == '.':
            return True
        r += 1
    return False

def _is_there_space_at_bottom(col_from_top):
    r = col_from_top.index("@")
    while col_from_top[r] != '#':
        if col_from_top[r] == '.':
            return True
        r += 1
    return False

def _move_left(robot_pos, map):
    """
    map(y, x)
    """
    left = map[robot_pos[0]][robot_pos[1] - 1]
    if left == "#":
        return robot_pos[0], robot_pos[1]
    else:
        row = map[robot_pos[0]]
        if "O" in row or "[" in row or "]" in row:            
            if not _is_there_space_at_left(row):
                return robot_pos[0], robot_pos[1]
        
        if left == "O":
            if "." in map[robot_pos[0]][:robot_pos[1]]:
                rr = list(reversed(map[robot_pos[0]]))
                space = map[robot_pos[0]].index("@") - rr[rr.index("@"):].index(".")
                map[robot_pos[0]][space] = "O"
                map[robot_pos[0]][robot_pos[1] - 1] = "@"
                map[robot_pos[0]][robot_pos[1]] = "."
                return (robot_pos[0], robot_pos[1] - 1)
            else:
                return robot_pos[0], robot_pos[1]
        else:
            map[robot_pos[0]][robot_pos[1] - 1] = "@"
            map[robot_pos[0]][robot_pos[1]] = "."
            return robot_pos[0], robot_pos[1] - 1
        
def _move_right(robot_pos, map):
    right = map[robot_pos[0]][robot_pos[1] + 1] 
    if right == "#":
        return robot_pos[0], robot_pos[1]
    else:
        row = map[robot_pos[0]]       
        if "O" in row:
            
            if not _is_there_space_at_right(row):
                return robot_pos[0], robot_pos[1]
            
        if right == "O":
            if "." in map[robot_pos[0]][robot_pos[1]:]:
                space = map[robot_pos[0]][robot_pos[1]:].index(".")
                map[robot_pos[0]][robot_pos[1] + space] = "O"
                map[robot_pos[0]][robot_pos[1] + 1] = "@"
                map[robot_pos[0]][robot_pos[1]] = "."
                return (robot_pos[0], robot_pos[1] + 1)
            else:
                return robot_pos[0], robot_pos[1]
        else:
            map[robot_pos[0]][robot_pos[1] + 1] = "@"
            map[robot_pos[0]][robot_pos[1]] = "."
            return (robot_pos[0], robot_pos[1] + 1)

def _move_up(robot_pos, map):
    t = transpose(map)
    up = map[robot_pos[0] - 1][robot_pos[1]]
    if up == "#":
        return robot_pos[0], robot_pos[1]
    else:
        col_from_top = t[robot_pos[1]]
        col_from_bottom = list(reversed(col_from_top))
        if "O" in col_from_top:
            if not _is_there_space_at_top(col_from_bottom):                
                return robot_pos[0], robot_pos[1]
        
        if up == "O":
            if "." in t[robot_pos[1]][:robot_pos[0]]:
                
                space = col_from_bottom[col_from_bottom.index("@"):].index(".")
                new_y = robot_pos[0] - space
                map[new_y][robot_pos[1]] = "O"
                map[robot_pos[0] - 1][robot_pos[1]] = "@"
                map[robot_pos[0]][robot_pos[1]] = "."
                return robot_pos[0] - 1, robot_pos[1]
            else:
                return robot_pos[0], robot_pos[1]
        else:
            map[robot_pos[0]-1][robot_pos[1]] = "@"
            map[robot_pos[0]][robot_pos[1]] = "."
            return (robot_pos[0]-1, robot_pos[1])

def _move_down(robot_pos, map):
    t = transpose(map)
    down = map[robot_pos[0] + 1][robot_pos[1]]
    if down == "#":
        return robot_pos[0], robot_pos[1]
    else:
        col_from_top = t[robot_pos[1]]
        if "O" in col_from_top:
            if not _is_there_space_at_bottom(col_from_top):
               return robot_pos[0], robot_pos[1]        
        
        if down == "O":
            if "." in t[robot_pos[1]][robot_pos[0]:]:
                space = t[robot_pos[1]][robot_pos[0]:].index(".")
                map[robot_pos[0] + space][robot_pos[1]] = "O"
                map[robot_pos[0] + 1][robot_pos[1]] = "@"
                map[robot_pos[0]][robot_pos[1]] = "."
                return robot_pos[0] + 1, robot_pos[1]
            else:
                return robot_pos[0], robot_pos[1]
        else:
            map[robot_pos[0] + 1][robot_pos[1]] = "@"
            map[robot_pos[0]][robot_pos[1]] = "."
            return (robot_pos[0] + 1, robot_pos[1])
    
def move_robot(robot_pos, map, directions):
    for d in directions:
        if d == "<":            
            robot_pos = _move_left(robot_pos, map)
        elif d == "^":
            robot_pos = _move_up(robot_pos, map)
        elif d == ">":
            robot_pos = _move_right(robot_pos, map)
        elif d == "v":
            robot_pos = _move_down(robot_pos, map)

def map_as_list_of_lists(map):
    new_map = []
    for row in map:
        new_row = []
        for c in row:
            new_row.append(c)
        new_map.append(new_row)
    return new_map

def find_boxes(map):
    coords = []
    for i in range(len(map)):
        for j in range(len(map[0])):
            if map[i][j] == "O":
                coords.append((i, j))
                print(f"{(i, j)}")
    return coords

def answer(coords):
    answer = 0
    for c in coords:
        answer += 100 * c[0] + c[1]
    print(answer)
    
if __name__ == '__main__':
    rows = input.split("\n")
    map = rows[:-2]
    directions = rows[-1]
    robot_pos = find_robot(map)    
    map = map_as_list_of_lists(map)
    move_robot(robot_pos, map, directions)
    coords = find_boxes(map)
    answer(coords)