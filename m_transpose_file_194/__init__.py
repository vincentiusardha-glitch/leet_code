"""
Adapted problem statement from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
https://github.com/doocs/leetcode/tree/main/solution/0100-0199/0194.Transpose%20File

194. Transpose File

Given a text file file.txt, transpose its content.
You may assume that each row has the same number of columns, and each field is separated by the ' ' character.
Example:
If file.txt has the following content:

name age
alice 21
ryan 30

Output the following:

name alice ryan
age 21 30

Explanation: Accumulate a row for every input column, preserving field order.

Constraints: Use the file layout and whitespace rules above.
"""
