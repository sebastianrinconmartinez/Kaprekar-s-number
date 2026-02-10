import random

# This generates a Random Integer
num = random.randint(0, 9999)

# Convert to 4-digit string with leading zeros
num_str = f"{num:04d}"

# Reorder digits
desc = int("".join(sorted(num_str, reverse=True)))  # bigger -lower
asc  = int("".join(sorted(num_str)))                 # lower - bigger

# Add both numbers
result = desc - asc

# Output
print(f"Original number: {num_str}")
print(f"Descending order: {desc:04d}")
print(f"Ascending order:  {asc:04d}")
print(f"Substraction: {result}")
