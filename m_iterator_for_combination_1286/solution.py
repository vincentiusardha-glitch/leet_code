# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1200-1299/1286.Iterator%20for%20Combination


class CombinationIterator:
    def __init__(self, characters: str, combinationLength: int):
        def dfs(i):
            if len(t) == combinationLength:
                cs.append(''.join(t))
                return
            if i == n:
                return
            t.append(characters[i])
            dfs(i + 1)
            t.pop()
            dfs(i + 1)

        cs = []
        n = len(characters)
        t = []
        dfs(0)
        self.cs = cs
        self.idx = 0

    def next(self) -> str:
        ans = self.cs[self.idx]
        self.idx += 1
        return ans

    def hasNext(self) -> bool:
        return self.idx < len(self.cs)


class Solution:

    def run(self):
        # Time Complexity: O(k*C(n,k))
        # Space Complexity: O(k*C(n,k))

        obj = CombinationIterator('abc', 2)
        assert obj.next() == 'ab'
        assert obj.hasNext() == True
        assert obj.next() == 'ac'
        assert obj.hasNext() == True
        assert obj.next() == 'bc'
        assert obj.hasNext() == False
