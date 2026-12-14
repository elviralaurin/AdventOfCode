INPUT_PATH = "../input/aoc12_input_test.txt"
ROOM_SIDE_LENGTH = 5

def main():
    print(task1())

def task1():
    rooms = dict()

    with open(INPUT_PATH, "r") as file:
        all_lines = file.readlines()
        for i, line in enumerate(all_lines):
            if "Room" in line:
                room_name = line[-4]
                rooms[room_name] = [l.strip() for l in all_lines[i+2:i+2+ROOM_SIDE_LENGTH]]

    print(rooms)

if __name__ == "__main__":
    main()