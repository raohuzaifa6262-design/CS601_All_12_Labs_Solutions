Compile: `gcc -O3 -fopenmp ndvi_openmp.c -o ndvi_omp`
Test: `for t in 1 2 4 8; do OMP_NUM_THREADS=$t OMP_SCHEDULE=static ./ndvi_omp; done`
Repeat with `OMP_SCHEDULE=dynamic,64` and `guided`. Record at least five runs per configuration.
The reduction clause creates thread-local partial sums and combines them safely.
