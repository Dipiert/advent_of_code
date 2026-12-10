from pathlib import Path

forest = """
#...#
.....
.....
.....
#...#
"""

file_path = Path(__file__).with_name("input.txt")
with file_path.open() as file:
    forest = file.read()

def part1(forest):
    print(forest)
    #size = 2
    #while size < forest:

print(part1(forest))
