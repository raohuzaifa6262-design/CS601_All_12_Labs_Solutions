#include <cuda_runtime.h>
#include <cstdio>
#include <cstdlib>
#include <cmath>
struct V3 { float x,y,z; };
__device__ V3 add(V3 a,V3 b){return {a.x+b.x,a.y+b.y,a.z+b.z};}
__device__ V3 mul(V3 a,float s){return {a.x*s,a.y*s,a.z*s};}
__global__ void render(const float *h,uchar3 *img,int W,int H,int M){
 int x=blockIdx.x*blockDim.x+threadIdx.x,y=blockIdx.y*blockDim.y+threadIdx.y;
 if(x>=W||y>=H)return;
 // Simple camera ray toward a synthetic terrain plane; one CUDA thread renders one pixel.
 float u=(x-W*0.5f)/W, v=(y-H*0.5f)/H;
 V3 cam={M*0.5f,-M*0.8f,M*0.8f};
 V3 dir={u*1.8f,1.0f,-(0.35f+v*0.8f)};
 float norm=sqrtf(dir.x*dir.x+dir.y*dir.y+dir.z*dir.z);dir=mul(dir,1.0f/norm);
 uchar3 color=make_uchar3(135,206,235);
 for(int s=0;s<600;s++){
   float t=s*1.5f; V3 p=add(cam,mul(dir,t));
   int ix=(int)p.x,iy=(int)p.y;
   if(ix<0||iy<0||ix>=M||iy>=M)break;
   float ground=h[iy*M+ix];
   if(p.z<=ground){
     float slope=fminf(1.0f,fabsf(ground-h[iy*M+max(0,ix-1)])*2.0f);
     unsigned char g=(unsigned char)(90+120*(1.0f-slope));
     color=make_uchar3((unsigned char)(45+80*slope),g,35);break;
   }
 }
 img[y*W+x]=color;
}
int main(int argc,char**argv){
 int W=argc>1?atoi(argv[1]):1280,H=argc>2?atoi(argv[2]):720,M=1024;
 size_t hn=(size_t)M*M*sizeof(float),in=(size_t)W*H*sizeof(uchar3);
 float *host=(float*)malloc(hn);uchar3 *out=(uchar3*)malloc(in);
 for(int y=0;y<M;y++)for(int x=0;x<M;x++)host[y*M+x]=80.0f+25.0f*sinf(x*0.015f)*cosf(y*0.012f);
 float *dh;uchar3 *di;cudaMalloc(&dh,hn);cudaMalloc(&di,in);cudaMemcpy(dh,host,hn,cudaMemcpyHostToDevice);
 dim3 B(16,16),G((W+15)/16,(H+15)/16);cudaEvent_t a,b;cudaEventCreate(&a);cudaEventCreate(&b);
 cudaEventRecord(a);render<<<G,B>>>(dh,di,W,H,M);cudaEventRecord(b);cudaEventSynchronize(b);
 float ms;cudaEventElapsedTime(&ms,a,b);cudaMemcpy(out,di,in,cudaMemcpyDeviceToHost);
 FILE*f=fopen("terrain.ppm","wb");fprintf(f,"P6\n%d %d\n255\n",W,H);fwrite(out,1,in,f);fclose(f);
 printf("Rendered terrain.ppm %dx%d GPU kernel %.3f ms\n",W,H,ms);
 cudaFree(dh);cudaFree(di);free(host);free(out);return 0;
}
