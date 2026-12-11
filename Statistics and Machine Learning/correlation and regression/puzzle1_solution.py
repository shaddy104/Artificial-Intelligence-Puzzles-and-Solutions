# Enter your code here. Read input from STDIN. Print output to STDOUTfrom math import sqrt
from math import sqrt
physics = [15, 12, 8, 8, 7, 7, 7, 6, 5, 3]
history = [10, 25, 17, 11, 13, 17, 20, 13, 9, 15]

mean_physics = sum(physics) / len(physics)
mean_history = sum(history) / len(history)

physics_deviations = [score - mean_physics for score in physics]
history_deviations = [score - mean_history for score in history]

numerator = sum(x * y for x, y in zip(physics_deviations, history_deviations))
denominator = sqrt(
    sum(x * x for x in physics_deviations)
    * sum(y * y for y in history_deviations)
)

correlation = numerator / denominator
print(f"{correlation:.3f}")