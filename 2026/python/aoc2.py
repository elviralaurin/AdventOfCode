ORDER = ['r', 'o', 'y', 'g', 'b', 'v']
OPTIMAL_ORDER = ['r', 'v', 'b', 'g', 'y', 'o']

INPUT_FILE = '../input/aoc2_input.txt'

def main():
    print(task1())
    print(task2())

def task1():
    with open(INPUT_FILE, 'r') as input_file:
        current_pos = 'r'
        next_pos = input_file.read(1)
        distance = 0
        while next_pos and next_pos != '\n':
            distance += distance_between(current_pos, next_pos)
            current_pos = next_pos
            next_pos = input_file.read(1)
    return distance

def task2():
    with open(INPUT_FILE, 'r') as input_file:
        content = list(input_file.read().strip())
        content = sorted(content, key=lambda waypoint: OPTIMAL_ORDER.index(waypoint))

        current_pos = 'r'
        distance = 0
        for waypoint in content:
            distance += distance_between(current_pos, waypoint)
            current_pos = waypoint

    return distance

def distance_between(point1, point2):
    if point1 == point2:
        return 6
    if ORDER.index(point1) > ORDER.index(point2):
        return (6 - ORDER.index(point1)) + ORDER.index(point2)
    return ORDER.index(point2) - ORDER.index(point1)

if __name__ == '__main__':
    main()