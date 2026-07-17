import random

inside = 0
total = 1_000_000

for _ in range(total):
    x = random.random()
    y = random.random()

    if x*x + y*y <= 1:
        inside += 1

pi = 4 * inside / total

print(f"Estimated π = {pi}")
