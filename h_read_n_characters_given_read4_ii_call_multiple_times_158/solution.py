from collections import deque
from unittest.mock import patch


class Solution:
    def read(self, buf: list[str], n: int) -> int:
        if not hasattr(self, "pending"):
            self.pending = deque()
        count = 0
        while count < n:
            if not self.pending:
                block = [""] * 4
                size = read4(block)
                if not size:
                    break
                self.pending.extend(block[:size])
            buf[count] = self.pending.popleft()
            count += 1
        return count

    def run(self):
        # Time Complexity: O(n+1)
        # Space Complexity: O(1)
        for text, sizes, expected in [
            ("abcde", [1, 4], ["a", "bcde"]),
            ("a", [1, 2], ["a", ""]),
            ("abcdef", [2, 1, 6], ["ab", "c", "def"]),
        ]:
            source = deque(text)

            def fetch(block: list[str]) -> int:
                size = min(4, len(source))
                for i in range(size):
                    block[i] = source.popleft()
                return size

            reader = Solution()
            result = []
            with patch(__name__ + ".read4", fetch, create=True):
                for n in sizes:
                    buf = [""] * n
                    size = reader.read(buf, n)
                    result.append("".join(buf[:size]))
            assert result == expected
        assert len(source) == 0
