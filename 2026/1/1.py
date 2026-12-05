from collections import Counter
import math

with open("sample.txt") as f:
    lns = f.read().splitlines()
 
def part1(lns):
    res = math.prod(
        [
            int(mc)
            for mc, _ in Counter(lns).most_common(3)
        ]
    )
    print(res)

def part2(lns):
    res = math.prod(
        [
            int(mc)
            for mc, _ in Counter(lns).most_common()[::-1][:3]
        ]
    )
    print(res)

part2(lns)
