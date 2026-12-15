import sys
from math import sqrt


def correlation(n, sum_x, sum_y, sum_xx, sum_yy, sum_xy):
    numerator = n * sum_xy - sum_x * sum_y
    variance_x = n * sum_xx - sum_x * sum_x
    variance_y = n * sum_yy - sum_y * sum_y

    if variance_x == 0 or variance_y == 0:
        return 0.0

    return numerator / sqrt(variance_x * variance_y)


def main():
    read_line = sys.stdin.buffer.readline
    n = int(read_line())

    sum_m = sum_p = sum_c = 0
    sum_mm = sum_pp = sum_cc = 0
    sum_mp = sum_pc = sum_mc = 0

    for _ in range(n):
        math_score, physics_score, chemistry_score = map(
            int, read_line().split()
        )

        sum_m += math_score
        sum_p += physics_score
        sum_c += chemistry_score

        sum_mm += math_score ** 2
        sum_pp += physics_score ** 2
        sum_cc += chemistry_score ** 2

        sum_mp += math_score * physics_score
        sum_pc += physics_score * chemistry_score
        sum_mc += math_score * chemistry_score

    math_physics = correlation(n, sum_m, sum_p, sum_mm, sum_pp, sum_mp)
    physics_chemistry = correlation(n, sum_p, sum_c, sum_pp, sum_cc, sum_pc)
    math_chemistry = correlation(n, sum_m, sum_c, sum_mm, sum_cc, sum_mc)

    for coefficient in (math_physics, physics_chemistry, math_chemistry):
        print(f"{coefficient:.2f}")


if __name__ == "__main__":
    main()