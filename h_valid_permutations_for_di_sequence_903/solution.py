class Solution:
    def numPermsDISequence(self, s: str) -> int:
        dp = [1]
        mod = 1000000007
        for c in s:
            # Index by the rank of the final element in the current prefix.
            prefix = [0]
            for x in dp:
                prefix.append((prefix[-1] + x) % mod)
            dp = prefix if c == "I" else [(prefix[-1] - x) % mod for x in prefix]
        return sum(dp) % mod

    def run(self):
        # Time Complexity: O(n^2)
        # Space Complexity: O(n)

        assert self.numPermsDISequence("D") == 1
        assert self.numPermsDISequence("ID") == 2
        assert self.numPermsDISequence("DID") == 5
