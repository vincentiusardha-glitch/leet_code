# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0800-0899/0831.Masking%20Personal%20Information


class Solution:
    def maskPII(self, s: str) -> str:
        if s[0].isalpha():
            s = s.lower()
            return s[0] + '*****' + s[s.find('@') - 1 :]
        s = ''.join(c for c in s if c.isdigit())
        cnt = len(s) - 10
        suf = '***-***-' + s[-4:]
        return suf if cnt == 0 else f'+{"*" * cnt}-{suf}'

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.maskPII('LeetCode@LeetCode.com') == 'l*****e@leetcode.com'
        assert self.maskPII('AB@qq.com') == 'a*****b@qq.com'
        assert self.maskPII('1(234)567-890') == '***-***-7890'
