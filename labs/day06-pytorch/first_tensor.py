import torch

print("PyTorch Version:", torch.__version__)

# Create a tensor
x = torch.tensor([1.0, 2.0, 3.0])

print("\nTensor:")
print(x)

print("\nShape:")
print(x.shape)

print("\nMean:")
print(torch.mean(x))

print("\nSum:")
print(torch.sum(x))
