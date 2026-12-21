# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0800-0899/0842.Split%20Array%20into%20Fibonacci%20Sequence


class Solution:
    def splitIntoFibonacci(self, num: str) -> list[int]:
        def dfs(i):
            if i == n:
                return len(ans) > 2
            x = 0
            for j in range(i, n):
                if j > i and num[i] == '0':
                    break
                x = x * 10 + int(num[j])
                if x > 2**31 - 1 or (len(ans) > 2 and x > ans[-2] + ans[-1]):
                    break
                if len(ans) < 2 or ans[-2] + ans[-1] == x:
                    ans.append(x)
                    if dfs(j + 1):
                        return True
                    ans.pop()
            return False

        n = len(num)
        ans = []
        dfs(0)
        return ans

    def run(self):
        # Time Complexity: O(n^3)
        # Space Complexity: O(n)

        assert self.splitIntoFibonacci("11235813") == [1,1,2,3,5,8,13]
        assert not self.splitIntoFibonacci("0123")
