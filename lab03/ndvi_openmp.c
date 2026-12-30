#include <omp.h>
#include <stdio.h>
#include <stdlib.h>
int main(int argc,char **argv) {
    long n=argc>1?atol(argv[1]):10000000L;
    float *r=malloc(n*sizeof(float)),*nir=malloc(n*sizeof(float));
    if(!r||!nir) return 1;
    for(long i=0;i<n;i++){r[i]=(i%97)/100.0f;nir[i]=(i%89)/90.0f;}
    double sum=0.0; double t=omp_get_wtime();
    #pragma omp parallel for schedule(runtime) reduction(+:sum)
    for(long i=0;i<n;i++) sum+=(nir[i]-r[i])/(nir[i]+r[i]+1e-6f);
    t=omp_get_wtime()-t;
    printf("threads=%d n=%ld mean_ndvi=%.9f time=%.6f s\n",omp_get_max_threads(),n,sum/n,t);
    free(r);free(nir);return 0;
}
