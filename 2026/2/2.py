from itertools import cycle

program = "obbvb"

distances = []
distance = 0
program_i = 0
iterations = 0
wps = "roygbv" 
cycles = 0
left_behind = []
while program_i < len(program):
    ins = program[program_i]
    for wp in cycle(wps):
        cycles += 1
        if ins != wp:
            distance += 1
            left_behind.append(wp)
            continue
        elif wp == wps[0]:
            distance += 3 * (cycles % len(wps) + 1)
            print(f"Traveled a distance of {distance} till {ins}")
            print(f"Pointing to {wps[0]}")
            distances.append(distance)
            distance = 0
            program_i += 1
            left_behind.append(wp)
            break
        program_i += 1
        wps = "".join(
            wps[wps.index(wp):] + wps[:wps.index(wp)]
        )
        print(f"Traveled a distance of {distance} till {ins}")
        print(f"Pointing to {wps[0]}")
        print(f"Left behind: {left_behind}")
        distances.append(distance)
        distance = 0
        left_behind.append(wp)
        break
        
        #ins = program[program_i]
        #continue
print(sum(distances))
        