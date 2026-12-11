# Enter your code here. Read input from STDIN. Print output to STDOUT
import sys
import numpy as np


def main():
    read_line = sys.stdin.buffer.readline
    feature_count, training_count = map(int, read_line().split())

    training_rows = np.array([
        list(map(float, read_line().split()))
        for _ in range(training_count)
    ])

    # Add a column of ones so the model can learn an intercept.
    features = training_rows[:, :feature_count]
    prices = training_rows[:, feature_count]
    design_matrix = np.column_stack((np.ones(training_count), features))

    coefficients, _, _, _ = np.linalg.lstsq(
        design_matrix, prices, rcond=None
    )
    intercept = coefficients[0]
    weights = coefficients[1:]

    test_count = int(read_line())
    for _ in range(test_count):
        house_features = list(map(float, read_line().split()))
        predicted_price = intercept + np.dot(house_features, weights)
        print(f"{predicted_price:.2f}")


if __name__ == "__main__":
    main()