# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1700-1799/1702.Maximum%20Binary%20String%20After%20Change


class Solution:
    def maximumBinaryString(self, binary: str) -> str:
        k = binary.find('0')
        if k == -1:
            return binary
        k += binary[k + 1 :].count('0')
        return '1' * k + '0' + '1' * (len(binary) - k - 1)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.maximumBinaryString('000110') == '111011'
        assert self.maximumBinaryString('01') == '01'
