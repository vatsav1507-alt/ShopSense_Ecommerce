
import numpy as np

# ShopSense Product Price Analysis

prices = np.array([45000, 18000, 50, 1200, 20])

# Array information
print("PRODUCT PRICES:", prices)
print("ARRAY SHAPE:", prices.shape)
print("ARRAY DTYPE:", prices.dtype)

# Statistical analysis
print("\n===== STATISTICS =====")
print("Mean:", np.mean(prices))
print("Median:", np.median(prices))
print("Standard Deviation:", np.std(prices))
print("Maximum Price:", np.max(prices))
print("Minimum Price:", np.min(prices))

# Broadcasting
discounted_prices = prices * 0.90

print("\n===== BROADCASTING =====")
print("Original Prices:", prices)
print("After 10% Discount:", discounted_prices)

# Vectorization
print("\n===== VECTORIZATION =====")
print("Prices with GST:", prices * 1.18)

print("\nNUMPY ANALYSIS COMPLETED!")
