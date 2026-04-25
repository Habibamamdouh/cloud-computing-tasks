import requests
import time
import statistics

times = []
print("Sending 100 requests to Flask app...")
for i in range(100):
    start = time.time()
    try:
        requests.get('http://localhost:5000/', timeout=10)
    except:
        pass
    elapsed = (time.time() - start) * 1000
    times.append(elapsed)
    print(f"Request {i+1}/100: {elapsed:.0f}ms")

print(f"\n--- Results ---")
print(f"Min:    {min(times):.0f}ms")
print(f"Median: {statistics.median(times):.0f}ms")
print(f"Mean:   {statistics.mean(times):.0f}ms")
print(f"P90:    {sorted(times)[89]:.0f}ms")
print(f"P99:    {sorted(times)[98]:.0f}ms")
print(f"Max:    {max(times):.0f}ms")
