# **Kaprekar's number**
 ## *Sebastián Rincón Martínez*
  Kaprekar's number is a pretty interesting number given by a trivial but specific process 
  1. Write any number possible to keep in four digits, ignoring those whose digits are all the same. 
  2. Re-order the numbers in two different ways: from biggest digit to lowest, and the contrary. 
  3. Substract both numbers. 
  4. Repeat with the result. After some steps you'll notice that every number you choose will take you to 6174. That's Kaprekar's number. 
  
  Moreover, you'll notice that the process must be done no more than 7 times. For making all processes quickly, I suggest this code
```python
import numpy as np
import matplotlib.pyplot as plt

def kaprekar_steps(n, max_iter=20):
    s = f"{n:04d}"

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

grid = np.zeros((100, 100))

for x in range(100):
    for y in range(100):
        n = 100 * x + y
        grid[x, y] = kaprekar_steps(n)

plt.figure(figsize=(6, 6))
plt.imshow(grid, origin="lower")
plt.colorbar(label="Steps to reach 6174")
plt.title("Kaprekar Convergence Map (4-digit numbers)")
plt.xlabel("y")
plt.ylabel("x")
plt.show()
```
The code will show an image like the following ![Necessary_steps_for_getting_Kaprekar's_number](Kaprekar.jpeg)