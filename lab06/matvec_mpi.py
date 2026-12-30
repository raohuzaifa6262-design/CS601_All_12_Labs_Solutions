from mpi4py import MPI
import numpy as np
comm=MPI.COMM_WORLD; rank=comm.rank; size=comm.size
rows,cols=17,12
if rank==0:
    A=np.arange(rows*cols,dtype="d").reshape(rows,cols)/100.0
    x=np.linspace(0.5,1.5,cols)
    counts=np.array([rows//size+(i<rows%size) for i in range(size)],dtype=int)
    displs=np.insert(np.cumsum(counts[:-1]),0,0).astype(int)
    sendcounts=counts*cols; senddispls=displs*cols
else: A=x=counts=displs=sendcounts=senddispls=None
counts=comm.bcast(counts,root=0); displs=comm.bcast(displs,root=0)
sendcounts=comm.bcast(sendcounts,root=0); senddispls=comm.bcast(senddispls,root=0)
localA=np.empty((counts[rank],cols),dtype="d"); x=comm.bcast(x,root=0)
comm.Scatterv([A,sendcounts,senddispls,MPI.DOUBLE] if rank==0 else None,localA.ravel(),root=0)
localy=localA@x
y=np.empty(rows,dtype="d") if rank==0 else None
comm.Gatherv(localy,[y,counts,displs,MPI.DOUBLE] if rank==0 else None,root=0)
if rank==0:
    ref=A@x
    print("max_abs_error",np.max(np.abs(y-ref)))
    print("result",y)
