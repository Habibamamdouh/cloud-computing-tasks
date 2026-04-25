import matplotlib.pyplot as plt
import numpy as np

times = [2088,2042,2093,2096,2388,2139,2125,2119,2591,2025,2379,2099,2176,2152,2093,2054,2151,2076,2109,2251,2186,2395,2183,2052,2087,2062,2087,2169,2069,2391,2097,2242,2075,2059,2144,2152,2265,2082,2163,2050,2104,2045,2419,2285,2102,2031,2379,2048,2081,2048,2110,2218,2058,2062,2208,2077,2076,2060,2229,2158,2152,2084,2048,2137,2070,2218,2170,2082,2132,2050,2182,2157,2036,2119,2191,2159,2077,2074,2203,2116,2128,2130,2115,2288,2066,2105,2237,2111,2180,2110,2214,2055,2191,2285,2197,2179,2069,2442,2112,2031]

plt.figure(figsize=(12, 6))
plt.hist(times, bins=20, color='steelblue', edgecolor='black')
plt.axvline(sorted(times)[49], color='green', linestyle='--', linewidth=2, label=f'P50 (Median): {sorted(times)[49]}ms')
plt.axvline(sorted(times)[89], color='orange', linestyle='--', linewidth=2, label=f'P90: {sorted(times)[89]}ms')
plt.axvline(sorted(times)[98], color='red', linestyle='--', linewidth=2, label=f'P99: {sorted(times)[98]}ms')
plt.axvline(max(times), color='darkred', linestyle='--', linewidth=2, label=f'Max: {max(times)}ms')
plt.xlabel('Response Time (ms)', fontsize=13)
plt.ylabel('Number of Requests', fontsize=13)
plt.title('Flask App Response Time Distribution\nTail Latency Simulation - Part C', fontsize=15)
plt.legend(fontsize=11)
plt.tight_layout()
plt.savefig('latency_histogram.png', dpi=150)
print("Histogram saved as latency_histogram.png")
plt.show()
