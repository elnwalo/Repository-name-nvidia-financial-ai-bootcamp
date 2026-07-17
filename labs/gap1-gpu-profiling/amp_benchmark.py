from __future__ import annotations

import statistics
import time

import torch
from torch import nn


class BenchmarkModel(nn.Module):
    def __init__(self, width: int = 4096) -> None:
        super().__init__()
        self.layers = nn.Sequential(
            nn.Linear(width, width),
            nn.GELU(),
            nn.Linear(width, width),
            nn.GELU(),
            nn.Linear(width, width),
        )

    def forward(self, inputs: torch.Tensor) -> torch.Tensor:
        return self.layers(inputs)


def synchronize(device: torch.device) -> None:
    if device.type == "cuda":
        torch.cuda.synchronize()


def benchmark(
    model: nn.Module,
    inputs: torch.Tensor,
    device: torch.device,
    use_amp: bool,
    iterations: int = 50,
) -> tuple[float, float]:
    times_ms: list[float] = []

    for _ in range(10):
        with torch.no_grad():
            with torch.autocast(
                device_type=device.type,
                dtype=torch.float16,
                enabled=use_amp and device.type == "cuda",
            ):
                model(inputs)

    synchronize(device)

    for _ in range(iterations):
        start = time.perf_counter()

        with torch.no_grad():
            with torch.autocast(
                device_type=device.type,
                dtype=torch.float16,
                enabled=use_amp and device.type == "cuda",
            ):
                model(inputs)

        synchronize(device)
        times_ms.append((time.perf_counter() - start) * 1_000)

    median_ms = statistics.median(times_ms)
    throughput = inputs.shape[0] / (median_ms / 1_000)

    return median_ms, throughput


def main() -> None:
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

    if device.type != "cuda":
        print("CUDA GPU unavailable. The script will run, but AMP GPU comparison is skipped.")

    model = BenchmarkModel().to(device).eval()
    inputs = torch.randn(256, 4096, device=device)

    fp32_latency, fp32_throughput = benchmark(
        model=model,
        inputs=inputs,
        device=device,
        use_amp=False,
    )

    print(f"FP32 median latency: {fp32_latency:.2f} ms")
    print(f"FP32 throughput: {fp32_throughput:.2f} samples/s")

    if device.type == "cuda":
        amp_latency, amp_throughput = benchmark(
            model=model,
            inputs=inputs,
            device=device,
            use_amp=True,
        )

        print(f"AMP median latency: {amp_latency:.2f} ms")
        print(f"AMP throughput: {amp_throughput:.2f} samples/s")
        print(f"Speedup: {fp32_latency / amp_latency:.2f}x")


if __name__ == "__main__":
    main()
