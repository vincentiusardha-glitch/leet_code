# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1100-1199/1115.Print%20FooBar%20Alternately


from threading import Semaphore


class FooBar:
    def __init__(self, n):
        self.n = n
        self.f = Semaphore(1)
        self.b = Semaphore(0)

    def foo(self, printFoo: "Callable[[], None]") -> None:
        for _ in range(self.n):
            self.f.acquire()
            # printFoo() outputs "foo". Do not change or remove this line.
            printFoo()
            self.b.release()

    def bar(self, printBar: "Callable[[], None]") -> None:
        for _ in range(self.n):
            self.b.acquire()
            # printBar() outputs "bar". Do not change or remove this line.
            printBar()
            self.f.release()


class Solution:

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        from threading import Thread

        obj = FooBar(4)
        out = []
        jobs = [(obj.foo, lambda: out.append('foo')), (obj.bar, lambda: out.append('bar'))]
        threads = [Thread(target=fn, args=args, daemon=True) for fn, *args in jobs]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join(timeout=2)
            assert not thread.is_alive()
        assert out == ['foo', 'bar'] * 4
