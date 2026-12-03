# https://adventofcode.com/2026/day/1

### PUZZLE 1 ###
# Find the three most common numbers in ids. The answer to the puzzle is their product.

# Puzzle input
INPUT_FILE = 'aoc1_input.txt'

with open(INPUT_FILE, 'r') as file:
    ids = file.readlines()
    ids = [int(id) for id in ids]

# Init list like
# [
#   [id1, occurrences_of_id1],
#   [id2, occurrences_of_id2],
#   ...,
#   [idn, occurrences_of_idn],
# ]
occurr = [[i, 0] for i in range(1000)]

# Count occurrences of each number
for i in range(0, len(ids)):
    occurr[ids[i]][1] += 1

# Sort list in descending order to find the three most common numbers
occurr = sorted(occurr, key=lambda x: x[1], reverse=True)

res = occurr[0][0] * occurr[1][0] * occurr[2][0]

print("Puzzle 1: " + str(res))

### PUZZLE 2 ###
# Find the three least common numbers in ids. The answer to the puzzle is their product.

# Puzzle input
ids2 = ids

# Same structure as occurr
occurr2 = [[i, 0] for i in range(1000)]

# Count occurrences
for i in range(0, len(ids2)):
    occurr2[ids2[i]][1] += 1

# Sort list in ascending order (opposite of last time)
occurr2 = sorted(occurr2, key=lambda x: x[1], reverse=False)

# Find and mark the first nonzero item in the list of occurrences
first_nonzero = 0
while occurr2[first_nonzero][1] == 0:
    first_nonzero += 1

# Now first_nonzero is the index of the first nonzero item in the list of occurrences ("nonzero" = occurs at least once in the list)

res2 = occurr2[first_nonzero][0] * occurr2[first_nonzero + 1][0] * occurr2[first_nonzero + 2][0]

print("Puzzle 2: " + str(res2))