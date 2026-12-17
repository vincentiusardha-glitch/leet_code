from itertools import groupby


class Solution:
    def strongPasswordChecker(self, password: str) -> int:
        missing = sum(
            not any(test(c) for c in password)
            for test in (str.islower, str.isupper, str.isdigit)
        )
        n = len(password)
        if n < 6:
            return max(missing, 6 - n)
        runs = [sum(1 for _ in group) for _, group in groupby(password)]
        replace = sum(size // 3 for size in runs)
        delete = max(0, n - 20)
        remaining = delete
        # Runs of length 3k save one replacement per deletion, then 3k+1 need two.
        for cost in (1, 2):
            count = sum(size >= 3 and size % 3 == cost - 1 for size in runs)
            saved = min(count, remaining // cost)
            remaining -= cost * saved
            replace -= saved
        return delete + max(missing, replace - remaining // 3)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.strongPasswordChecker("a") == 5
        assert self.strongPasswordChecker("1337C0d3") == 0
        assert self.strongPasswordChecker("aaa111") == 2
        assert self.strongPasswordChecker("aaaaaaaaaaaaaaaaaaaaa") == 7
        assert self.strongPasswordChecker("ABABABABABABABABABAB1") == 2
