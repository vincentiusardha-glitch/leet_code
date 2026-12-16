class Solution:
    def isValid(self, s: str) -> bool:
        bracket_map = {")": "(", "]": "[", "}": "{"}
        opening_brackets = {"(", "[", "{"}
        stack = []

        for char in s:
            if char in opening_brackets:
                stack.append(char)
            elif char in bracket_map:
                if not stack or stack.pop() != bracket_map[char]:
                    return False
        return len(stack) == 0

    def run(self):
        test_case = [
            ("()", True), ("()[]{}", True), ("(]", False), ("([])", True), ("([)]", False)
        ]
        for s, result in test_case:
            assert self.isValid(s) == result