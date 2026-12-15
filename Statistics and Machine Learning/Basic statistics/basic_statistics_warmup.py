import math
import sys
from collections import Counter


def main():
    input_data = sys.stdin.read().split()
    if not input_data:
        return

    count = int(input_data[0])
    values = list(map(int, input_data[1:count + 1]))

    mean = sum(values) / count

    ordered = sorted(values)
    middle = count // 2
    if count % 2:
        median = float(ordered[middle])
    else:
        median = (ordered[middle - 1] + ordered[middle]) / 2

    frequencies = Counter(values)
    highest_frequency = max(frequencies.values())
    mode = min(value for value, frequency in frequencies.items()
                if frequency == highest_frequency)

    variance = sum((value - mean) ** 2 for value in values) / count
    standard_deviation = math.sqrt(variance)

    margin = 1.96 * standard_deviation / math.sqrt(count)
    lower_bound = mean - margin
    upper_bound = mean + margin

    print(f"{mean:.1f}")
    print(f"{median:.1f}")
    print(mode)
    print(f"{standard_deviation:.1f}")
    print(f"{lower_bound:.1f} {upper_bound:.1f}")


if __name__ == "__main__":
    main()
