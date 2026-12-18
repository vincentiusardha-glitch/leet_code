class Solution:
    def smallestSubsequence(self, s: str, k: int, letter: str, repetition: int) -> str:
        stack = []
        left = s.count(letter)
        need = repetition
        for i, c in enumerate(s):
            while stack and stack[-1] > c and len(stack) + len(s) - i > k:
                if stack[-1] == letter and left <= need:
                    break
                need += stack.pop() == letter
            if len(stack) < k and (c == letter or k - len(stack) > need):
                stack.append(c)
                need -= c == letter
            left -= c == letter
        return "".join(stack)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(k)

        assert self.smallestSubsequence("leet", 3, "e", 1) == "eet"
        assert self.smallestSubsequence("leetcode", 4, "e", 2) == "ecde"
        assert self.smallestSubsequence("bb", 2, "b", 2) == "bb"
