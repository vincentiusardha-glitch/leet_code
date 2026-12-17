"""
37. Sudoku Solver

Fill dots in place so each row, column and 3 by 3 box contains each digit once.

Example 1:
Input: ['53..7....', '6..195...', '.98....6.', '8...6...3', '4..8.3..1', '7...2...6', '.6....28.', '...419..5', '....8..79']
Output: ['534678912', '672195348', '198342567', '859761423', '426853791', '713924856', '961537284', '287419635', '345286179']

Example 2:
Input: ['534678912', '672195348', '198342567', '859761423', '426853791', '713924856', '961537284', '287419635', '345286179']
Output: ['534678912', '672195348', '198342567', '859761423', '426853791', '713924856', '961537284', '287419635', '345286179']

Explanation:
The missing entries must respect all three sets of used digits. A completed grid stays unchanged.

Constraints:
    9 by 9 board with digits 1 through 9 and dots. The solution is unique.
"""
