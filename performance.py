
import numpy as np
import time

prices = [45000, 18000, 50, 1200, 20] * 10000

# Python loop
start = time.time()

loop_result = []
for price in prices:
    loop_result.append(price * 0.90)

loop_time = time.time() - start

# NumPy vectorization
array_prices = np.array(prices)

start = time.time()

numpy_result = array_prices * 0.90

numpy_time = time.time() - start

print("===== PERFORMANCE COMPARISON =====")
print("Python Loop Time:", loop_time)
print("NumPy Vectorization Time:", numpy_time)
print("Total Products:", len(prices))
print("Performance Analysis Completed!")
