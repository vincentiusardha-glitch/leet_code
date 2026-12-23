# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1800-1899/1807.Evaluate%20the%20Bracket%20Pairs%20of%20a%20String


class Solution:
    def evaluate(self, s: str, knowledge: list[list[str]]) -> str:
        d = {a: b for a, b in knowledge}
        i, n = 0, len(s)
        ans = []
        while i < n:
            if s[i] == '(':
                j = s.find(')', i + 1)
                ans.append(d.get(s[i + 1 : j], '?'))
                i = j
            else:
                ans.append(s[i])
            i += 1
        return ''.join(ans)

    def run(self):
        # Time Complexity: O(n+m)
        # Space Complexity: O(L)

        assert self.evaluate('(name)is(age)yearsold', [['name', 'bob'], ['age', 'two']]) == 'bobistwoyearsold'
        assert self.evaluate('hi(name)', [['a', 'b']]) == 'hi?'
        assert self.evaluate('(a)(a)(a)aaa', [['a', 'yes']]) == 'yesyesyesaaa'
