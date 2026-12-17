class Solution:
    def smallestGoodBase(self, n: str) -> str:
        value = int(n)
        # More digits imply a smaller base.
        for power in range(value.bit_length() - 1, 1, -1):
            low = 2
            high = 1 << ((value.bit_length() + power - 1) // power)
            while low <= high:
                base = (low + high) // 2
                total = 1
                for _ in range(power):
                    total = total * base + 1
                if total == value:
                    return str(base)
                if total < value:
                    low = base + 1
                else:
                    high = base - 1
        return str(value - 1)

    def run(self):
        # Time Complexity: O(log^3 n) arithmetic operations
        # Space Complexity: O(1) machine words

        assert self.smallestGoodBase("13") == "3"
        assert self.smallestGoodBase("4681") == "8"
        assert self.smallestGoodBase("1000000000000000000") == "999999999999999999"
        assert self.smallestGoodBase("3") == "2"
