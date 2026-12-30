# Problem reference: Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3400-3499/3458.Select%20K%20Disjoint%20Special%20Substrings


class Solution:
    def maxSubstringLength(self, s: str, k: int) -> bool:
        first = {c: s.index(c) for c in set(s)}
        last = {c: s.rindex(c) for c in first}
        intervals = []
        for c, l in first.items():
            i, r = l, last[c]
            while i <= r and first[s[i]] >= l:
                r = max(r, last[s[i]])
                i += 1
            if i > r and r - l + 1 < len(s):
                intervals.append((r, l))
        end = -1
        for r, l in sorted(intervals):
            if l > end:
                end = r
                k -= 1
        return k <= 0

    def run(self):
        # Time Complexity: O(26*n)
        # Space Complexity: O(26)

        assert self.maxSubstringLength('abcdbaefab', 2) == True
        assert self.maxSubstringLength('cdefdc', 3) == False
        assert self.maxSubstringLength('abeabe', 0) == True
