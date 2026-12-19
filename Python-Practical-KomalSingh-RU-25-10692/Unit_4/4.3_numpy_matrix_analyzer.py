# Name: Komal Singh
# ERP ID: RU-25-10692
# Unit: 4
# Question: 4.3 - NumPy Numerical Weather/Sales Matrix Analyzer

import numpy as np

np.random.seed(10)

# 30 days x 4 stores/cities = 120 values.
data_1d = np.random.randint(100, 501, size=120).astype(float)
data_1d[5] = np.nan
data_1d[47] = np.nan
matrix = data_1d.reshape(30, 4)
weekly_view = matrix.reshape(3, 10, 4)

print("--- NUMPY MATRIX ANALYZER ---")
print("1D array shape:", data_1d.shape)
print("30 x 4 matrix shape:", matrix.shape)
print("Weekly view shape:", weekly_view.shape)
print("\nFirst 5 days:\n", matrix[:5])

# nan-aware statistics handle the two missing values.
print("\nRow-wise totals:", np.nansum(matrix, axis=1))
print("Row-wise means:", np.nanmean(matrix, axis=1))
print("Column-wise totals:", np.nansum(matrix, axis=0))
print("Column-wise means:", np.nanmean(matrix, axis=0))
print("Column-wise standard deviation:", np.nanstd(matrix, axis=0))
print("Highest-sales store index for each day:", np.nanargmax(np.where(np.isnan(matrix), -np.inf, matrix), axis=1))

print("\nWeek 1 data:\n", weekly_view[0])
print("Store 2 values for all days:", matrix[:, 1])

valid_values = matrix[~np.isnan(matrix)]
threshold = np.percentile(valid_values, 90)
outliers = matrix[(matrix > threshold) & (~np.isnan(matrix))]
print("\n90th percentile threshold:", round(float(threshold), 2))
print("Values above 90th percentile:", outliers)

# Broadcasting: calculate each store's percentage share of the daily total.
daily_totals = np.nansum(matrix, axis=1, keepdims=True)
shares = np.divide(matrix, daily_totals, out=np.zeros_like(matrix), where=(daily_totals != 0))
print("\nPercentage share for first 3 days:\n", np.round(shares[:3] * 100, 2))

# Replace missing values in each store column with that column's median.
clean_matrix = matrix.copy()
for column in range(clean_matrix.shape[1]):
    median_value = np.nanmedian(clean_matrix[:, column])
    clean_matrix[np.isnan(clean_matrix[:, column]), column] = median_value

print("\nMissing values after median replacement:", np.isnan(clean_matrix).sum())
print("Cleaned matrix shape:", clean_matrix.shape)
