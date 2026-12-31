# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3900-3999/3913.Sort%20Vowels%20by%20Frequency
from collections import Counter


class Solution:
    def sortVowels(self, s: str) -> str:
        st = set("aeiou")
        vowels = []
        cnt = Counter()
        for c in s:
            if c not in st:
                continue
            if c not in cnt:
                vowels.append(c)
            cnt[c] += 1
        vowels.sort(key=lambda c: -cnt[c])
        ans = list(s)
        i = 0
        for k, c in enumerate(s):
            if c not in st:
                continue
            ans[k] = c = vowels[i]
            cnt[c] -= 1
            if cnt[c] == 0:
                i += 1
        return "".join(ans)

    def run(self):
        # Time Complexity: O(n·log(n))
        # Space Complexity: O(n)

        assert self.sortVowels('leetcode') == 'leetcedo'
        assert self.sortVowels('aeiaaioooa') == 'aaaaoooiie'
        assert self.sortVowels('baeiou') == 'baeiou'
