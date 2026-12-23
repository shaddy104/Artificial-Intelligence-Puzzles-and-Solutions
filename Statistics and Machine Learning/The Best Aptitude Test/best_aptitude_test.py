import sys
from math import sqrt


def ranks(scores):
    order = sorted(range(len(scores)), key=scores.__getitem__)
    result = [0.0] * len(scores)

    start = 0
    while start < len(order):
        end = start + 1
        while end < len(order) and scores[order[end]] == scores[order[start]]:
            end += 1

        # The tied positions have ranks start + 1 through end.
        average_rank = (start + 1 + end) / 2
        for position in range(start, end):
            result[order[position]] = average_rank
        start = end

    return result


def rank_correlation(first, second):
    mean_rank = (len(first) + 1) / 2
    cross_product = first_squares = second_squares = 0.0

    for first_rank, second_rank in zip(first, second):
        x = first_rank - mean_rank
        y = second_rank - mean_rank
        cross_product += x * y
        first_squares += x * x
        second_squares += y * y

    if first_squares == 0 or second_squares == 0:
        return float("-inf")

    return cross_product / sqrt(first_squares * second_squares)


def main():
    read_line = sys.stdin.buffer.readline
    test_cases = int(read_line())

    for _ in range(test_cases):
        read_line()  # Number of students
        gpa_ranks = ranks(list(map(float, read_line().split())))

        correlations = []
        for _ in range(5):
            test_scores = list(map(float, read_line().split()))
            correlations.append(rank_correlation(gpa_ranks, ranks(test_scores)))

        best_test = max(range(5), key=correlations.__getitem__)
        print(best_test + 1)


if __name__ == "__main__":
    main()