import numpy as np

# 3x3 Matrix - Practice Example
matrix = np.array([
    [1, 1, 1],
    [0, 2, 4],
    [0, 0, 3]
])

# Rank Calculation
rank = np.linalg.matrix_rank(matrix)
print("Matrix Rank:", rank)
