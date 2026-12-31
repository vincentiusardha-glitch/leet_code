import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory


class Solution:
    script = """awk '{for(i=1;i<=NF;i++) count[$i]++} END {for(w in count) print w, count[w]}' words.txt | sort -k2,2nr"""

    def solve(self, text: str) -> str:
        with TemporaryDirectory() as directory:
            Path(directory, "words.txt").write_text(text)
            return subprocess.check_output(["bash", "-o", "pipefail", "-c", self.script], cwd=directory, text=True).strip()

    def run(self) -> None:
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        assert self.solve('the day is sunny the the\nthe sunny is is\n') == 'the 4\nis 3\nsunny 2\nday 1'
        assert self.solve('hi   hi') == 'hi 2'
