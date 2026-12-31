# Problem reference: Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3900-3999/3980.Minimum%20Operations%20to%20Transform%20Binary%20String


class Solution:
    def minOperations(self, s1: str, s2: str) -> int:
        if len(s1) == 1 and s1 > s2:
            return -1
        # Each pair deletion forces two additional flips in the balance of ones.
        pairs = i = 0
        while i < len(s1):
            if s1[i] == "1" and s2[i] == "0":
                pairs += 1
                i += 2
            else:
                i += 1
        return 3 * pairs + s2.count("1") - s1.count("1")

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.minOperations('11', '00') == 1
        assert self.minOperations('01', '10') == 3
        assert self.minOperations('1', '0') == -1
