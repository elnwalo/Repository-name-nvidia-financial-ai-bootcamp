## 1. Why should optimization begin with a baseline?
Optimization should always begin with a baseline because you cannot improve what you cannot measure. A baseline provides a reproducible starting point for latency, throughput, GPU utilization, memory usage, and accuracy, allowing every optimization to be validated with before-and-after results.

---

## 2. Explain the difference between latency and throughput.
Latency is the time required to process a single request from start to finish. Throughput is the number of requests or operations processed per unit of time. Real-time applications prioritize latency, while batch workloads typically prioritize throughput.

---

## 3. What does PyTorch Profiler tell you?
PyTorch Profiler provides framework-level insights by showing which PyTorch operators consume the most CPU time, GPU time, and memory. It helps identify inefficient layers, operators, and data-loading bottlenecks.

---

## 4. What does Nsight Systems tell you?
Nsight Systems provides a system-wide timeline showing how the CPU, GPU, memory transfers, and threads interact. It helps identify high-level bottlenecks such as GPU idle time, CPU delays, synchronization, or slow data loading.

---

## 5. What does Nsight Compute tell you?
Nsight Compute analyzes individual CUDA kernels to explain why they are slow. It reports metrics such as occupancy, memory throughput, cache efficiency, warp execution, and Tensor Core utilization for kernel-level optimization.

---

## 6. Explain compute-bound vs memory-bound workloads.
A compute-bound workload is limited by the GPU's arithmetic capability, so optimization focuses on improving computation efficiency, such as using Tensor Cores or mixed precision. A memory-bound workload is limited by memory bandwidth, so optimization focuses on reducing memory movement and improving data locality.

---

## 7. Why is GPU utilization alone insufficient?
GPU utilization only indicates whether the GPU is busy; it does not indicate whether it is working efficiently. A GPU can show high utilization while executing poorly optimized kernels or waiting on memory. Profiling tools are needed to determine the real bottleneck.

---

## 8. How does batch size affect performance?
Increasing batch size generally improves GPU utilization and throughput by providing more parallel work. However, larger batches also increase GPU memory usage and may increase latency or lead to out-of-memory errors. The goal is to find the optimal batch size for the workload.

---

## 9. What is mixed precision, and why can it improve performance?
Mixed precision combines FP32 with lower-precision formats such as FP16 or BF16. It improves performance by reducing memory usage, lowering memory bandwidth requirements, and enabling Tensor Cores while maintaining model accuracy.

---

## 10. What is the difference between FP16 and BF16?
FP16 provides higher numerical precision but has a smaller dynamic range and often requires loss scaling. BF16 has the same dynamic range as FP32, making it more numerically stable for training large deep learning models while still benefiting from faster computation.

---

## 11. How do Tensor Cores affect deep-learning performance?
Tensor Cores are specialized hardware units that accelerate matrix multiplication, the primary operation in deep learning. When using formats such as FP16 or BF16, they can significantly increase training and inference performance.

---

## 12. Name five common causes of low GPU utilization.
- Slow data loading or preprocessing
- Small batch sizes
- Excessive CPU-GPU memory transfers
- Frequent synchronization between CPU and GPU
- Inefficient or poorly optimized CUDA kernels

---

## 13. Why can standard CPU wall-clock timing give incorrect CUDA measurements?
CUDA operations are asynchronous. The CPU launches GPU work and continues immediately, so CPU timers often measure launch time rather than execution time. Accurate measurements require CUDA synchronization or CUDA Events.

