from mpi4py import MPI
import numpy as np
comm=MPI.COMM_WORLD; rank=comm.rank; size=comm.size
if rank==0:
    # Demonstration values representing district crop yields (replace with licensed CSV data).
    data=np.array([2.8,3.1,2.6,3.4,2.9,3.0,3.2,2.7,3.5,2.5,3.3],dtype="d")
    n=len(data)
    counts=np.array([n//size+(i<n%size) for i in range(size)],dtype=int)
    displs=np.insert(np.cumsum(counts[:-1]),0,0).astype(int)
else:
    data=None; counts=None; displs=None
counts=comm.bcast(counts,root=0); displs=comm.bcast(displs,root=0)
local=np.empty(counts[rank],dtype="d")
comm.Scatterv([data,counts,displs,MPI.DOUBLE] if rank==0 else None,local,root=0)
local_sum=local.sum(); total=comm.allreduce(local_sum,op=MPI.SUM)
total_n=comm.allreduce(len(local),op=MPI.SUM)
mean=total/total_n
ss=comm.allreduce(((local-mean)**2).sum(),op=MPI.SUM)
if rank==0: print(f"n={total_n} mean={mean:.4f} sample_variance={ss/(total_n-1):.4f}")
