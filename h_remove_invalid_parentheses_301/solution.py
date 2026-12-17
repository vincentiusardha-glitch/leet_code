class Solution:
    def removeInvalidParentheses(self, s: str) -> list[str]:
        left = right = 0
        for c in s:
            if c == "(":
                left += 1
            elif c == ")":
                if left:
                    left -= 1
                else:
                    right += 1
        result = set()
        path = []

        def search(i: int, balance: int, l: int, r: int) -> None:
            if len(s) - i < balance + l + r:
                return
            if i == len(s):
                result.add("".join(path))
                return
            c = s[i]
            if c == "(" and l:
                search(i + 1, balance, l - 1, r)
            if c == ")" and r:
                search(i + 1, balance, l, r - 1)
            if c == ")" and not balance:
                return
            path.append(c)
            search(i + 1, balance + (c == "(") - (c == ")"), l, r)
            path.pop()

        search(0, 0, left, right)
        return list(result)

    def run(self):
        # Time Complexity: O(n * 2^n)
        # Space Complexity: O(n) excluding result storage

        assert sorted(self.removeInvalidParentheses("()())()")) == ["(())()", "()()()"]
        assert self.removeInvalidParentheses(")(") == [""]
        assert self.removeInvalidParentheses("a(b)c") == ["a(b)c"]
