class Solution:
    def addOperators(self, num: str, target: int) -> list[str]:
        result = []

        def search(i: int, path: str, total: int, last: int) -> None:
            if i == len(num):
                if total == target:
                    result.append(path)
                return
            for j in range(i + 1, len(num) + 1):
                if j > i + 1 and num[i] == "0":
                    break
                token = num[i:j]
                x = int(token)
                if not i:
                    search(j, token, x, x)
                else:
                    search(j, path + "+" + token, total + x, x)
                    search(j, path + "-" + token, total - x, -x)
                    # Replace the last signed term with its product.
                    search(j, path + "*" + token, total - last + last * x, last * x)

        search(0, "", 0, 0)
        return result

    def run(self):
        # Time Complexity: O(n * 4^n)
        # Space Complexity: O(n^2) excluding output

        assert self.addOperators("123", 6) == ["1+2+3", "1*2*3"]
        assert self.addOperators("105", 5) == ["1*0+5", "10-5"]
        assert self.addOperators("00", 0) == ["0+0", "0-0", "0*0"]
        assert self.addOperators("12", 7) == []
