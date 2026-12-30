Single server: `python app/server.py`, then visit `http://localhost:8000/advisory`.
Docker deployment: `docker compose up --build --scale app=3` then visit `http://localhost:8080/advisory`.
Load test with `wrk -t4 -c100 -d30s http://localhost:8080/advisory` if wrk is installed.
Compare one replica with three; record requests/sec and p50/p99 latency using an appropriate
load-test tool. The endpoint intentionally returns clearly labelled demo content, not real crop advice.
