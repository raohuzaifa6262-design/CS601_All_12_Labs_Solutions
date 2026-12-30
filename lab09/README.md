Compile on an NVIDIA CUDA machine: `nvcc -O3 ndvi.cu -o ndvi`
Run: `./ndvi`
The kernel guards i<N because the final block may contain extra threads. Compare block sizes
and separately measure transfers for a complete performance study. CPU-only machines cannot
execute this CUDA lab.
