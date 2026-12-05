from itertools import cycle

program = "obbvb"

distances = []
distance = 0
program_i = 0
wps = "roygbv" 
while program_i < len(program):
    ins = program[program_i]
    for wp in cycle(wps):
        if ins != wp:
            distance += 1
            continue
        elif wp == wps[0]:
            distance += 3
            ##wps = "".join(
            #    wps[wps.index(wp):] + wps[:wps.index(wp)]
            #)
            continue
        program_i += 1
        wps = "".join(
            wps[wps.index(wp):] + wps[:wps.index(wp)]
        )
        print(f"Traveled a distance of {distance} till {ins}")
        print(f"Pointing to {wps[0]}")
        distances.append(distance)
        distance = 0
        break
        
        #ins = program[program_i]
        #continue
print(distance)
        