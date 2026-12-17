class Solution:
    def minAbbreviation(self, target: str, dictionary: list[str]) -> str:
        n = len(target)
        differences = set()
        for word in dictionary:
            if len(word) == n:
                mask = sum(1 << i for i, c in enumerate(word) if c != target[i])
                if mask == 0:
                    return ""
                differences.add(mask)
        if not differences:
            return str(n)
        best = target
        length = n
        for keep in range(1, 1 << n):
            # Each pair of consecutive omitted letters saves one token.
            omitted = ((1 << n) - 1) ^ keep
            size = n - (omitted & (omitted >> 1)).bit_count()
            if size >= length or any(not keep & mask for mask in differences):
                continue
            parts = []
            start = 0
            for i, c in enumerate(target):
                if keep >> i & 1:
                    if i > start:
                        parts.append(str(i - start))
                    parts.append(c)
                    start = i + 1
            if start < n:
                parts.append(str(n - start))
            best = "".join(parts)
            length = size
        return best

    def run(self):
        # Time Complexity: O(d * n + 2^n * (n+d)) for d words and target length n
        # Space Complexity: O(d+n)

        assert self.minAbbreviation("apple", ["blade"]) == "a4"
        assert self.minAbbreviation("apple", []) == "5"
        assert self.minAbbreviation("a", ["a"]) == ""
