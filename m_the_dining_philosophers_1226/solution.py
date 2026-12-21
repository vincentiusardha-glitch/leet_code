# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1200-1299/1226.The%20Dining%20Philosophers


from threading import Lock
from typing import Callable


class DiningPhilosophers:
    def __init__(self):
        self.forks = [Lock() for _ in range(5)]

    def wantsToEat(
        self, philosopher: int,
        pickLeftFork: Callable[[], None], pickRightFork: Callable[[], None],
        eat: Callable[[], None],
        putLeftFork: Callable[[], None], putRightFork: Callable[[], None],
    ) -> None:
        # A global lock order prevents a circular wait.
        first, second = sorted((philosopher, (philosopher + 1) % 5))
        with self.forks[first], self.forks[second]:
            pickLeftFork()
            pickRightFork()
            eat()
            putLeftFork()
            putRightFork()


class Solution:

    def run(self):
        # Time Complexity: O(1)
        # Space Complexity: O(1)

        from threading import Thread

        obj = DiningPhilosophers()
        out = []
        jobs = [(obj.wantsToEat, i, *(lambda action=action, i=i: out.append((i, action)) for action in range(5))) for i in range(5)]
        threads = [Thread(target=fn, args=args, daemon=True) for fn, *args in jobs]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join(timeout=2)
            assert not thread.is_alive()
        assert all([a for p,a in out if p == i] == list(range(5)) for i in range(5))
