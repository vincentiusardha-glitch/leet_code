# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2400-2499/2468.Split%20Message%20Based%20on%20Limit


class Solution:
    def splitMessage(self, message: str, limit: int) -> list[str]:
        n = len(message)
        sa = 0
        for k in range(1, n + 1):
            sa += len(str(k))
            sb = len(str(k)) * k
            sc = 3 * k
            if limit * k - (sa + sb + sc) >= n:
                ans = []
                i = 0
                for j in range(1, k + 1):
                    tail = f"<{j}/{k}>"
                    t = message[i : i + limit - len(tail)] + tail
                    ans.append(t)
                    i += limit - len(tail)
                return ans
        return []

    def run(self):
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        assert self.splitMessage("this is really a very awesome message", 9) == [
            "thi<1/14>",
            "s i<2/14>",
            "s r<3/14>",
            "eal<4/14>",
            "ly <5/14>",
            "a v<6/14>",
            "ery<7/14>",
            " aw<8/14>",
            "eso<9/14>",
            "me<10/14>",
            " m<11/14>",
            "es<12/14>",
            "sa<13/14>",
            "ge<14/14>",
        ]
        assert self.splitMessage("short message", 15) == ["short mess<1/2>", "age<2/2>"]
