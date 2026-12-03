import re 
from pprint import pprint as pp
from pathlib import Path

input = """p=0,4 v=3,-3
p=6,3 v=-1,-3
p=10,3 v=-1,2
p=2,0 v=2,-1
p=0,0 v=1,3
p=3,0 v=-2,-2
p=7,6 v=-1,-3
p=3,0 v=-1,-2
p=9,3 v=2,3
p=7,3 v=-1,2
p=2,4 v=2,-3
p=9,5 v=-3,-3
"""

def get_file_as_str(path='input.txt'):
    p = Path(__file__).with_name(path)

    with p.open("r") as f:
        file = f.read()
        
    return file

input = get_file_as_str()

def generate_grid(wide, tall):
    grid = []
    for _ in range(tall):
        row = []
        for _ in range(wide):
            row.append(0)
        grid.append(row)
    return grid
            

def get_robots():
    robots = {}
    for i, l in enumerate(input.split("\n")):
        m = re.match("p=(.+) v=(.+)", l)
        if not m:
            continue
        px, py = (int(x) for x in m.group(1).split(","))
        vx, vy = (int(x) for x in m.group(2).split(","))
        robots[i] = {
            "p": (px, py),
            "v": (vx, vy),
        }    
    return robots

def simulate(robots, grid):
    # initial
    for r, specs in robots.items():
        grid[specs["p"][1]][specs["p"][0]] += 1
        
    for i in range(5000):
        print(i)
        for r, specs in robots.items():
            grid[specs["p"][1]][specs["p"][0]] -= 1
            
            new_px = (specs["p"][0] + specs["v"][0]) % len(grid[0])
            new_py = (specs["p"][1] + specs["v"][1]) % len(grid)            
            grid[new_py][new_px] += 1            
            
            specs["p"] = new_px, new_py
            
            # if grid[0][len(grid[0])//2] and grid[1][len(grid[0])//2-1] and grid[1][len(grid[0])//2+1]:# = "X":#:and grid[1][len(grid[0])//2+1] and grid[2][len(grid[0])//2-2] and grid[2][len(grid[0])//2+2]:
            #     for r in grid:asdasd
            #         print(r)
            #     print()
            # else:
            #     print(i)
            #grid[0][len(grid[0])//2] = "X"
            ##grid[1][len(grid[0])//2-1] = "X"
            #grid[1][len(grid[0])//2+1] = "X"
            #print()         
        #print(grid)
    return grid #pp(grid)
    
def split_by_quadrant(grid):
    mid_x = len(grid) // 2
    mid_y = len(grid[0]) // 2
    quads = [[], [], [], []]
    
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if i == mid_x or j == mid_y:
                grid[i][j] = -1
    
    for i in range(len(grid)//2):
        sl = grid[i][:grid[i].index(-1)]
        if sl:
            quads[0].append(sl)
        #print()
        
    for i in range(len(grid)//2, len(grid)):
        sl = grid[i][:grid[i].index(-1)]
        if sl:
            quads[1].append(sl)
            
    for i in range(len(grid)//2):
        sl = grid[i][grid[i].index(-1)+1:]
        if sl:
            quads[2].append(sl)
            
    for i in range(len(grid)//2+1, len(grid)):
        sl = grid[i][grid[i].index(-1)+1:]
        if sl:
            quads[3].append(sl)
            
    return quads

def calc_safety_factor(quads):
    safety_factor = 0
    for q in quads:
        quad_sum = 0
        for r in q:
            quad_sum += sum(r)
        if not safety_factor:
            safety_factor = quad_sum
        else:
            safety_factor *= quad_sum
    print(safety_factor)
   
def search_tree(grid):
    for i in range(len(grid)-3):
        for j in range(len(grid[0])):
            if grid[i][j] and grid[i+1][j] and grid[i+2][j]:
                for r in grid:
                    print(r)
            #grid[i][j] = "X"
            #grid[i+1][j] = "X"
            #print()
            #if grid[i][j] and  grid[i][j]
            
if __name__ == '__main__':
    robots = get_robots()
    grid = generate_grid(101, 103)
    #grid = generate_grid(11, 7)
    grid = simulate(robots, grid)
    search_tree(grid)
    #quads = split_by_quadrant(grid)
    #calc_safety_factor(quads)
    