# Enter your code here. Read input from STDIN. Print output to STDOUT


import sys
from itertools import combinations_with_replacement
from math import prod

import numpy as np


def polynomial_features(rows, terms):
    # The empty term evaluates to 1 and supplies the intercept.
    return np.array([
        [prod(row[index] for index in term) for term in terms]
        for row in rows
    ], dtype=float)


def main():
    read_line = sys.stdin.buffer.readline
    feature_count, training_count = map(int, read_line().split())

    training_features = []
    training_prices = []

    for _ in range(training_count):
        row = list(map(float, read_line().split()))
        training_features.append(row[:-1])
        training_prices.append(row[-1])

    test_count = int(read_line())
    test_features = [
        list(map(float, read_line().split()))
        for _ in range(test_count)
    ]

    terms = [
        term
        for degree in range(4)
        for term in combinations_with_replacement(range(feature_count), degree)
    ]

    training_matrix = polynomial_features(training_features, terms)
    test_matrix = polynomial_features(test_features, terms)

    coefficients = np.linalg.lstsq(
        training_matrix, training_prices, rcond=None
    )[0]

    for price in test_matrix @ coefficients:
        print(f"{price:.2f}")


if __name__ == "__main__":
    main()