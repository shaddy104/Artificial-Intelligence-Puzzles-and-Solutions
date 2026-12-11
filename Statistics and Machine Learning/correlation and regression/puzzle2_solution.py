# Enter your code here. Read input from STDIN. Print output to STDOUT
physics = [15, 12, 8, 8, 7, 7, 7, 6, 5, 3]
history = [10, 25, 17, 11, 13, 17, 20, 13, 9, 15]

mean_physics = sum(physics) / len(physics)
mean_history = sum(history) / len(history)

numerator = sum(
    (x - mean_physics) * (y - mean_history)
    for x, y in zip(physics, history)
)
denominator = sum((x - mean_physics) ** 2 for x in physics)

slope = numerator / denominator
print(f"{slope:.3f}")