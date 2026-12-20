# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0400-0499/0443.String%20Compression


class Solution:
    def compress(self, chars: list[str]) -> int:
        i, k, n = 0, 0, len(chars)
        while i < n:
            j = i + 1
            while j < n and chars[j] == chars[i]:
                j += 1
            chars[k] = chars[i]
            k += 1
            if j - i > 1:
                cnt = str(j - i)
                for c in cnt:
                    chars[k] = c
                    k += 1
            i = j
        return k

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        chars = list("aabbccc")
        assert self.compress(chars) == 6 and chars[:6] == list("a2b2c3")
