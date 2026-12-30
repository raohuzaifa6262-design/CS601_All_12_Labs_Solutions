from mpi4py import MPI
import numpy as np
comm=MPI.COMM_WORLD
rank,size=comm.rank,comm.size
if size != 2:
    if rank==0: print("Run with exactly 2 MPI processes")
    raise SystemExit(0)
sizes=[8,64,512,4096,32768,262144,1048576]
if rank==0:
    print("bytes,round_trip_seconds,one_way_seconds")
    for n in sizes:
        buf=np.zeros(n,dtype=np.uint8); comm.Barrier()
        reps=max(20, min(2000, 2_000_000//n))
        t0=MPI.Wtime()
        for _ in range(reps):
            comm.Send(buf,dest=1,tag=1); comm.Recv(buf,source=1,tag=2)
        dt=(MPI.Wtime()-t0)/reps
        print(f"{n},{dt:.9g},{dt/2:.9g}")
else:
    for n in sizes:
        buf=np.empty(n,dtype=np.uint8)
        reps=max(20, min(2000, 2_000_000//n))
        for _ in range(reps):
            comm.Recv(buf,source=0,tag=1); comm.Send(buf,dest=0,tag=2)
