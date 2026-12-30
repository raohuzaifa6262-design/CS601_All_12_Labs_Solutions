#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#include <math.h>

static double seconds(struct timespec a, struct timespec b) {
    return (b.tv_sec-a.tv_sec) + (b.tv_nsec-a.tv_nsec)/1e9;
}
int main(int argc, char **argv) {
    long n = argc > 1 ? atol(argv[1]) : 5000000L;
    if (n <= 0) return 1;
    float *red = malloc((size_t)n*sizeof(float));
    float *nir = malloc((size_t)n*sizeof(float));
    float *ndvi = malloc((size_t)n*sizeof(float));
    if (!red || !nir || !ndvi) { perror("malloc"); return 1; }
    for (long i=0;i<n;i++) { red[i]=(i%97)/100.0f; nir[i]=(i%89)/90.0f; }
    struct timespec a,b; clock_gettime(CLOCK_MONOTONIC,&a);
    double checksum=0.0;
    for (long i=0;i<n;i++) {
        ndvi[i]=(nir[i]-red[i])/(nir[i]+red[i]+1e-6f);
        checksum += ndvi[i];
    }
    clock_gettime(CLOCK_MONOTONIC,&b);
    printf("N=%ld time=%.6f s checksum=%.9f\n",n,seconds(a,b),checksum);
    free(red); free(nir); free(ndvi); return 0;
}
