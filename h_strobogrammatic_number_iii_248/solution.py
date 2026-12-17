class Solution:
    def strobogrammaticInRange(self, low: str, high: str) -> int:
        def count(size: int) -> int:
            digits = [""] * size

            def fill(left: int, right: int) -> int:
                if left > right:
                    value = "".join(digits)
                    if size == len(low) and value < low:
                        return 0
                    if size == len(high) and value > high:
                        return 0
                    return 1
                total = 0
                for a, b in ("00", "11", "69", "88", "96"):
                    if left == right and a != b:
                        continue
                    if left == 0 and size > 1 and a == "0":
                        continue
                    digits[left], digits[right] = a, b
                    total += fill(left + 1, right - 1)
                return total

            return fill(0, size - 1)

        return sum(count(size) for size in range(len(low), len(high) + 1))

    def run(self):
        # Time Complexity: O(d * 5^ceil(d * 0.5)) for d digits
        # Space Complexity: O(d)

        assert self.strobogrammaticInRange("50", "100") == 3
        assert self.strobogrammaticInRange("0", "0") == 1
        assert self.strobogrammaticInRange("0", "10") == 3
        assert self.strobogrammaticInRange("10", "10") == 0
