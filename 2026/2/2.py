from pathlib import Path

file_path = Path(__file__).with_name("input.txt")
with file_path.open() as file:
    program = file.read()

def part1(program):
    from itertools import cycle
    distance = 0
    wps = "roygbv"
    for ins in program:
        for wp in cycle(wps):
            if ins != wp:
                distance += 1
                continue
            elif wp == wps[0]:
                distance += 6
            wps = "".join(
                wps[wps.index(wp):] + wps[:wps.index(wp)]
            )
            break
    return distance

def part2(program):
    wps_weighted = "oygbvr"

    _new_program = [
        w
        for w in wps_weighted[::-1]
        for _ in range(program.count(w))
        if w in program
    ]
 
    new_program = "".join(_new_program)
    return part1(new_program)


print(part2(program))
