import torch

query = torch.tensor([[1.,2.,3.]])

keys = torch.tensor([
    [1.,2.,2.],
    [4.,5.,6.],
    [0.,1.,0.]
])

scores = torch.matmul(query, keys.T)

print(scores)
