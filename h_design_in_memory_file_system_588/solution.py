class Entry:
    def __init__(self):
        self.children = {}
        self.chunks = []


class FileSystem:
    def __init__(self):
        self.root = Entry()

    def _lookup(self, path: str, create: bool = False) -> Entry:
        current = self.root
        for name in path.split("/"):
            if not name:
                continue
            if create and name not in current.children:
                current.children[name] = Entry()
            current = current.children[name]
        return current

    def ls(self, path: str) -> list[str]:
        entry = self._lookup(path)
        if entry.chunks:
            return [path.rsplit("/", 1)[-1]]
        return sorted(entry.children)

    def mkdir(self, path: str) -> None:
        self._lookup(path, True)

    def addContentToFile(self, filePath: str, content: str) -> None:
        self._lookup(filePath, True).chunks.append(content)

    def readContentFromFile(self, filePath: str) -> str:
        return "".join(self._lookup(filePath).chunks)


class Solution:
    def run(self):
        # Time Complexity: O(p + k log(k+1)) to list k names, O(p + content length) to read, O(p) amortized to append for path length p
        # Space Complexity: O(total stored names and content)
        fs = FileSystem()
        assert fs.ls("/") == []
        fs.mkdir("/a/b")
        assert fs.ls("/") == ["a"]
        fs.addContentToFile("/file", "hi")
        fs.addContentToFile("/file", "there")
        fs.addContentToFile("/a/b/z", "abc")
        fs.mkdir("/a/b/c")
        assert fs.readContentFromFile("/file") == "hithere"
        assert fs.ls("/a/b") == ["c", "z"]
        assert fs.ls("/a/b/z") == ["z"]
        assert fs.readContentFromFile("/a/b/z") == "abc"
