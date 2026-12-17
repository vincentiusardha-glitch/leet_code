class Solution:
    def numMusicPlaylists(self, n: int, goal: int, k: int) -> int:
        dp = [1] + [0] * n
        for _ in range(goal):
            for used in reversed(range(1, n + 1)):
                new = dp[used - 1] * (n - used + 1)
                replay = dp[used] * max(0, used - k)
                dp[used] = (new + replay) % 1000000007
            dp[0] = 0
        return dp[n]

    def run(self):
        # Time Complexity: O(n * goal)
        # Space Complexity: O(n)

        assert self.numMusicPlaylists(3, 3, 1) == 6
        assert self.numMusicPlaylists(2, 3, 1) == 2
        assert self.numMusicPlaylists(2, 3, 0) == 6
