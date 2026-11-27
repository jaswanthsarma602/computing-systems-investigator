# Mission 3 – Does workload affect performance?

## Question
How does execution time change when the same program processes a small, medium and large workload on my laptop?

## Prediction
<!-- Write your own prediction BEFORE running, e.g. "Time will grow about 10x when n grows 10x." -->

## Environment (fill from the program's printed output and Mission 1)
- Device / OS: 
- Processor and logical CPUs: 
- Python version: 
- Other apps open during test: (close as many as possible)
- Power: plugged in / battery

## How to run
```
python workload.py
python workload.py --sizes 100000 1000000 10000000 --repeats 5
python workload.py --task sort --sizes 100000 1000000 5000000 --repeats 5
```
Each size is run 5 times after one warm-up run. The table shows min, median, mean and max time.
Results are saved to `results.csv`.

## What the program does
- `loop` task: adds up i*i for i from 0 to n-1 (one step per number, so linear work).
- `sort` task: sorts n random numbers (n log n work).
- Time is measured with `time.perf_counter()`, a high-resolution timer.

## Files
- `workload.py` – the program
- `results.csv` – my measured results
- `screenshots/` – Fig01.png to Fig14.png, the evidence screenshots (personal details hidden)
