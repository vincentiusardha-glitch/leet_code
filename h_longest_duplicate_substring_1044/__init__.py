r"""
1044. Longest Duplicate Substring

Given a string s, consider all duplicated substrings: (contiguous) substrings of s that occur 2 or more times. The occurrences may overlap.
Return any duplicated substring that has the longest possible length. If s does not have a duplicated substring, the answer is "".

Example 1:
Input: s = "banana"
Output: "ana"
Example 2:
Input: s = "abcd"
Output: ""

Explanation:
The two occurrences of ana start at indices 1 and 3 and may overlap.

Constraints:

2 <= s.length <= 3 * 10^4
s consists of lowercase English letters.

https://leetcode.com/problems/longest-duplicate-substring
"""
# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1000-1099/1044.Longest%20Duplicate%20Substring
