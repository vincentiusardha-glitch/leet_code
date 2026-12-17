# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1100-1199/1106.Parsing%20A%20Boolean%20Expression


class Solution:
    def parseBoolExpr(self, expression: str) -> bool:
        stk = []
        for c in expression:
            if c in "tf!&|":
                stk.append(c)
            elif c == ")":
                t = f = 0
                while stk[-1] in "tf":
                    t += stk[-1] == "t"
                    f += stk[-1] == "f"
                    stk.pop()
                match stk.pop():
                    case "!":
                        c = "t" if f else "f"
                    case "&":
                        c = "f" if f else "t"
                    case "|":
                        c = "t" if t else "f"
                stk.append(c)
        return stk[0] == "t"

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.parseBoolExpr("&(|(f))") is False
        assert self.parseBoolExpr("|(f,f,f,t)") is True
        assert self.parseBoolExpr("!(&(f,t))") is True
