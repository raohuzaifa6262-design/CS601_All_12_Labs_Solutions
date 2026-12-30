#define _POSIX_C_SOURCE 200809L
#include <pthread.h>
#include <stdatomic.h>
#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#define THREADS 8
#define ITERATIONS 1000000L
static long unsafe_counter = 0;
static long mutex_counter = 0;
static atomic_long atomic_counter = 0;
static pthread_mutex_t lock = PTHREAD_MUTEX_INITIALIZER;
static long partial[THREADS];

typedef struct { int id; int mode; } arg_t;
static void *worker(void *p) {
    arg_t *a=(arg_t*)p;
    for(long i=0;i<ITERATIONS;i++) {
        if(a->mode==0) unsafe_counter++;
        else if(a->mode==1) { pthread_mutex_lock(&lock); mutex_counter++; pthread_mutex_unlock(&lock); }
        else if(a->mode==2) atomic_fetch_add(&atomic_counter,1);
        else partial[a->id]++;
    }
    return NULL;
}
static double now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC,&t); return t.tv_sec+t.tv_nsec/1e9; }
static void run(int mode,const char *name) {
    pthread_t th[THREADS]; arg_t args[THREADS]; double t=now();
    for(int i=0;i<THREADS;i++){args[i]=(arg_t){i,mode}; pthread_create(&th[i],NULL,worker,&args[i]);}
    for(int i=0;i<THREADS;i++) pthread_join(th[i],NULL);
    long total= mode==0?unsafe_counter:mode==1?mutex_counter:mode==2?atomic_load(&atomic_counter):0;
    if(mode==3) for(int i=0;i<THREADS;i++) total+=partial[i];
    printf("%-12s count=%ld expected=%ld time=%.6f s\n",name,total,THREADS*ITERATIONS,now()-t);
}
int main(void) {
    run(0,"unsynchronized"); run(1,"mutex"); run(2,"atomic"); run(3,"private-sums");
    pthread_mutex_destroy(&lock); return 0;
}
