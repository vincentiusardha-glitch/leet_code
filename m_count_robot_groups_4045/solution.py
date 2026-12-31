# Problem reference: Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/4000-4099/4045.Count%20Robot%20Groups


class Solution:
    def countGroups(self, position: list[int], speed: list[int], distance: int) -> int:
        # Collapse simultaneous initial groups before considering later collisions.
        stack = []
        groups = 0
        for i in range(len(position) - 1, -1, -1):
            if i + 1 < len(position) and position[i + 1] - position[i] <= distance:
                continue
            while stack:
                j, num, den = stack[-1]
                gap = position[j] - position[i] - distance
                gain = speed[i] - speed[j]
                # Equality means both collisions take place simultaneously.
                if gain > 0 and (den == 0 or gap * den <= gain * num):
                    break
                stack.pop()
            if not stack:
                groups += 1
                gap, gain = 1, 0
            stack.append((i, gap, gain))
        return groups

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.countGroups([1, 5, 6, 20], [4, 3, 2, 3], 1) == 2
        assert self.countGroups([1, 5, 9], [3, 2, 2], 2) == 2
        assert self.countGroups([9], [8], 5) == 1
