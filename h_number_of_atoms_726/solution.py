from collections import Counter, defaultdict, deque


class Solution:
    def countOfAtoms(self, formula: str) -> str:
        stack = [Counter()]
        i = 0
        while i < len(formula):
            if formula[i] == "(":
                stack.append(Counter())
                i += 1
                continue
            start = i
            i += 1
            if formula[start] == ")":
                group = stack.pop()
            else:
                while i < len(formula) and formula[i].islower():
                    i += 1
                group = {formula[start:i]: 1}
            start = i
            while i < len(formula) and formula[i].isdigit():
                i += 1
            factor = int(formula[start:i] or 1)
            for atom, count in group.items():
                stack[-1][atom] += factor * count
        return "".join(
            atom + (str(count) if count > 1 else "")
            for atom, count in sorted(stack[0].items())
        )

    def run(self):
        # Time Complexity: O(n^2)
        # Space Complexity: O(n)

        assert self.countOfAtoms("Mg(OH)2") == "H2MgO2"
        assert self.countOfAtoms("K4(ON(SO3)2)2") == "K4N2O14S4"
        assert self.countOfAtoms("H2O") == "H2O"
