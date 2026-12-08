
# Diagonal Difference

- **Platform:** HackerRank
- **Language:** Python 3
- **Topic:** 2D Arrays / Matrices
- **Difficulty:** Easy
- **Status:** Accepted

## Approach
Calculated the sum of the primary and secondary diagonals using a single loop.

- Primary diagonal: arr[i][i]
- Secondary diagonal: arr[i][n - 1 - i]
- Returned the absolute difference between both sums.

## Complexity Analysis
- **Time Complexity:** O(N)
- **Space Complexity:** O(1)

## Result
All test cases passed on HackerRank.
