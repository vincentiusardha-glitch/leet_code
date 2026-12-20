# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0300-0399/0331.Verify%20Preorder%20Serialization%20of%20a%20Binary%20Tree


class Solution:
    def isValidSerialization(self, preorder: str) -> bool:
        stk = []
        for c in preorder.split(","):
            stk.append(c)
            while len(stk) > 2 and stk[-1] == stk[-2] == "#" and stk[-3] != "#":
                stk = stk[:-3]
                stk.append("#")
        return len(stk) == 1 and stk[0] == "#"

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.isValidSerialization('9,3,4,#,#,1,#,#,2,#,6,#,#') == True
        assert self.isValidSerialization('1,#') == False
        assert self.isValidSerialization('9,#,#,1') == False
