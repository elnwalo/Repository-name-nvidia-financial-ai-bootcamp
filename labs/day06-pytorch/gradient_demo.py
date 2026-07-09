import torch

# A variable whose gradient we want to compute
x = torch.tensor(2.0, requires_grad=True)

# Simple function
y = x**2 + 3*x + 1

# Compute gradients
y.backward()

print(f"x = {x}")
print(f"y = {y}")
print(f"Gradient (dy/dx) = {x.grad}")
