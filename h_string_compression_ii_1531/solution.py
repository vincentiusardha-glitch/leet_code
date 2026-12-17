from functools import cache


class Solution:
    def getLengthOfOptimalCompression(self, s: str, k: int) -> int:
        @cache
        def best(start: int, budget: int) -> int:
            if len(s) - start <= budget:
                return 0
            answer = best(start + 1, budget - 1) if budget else len(s)
            count = 0
            for end in range(start, len(s)):
                count += s[end] == s[start]
                left = budget - (end - start + 1 - count)
                if left < 0:
                    break
                width = 1 + (len(str(count)) if count > 1 else 0)
                answer = min(answer, width + best(end + 1, left))
            return answer

        return best(0, k)

    def run(self):
        # Time Complexity: O(n^2*k)
        # Space Complexity: O(n*k)

        assert self.getLengthOfOptimalCompression("aaabcccd", 2) == 4
        assert self.getLengthOfOptimalCompression("aabbaa", 2) == 2
        assert self.getLengthOfOptimalCompression("aaaaaaaaaaa", 0) == 3
