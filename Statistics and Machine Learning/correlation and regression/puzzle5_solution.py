slope_y_on_x = 4 / 5
slope_x_on_y = 9 / 20
std_x = 3

variance_y = (slope_y_on_x / slope_x_on_y) * std_x ** 2
print(f"{variance_y:.1f}")