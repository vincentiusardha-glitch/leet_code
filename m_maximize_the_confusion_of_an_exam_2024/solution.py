# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2000-2099/2024.Maximize%20the%20Confusion%20of%20an%20Exam


class Solution:
    def maxConsecutiveAnswers(self, answerKey: str, k: int) -> int:
        def f(c: str) -> int:
            cnt = l = 0
            for ch in answerKey:
                cnt += ch == c
                if cnt > k:
                    cnt -= answerKey[l] == c
                    l += 1
            return len(answerKey) - l

        return max(f("T"), f("F"))

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.maxConsecutiveAnswers('TTFF', 2) == 4
        assert self.maxConsecutiveAnswers('TFFT', 1) == 3
        assert self.maxConsecutiveAnswers('TTFTTFTT', 1) == 5
