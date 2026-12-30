Run: `mpirun -np 4 python collectives_stats.py` and `mpirun -np 4 python matvec_mpi.py`
The statistics program uses Scatterv for uneven partitions and Allreduce for global sums.
The matrix-vector program scatters uneven row blocks and gathers the output vector.
