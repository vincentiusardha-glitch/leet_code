# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1100-1199/1117.Building%20H2O


from threading import Barrier, Semaphore
from typing import Callable


class H2O:
    def __init__(self):
        self.h = Semaphore(2)
        self.o = Semaphore(1)
        self.molecule = Barrier(3)

    def hydrogen(self, releaseHydrogen: Callable[[], None]) -> None:
        with self.h:
            releaseHydrogen()
            self.molecule.wait()

    def oxygen(self, releaseOxygen: Callable[[], None]) -> None:
        with self.o:
            releaseOxygen()
            self.molecule.wait()


class Solution:

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        from threading import Thread

        obj = H2O()
        out = []
        jobs = [(obj.oxygen, lambda: out.append('O'))] * 4 + [(obj.hydrogen, lambda: out.append('H'))] * 8
        threads = [Thread(target=fn, args=args, daemon=True) for fn, *args in jobs]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join(timeout=2)
            assert not thread.is_alive()
        assert len(out) == 12 and all(sorted(out[i:i+3]) == list('HHO') for i in range(0,12,3))
