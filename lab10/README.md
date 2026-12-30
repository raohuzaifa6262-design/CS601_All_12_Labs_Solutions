Compile: `nvcc -O3 renderer.cu -o renderer`
Run: `./renderer 1280 720`; output is `terrain.ppm` (P6 image).
This is a compact height-field ray-marching renderer based on the manual's pixel-to-thread idea.
It uses a synthetic DEM for reproducibility. For the full exercise, replace the generated height
map with a licensed 1024x1024 DEM and add a matching OpenMP CPU renderer for timing comparison.
