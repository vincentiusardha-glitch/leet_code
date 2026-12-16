import os
class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        n = len(strs)
        if n == 1: return strs[0]
        result = ""
        for i in range(1, n):
            prev_s = strs[i-1]
            curr_s = strs[i]
            temp = os.path.commonprefix([prev_s, curr_s])
            if temp == "" : return ""
            if result == "":
                result = temp
            result = os.path.commonprefix([result, temp])
        return result

    def run(self):
        """
            edge case:
            strs = ["reflower", "flow", "flight"]
            strs = ["abab","aba",""]
            strs = ["acc", "aaa", "aaba"]
        """
        test_case = [
            (["flower", "flow", "flight"], "fl"),
             (["dog", "racecar", "car"],"")
        ]
        for strs, result in test_case:
            assert result == Solution().longestCommonPrefix(strs)