Local mode: install `dask[distributed,dataframe] pandas pyarrow`, then run
`python worker.py` with DASK_SCHEDULER unset (edit Client to use `Client()` for local cluster).
For Docker, start scheduler/workers with `docker compose up -d --scale worker=3`.
The sample CSV is tiny demonstration data. For the lab's Parquet archive, change read_csv to
read_parquet and supply the actual permitted dataset. Dashboard: http://localhost:8787.
To demonstrate worker loss, run a sufficiently large computation, stop one worker, and observe
task recomputation. Do not claim failure recovery unless it was actually observed.
