class Solution:
    def isValid(self, code: str) -> bool:
        stack = []
        i = 0
        while i < len(code):
            if i and not stack:
                return False
            if code.startswith("<![CDATA[", i):
                if not stack:
                    return False
                end = code.find("]]>", i + 9)
                if end < 0:
                    return False
                i = end + 3
            elif code[i] == "<":
                closing = code.startswith("</", i)
                end = code.find(">", i)
                if end < 0:
                    return False
                name = code[i + 1 + closing : end]
                if not 1 <= len(name) <= 9 or not all("A" <= c <= "Z" for c in name):
                    return False
                if closing:
                    if not stack or stack.pop() != name:
                        return False
                else:
                    stack.append(name)
                i = end + 1
            elif not stack:
                return False
            else:
                i += 1
        return not stack

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.isValid("<A><![CDATA[<]]></A>") == True
        assert self.isValid("<A></A><B></B>") == False
        assert self.isValid("<A><B></A></B>") == False
        assert self.isValid("<a></a>") == False
