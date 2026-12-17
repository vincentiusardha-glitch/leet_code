from functools import cache


class Solution:
    def racecar(self, target: int) -> int:
        @cache
        def solve(distance: int) -> int:
            k = distance.bit_length()
            full = (1 << k) - 1
            if distance == full:
                return k
            best = k + 1 + solve(full - distance)
            # Stop one acceleration early and back up before reversing again.
            for back in range(k - 1):
                remaining = distance - (1 << (k - 1)) + (1 << back)
                best = min(best, k + back + 1 + solve(remaining))
            return best

        return solve(target)

    def run(self):
        # Time Complexity: O(target * log(target+1))
        # Space Complexity: O(target)

        assert self.racecar(3) == 2
        assert self.racecar(6) == 5
        assert self.racecar(1) == 1
        assert self.racecar(4) == 5
