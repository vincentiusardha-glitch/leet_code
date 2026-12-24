# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2400-2499/2410.Maximum%20Matching%20of%20Players%20With%20Trainers


class Solution:
    def matchPlayersAndTrainers(self, players: list[int], trainers: list[int]) -> int:
        players.sort()
        trainers.sort()
        j, n = 0, len(trainers)
        for i, p in enumerate(players):
            while j < n and trainers[j] < p:
                j += 1
            if j == n:
                return i
            j += 1
        return len(players)

    def run(self):
        # Time Complexity: O(mlog(m)+nlog(n))
        # Space Complexity: O(max(log(m),log(n)))

        assert self.matchPlayersAndTrainers([4, 7, 9], [8, 2, 5, 8]) == 2
        assert self.matchPlayersAndTrainers([1, 1, 1], [10]) == 1
