
1. Why can't very large LLMs train on one GPU?
It is a hard bottleneck of VRAM (GPU Memory) capacity.
A model with 175 billion parameters requires hundreds of gigabytes just for the weights, and substantially more memory once gradients, optimizer states, and activations are included. When training, you also need space for the gradients, optimizer states, and activations. In total, training a model of that scale requires over 1.2 terabytes (TB) of active memory. Because a single ultra-high-end GPU (like an NVIDIA H100 or Blackwell B200) only holds 80GB to 141GB of VRAM, the model physically cannot fit on one chip. It must be broken up.
2. Explain Data Parallelism.
Data Parallelism (DP) is used to process huge volumes of training data faster.
You make exact clones of the entire model and put one clone on each GPU. You then split your massive training dataset into smaller batches and feed a different batch to each GPU simultaneously. At the end of a step, the GPUs communicate to average their findings (gradients) and update the model weights together. The gradients are synchronized using: AllReduce (NCCL)
It’s like hiring 8 identical scholars to read 8 different chapters of a book at the same time.
3. Explain Tensor Parallelism.
Tensor Parallelism (TP) is used when a single layer (a tensor) within the model is too massive to fit on one GPU.
Instead of splitting the model by layers, you slice the mathematical weight matrices within a single layer (like an attention block) horizontally or vertically across multiple GPUs. The GPUs must perform their matrix math in parallel and constantly merge their partial results mid-calculation. This requires extreme, sub-millisecond communication speeds between the chips.
4. Explain Pipeline Parallelism.
Pipeline Parallelism (PP) splits the model sequentially by its layers (like a sandwich).
If a model has 80 layers and you have 4 GPUs, GPU 0 holds layers 1–20, GPU 1 holds layers 21–40, and so on. The input data passes through GPU 0, which processes its chunk and hands the intermediate activations to GPU 1. To prevent GPUs from sitting idle waiting for the "pipeline" to feed them, the data is chopped into tiny micro-batches so all GPUs can work on different parts of the queue simultaneously. (Many people forget that, without micro-batches: Half the GPUs sit idle.)
5. What is Expert Parallelism?
Expert Parallelism (EP) is specialized for Mixture-of-Experts (MoE) models.
Instead of every token utilizing the entire model, an MoE model has multiple mini neural networks called "experts". With EP, instead of slicing these experts up, you place whole, individual experts on different GPUs. A routing network sends specific tokens only to the GPUs holding the experts needed to process them. This allows you to scale to trillions of parameters while only activating a fraction of the hardware for any given token.
6. What does NCCL do?
NCCL (NVIDIA Collective Communications Library) is the specialized "language" GPUs use (communication library: That's the official terminology) to talk to one another.
When scaling models across multiple GPUs, the chips must constantly share gradients and synchronize parameters using operations like All-Reduce or All-to-All. NCCL is a highly optimized software library that automates this, ensuring that data transfers utilize the fastest physical path available (like NVLink or InfiniBand) with minimal delay.
7. Why is NVLink important?
Standard server components communicate over a PCIe bus, which acts like a heavily congested highway with strict speed limits. NVLink is NVIDIA's high-speed, direct GPU-to-GPU interconnect. It provides a massive dedicated data bridge with up to 1.8 terabytes per second (TB/s) of bidirectional bandwidth—up to 14x faster than PCIe Gen 5. This ultra-fast connection allows multiple GPUs to share memory and collaborate on Tensor Parallelism as if they were one giant, unified super-chip. [Just remember: The GPUs remain separate devices, but NVLink makes communication between them much faster.]

8. What makes a DGX system different from a regular server?
A regular server is a general-purpose box where you plug in CPUs and GPUs over a standard, bottlenecked PCIe motherboard.
An NVIDIA DGX system is a purpose-built AI supercomputer. It integrates 8 high-end GPUs onto a custom baseboard utilizing NVSwitch routing chips and dedicated NVLink fabrics. It also features dedicated high-bandwidth networking (Mellanox InfiniBand) and custom liquid cooling. It is engineered from the silicon up to remove all internal data-transfer bottlenecks, delivering unified, predictable, and turn-key performance.
9. How would a distributed AI benefit a large bank?
* Scale Multi-Modal Risk Models: Training incredibly large, proprietary risk engines that ingest entire global market histories, text transcripts, and visual documents concurrently.
* Zero-Downtime Fraud Detection: Running massive, distributed real-time inference clusters that evaluate millions of transactions across thousands of global checkout points with zero lag.
* Private Enterprise-Wide GenAI: Deploying a secure, highly-scalable internal RAG model (using Large enterprise foundation models) across the entire banking directory, keeping confidential customer records entirely in-house.
