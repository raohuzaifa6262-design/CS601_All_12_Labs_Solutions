Install MPI and mpi4py. Run ring: `mpirun -np 4 python ring_mpi.py`
Ping-pong: `mpirun -np 2 python pingpong_mpi.py`
Ring uses non-blocking send/receive to avoid cyclic blocking-send deadlock.
Fit time approximately as T(n)=alpha+n/beta; alpha is latency and beta is effective bandwidth.
