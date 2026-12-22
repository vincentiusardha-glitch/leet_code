# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1100-1199/1195.Fizz%20Buzz%20Multithreaded


from threading import Condition
from typing import Callable


class FizzBuzz:
    def __init__(self, n: int):
        self.n = n
        self.current = 1
        self.changed = Condition()

    def _emit(self, kind: int, output: Callable[[int], None]) -> None:
        with self.changed:
            while self.current <= self.n:
                category = (self.current % 3 == 0) + 2 * (self.current % 5 == 0)
                if category != kind:
                    self.changed.wait()
                    continue
                output(self.current)
                self.current += 1
                self.changed.notify_all()

    def fizz(self, printFizz: Callable[[], None]) -> None:
        self._emit(1, lambda _: printFizz())

    def buzz(self, printBuzz: Callable[[], None]) -> None:
        self._emit(2, lambda _: printBuzz())

    def fizzbuzz(self, printFizzBuzz: Callable[[], None]) -> None:
        self._emit(3, lambda _: printFizzBuzz())

    def number(self, printNumber: Callable[[int], None]) -> None:
        self._emit(0, printNumber)


class Solution:

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        from threading import Thread

        obj = FizzBuzz(15)
        out = []
        jobs = [(obj.number, out.append), (obj.fizz, lambda: out.append('fizz')), (obj.buzz, lambda: out.append('buzz')), (obj.fizzbuzz, lambda: out.append('fizzbuzz'))]
        threads = [Thread(target=fn, args=args, daemon=True) for fn, *args in jobs]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join(timeout=2)
            assert not thread.is_alive()
        assert out == [1,2,'fizz',4,'buzz','fizz',7,8,'fizz','buzz',11,'fizz',13,14,'fizzbuzz']
