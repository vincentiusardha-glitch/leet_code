# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0800-0899/0881.Boats%20to%20Save%20People


class Solution:
    def numRescueBoats(self, people: list[int], limit: int) -> int:
        people.sort()
        ans = 0
        i, j = 0, len(people) - 1
        while i <= j:
            if people[i] + people[j] <= limit:
                i += 1
            j -= 1
            ans += 1
        return ans

    def run(self):
        # Time Complexity: O(n*log(n))
        # Space Complexity: O(n)

        assert self.numRescueBoats([1, 2], 3) == 1
        assert self.numRescueBoats([3, 2, 2, 1], 3) == 3
        assert self.numRescueBoats([3, 5, 3, 4], 5) == 4
