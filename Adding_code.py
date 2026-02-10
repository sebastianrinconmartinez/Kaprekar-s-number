import numpy as np
import matplotlib.pyplot as plt

def kaprekar_steps(n, max_iter=20):
    s = f"{n:04d}"

    # Identical digits → defined as zero
    if len(set(s)) == 1:
        return 0

    steps = 0
    while n != 6174 and steps < max_iter:
        s = f"{n:04d}"
        big = int("".join(sorted(s, reverse=True)))
        small = int("".join(sorted(s)))
        n = big - small
        steps += 1

    return steps

# Build 100x100 grid
grid = np.zeros((100, 100))

for x in range(100):
    for y in range(100):
        n = 100 * x + y
        grid[x, y] = kaprekar_steps(n)

# Plot
plt.figure(figsize=(6, 6))
plt.imshow(grid, origin="lower")
plt.colorbar(label="Steps to reach 6174")
plt.title("Kaprekar Convergence Map (4-digit numbers)")
plt.xlabel("y")
plt.ylabel("x")
plt.show()

