#include <omp.h>
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#define N 2048
#define CUTOFF 2048
typedef struct { long value; char pad[64-sizeof(long)]; } padded_counter;
static void merge_sort(int *a,int *tmp,int lo,int hi) {
    if(hi-lo<=1) return;
    if(hi-lo<CUTOFF) {
        for(int i=lo+1;i<hi;i++){int v=a[i],j=i-1;while(j>=lo&&a[j]>v){a[j+1]=a[j];j--;}a[j+1]=v;}
        return;
    }
    int mid=(lo+hi)/2;
    #pragma omp task shared(a,tmp) firstprivate(lo,mid)
    merge_sort(a,tmp,lo,mid);
    #pragma omp task shared(a,tmp) firstprivate(mid,hi)
    merge_sort(a,tmp,mid,hi);
    #pragma omp taskwait
    int i=lo,j=mid,k=lo;
    while(i<mid&&j<hi) tmp[k++]=(a[i]<a[j])?a[i++]:a[j++];
    while(i<mid) tmp[k++]=a[i++];
    while(j<hi) tmp[k++]=a[j++];
    for(i=lo;i<hi;i++) a[i]=tmp[i];
}
int main(void) {
    int *a=malloc(N*sizeof(int)),*tmp=malloc(N*sizeof(int));
    if(!a||!tmp)return 1;
    unsigned x=12345; for(int i=0;i<N;i++){x=1664525*x+1013904223;a[i]=(int)(x%100000);}
    double t=omp_get_wtime();
    #pragma omp parallel
    #pragma omp single
    merge_sort(a,tmp,0,N);
    t=omp_get_wtime()-t;
    int ok=1;for(int i=1;i<N;i++)if(a[i-1]>a[i])ok=0;
    printf("OpenMP task merge-sort: sorted=%s time=%.6f s threads=%d\n",ok?"yes":"no",t,omp_get_max_threads());
    free(a);free(tmp);return !ok;
}
