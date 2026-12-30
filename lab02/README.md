Compile: `gcc -O2 -Wall -Wextra -pthread pthreads_counter.c -o counter`
Run: `./counter`
The unsynchronized counter has a data race and its result is undefined; it may coincidentally look correct.
Use ThreadSanitizer where supported: `gcc -O1 -g -fsanitize=thread -pthread pthreads_counter.c -o counter-tsan`.
The private-sum approach minimizes shared updates and should usually be fastest.
