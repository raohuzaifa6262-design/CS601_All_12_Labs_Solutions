#include <cuda_runtime.h>
#include <cstdio>
#include <cstdlib>
#include <cmath>
#define CHECK(call) do { cudaError_t e=(call); if(e!=cudaSuccess){fprintf(stderr,"%s\n",cudaGetErrorString(e));return 1;} } while(0)
__global__ void ndvi(const float *r,const float *n,float *o,int N){
 int i=blockIdx.x*blockDim.x+threadIdx.x;
 if(i<N) o[i]=(n[i]-r[i])/(n[i]+r[i]+1e-6f);
}
int main(){
 const int N=1<<20; size_t bytes=N*sizeof(float);
 float *h_r=(float*)malloc(bytes),*h_n=(float*)malloc(bytes),*h_o=(float*)malloc(bytes);
 for(int i=0;i<N;i++){h_r[i]=(i%97)/100.f;h_n[i]=(i%89)/90.f;}
 float *d_r,*d_n,*d_o; CHECK(cudaMalloc(&d_r,bytes));CHECK(cudaMalloc(&d_n,bytes));CHECK(cudaMalloc(&d_o,bytes));
 CHECK(cudaMemcpy(d_r,h_r,bytes,cudaMemcpyHostToDevice));CHECK(cudaMemcpy(d_n,h_n,bytes,cudaMemcpyHostToDevice));
 for(int block: {64,128,256,512,1024}) {
   int grid=(N+block-1)/block; cudaEvent_t s,e;cudaEventCreate(&s);cudaEventCreate(&e);
   cudaEventRecord(s);ndvi<<<grid,block>>>(d_r,d_n,d_o,N);cudaEventRecord(e);cudaEventSynchronize(e);
   float ms=0;cudaEventElapsedTime(&ms,s,e);CHECK(cudaGetLastError());
   CHECK(cudaMemcpy(h_o,d_o,bytes,cudaMemcpyDeviceToHost));
   float maxerr=0;for(int i=0;i<N;i++){float ref=(h_n[i]-h_r[i])/(h_n[i]+h_r[i]+1e-6f);float er=fabsf(ref-h_o[i]);if(er>maxerr)maxerr=er;}
   printf("block=%d kernel_ms=%.4f max_error=%g\n",block,ms,maxerr);
   cudaEventDestroy(s);cudaEventDestroy(e);
 }
 cudaFree(d_r);cudaFree(d_n);cudaFree(d_o);free(h_r);free(h_n);free(h_o);return 0;
}
