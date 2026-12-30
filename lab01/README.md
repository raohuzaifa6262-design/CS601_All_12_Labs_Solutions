Compile: `gcc -O2 -Wall -Wextra ndvi_serial.c -o ndvi`
Run five times: `./ndvi 5000000`
Compare compiler settings: compile separately with `-O0`, `-O2`, and `-O3 -march=native`.
Run `python ../lab01/amdahl.py` after installing matplotlib.
Amdahl formula: S(p)=1/(s+(1-s)/p). The script uses an illustrative serial fraction of 0.10;
replace it with a value estimated from your own profile.
