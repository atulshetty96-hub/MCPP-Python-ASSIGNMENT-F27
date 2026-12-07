"""
Q2. Nested-Loop Program
Print multiplication tables from 1 to 10 as a neat grid.
"""

print("MULTIPLICATION TABLES (1 TO 10)")
print("-" * 75)

# The outer loop selects each number from 1 to 10.
for number in range(1, 11):
    # The inner loop prints its multiples from 1 to 10.
    for multiplier in range(1, 11):
        print(f"{number * multiplier:4}", end="")
    print()  # Move to the next row after each table.

# The End
