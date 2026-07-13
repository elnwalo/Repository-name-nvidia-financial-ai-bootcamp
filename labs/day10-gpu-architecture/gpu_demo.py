import torch

print("PyTorch Version:", torch.__version__)

print("CUDA Available:", torch.cuda.is_available())

if torch.cuda.is_available():

    print("GPU:", torch.cuda.get_device_name(0))

    device = torch.device("cuda")

else:

    device = torch.device("cpu")

tensor = torch.rand((1000,1000)).to(device)

result = tensor @ tensor

print(result.shape)

print("Running on:", device)
