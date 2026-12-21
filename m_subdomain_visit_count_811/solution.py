# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0800-0899/0811.Subdomain%20Visit%20Count
from collections import Counter


class Solution:
    def subdomainVisits(self, cpdomains: list[str]) -> list[str]:
        cnt = Counter()
        for s in cpdomains:
            v = int(s[: s.index(' ')])
            for i, c in enumerate(s):
                if c in ' .':
                    cnt[s[i + 1 :]] += v
        return [f'{v} {s}' for s, v in cnt.items()]

    def run(self):
        # Time Complexity: O(L)
        # Space Complexity: O(L)

        assert sorted(self.subdomainVisits(['9001 discuss.leetcode.com'])) == sorted(['9001 leetcode.com', '9001 discuss.leetcode.com', '9001 com'])
        assert sorted(self.subdomainVisits(['900 google.mail.com', '50 yahoo.com', '1 intel.mail.com', '5 wiki.org'])) == sorted(['901 mail.com', '50 yahoo.com', '900 google.mail.com', '5 wiki.org', '5 org', '1 intel.mail.com', '951 com'])
