class Solution:
    def leastOpsExpressTarget(self, x: int, target: int) -> int:
        target, digit = divmod(target, x)
        # A unit uses x/x. Higher powers cost their exponent including the joining sign.
        positive = 2 * digit
        negative = 2 * (x - digit)
        power = 1
        while target:
            target, digit = divmod(target, x)
            positive, negative = min(
                positive + digit * power, negative + (digit + 1) * power
            ), min(positive + (x - digit) * power, negative + (x - digit - 1) * power)
            power += 1
        return min(positive, negative + power) - 1

    def run(self):
        # Time Complexity: O(log target)
        # Space Complexity: O(1)

        assert self.leastOpsExpressTarget(3, 19) == 5
        assert self.leastOpsExpressTarget(5, 5) == 0
        assert self.leastOpsExpressTarget(5, 501) == 8
        assert self.leastOpsExpressTarget(100, 100000000) == 3
