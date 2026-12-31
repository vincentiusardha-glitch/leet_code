import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory


class Solution:
    script = """awk '{for(i=1;i<=NF;i++) a[i]=(NR==1 ? $i : a[i] " " $i)} END {for(i=1;i<=NF;i++) print a[i]}' file.txt"""

    def solve(self, text: str) -> str:
        with TemporaryDirectory() as directory:
            Path(directory, "file.txt").write_text(text)
            return subprocess.check_output(["bash", "-o", "pipefail", "-c", self.script], cwd=directory, text=True).strip()

    def run(self) -> None:
        # Time Complexity: O(n^2)
        # Space Complexity: O(n)

        assert self.solve('name age\nalice 21\nryan 30\n') == 'name alice ryan\nage 21 30'
        assert self.solve('a b') == 'a\nb'
