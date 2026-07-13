import torch
import time

device = torch.device(
    "cuda" if torch.cuda.is_available() else "cpu"
)

A = torch.rand((3000,3000), device=device)
B = torch.rand((3000,3000), device=device)

start = time.time()

C = A @ B

if device.type == "cuda":
    torch.cuda.synchronize()

end = time.time()

print(device)
print("Time:", end-start)
