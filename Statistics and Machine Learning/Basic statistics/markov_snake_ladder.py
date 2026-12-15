import sys


def expected_rolls(probabilities, jumps):
    transitions = [[] for _ in range(100)]

    for square in range(1, 100):
        for face, probability in enumerate(probabilities, start=1):
            if probability == 0:
                continue

            landing = square + face
            if landing > 100:
                destination = square
            else:
                destination = jumps.get(landing, landing)

            transitions[square].append((destination, probability))

    active = [0.0] * 101
    active[1] = 1.0
    finished_probability = 0.0
    weighted_rolls = 0.0

    for roll in range(1, 1001):
        next_active = [0.0] * 101

        for square in range(1, 100):
            square_probability = active[square]
            if square_probability == 0:
                continue

            for destination, probability in transitions[square]:
                next_active[destination] += square_probability * probability

        # Square 100 is excluded from future transitions.
        finished_this_roll = next_active[100]
        finished_probability += finished_this_roll
        weighted_rolls += roll * finished_this_roll
        active = next_active

    if finished_probability == 0:
        return 0

    return round(weighted_rolls / finished_probability)


def main():
    read_line = sys.stdin.buffer.readline
    test_count = int(read_line())

    for _ in range(test_count):
        probabilities = list(map(float, read_line().split(b",")))
        read_line()  # Ladder and snake counts

        jumps = {}
        for _ in range(2):
            for pair in read_line().split():
                start, end = map(int, pair.split(b","))
                jumps[start] = end

        print(expected_rolls(probabilities, jumps))


if __name__ == "__main__":
    main()