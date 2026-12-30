from mpi4py import MPI
import numpy as np
comm=MPI.COMM_WORLD
rank,size=comm.rank,comm.size
ny,nx=128,128
counts=[ny//size+(r<ny%size) for r in range(size)]
start=sum(counts[:rank]); local_n=counts[rank]
old=np.zeros((local_n+2,nx+2),dtype="d")
new=np.zeros_like(old)
# Deterministic initial condition, globally consistent.
for i in range(1,local_n+1):
    gy=start+i-1
    old[i,1:-1]=np.sin((gy+1)*np.pi/(ny+1))*np.sin(np.arange(1,nx+1)*np.pi/(nx+1))
steps=30
t0=MPI.Wtime()
for _ in range(steps):
    if rank>0: comm.Sendrecv(old[1,1:-1].copy(),dest=rank-1,sendtag=11,recvbuf=old[0,1:-1],source=rank-1,recvtag=12)
    if rank<size-1: comm.Sendrecv(old[local_n,1:-1].copy(),dest=rank+1,sendtag=12,recvbuf=old[local_n+1,1:-1],source=rank+1,recvtag=11)
    new[1:-1,1:-1]=0.25*(old[:-2,1:-1]+old[2:,1:-1]+old[1:-1,:-2]+old[1:-1,2:])
    old,new=new,old
elapsed=MPI.Wtime()-t0
all_times=comm.gather(elapsed,root=0)
if rank==0: print(f"1-D row decomposition: processes={size}, steps={steps}, max_elapsed={max(all_times):.6f}s")
