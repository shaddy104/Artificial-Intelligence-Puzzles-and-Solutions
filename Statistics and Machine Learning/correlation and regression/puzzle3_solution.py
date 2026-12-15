physics = [15, 12, 8, 8, 7, 7, 7, 6, 5, 3]
history = [10, 25, 17, 11, 13, 17, 20, 13, 9, 15]

mean_physics = sum(physics) / len(physics)
mean_history = sum(history) / len(history)

cross_product = sum(
    (x - mean_physics) * (y - mean_history)
    for x, y in zip(physics, history)
)
physics_squared_deviations = sum((x - mean_physics) ** 2 for x in physics)

slope = cross_product / physics_squared_deviations
prediction = mean_history + slope * (10 - mean_physics)

print(f"{prediction:.1f}")