from mpi4py import MPI
comm=MPI.COMM_WORLD
rank,size=comm.rank,comm.size
token=rank
prev=(rank-1+size)%size
nxt=(rank+1)%size
recv=comm.irecv(source=prev,tag=7)
send=comm.isend(token,dest=nxt,tag=7)
received=recv.wait(); send.wait()
print(f"rank {rank}/{size} received token {received} from rank {prev}",flush=True)
