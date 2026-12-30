Run: `mpirun -np 4 python halo_stencil.py`
The program performs a 2-D five-point diffusion stencil with row-wise decomposition and
top/bottom halo exchange. For a 2-D Cartesian layout, use MPI.Compute_dims/Create_cart and
exchange left/right columns using contiguous copies or an MPI vector datatype.
Compare the distributed result with a serial reference and report max absolute difference.
