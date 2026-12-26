set -e
gcc -O3 -march=native -ffast-math -fopenmp sculpt.c -o sculpt -lm 2>&1 | grep error || true
./sculpt mesh ${3:-.045}; python3 prep.py $1; python3 bake.py $2; python3 pack.py ${4:-hero}
