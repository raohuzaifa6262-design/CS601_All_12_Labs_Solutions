Compile: `gcc -O3 -fopenmp cache_tasks.c -o tasks`
Run: `OMP_NUM_THREADS=4 ./tasks`
This implementation demonstrates recursive OpenMP tasks and verifies sorted output.
For the cache-order experiment, use a matrix multiplication microbenchmark and compare i-j-k
with i-k-j loop order; collect `perf stat -e cache-misses` on Linux.
False sharing occurs when independent thread counters occupy the same cache line; padding
separates frequently updated counters. The included padded struct illustrates the layout.
