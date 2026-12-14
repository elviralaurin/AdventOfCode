import math
from colorama import Fore, Back, Style

INPUT_FILE = '../input/aoc3_input.txt'
INPUT_FILE_TEST = '../input/aoc3_input_test.txt'

def main():
    # print_map(get_map(INPUT_FILE_TEST))
    # print(task1())
    print(task2())

def get_map(file_name):
    with open(file_name, 'r') as file:
        all_lines = file.readlines()
        tree_map = [[] for _ in range(len(all_lines))]
        for i, line in enumerate(all_lines):
            tree_map[i] = list(line.strip())

    return tree_map

def count_squares(tree_map):
    count = 0
    
    for row in range(len(tree_map)):
        for col in range(len(tree_map[0])):
            if tree_map[row][col] == "#":
                this_square = get_square_from(tree_map, row, col)
                if len(this_square) > 1:
                    count += count_squares_right(this_square)
    return count

def count_squares_right(tree_map):
    count = 0
    for diag_index in range(1, len(tree_map)):
        if tree_map[0][0] == '#' and tree_map[0][diag_index] == '#' and tree_map[diag_index][0] == '#' and tree_map[diag_index][diag_index] == "#":
            count += 1
    return count

def print_color(tree_map):
    for line in tree_map:
        for char in line:
            if char == '#':
                print(Fore.GREEN + char, end='')
            else:
                print(Fore.RED + char, end='')
            print(Style.RESET_ALL, end='')
        print()

def print_map(tree_map):
    for line in tree_map:
        print("".join(line))

def print_coords(row, col):
    print('(' + str(row) + ', ' + str(col) + ')')

def get_coords(row, col):
    return '(' + str(row) + ', ' + str(col) + ')'

def get_coords(row_col_tuple):
    return '(' + str(row_col_tuple[0]) + ', ' + str(row_col_tuple[1]) + ')'

def get_square_from(tree_map, row, col):
    height = len(tree_map) - row
    width = len(tree_map[0]) - col

    square = [sublist[col:col+height] for sublist in tree_map[row:row+width]]

    return square

def get_perimeter_length(tree_map):
    return 4 * len(tree_map) - 3

def count_squares_tilted(tree_map):
    side_length = len(tree_map)

    found_squares = {}

    for row in range(side_length):
        for col in range(side_length):
            if tree_map[row][col] == '#':
                for offset in range(side_length):
                    for diag_index in range(1, side_length):
                        corners = [(row, col),
                            (row, col + offset + diag_index),
                            (row + offset + diag_index, col),
                            (row + offset + diag_index, col + offset + diag_index)
                        ]
                        if row + offset + diag_index < side_length and col + offset + diag_index < side_length:
                            # check if this square has trees in all corners
                            if all([tree_map[r][c] == '#' for (r, c) in corners]):
                                found_squares[get_coords(corners[0]) + '' + get_coords(corners[1]) + '' + get_coords(corners[2]) + '' + get_coords(corners[3])] = 1

    print_map(tree_map)
    print(found_squares)
    return len(found_squares.keys())

def task1():
    tree_map = get_map(INPUT_FILE)
    # print_map(get_square_from(tree_map, 136, 125))
    return count_squares(tree_map)

def task2():
    tree_map = get_map(INPUT_FILE_TEST)
    return count_squares_tilted(tree_map)

if __name__ == '__main__':
    main()