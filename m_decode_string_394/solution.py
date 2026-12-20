# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0300-0399/0394.Decode%20String


class Solution:
    def decodeString(self, s: str) -> str:
        s1, s2 = [], []
        num, res = 0, ''
        for c in s:
            if c.isdigit():
                num = num * 10 + int(c)
            elif c == '[':
                s1.append(num)
                s2.append(res)
                num, res = 0, ''
            elif c == ']':
                res = s2.pop() + res * s1.pop()
            else:
                res += c
        return res

    def run(self):
        # Time Complexity: O(n+output)
        # Space Complexity: O(output)

        assert self.decodeString('3[a]2[bc]') == 'aaabcbc'
        assert self.decodeString('3[a2[c]]') == 'accaccacc'
        assert self.decodeString('2[abc]3[cd]ef') == 'abcabccdcdcdef'
