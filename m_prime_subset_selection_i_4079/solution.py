# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/4000-4099/4079.Prime%20Subset%20Selection%20I


mx = 10**6
primes = []
is_prime = [True] * (mx + 1)
is_prime[0] = is_prime[1] = False

for i in range(2, mx + 1):
    if is_prime[i]:
        primes.append(i)
        if i * i <= mx:
            for j in range(i * i, mx + 1, i):
                is_prime[j] = False


class Solution:
    def maxPrimes(self, n: int, s: int) -> list[int]:
        ans = []
        for p in primes:
            if p > n or p > s:
                break
            ans.append(p)
            s -= p
        return ans

    def run(self):
        # Time Complexity: O(M·log(log(M)))
        # Space Complexity: O(M)

        assert self.maxPrimes(7, 20) == [2, 3, 5, 7]
        selected = self.maxPrimes(15, 15)
        assert len(selected) == 3 and sum(selected) <= 15
        assert selected == sorted(set(selected)) and set(selected) <= {2, 3, 5, 7, 11, 13}
        assert self.maxPrimes(5, 1) == []
