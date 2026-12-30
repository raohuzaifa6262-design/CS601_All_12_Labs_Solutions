
# CS-601 Parallel & Distributed Computing — 12 Lab Solutions

Prepared against the uploaded MNSUAM CS-601 Laboratory Manual (Version 1.0, October 2026).

## Contents
Each `labNN` folder contains a runnable implementation, instructions, and where relevant sample input.
The solutions follow the manual's lab topics. They are educational reference implementations; run them,
record your own machine/software versions, timings, screenshots, and observations before submission.

## Platform notes
- Labs 1–4: GCC on Linux/Ubuntu/WSL2; OpenMP and pthreads.
- Labs 5–7: Python 3.12+, `mpi4py`, NumPy, and an MPI implementation (Open MPI/MPICH).
- Lab 8: Python 3.12+, pandas and matplotlib.
- Labs 9–10: NVIDIA CUDA Toolkit and an NVIDIA GPU. These cannot run on a CPU-only machine.
- Lab 11: Python 3.12+; Docker Compose is optional for the replicated deployment.
- Lab 12: Python 3.12+, Dask Distributed; Docker Compose is provided.

## Important
Do not invent or submit benchmark values. Timing depends on CPU, GPU, process count, data size,
compiler, and runtime. Each program prints or saves actual measurements when executed.
If a GPU/MPI/Docker runtime is unavailable, explain that limitation and use the lab's supported
university machine/Colab environment rather than claiming it ran.

## Suggested setup
Ubuntu/WSL2:
```bash
sudo apt update
sudo apt install build-essential gcc g++ openmpi-bin libopenmpi-dev python3-venv
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```
Install CUDA separately from NVIDIA's official CUDA Toolkit instructions.
