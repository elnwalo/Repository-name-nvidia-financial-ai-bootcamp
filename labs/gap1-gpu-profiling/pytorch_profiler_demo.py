from __future__ import annotations

import torch
from torch import nn
from torch.profiler import ProfilerActivity, profile, record_function


class SimpleNetwork(nn.Module):
    def __init__(self, input_size: int = 4096, hidden_size: int = 8192) -> None:
        super().__init__()
        self.network = nn.Sequential(
            nn.Linear(input_size, hidden_size),
            nn.ReLU(),
            nn.Linear(hidden_size, input_size),
        )

    def forward(self, inputs: torch.Tensor) -> torch.Tensor:
        return self.network(inputs)


def main() -> None:
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print(f"Running on: {device}")

    model = SimpleNetwork().to(device)
    inputs = torch.randn(128, 4096, device=device)

    # Warm up the CUDA context, allocator, libraries, and kernels.
    for _ in range(10):
        with torch.no_grad():
            model(inputs)

    if device.type == "cuda":
        torch.cuda.synchronize()

    activities = [ProfilerActivity.CPU]

    if device.type == "cuda":
        activities.append(ProfilerActivity.CUDA)

    with profile(
        activities=activities,
        record_shapes=True,
        profile_memory=True,
        with_stack=True,
    ) as profiler:
        with record_function("model_inference"):
            for _ in range(20):
                with torch.no_grad():
                    model(inputs)

        if device.type == "cuda":
            torch.cuda.synchronize()

    sort_key = "self_cuda_time_total" if device.type == "cuda" else "self_cpu_time_total"

    print(
        profiler.key_averages().table(
            sort_by=sort_key,
            row_limit=15,
        )
    )

    profiler.export_chrome_trace("pytorch_trace.json")
    print("Trace saved as pytorch_trace.json")


if __name__ == "__main__":
    main()
